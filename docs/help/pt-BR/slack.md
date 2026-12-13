---
title: Slack
area: connections
summary: Leia as conversas do Slack de que você participa e envie mensagens como você pela Caixa de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 4d32dda44775365b
---
## O que ela lê

As conversas de que você participa: canais, canais privados, mensagens diretas e mensagens em grupo. Ao conectar, ela lê as mensagens dos últimos 7 dias e, depois, todas as novas. Ela nunca entra em um canal nem abre uma conversa por conta própria. Um canal sem movimento é lido mais ou menos uma vez por dia. Quando uma tarefa precisa das mensagens mais recentes, The Machine lê o canal na hora.

As mensagens mais antigas, de até cerca de um ano, chegam depois como [histórico](history.md), aos poucos.

As pessoas aparecem pelo nome, e os apps, pelo nome deles, nunca por um ID do Slack. Quem não tiver mais uma conta do Slack aparece como ex-usuário do Slack.

## O que ela pode enviar

Na [Caixa de entrada](people.md#reply-from-the-timeline), abra um canal do Slack ou uma mensagem direta em grupo e escreva na caixa na parte inferior. Para responder a uma mensagem específica, passe o cursor sobre ela e escolha **Responder na conversa**. No celular, toque na mensagem. A mensagem que você está respondendo fica contornada. Se você responder a uma mensagem que já está em uma conversa, sua resposta continua nela. Selecione **×** para voltar ao canal.

Nada é enviado até você pressionar **Enviar**. Enter adiciona uma nova linha. Digitar `@name` não notifica ninguém. Digitar `@channel`, `@here` ou `@everyone` exibe um aviso antes do envio. Se sua conexão não puder publicar mensagens ou se você não fizer mais parte da conversa, ela ficará somente para leitura.

Uma tarefa ainda pode criar um rascunho de mensagem direta para uma pessoa. A resposta à mensagem do Slack que deu origem à tarefa vai na conversa dessa mensagem. O rascunho mostra **Na thread** e aguarda sua aprovação.

As reações do Slack aparecem na mensagem. Com o recurso Entrar com Slack, você pode adicionar ou remover sua própria reação pelo painel. Ela só é enviada quando você a seleciona. Uma conexão feita antes da inclusão das reações não tem botão para reagir. O cartão do Slack mostra **Reconectar para adicionar reações**. Reconecte quando quiser usar as reações. Não é possível enviar reações pelo Slack conectado com uma chave de API do Maton.

## O que ela mantém

O que ela lê fica na sua Machine até você apagar o conteúdo ou a Machine. O serviço de hospedagem não mantém cópias das suas mensagens nem dados de acesso ao Slack, e nenhum modelo de IA é treinado com as suas mensagens do Slack. The Machine usa IA, que pode cometer erros. Por isso, você vê cada mensagem antes de ela ser enviada.

Quando uma mensagem chega, o Slack informa ao serviço de hospedagem qual conversa tem novidades. O serviço encaminha essa informação, e nada mais, para sua Machine e não armazena nada.

## Conectar

1. Acesse **Conexões**, **Chat**, **Slack** e, em seguida, **Entrar com Slack**. Depois, autorize o acesso no Slack. Se estiver usando seu próprio computador, primeiro emparelhe-o com sua conta em themachine.computer.
2. As mensagens novas e diretas chegam primeiro: uma conversa com uma mensagem nova é lida em seguida, geralmente em poucos minutos. O Slack permite que os apps leiam cerca de uma conversa por minuto, então as mensagens mais antigas chegam ao longo de algumas horas.

Ou use uma chave de API do Maton: entre em maton.ai, conecte o Slack por lá e copie sua chave de API do Maton em Início. Depois, abra **Ou use uma chave de API do Maton** na seção do Slack e cole a chave, ou execute `assistant connect slack` no seu próprio computador. Uma conexão do Slack pelo Maton continua funcionando normalmente.

## Remover

- No painel: acesse **Conexões**, abra o Slack, selecione **Detalhes** e depois **Desconectar**. O conteúdo que já chegou continua na sua Machine.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do Slack na página de configuração.

## Desinstalar no Slack

Se você entrou com o Slack, abra a página Gerenciar apps do seu workspace no Slack e remova The Machine. Ela para de ler na hora e pede que você entre novamente. O conteúdo que já chegou continua na sua Machine. Se você conectou pelo Maton, remova a conexão com o Slack no Maton e exclua a chave de API do Maton que você forneceu. Um administrador do Slack também pode remover qualquer um dos apps do workspace, em Gerenciar apps.
