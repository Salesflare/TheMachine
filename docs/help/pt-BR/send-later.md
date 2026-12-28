---
title: Enviar mais tarde
area: cards
summary: Selecione **Enviar mais tarde** ao lado de **Enviar agora** para agendar um e-mail ou uma mensagem. Você aprova agora e escolhe quando enviar. Se a outra pessoa escrever primeiro, a mensagem fica aguardando sua confirmação.
covers: send-later
code: machine/store/send_later.py, machine/app/send_later.py, dashboard/todos-send-later.js
order: 13
keywords: schedule, scheduled, schedule an email, send at a time, delay, tomorrow morning, unsend, take back
translated: 3e17c1f6bcb517e7
---
## Agendar uma mensagem

Na janela em que você confere uma mensagem, selecione **Enviar mais tarde** ao lado de **Enviar agora**. Escolha **Em 2 horas**, **Amanhã**, **Segunda-feira** ou **Escolher data**, depois selecione **Salvar horário**. A mensagem será enviada exatamente como você a viu, no horário escolhido e no seu fuso horário. Na janela de resposta, selecione a seta ao lado de enviar.

Uma resposta agendada na [conversa da tarefa](cards.md) só conta para essa tarefa quando for enviada.

Funciona com e-mail, Slack, WhatsApp, Telegram, Signal, iMessage, Teams e Intercom. Não funciona com LinkedIn e X, porque sua Machine não consegue verificar se chegou uma nova mensagem antes do envio, nem com respostas em documentos.

O recurso também está disponível em **Novo e-mail**. Se você conferir várias mensagens juntas, todas serão enviadas no horário escolhido.

## Enquanto aguarda

A tarefa fica em **Volta mais tarde** e no dia correspondente do [Calendário](calendar.md), com a mensagem e o horário de envio: "Envia qui., 26 de nov., 09:30". **Enviar agora** envia a mensagem na hora, **Mudar horário** permite escolher outro horário e **Cancelar** transforma a mensagem novamente em rascunho. O chat mostra a mesma coisa.

Se você editar o rascunho, concluir a tarefa, descartá-la ou reativá-la, a mensagem não será enviada: ela precisa da sua confirmação novamente. Se a tarefa for concluída primeiro de outra forma, como quando uma colega assume a tarefa no Intercom ou você a marca como concluída em um app de tarefas, o chat da tarefa informa que a mensagem não foi enviada.

Uma tarefa com dois rascunhos pode enviar um e deixar o outro para depois. Se sua Machine ainda estiver verificando se uma tentativa anterior foi enviada, **Enviar mais tarde** informa isso e não agenda nada.

## Se a outra pessoa escrever primeiro

Se a pessoa escrever antes do envio, sua Machine não envia a mensagem. A tarefa volta com a mensagem da pessoa, por exemplo: "Não enviada: Sam Lee escreveu primeiro." Você também recebe a notificação que receberia para uma tarefa adiada. No caso de e-mail, isso vale para qualquer endereço que sua Machine conheça para essa pessoa, em qualquer caixa de entrada conectada. A resposta de outra pessoa na conversa também conta.

Uma resposta automática, como uma mensagem de ausência, não impede o envio. Uma mensagem sua também não.

Logo antes do envio, sua Machine verifica a conversa novamente. Se não conseguir, a tarefa informa "Ainda não foi possível verificar se há uma nova mensagem." e tenta de novo por uma hora. Depois disso, ela pede sua confirmação em vez de enviar.

No WhatsApp, sua Machine verifica as mensagens que o WhatsApp vinculado por você recebeu até o momento. Uma caixa de entrada com **Ler e-mails** desativado não é verificada: as mensagens agendadas nela serão enviadas no horário escolhido.

## Se a The Machine estiver desligada

Se sua Machine estiver desligada, em repouso ou com a sessão encerrada naquele horário, a mensagem será enviada quando ela voltar, com até uma hora de atraso. Depois desse prazo, a tarefa volta com a mensagem "Não enviada: o atraso passou de uma hora." e você decide o que fazer.

Quando você muda para outro computador, as mensagens agendadas pedem sua confirmação de novo nele. Consulte [Como mudar de computador](moving.md).

## Quem pode agendar

Só você, no painel ou no app. Sua Machine, o chat dela, uma IA conectada e outras instâncias da Machine não podem agendar mensagens. [Atividade](activity.md) mostra quando uma mensagem foi agendada, alterada, cancelada, enviada ou não enviada.
