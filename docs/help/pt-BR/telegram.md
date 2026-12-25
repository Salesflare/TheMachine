---
title: Telegram
area: connections
summary: Receba suas tarefas no Telegram, com os mesmos botões do painel, e pergunte qualquer coisa para a The Machine por lá, usando seu próprio bot. Opcional.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: c3f57d1bec794d67
---
## O que faz

Receba suas tarefas no Telegram, enviadas por um bot próprio, durante seu [horário de trabalho](work-hours.md). Cada tarefa vem com os botões do painel: **Fazer**, **Adiar**, **Pedir mudanças**, **Marcar como feito**, **Não precisa** e **Enviar** para uma mensagem pronta. Para que a The Machine leia suas conversas no Telegram, consulte [Conversas do Telegram](telegram-chats.md).

É opcional: o app para celular envia as mesmas tarefas como notificações.

## O que pode enviar

Somente mensagens para você, enviadas pelo seu próprio bot. Uma mensagem para outra pessoa ainda precisa da sua aprovação na tarefa.

## Conectar

Em uma Machine hospedada:

1. No Telegram, envie uma mensagem para @BotFather e digite /newbot. Copie o token que ele enviar.
2. Na sua página de configuração, em **Adicionar mais quando quiser**, abra Telegram, cole o token e toque em **Adicionar meu bot**.

Adicione o bot quando quiser.

No seu próprio computador, o instalador pede o token. Você também pode executar `assistant telegram on` com seu ID de usuário do Telegram.

## Dê um bot só para suas tarefas

Depois de ativar o Telegram, a The Machine pode ter um bot que só ela usa. Assim, os botões sempre funcionam, e você também pode responder a **Pedir mudanças** com uma mensagem de voz.

1. No Telegram, envie uma mensagem para @BotFather e digite /newbot. Copie o token que ele enviar.
2. Em Configurações, ao lado de Telegram, toque em **Notificações**, depois em **Configurar**, cole o token e toque em **Conectar**.
3. Toque em **Abrir Telegram** e depois em **Iniciar** no novo bot. Só você pode fazer isso: o bot não responde a mais ninguém.

A partir daí, novas tarefas, lembretes e perguntas chegam por lá. As mensagens mais recentes no bot antigo passam a ter um link para o painel no lugar dos botões. Você não precisa mudar mais nada no @BotFather.

## Pergunte qualquer coisa

Nesse bot, escreva ou diga o que quer saber: "O que prometi para Sam?". A The Machine consulta suas mensagens, reuniões, contatos e tarefas.

- Uma solicitação de trabalho vira uma tarefa e começa na hora: "Escreva para Sam que sexta-feira está ótimo." O resultado aparece no Telegram. Nada é enviado sem sua aprovação.
- Fotos e arquivos: envie um com sua pergunta ou encaminhe uma mensagem e diga o que fazer com ela.
- Para continuar, basta escrever. Ela se lembra das últimas mensagens por uma semana. Envie /new para começar de novo.

**Desconectar**, no mesmo lugar, volta para o bot antigo e remove o token da sua Machine.

## Remover

- Em uma Machine hospedada: toque em **Desconectar Telegram** na sua página de configuração. Seu bot e o token dele são removidos da sua Machine.
- No seu próprio computador: `assistant telegram off`. Adicione `--remove-bot` para também apagar o bot.

## Excluir o bot no Telegram

Envie uma mensagem para @BotFather, digite /deletebot e escolha seu bot.
