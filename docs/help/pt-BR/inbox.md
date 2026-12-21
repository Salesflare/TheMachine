---
title: Caixa de entrada
area: getting-started
summary: Leia e responda a e-mails e chats, e veja quem está esperando resposta de quem.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: e75b80f0b2ccfa7b
---
## O que aparece na Caixa de entrada

Abra **Caixa de entrada** na barra lateral. No celular, abra o menu primeiro. A Caixa de entrada fica ativada por padrão e só você pode vê-la. Ela reúne conversas das suas contas de e-mail e chat conectadas, da mais recente para a mais antiga.

Cada linha leva à tarefa correspondente em **Para você**, mesmo que a notificação esteja programada para aparecer mais tarde. Uma tarefa em **Aguardando outras pessoas** tem um rótulo próprio, que não aparece quando o título da tarefa já começa com "Aguardando". Uma promessa em aberto indica quem prometeu o quê e, se houver, a data, além de um link para a promessa. Tarefas **Parece feito** não aparecem abaixo da conversa, mesmo depois de serem concluídas.

E-mails do Salesflare aparecem com o nome do cliente, e o assunto é exibido como no Gmail. Uma conversa interna mostra o nome da outra pessoa. Se o e-mail mais recente gerou uma tarefa marcada como feita ou **Não precisa**, a linha ainda leva até ela e mostra esse rótulo. Outras fontes não mostram tarefas concluídas.

- **Caixa de entrada** mostra todas as conversas em aberto, da mais recente para a mais antiga.
- **Tarefa** mostra conversas em aberto com uma tarefa ou promessa que você precisa cumprir.
- **Aguardando** mostra conversas em aberto em que alguém precisa responder você ou dar o próximo passo.
- **Adiada**, **Feito** e **Todos** ficam no botão **⋯** no fim da linha. Depois que você escolhe uma opção, o botão mostra o nome dela. Em telas estreitas, **Aguardando** também pode aparecer nesse menu. A lista **Adiada** mostra abaixo da prévia quando cada conversa vai voltar, começando pela mais próxima.

**Tarefa** e **Aguardando** dependem do que ainda precisa ser feito, independentemente de quem escreveu por último. O seletor de canais filtra qualquer visualização. **Todos** inclui conversas em aberto, adiadas e concluídas.

A opção **Trabalho** ou **Pessoal** na barra lateral também filtra a Caixa de entrada. Quando uma delas está ativada, aparece uma linha acima das conversas, como **Só trabalho**. Toque em **Mostrar todas** nessa linha para voltar a ver todas as conversas.

## Buscar

Selecione a lupa no cabeçalho da Caixa de entrada e comece a digitar um nome, canal ou assunto. Você pode digitar só o começo de cada palavra. A busca também encontra palavras nas mensagens e mostra a mensagem correspondente mais recente de cada conversa. Abra um resultado e volte para continuar buscando de onde parou.

A busca inclui conversas em aberto, adiadas e concluídas. Os filtros de canal e de Trabalho ou Pessoal continuam ativos. Se houver resultados fora desses filtros, escolha **Buscar em todos os lugares** para removê-los.

## Marcar como feito ou adiar

No celular, deslize uma linha para a direita para marcá-la como feita ou para a esquerda para adiá-la. Deslize até o ícone aumentar ou faça um movimento rápido e solte. Um movimento mais curto coloca a linha de volta. Ao adiar, o seletor de horário é aberto. Se você fechar sem escolher um horário, a linha volta. Em uma conversa adiada ou concluída, deslize para a esquerda para trazê-la de volta.

No computador, passe o cursor sobre uma linha ou selecione-a com o teclado e escolha **Marcar como feito** ou **Adiar**. Em uma conversa aberta, as duas opções ficam no cabeçalho, ao lado do menu **⋮**, quando ele aparece. Use **Desfazer** depois de qualquer uma delas ou **Reabrir** em uma conversa concluída.

Marcar uma conversa como feita ou adiá-la também faz o mesmo com as [tarefas](cards.md) em aberto vinculadas a ela. Concluir a última tarefa vinculada também marca uma conversa de e-mail como feita. Um chat, como WhatsApp, Signal, Telegram ou Slack, continua na Caixa de entrada até você marcar o próprio chat como feito.

