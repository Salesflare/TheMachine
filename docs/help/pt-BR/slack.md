---
title: Slack
area: connections
summary: Leia as conversas do Slack das quais você participa e envie mensagens como você pela Caixa de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 0518bc059832e45b
---
## O que ela lê

As conversas das quais você participa: canais, canais privados, mensagens diretas e mensagens em grupo. São lidas as mensagens dos últimos 7 dias quando você conecta a integração e, depois, todas as novas mensagens. Ela nunca entra em um canal nem abre uma conversa por conta própria. Um canal sem atividade é lido cerca de uma vez por dia. Quando uma tarefa precisa das mensagens mais recentes, a The Machine lê o canal na hora.

As mensagens de cerca de um ano atrás chegam depois, aos poucos, como parte do [histórico](history.md).

As pessoas aparecem com o nome delas e os apps, com o nome deles, nunca com um ID do Slack. Quem não tem mais uma conta do Slack aparece como ex-usuário do Slack.

## O que ela pode enviar

Na [Caixa de entrada](people.md#reply-from-the-timeline), abra um canal do Slack ou uma mensagem direta em grupo e digite na caixa na parte de baixo. Para responder a uma mensagem específica, passe o cursor sobre ela e escolha **Responder na conversa**. No celular, toque na mensagem. A mensagem que você está respondendo fica contornada. A resposta a uma mensagem que já está em uma conversa continua nessa conversa. Selecione **×** para voltar ao canal.

Nada é enviado até você pressionar **Enviar**. Enter adiciona uma nova linha. Digitar `@name` não notifica ninguém. Se você digitar `@channel`, `@here` ou `@everyone`, um aviso aparece antes do envio. Se a sua conexão não puder publicar mensagens ou você não participar mais da conversa, ela fica somente para leitura.

Uma tarefa ainda pode preparar um rascunho de mensagem direta para uma pessoa. A resposta à mensagem do Slack que originou a tarefa é enviada na conversa dessa mensagem. O rascunho mostra **Na thread** e aguarda sua aprovação.

As reações do Slack aparecem na mensagem. Com **Entrar com Slack**, você pode adicionar ou remover suas próprias reações no painel. Elas só são enviadas quando você pressiona o botão. Uma conexão feita antes de as reações serem adicionadas não tem botão de reação. No cartão do Slack, aparece **Conectar novamente para adicionar reações**. Conecte de novo quando quiser usar as reações. A leitura do Slack por uma chave de API do Maton não permite enviar reações.

## O que ela guarda

O que ela lê fica na sua Machine até você apagar esse conteúdo ou a Machine. O serviço de hospedagem não guarda cópias das suas mensagens nem dados de login do Slack, e nenhum modelo de IA é treinado com o seu Slack. A The Machine usa IA, que pode cometer erros. Por isso, nada é enviado sem sua aprovação.

Quando uma mensagem chega, o Slack avisa ao serviço de hospedagem em qual conversa há novidades. O serviço repassa essa informação à sua Machine e não armazena nada.

## Conectar

1. Acesse **Conexões**, **Chat**, **Slack** e **Entrar com Slack**. Depois, autorize a conexão no Slack. Se estiver usando seu próprio computador, primeiro emparelhe sua conta em themachine.computer.
2. As mensagens novas e as mensagens diretas chegam primeiro: uma conversa com uma mensagem nova é lida em seguida, geralmente em alguns minutos. O Slack permite que os apps leiam cerca de uma conversa por minuto, então as mensagens mais antigas chegam ao longo de algumas horas.

Uma conexão existente do Maton continua funcionando. Abra-a em **Conexões**, depois em **Chat**, e pressione **Entrar com Slack**. Entre com o mesmo usuário do Slack no mesmo espaço de trabalho para manter seu histórico e suas configurações.

## Remover

- No painel: acesse **Conexões**, abra o Slack, selecione **Detalhes** e **Desconectar**. O conteúdo que já foi importado continua lá.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado dela na página de configuração.

## Desinstalar no Slack

Se você entrou com o Slack, abra a página de gerenciamento de apps do seu espaço de trabalho no Slack e remova a The Machine. Ela para de ler na hora e pede que você entre novamente. O conteúdo que já foi importado continua lá. Se você usa o Maton, remova a conexão do Slack no Maton e exclua a chave de API do Maton que você forneceu. Um administrador do Slack também pode remover qualquer um dos apps do espaço de trabalho, na seção de gerenciamento de apps.
