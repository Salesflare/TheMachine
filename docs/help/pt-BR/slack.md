---
title: Slack
area: connections
summary: Leia as conversas do Slack das quais você participa e envie mensagens como você pela Caixa de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 8953d0e8d7467a75
---
## O que ela lê

As conversas das quais você participa: canais, canais privados, mensagens diretas e mensagens em grupo. Ao conectar, ela lê as mensagens dos últimos 7 dias e, depois, todas as novas. Ela nunca entra em um canal nem abre uma conversa por conta própria. Um canal sem atividade é lido cerca de uma vez por dia. Quando uma tarefa precisa das mensagens mais recentes, The Machine lê o canal na hora.

As mensagens antigas, de cerca de um ano, chegam depois como [histórico](history.md), aos poucos.

Uma mensagem encaminhada chega com o nome de quem a escreveu, uma publicação de um app chega com o texto, e um arquivo compartilhado chega com o nome. O arquivo em si não é lido.

As pessoas aparecem pelo nome e os apps, pelo nome deles, nunca pelo ID do Slack. Se a conta do Slack de alguém foi removida, essa pessoa aparece como ex-usuário do Slack.

## O que ela pode enviar

Na [Caixa de entrada](people.md#reply-from-the-timeline), abra um canal do Slack ou uma mensagem direta em grupo e escreva no campo na parte de baixo. Para responder a uma mensagem específica, passe o cursor sobre ela e escolha **Responder na thread** ou toque na mensagem pelo celular. A mensagem respondida fica contornada. Uma resposta a uma mensagem que já está em uma thread continua nela. Selecione **×** para voltar ao canal.

Nada é enviado até você pressionar **Enviar**. Enter adiciona uma nova linha. Digitar `@name` não notifica ninguém. Digitar `@channel`, `@here` ou `@everyone` mostra um aviso antes do envio. Se a conexão não tiver permissão para publicar ou você não fizer mais parte da conversa, ela será somente para leitura.

Uma tarefa ainda pode criar um rascunho de mensagem direta para uma pessoa. A resposta à mensagem do Slack que originou uma tarefa vai para a thread dessa mensagem. O rascunho mostra **Na conversa** e aguarda sua aprovação.

As reações do Slack aparecem na mensagem. Com **Entrar com Slack**, você pode adicionar ou remover suas próprias reações pelo painel. Elas só são enviadas quando você as seleciona. Se você entrou antes de as reações serem adicionadas, o botão de reação não aparece. O cartão do Slack mostra **Conecte novamente para adicionar reações**. Reconecte quando quiser usar as reações. Não é possível enviar reações ao Slack conectado por uma chave de API da Maton.

## The Machine no Slack

Quando estiver disponível para sua equipe, mencione The Machine ou escreva para ela no Slack, e sua Machine responderá. **Conexões**, **Chat**, **The Machine no Slack** mostra os espaços de trabalho em que ela está. A pessoa responsável ou um admin de um Fleet de Trabalho pode selecionar **Adicionar ao Slack** nessa tela. A página da sua conta será aberta no navegador. Depois, autorize o acesso no Slack. O recurso está disponível para algumas equipes enquanto está em fase de testes.

Pergunte o que você perguntaria ao Claude ou ao ChatGPT com a The Machine conectada: o que está na sua lista de tarefas, o que tem para hoje, o que alguém escreveu ou peça para adiar, renomear ou concluir uma tarefa. Ela usa as mesmas ferramentas que eles, na sua Machine. Qualquer trabalho que escreva ou envie algo vira uma tarefa, e nada é enviado sem sua aprovação. Uma saudação, um agradecimento ou **help** recebe resposta na hora.

Veja exemplos e como ela responde em um canal: [Pergunte à The Machine no Slack e no Telegram](ask-in-chat.md).

## O que ela guarda

O que ela lê fica na sua Machine até você apagar o conteúdo ou a Machine. O serviço de hospedagem não guarda cópias das suas mensagens nem os dados de acesso ao Slack, e nenhum modelo de IA é treinado com o seu Slack. The Machine usa IA, que pode cometer erros, então nada é enviado sem sua aprovação.

Quando chega uma mensagem, o Slack informa ao serviço de hospedagem em qual conversa há novidades. O serviço repassa somente essa informação para sua Machine e não armazena nada.

## Conectar

1. Acesse **Conexões**, **Chat**, **Slack**, depois **Entrar com Slack**, e autorize o acesso no Slack. No seu próprio computador, primeiro vincule a Machine à sua conta em themachine.computer.
2. As mensagens novas e as mensagens diretas chegam primeiro: uma conversa com uma mensagem nova é lida em seguida, geralmente em poucos minutos. O Slack permite que os apps leiam cerca de uma conversa por minuto, então as mensagens mais antigas chegam ao longo de algumas horas.

Uma conexão existente da Maton continua funcionando. Abra-a em **Conexões**, depois em **Chat**, e selecione **Entrar com Slack**. Entre com o mesmo usuário do Slack no mesmo espaço de trabalho para manter seu histórico e suas configurações.

## Remover

- No painel: acesse **Conexões**, abra o Slack, selecione **Detalhes** e depois **Desconectar**. O que já foi importado continua na sua Machine.
- Em uma Machine hospedada, você também pode selecionar **Remover** ao lado dela na página de configuração.

## Desinstalar no Slack

Se você entrou com o Slack: abra a página de gerenciamento de apps do seu espaço de trabalho no Slack e remova The Machine. Ela para de ler na hora e pede que você entre novamente. O que já foi importado continua na sua Machine. Se você usa a Maton: remova a conexão com o Slack na Maton e apague a chave de API da Maton que você forneceu. Um admin do Slack também pode remover qualquer um dos apps do espaço de trabalho pela página de gerenciamento de apps.
