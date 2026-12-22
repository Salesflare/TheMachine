---
title: Resumo semanal
area: weekly
summary: Resumo semanal de como sua Machine foi: tarefas, promessas, pessoas e projetos, e o que ela percebeu. Ativado por padrão.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: 557e58fdf70c3a2e
---
## O que inclui

- Precisa de você: promessas atrasadas feitas a você e suas próprias promessas atrasadas ou com vencimento nas próximas duas semanas. Com os objetivos ativados, também inclui um objetivo muito importante sem tarefas nas próximas 3 semanas, no máximo uma vez a cada duas semanas e, para o mesmo objetivo, no máximo uma vez a cada seis semanas.
- Próxima semana: suas reuniões (com um link quando a preparação estiver pronta), tarefas com vencimento e promessas que outras pessoas fizeram para esse período.
- O que mudou: quantas tarefas valeram a pena em comparação com a semana anterior, quantas vezes **Fazer** acertou de primeira, o que ela ajustou na sua forma de escrever e nos filtros, e quantos rascunhos foram enviados como estavam.
- Para a equipe da The Machine: aprendizados para compartilhar, se houver algum esperando por você. Veja [Compartilhar aprendizados com a equipe](share-learnings.md).
- Pessoas e projetos: projetos ganhando ou perdendo ritmo, quem chegou e quem anda sumido.
- Nos bastidores: quantos sinais ela verificou nesta semana e quantos ainda estão pendentes.
- No [Telegram](telegram.md), você recebe opções em mensagens separadas: uma fonte movimentada sem resultados (**Parar de verificar** ou **Continuar verificando**) e uma tarefa adiada mais de uma vez (**Não precisa**, **Fazer** ou **Manter**). Nada muda até você tocar em uma opção.

Se você parar de verificar um remetente de um sistema de e-mail, os relatórios de entrega dele não aparecem na sua Caixa de entrada nem nas tarefas. Sua Machine ainda identifica [endereços que rejeitaram mensagens](people.md#bounced), para que os follow-ups possam usar um endereço válido.

## Quando e onde

Por padrão, o resumo chega uma vez por semana, na sexta-feira, depois das 16h no seu fuso horário. Ele chega pelo [Telegram](telegram.md) ou como uma notificação intitulada "Sua semana" no [app para celular](phone-app.md) e no app do painel.

## Desativar

O resumo fica ativado por padrão. Desative-o em Configurações › Notificações, usando a opção **Resumo semanal**. Se você desativá-lo, ele continuará desativado. No seu próprio computador, você também pode definir `weekly_recap` em config.json: `enabled` como false com `chosen` como true e, opcionalmente, `weekday` (de 1 a 7, sexta-feira é 5) e `at` ("16:00"). Consulte o [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
