"""Coordinate Codex frontend assignments in isolated project copies."""

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
from difflib import unified_diff
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import tempfile

from frontend_contract import approved_requirements, check_handoff, check_task, paths, relative_path, task_key


GENERATED = {'.git', 'node_modules', '.next', 'dist', 'test-results', 'playwright-report', 'next-env.d.ts'}


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def write_json(path, data):
    temporary = path.with_suffix('.tmp')
    temporary.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    temporary.replace(path)


def now():
    return datetime.now(timezone.utc).isoformat()


def inventory(root):
    result = {}
    for directory, folders, files in os.walk(root):
        parent = Path(directory)
        folders[:] = sorted(name for name in folders if name not in GENERATED)
        for name in [*folders, *files]:
            entry = parent / name
            if entry.is_symlink() or entry.is_junction():
                raise ValueError(f'Link ou junction no projeto: {entry}')
        for name in sorted(files):
            if name not in GENERATED and not name.endswith('.tsbuildinfo'):
                path = parent / name
                result[path.relative_to(root).as_posix()] = path.read_bytes()
    return result


def save_files(root, files):
    root.mkdir(parents=True, exist_ok=False)
    for name, data in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


def change_list(before, after):
    for path in sorted(before.keys() | after.keys()):
        if before.get(path) != after.get(path):
            yield path, 'created' if path not in before else 'deleted' if path not in after else 'modified'


def conflicts(first, second):
    return first == second or first.startswith(second + '/') or second.startswith(first + '/')


def revision_of(files):
    hashes = {name: hashlib.sha256(data).hexdigest() for name, data in files.items()}
    return hashlib.sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest()


def diff_text(before, after, changes):
    result = []
    for path, action in changes.items():
        old = before.get(path, b'')
        new = after.get(path, b'')
        try:
            old_lines = old.decode().splitlines(keepends=True)
            new_lines = new.decode().splitlines(keepends=True)
        except UnicodeDecodeError:
            old_lines = [f'SHA-256 {hashlib.sha256(old).hexdigest()}\n']
            new_lines = [f'SHA-256 {hashlib.sha256(new).hexdigest()}\n']
        names = ('/dev/null' if action == 'created' else 'a/' + path,
                 '/dev/null' if action == 'deleted' else 'b/' + path)
        for line in unified_diff(old_lines, new_lines, *names):
            result.append(line if line.endswith('\n') else line + '\n\\ No newline at end of file\n')
        if old_lines == new_lines:
            result.append(f'{action}: {path}\n')
    return ''.join(result)


@contextmanager
def transaction(run):
    lock = run / 'transaction.lock'
    try:
        handle = lock.open('x', encoding='utf-8')
    except FileExistsError as exc:
        raise ValueError(f'Operação concorrente no estado de {run}; repita o comando.') from exc
    try:
        yield
    finally:
        handle.close()
        lock.unlink()


def start(run, task_file, mode):
    task = read_json(task_file)
    check_task(task)
    task['project']['root'] = '.'
    key = task_key(task['task_id'])
    slot = run / 'tasks' / key
    with transaction(run):
        if slot.exists():
            raise ValueError(f'ID já reservado: {key}')
        declared = set(approved_requirements(task))
        pending = []
        dependent_ids = set()
        for dependency in task['dependencies']:
            dep = run / 'tasks' / task_key(dependency['task_id']) / 'receipt.json'
            if not dep.is_file() or read_json(dep)['status'] != 'completed':
                pending.append(dependency['task_id'])
                dependent_ids.update(dependency.get('requirement_ids') or declared)
                dependency['status'] = 'pending'
            else:
                dependency['status'] = 'ready'
        if pending and not declared - dependent_ids:
            raise ValueError(f'Dependência sem aceite completed: {", ".join(pending)}')
        assigned = {name.casefold() for name in paths(task, 'owned_paths')}
        for active in (run / 'tasks').iterdir():
            other_file = active / 'assignment.json'
            if not other_file.is_file() or (active / 'receipt.json').exists():
                continue
            other = read_json(other_file)
            overlap = sorted(name for name in paths(other, 'owned_paths')
                             if any(conflicts(name.casefold(), candidate) for candidate in assigned))
            if overlap:
                raise ValueError(f'Colisão com {other["task_id"]}: {", ".join(overlap)}')
        files = inventory(run / 'project')
        with tempfile.TemporaryDirectory(dir=run / 'tasks') as temporary:
            candidate = Path(temporary) / key
            save_files(candidate / 'before', files)
            save_files(candidate / 'project', files)
            (candidate / 'checks').mkdir()
            write_json(candidate / 'assignment.json', task)
            write_json(candidate / 'dispatch.json', {'task_id': task['task_id'], 'mode': mode, 'started_at': now()})
            candidate.replace(slot)
    print(slot)


