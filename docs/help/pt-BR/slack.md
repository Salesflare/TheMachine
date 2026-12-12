---
title: Slack
area: connections
summary: Leia as conversas do Slack de que você participa e envie mensagens em seu nome pela Caixa de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: d84a4dd3068f6f84
---
## O que ela lê

As conversas das quais você participa: canais, canais privados, mensagens diretas e mensagens diretas em grupo. A The Machine lê as mensagens dos últimos 7 dias quando você conecta o Slack e, depois, todas as mensagens novas. Ela nunca entra em um canal nem abre uma conversa por conta própria. Um canal sem atividade é lido cerca de uma vez por dia. Quando uma tarefa precisa das mensagens mais recentes, a The Machine as lê na hora.

Cerca de um ano de mensagens antigas chega depois como [histórico](history.md), aos poucos.

As pessoas aparecem pelo nome, e os apps, pelo nome deles, nunca por um ID do Slack. Se a conta do Slack de alguém não existir mais, essa pessoa aparece como ex-usuária do Slack.

## O que ela pode enviar

Na [Caixa de entrada](people.md#reply-from-the-timeline), abra um canal do Slack ou uma conversa em grupo e digite na caixa na parte de baixo. Para responder a uma mensagem específica, passe o cursor sobre ela e escolha **Responder na conversa**. No celular, toque na mensagem. A mensagem que você está respondendo fica contornada. Uma resposta a uma mensagem que já está em uma thread continua nessa thread. Selecione **×** para voltar ao canal.

Nada é enviado até você pressionar **Enviar**. Enter adiciona uma nova linha. Digitar `@name` não notifica ninguém. Digitar `@channel`, `@here` ou `@everyone` mostra um aviso antes do envio. Se sua conexão não puder publicar ou você não fizer mais parte da conversa, ela ficará somente para leitura.

Uma tarefa ainda pode criar um rascunho de mensagem direta para uma pessoa. A resposta à mensagem do Slack que deu origem à tarefa vai para a thread dessa mensagem. O rascunho mostra **Na thread** e aguarda sua aprovação.

As reações do Slack aparecem na mensagem. Você só pode enviar ou remover reações com uma conta existente do Slack que já tenha permissão para isso. A conexão padrão não solicita essa permissão.

## O que ela mantém

O que ela lê fica na sua Machine até você excluir os dados ou a Machine. O serviço de hospedagem não guarda cópias das suas mensagens nem dados de acesso ao Slack, e nenhum modelo de IA é treinado com suas mensagens do Slack. A The Machine usa IA, que pode cometer erros. Por isso, você vê cada mensagem antes do envio.

Quando uma mensagem chega, o Slack informa ao serviço de hospedagem qual conversa tem novidades. O serviço repassa essa informação à sua Machine e não armazena nada.

## Conectar

1. Selecione **Conexões**, **Chat**, **Slack** e **Entrar com Slack**. Depois, autorize o acesso no Slack. No seu próprio computador, primeiro vincule a conexão à sua conta em themachine.computer.
2. As mensagens novas e as mensagens diretas chegam primeiro. Uma conversa com uma mensagem nova é lida em seguida, geralmente em poucos minutos. O Slack permite que os apps leiam cerca de uma conversa por minuto, então as mensagens mais antigas chegam ao longo de algumas horas.

Ou use uma chave de API do Maton: entre em maton.ai, conecte o Slack por lá e copie sua chave de API do Maton na página Início. Depois, abra **Ou use uma chave de API do Maton** em Slack e cole a chave, ou execute `assistant connect slack` no seu próprio computador. Uma conexão do Slack feita pelo Maton continua funcionando normalmente.

## Remover

- No painel: **Conexões**, abra o Slack e selecione **Detalhes** e **Desconectar**. O que já foi importado continua na sua Machine.
- Em uma Machine hospedada, você também pode selecionar **Remover** ao lado do Slack na página de configuração.

## Desinstalar no Slack

Se você entrou com o Slack: abra a página Gerenciar apps do seu espaço de trabalho no Slack e remova The Machine. Ela para de ler na hora e pede que você entre de novo. O que já foi importado continua na sua Machine. Se você conectou pelo Maton: remova a conexão do Slack no Maton e exclua a chave de API do Maton que você forneceu. Um administrador do Slack também pode remover qualquer um dos apps do espaço de trabalho, em Gerenciar apps.
