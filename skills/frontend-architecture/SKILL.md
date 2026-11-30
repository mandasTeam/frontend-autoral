---
name: frontend-architecture
description: "Use ao decidir onde implementar uma mudança front-end, separar módulos, escolher estado ou definir fronteiras entre UI e dados. Adapta a arquitetura aos padrões que já existem e ao contrato aprovado."
license: MIT
---

# Arquitetura front-end

Escolha a menor mudança que respeita as fronteiras do projeto e os requisitos aprovados. Pastas, camadas e bibliotecas novas custam manutenção; só as introduza para resolver uma necessidade observada.

## Quando usar

- A tarefa cruza componentes, estado, rotas, cache, dados ou fronteiras de módulos.
- Uma refatoração muda dependências ou superfície pública.

## Procedimento

1. **Mapear o fluxo existente.** Siga a rota do dado desde entrada até renderização e mutação; leia exemplos próximos, aliases e dependências. Identifique o dono do estado e a superfície de importação.
   *Pronto quando:* o local da mudança e os consumidores diretos estão apontados por arquivo.
2. **Escolher a fronteira mínima.** Mantenha lógica de domínio independente de detalhes de UI quando isso simplificar testes ou reutilização real. Agrupe por feature se o repositório já agrupa assim; não imponha camadas universais, barrel files ou inversão de dependência sem benefício concreto.
   *Pronto quando:* cada módulo alterado tem responsabilidade e direção de dependência consistentes com o projeto.
3. **Preservar fonte de verdade.** Não duplique estado derivável. Use a estratégia de estado/cache já instalada e escreva estado remoto, formulário, URL e estado local em seus donos atuais, a menos que o requisito peça uma mudança aprovada.
   *Pronto quando:* cada estado novo tem um dono e sua persistência/derivação está explícita.
4. **Registrar interfaces e migração.** Para contratos consumidos, declare tipo, direção, compatibilidade e proprietário. Faça alteração aditiva ou coordenada; não renomeie exports usados fora da área atribuída sem planejar consumidores.
   *Pronto quando:* dependências entre arquivos estão cobertas pela lista de interfaces da resposta.

## Verificação

- [ ] A estrutura respeita o projeto encontrado.
- [ ] Nenhuma dependência ou camada nova ficou sem justificativa rastreável.
- [ ] Estado e interfaces têm fonte de verdade e proprietário.