Adiar uma tarefa adia somente a tarefa, não importa onde você faça isso: em Tarefas, no Telegram, no seu app de tarefas ou em um chat. A conversa continua no lugar definido pelas mensagens, com uma linha como "Tarefa adiada até seg. 09:00 · Enviar a apresentação" abaixo dela. Uma tarefa adiada não conta para **Tarefa** nem **Aguardando** até voltar.

Quando o adiamento de uma conversa termina, ela volta para perto do topo da Caixa de entrada. Ela fica na posição correspondente ao horário em que voltou, que também é exibido. Até você abri-la, ela aparece em destaque como nova, com uma linha indicando quando foi adiada, como "Adiada há 3 dias".

Se outra pessoa escrever em uma conversa adiada, ela volta imediatamente: aparece no topo, na posição correspondente ao horário da mensagem, e fica como nova até você abri-la. As tarefas adiadas dessa conversa continuam adiadas até o horário definido. Suas próprias mensagens, reações e avisos automáticos não fazem a conversa voltar.

Uma conversa aberta mostra, entre as mensagens, o que você fez e quando: "Conversa adiada até qua. 15:11", "Voltou do adiamento", "Adiamento cancelado", "Marcada como feita", "Reaberta" e "Não precisa". Isso também vale para as tarefas, independentemente de onde você fez a alteração ("Concluída no Todoist", "Tarefa adiada até seg. 09:00"). Se o seu app de tarefas repetir uma alteração, ela aparece só uma vez.

Uma tarefa concluída continua assim, a menos que uma nova mensagem exija que você volte a agir.

Se a conexão com o Gmail já tiver permissão para mover mensagens, **Marcar como feito** arquiva a conversa no Gmail, e **Adiar** tira a conversa da caixa de entrada do Gmail até ela voltar. Sem essa permissão, e no Outlook e em outras contas de e-mail, a alteração vale apenas na The Machine.

## Abrir e responder

Selecione uma conversa para abri-la. Em uma tela larga, a lista continua à esquerda. No celular, use a seta para voltar à lista. Se você abriu uma conversa de outro lugar, escolha **Abrir na Caixa de entrada** no menu **⋮**, quando essa opção estiver disponível.

Se uma mensagem do LinkedIn, X ou Teams chegou primeiro pelas [Notificações do Android](android.md), uma prévia identificada pode aparecer no fim da conversa. Sua Machine só a mostra quando consegue identificar a qual chat ela pertence. A mensagem completa substitui a prévia quando a conexão é atualizada.

Anexos em uma mensagem do [LinkedIn](linkedin.md) aparecem abaixo do texto. Selecione um para abrir a conversa no LinkedIn. Se a mensagem mais recente for apenas uma foto, GIF, vídeo ou mensagem de voz, a prévia na Caixa de entrada informa o que foi anexado.

Os balões de chat e os e-mails deixam um espaço entre os parágrafos. Uma quebra de linha simples começa uma nova linha sem adicionar espaço. E-mails salvos há mais tempo podem demorar para exibir esse espaçamento: a The Machine os atualiza em segundo plano, começando pelas mensagens mais recentes. Em e-mails, selecione os três pontos abaixo de uma resposta para ler o histórico citado quando ele estiver recolhido.

Em e-mails, escolha **Responder** ou **Responder a todos**. Em um chat, se for possível responder, digite na caixa na parte inferior. A resposta vai para a mesma conversa quando você seleciona **Enviar**, mesmo que tenha sido você quem escreveu por último. Em uma mensagem direta do Slack, ela vai para a própria mensagem, não para uma conversa em thread. Se não for possível responder, a conversa explica o motivo.

As respostas começam a ser enviadas assim que você seleciona **Enviar**, sem esperar a próxima sincronização da Caixa de entrada. Feche e reabra a conversa para ver a resposta e conferir se ela ainda está sendo enviada. O horário aparece quando o serviço confirma o envio. Alguns serviços espaçam mensagens enviadas em sequência ou pedem que você espere.

Se você abriu a conversa a partir de uma tarefa, uma resposta enviada conta para essa tarefa. Se abriu pela Caixa de entrada, ela também pode contar quando há uma única tarefa claramente vinculada à conversa. **Abrir** no aviso de envio leva até essa tarefa, se houver uma.

