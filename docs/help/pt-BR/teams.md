---
title: Microsoft Teams
area: connections
summary: Chats do Teams, chats de reunião e anotações de reunião de uma conta corporativa ou escolar. As respostas só são enviadas depois da sua aprovação.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, machine/sources/ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: b60338585f792a6a
---
## O que ela lê

Suas conversas individuais, em grupo e de reunião no Teams: as mensagens dos últimos 7 dias quando você conecta a conta e, depois, as novas mensagens a cada poucos minutos. Cerca de um ano de conversas antigas e de conversas de canais, com a aprovação do administrador, chega mais tarde como [histórico](history.md), aos poucos e sem atrasar nada.

Com a aprovação do administrador, ela também lê:

- Conversas de canais das suas equipes.
- Transcrições de reuniões que você organizou.
- Anotações de reunião e itens de ação do Copilot, se você tiver uma licença do Microsoft 365 Copilot.

Cada transcrição ou conjunto de anotações aparece na reunião correspondente do seu Calendário, com a indicação **Do Teams**. Mesmo sem elas, o chat da reunião continua disponível.

Bots, aplicativos e mensagens do sistema ficam de fora.

## O que ela pode fazer

Responder em um chat individual, em grupo ou de reunião em que surgiu uma tarefa. A The Machine prepara a resposta, que só é enviada depois que você a revisa e pressiona **Enviar agora**. Ela é enviada como se fosse você, naquele chat. A The Machine nunca inicia um chat novo.

A The Machine não publica em canais. Para responder em uma conversa de canal, abra-a com **Abrir no Teams**.

Enviar e remover reações nos chats em que a conexão do Teams pode enviar respostas. As mensagens de canal não têm seletor de reações porque a conexão não tem permissão para enviar mensagens nesses canais.

## O que ela pede

A Microsoft pede permissão para que a The Machine leia seus chats e seu perfil e envie mensagens de chat como se fosse você. Não é necessária a aprovação do administrador.

Se você conectou o Teams antes de a conexão poder enviar mensagens, o cartão mostra **Reconectar para enviar respostas.** Pressione **Reconectar** e aprove o acesso novamente. Até lá, o rascunho fica disponível para você enviar pelo Teams.

O administrador da sua organização precisa aprovar uma vez o acesso a canais, transcrições e anotações do Copilot. Até lá, o cartão do Teams informa o que ela ainda não pode ler e por quê.

Ela só funciona com uma conta Microsoft corporativa ou escolar. Contas pessoais não têm chats do Teams que possam ser lidos dessa forma.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões** e depois **Chat** para **Microsoft Teams** ou **Reuniões** para **Reuniões do Teams**. As duas opções usam o mesmo login.
2. Pressione **Entrar com a Microsoft** e aprove o acesso. Você voltará ao painel.
3. Para acessar canais e anotações de reunião, envie ao administrador o link exibido na página de login. Depois da aprovação, conecte o Teams novamente.

Durante a configuração, a página de configuração também tem a opção **Conectar o Microsoft Teams**.

No seu próprio computador, depois de [pareá-lo com sua conta](friends.md#a-machine-on-your-own-computer): abra **Conexões** e depois **Chat** ou **Reuniões**, selecione **Microsoft Teams** ou **Reuniões do Teams** e pressione **Entrar com a Microsoft**. Lá, ela lê seus chats e chats de reunião. Canais e anotações de reunião ainda não estão disponíveis.

## Remover

No painel: abra **Conexões**, selecione Microsoft Teams, **Detalhes** e depois **Desconectar**. Em uma Machine hospedada, **Remover ↗** abre a página de configuração: pressione **Remover** nela. O conteúdo que ela já importou continua disponível.

## Revogar o acesso na Microsoft

Acesse myapps.microsoft.com e remova The Machine. Se o Outlook estiver conectado com o mesmo endereço, isso também desconectará o Outlook.
