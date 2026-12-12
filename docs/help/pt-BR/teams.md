---
title: Microsoft Teams
area: connections
summary: Chats do Teams, chats de reuniões e anotações de reuniões em uma conta corporativa ou escolar. As respostas só são enviadas depois que você aprova.
covers: connector:teams
code: connectors/teams.py, teams_send.py, ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: 3fddcd89a70e6d15
---
## O que ela lê

Seus chats individuais, em grupo e de reuniões no Teams: as mensagens dos últimos 7 dias quando você conecta a conta e, depois, as novas mensagens a cada poucos minutos. Cerca de um ano de chats antigos e de conversas em canais, com a aprovação do administrador, chegam depois como [histórico](history.md), aos poucos, sem atrasar nada.

Com a aprovação do administrador, ela também lê:

- Conversas nos canais das suas equipes.
- Transcrições de reuniões que você organizou.
- Anotações e tarefas da reunião feitas pelo Copilot, se você tiver uma licença do Microsoft 365 Copilot.

Cada transcrição ou conjunto de anotações aparece na reunião correspondente do seu Calendário, marcado como **Do Teams**. Mesmo sem isso, o chat da reunião continua disponível.

Bots, aplicativos e mensagens do sistema ficam de fora.

## O que ela pode fazer

Responder em um chat individual, em grupo ou de reunião de onde veio uma tarefa. A Machine prepara um rascunho da resposta, que só é enviado depois que você revisa e seleciona **Enviar agora**, em seu nome, naquele chat. Ela nunca inicia um chat novo.

Ela não publica em canais. Para responder em uma conversa de canal, abra-a com **Abrir no Teams**.

Enviar e remover reações em chats nos quais sua conexão com o Teams pode enviar respostas. Mensagens de canal não têm um seletor de reações porque a conexão não tem permissão para enviar mensagens nesses canais.

## O que ela solicita

A Microsoft pede permissão para que a The Machine leia seus chats e seu perfil, e envie mensagens de chat em seu nome. Isso não exige aprovação do administrador.

Se você conectou o Teams antes de a conexão poder enviar mensagens, o cartão mostra **Reconecte para enviar respostas.** Selecione **Reconectar** e aprove novamente. Até lá, o rascunho fica disponível para você enviar pelo Teams.

Os canais, as transcrições e as anotações do Copilot precisam ser aprovados uma vez pelo administrador da sua organização. Até lá, o cartão do Teams informa o que ela ainda não consegue ler e o motivo.

Ela só funciona com uma conta Microsoft corporativa ou escolar. Contas pessoais não têm chats do Teams que possam ser lidos dessa forma.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões** e depois **Chat** para **Microsoft Teams** ou **Reuniões** para **Reuniões do Teams**. As duas opções usam o mesmo login.
2. Selecione **Entrar com a Microsoft** e aprove o acesso. Você voltará ao painel.
3. Para canais e anotações de reuniões, envie ao administrador o link exibido na página de login. Depois que ele aprovar, conecte o Teams novamente.

Durante a configuração, a página de configuração também mostra **Conectar ao Microsoft Teams**.

No seu próprio computador, depois que ele estiver [pareado com sua conta](friends.md#a-machine-on-your-own-computer): abra **Conexões** e depois **Chat** ou **Reuniões**. Escolha **Microsoft Teams** ou **Reuniões do Teams** e selecione **Entrar com a Microsoft**. Nesse caso, ela lê seus chats e chats de reuniões. Canais e anotações de reuniões ainda não estão disponíveis.

## Remover a conexão

No painel: abra **Conexões**, selecione Microsoft Teams, **Detalhes** e depois **Desconectar**. O que ela já importou continua disponível.

## Revogar o acesso pela Microsoft

Acesse myapps.microsoft.com e remova The Machine. Se o Outlook estiver conectado com o mesmo endereço, ele também será desconectado.
