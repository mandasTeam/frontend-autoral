---
name: quality-verification
description: "Use ao verificar uma mudança de front-end com acessibilidade, testes, desempenho ou revisão de diff, ou quando critérios de aceite especificarem evidência de qualidade."
license: MIT
---

# Front-end quality verification

Converta critérios de aceite em observações executáveis e reporte apenas o que foi observado. Distingua revisão de código, comando executado e comportamento visto em navegador.

## Quando usar

- O contrato pede testes, acessibilidade, desempenho, navegador ou revisão.
- A mudança afeta controles, formulários, renderização, carregamento ou comportamento crítico.
- A mudança afeta movimento. Use os [cenários de verificação de motion](../motion-implementation/SKILL.md#verificação-em-navegador) e relacione as observações aos critérios da atribuição.

## Procedimento

1. **Escolher verificações ligadas ao risco.** Leia scripts, configurações e testes existentes. Prefira comandos focados que cubram os arquivos alterados; não instale ferramenta ou dependência nova apenas para produzir um selo.
   *Pronto quando:* cada critério relevante tem verificação disponível ou lacuna documentada.
2. **Conferir comportamento e semântica.** Para interação, verifique HTML semântico, nome acessível, foco, teclado e estados aprovados. Use ferramenta automática existente como apoio, não como prova completa de acessibilidade.
   *Pronto quando:* critérios interativos e estados são avaliados com evidência identificável.
3. **Rodar e registrar.** Execute comandos pertinentes e copie resultado essencial, status e escopo. Para inspeção visual em navegador, use o contrato/design aprovado e avalie somente fidelidade e critérios observáveis; não proponha direção estética nova.
   *Pronto quando:* toda verificação tem comando ou método, resultado e escopo registrados.
4. **Separar falhas e limitações.** Relacione cada falha a arquivo/linha e critério. Marque ambientes indisponíveis, testes não executados e observações manuais como tais.
   *Pronto quando:* a resposta distingue defeito confirmado de verificação ausente.

## Verificação

- [ ] Verificações foram selecionadas pelo risco e pelos critérios.
- [ ] Resultado, escopo e limitações foram registrados como observados.
