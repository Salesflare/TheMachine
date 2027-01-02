---
title: Telegram
area: connections
summary: Receba suas tarefas pelo Telegram, com os mesmos botões do painel, e pergunte qualquer coisa à The Machine por lá. Opcional.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_shared.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Use a bot of your own, Add my bot, Add more any time, Disconnect Telegram
translated: 9f76a3bde95a2b41
---
## O que faz

Receba suas tarefas pelo Telegram durante seu [horário de trabalho](work-hours.md). Cada tarefa vem com os botões do painel: **Fazer**, **Adiar**, **Pedir mudanças**, **Marcar como feito**, **Não precisa** e **Enviar** para uma mensagem pronta. Para que a The Machine leia suas conversas no Telegram, confira [Conversas do Telegram](telegram-chats.md).

É opcional: o app para celular envia as mesmas tarefas como notificações.

## O que pode enviar

Somente mensagens para você. Para enviar uma mensagem a outra pessoa, ainda é preciso aprová-la na tarefa.

## Conectar

Não precisa configurar nem copiar nada: a The Machine tem um bot para todo mundo.

1. Em Configurações, **Notificações**, toque em **Conectar** ao lado de Telegram. O Telegram será aberto no bot da The Machine.
2. Toque em **Começar** no bot em até 10 minutos.
3. Confira o nome em **Configurações**. Se não for o seu, toque em **Desfazer**.

