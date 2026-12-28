---
title: Resumo semanal
area: weekly
summary: Uma vez por semana, um resumo de como foi sua semana, do que precisa de você e do que vem pela frente. Ativado por padrão.
covers: weekly-recap
code: assistant.py, machine/app/recap_week.py, machine/app/recap_settings.py, config.example.json
order: 1
translated: ef5cc184e6ef7bd7
---
## O que inclui

Uma mensagem curta, para ler em 20 segundos:

- Uma linha sobre como foi a semana: quantas tarefas foram concluídas ou se a semana foi tranquila, agitada ou a sua primeira semana. Depois de uma semana fora, informa quantas tarefas podem esperar e quantas não podem. Se uma fonte parou, informa desde quando nada novo chegou.
- **Precisa de você**: até três itens. Primeiro, uma fonte na qual você precisa entrar novamente; depois, o que você prometeu e o que vence; por fim, o que outras pessoas devem a você e o que está pronto para sua aprovação. Com Objetivos ativados, às vezes aparece um objetivo muito importante que não recebeu tarefas nas últimas 3 semanas.
- **Próxima semana**: até três itens. Primeiro, o que tem uma tarefa ou uma data; depois, suas reuniões com outras pessoas.

Uma semana tranquila aparece em duas linhas.

## A semana toda

Toque em **Ver a semana toda** ou na notificação para abrir Sua semana no painel. Além do que a mensagem informa, você verá:

- O que mais precisa de você e o que mais está por vir na próxima semana.
- Projetos que ficaram mais movimentados e novas pessoas que você conhece pelo nome.
- **Ainda é útil?**: uma fonte movimentada que não gerou tarefas (**Parar de verificar** ou **Continuar verificando**) e uma tarefa que você adiou mais de uma vez (**Não precisa**, **Fazer** ou **Manter**). Nada muda até você escolher, e **Desfazer** volta a verificar a fonte.
- Para a equipe da The Machine: aprendizados para compartilhar, se houver algum esperando por você. Veja [Compartilhe aprendizados com a equipe](share-learnings.md).

Se você parar de verificar um remetente de um sistema de e-mail, os relatórios de entrega dele não aparecem na sua Caixa de entrada nem nas tarefas. Sua Machine ainda identifica [endereços que rejeitaram mensagens](people.md#bounced), para que os follow-ups possam usar um endereço válido.

## Quando e onde

Uma vez por semana, por padrão às sextas-feiras depois das 16h no seu fuso horário, exceto no dia em que você configurou sua Machine. O resumo chega pelo [Telegram](telegram.md) ou como uma notificação com o título “Sua semana”, pelo [app para celular](phone-app.md) e pelo app do painel. Se o texto das notificações estiver desativado, a notificação apenas informa que sua semana está disponível.

Sua Machine conta quais tipos de linha você abre durante quatro semanas para mostrar primeiro as mais úteis. As contagens ficam na sua Machine e não revelam de qual linha se trata.

## Desativar

O resumo fica ativado por padrão. Desative-o em Configurações › Notificações, usando a opção **Resumo semanal**. Se você desativá-lo, ele continuará desativado. No seu próprio computador, você também pode definir `weekly_recap` em config.json: `enabled` como false com `chosen` como true e, opcionalmente, `weekday` (de 1 a 7, sexta-feira é 5) e `at` ("16:00"). Consulte o [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).
