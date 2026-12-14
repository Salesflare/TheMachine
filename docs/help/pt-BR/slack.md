---
title: Slack
area: connections
summary: Leia as conversas do Slack das quais você participa e envie mensagens como você pela Caixa de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 5bf3b07b04dc9495
---
## O que a integração lê

As conversas das quais você participa: canais, canais privados, mensagens diretas e mensagens em grupo. Ao conectar, ela lê as mensagens dos últimos 7 dias e, depois, todas as novas mensagens. Ela nunca entra em um canal nem abre uma conversa por conta própria. Um canal sem atividade é lido cerca de uma vez por dia. Quando uma tarefa precisa das mensagens mais recentes, a The Machine as lê na hora.

Mais tarde, cerca de um ano de mensagens antigas é importado aos poucos como [histórico](history.md).

As pessoas aparecem pelo nome e os apps, pelo nome deles, nunca por um ID do Slack. Se a conta de alguém no Slack foi excluída, essa pessoa aparece como ex-usuária do Slack.

## O que a integração pode enviar

Na [Caixa de entrada](people.md#reply-from-the-timeline), abra um canal do Slack ou uma mensagem direta em grupo e digite na caixa na parte de baixo. Para responder a uma mensagem específica, passe o cursor sobre ela e escolha **Responder na conversa**, ou toque na mensagem pelo celular. A mensagem que você está respondendo fica contornada. Uma resposta a uma mensagem que já está em uma thread continua nessa thread. Selecione **×** para voltar ao canal.

Nada é enviado até você pressionar **Enviar**. Enter adiciona uma nova linha. Digitar `@name` não notifica ninguém. Ao digitar `@channel`, `@here` ou `@everyone`, um aviso aparece antes do envio. Se sua conexão não puder publicar ou se você não participar mais da conversa, ela será somente leitura.

Uma tarefa ainda pode criar um rascunho de mensagem direta para uma pessoa. A resposta à mensagem do Slack que deu origem à tarefa vai para a thread dessa mensagem. O rascunho mostra **Na thread** e aguarda sua aprovação.

As reações do Slack aparecem na mensagem. Com **Entrar com Slack**, você pode adicionar ou remover suas próprias reações pelo painel. Elas só são enviadas quando você clica nelas. Se você entrou antes da adição das reações, não verá o botão de reação. O cartão do Slack mostra **Conecte-se novamente para adicionar reações**. Conecte-se novamente quando quiser usar as reações. A leitura do Slack por uma chave de API da Maton não permite enviar reações.

## O que a integração armazena

O que ela lê fica na sua Machine até você apagar o conteúdo ou a Machine. O serviço de hospedagem não guarda cópias das suas mensagens nem dados de acesso ao Slack, e nenhum modelo de IA é treinado com seus dados do Slack. A The Machine usa IA, que pode cometer erros. Por isso, você vê cada mensagem antes de ela ser enviada.

Quando uma mensagem chega, o Slack informa ao serviço de hospedagem qual conversa tem novidades. O serviço repassa essa informação à sua Machine e não armazena nada.

## Conectar a integração

1. Acesse **Conexões**, **Chat**, **Slack** e **Entrar com Slack**, depois autorize a integração no Slack. Se estiver usando seu próprio computador, primeiro vincule sua Machine à sua conta em themachine.computer.
2. As novas mensagens e as mensagens diretas chegam primeiro: uma conversa com uma nova mensagem é lida em seguida, geralmente em poucos minutos. O Slack permite que os apps leiam cerca de uma conversa por minuto, então as mensagens mais antigas chegam ao longo de algumas horas.

Uma conexão existente da Maton continua funcionando. Abra-a em **Conexões** e depois em **Chat**, e pressione **Entrar com Slack**. Entre com o mesmo usuário do Slack e no mesmo espaço de trabalho para manter seu histórico e suas configurações.

## Remover a integração

- No painel: acesse **Conexões**, abra o Slack, selecione **Detalhes** e depois **Desconectar**. O conteúdo que já foi importado continua na sua Machine.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado da integração na página de configuração.

## Desinstalar pelo Slack

Se você entrou com o Slack, abra a página de gerenciamento de apps do seu espaço de trabalho no Slack e remova a The Machine. A integração para de ler na hora e pede que você entre novamente. O conteúdo que já foi importado continua na sua Machine. Se estiver usando a Maton, remova a conexão do Slack na Maton e exclua a chave de API da Maton que você forneceu. Um administrador do Slack também pode remover qualquer um dos apps do espaço de trabalho pela seção de gerenciamento de apps.
