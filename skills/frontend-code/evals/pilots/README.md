# Pilotos de execução

Os projetos `vite/` e `next/` são estados iniciais reproduzíveis. O Vite começa sem o filtro. O Next contém a regressão no temporizador. `tasks/` contém as atribuições de entrada usadas na rodada e `variants/fixture-fault.ts` contém a falha deliberada do cenário NEXT-FAIL.

Use Node 22.18 ou superior, npm e Python 3.12 ou superior. Execute da raiz da skill.

```powershell
npm ci --prefix evals/pilots
$env:PLAYWRIGHT_BROWSERS_PATH = Join-Path (Resolve-Path evals/pilots) '.browser'
node evals/pilots/node_modules/playwright/cli.js install chromium --only-shell
python -B -m unittest discover -s evals -p 'test_codex_workflow.py'
```

O Playwright usa loopback nas portas 4379 e 4380. Reserve as rodadas no caminho `evals/pilots/.runs/` para as cópias encontrarem `node_modules` do piloto. Siga [Integração com Codex](../../references/codex-orchestration.md) para iniciar e aceitar cada cenário. Use rodadas novas para NEXT-01, NEXT-FAIL, decisões e paralelismo. Para NEXT-FAIL, copie `variants/fixture-fault.ts` para `project/app/fixture-fault.ts` dentro da rodada após `init` e antes de `start`.

O aceite VITE-01 precede VITE-02. Para o teste de colisão, reserve PAR-A e PAR-B, tente reservar PAR-COLLISION e somente então despache PAR-A e PAR-B. Veja os [resultados registrados](../../reports/avaliacao.md).
