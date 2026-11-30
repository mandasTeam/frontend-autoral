---
name: nextjs-app-router
description: "Use em um projeto Next.js identificado que usa App Router para alterar segmentos, layouts, Server/Client Components, loading, error ou data fetching do App Router."
license: MIT
---

# Next.js App Router

Siga a versão instalada do Next.js e os limites server/client já adotados. App Router só é o modo correto quando `app/` e a dependência do projeto confirmarem essa arquitetura.

## Quando usar

- Alterar rota, layout ou carregamento em Next.js App Router.

Não use em Pages Router, Vite ou React sem Next.js.

## Procedimento

1. **Confirmar o modo e a versão.** Inspecione dependência, lockfile, estrutura `app/`, scripts e padrões locais. Não copie APIs de outra versão.
   *Pronto quando:* roteador, versão, runtime e comandos do projeto estão confirmados.
2. **Preservar o limite server/client.** Mantenha Server Components por padrão do App Router; adicione `'use client'` somente ao subárvore que exige interação, estado client ou API do navegador. Não passe valores não serializáveis através do limite.
   *Pronto quando:* cada fronteira client está justificada por requisito e props serializam.
3. **Usar convenções de segmento existentes.** Preserve `loading`, `error`, `not-found`, layouts, route handlers e políticas de cache existentes. Alteração de comportamento de cache precisa critério de aceite e versão conferidos.
   *Pronto quando:* navegação, erro e carregamento seguem o padrão local e os critérios aprovados.
4. **Verificar o build apropriado.** Use comandos declarados pelo projeto e registre execução; não troque framework nem configure deploy.
   *Pronto quando:* build ou verificação disponível foi executada ou seu bloqueio está descrito na resposta.

## Verificação

- [ ] App Router e APIs correspondem à versão instalada.
- [ ] Fronteiras server/client e estados do segmento seguem os critérios aprovados.
- [ ] Build ou verificação disponível tem resultado registrado.
