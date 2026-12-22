---
title: Microsoft Teams
area: connections
summary: Conversas do Teams, chats de reuniões e notas de reunião em uma conta corporativa ou escolar. As respostas só são enviadas depois que você aprova.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: ed251e9c4aa37cfd
---
## O que lê

Suas conversas individuais (1:1), em grupo e de reuniões no Teams: as dos últimos 7 dias quando você conecta, e depois as novas mensagens a cada poucos minutos. Cerca de um ano de conversas antigas e de tópicos de canais, com a aprovação do administrador, chega depois como [histórico](history.md), aos poucos e sem atrasar nada.

Com a aprovação do administrador, também lê:

- Tópicos de canais nas suas equipes.
- Transcrições de reuniões que você organizou.
- Notas de reunião e itens de ação do Copilot, se você tiver uma licença do Microsoft 365 Copilot.

Cada transcrição ou conjunto de notas aparece na reunião correspondente do seu Calendário, com a marcação **Do Teams**. Mesmo sem isso, o chat da reunião continua disponível.

Bots, aplicativos e mensagens do sistema ficam de fora.

## O que pode fazer

Responder em um chat individual, em grupo ou de reunião de onde veio uma tarefa. The Machine prepara a resposta, que só é enviada depois que você a revisa e pressiona **Enviar agora**, em seu nome e naquele chat. Ela nunca inicia um chat novo.

Ela não publica em canais. Para responder em um tópico de canal, abra-o com **Abrir no Teams**.

Adicionar e remover reações nos chats em que sua conexão com o Teams pode enviar respostas. As mensagens de canal não têm seletor de reações porque a conexão não tem permissão para enviar mensagens nesses canais.

## O que é necessário

A Microsoft pede sua autorização para que The Machine leia seus chats e seu perfil, e envie mensagens de chat em seu nome. Isso não precisa de aprovação do administrador.

Se você conectou o Teams antes de a conexão poder enviar mensagens, o cartão diz **Reconecte para enviar respostas.** Pressione **Reconectar** e autorize novamente. Até lá, o rascunho fica disponível para você enviar pelo Teams.

O administrador da sua organização precisa aprovar o acesso a canais, transcrições e notas do Copilot uma vez. Até lá, o cartão do Teams informa o que ainda não pode ser lido e o motivo.

Funciona apenas com uma conta corporativa ou escolar da Microsoft. Contas pessoais não têm chats do Teams que possam ser lidos dessa forma.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões** e depois **Chat** para **Microsoft Teams** ou **Reuniões** para **Reuniões do Teams**. As duas opções usam o mesmo login.
2. Pressione **Entrar com a Microsoft** e autorize. Você voltará ao painel.
3. Para acessar canais e notas de reunião, envie ao administrador o link exibido na página de login. Depois que ele aprovar, conecte o Teams novamente.

Durante a configuração, a página também tem a opção **Conectar ao Microsoft Teams**.

No seu próprio computador, depois que ele estiver [pareado com sua conta](friends.md#a-machine-on-your-own-computer): abra **Conexões**, depois **Chat** ou **Reuniões**, escolha **Microsoft Teams** ou **Reuniões do Teams** e pressione **Entrar com a Microsoft**. Nesse caso, ela lê seus chats e os chats de reunião. Canais e notas de reunião ainda não estão disponíveis.

## Remover

No painel: abra **Conexões**, selecione Microsoft Teams, **Detalhes** e depois **Desconectar**. O que já foi importado continua disponível.

## Revogar o acesso na Microsoft

Acesse myapps.microsoft.com e remova The Machine. Se o Outlook estiver conectado com o mesmo endereço, ele também será desconectado.
