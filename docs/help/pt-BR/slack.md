---
title: Slack
area: connections
summary: Leia as conversas do Slack das quais você participa e envie mensagens como você pela Caixa de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 2692138da5604a7c
---
## O que ela lê

As conversas das quais você participa: canais, canais privados, mensagens diretas e mensagens em grupo. Ao conectar, ela lê as mensagens dos últimos 7 dias e, depois, tudo o que chega de novo. Ela nunca entra em um canal nem abre uma conversa por conta própria. Um canal tranquilo é lido mais ou menos uma vez por dia. Quando uma tarefa precisa das mensagens mais recentes, The Machine as lê na hora.

As mensagens mais antigas, de cerca de um ano, chegam depois como [histórico](history.md), aos poucos.

Uma mensagem encaminhada chega com o nome de quem a escreveu, uma publicação de um app chega com o texto, e um arquivo compartilhado chega com o nome. O conteúdo do arquivo não é lido.

As pessoas aparecem pelo nome e os apps, pelo nome deles, nunca por um ID do Slack. Quem não tem mais uma conta no Slack aparece como ex-usuário do Slack.

## O que ela pode enviar

Na [Caixa de entrada](people.md#reply-from-the-timeline), abra um canal do Slack ou uma mensagem direta em grupo e digite no campo na parte inferior. Para responder a uma mensagem específica, passe o cursor sobre ela e escolha **Responder na conversa**. No celular, toque na mensagem. A mensagem que você está respondendo fica contornada. A resposta a uma mensagem que já está em uma thread permanece nela. Selecione **×** para voltar ao canal.

Nada é enviado até você pressionar **Enviar**. Enter adiciona uma nova linha. Digitar `@name` não notifica ninguém. Digitar `@channel`, `@here` ou `@everyone` mostra um aviso antes do envio. Se a conexão não puder publicar ou se você não fizer mais parte da conversa, ela ficará somente para leitura.

Uma tarefa ainda pode criar um rascunho de mensagem direta para uma pessoa. A resposta à mensagem do Slack que deu origem à tarefa vai para a thread dessa mensagem. O rascunho mostra **Na thread** e aguarda sua aprovação.

As reações do Slack aparecem na mensagem. Com **Entrar com Slack**, você pode adicionar ou remover suas próprias reações pelo painel. Elas só são enviadas quando você clica nelas. Se você entrou antes de as reações serem adicionadas, o botão de reação não aparece. O cartão do Slack mostra **Reconecte para adicionar reações**. Reconecte quando quiser usar as reações. Não é possível enviar reações pelo Slack conectado com uma chave de API da Maton.

## The Machine no Slack

Se estiver disponível para sua equipe, mencione The Machine ou envie uma mensagem para ela no Slack, e sua própria Machine responderá. Em **Conexões**, **Chat**, **The Machine no Slack**, você vê os workspaces em que ela está. O proprietário ou um administrador de um Fleet de Trabalho pode pressionar **Adicionar ao Slack** nessa tela. A página da sua conta abre no navegador e, em seguida, você autoriza a integração no Slack. Ela está disponível para algumas equipes enquanto passa por testes.

Com The Machine conectada, pergunte o que perguntaria ao Claude ou ao ChatGPT: quais tarefas estão na sua lista, o que está na agenda de hoje, o que alguém escreveu ou peça para adiar, renomear ou concluir uma tarefa. Ela usa as mesmas ferramentas que eles, na sua Machine. Qualquer trabalho que escreva ou envie algo vira uma tarefa, e nada é enviado sem sua aprovação. Uma saudação, um agradecimento ou **help** recebe resposta na hora.

## O que ela mantém

O que ela lê fica na sua Machine até você excluir esses dados ou a Machine. O serviço de hospedagem não mantém cópias das suas mensagens nem os dados de login do Slack, e nenhum modelo de IA é treinado com seus dados do Slack. The Machine usa IA, que pode cometer erros, por isso nada é enviado sem sua aprovação.

Quando chega uma mensagem, o Slack informa ao serviço de hospedagem qual conversa tem novidades. Ele repassa essa informação à sua Machine e não armazena nada.

## Conectar

1. Acesse **Conexões**, **Chat**, **Slack** e selecione **Entrar com Slack**. Depois, autorize a integração no Slack. No seu próprio computador, primeiro emparelhe a Machine com sua conta em themachine.computer.
2. As mensagens novas e as mensagens diretas chegam primeiro: uma conversa com uma mensagem nova é lida em seguida, geralmente em poucos minutos. O Slack permite que os apps leiam cerca de uma conversa por minuto, então as mensagens mais antigas chegam ao longo de algumas horas.

Uma conexão existente com a Maton continua funcionando. Abra-a em **Conexões**, depois em **Chat**, e pressione **Entrar com Slack**. Entre com o mesmo usuário do Slack no mesmo workspace para manter seu histórico e suas configurações.

## Remover

- No painel: acesse **Conexões**, abra o Slack, selecione **Detalhes** e depois **Desconectar**. O conteúdo que já chegou continua disponível.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado dela na página de configuração.

## Desinstalar no Slack

Se você entrou com o Slack: abra a página Manage apps do seu workspace no Slack e remova The Machine. Ela para de ler na hora e solicita que você entre novamente. O conteúdo que já chegou continua disponível. Se a conexão foi feita pela Maton: remova a conexão com o Slack na Maton e exclua a chave de API da Maton que você forneceu. Um administrador do Slack também pode remover qualquer um dos apps do workspace em Manage apps.
