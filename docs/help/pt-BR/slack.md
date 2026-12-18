---
title: Slack
area: connections
summary: Leia as conversas do Slack das quais você participa e envie mensagens como você pela Caixa de entrada.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: c17781ad2df3d670
---
## O que ela lê

As conversas das quais você participa: canais, canais privados, mensagens diretas e mensagens em grupo. Ao conectar, ela lê as mensagens dos últimos 7 dias e, depois, tudo que chegar. Ela nunca entra em um canal nem abre uma conversa por conta própria. Um canal sem atividade é lido cerca de uma vez por dia. Quando uma tarefa precisa das mensagens mais recentes, The Machine lê o canal na hora.

As mensagens mais antigas, de até cerca de um ano, chegam depois, aos poucos, como [histórico](history.md).

As pessoas aparecem pelo nome e os apps, pelo nome deles, nunca pelo ID do Slack. Se alguém excluiu a conta do Slack, aparece como ex-usuário do Slack.

## O que ela pode enviar

Na [Caixa de entrada](people.md#reply-from-the-timeline), abra um canal do Slack ou uma mensagem direta em grupo e digite na caixa na parte inferior. Para responder a uma mensagem específica, passe o cursor sobre ela e escolha **Responder na conversa**, ou toque na mensagem pelo celular. A mensagem que você está respondendo fica contornada. Se a mensagem já estiver em uma thread, sua resposta também fica nela. Selecione **×** para voltar ao canal.

Nada é enviado até você pressionar **Enviar**. Enter adiciona uma nova linha. Digitar `@name` não notifica ninguém. Se você digitar `@channel`, `@here` ou `@everyone`, um aviso aparece antes do envio. Se a conexão não tiver permissão para publicar ou você não fizer mais parte da conversa, ela ficará somente para leitura.

Uma tarefa ainda pode criar um rascunho de mensagem direta para uma pessoa. A resposta à mensagem do Slack que originou a tarefa vai para a thread dessa mensagem. O rascunho mostra **Na thread** e aguarda sua aprovação.

As reações do Slack aparecem na mensagem. Com Entrar com Slack, você pode adicionar ou remover suas próprias reações pelo painel. Elas só são enviadas quando você pressiona o botão. Se você entrou antes de as reações serem adicionadas, o botão de reação não aparece. O cartão do Slack mostra **Reconecte para adicionar reações**. Reconecte quando quiser usar esse recurso. Não é possível enviar reações do Slack usando uma chave de API do Maton.

## The Machine no Slack

Nos espaços de trabalho em que sua equipe tem acesso, mencione The Machine ou escreva para ela no Slack, e sua própria Machine responderá. Em **Conexões**, **Chat**, **The Machine no Slack**, você vê os espaços de trabalho dos quais ela participa. O proprietário ou um administrador de um Fleet de Trabalho pode pressionar **Adicionar ao Slack** nessa página. A página da sua conta será aberta no navegador. Depois, autorize o acesso no Slack. O recurso está disponível para algumas equipes enquanto está em fase de testes.

## O que ela guarda

Tudo que ela lê fica na sua Machine até você excluir os dados ou a Machine. O serviço de hospedagem não guarda cópias das suas mensagens nem suas informações de acesso ao Slack, e nenhum modelo de IA é treinado com seus dados do Slack. The Machine usa IA, que pode cometer erros. Por isso, nada é enviado sem sua aprovação.

Quando uma mensagem chega, o Slack informa ao serviço de hospedagem em qual conversa há novidades. O serviço repassa essa informação somente para sua Machine e não armazena nada.

## Conectar

1. Acesse **Conexões**, **Chat**, **Slack** e selecione **Entrar com Slack**. Depois, autorize o acesso no Slack. Se estiver usando seu próprio computador, primeiro vincule sua conta a ele em themachine.computer.
2. As mensagens novas, incluindo as diretas, chegam primeiro. Uma conversa com uma mensagem nova é lida em seguida, geralmente em poucos minutos. O Slack permite que os apps leiam cerca de uma conversa por minuto, então as mensagens mais antigas chegam ao longo de algumas horas.

Uma conexão existente do Maton continuará funcionando. Abra-a em **Conexões** e depois em **Chat**, e pressione **Entrar com Slack**. Entre com o mesmo usuário do Slack e no mesmo espaço de trabalho para manter seu histórico e suas configurações.

## Remover

- No painel: acesse **Conexões**, abra o Slack, selecione **Detalhes** e depois **Desconectar**. O conteúdo que já foi importado continuará disponível.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado dela na página de configuração.

## Desinstalar do Slack

Se você entrou com o Slack, abra a página Gerenciar apps do seu espaço de trabalho no Slack e remova The Machine. Ela para de ler imediatamente e pede que você entre novamente. O conteúdo que já foi importado continuará disponível. Se você conectou pelo Maton, remova a conexão do Slack no Maton e exclua a chave de API do Maton que forneceu. Um administrador do Slack também pode remover qualquer um dos apps do espaço de trabalho, em Gerenciar apps.
