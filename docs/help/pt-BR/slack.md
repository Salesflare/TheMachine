---
title: Slack
area: connections
summary: Os canais e as mensagens diretas de que você participa. Uma mensagem direta só é enviada depois da sua aprovação.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: fb272d630b59b5f2
---
## O que ela lê

As conversas de que você participa: canais, canais privados, mensagens diretas e mensagens em grupo. Ao conectar, ela lê as mensagens dos últimos 7 dias e, depois, todas as novas. Ela nunca entra em um canal nem abre uma conversa por conta própria. Um canal sem atividade é lido mais ou menos uma vez por dia. Quando uma tarefa precisa das mensagens mais recentes, a The Machine lê o canal na hora.

Mais tarde, cerca de um ano de mensagens antigas chega como [histórico](history.md), aos poucos.

As pessoas aparecem pelo nome e os apps também, nunca por um ID do Slack. Se a conta de alguém no Slack foi excluída, essa pessoa aparece como ex-usuário do Slack.

## O que ela pode enviar

Uma mensagem direta para uma pessoa, em seu nome, e somente depois que você aprovar a tarefa. Uma resposta à mensagem do Slack que deu origem a uma tarefa vai para a thread dessa mensagem, na mensagem direta ou no canal. O rascunho mostra **Na thread**. Ela nunca inicia uma nova publicação em um canal.

## O que ela armazena

O que ela lê fica na sua Machine até você excluir o conteúdo ou a Machine. O serviço de hospedagem não guarda cópias das suas mensagens nem dados de acesso ao Slack, e nenhum modelo de IA é treinado com o seu Slack. A Machine usa IA, que pode cometer erros, então você vê cada mensagem antes de ela ser enviada.

Quando uma mensagem chega, o Slack informa ao serviço de hospedagem em qual conversa há novidades. Ele só repassa essa informação à sua Machine e não armazena nada.

## Conectar

1. Acesse **Conexões**, **Chat**, **Slack** e depois **Entrar com Slack**. Em seguida, autorize o acesso no Slack. Se estiver no seu próprio computador, primeiro vincule a sua conta em themachine.computer.
2. As mensagens novas e as mensagens diretas chegam primeiro: uma conversa com uma mensagem nova é lida em seguida, geralmente em poucos minutos. O Slack permite que os apps leiam cerca de uma conversa por minuto, então as mensagens mais antigas chegam ao longo de algumas horas.

Ou use uma chave de API do Maton: entre em maton.ai, conecte o Slack por lá e copie sua chave de API do Maton na página inicial. Depois, abra **Ou use uma chave de API do Maton** em Slack e cole a chave, ou execute `assistant connect slack` no seu próprio computador. Uma conexão do Slack feita pelo Maton continua funcionando normalmente.

## Remover

- No painel: acesse **Conexões**, abra Slack, selecione **Detalhes** e depois **Desconectar**. O que já foi importado continua na sua Machine.
- Em uma Machine hospedada, você também pode clicar em **Remover** ao lado de Slack na página de configuração.

## Desinstalar no Slack

Se você entrou com o Slack: abra a página Gerenciar apps do seu workspace no Slack e remova a The Machine. Ela para de ler na hora e pede que você entre novamente. O que já foi importado continua na sua Machine. Se conectou pelo Maton: remova a conexão do Slack no Maton e exclua a chave de API do Maton que você forneceu. Um administrador do Slack também pode remover qualquer um dos apps do workspace, em Gerenciar apps.
