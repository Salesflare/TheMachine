---
title: Slack
area: connections
summary: Leia as conversas do Slack das quais você participa e envie mensagens como você pela Caixa de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: f0a2d92c75e5b916
---
## O que ela lê

As conversas das quais você participa: canais, canais privados, mensagens diretas e mensagens em grupo. Ela lê as mensagens dos últimos 7 dias quando você conecta o Slack e, depois, todas as novas. Ela nunca entra em um canal nem abre uma conversa por conta própria. Um canal sem atividade é lido cerca de uma vez por dia. Quando uma tarefa precisa das mensagens mais recentes, The Machine lê o canal na hora.

As mensagens mais antigas, de até cerca de um ano, chegam depois como [histórico](history.md), aos poucos.

As pessoas aparecem com seus nomes e os apps, com os nomes deles, nunca com um ID do Slack. Quem não tem mais uma conta no Slack aparece como ex-usuário do Slack.

## O que ela pode enviar

Na [Caixa de entrada](people.md#reply-from-the-timeline), abra um canal do Slack ou uma mensagem direta em grupo e digite na caixa na parte de baixo. Para responder a uma mensagem específica, passe o cursor sobre ela e escolha **Responder na conversa**. No celular, toque na mensagem. A mensagem que você está respondendo fica destacada. Uma resposta a uma mensagem que já está em uma conversa continua nessa conversa. Selecione **×** para voltar ao canal.

Nada é enviado até você pressionar **Enviar**. Enter adiciona uma nova linha. Digitar `@name` não notifica ninguém. Digitar `@channel`, `@here` ou `@everyone` mostra um aviso antes do envio. Se sua conexão não puder publicar ou você não fizer mais parte da conversa, ela ficará somente para leitura.

Uma tarefa ainda pode criar um rascunho de mensagem direta para uma pessoa. A resposta à mensagem do Slack que originou uma tarefa vai para a conversa dessa mensagem. O rascunho mostra **Na thread** e aguarda sua aprovação.

As reações do Slack aparecem na mensagem. Com **Entrar com Slack**, você pode adicionar ou remover suas próprias reações no painel. Elas só são enviadas quando você clica nelas. Se você entrou antes de as reações serem adicionadas, o botão de reação não aparece. O cartão do Slack mostra **Conecte novamente para adicionar reações**. Conecte-se de novo quando quiser usar esse recurso. Uma conexão com o Slack feita por uma chave de API do Maton não pode enviar reações.

## The Machine no Slack

Nos espaços de trabalho em que esse recurso está disponível, mencione The Machine ou escreva para ela no Slack, e sua própria Machine responde. Em **Conexões** > **Chat** > **The Machine no Slack**, você vê os espaços de trabalho em que ela está. A pessoa responsável ou uma pessoa administradora de um Fleet de Trabalho pode pressionar **Adicionar ao Slack** nessa página. A página da sua conta abre no navegador. Depois, autorize o acesso no Slack. O recurso está disponível para algumas equipes enquanto passa por testes.

Peça a ela o que você pediria ao Claude ou ao ChatGPT com The Machine conectada: o que está na sua lista de tarefas, o que está previsto para hoje, o que alguém escreveu ou para adiar, renomear ou concluir uma tarefa. Ela usa as mesmas ferramentas que eles, na sua Machine. Um trabalho que cria ou envia algo vira uma tarefa, e nada é enviado sem sua aprovação. Uma saudação, um agradecimento ou **help** recebe uma resposta na hora.

## O que ela guarda

O que ela lê fica na sua Machine até você apagar o conteúdo ou a Machine. O serviço de hospedagem não guarda cópias das suas mensagens nem dados de acesso ao Slack, e nenhum modelo de IA é treinado com seu Slack. The Machine usa IA, que pode cometer erros. Por isso, nada é enviado sem sua aprovação.

Quando uma mensagem chega, o Slack informa ao serviço de hospedagem qual conversa tem novidades. O serviço encaminha apenas essa informação à sua Machine e não guarda nada.

## Conectar

1. Acesse **Conexões** > **Chat** > **Slack** > **Entrar com Slack** e autorize o acesso no Slack. Se estiver no seu próprio computador, primeiro vincule o Slack à sua conta em themachine.computer.
2. As mensagens novas e as mensagens diretas chegam primeiro: uma conversa com uma mensagem nova é lida em seguida, geralmente em poucos minutos. O Slack permite que apps leiam cerca de uma conversa por minuto, então as mensagens mais antigas chegam ao longo de algumas horas.

Uma conexão existente do Maton continua funcionando. Abra-a em **Conexões** > **Chat** e pressione **Entrar com Slack**. Entre com o mesmo usuário do Slack no mesmo espaço de trabalho para manter seu histórico e suas configurações.

## Remover a conexão

- No painel: acesse **Conexões**, abra Slack e selecione **Detalhes** > **Desconectar**. O conteúdo que já foi importado continua na sua Machine.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado dela na página de configuração.

## Desinstalar no Slack

Se você entrou com o Slack, abra a página de gerenciamento de apps do seu espaço de trabalho no Slack e remova The Machine. Ela para de ler na hora e pede que você entre de novo. O conteúdo que já foi importado continua na sua Machine. Se você usa o Maton, remova a conexão do Slack no Maton e apague a chave de API do Maton que você forneceu. Uma pessoa administradora do Slack também pode remover qualquer um dos apps do espaço de trabalho, na seção de gerenciamento de apps.
