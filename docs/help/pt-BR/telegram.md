---
title: Telegram
area: connections
summary: Receba suas tarefas no Telegram, com os mesmos botões do painel, e pergunte qualquer coisa à The Machine por lá, usando seu próprio bot. Opcional.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: 2d385d0461f784bd
---
## O que faz

Receba suas tarefas no Telegram, pelo seu próprio bot, durante seu [horário de trabalho](work-hours.md). Cada tarefa vem com os botões do painel: **Fazer**, **Adiar**, **Pedir mudanças**, **Marcar como feito**, **Não precisa** e **Enviar** para uma mensagem pronta. Para que a The Machine leia seus chats do Telegram, consulte [Conversas do Telegram](telegram-chats.md).

É opcional: o app para celular envia as mesmas tarefas como notificações.

## O que pode enviar

Somente mensagens para você, pelo seu próprio bot. Uma mensagem para outra pessoa ainda precisa da sua aprovação na tarefa.

## Conectar

Em uma Machine hospedada:

1. No Telegram, envie uma mensagem para @BotFather e mande /newbot. Copie o token que ele enviar.
2. Na página de configuração, em **Adicione mais quando quiser**, abra Telegram, cole o token e toque em **Adicionar meu bot**.

Adicione quando quiser.

No seu próprio computador, o instalador pede o token. Você também pode executar `assistant telegram on` com seu ID de usuário do Telegram.

## O que isso muda no seu OpenClaw

Só no seu próprio computador, e apenas enquanto suas tarefas chegam pelo bot do OpenClaw. O instalador configura duas opções no OpenClaw uma única vez, se você ainda não tiver configurado nenhuma, e avisa:

- Pré-visualizações de links desativadas (`channels.telegram.linkPreview`). Caso contrário, o Telegram abre automaticamente uma prévia do primeiro link da mensagem antes de você tocar nele.
- Um registro de qual mensagem recebeu uma resposta (`logging.audit.messages`), se você conectou [Saúde da sua Machine](gateway-log.md). Ele fica no seu computador, sem o texto das mensagens. Assim, você fica sabendo quando uma mensagem não recebe resposta.

Você pode desfazer essas alterações quando quiser: a The Machine não vai configurá-las novamente. Com um bot usado só pela The Machine (abaixo), ela não precisa dessas opções e não configura nenhuma delas.

## Dê às suas tarefas um bot próprio

Depois que o Telegram estiver conectado, a The Machine pode ter um bot que só ela usa. Assim, os botões sempre funcionam, e você também pode responder a **Pedir mudanças** com uma mensagem de voz.

1. No Telegram, envie uma mensagem para @BotFather e mande /newbot. Copie o token que ele enviar.
2. Em Configurações, abra **Notificações**. Ao lado de Telegram, toque em **Configurar**, cole o token e toque em **Conectar**.
3. Toque em **Abrir Telegram** e depois em **Iniciar** no novo bot. Só você pode fazer isso: o bot não responde a mais ninguém.

A partir daí, novas tarefas, lembretes e perguntas chegam por lá. As mensagens mais recentes no bot antigo ganham um link para o painel no lugar dos botões. Você não precisa alterar mais nada no @BotFather.

## Pergunte qualquer coisa

Nesse bot, escreva ou diga o que quer saber: "O que prometi para Sam?". Ele procura nas suas mensagens, reuniões, contatos e tarefas.

- O que você pedir vira uma tarefa e começa a ser feito na hora: "Escreva para Sam que sexta-feira está ótimo." O resultado chega pelo Telegram. Nada é enviado sem sua aprovação.
- Fotos e arquivos: envie um junto com sua pergunta ou encaminhe uma mensagem e diga o que fazer com ela.
- Se sua Machine estiver reiniciando ou o Telegram estiver fora do ar, a resposta chega quando os dois voltarem.
- Para continuar, é só escrever. O bot lembra das últimas mensagens por uma semana. Envie /new para começar de novo.

Veja o que você pode perguntar, com exemplos: [Pergunte à The Machine no Slack e no Telegram](ask-in-chat.md).

**Desconectar**, no mesmo lugar, volta ao bot antigo e remove o token da sua Machine.

## Remover

- Em uma Machine hospedada: toque em **Desconectar Telegram** na página de configuração. Seu bot e o token dele serão removidos da sua Machine.
- No seu próprio computador: `assistant telegram off`. Adicione `--remove-bot` para também esquecer o bot.

## Excluir o bot no Telegram

Envie uma mensagem para @BotFather, mande /deletebot e escolha seu bot.
