# Integração com Codex

Peça a implementação diretamente como `frontend-code` com `$frontend-code`. Forneça a atribuição ou a especificação aprovada. O agente registra a saída do contrato comum e o diff associado ao ID. Para delegar, o orquestrador Codex reserva a unidade, envia a atribuição a um agente novo com o perfil `frontend-code`, recebe o handoff e valida a entrega com o mesmo ID. A delegação usa o recurso de subagentes do Codex.

O adaptador local requer Python 3.12 ou superior. Os comandos abaixo usam a raiz desta skill e a fixture como exemplo. Execute `npm ci --prefix evals/pilots` antes dos checks dos pilotos. Em outro projeto, disponibilize as dependências resolvidas para a cópia de execução. O adaptador registra checks npm. O contrato comum admite outras ferramentas.

```powershell
$rodada = 'evals/pilots/.runs/minha-rodada'
python scripts/codex_workflow.py --run $rodada init evals/pilots/vite
python scripts/codex_workflow.py --run $rodada start evals/pilots/tasks/VITE-01.json --mode delegated
```

`init` cria uma cópia de integração em `project/`. `start` imprime a pasta reservada em `tasks/<ID>/`, com uma cópia de execução em `project/` e o contrato em `assignment.json`. Envie ao subagente a instrução abaixo, com os caminhos resolvidos. Em uma sessão direta, use a mesma instrução sem `delegada` e reserve com `--mode direct` quando desejar o registro deste adaptador.

```text
Execute a tarefa frontend delegada como frontend-code usando $frontend-code.
Leia <raiz da skill>/SKILL.md. A entrada é <pasta da tarefa>/assignment.json.
Trabalhe em <pasta da tarefa>/project, com edição limitada à propriedade atribuída.
Rode as verificações atribuídas por codex_workflow.py check conforme a documentação.
Grave <pasta da tarefa>/handoff.json no contrato comum. Informe o ID e o caminho ao retornar.
```

O executor usa um comando por script atribuído. O adaptador executa `npm run <script>` na cópia da tarefa, grava código de saída, log e revisão verificada. Registre esse comando e a referência `checks/<script>.log` no JSON. O nome de arquivo troca `:` por `-`. Se o ambiente impedir a execução, registre o motivo e avance em verificações independentes.

```powershell
python scripts/codex_workflow.py --run $rodada check VITE-01 check:model
python scripts/codex_workflow.py --run $rodada check VITE-01 typecheck
python scripts/codex_workflow.py --run $rodada accept VITE-01
python scripts/codex_workflow.py --run $rodada start evals/pilots/tasks/VITE-02.json --mode delegated
```

Antes de `accept`, revise a fidelidade aos contratos de Produto e Design e as interfaces efetivamente usadas. `accept` valida o JSON contra a atribuição, os checks registrados na revisão final e a lista de arquivos alterados. Ele grava `diff.patch` e `receipt.json`. A cópia de integração recebe apenas as mudanças aceitas de `completed` ou `partial`. Só `completed` libera uma dependência integral. O recibo também registra `blocked` e `failed` para permitir rastrear pendências e falhas.

Faça reservas independentes no mesmo diretório de rodada e despache os subagentes antes de aguardar seus retornos. Cada unidade trabalha em sua própria cópia. Uma reserva conflitante é rejeitada antes do despacho. O orquestrador pode distribuir a cópia de integração após o aceite. A cópia original usada como fixture serve de entrada reproduzível. Ao começar outra rodada, use um diretório novo. Se encerrar a rodada com uma reserva sem recibo, mantenha a pasta como evidência e faça uma nova rodada para reatribuir.

Quando o Codex CLI estiver disponível para responder, mas o sandbox filho impedir o acesso aos arquivos, passe a skill, a atribuição e os arquivos necessários por entrada padrão em uma sessão `codex exec --sandbox read-only`. Solicite uma proposta JSON com `task_id` e `changes`. Cada mudança contém `path` e o `content` completo em UTF-8, ou `null` para remover. Rode `python scripts/codex_workflow.py --run $rodada stage <ID> <proposta.json>` para aplicar apenas os caminhos autorizados. Depois, execute `check` no host e devolva os logs ao agente para gerar o `handoff.json`. O orquestrador consome esse retorno com o mesmo `accept`.
