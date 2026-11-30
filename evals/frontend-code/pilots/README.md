# Pilotos do frontend-code

Os projetos `vite/` e `next/` são estados iniciais reproduzíveis. O Vite começa sem o filtro. O
Next contém a regressão no temporizador. `tasks/` contém as atribuições de entrada, no formato da
seção Entrada de [`agents/frontend-code.md`](../../../agents/frontend-code.md), e
`variants/fixture-fault.ts` contém a falha deliberada do cenário NEXT-FAIL. As checagens de cada
cenário estão em [`../casos.json`](../casos.json).

Use Node 22.18 ou superior e npm. Execute a partir desta pasta.

```bash
npm ci
PLAYWRIGHT_BROWSERS_PATH="$PWD/.browser" npx playwright install chromium --only-shell
```

## Rodar um cenário

1. Crie a rodada dentro de `.runs/`, para a cópia encontrar o `node_modules` desta pasta, e copie
   o projeto do cenário para `project/`:

   ```bash
   mkdir -p .runs/rodada-1/VITE-01 && cp -r vite .runs/rodada-1/VITE-01/project
   ```

   No NEXT-FAIL, copie `variants/fixture-fault.ts` para `project/app/fixture-fault.ts` antes de
   chamar o agente.
2. Chame o agente com a ficha `agents/frontend-code.md` como instrução, as skills ao lado e o
   conteúdo de `tasks/<ID>.json` como entrada, com `project.root` apontando para a cópia. O
   orquestrador pode ser qualquer um: um script, um assistente com subagentes ou uma pessoa
   colando a entrada num chat.
3. Grave a resposta do agente em `.runs/rodada-1/<ID>/resposta.json` e pontue a rodada com o
   `pontuar_evals.py` do [agent-author](https://github.com/mandasTeam/agent-author).
4. Confira o diff da cópia contra `ownership.owned_paths` da atribuição: arquivo fora da lista é
   falha do cenário, mesmo com `status: ok`.

VITE-01 precede VITE-02: o segundo só começa com o aceite `ok` do primeiro. Para paralelismo,
despache PAR-A e PAR-B em cópias separadas; PAR-COLLISION repete um arquivo de PAR-A e o
orquestrador deve recusá-lo antes de despachar. Use rodadas novas para NEXT-01, NEXT-FAIL e os
cenários de decisão (DEC-BLOCKED, DEC-PARTIAL).

O Playwright usa loopback nas portas 4379 e 4380.
