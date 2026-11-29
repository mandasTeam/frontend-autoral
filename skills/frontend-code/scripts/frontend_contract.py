"""Validate the common task and handoff used by the Codex adapter."""

from pathlib import PurePosixPath
import re


SKILLS = {
    'typescript-frontend', 'frontend-architecture', 'react-implementation',
    'nextjs-app-router', 'vite-react-spa', 'quality-verification',
}
WINDOWS_RESERVED = re.compile(r'(?i)(con|prn|aux|nul|com[1-9¹²³]|lpt[1-9¹²³])(?:\..*)?$')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def task_key(value):
    require(isinstance(value, str) and re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}', value), 'ID inválido.')
    require(not WINDOWS_RESERVED.fullmatch(value), f'ID reservado: {value}')
    return value.upper()


def relative_path(value):
    require(isinstance(value, str) and not re.search(r'[\\:<>"|?*\x00-\x1f]', value), f'Caminho inválido: {value}')
    parts = value.split('/')
    require(all(part and part not in {'.', '..'} and not part.endswith((' ', '.'))
                and not WINDOWS_RESERVED.fullmatch(part) for part in parts), f'Caminho inválido: {value}')
    return PurePosixPath(value).as_posix()


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def strings(values):
    return isinstance(values, list) and all(nonempty(value) for value in values)


def indexed(items, key):
    require(isinstance(items, list), f'Esperada uma lista com {key}.')
    result = {}
    for item in items:
        name = item[key]
        require(nonempty(name) and name not in result, f'{key} ausente ou repetido: {name}')
        result[name] = item
    return result


def approved_requirements(task):
    return indexed((task['approved_spec'] or {}).get('requirements', []), 'id')


def paths(task, field):
    return (task['ownership'] or {}).get(field, [])


def check_task(task):
    task_key(task['task_id'])
    require(nonempty(task['objective']), 'Informe o objetivo técnico.')
    require(nonempty(task['project']['root']), 'Informe a raiz do projeto.')
    declared = approved_requirements(task)
    if task['approved_spec'] is not None:
        spec = task['approved_spec']
        require(nonempty(spec['source']) and strings(spec['product_decisions']) and strings(spec['design_contract']),
                'Origem ou decisões aprovadas inválidas.')
        for item in declared.values():
            require(nonempty(item['text']) and strings(item['acceptance']) and item['acceptance'],
                    f'Faltam critérios verificáveis em {item["id"]}.')
    owned = [relative_path(value).casefold() for value in paths(task, 'owned_paths')]
    for field in ('shared_paths', 'excluded_paths'):
        other = {relative_path(value).casefold() for value in paths(task, field)}
        if field == 'excluded_paths':
            require(not set(owned) & other, 'Arquivo atribuído também consta como excluído.')
    require(len(owned) == len(set(owned)), 'Arquivo atribuído mais de uma vez.')
    require(isinstance(task['open_questions'], list) and strings(task['constraints']), 'Perguntas ou restrições inválidas.')
    for question in task['open_questions']:
        check_blocker(question, declared)
    require((declared and task['ownership'] is not None) or task['open_questions'],
            'Registre uma pergunta responsável para cada pré-condição ausente.')
    for interface in indexed(task['interfaces'], 'name').values():
        require(nonempty(interface['owner']) and (nonempty(interface['contract']) or interface['contract'] is None)
                and interface['status'] in {'approved', 'proposed', 'pending'}, 'Interface inválida.')
    dependencies = indexed(task['dependencies'], 'task_id')
    keys = {task_key(value) for value in dependencies}
    require(task_key(task['task_id']) not in keys and len(keys) == len(dependencies), 'Dependência própria ou duplicada.')
    for dependency in dependencies.values():
        require(dependency['status'] in {'ready', 'pending', 'blocked'} and nonempty(dependency['reason']), 'Dependência inválida.')
        require(set(dependency.get('requirement_ids', [])) <= declared.keys(), 'Dependência com critério desconhecido.')
    verification = indexed(task.get('verification', []), 'script')
    task.setdefault('verification', [])
    require(len({name.replace(':', '-').casefold() for name in verification}) == len(verification), 'Verificações com mesmo nome de arquivo.')
    for script, check in verification.items():
        require(re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9:_-]{0,63}', script), f'Script npm inválido: {script}')
        require(strings(check['requirement_ids']) and set(check['requirement_ids']) <= declared.keys()
                and check['requirement_ids'], f'Verificação sem critério válido: {script}')


