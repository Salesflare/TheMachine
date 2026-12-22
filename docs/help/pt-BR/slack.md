---
title: Slack
area: connections
summary: Leia as conversas do Slack das quais você participa e envie mensagens como você pela Caixa de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 3643ad23d6cc9ee7
---
## O que ela lê

As conversas das quais você participa: canais, canais privados, mensagens diretas e mensagens em grupo. Ao conectar, ela lê as mensagens dos últimos 7 dias e, depois, todas as novas. Ela nunca entra em um canal nem abre uma conversa por conta própria. Um canal sem atividade é lido cerca de uma vez por dia. Quando uma tarefa precisa das mensagens mais recentes, The Machine as lê na hora.

As mensagens mais antigas, de cerca de um ano, chegam depois como [histórico](history.md), aos poucos.

Uma mensagem encaminhada chega com o nome de quem escreveu. Uma publicação de um app chega com o texto, e um arquivo compartilhado, com o nome dele. O arquivo em si não é lido.

As pessoas aparecem pelo nome e os apps, pelos próprios nomes, nunca por um ID do Slack. Se a conta de alguém no Slack foi excluída, essa pessoa aparece como ex-usuária do Slack.

## O que ela pode enviar

Na [Caixa de entrada](people.md#reply-from-the-timeline), abra um canal do Slack ou uma mensagem direta em grupo e digite no campo na parte de baixo. Para responder a uma mensagem específica, passe o cursor sobre ela e escolha **Responder na conversa** ou, no celular, toque na mensagem. A mensagem que você está respondendo fica contornada. Se você responder a uma mensagem que já está em uma thread, sua resposta fica nessa thread. Selecione **×** para voltar ao canal.

Nada é enviado até você pressionar **Enviar**. Enter adiciona uma nova linha. Digitar `@name` não notifica ninguém. Se você digitar `@channel`, `@here` ou `@everyone`, um aviso será exibido antes do envio. Se a sua conexão não puder publicar ou você não fizer mais parte da conversa, ela ficará somente para leitura.

Uma tarefa ainda pode criar um rascunho de mensagem direta para uma pessoa. A resposta à mensagem do Slack que deu origem à tarefa vai na thread dessa mensagem. O rascunho mostra **Na thread** e aguarda sua aprovação.

As reações do Slack aparecem na mensagem. Com **Entrar com Slack**, você pode adicionar ou remover suas próprias reações pelo painel. Elas só são enviadas quando você pressiona o botão. Se você entrou antes da adição das reações, não verá um botão para reagir. O cartão do Slack mostra **Conectar novamente para adicionar reações**. Reconecte quando quiser usar as reações. Não é possível enviar reações pelo Slack quando ele está conectado por uma chave de API da Maton.

## The Machine no Slack

Se estiver disponível para a sua equipe, mencione The Machine ou escreva para ela no Slack, e sua Machine responderá. **Conexões**, **Chat**, **The Machine no Slack** mostra os workspaces dos quais ela participa. A pessoa proprietária ou uma pessoa administradora de um Fleet de Trabalho pode pressionar **Adicionar ao Slack** ali. A página da sua conta será aberta no navegador. Depois, autorize o acesso no Slack. O recurso está disponível para algumas equipes enquanto está em fase de testes.

Pergunte o que você perguntaria ao Claude ou ao ChatGPT com a The Machine conectada: quais tarefas você tem, o que está na agenda de hoje, o que alguém escreveu ou peça para adiar, renomear ou concluir uma tarefa. Ela usa as mesmas ferramentas que eles, na sua Machine. Uma ação que escreva ou envie algo vira uma tarefa, e nada é enviado sem a sua aprovação. Uma saudação, um agradecimento ou **help** recebe uma resposta na hora.

## O que ela guarda

O que ela lê fica na sua Machine até você excluir o conteúdo ou a Machine. O serviço de hospedagem não guarda cópias das suas mensagens nem dados de acesso ao Slack, e nenhum modelo de IA é treinado com o seu Slack. The Machine usa IA, que pode cometer erros, por isso nada é enviado sem a sua aprovação.

Quando chega uma mensagem, o Slack avisa o serviço de hospedagem sobre qual conversa tem novidades. Ele repassa essa informação para a sua Machine e não armazena nada.

## Conectar

1. Acesse **Conexões**, **Chat**, **Slack** e depois **Entrar com Slack**. Em seguida, autorize o acesso no Slack. Se estiver usando seu próprio computador, primeiro pareie-o com sua conta em themachine.computer.
2. As novas mensagens e as mensagens diretas chegam primeiro: uma conversa com uma mensagem nova é lida em seguida, geralmente em poucos minutos. O Slack permite que os apps leiam cerca de uma conversa por minuto, então as mensagens mais antigas chegam ao longo de algumas horas.

Uma conexão existente da Maton continua funcionando. Abra-a em **Conexões**, depois **Chat**, e pressione **Entrar com Slack**. Entre com o mesmo usuário do Slack no mesmo workspace para manter seu histórico e suas configurações.

## Remover

- No painel: acesse **Conexões**, abra o Slack, selecione **Detalhes** e depois **Desconectar**. O conteúdo que já chegou continua disponível.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado dela na página de configuração.

## Desinstalar no Slack

Se você entrou com o Slack: abra a página de gerenciamento de apps do seu workspace no Slack e remova The Machine. Ela para de ler na hora e pede que você entre novamente. O conteúdo que já chegou continua disponível. Se você conectou pela Maton: remova a conexão com o Slack na Maton e exclua a chave de API da Maton que você forneceu. Uma pessoa administradora do Slack também pode remover qualquer um dos apps do workspace, em Gerenciar apps.
