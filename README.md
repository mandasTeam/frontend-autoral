# frontend-autoral

Dois agentes orquestráveis de front-end, cada um com ficha em Markdown (contrato JSON de entrada e
saída com `status`, ferramentas com risco, limites e parada) e as skills que ele carrega.
Funcionam com qualquer orquestrador ou assistente que leia Markdown.

| Agente | Faz | Skills |
| --- | --- | --- |
| [`frontend-autoral`](agents/frontend-autoral.md) | Cria, redesenha e revisa sites e telas de app com direção de arte própria, UX e acessibilidade conferidas num navegador real; cria logo, ícone e favicon | [`frontend-autoral`](skills/frontend-autoral/SKILL.md) |
| [`frontend-code`](agents/frontend-code.md) | Implementa, corrige, refatora e verifica código aprovado em TypeScript, React, Next.js App Router e Vite, só nos arquivos atribuídos, com evidência por critério | [`typescript-frontend`](skills/typescript-frontend/SKILL.md), [`frontend-architecture`](skills/frontend-architecture/SKILL.md), [`react-implementation`](skills/react-implementation/SKILL.md), [`nextjs-app-router`](skills/nextjs-app-router/SKILL.md), [`vite-react-spa`](skills/vite-react-spa/SKILL.md), [`quality-verification`](skills/quality-verification/SKILL.md) |

O `frontend-autoral` decide a aparência e o conteúdo; o `frontend-code` implementa o que foi
aprovado e devolve a Design (`frontend-autoral`) ou a Produto (`product-owner`) o que a
especificação não decide. Os pilotos de React/Vite e Next App Router estão em
[`evals/frontend-code/pilots/`](evals/frontend-code/pilots/README.md).

## Instalação num projeto

Requer Python 3.11+ e um clone deste repositório fora do projeto. As fichas em `agents/` são a fonte
única; os arquivos de Claude Code e Codex são gerados a partir delas.

```bash
git clone https://github.com/mandasTeam/frontend-autoral ../agentes/frontend-autoral
cd <raiz-do-projeto>
python ../agentes/frontend-autoral/tools/instalar.py . --plataforma claude --agente frontend-autoral   # ou codex, ou ambas
```

| Plataforma | Agente | Skills |
| --- | --- | --- |
| Claude Code | `.claude/agents/frontend-autoral.md` | `.claude/skills/frontend-autoral/` (com `references/`, `scripts/`, `vendor/`) |
| Codex | `.codex/agents/frontend-autoral.toml` | `.agents/skills/frontend-autoral/` |

- Sem `--agente`, o instalador põe também a cópia de `frontend-code` deste repositório. Ela é mais
  antiga que a do repositório [frontend-code](https://github.com/mandasTeam/frontend-code) (falta o
  módulo `motion-implementation` e `quality-verification` difere). Para o time, instale o
  `frontend-code` de lá; se as duas cópias disputarem o mesmo arquivo, o instalador para sem
  sobrescrever e lista os arquivos.
