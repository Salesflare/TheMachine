---
title: Microsoft Teams
area: connections
summary: Conversas do Teams, chats de reuniões e anotações de reunião de uma conta corporativa ou escolar. As respostas só são enviadas depois da sua aprovação.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, machine/sources/ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: 1bff400d8ba71d9c
---
## O que ela lê

Seus chats individuais, em grupo e de reuniões no Teams: as mensagens dos últimos 7 dias quando você conecta a conta e, depois, as novas mensagens a cada poucos minutos. Cerca de um ano de conversas mais antigas e de tópicos de canais, com a aprovação do administrador, chega depois como [histórico](history.md), aos poucos, sem atrasar nada.

Com a aprovação do administrador, ela também lê:

- Tópicos dos canais das suas equipes.
- Transcrições de reuniões que você organizou.
- Anotações de reunião e tarefas do Copilot, se você tiver uma licença do Microsoft 365 Copilot.

Cada transcrição ou conjunto de anotações aparece na reunião correspondente do seu Calendário, com a indicação **Do Teams**. Mesmo sem isso, o chat da reunião continua disponível.

Mensagens de bots, aplicativos e do sistema não são incluídas.

## O que ela pode fazer

Responder em um chat individual, em grupo ou de reunião de onde veio uma tarefa. A The Machine prepara a resposta, que só é enviada depois que você revisa e pressiona **Enviar agora**. Ela envia a resposta como você, nesse chat. Nunca inicia um chat novo.

Ela não publica em canais. Para responder em um tópico de canal, abra-o com **Abrir no Teams**.

Enviar e remover reações nos chats em que sua conexão com o Teams pode enviar respostas. As mensagens de canal não têm um seletor de reações, porque a conexão não tem permissão para enviar mensagens nesses canais.

## O que ela pede

A Microsoft pede permissão para que The Machine leia seus chats e seu perfil e envie mensagens de chat como você. Isso não precisa da aprovação do administrador.

Se você conectou o Teams antes de permitir o envio de mensagens, o cartão mostra **Reconecte para enviar respostas.** Pressione **Reconectar** e aprove novamente. Até lá, o rascunho fica disponível para você enviar pelo Teams.

O administrador da sua organização precisa aprovar o acesso aos canais, às transcrições e às anotações do Copilot uma vez. Até a aprovação, o cartão do Teams informa o que ela ainda não pode ler e por quê.

Isso só funciona com uma conta corporativa ou escolar da Microsoft. Contas pessoais não têm chats do Teams que possam ser lidos dessa forma.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões** e depois **Chat** para **Microsoft Teams** ou **Reuniões** para **Reuniões do Teams**. As duas opções usam o mesmo login.
2. Pressione **Entrar com a Microsoft** e aprove o acesso. Você voltará ao painel.
3. Para acessar canais e anotações de reunião, envie ao administrador o link exibido na página de login. Depois da aprovação, conecte o Teams novamente.

Durante a configuração, a página de configuração também tem a opção **Conectar ao Microsoft Teams**.

No seu próprio computador, depois que ele estiver [pareado com sua conta](friends.md#a-machine-on-your-own-computer): abra **Conexões**, depois **Chat** ou **Reuniões**, escolha **Microsoft Teams** ou **Reuniões do Teams** e pressione **Entrar com a Microsoft**. Nesse caso, ela lê seus chats e chats de reuniões. O acesso a canais e anotações de reunião ainda não está disponível.

## Remover

No painel: abra **Conexões**, Microsoft Teams, **Detalhes** e depois **Desconectar**. O conteúdo que ela já importou permanece.

## Revogar o acesso na Microsoft

Acesse myapps.microsoft.com e remova The Machine. Se o Outlook estiver conectado com o mesmo endereço, isso também o desconectará.
