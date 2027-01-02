---
title: Slack
area: connections
summary: Leia as conversas do Slack das quais você participa e envie mensagens como você pela Caixa de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 4d64ab169f79744d
---
## O que ela lê

As conversas das quais você participa: canais, canais privados, mensagens diretas e mensagens em grupo. Ao conectar, ela lê as mensagens dos últimos 7 dias e, depois, todas as novas. Ela nunca entra em um canal nem abre uma conversa por conta própria. Um canal sem atividade é lido cerca de uma vez por dia. Quando uma tarefa precisa das mensagens mais recentes, The Machine lê o canal na hora.

As mensagens antigas, de cerca de um ano, chegam depois como [histórico](history.md), aos poucos.

O Slack não avisa quando alguém responde a uma mensagem antiga. The Machine continua acompanhando por 30 dias as conversas que já conhece e procura a primeira resposta às mensagens da última semana. Uma resposta posterior só aparece se também tiver sido enviada ao canal.

Uma mensagem encaminhada chega com o nome de quem a escreveu, uma publicação de um app chega com o texto, e um arquivo compartilhado chega com o nome. O arquivo em si não é lido.

As pessoas aparecem pelo nome e os apps, pelo nome deles, nunca pelo ID do Slack. Se a conta do Slack de alguém foi removida, essa pessoa aparece como ex-usuário do Slack.

## O que ela pode enviar

Na [Caixa de entrada](people.md#reply-from-the-timeline) ou em uma tarefa, abra uma conversa do Slack e digite na caixa na parte inferior. A caixa indica se você está escrevendo em uma conversa (**Responder na thread**) ou para todas as pessoas (**Mensagem** e o nome da pessoa ou do canal).

As respostas em uma conversa aparecem abaixo da mensagem correspondente, ligadas por uma linha. Em um canal, você vê quantas respostas há, por exemplo, **3 respostas**. Selecione esse texto para ler as respostas ali. Uma mensagem antiga que recebeu uma nova resposta aparece no lugar em que essa resposta chegou. Uma resposta que também foi enviada ao canal aparece uma só vez, junto da conversa a que responde.

Ao abrir uma resposta em uma conversa, sua resposta vai para essa conversa. Em uma tarefa, uma resposta em um canal ou em uma mensagem direta em grupo sempre começa na conversa da mensagem correspondente. Selecione **×** para escrever na conversa inteira.

Para responder a outra mensagem na conversa dela, passe o cursor sobre ela e selecione **Responder na thread**. No celular, toque na mensagem. A mensagem a que você está respondendo fica contornada, e o texto que você digitou é mantido.

Nada é enviado até você selecionar **Enviar**. Em um canal ou em uma mensagem direta em grupo, Enter adiciona uma nova linha. Digitar `@name` não notifica ninguém. Ao digitar `@channel`, `@here` ou `@everyone`, um aviso aparece antes do envio. Se sua conexão não puder publicar ou você não fizer mais parte da conversa, ela será somente leitura.

Uma tarefa ainda pode criar um rascunho de mensagem direta para uma pessoa. A resposta à mensagem do Slack que originou uma tarefa vai para a thread dessa mensagem. O rascunho mostra **Na conversa** e aguarda sua aprovação.

As reações do Slack aparecem na mensagem como emojis. Com o Slack conectado, você pode adicionar ou remover sua reação no painel. Ela só é enviada quando você seleciona o emoji. Se você entrou antes de as reações serem adicionadas, não verá o botão de reação. No cartão do Slack, aparece **Reconectar para adicionar reações**. Reconecte quando quiser usar esse recurso. O Slack conectado por uma chave de API da Maton não pode enviar reações.

Os emojis próprios do seu espaço de trabalho, como `:party-blob:`, aparecem como imagens no Chat, na Caixa de entrada, nas mensagens abertas e também como reações. Ao conectar o Slack, eles são incluídos. Na busca e no texto copiado, eles sempre aparecem pelo nome.

Se você já tinha conectado o Slack, ao abrir pela primeira vez uma mensagem com um emoji próprio do espaço de trabalho, aparece a pergunta **Mostrar os emojis próprios do seu espaço de trabalho?** Selecione **Permitir** e autorize no Slack. Você voltará à mensagem, agora com as imagens. A pergunta aparece uma vez. Depois de selecionar **Não**, o Slack em **Conexões** ainda mostra **Permitir emojis**. Sem essa permissão, você vê os nomes dos emojis, e todo o resto continua funcionando normalmente.

## The Machine no Slack

Onde estiver disponível para sua equipe, mencione The Machine ou envie uma mensagem para ela no Slack. Sua Machine responde. Em **Conexões**, **Chat**, **The Machine no Slack**, você vê os espaços de trabalho em que ela está. O dono ou um admin de um Fleet de Trabalho pode selecionar **Adicionar ao Slack** e depois **Permitir** na página do Slack. O recurso está disponível para algumas equipes durante o período de testes.

Se a linha informar que ela ainda não pode ler arquivos, selecione **Permitir acesso a arquivos**. Se informar que ela ainda não pode ver reações, selecione **Permitir acesso a reações**. Todo o resto funciona sem essas permissões.

Pergunte o que você perguntaria ao Claude ou ao ChatGPT com a The Machine conectada: o que está na sua lista de tarefas, o que tem para hoje, o que alguém escreveu ou peça para adiar, renomear ou concluir uma tarefa. Ela usa as mesmas ferramentas que eles, na sua Machine. Qualquer trabalho que escreva ou envie algo vira uma tarefa, e nada é enviado sem sua aprovação. Uma saudação, um agradecimento ou **help** recebe resposta na hora.

Em mensagens diretas com ela, The Machine pode reagir ao que você escreve em vez de responder, por exemplo, com um coração quando você agradece. Esse recurso está disponível para algumas pessoas durante o período de testes. Se sua equipe permitir, ela também vê suas reações às mensagens que envia para você, então um 👍 pode servir como resposta. Ela ignora todas as outras reações. Veja [Reaja com um emoji](main-chat.md#react-with-an-emoji).

Veja exemplos e como ela responde em um canal: [Pergunte à The Machine no Slack e no Telegram](ask-in-chat.md).

## O que ela guarda

O que ela lê fica na sua Machine até você apagar o conteúdo ou a Machine. Uma mensagem da última semana que for apagada no Slack também será apagada aqui, geralmente em até um dia. O serviço de hospedagem não guarda cópias das suas mensagens nem dados de login do Slack, e nenhum modelo de IA é treinado com suas conversas do Slack. The Machine usa IA, que pode cometer erros, por isso nada é enviado sem sua aprovação.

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
