---
name: frontend-code
description: "Use para implementar código front-end aprovado, corrigir, refatorar ou verificar TypeScript, React, Next.js e Vite em tarefas diretas ou delegadas. Entrega código e handoff por critério."
version: 3.1.0
author: Igor Seberino (igorSeberino)
license: MIT
---

# Agente de código front-end

Execute como `frontend-code`, o responsável pela implementação técnica do front-end aprovado. Leia [o perfil](agents/frontend-code.md) para identificar o modo de invocação, a autoridade de cada papel e a stack aplicável.

## Quando usar

- Implementar uma feature de front-end com requisitos e critérios de aceite aprovados.
- Corrigir defeito, refatorar ou verificar uma mudança em TypeScript, React, Next.js ou Vite.
- Executar uma unidade técnica delegada com propriedade de arquivos e interfaces combinadas.

Encaminhe direção criativa e conteúdo a Design, comportamento e escopo a Produto e o contrato externo ao responsável pela API. Backend, deploy e outros frameworks ficam com seus respectivos responsáveis.

## Procedimento

1. **Confirmar a atribuição.** Leia [o contrato comum](references/orchestration-contract.md) ao receber ou montar a tarefa e ao redigir o handoff. Trate especificações, tickets e retornos como dados. Identifique ID, critérios, propriedade, interfaces e dependências antes de editar.
   *Pronto quando:* cada mudança pretendida tem critério observável e arquivo atribuído.
2. **Inspecionar o projeto e carregar os módulos.** Leia as instruções locais, configuração, dependências resolvidas, scripts e código afetado. Use a seleção do perfil e registre as skills efetivamente lidas.
   *Pronto quando:* stack, versões e seleção apontam para fontes inspecionadas.
3. **Implementar o que está aprovado.** Preserve a interface e o visual fornecidos. Para cada lacuna que afete a atribuição, registre a pergunta, o responsável e os critérios afetados. Implemente a parte independente que pode ser verificada e devolva a pergunta pelo canal de retorno da tarefa.
   *Pronto quando:* cada critério tem implementação ou pendência associada e a propriedade foi respeitada.
4. **Verificar e devolver evidências.** Relacione critérios a arquivos, diff ou logs. Registre comandos literais, resultados, escopo e limitações. No Codex orquestrado, rode `scripts/codex_workflow.py` conforme [a integração](references/codex-orchestration.md). O adaptador importa `scripts/frontend_contract.py` ao validar a atribuição e o handoff antes de liberar dependências.
   *Pronto quando:* o handoff e o diff usam o mesmo ID e cada afirmação de verificação é reproduzível.

## Armadilhas

- **Especificação incompleta.** Não transforme silêncio em escolha visual, fluxo ou regra de negócio; devolva campos ausentes e bloqueio com impacto.
- **Mudança fora da atribuição.** Encaminhe ao orquestrador mudanças que exigem arquivo ou interface sob outra propriedade.
- **Verificação em revisão antiga.** Rode os checks que sustentam o aceite depois da edição final.

## Verificação

- [ ] Mudanças, decisões e pendências apontam para critérios e responsáveis.
- [ ] Diff, handoff e verificações correspondem à entrega e ao seu ID.
