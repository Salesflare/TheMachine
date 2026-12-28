---
title: Telegram
area: connections
summary: Receba suas tarefas no Telegram com os mesmos botões do painel e faça perguntas à sua assistente por lá, usando seu próprio bot. Opcional.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: d51225b1e54e4973
---
## O que faz

Receba suas tarefas no Telegram, por meio de um bot próprio, durante seu [horário de trabalho](work-hours.md). Cada tarefa vem com os botões do painel: **Fazer**, **Adiar**, **Pedir mudanças**, **Marcar como feita**, **Não precisa** e **Enviar**, para uma mensagem pronta. Para que a The Machine leia suas conversas no Telegram, consulte [Conversas do Telegram](telegram-chats.md).

É opcional: o app para celular envia as mesmas tarefas como notificações.

## O que pode enviar

Apenas mensagens enviadas a você pelo seu próprio bot. Uma mensagem para outra pessoa ainda precisa da sua aprovação na tarefa.

## Conectar

Numa Machine hospedada:

1. No Telegram, envie uma mensagem para @BotFather e mande /newbot. Copie o token que ele enviar.
2. Na página de configuração, em **Adicionar mais quando quiser**, abra Telegram, cole o token e toque em **Adicionar meu bot**.

Adicione quando quiser.

No seu próprio computador, o instalador pede o token. Outra opção é executar `assistant telegram on` com seu ID de usuário do Telegram.

## Tenha um bot só para suas tarefas

Depois que o Telegram estiver conectado, sua Machine pode ter um bot só para ela. Assim, os botões sempre funcionam e você também pode responder a **Pedir mudanças** com uma mensagem de voz.

1. No Telegram, envie uma mensagem para @BotFather e mande /newbot. Copie o token que ele enviar.
2. Em Configurações, toque em **Notificações**. Ao lado de Telegram, toque em **Configurar**, cole o token e toque em **Conectar**.
3. Toque em **Abrir Telegram** e depois em Start no novo bot. Só você pode fazer isso: o bot não responde a mais ninguém.

A partir daí, as novas tarefas, os lembretes e as perguntas chegam por lá. As mensagens mais recentes no bot antigo passam a ter um link para o painel no lugar dos botões. Você não precisa mudar mais nada no @BotFather.

## Pergunte qualquer coisa

Nesse bot, escreva ou diga o que quer saber: "O que prometi ao Sam?" A The Machine busca informações nas suas mensagens, reuniões, contatos e tarefas.

- O trabalho vira uma tarefa e começa na hora: "Escreva para Sam que sexta-feira está bom." O resultado chega pelo Telegram. Nada é enviado sem sua aprovação.
- Fotos e arquivos: envie um com sua pergunta ou encaminhe uma mensagem e diga o que fazer com ela.
- Se sua Machine estiver reiniciando ou o Telegram estiver fora do ar, a resposta chega quando os dois voltarem.
- Para continuar, é só escrever. A The Machine guarda as mensagens recentes por uma semana. Envie /new para começar de novo.

**Desconectar**, no mesmo lugar, volta para o bot antigo e remove o token da sua Machine.

## Remover

- Numa Machine hospedada: toque em **Desconectar Telegram** na página de configuração. O bot e o token são removidos da sua Machine.
- No seu próprio computador: `assistant telegram off`. Adicione `--remove-bot` para também esquecer o bot.

## Excluir o bot no Telegram

Envie uma mensagem para @BotFather, mande /deletebot e escolha seu bot.
