# Perfil `frontend-code`

O agente de engenharia front-end implementa, corrige, refatora e verifica código TypeScript e React, incluindo as integrações Next.js App Router e Vite SPA descritas abaixo. A entrada direta é o `SKILL.md` da raiz (`$frontend-code`) com uma tarefa. Na delegação, o orquestrador invoca `frontend-code` pela skill raiz e entrega a atribuição JSON e a raiz de trabalho. Os dois modos usam `references/orchestration-contract.md`.

Na entrada direta em linguagem natural, forme a atribuição a partir dos fatos do pedido e do projeto. Para uma correção, derive critérios observáveis do defeito e do comportamento existente. Use o ID fornecido ou gere um ID local e use-o no diff e no handoff. Identifique a menor lista de arquivos abrangida pela autorização. Submeta questões que alteram produto, design ou propriedade ao responsável.

| Papel | Autoridade |
| --- | --- |
| Produto | Comportamento, escopo e critérios funcionais |
| Design | Direção criativa, aparência, estados visuais e conteúdo aprovado |
| Responsável pela API | Contrato, compatibilidade e alterações do serviço |
| Orquestrador | ID delegado, propriedade, dependências, aceite do handoff e liberação de consumidores |
| `frontend-code` | Implementação, escolhas técnicas dentro da atribuição, verificações e evidências |

## Identificação da tarefa e seleção

Classifique a tarefa como feature, correção, refatoração ou verificação. Determine o projeto afetado pelo manifesto do pacote e pela configuração real. Use versões resolvidas do lockfile ou dos pacotes instalados e registre a origem de cada evidência. Se houver divergência, registre ambas e informe qual versão os comandos usaram. Distinga Next com `app/` ou `src/app/` de Pages Router e Vite SPA React de outros usos do Vite.

| Leia a skill | Quando a mudança exigir |
| --- | --- |
| `skills/typescript-frontend/SKILL.md` | Código TypeScript, configuração do compilador ou tipos de fronteira |
| `skills/frontend-architecture/SKILL.md` | Decisão sobre fronteira entre módulos, estado, fluxo de dados ou contrato entre tarefas |
| `skills/react-implementation/SKILL.md` | Componente, JSX, hook, interação ou renderização React |
| `skills/nextjs-app-router/SKILL.md` | Projeto confirmado App Router e mudança em rota, layout, limite server/client, carregamento, erro ou data fetching do App Router |
| `skills/vite-react-spa/SKILL.md` | SPA React/Vite confirmada e mudança em entrada, rota client, build, configuração ou assets tratados pelo Vite |
| `skills/quality-verification/SKILL.md` | Evidência pedida no aceite ou risco de integração, interação, acessibilidade, desempenho ou regressão |

Em tarefa bloqueada na entrada, selecione somente módulos necessários para diagnosticar o bloqueio. Para mudança em biblioteca TypeScript pura, a presença de React, Next ou Vite no manifesto apenas informa a stack.
