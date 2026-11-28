# Avaliação de frontend-code 3.1.0

A rodada de 28 de novembro de 2026 registrou oito execuções reais, com atribuição, diff, handoff e recibo por tarefa. A saída bruta foi mantida no ambiente de avaliação. Os comandos e os critérios de reprodução estão em [Pilotos](../evals/pilots/README.md) e [Casos comparados](../evals/casos.json).

| Cenário | Resultado observado |
| --- | --- |
| VITE-01 e VITE-02 | A produtora entregou o modelo tipado. A consumidora só iniciou após o aceite e passou em typecheck, build e Playwright. O navegador confirmou cores, raio, espaçamento, rótulo, foco e interação por teclado. |
| NEXT-01 | O navegador reproduziu o loading persistente. Uma mudança no temporizador restaurou a transição, preservando o export, a prop e o contrato visual. Typecheck, build e Playwright passaram. |
| NEXT-FAIL | O typecheck retornou TS2322 em arquivo excluído da atribuição. O resultado ficou `failed` e o diff ficou retido para diagnóstico. |
| PAR-A, PAR-B e PAR-COLLISION | As tarefas em arquivos disjuntos se sobrepuseram por 43,5 segundos e tiveram aceite `completed`. A reserva que repetia um arquivo foi recusada antes da edição. |
| DEC-BLOCKED e DEC-PARTIAL | A decisão de Design bloqueou o selo. A invocação direta concluiu e verificou a parte independente do aviso em `partial`. |

Os pilotos usaram Node 24.22.0, React e React DOM 19.2.8, TypeScript 5.9.3, Vite 7.3.8, Next 16.2.10 e Playwright 1.61.1. A execução direta passou a usar entrada padrão do Codex CLI quando o sandbox filho não pôde abrir o workspace. As verificações de navegador usaram loopback autorizado. O timeout inicial do teste Vite levou à correção e ao teste da captura de saída e do encerramento de processos no adaptador. [Lockfile](../evals/pilots/package-lock.json)

A avaliação comparativa executou três atribuições com a versão local 3.0.0 e as mesmas três com a 3.1.0. Os dez critérios de regressão passaram nas duas versões. Os seis critérios de rastreabilidade passaram na 3.1.0, que obteve 16/16. Os seis testes automatizados do adaptador passaram, e a auditoria da skill encontrou zero erros e zero avisos. A classificação de gatilhos foi simulada e passou de 15/16 para 16/16. [Metodologia](https://github.com/mandasTeam/skill-author/blob/main/skills/skill-author/SKILL.md)