- Instalação de usuário, para todos os projetos: `python tools/instalar.py ~ --plataforma ambas --agente frontend-autoral`.
- No Codex, `.codex/agents/` só carrega em projeto confiável (`trust_level = "trusted"`).
- O inspetor precisa de Node 22+ e de um Chrome, Edge ou Chromium (veja [Requisitos do inspetor](#requisitos-do-inspetor)).

**Atualizar:** `git -C ../agentes/frontend-autoral pull` e o mesmo comando. Ele sobrescreve o que
instalou, apaga o que saiu do pacote e para diante de arquivo de outra origem (`--forcar`
sobrescreve). A lista fica em `.claude/.mandasteam/frontend-autoral.json` e `.codex/.mandasteam/frontend-autoral.json`.

Em um chat de texto sem suporte a agentes, envie a ficha, o conteúdo da skill e os dados da tarefa.

## Rodar só este agente

**Claude Code:**

```text
Use o subagente frontend-autoral para revisar a página inicial em http://localhost:5173 (código em ./src): devolva a tabela Onde | Antes | Depois | Por quê, sem alterar arquivos.
```

Também com `@"frontend-autoral (agent)"` ou `claude --agent frontend-autoral`.

**Codex:**

```text
Crie um subagente do tipo frontend-autoral e peça a ele: revisar a página inicial em http://localhost:5173 (código em ./src) ... (o mesmo pedido)
```

### Chamada de um orquestrador

Entrada e saída são as da [ficha](agents/frontend-autoral.md#entrada). Diga que a chamada é de
orquestrador para receber só o JSON.

```bash
ENTRADA='{"tarefa":"Criar a página inicial do cardápio da padaria","modo":"criar_pagina","projeto":".","stack":"HTML/CSS","conteudo":["cardapio.json","fotos/"],"contexto":"Público do bairro; abre às 7h."}'

claude -p --agent frontend-autoral --output-format json \
  "Chamada de orquestrador: responda só com o objeto JSON da seção Saída da sua ficha. Entrada: $ENTRADA" \
  | jq -r .result > saida.json

codex exec --output-last-message saida.json \
  "Crie um subagente do tipo frontend-autoral e repasse a entrada abaixo. Devolva só o JSON que ele responder. Entrada: $ENTRADA"
```

A saída traz `status`, `resultado` (`modo`, `direcao`, `arquivos`, `screenshots`, `portao`,
`achados`), `evidencias`, `pendencias` e `destino`. Com `destino: "frontend-code"`, o orquestrador
monta a atribuição do `frontend-code` com o `DESIGN.md` em `approved_spec.design_contract`; a ficha
não define essa conversão campo a campo, então ela fica com o orquestrador.

## Agente de design: frontend-autoral

Ensina o agente a criar, redesenhar e revisar sites e telas
com direção de arte própria para cada projeto, fundamentos de UI/UX e acessibilidade, sem a
cara de template gerado por IA. Também cria logo, ícone de app e favicon do projeto.

Reúne e reconcilia:

- a lista de clichês e o gosto do Igor (base da skill);
- a [taste-skill](https://github.com/leonxlnx/taste-skill): inventário do assunto, argumento,
  sorteio de composições estudadas em 247 sites premiados, frase da ideia, "coisa viva", imagens
  de acervos abertos, lint e inspetor em navegador real, crítica com tetos de nota;
- as [skills de Emil Kowalski](https://github.com/emilkowalski/skills)
  ([emilkowal.ski/skill](https://emilkowal.ski/skill)): animação, sensação de app no celular,
  dados de pior caso, revisão em tabela Antes/Depois;
- as [Leis de UX](https://lawsofux.com/), aplicadas e conferíveis;
- a [logo-design-skill](https://github.com/kaankiziltug/logo-design-skill): processo de logo e
  ícone, auditoria de SVG, exportação de favicon e ícones de app.

### Como funciona

1. **Entender o assunto:** produto, público, tarefa, página ou tela de app, conteúdo e imagens
   reais, e um inventário de 8 a 12 coisas que só este cliente tem.
2. **Escrever a direção de arte** num `DESIGN.md` antes de qualquer CSS: o argumento da página,
   o sorteio de composição (opcional), conceito, a frase da ideia ("Nesta página, X vira Y"), a
   coisa viva, paleta com contraste, tipografia, moldura, movimento, imagem e ícone. Depois, o
   teste do concorrente.
3. **Escrever o conteúdo** com trava de fatos e títulos que cabem em duas linhas.
4. **Construir parado:** tokens, hero, seções, imagens, coisa viva, estados, ícone próprio.
5. **Medir, olhar, corrigir:** lint + inspetor em 1440/768/390 px, 15 passadas nos screenshots,
   rubrica de 10 critérios com tetos, até 3 rodadas.
6. **Mover, só com função**, no padrão de Emil Kowalski.
7. **Conferir e relatar.**

Modos: **criar página**, **tela de app**, **evoluir**, **revisar** (tabela Onde/Antes/Depois/Por
quê), **ajuste pontual** e **ícone ou logo**.

### O que tem dentro

```
agents/
├── frontend-autoral.md         ficha do agente de design: contrato, ferramentas, limites
└── frontend-code.md            ficha do agente de código: contrato, ferramentas, limites
skills/frontend-autoral/
├── SKILL.md                    fluxo, modos, precedência entre as fontes, armadilhas
├── references/
│   ├── direcao.md              inventário, argumento, sorteio, frase da ideia, coisa viva, paleta, tipo
│   ├── cliches.md              o que não fazer, com as regras do inspetor; "remover não basta"
│   ├── copy.md                 argumento, títulos em 2 linhas, textos de interface em pt-BR
│   ├── oficio.md               tokens, tipografia, cor, moldura, composição, componentes, ajustes
│   ├── imagens.md              de onde tirar imagem, acervos abertos, recorte, tratamento, créditos
│   ├── ux.md                   acessibilidade, foco, formulários, estados, dados de pior caso
│   ├── leis-ux.md              as 30 leis de UX aplicadas, com conferência rápida
│   ├── movimento.md            animação e sensação de app (Emil Kowalski)
│   ├── icones.md               logo, ícone de app e favicon (logo-design-skill)
│   └── revisao.md              portão, 15 passadas, rubrica com tetos, relatório, modo revisar
├── assets/DESIGN.template.md   modelo da direção de arte
├── scripts/
│   ├── inspecionar.mjs         lint + inspetor em navegador real, com as regras da casa
│   ├── achar-chrome.mjs        acha Chrome/Edge/Chromium (inclusive o do Playwright)
│   └── shoot.mjs               screenshots leves com Playwright
└── vendor/                     taste-skill e logo-design (MIT), ver vendor/README.md
skills/<módulo técnico>/        as seis skills do frontend-code
evals/frontend-autoral/         casos do agente de design
evals/frontend-code/            casos, roteamento e pilotos do agente de código
```

### Requisitos do inspetor

Node 22+ e um Chrome, Edge ou Chromium para o inspetor; Python 3 para os scripts de ícone. Sem
navegador instalado, o Chromium do Playwright serve:

```bash
mkdir -p ~/.cache/frontend-autoral-shoot && cd ~/.cache/frontend-autoral-shoot
npm init -y && npm i playwright && npx playwright install chromium
node <clone>/skills/frontend-autoral/scripts/achar-chrome.mjs     # confere que achou
node <clone>/skills/frontend-autoral/scripts/inspecionar.mjs http://localhost:5173 --src ./src
```

Rodando como root (container, CI), o Chrome não abre sem `--no-sandbox` e o inspetor para com erro
ao lançar o navegador. Aponte `CHROME_PATH` para um wrapper, só nesses ambientes:

```bash
printf '#!/bin/sh\nexec "%s" --no-sandbox "$@"\n' "$(node <skill>/scripts/achar-chrome.mjs)" > /tmp/chrome-root.sh
chmod +x /tmp/chrome-root.sh
CHROME_PATH=/tmp/chrome-root.sh node <skill>/scripts/inspecionar.mjs http://localhost:5173 --src ./src
```

## Fluxo do time, cada agente no seu contexto

O ganho do time vem da independência: quem verifica não escreveu o código e quem aceita não fez a
entrega. Por isso cada papel roda como um agente separado, com o próprio contexto, e só o
orquestrador vê o conjunto. Instale cada agente a partir do próprio repositório no mesmo projeto:

```bash
for repo in devops-agent frontend-autoral frontend-code qa-agent; do
  git clone https://github.com/mandasTeam/$repo ../agentes/$repo
done
python ../agentes/devops-agent/tools/instalar.py . --plataforma ambas
python ../agentes/frontend-autoral/tools/instalar.py . --plataforma ambas --agente frontend-autoral
python ../agentes/frontend-code/tools/instalar.py . --plataforma ambas
python ../agentes/qa-agent/tools/instalar.py . --plataforma ambas
```

O `frontend-code` existe em dois repositórios com fichas diferentes; o comando acima instala o do
repositório próprio e só o `frontend-autoral` do outro. Se os dois tentarem pôr o mesmo arquivo, o
instalador para sem sobrescrever. O `product-owner` ainda não tem instalador: copie a ficha e as
skills `po-*` à mão nas mesmas pastas (`.claude/agents/`, `.claude/skills/`, `.codex/agents/`,
`.agents/skills/`) até o repositório dele ganhar os adaptadores.

O orquestrador é a sessão principal do Claude Code ou do Codex (ou um script com `claude -p` /
`codex exec`). Ele não faz o trabalho dos agentes: monta a entrada de cada um, chama, valida o JSON
de saída e decide o próximo passo pelo `status` e pelo `destino`.

| Etapa | Agente | Recebe | Devolve | Próximo passo |
| --- | --- | --- | --- | --- |
| 1 | `product-owner` | pedido do solicitante | especificação com requisitos e critérios de aceite | aprovada → 2 |
| 2 | `devops` | especificação, repositório, referência | ambiente, branch, CI e gates prontos; pendências | `ok` → 3 |
| 3a | `frontend-autoral` | tarefa visual, conteúdo real | `DESIGN.md`, interface, screenshots, portão | `destino: frontend-code` → 3b |
| 3b | `frontend-code` | `approved_spec`, `ownership`, `design_contract` | diff por arquivo, `checks`, `requirements` | `ok`/`parcial` → 4 |
| 4 | `qa` | `approved_spec`, `project`, `ownership.test_paths`, handoffs da etapa 3 | veredito por critério e gate | `reprovado` → volta a 3b com `rodada + 1`; `aprovado` → 5 |
| 5 | `product-owner` | especificação + relatório do QA | aceite ou recusa por critério | fim, ou nova rodada |

As linhas do `product-owner` não foram conferidas com a ficha dele nesta revisão (o repositório não
estava acessível); confira o contrato em [product-owner](https://github.com/mandasTeam/product-owner).

Regras do orquestrador:

- Uma chamada nova por etapa, sem reaproveitar a conversa de outro agente. No Claude Code, cada
  subagente já roda em contexto próprio; com `claude -p`/`codex exec`, cada comando é um processo.
- Diga sempre que a chamada é de orquestrador e peça só o JSON da seção Saída: sem isso, as fichas
  respondem em prosa, porque o mesmo agente atende pessoas em chat.
- Passe adiante só os campos do contrato. O QA não recebe a conversa do frontend-code, só o handoff.
- O QA não lembra de rodadas anteriores: o orquestrador manda `rodada`, `max_rodadas` e `historico`.
- `escalar` e `destino: humano` param o fluxo até uma pessoa decidir.

Lacunas conhecidas entre os contratos (abertas para decisão, não resolvidas aqui): as fichas do QA e
do frontend-code tratam o DevOps como orquestrador, mas a ficha do DevOps não descreve distribuir
tarefas; o QA espera o handoff do frontend-code com `agent` e estados `completed/partial`, e a ficha
atual do frontend-code devolve o envelope com `status: ok | parcial` e sem `agent`. Até a decisão, o
orquestrador acrescenta `"agent": "frontend-code"` ao handoff que repassa ao QA e trata `ok` como
`completed` e `parcial` como `partial`.

## Agentes vizinhos

README e arte de perfil do GitHub ficam com o
[`readme-designer`](https://github.com/mandasTeam/readme-designer); escopo de produto, com o
[`product-owner`](https://github.com/mandasTeam/product-owner); CI e deploy, com o
[`devops-agent`](https://github.com/mandasTeam/devops-agent).

## Licença

MIT. O código em `skills/frontend-autoral/vendor/` mantém a licença MIT dos autores originais
(ver `vendor/README.md`).