Na página de configuração de uma Machine hospedada, também aparece **Conectar**. No seu próprio computador, primeiro [pareie sua Machine com uma conta](friends.md#a-machine-on-your-own-computer). Não aparece **Conectar**? Talvez sua Machine ainda precise de uma atualização. Um bot próprio funciona nos dois casos.

Cada conta do Telegram pode ser conectada a uma só Machine. Se você conectar a conta a outra Machine, a anterior deixará de enviar mensagens para ela.

O bot da The Machine encaminha suas mensagens pelos nossos servidores. O conteúdo enviado é criptografado para sua própria Machine e apagado assim que ela o recebe, no máximo em 24 horas. As mensagens enviadas pela sua Machine são encaminhadas para você e não ficam armazenadas. Se sua Machine estiver desligada, o bot avisa que sua mensagem está aguardando. Com um bot próprio, as mensagens vão diretamente da sua Machine para o Telegram. O Telegram pode ler as mensagens enviadas para qualquer bot e recebidas dele.

## Mude de um bot próprio para o da The Machine

Um bot que você criou continua funcionando, e nada muda até você decidir. Para mudar, toque em **Usar o bot da The Machine** ao lado de Telegram em Configurações, **Notificações**, e depois em **Começar**. Se aparecer um botão **Conectar** no Telegram, toque nele.

As novas tarefas passam a chegar pelo bot da The Machine. As mensagens mais recentes no bot antigo passam a ter um link para o painel no lugar dos botões. **Desfazer**, nos primeiros 10 minutos, volta ao bot antigo. Depois disso, **Desconectar** desativa o bot da The Machine, e você pode adicionar o seu novamente com o token.

## Em vez disso, use um bot próprio

Em uma Machine hospedada:

1. No Telegram, envie uma mensagem para @BotFather e mande /newbot. Copie o token que ele enviar.
2. Na página de configuração, em **Adicione mais quando quiser**, abra o Telegram e toque em **Usar um bot próprio**. Cole o token e toque em **Adicionar meu bot**.

Adicione quando quiser.

No seu próprio computador, o instalador pede o token. Você também pode executar `assistant telegram on` com seu ID de usuário do Telegram.

## O que isso muda no seu OpenClaw

Só no seu próprio computador, e apenas enquanto suas tarefas chegam pelo bot do OpenClaw. O instalador configura duas opções no OpenClaw uma única vez, se você ainda não tiver configurado nenhuma, e avisa:

- Pré-visualizações de links desativadas (`channels.telegram.linkPreview`). Caso contrário, o Telegram abre automaticamente uma prévia do primeiro link da mensagem antes de você tocar nele.
- Um registro de qual mensagem recebeu uma resposta (`logging.audit.messages`), se você conectou [Saúde da sua Machine](gateway-log.md). Ele fica no seu computador, sem o texto das mensagens. Assim, você fica sabendo quando uma mensagem não recebe resposta.

Você pode desfazer essas alterações quando quiser: a The Machine não vai configurá-las novamente. Com um bot usado só pela The Machine (abaixo), ela não precisa dessas opções e não configura nenhuma delas.

## Dê às suas tarefas um bot próprio

Depois que o Telegram estiver ativado pelo bot do OpenClaw, a The Machine pode ter um bot usado só por ela. Assim, os botões sempre funcionam, e você também pode responder a **Pedir mudanças** com uma mensagem de voz.

1. No Telegram, envie uma mensagem para @BotFather e mande /newbot. Copie o token que ele enviar.
2. Em **Configurações**, **Notificações**, ao lado de Telegram, toque em **Configurar** ou **Usar um bot próprio**, cole o token e toque em **Conectar**.
3. Toque em **Abrir Telegram** e depois em **Começar** no novo bot. Só você pode fazer isso: seu bot não responde a mais ninguém.

A partir daí, novas tarefas, lembretes e perguntas chegam por lá. As mensagens mais recentes no bot antigo ganham um link para o painel no lugar dos botões. Você não precisa alterar mais nada no @BotFather.

## Pergunte qualquer coisa

No bot da The Machine ou no seu próprio, escreva ou diga o que quer saber: “O que prometi ao Sam?”. A assistente procura nas suas mensagens, reuniões, pessoas e tarefas.

- O que você pedir vira uma tarefa e começa a ser feito na hora: "Escreva para Sam que sexta-feira está ótimo." O resultado chega pelo Telegram. Nada é enviado sem sua aprovação.
- Fotos e arquivos: envie um junto com sua pergunta ou encaminhe uma mensagem e diga o que fazer com ela.
- Figurinhas: envie um coração como figurinha ou só o emoji e você recebe uma figurinha do pacote próprio do robô. Ou peça uma: “Me mande uma figurinha de festa.” Se ela não encontrar uma figurinha correspondente, ou se você enviar uma enquanto ela aguarda uma resposta, a figurinha vai para o chat. Um 👍 digitado pode valer como seu sim ali, mas uma figurinha nunca vale.
- Reações, em teste para algumas pessoas: reaja a uma resposta e ela também aparece no app. Em uma pergunta, sua reação vale como resposta. O que você adicionar no app não aparece no Telegram. Veja [Reagir com um emoji](main-chat.md#react-with-an-emoji).
- Se sua Machine estiver reiniciando ou o Telegram estiver fora do ar, a resposta chega quando tudo voltar. Se a resposta for cortada durante o envio, sua Machine avisa que talvez ela não tenha chegado até você.
- Para continuar, é só escrever. É a mesma conversa do [Chat](main-chat.md) no app, que fica lá até você excluí-la. Envie /new para começar de novo.

Veja o que você pode perguntar, com exemplos: [Pergunte à The Machine no Slack e no Telegram](ask-in-chat.md).

**Desconectar**, no mesmo lugar, volta ao bot antigo e remove o token da sua Machine.

## Remover

- Bot da The Machine: toque em **Desconectar** ao lado de Telegram em **Configurações**, **Notificações**, ou envie /disconnect para o bot.
- Seu próprio bot, em uma Machine hospedada: toque em **Desconectar Telegram** na página de configuração. O bot e o token serão removidos da sua Machine.
- Seu próprio bot, no seu próprio computador: `assistant telegram off`. Adicione `--remove-bot` para também apagar as informações do bot.

## Exclua seu próprio bot no Telegram

Envie uma mensagem para @BotFather, mande /deletebot e escolha seu bot.
