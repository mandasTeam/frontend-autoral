---
name: typescript-frontend
description: "Use ao alterar TypeScript em um front-end existente, incluindo tipos de domínio, narrowing, generics, configuração do compilador e contratos entre módulos. Mantém os tipos alinhados com o runtime e com a versão instalada."
license: MIT
---

# TypeScript front-end

Tipo é contrato estático; valide separadamente qualquer dado que cruza a fronteira do processo. Siga a versão e o `tsconfig` do projeto, pois opções e APIs variam entre projetos.

## Quando usar

- Implementar ou revisar código `.ts`/`.tsx`, tipos públicos, formulários ou dados de API no front-end.

Não use para definir arquitetura de produto, copy ou aparência.

## Procedimento

1. **Inspecionar o contrato instalado.** Leia `package.json`, lockfile, `tsconfig`, tipos existentes e ferramenta de build. Preserve `strict`, alias e convenções atuais; não altere configuração de compilador sem requisito ou erro reproduzível.
   *Pronto quando:* versão, modo de módulo, opções estritas e comando de tipos estão identificados.
2. **Modelar os estados possíveis.** Use unions discriminadas para estados mutuamente exclusivos, narrowing após validação e tipos de domínio próximos ao módulo dono. Evite `any`, casts duplos e campos opcionais usados como substituto de estados distintos.
   *Pronto quando:* cada estado aceito tem tipo explícito e cada acesso depende de narrowing verificável.
3. **Validar fronteiras de runtime.** Trate JSON, storage, query params, mensagens e respostas remotas como `unknown`; aplique validador que já exista no projeto ou validação local tipada. Tipos de compilação não provam formato em runtime.
   *Pronto quando:* entradas externas inválidas têm caminho observável e não são aceitas apenas por cast.
4. **Verificar contratos consumidos.** Mantenha tipos exportados mínimos e compatíveis com consumidores. Prefira tipos derivados de schema ou função fonte quando o projeto já usa esse padrão.
   *Pronto quando:* consumidores e alterações de compatibilidade estão registrados na resposta.

## Verificação

- [ ] Tipos seguem opções e versão observadas.
- [ ] Fronteiras externas têm validação em runtime onde o dado não é confiável.
- [ ] Não há `any` ou cast que esconda incompatibilidade introduzida.
- [ ] Comando de tipos existente foi executado ou marcado na resposta como não executado.
