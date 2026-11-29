---
name: vite-react-spa
description: "Use numa SPA React cujo package e configuração confirmem Vite para alterar entrypoint, rotas client, build, assets ou configuração Vite."
license: MIT
---

# Vite React SPA

Preserve a execução como SPA e a configuração já instalada. Vite sozinho não decide roteamento, servidor ou persistência; cada dependência vem da estrutura e do contrato do projeto.

## Quando usar

- Alterar entrada, rotas client, build, assets ou configuração em uma SPA React com Vite confirmado no projeto.

Não use em Next.js ou React sem Vite.

## Procedimento

1. **Confirmar configuração.** Leia `vite.config.*`, `package.json`, lockfile, `index.html`, entrypoints e rotas. Registre versões e scripts.
   *Pronto quando:* entrypoint, base path, plugins e comandos são conhecidos.
2. **Preservar o modelo SPA.** Implemente roteamento, fallback e carregamento de assets através das dependências já presentes. Não adicione SSR, backend ou servidor sem contrato aprovado.
   *Pronto quando:* URLs afetadas e navegação client funcionam no modo configurado.
3. **Checar base e build.** Respeite base path, aliases e variáveis expostas pelo Vite; não coloque segredo em variável de build client. Use `vite build`/preview somente se os scripts do projeto autorizarem.
   *Pronto quando:* caminho dos assets e build relevante foram verificados ou bloqueios listados.

## Verificação

- [ ] URLs e assets usam a base configurada.
- [ ] Roteamento continua compatível com a SPA.
- [ ] Build disponível tem resultado registrado.
