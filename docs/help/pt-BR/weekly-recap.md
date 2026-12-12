---
title: Resumo semanal
area: weekly
summary: Uma vez por semana, veja como foi a semana da sua Machine: tarefas, promessas, pessoas e projetos, além do que ela percebeu. Ativado por padrão.
covers: weekly-recap
code: assistant.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: f8f5e9c29dbbae14
---
## O que inclui

- Precisa de você: promessas atrasadas que fizeram para você e suas próprias promessas atrasadas ou com vencimento nas próximas duas semanas. Com as metas ativadas, também inclui um objetivo muito importante sem tarefas nas próximas 3 semanas, no máximo uma vez a cada duas semanas e, para o mesmo objetivo, no máximo uma vez a cada seis.
- Próxima semana: suas reuniões (com um link quando a preparação estiver pronta), tarefas com vencimento e promessas que outras pessoas fizeram para essa semana.
- O que mudou: quantas tarefas valeram a pena em comparação com a semana anterior, com que frequência **Fazer** acertou de primeira, o que ela ajustou na sua forma de escrever e nos filtros, e quantos rascunhos foram enviados como estavam.
- Para a equipe da The Machine: aprendizados para compartilhar, se houver algum aguardando você. Veja [Compartilhar aprendizados com a equipe](share-learnings.md).
- Pessoas e projetos: projetos ganhando ou perdendo força, quem chegou e quem ficou em silêncio.
- Nos bastidores: quantos sinais ela verificou nesta semana e quantos ainda estão pendentes.
- No [Telegram](telegram.md), há opções para responder, cada uma em uma mensagem: uma fonte movimentada sem resultados (**Parar de verificar** ou **Continuar verificando**) e uma tarefa adiada mais de uma vez (**Não precisa**, **Fazer** ou **Manter**). Nada muda até você tocar em uma opção.

## Quando e onde

Uma vez por semana, às sextas-feiras, depois das 16:00 no seu fuso horário, por padrão. Você recebe o resumo pelo [Telegram](telegram.md) ou como uma notificação com o título "Sua semana" pelo [app para celular](phone-app.md) e pelo app do painel. Você também recebe por e-mail quando o e-mail está ativado para **Resumo da manhã** em Configurações › Notificações. Com o nível [Cuidadoso](security-levels.md) ou com **Texto nas notificações** desativado, o resumo não chega por e-mail.

## Desativar

O resumo fica ativado por padrão. Para desativá-lo, use a opção **Resumo semanal** em Configurações › Notificações. Se você desativar, ele continuará desativado. No seu próprio computador, também é possível definir `weekly_recap` em config.json: `enabled` como false com `chosen` como true e, opcionalmente, `weekday` (de 1 a 7, sexta-feira é 5) e `at` ("16:00"). Veja o [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