def run_command(arguments, cwd, environment, timeout=180):
    with tempfile.TemporaryFile() as output:
        with subprocess.Popen(arguments, cwd=cwd, env=environment, stdout=output, stderr=subprocess.STDOUT,
                              start_new_session=os.name != 'nt') as process:
            timed_out = False
            try:
                exit_code = process.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                timed_out = True
                try:
                    if os.name == 'nt':
                        subprocess.run(['taskkill', '/PID', str(process.pid), '/T', '/F'], timeout=5,
                                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
                    else:
                        os.killpg(process.pid, signal.SIGKILL)
                except (OSError, subprocess.TimeoutExpired):
                    pass
                if process.poll() is None:
                    process.kill()
                process.wait()
                exit_code = 124
        output.seek(0)
        text = output.read().decode('utf-8', errors='replace')
    if timed_out:
        text += f'\nTempo limite de {timeout} segundos excedido.\n'
    return exit_code, text


def run_check(slot, script):
    task = read_json(slot / 'assignment.json')
    check = next((item for item in task['verification'] if item['script'] == script), None)
    if check is None:
        raise ValueError(f'Verificação fora da atribuição: {script}')
    if (slot / 'receipt.json').exists():
        raise ValueError('A tarefa já tem recibo final.')
    project = slot / 'project'
    npm = shutil.which('npm.cmd' if os.name == 'nt' else 'npm')
    if not npm:
        raise ValueError('npm indisponível neste ambiente.')
    environment = os.environ.copy()
    environment.setdefault('NEXT_TELEMETRY_DISABLED', '1')
    for ancestor in project.parents:
        browser = ancestor / '.browser'
        if browser.is_dir():
            environment.setdefault('PLAYWRIGHT_BROWSERS_PATH', str(browser))
            break
    command = f'npm run {script}'
    started_at = now()
    revision = revision_of(inventory(project))
    exit_code, output = run_command([npm, 'run', script], project, environment)
    if revision != revision_of(inventory(project)):
        exit_code = exit_code or 2
        output += '\nA verificação alterou os arquivos da revisão. Restaure-os e repita o comando.\n'
    status = 'passed' if exit_code == 0 else 'failed'
    name = script.replace(':', '-')
    log = slot / 'checks' / f'{name}.log'
    log.write_text(f'$ {command}\nexit={exit_code}\n{output}', encoding='utf-8')
    write_json(slot / 'checks' / f'{name}.json', {
        **check, 'command': command, 'status': status, 'exit_code': exit_code,
        'evidence': f'checks/{log.name}', 'started_at': started_at, 'finished_at': now(), 'revision': revision,
    })
    print(log.read_text(encoding='utf-8'))
    return exit_code


def replace_file(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        temporary = Path(handle.name)
        try:
            handle.write(content)
            handle.close()
            temporary.replace(path)
        finally:
            handle.close()
            temporary.unlink(missing_ok=True)


def apply_files(destination, before, after, changes, shared):
    live = inventory(destination)
    for name in changes.keys() | set(shared):
        if live.get(name) != before.get(name):
            raise ValueError(f'O arquivo foi alterado após a atribuição: {name}')
    applied = []
    try:
        for name in changes:
            path = destination / name
            if name in after:
                replace_file(path, after[name])
            else:
                path.unlink()
            applied.append(name)
    except OSError:
        for name in reversed(applied):
            path = destination / name
            if name in before:
                replace_file(path, before[name])
            else:
                path.unlink()
        raise


def stage(run, task_id, proposal):
    slot = run / 'tasks' / task_key(task_id)
    with transaction(slot):
        task = read_json(slot / 'assignment.json')
        if (slot / 'receipt.json').exists():
            raise ValueError('A tarefa já tem recibo final.')
        payload = read_json(proposal)
        if payload['task_id'] != task['task_id']:
            raise ValueError('ID da proposta difere da atribuição.')
        project = slot / 'project'
        before = inventory(project)
        after = before.copy()
        owned = set(paths(task, 'owned_paths'))
        seen = set()
        for change in payload['changes']:
            name = relative_path(change['path'])
            if name in seen or name not in owned:
                raise ValueError(f'Arquivo repetido ou fora da atribuição: {name}')
            seen.add(name)
            content = change['content']
            if content is None:
                if name not in before:
                    raise ValueError(f'Arquivo a remover não existe: {name}')
                del after[name]
            elif isinstance(content, str):
                after[name] = content.encode('utf-8')
            else:
                raise ValueError(f'Conteúdo deve ser texto ou null: {name}')
        changes = dict(change_list(before, after))
        apply_files(project, before, after, changes, [])
    print(json.dumps(changes, ensure_ascii=False))


def accept(run, task_id):
    slot = run / 'tasks' / task_key(task_id)
    with transaction(run), transaction(slot):
        if (slot / 'receipt.json').exists():
            raise ValueError(f'Tarefa já aceita: {task_id}')
        task = read_json(slot / 'assignment.json')
        handoff = read_json(slot / 'handoff.json')
        before = inventory(slot / 'before')
        after = inventory(slot / 'project')
        changes = dict(change_list(before, after))
        checks = {}
        for record in (slot / 'checks').glob('*.json'):
            item = read_json(record)
            log = record.with_suffix('.log')
            header = f'$ {item["command"]}\nexit={item["exit_code"]}\n'
            if item['evidence'] != f'checks/{log.name}' or not log.read_text(encoding='utf-8').startswith(header):
                raise ValueError(f'Registro sem log correspondente: {record.name}')
            checks[item['command']] = item
        check_handoff(task, handoff, changes, checks, revision_of(after))
        (slot / 'diff.patch').write_text(diff_text(before, after, changes), encoding='utf-8', newline='')
        integrate = handoff['status'] in {'completed', 'partial'}
        receipt = {
            'task_id': task_id, 'status': handoff['status'], 'accepted_at': now(),
            'mode': read_json(slot / 'dispatch.json')['mode'], 'files': changes,
            'diff': 'diff.patch', 'handoff': 'handoff.json',
        }
        if integrate:
            apply_files(run / 'project', before, after, changes, paths(task, 'shared_paths'))
        try:
            write_json(slot / 'receipt.json', receipt)
        except OSError:
            if integrate:
                apply_files(run / 'project', after, before, changes, [])
            raise
    print(json.dumps(read_json(slot / 'receipt.json'), ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, required=True)
    subparsers = parser.add_subparsers(dest='action', required=True)
    init_parser = subparsers.add_parser('init')
    init_parser.add_argument('seed', type=Path)
    start_parser = subparsers.add_parser('start')
    start_parser.add_argument('task', type=Path)
    start_parser.add_argument('--mode', choices=['direct', 'delegated'], required=True)
    check_parser = subparsers.add_parser('check')
    check_parser.add_argument('task_id')
    check_parser.add_argument('script')
    stage_parser = subparsers.add_parser('stage')
    stage_parser.add_argument('task_id')
    stage_parser.add_argument('proposal', type=Path)
    subparsers.add_parser('accept').add_argument('task_id')
    args = parser.parse_args()
    run = args.run.resolve()
    try:
        if args.action == 'init':
            seed = args.seed.resolve(strict=True)
            if run.exists() or run.is_relative_to(seed) or not seed.is_dir():
                raise ValueError('Use um diretório de rodada novo, fora do projeto de origem.')
            files = inventory(seed)
            (run / 'tasks').mkdir(parents=True)
            save_files(run / 'project', files)
        elif args.action == 'start':
            start(run, args.task, args.mode)
        elif args.action == 'check':
            slot = run / 'tasks' / task_key(args.task_id)
            with transaction(slot):
                return run_check(slot, args.script)
        elif args.action == 'stage':
            stage(run, args.task_id, args.proposal)
        else:
            accept(run, args.task_id)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(2, f'{exc}\n')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
