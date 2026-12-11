---
title: Slack
area: connections
summary: Leia as conversas do Slack das quais você participa e envie mensagens como você pela Caixa de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: c318882d06fc9c40
---
## O que lê

As conversas das quais você participa: canais, canais privados, mensagens diretas e mensagens em grupo. Ao conectar, são lidos os últimos 7 dias e, depois, todas as mensagens novas. Ela nunca entra em um canal nem abre uma conversa por conta própria. Um canal sem atividade é lido mais ou menos uma vez por dia. Quando uma tarefa precisa das mensagens mais recentes, The Machine lê o canal na hora.

Cerca de um ano de mensagens antigas chega depois, aos poucos, como [histórico](history.md).

As pessoas aparecem pelo nome e os apps, pelo nome deles, nunca por um ID do Slack. Quem não tem mais uma conta do Slack aparece como ex-usuário do Slack.

## O que pode enviar

Na [Caixa de entrada](people.md#reply-from-the-timeline), abra um canal do Slack ou uma conversa em grupo por mensagem direta e digite na caixa na parte de baixo. Para responder a uma mensagem específica, passe o cursor sobre ela e escolha **Responder na conversa**, ou toque na mensagem pelo celular. A mensagem que você está respondendo fica contornada. Uma resposta a uma mensagem que já está em uma conversa continua nessa conversa. Selecione **×** para voltar ao canal.

A mensagem só é enviada quando você seleciona **Enviar**. A tecla Enter adiciona uma nova linha. Digitar `@name` não notifica ninguém. Digitar `@channel`, `@here` ou `@everyone` mostra um aviso antes do envio. Se sua conexão não tiver permissão para publicar ou se você não for mais membro, a conversa será somente para leitura.

Uma tarefa ainda pode criar um rascunho de mensagem direta para uma pessoa. A resposta à mensagem do Slack que originou uma tarefa vai para a conversa dessa mensagem. O rascunho mostra **Na thread** e aguarda sua aprovação.

## O que fica armazenado

O que ela lê fica na sua Machine até você apagar os dados ou a Machine. O serviço de hospedagem não guarda cópias das suas mensagens nem dados de login do Slack, e nenhum modelo de IA é treinado com suas mensagens do Slack. The Machine usa IA, que pode cometer erros, então você vê cada mensagem antes de ela ser enviada.

Quando chega uma mensagem, o Slack informa ao serviço de hospedagem qual conversa tem novidades. O serviço repassa apenas essa informação para sua Machine e não armazena nada.

## Conectar

1. Selecione **Conexões**, **Chat**, **Slack** e **Entrar com o Slack**. Depois, autorize a conexão no Slack. No computador que você usa, primeiro vincule sua Machine à sua conta em themachine.computer.
2. As mensagens novas e as mensagens diretas chegam primeiro: uma conversa com uma mensagem nova é lida em seguida, geralmente em poucos minutos. O Slack permite que os apps leiam cerca de uma conversa por minuto, então as mensagens antigas chegam ao longo de algumas horas.

Ou use uma chave de API do Maton: entre em maton.ai, conecte o Slack por lá e copie sua chave de API do Maton em **Início**. Depois, abra **Ou use uma chave de API do Maton** em Slack e cole a chave, ou execute `assistant connect slack` no seu próprio computador. Uma conexão do Slack feita pelo Maton continua funcionando normalmente.

## Remover

- No painel: selecione **Conexões**, abra o Slack e selecione **Detalhes** e **Desconectar**. O que já foi importado continua na sua Machine.
- Em uma Machine hospedada, você também pode selecionar **Remover** ao lado da conexão na página de configuração.

## Desinstalar no Slack

Se você entrou com o Slack: abra a página Gerenciar apps do seu workspace no Slack e remova The Machine. Ela para de ler na hora e pede que você entre novamente. O que já foi importado continua na sua Machine. Se conectou pelo Maton: remova a conexão do Slack no Maton e exclua a chave de API do Maton que você forneceu. Um admin do Slack também pode remover qualquer um dos apps do workspace, na seção Gerenciar apps.
