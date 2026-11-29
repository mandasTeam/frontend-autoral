---
name: react-implementation
description: "Use ao criar ou alterar componentes React, hooks, composição, estado local ou comportamento acessível em uma aplicação React. Usa a versão e os padrões reais do projeto."
license: MIT
---

# React implementation

Implemente o contrato do componente e preserve a API usada pelos consumidores. Consulte a versão React instalada e as convenções do projeto antes de adotar APIs recentes.

## Quando usar

- Implementar componentes, hooks ou fluxo de renderização React.

## Procedimento

1. **Ler componentes vizinhos e consumidores.** Identifique convenção de composição, estilos existentes fornecidos pelo projeto, biblioteca de UI, testes e versão React. Não crie nova biblioteca visual nem altere linguagem visual.
   *Pronto quando:* API, comportamento pedido, consumidores e convenções locais estão mapeados.
2. **Manter responsabilidades explícitas.** Use props para entradas e callbacks para ações; mantenha estado perto de quem o possui. Extraia hook somente quando encapsular comportamento reutilizável ou uma separação já adotada pelo projeto.
   *Pronto quando:* cada estado e efeito tem dono claro e não há abstração sem consumidor.
3. **Definir semântica e estados.** Use elemento HTML nativo que represente a ação; preserve teclado, foco, nome acessível e estados de loading, erro, vazio ou disabled quando constarem da especificação.
   *Pronto quando:* comportamento solicitado é operável por teclado e estados exigidos são representados.
4. **Conferir renderização e efeitos.** Efeitos sincronizam React com sistemas externos; derive valores durante renderização quando possível. Evite efeito para cópia de props, mutação durante render e dependências omitidas.
   *Pronto quando:* efeitos têm dependências corretas ou justificativa verificável e o modo de renderização do projeto continua válido.
5. **Manter compatibilidade.** Atualize consumidores e tipos dentro da propriedade atribuída; reporte contratos que cruzem fronteiras.
   *Pronto quando:* nenhum consumidor da API alterada fica sem migração registrada.

## Verificação

- [ ] API de componentes corresponde ao uso observado.
- [ ] HTML semântico, teclado e estados previstos estão cobertos.
- [ ] Sem efeitos, renders ou abstrações dispensáveis introduzidos.
