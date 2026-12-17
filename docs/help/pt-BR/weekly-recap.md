---
title: Resumo semanal
area: weekly
summary: Uma vez por semana, veja como sua Machine foi: tarefas, promessas, pessoas e projetos, além do que ela percebeu. Ativado por padrão.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: fc1426c5d6d0ef50
---
## O que vem no resumo

- Precisa de você: promessas atrasadas feitas a você e suas próprias promessas atrasadas ou com vencimento nas próximas duas semanas. Com Metas ativadas, também aparece um objetivo muito importante sem tarefas em 3 semanas, no máximo a cada duas semanas, e o mesmo objetivo aparece no máximo a cada seis semanas.
- Próxima semana: suas reuniões (com um link quando a preparação estiver pronta), tarefas com vencimento e promessas que outras pessoas fizeram para esse período.
- O que mudou: quantas tarefas valeram a pena em comparação com a semana anterior, com que frequência **Fazer** acertou de primeira, o que ela ajustou na sua forma de escrever e nos filtros, e quantos rascunhos foram enviados como escritos.
- Para a equipe da The Machine: aprendizados para compartilhar, se houver algum esperando por você. Veja [Compartilhar aprendizados com a equipe](share-learnings.md).
- Pessoas e projetos: projetos ganhando ou perdendo força, quem chegou e quem ficou em silêncio.
- Nos bastidores: quantos sinais ela verificou nesta semana e quantos ainda estão esperando.
- No [Telegram](telegram.md), você recebe opções em mensagens separadas: uma fonte movimentada sem resultados (**Parar de verificar** ou **Continuar verificando**) e uma tarefa adiada mais de uma vez (**Não precisa**, **Fazer** ou **Manter**). Nada muda até você tocar em uma opção.

Se você parar de verificar o remetente de um sistema de e-mail, os relatórios de entrega dele deixam de aparecer na sua Caixa de entrada e nas tarefas. Sua Machine ainda percebe [endereços que não recebem mensagens](people.md#bounced), para que os follow-ups usem um endereço válido.

## Quando e onde

Por padrão, uma vez por semana, na sexta-feira depois das 16:00 no seu fuso horário. O resumo chega pelo [Telegram](telegram.md) ou como uma notificação com o título "Sua semana" no [app para celular](phone-app.md) e no app do painel. Também chega por e-mail quando o e-mail está ativado em **Resumo da manhã**, em Configurações › Notificações. Com o nível [Cuidadosa](security-levels.md) ou com **Texto nas notificações** desativado, o resumo não chega por e-mail.

## Desativar

O resumo vem ativado por padrão. Para desativá-lo, acesse Configurações › Notificações e desligue a opção **Resumo semanal**. Se você desativou, ela continua desativada. No seu próprio computador, também é possível definir `weekly_recap` em config.json: `enabled` false com `chosen` true e, se quiser, `weekday` (de 1 a 7, sexta-feira é 5) e `at` ("16:00"). Consulte o [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
