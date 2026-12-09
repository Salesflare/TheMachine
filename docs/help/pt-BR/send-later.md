---
title: Enviar mais tarde
area: cards
summary: Toque em **Enviar mais tarde**, ao lado de **Enviar agora**, para programar um e-mail ou uma mensagem. Você aprova agora e escolhe quando enviar. Se a pessoa escrever primeiro, a mensagem volta para você.
covers: send-later
code: machine/store/send_later.py, machine/app/send_later.py, dashboard/todos-send-later.js
order: 13
keywords: schedule, scheduled, schedule an email, send at a time, delay, tomorrow morning, unsend, take back
translated: d4634c11f9165ca8
---
## Programar uma mensagem

Na janela em que você revisa uma mensagem, toque em **Enviar mais tarde**, ao lado de **Enviar agora**. Escolha **Em 2 horas**, **Amanhã**, **Segunda-feira** ou **Escolher data** e toque em **Salvar horário**. A mensagem será enviada exatamente como você a viu, no horário escolhido e no seu fuso horário. Em uma janela de resposta, toque na seta ao lado de enviar.

Funciona com e-mail, Slack, WhatsApp, Telegram, Signal, Teams e Intercom. Não funciona com LinkedIn e X, porque sua Machine não consegue verificar se há uma nova mensagem antes de enviá-la. Também não funciona para responder em um documento.

A opção também aparece em **Novo e-mail**. Se você revisar várias mensagens juntas, todas serão enviadas no horário escolhido.

## Enquanto aguarda

A tarefa fica em **Volta mais tarde** e no dia escolhido do [Calendário](calendar.md), junto com a mensagem e o horário de envio: "Envia qui., 26 de nov., 09:30". **Enviar agora** envia a mensagem imediatamente, **Mudar horário** permite escolher outro horário e **Cancelar** transforma a mensagem em um rascunho novamente. O chat mostra a mesma informação.

Se você editar o rascunho, concluir a tarefa, dispensá-la ou trazê-la de volta, a mensagem não será enviada. Você precisa aprová-la novamente.

## Se alguém escrever primeiro

Se a pessoa escrever antes do envio, sua Machine não enviará a mensagem. A tarefa volta com a mensagem recebida, por exemplo: "Não enviada: Sam Lee escreveu primeiro." Você recebe o mesmo aviso de uma tarefa adiada. Para e-mails, isso vale para qualquer endereço que sua Machine conheça da pessoa, em qualquer caixa de entrada conectada. A resposta de outra pessoa na conversa também conta.

Uma resposta automática, como um aviso de ausência, não impede o envio. Uma mensagem sua também não.

Pouco antes do envio, sua Machine verifica a conversa novamente. Se não conseguir, a tarefa mostra "Ainda não foi possível verificar se há uma nova mensagem." e tenta de novo por uma hora. Depois, pede sua confirmação em vez de enviar.

No WhatsApp, sua Machine verifica as mensagens recebidas até aquele momento pelo WhatsApp vinculado à sua conta.

## Se sua Machine estiver desligada

Se sua Machine estiver desligada, em repouso ou com a sessão encerrada no horário escolhido, a mensagem será enviada quando ela voltar, com até uma hora de atraso. Depois disso, a tarefa volta com a mensagem "Não enviada: o atraso passou de uma hora." e você decide o que fazer.

Ao trocar de computador, as mensagens programadas pedem sua confirmação novamente. Consulte [Trocar de computador](moving.md).

## Quem pode programar mensagens

Só você, no painel ou no app. Sua Machine, o chat dela, uma IA conectada e outras Machines não podem programar mensagens. [Atividade](activity.md) mostra quando uma mensagem foi programada, alterada, cancelada, enviada ou não enviada.
