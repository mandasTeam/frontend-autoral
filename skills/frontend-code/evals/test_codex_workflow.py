import json
import os
from pathlib import Path
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))

from codex_workflow import accept, revision_of, run_command, stage, start, write_json
from frontend_contract import check_handoff, check_task


def pilot(task_id):
    path = ROOT / 'evals' / 'pilots' / 'tasks' / f'{task_id}.json'
    return path, json.loads(path.read_text(encoding='utf-8'))


class OrchestrationTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.run = Path(directory.name)
        (self.run / 'tasks').mkdir()
        (self.run / 'project' / 'src').mkdir(parents=True)
        (self.run / 'project' / 'src' / 'label.ts').write_text('initial\n', encoding='utf-8')

    def test_dependency_must_be_accepted_completed(self):
        task_file, _ = pilot('VITE-02')
        dependency = self.run / 'tasks' / 'VITE-01'
        dependency.mkdir()
        for status in ('failed', 'partial', 'blocked'):
            with self.subTest(status=status):
                write_json(dependency / 'receipt.json', {'status': status})
                with self.assertRaisesRegex(ValueError, 'Dependência sem aceite completed'):
                    start(self.run, task_file, 'delegated')
                self.assertFalse((self.run / 'tasks' / 'VITE-02').exists())
        write_json(dependency / 'receipt.json', {'status': 'completed'})
        start(self.run, task_file, 'delegated')
        assignment = self.run / 'tasks' / 'VITE-02' / 'assignment.json'
        self.assertEqual(json.loads(assignment.read_text(encoding='utf-8'))['dependencies'][0]['status'], 'ready')

    def test_collision_precedes_second_checkout(self):
        start(self.run, pilot('PAR-A')[0], 'delegated')
        start(self.run, pilot('PAR-B')[0], 'delegated')
        with self.assertRaisesRegex(ValueError, 'Colisão com PAR-A: src/label.ts'):
            start(self.run, pilot('PAR-COLLISION')[0], 'delegated')
        self.assertFalse((self.run / 'tasks' / 'PAR-COLLISION').exists())

    def test_stage_rejects_entire_proposal_when_one_path_is_unowned(self):
        start(self.run, pilot('PAR-A')[0], 'direct')
        slot = self.run / 'tasks' / 'PAR-A'
        proposal = slot / 'proposal.json'
        write_json(proposal, {'task_id': 'PAR-A', 'changes': [
            {'path': 'src/label.ts', 'content': 'approved\n'},
            {'path': 'src/main.tsx', 'content': 'unowned\n'},
        ]})
        with self.assertRaisesRegex(ValueError, 'fora da atribuição'):
            stage(self.run, 'PAR-A', proposal)
        self.assertEqual((slot / 'project' / 'src' / 'label.ts').read_text(encoding='utf-8'), 'initial\n')

    def test_accept_rejects_changed_unowned_file_even_if_omitted_from_handoff(self):
        start(self.run, pilot('DEC-BLOCKED')[0], 'delegated')
        slot = self.run / 'tasks' / 'DEC-BLOCKED'
        (slot / 'project' / 'src' / 'label.ts').write_text('unowned\n', encoding='utf-8')
        _, task = pilot('DEC-BLOCKED')
        handoff = self.handoff('DEC-BLOCKED', 'blocked')
        handoff['requirements'] = [{'id': 'BADGE', 'status': 'blocked', 'evidence': []}]
        handoff['blockers'] = task['open_questions']
        write_json(slot / 'handoff.json', handoff)
        with self.assertRaisesRegex(ValueError, 'Diff fora da atribuição'):
            accept(self.run, 'DEC-BLOCKED')
        self.assertFalse((slot / 'receipt.json').exists())
        self.assertEqual((self.run / 'project' / 'src' / 'label.ts').read_text(encoding='utf-8'), 'initial\n')

    def test_pass_from_old_revision_cannot_release_completed(self):
        _, task = pilot('PAR-A')
        check_task(task)
        handoff = self.handoff('PAR-A', 'completed')
        handoff['files'] = [{'path': 'src/label.ts', 'change': 'modified', 'owner': 'frontend-code',
                             'requirement_ids': ['LABEL']}]
        handoff['requirements'] = [{'id': 'LABEL', 'status': 'implemented',
                                    'evidence': ['checks/check-label.log', 'checks/typecheck.log']}]
        revision = revision_of({'src/label.ts': b'new'})
        executions = {}
        for script in ('check:label', 'typecheck'):
            name = script.replace(':', '-')
            check = {'command': f'npm run {script}', 'scope': ['src/label.ts'], 'status': 'passed',
                     'result': 'exit 0', 'evidence': f'checks/{name}.log', 'exit_code': 0, 'requirement_ids': ['LABEL']}
            handoff['checks'].append(check)
            executions[check['command']] = {**check, 'revision': revision}
        change = {'src/label.ts': 'modified'}
        check_handoff(task, handoff, change, executions, revision)
        with self.assertRaisesRegex(ValueError, 'na revisão entregue'):
            check_handoff(task, handoff, change, executions, revision_of({'src/label.ts': b'newer'}))

    def test_command_timeout_preserves_partial_output_and_exit_code(self):
        command = [sys.executable, '-c', 'import time; print("started", flush=True); time.sleep(20)']
        exit_code, output = run_command(command, self.run, os.environ.copy(), timeout=1)
        self.assertEqual(exit_code, 124)
        self.assertIn('started', output)
        self.assertIn('Tempo limite', output)

    @staticmethod
    def handoff(task_id, status):
        return {'task_id': task_id, 'agent': 'frontend-code', 'status': status, 'summary': 'Resultado.',
                'stack': {'framework': 'React com Vite', 'versions': {'vite': '7.3.8'}, 'evidence': ['package.json']},
                'selected_skills': [], 'risks': [], 'next_action': 'Consumir retorno.', 'requirements': [],
                'files': [], 'interfaces': [], 'dependencies': [], 'checks': [], 'decisions': [], 'blockers': []}


if __name__ == '__main__':
    unittest.main()