Selecione **Cancelar** ao lado de **Aguardando envio** para cancelar uma resposta. Ela sai da conversa e o texto volta para a caixa de mensagem vazia. Se você já começou outro rascunho ou se a resposta tem arquivos, selecione **Editar** para reabrir o rascunho cancelado. Quando a resposta mostrar **Enviando…**, já é tarde demais para cancelar por aqui.

Ao digitar em uma conversa do WhatsApp ou Signal, você envia uma mensagem simples, sem citar uma mensagem anterior, tanto se abrir o chat pela Caixa de entrada quanto por uma tarefa.

Títulos de conversas e nomes de remetentes muito longos são encurtados para dar espaço aos controles. No computador, passe o cursor sobre eles para ver o texto completo.

Uma borda esmaecida em uma tabela de e-mail indica que há mais colunas fora da tela. Role a tabela para os lados para vê-las.

Em respostas de e-mail e WhatsApp, toque no clipe para escolher um arquivo, cole uma captura de tela na resposta com Ctrl+V (Cmd+V no Mac) ou solte arquivos na conversa. No app para celular, toque na câmera para tirar uma foto. Confira a prévia do anexo antes de enviar.

Solte os arquivos quando **Solte para anexar** aparecer no centro da conversa. Para remover um anexo, use o × no canto superior direito dele. Com o teclado, pressione Tab até o botão de remoção e depois Enter.

Quando você cola um texto com uma imagem, o texto vai para a resposta. A imagem só é anexada se estiver na área de transferência como arquivo. Um link para uma imagem não anexa um arquivo.

Nas suas mensagens do WhatsApp, uma marca de seleção cinza significa que a mensagem foi enviada, duas marcas cinzas significam que foi entregue e duas marcas destacadas significam que foi lida. Se o status for desconhecido, só o horário aparece. Abrir o chat aqui não envia uma confirmação de leitura. Consulte [WhatsApp](whatsapp.md#what-it-reads).

O [Signal](signal-chats.md) usa marcas de seleção dentro de círculos, preenchidos quando a mensagem é lida. O [Telegram](telegram-chats.md) usa uma marca para indicar que a mensagem foi enviada e duas para indicar que foi lida. O [LinkedIn](linkedin.md) mostra **Lida** abaixo da última mensagem que informa como lida. A prévia na Caixa de entrada mostra a mesma marca quando a mensagem mais recente tem uma.

## Reagir a uma mensagem

Passe o cursor sobre uma mensagem, toque e segure nela no celular ou use Tab até **Reagir à mensagem** e pressione Enter. Escolha um emoji ou abra **Mais reações**. Pressione Escape para fechar o seletor com o teclado.

Selecione novamente uma das suas reações para removê-la, quando o app permitir. O Gmail envia a reação como um e-mail, e não é possível removê-la depois que ela é entregue. Se o seletor não aparecer, a mensagem ou a conexão não permite enviar reações por aqui.

Se a mensagem original não aparecer, uma linha curta informa quem reagiu e cita parte da mensagem, quando disponível.

## Informações da conversa e pessoas

Abra **Informações da conversa** pelo cabeçalho ou pelo menu **⋮**. A tela mostra quem está na conversa e as tarefas, fotos, arquivos e links relacionados. Se a tela for larga o bastante, ela continua aberta à direita da conversa.

Em e-mails do Salesflare, o cabeçalho da conversa e **Informações da conversa** mostram o mesmo cliente que aparece na Caixa de entrada. **Pessoas** lista os outros participantes, incluindo colegas de equipe, mas não inclui você nem a pessoa que já aparece no topo. Confira os destinatários na caixa de resposta para ver quem vai receber sua resposta.

Em outros e-mails com vários participantes, o cabeçalho da conversa mostra os nomes, quando conhecidos, e usa os endereços nos demais casos. **Informações da conversa** mostra o endereço de cada participante.

Selecione o nome ou a foto de uma pessoa em uma mensagem ou em **Informações da conversa** para ver o [perfil](people.md) ou os dados de contato. Volte para continuar lendo de onde parou.