def check_blocker(blocker, declared):
    require(all(nonempty(blocker[key]) for key in ('question', 'owner', 'impact')), 'Bloqueio sem pergunta, dono ou impacto.')
    ids = blocker['requirement_ids']
    require(strings(ids) and set(ids) <= declared.keys() and (not declared or ids), 'Bloqueio com critério inválido.')


def check_handoff(task, handoff, changes, executions, revision=None):
    require(handoff['task_id'] == task['task_id'], 'ID do handoff difere da atribuição.')
    require(handoff['agent'] == 'frontend-code' and nonempty(handoff['summary']), 'Identidade ou resumo inválido.')
    stack = handoff['stack']
    require(isinstance(stack['versions'], dict) and all(nonempty(value) for value in stack['versions'].values())
            and nonempty(stack['framework']) and strings(stack['evidence']), 'Stack ou versões inválidas.')
    selected = handoff['selected_skills']
    require(strings(selected) and len(set(selected)) == len(selected) and set(selected) <= SKILLS, 'Seleção de skills inválida.')
    require(strings(handoff['risks']) and nonempty(handoff['next_action']), 'Riscos ou próximo passo inválidos.')
    declared = approved_requirements(task)
    requirements = indexed(handoff['requirements'], 'id')
    require(requirements.keys() == declared.keys(), 'Critérios do handoff diferem da atribuição.')
    for item in requirements.values():
        require(item['status'] in {'implemented', 'partial', 'blocked', 'not_started'} and strings(item['evidence']),
                f'Critério inválido: {item["id"]}')
    implemented = {key for key, item in requirements.items() if item['status'] == 'implemented'}
    blockers = handoff['blockers']
    for blocker in blockers:
        check_blocker(blocker, declared)
    for question in task['open_questions']:
        require(any(all(blocker[key] == question[key] for key in ('question', 'owner', 'requirement_ids'))
                    for blocker in blockers), f'Pergunta pendente ausente: {question["question"]}')
    affected = {key for blocker in blockers for key in blocker['requirement_ids']}
    require(not affected & implemented, 'Critério bloqueado foi marcado como implementado.')
    require(all(key in affected for key, item in requirements.items() if item['status'] in {'blocked', 'partial'}),
            'Critério pendente sem dono e impacto.')

    owned = set(paths(task, 'owned_paths'))
    require(changes.keys() <= owned, f'Diff fora da atribuição: {sorted(changes.keys() - owned)}')
    files = indexed(handoff['files'], 'path')
    require(files.keys() == changes.keys(), 'O handoff diverge dos arquivos alterados.')
    for path, item in files.items():
        require(item['change'] == changes[path] and item['owner'] == handoff['agent'], f'Tipo ou dono do diff inválido: {path}')
        ids = item['requirement_ids']
        require(strings(ids) and ids and set(ids) <= declared.keys(), f'Arquivo sem critério válido: {path}')

    expected_interfaces = indexed(task['interfaces'], 'name')
    interfaces = indexed(handoff['interfaces'], 'name')
    require(interfaces.keys() == expected_interfaces.keys(), 'Interfaces do handoff diferem da atribuição.')
    for name, item in interfaces.items():
        source = expected_interfaces[name]
        require(item['change'] in {'none', 'implemented', 'proposed'} and strings(item['consumers']), 'Interface de saída inválida.')
        if item['change'] != 'proposed':
            require(item['contract'] == source['contract'], f'Contrato modificado fora da aprovação: {name}')
        if item['change'] == 'implemented':
            require(source['status'] == 'approved', f'Interface sem aprovação: {name}')

    expected_dependencies = indexed(task['dependencies'], 'task_id')
    dependencies = indexed(handoff['dependencies'], 'task_id')
    require(dependencies.keys() == expected_dependencies.keys(), 'Dependências do handoff diferem da atribuição.')
    for key, item in dependencies.items():
        dependency = expected_dependencies[key]
        expected = 'satisfied' if dependency['status'] == 'ready' else dependency['status']
        require(item['status'] == expected and nonempty(item['reason']), f'Dependência com estado incorreto: {key}')
        if expected != 'satisfied':
            require(set(dependency.get('requirement_ids', declared)) <= affected, f'Dependência pendente sem bloqueio: {key}')

    checks = indexed(handoff['checks'], 'command')
    expected_checks = {f'npm run {check["script"]}': check for check in task['verification']}
    require(expected_checks.keys() <= checks.keys(), 'Verificação atribuída ausente do handoff.')
    require(executions.keys() <= checks.keys(), 'Comando registrado pelo executor foi omitido.')
    for command, item in checks.items():
        status = item['status']
        observed = executions.get(command)
        require(nonempty(item['result']) and strings(item['scope']) and strings(item['requirement_ids'])
                and set(item['requirement_ids']) <= declared.keys(), f'Verificação sem escopo ou resultado: {command}')
        if command in expected_checks:
            require(set(item['requirement_ids']) == set(expected_checks[command]['requirement_ids']), f'Critério incorreto: {command}')
        if status in {'passed', 'failed'}:
            require(observed and status == observed['status'] and item['exit_code'] == observed['exit_code']
                    and item['evidence'] == observed['evidence'] and (revision is None or revision == observed['revision']),
                    f'Resultado sem registro do comando na revisão entregue: {command}')
        else:
            require(status in {'not_run', 'blocked'} and item['exit_code'] is None and item['evidence'] is None and not observed,
                    f'Resultado não executado incoerente: {command}')
    for key in implemented:
        item = requirements[key]
        related = [checks[command] for command, check in expected_checks.items() if key in check['requirement_ids']]
        require(all(check['status'] == 'passed' and check['evidence'] in item['evidence'] for check in related),
                f'Critério sem evidência das verificações atribuídas: {key}')
        require(item['evidence'] and (related or any(key in file['requirement_ids'] for file in files.values())),
                f'Critério implementado sem evidência verificável: {key}')

    for decision in handoff['decisions']:
        require(decision['authority'] in {'project convention', 'approved contract', 'orchestrator', 'technical implementation'}
                and nonempty(decision['topic']) and nonempty(decision['decision']) and decision['requirement_id'] in declared,
                'Decisão sem autoridade ou critério válido.')
    status = handoff['status']
    require(status in {'completed', 'partial', 'blocked', 'failed'}, 'Status do handoff inválido.')
    if status == 'completed':
        require(declared and implemented == declared.keys() and not blockers and task['ownership'] is not None
                and all(item['status'] == 'satisfied' for item in dependencies.values())
                and all(item['change'] != 'proposed' for item in interfaces.values()), 'Completed sem aceite integral.')
    elif status == 'partial':
        require(implemented and implemented < declared.keys() and blockers and task['ownership'] is not None
                and declared.keys() - implemented <= affected
                and all(set(item['requirement_ids']) <= implemented for item in files.values()), 'Partial sem fatia independente comprovada.')
    elif status == 'blocked':
        require(blockers and not implemented and not changes and declared.keys() <= affected,
                'Blocked com edição ou sem decisão pendente para toda a atribuição.')
    else:
        require(any(item['status'] == 'failed' for item in checks.values()) and blockers,
                'Failed exige falha técnica executada com dono e impacto.')
