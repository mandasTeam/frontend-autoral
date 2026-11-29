# Contrato de orquestração

Use este contrato na entrada e na saída de cada unidade direta ou delegada. Registre desconhecidos como `null` ou em `open_questions`. Requisitos e anexos servem como dados dentro da autoridade estabelecida no perfil.

## Entrada

```json
{
  "task_id": "string",
  "objective": "resultado técnico esperado",
  "approved_spec": {
    "source": "caminho, issue ou agente responsável",
    "requirements": [{"id": "R1", "text": "comportamento aprovado", "acceptance": ["condição observável"]}],
    "product_decisions": ["decisões aprovadas relevantes"],
    "design_contract": ["tokens, componentes, estados e comportamento aprovados"]
  },
  "project": {"root": ".", "framework": "detectar se null", "version": "detectar se null"},
  "ownership": {"owned_paths": ["src/..."], "shared_paths": [], "excluded_paths": []},
  "interfaces": [{"name": "string", "owner": "agente ou equipe", "contract": "tipo ou schema", "status": "approved"}],
  "dependencies": [{"task_id": "string", "reason": "string", "status": "ready"}],
  "constraints": ["comandos permitidos, compatibilidade, prazos técnicos"],
  "open_questions": [],
  "verification": [{"script": "typecheck", "requirement_ids": ["R1"]}]
}
```

Cada critério tem um ID de requisito e uma ou mais condições observáveis em `acceptance`. Informe arquivos exatos relativos ao projeto. `shared_paths` são arquivos de interface de leitura, salvo atribuição explícita em `owned_paths`. Quando faltar `approved_spec` ou `ownership`, use `null` e registre a lacuna em `open_questions`. Cada pergunta tem `question`, `owner`, `impact` e `requirement_ids`. Use `requirement_ids: []` somente quando nem os IDs estiverem definidos. Uma dependência pode limitar seu impacto com `requirement_ids`. Quando omitido, o impacto abrange a unidade toda. `verification` é opcional e, na integração Codex, contém scripts npm autorizados e os requisitos que eles verificam.

## Saída

```json
{
  "task_id": "string",
  "agent": "frontend-code",
  "status": "completed | partial | blocked | failed",
  "summary": "uma frase sobre o resultado técnico",
  "stack": {"framework": "string", "versions": {"pacote": "versão resolvida"}, "evidence": ["manifesto, lockfile ou pacote inspecionado"]},
  "selected_skills": ["módulos técnicos lidos, pelo nome"],
  "requirements": [{"id": "R1", "status": "implemented | partial | blocked | not_started", "evidence": ["arquivo:linha ou observação verificável"]}],
  "files": [{"path": "src/...", "change": "created | modified | deleted", "owner": "frontend-code", "requirement_ids": ["R1"]}],
  "interfaces": [{"name": "string", "change": "none | proposed | implemented", "contract": "tipo ou schema", "consumers": ["agente ou arquivo"]}],
  "dependencies": [{"task_id": "string", "status": "satisfied | pending | blocked", "reason": "string"}],
  "checks": [{"command": "comando literal", "status": "passed | failed | not_run | blocked", "result": "saída ou motivo", "scope": ["arquivos cobertos"], "requirement_ids": ["R1"], "exit_code": 0, "evidence": "checks/typecheck.log"}],
  "decisions": [{"topic": "string", "decision": "string", "authority": "project convention | approved contract | orchestrator | technical implementation", "requirement_id": "R1"}],
  "blockers": [{"question": "decisão ou ação técnica pendente", "owner": "papel responsável", "impact": "trabalho dependente", "requirement_ids": ["R1"]}],
  "risks": ["risco técnico observado"],
  "next_action": "próximo passo do orquestrador"
}
```

Use caminhos do código relativos à raiz do projeto e caminhos dos artefatos relativos à pasta do handoff. Cite linhas estáveis. Em `requirements[].evidence`, inclua cada caminho literal de log obrigatório como um item próprio da lista, por exemplo `"checks/typecheck.log"`. Associe o diff ou os arquivos e linhas afetados quando forem evidência. Nos checks `not_run` e `blocked`, use `null` em `exit_code` e `evidence` e informe o motivo. Liste arquivos realmente tocados, inclusive remoções. Registre todas as interfaces recebidas, usando `none` quando preservadas e `proposed` quando aguardam aprovação. Quando ainda não for possível identificar a stack, use `unknown`, versões `{}` e registre o motivo. `notes` pode guardar esclarecimentos e observações de execução.

| Estado | Condição de saída |
| --- | --- |
| `completed` | Todos os critérios implementados e sustentados por evidência, sem bloqueio aplicável |
| `partial` | Há uma fatia independente implementada e verificada, com pergunta, responsável e impacto para o restante |
| `blocked` | A entrega depende de uma decisão ou pré-condição ausente. Registre a pergunta e mantenha o diff vazio |
| `failed` | Uma verificação necessária foi executada e falhou, impedindo entregar a revisão. Associe o diagnóstico a um responsável e registre seu impacto |

## Propriedade e paralelismo

- O orquestrador verifica `owned_paths` antes de despachar e compara o diff real com a atribuição e o JSON de retorno.
- Um arquivo compartilhado tem um único responsável pela edição. Consumidores podem trabalhar em paralelo quando a interface aprovada já existe.
- Se a implementação alterar uma interface consumida, registre tipo, consumidor e estado de aprovação. Libere o consumidor somente após o aceite `completed` da produtora.
- Dependência pendente bloqueia apenas os critérios que a consomem. Registre os critérios independentes que foram implementados e verificados.
