---
name: motion-implementation
description: "Use ao implementar, corrigir ou verificar animações web, motion sites e sites cinematográficos com especificação aprovada. Cobre scroll, transições, vídeo, Canvas/WebGL, acessibilidade, desempenho e ciclo de vida."
license: MIT
---

# Implementação de motion e cenas cinematográficas

Transforme o movimento aprovado em comportamento reproduzível no navegador. Use o storyboard, protótipo ou interface existente como fonte da sequência, dos gatilhos, das durações, da mídia e das variantes. Encaminhe decisões de direção criativa, coreografia e UI/UX a `frontend-autoral` pelo contrato da tarefa.

## Quando usar

Use ao construir, corrigir ou verificar animações, cenas controladas por rolagem, transições, reprodução de mídia sincronizada ou efeitos em Canvas/WebGL.

## Procedimento

1. **Mapeie cena e estados.** Identifique o estado inicial, o que inicia e encerra o efeito e o que acontece quando ele é interrompido ou invertido. Em uma correção, use o comportamento estabelecido. Se faltar uma decisão que muda a experiência, encaminhe o critério afetado e avance nos critérios independentes.
   *Pronto quando:* cada cena aponta para o critério, a fonte aprovada e os estados que a implementação deve cobrir.
2. **Escolha o mecanismo pela stack e pelo efeito aprovado.** Reaproveite convenções, tokens de timing e dependências do projeto. Use CSS para transições e keyframes locais, Web Animations API para controle programático simples e a biblioteca existente, como Motion ou GSAP, para sequências coordenadas. Confira suporte nos navegadores-alvo antes de depender de APIs como CSS Scroll-driven Animations e View Transitions. Se o efeito exigir dependência nova, proponha-a ao orquestrador com justificativa de compatibilidade e custo no bundle.
   *Pronto quando:* a implementação e o fallback cobrem os navegadores-alvo.
3. **Entregue o conteúdo primeiro.** Mantenha conteúdo, links e controles essenciais em HTML semântico e disponíveis enquanto a cena carrega ou falha. Em páginas com HTML pré-renderizado, preserve esse acesso antes da hidratação. Reserve espaço para vídeo, imagens e Canvas. Use o poster ou estado estático aprovado em falha de mídia, falta de suporte ou perda do contexto gráfico.
   *Pronto quando:* o carregamento e as falhas da cena preservam o acesso ao conteúdo e aos controles.
4. **Preserve navegação e acessibilidade.** Mantenha rolagem nativa, touch, teclado, foco, âncoras e histórico ao integrar pinning, parallax ou scrubbing. Respeite `prefers-reduced-motion` desde o estado inicial e quando a preferência mudar. Desative movimento não essencial na variante reduzida e preserve conteúdo, feedback e ações. Tire camadas decorativas da ordem de foco, disponibilize legendas ou alternativa quando a mídia informativa exigir e trate bloqueios de autoplay. Ofereça pausa, parada ou ocultação para movimento automático não essencial que dure mais de cinco segundos em paralelo com outro conteúdo. Confira os limites de flashes quando aplicáveis.
   *Pronto quando:* conteúdo, navegação e controles funcionam nas variantes normal e reduzida.
5. **Controle custo e ciclo de vida.** Prefira `transform` e `opacity` para efeitos compatíveis. Evite layout por frame e mantenha o progresso contínuo fora do estado de renderização do React. Adie mídia e módulos pesados de cenas abaixo da primeira dobra. Se o poster ou imagem for crítico para o LCP, trate-o como recurso inicial e confira a carga na rede. Suspenda loops e reprodução decorativa fora da cena e em abas ocultas. Na desmontagem ou troca de rota, cancele frames e timelines, remova listeners e observers e libere recursos gráficos. Em SSR, inicialize APIs do navegador no cliente e preserve o HTML esperado na hidratação.
   *Pronto quando:* cada recurso da cena tem condições claras de carregamento, execução e liberação.

## Verificação em navegador

Selecione cenários pela mudança. No resultado, vincule ao ID do requisito as decisões de carregamento e ciclo de vida e as observações obtidas. Informe navegador, viewport, preferência de movimento e cenário de falha quando relevantes. Uma observação do cenário correspondente é a evidência de um critério de comportamento em navegador. Registre o impacto dos cenários que ficaram sem execução.

| Mudança | O que observar |
| --- | --- |
| Qualquer animação | Estado antes da inicialização, execução normal e com movimento reduzido. Confira acesso ao conteúdo, foco, teclado e toque. |
| Scroll, pinning ou scrubbing | Rolagem direta e reversa, entrada e saída de cena, redimensionamento e viewport móvel. Confira âncoras e retorno pelo histórico em mudanças de rota. |
| Transição ou timeline | Entrada, saída, interrupção, repetição e remontagem. Ao voltar à rota, confira instância única e o destino do foco. |
| Vídeo, sequência de imagens ou Canvas/WebGL | Carregamento, mídia ou API indisponível e retorno de aba oculta. Confira o acesso às ações pelo fallback e a suspensão fora da cena. |
| Efeito com custo relevante | Compare carregamento e interação no navegador nas condições do projeto. Observe LCP, CLS e INP conforme o risco e investigue tarefas longas, layout repetido ou frames perdidos durante o efeito. |
