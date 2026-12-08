# frontend-autoral

O agente orquestrável de design de interface do time, com ficha em Markdown (contrato JSON de entrada e
saída com `status`, ferramentas com risco, limites e parada) e as skills que ele carrega.
Funcionam com qualquer orquestrador ou assistente que leia Markdown.

| Agente | Faz | Skills |
| --- | --- | --- |
| [`frontend-autoral`](agents/frontend-autoral.md) | Cria, redesenha e revisa sites e telas de app com direção de arte própria, UX e acessibilidade conferidas num navegador real; cria logo, ícone e favicon | [`frontend-autoral`](skills/frontend-autoral/SKILL.md) |

O `frontend-autoral` decide a aparência e o conteúdo. A implementação técnica em TypeScript,
React, Next.js e Vite é do agente [`frontend-code`](https://github.com/mandasTeam/frontend-code),
que mora no repositório próprio.

## Instalação num projeto

Requer Python 3.11+ e um clone deste repositório fora do projeto. As fichas em `agents/` são a fonte
única; os arquivos de Claude Code e Codex são gerados a partir delas.

```bash
git clone https://github.com/mandasTeam/frontend-autoral ../agentes/frontend-autoral
cd <raiz-do-projeto>
python ../agentes/frontend-autoral/tools/instalar.py . --plataforma claude   # ou codex, ou ambas
```

| Plataforma | Agente | Skills |
| --- | --- | --- |
| Claude Code | `.claude/agents/frontend-autoral.md` | `.claude/skills/frontend-autoral/` (com `references/`, `scripts/`, `vendor/`) |
| Codex | `.codex/agents/frontend-autoral.toml` | `.agents/skills/frontend-autoral/` |

- Instalação de usuário, para todos os projetos: `python tools/instalar.py ~ --plataforma ambas`.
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

> Num projeto com o fluxo do time ligado (`--fluxo-do-time`), a guarda só deixa criar subagente pelo
> caminho product-owner → devops → executores. Para rodar este agente sozinho ali, use
> `claude --agent frontend-autoral` (a sessão inteira vira o agente) ou um projeto sem a guarda; o pedido
> "crie um subagente do tipo frontend-autoral" só passa quando vem de quem pode chamá-lo.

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
└── frontend-autoral.md         ficha do agente de design: contrato, ferramentas, limites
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
evals/frontend-autoral/         casos do agente de design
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

O fluxo começa no **product-owner**, que fecha o escopo (o MVP) e manda o pacote ao **devops**. O
devops é o único que atribui tarefas aos executores (**frontend-autoral**, **frontend-code**,
**qa**) e devolve ao PO o relatório, que o PO aceita ou devolve. Cada agente roda no próprio
contexto: quem verifica não escreveu o código e quem aceita não fez a entrega.

```text
pessoa ─▶ product-owner ──pacote──▶ devops ──tarefa──▶ frontend-autoral
              ▲                       │    ──tarefa──▶ frontend-code
              └──────relatório────────┘    ──handoff─▶ qa (verifica o que o frontend-code fez)
```

### Instalar o time num projeto

```bash
for repo in product-owner devops-agent frontend-autoral frontend-code qa-agent; do
  git clone https://github.com/mandasTeam/$repo ../agentes/$repo
done
for repo in product-owner frontend-autoral frontend-code qa-agent; do
  python ../agentes/$repo/tools/instalar.py . --plataforma ambas
done
python ../agentes/devops-agent/tools/instalar.py . --plataforma ambas --fluxo-do-time
```

### Como o caminho é garantido

`--fluxo-do-time` instala uma guarda (`guarda_delegacao.py`, do devops-agent) como hook
`PreToolUse` na criação de subagentes. Ela lê quem chama e quem seria criado e nega, antes de o
subagente existir, qualquer par fora de `fluxo.json`. Em erro, ela nega (falha fechada).

| Quem chama | Pode criar |
| --- | --- |
| sessão principal sem agente | só `product-owner` |
| `product-owner` | só `devops` |
| `devops` | só `frontend-autoral`, `frontend-code`, `qa` |
| qualquer outro | ninguém |

- **Claude Code:** o instalador põe em `.claude/settings.json` o hook na ferramenta `Agent`,
  `"agent": "product-owner"` (toda sessão do projeto começa como o PO) e
  `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH=2` (PO → devops → executor; o executor não cria ninguém).
  Conferido no Claude Code 2.1.339: product-owner → qa, devops → product-owner e qa → devops foram
  negados pela guarda; product-owner → devops e devops → qa passaram.
- **Codex:** o instalador põe o hook na ferramenta `spawn_agent` em `.codex/hooks.json` e
  `[agents] max_depth = 3` em `.codex/config.toml` (sessão principal → PO → devops → executor). O
  Codex só roda hook de projeto depois que você o aprova: aprove o `guarda_delegacao.py` na
  primeira abertura. Formato conferido no código-fonte do Codex, **não executado** (o CLI do Codex
  não pôde ser instalado na sessão de validação).
- As skills instaladas só entram pelo agente dono delas: no Claude Code o `SKILL.md` instalado
  ganha `disable-model-invocation: true`, e no Codex a skill ganha `agents/openai.yaml` com
  `allow_implicit_invocation: false`. A sessão principal não carrega a skill do QA e "vira" o QA.

A guarda controla quem delega para quem; ela não impede uma sessão de editar arquivos por conta
própria. Por isso a sessão principal é o próprio PO, cuja ficha manda código, CI e deploy ao devops.

### Usar

**Claude Code:** abra o projeto (`claude`) e fale com o PO, que já é a sessão:

```text
Quero que o cardápio filtre os itens por categoria. Monte o MVP, mande ao devops e faça o aceite.
```

**Codex:** abra o projeto (`codex`) e peça à sessão para criar o PO:

```text
Crie um subagente do tipo product-owner e passe a ele: quero que o cardápio filtre os itens por categoria. Monte o MVP, mande ao devops e faça o aceite.
```

### Contratos entre os agentes

- PO → devops: o "Pacote de escopo" da ficha do PO, no campo `pacote` da entrada do devops.
- devops → frontend-code: a atribuição da ficha do frontend-code (`task_id` = T#, `approved_spec`
  com os critérios literais do pacote, `ownership`).
- devops → qa: a entrada da ficha do qa; o devops converte o handoff do frontend-code (acrescenta
  `"agent": "frontend-code"`, mapeia `ok` → `completed` e `parcial` → `partial`).
- devops → PO: o "Relatório" da ficha do PO em `resultado.mensagem`, com `destino: "product-owner"`.
- Toda chamada entre agentes leva o aviso "Chamada de orquestrador: responda só com o objeto JSON
  da seção Saída da sua ficha".

## Agentes vizinhos

README e arte de perfil do GitHub ficam com o
[`readme-designer`](https://github.com/mandasTeam/readme-designer); escopo de produto, com o
[`product-owner`](https://github.com/mandasTeam/product-owner); CI e deploy, com o
[`devops-agent`](https://github.com/mandasTeam/devops-agent).

## Licença

MIT. O código em `skills/frontend-autoral/vendor/` mantém a licença MIT dos autores originais
(ver `vendor/README.md`).
