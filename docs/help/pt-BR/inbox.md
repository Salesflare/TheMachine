---
title: Caixa de entrada
area: getting-started
summary: Leia e responda a e-mails e chats, e veja quem está esperando uma resposta de quem.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: ea473693a2d8c289
---
## O que aparece na Caixa de entrada

Abra **Caixa de entrada** na barra lateral. No celular, abra o menu primeiro. A Caixa de entrada fica ativada por padrão e só você pode vê-la. Ela reúne conversas das suas contas de e-mail e chat conectadas, começando pelas mais recentes.

Cada linha tem um link para a tarefa correspondente em **Para você**, mesmo que a notificação esteja programada para mais tarde. Uma tarefa em **Aguardando outras pessoas** tem esse rótulo, que não aparece quando o título da tarefa já começa com "Aguardando". Uma promessa em aberto informa quem prometeu o quê e, se houver, a data, além de um link para a promessa. Tarefas **Parece feito** não aparecem abaixo da conversa, mesmo depois de serem concluídas.

Os e-mails do Salesflare aparecem com o nome do cliente, e o assunto é exibido como no Gmail. Uma conversa interna mostra o nome da outra pessoa. Se o e-mail mais recente gerou uma tarefa marcada como feita ou como não necessária, a linha ainda tem um link para ela com esse rótulo. Outras fontes não mostram tarefas encerradas.

- **Caixa de entrada** mostra todas as conversas em aberto, começando pelas mais recentes.
- **Tarefa** mostra conversas em aberto com uma tarefa ou promessa que você precisa cumprir.
- **Aguardando** mostra conversas em aberto em que alguém precisa responder ou dar o próximo passo.
- **Adiada**, **Feito** e **Todos** ficam no botão **⋯** no fim da linha. Depois que você escolhe uma opção, o botão mostra o nome dela. Em telas estreitas, **Aguardando** também pode ficar nesse menu. A lista **Adiada** mostra quando cada conversa vai voltar, abaixo da prévia, começando pela mais próxima.

**Tarefa** e **Aguardando** dependem do que ainda falta fazer, independentemente de quem escreveu por último. O seletor de canais filtra qualquer visualização. **Todos** inclui conversas em aberto, adiadas e concluídas.

## Buscar

Selecione a lupa no cabeçalho da Caixa de entrada e comece a digitar um nome, canal ou assunto. Você pode digitar apenas o começo de cada palavra. A busca também encontra palavras nas mensagens e mostra a mensagem correspondente mais recente de cada conversa. Abra um resultado e volte para continuar buscando de onde parou.

A busca inclui conversas em aberto, adiadas e concluídas. Os filtros de canal e Trabalho ou Pessoal continuam ativos. Se houver resultados fora desses filtros, escolha **Buscar em todos os lugares** para removê-los.

## Marcar como feito ou adiar

No celular, deslize uma linha para a direita para marcá-la como feita ou para a esquerda para adiá-la. Deslize até o ícone aumentar ou faça um gesto rápido e solte. Um gesto mais curto faz a linha voltar ao lugar. A opção de adiar abre o seletor de horário. Se você fechar sem escolher um horário, a linha volta. Em uma conversa adiada ou concluída, deslize para a esquerda para fazê-la voltar.

No computador, passe o cursor sobre uma linha ou selecione-a e escolha **Marcar como feito** ou **Adiar**. Em uma conversa aberta, as duas ações ficam no cabeçalho, ao lado do menu **⋮**, quando ele aparece. Use **Desfazer** depois de qualquer uma dessas ações ou **Reabrir** em uma conversa concluída.

Marcar uma conversa como feita ou adiá-la faz o mesmo com as [tarefas](cards.md) em aberto vinculadas a ela. Concluir a última tarefa vinculada também marca uma conversa de e-mail como feita. Um chat, como os do WhatsApp, Signal, Telegram ou Slack, continua na Caixa de entrada até você marcá-lo como feito.

Adiar uma tarefa adia somente a tarefa, independentemente de onde você fizer isso: em Tarefas, no Telegram, no seu app de tarefas ou em um chat. A conversa continua onde as mensagens a colocam, com uma linha como "Tarefa adiada até seg. 09:00 · Enviar a apresentação" abaixo dela. Uma tarefa adiada não conta para **Tarefa** nem **Aguardando** até voltar.

Quando o adiamento de uma conversa termina, ela volta para perto do início da Caixa de entrada. A posição é definida pelo horário em que voltou, que também é exibido. Até você abri-la, ela aparece como nova, com uma linha indicando quando foi adiada, como "Adiada há 3 dias".

Se alguém escrever em uma conversa adiada, ela volta na hora: vai para o início, aparece na posição correspondente ao horário da mensagem e fica marcada como nova até você abri-la. As tarefas adiadas da conversa continuam adiadas até o horário definido. Suas próprias mensagens, reações e notificações automáticas não fazem a conversa voltar.

Uma conversa aberta mostra o que você fez entre as mensagens e quando fez: "Conversa adiada até qua. 15:11", "Voltou do adiamento", "Adiamento cancelado", "Marcada como feita", "Reaberta" e "Não precisa". Isso também inclui as tarefas, independentemente de onde você fez a alteração ("Concluída no Todoist", "Tarefa adiada até seg. 09:00"). Se o seu app de tarefas repetir uma alteração, ela aparece uma só vez.

Uma tarefa concluída continua feita, a menos que uma nova mensagem exija que você volte a agir.

Se a conexão com o Gmail já tiver permissão para mover mensagens, **Marcar como feito** arquiva a conversa no Gmail, e **Adiar** a tira da Caixa de entrada do Gmail até ela voltar. Sem essa permissão, a alteração vale apenas na The Machine.

## Abrir e responder

Selecione uma conversa para abri-la. Em uma tela larga, a lista continua à esquerda. No celular, use a seta para voltar à lista. Se você abriu uma conversa de outro lugar, escolha **Abrir na Caixa de entrada** no menu **⋮**, quando disponível.

Se uma mensagem do LinkedIn, X ou Teams chegou primeiro pelas [Notificações do Android](android.md), uma prévia identificada pode aparecer no fim da conversa. Sua Machine só a mostra quando consegue saber a qual chat ela pertence. A mensagem completa substitui a prévia quando a conexão é atualizada.

Os balões de chat e os e-mails deixam espaço entre os parágrafos. Uma única quebra de linha começa uma nova linha sem adicionar espaço. E-mails antigos salvos podem demorar para mostrar esse espaçamento: a The Machine os atualiza em segundo plano, começando pelas mensagens recentes. No e-mail, selecione os três pontos abaixo de uma resposta para ler o histórico citado quando ele estiver recolhido.

No e-mail, escolha **Responder** ou **Responder a todos**. Em um chat em que você pode responder, digite na caixa na parte de baixo. Ao pressionar **Enviar**, a resposta vai para a mesma conversa, mesmo que você tenha sido a última pessoa a escrever. Em uma mensagem direta do Slack, ela vai para a própria mensagem, não para uma thread. Se não for possível responder, a conversa explica o motivo.

As respostas começam a ser enviadas quando você pressiona **Enviar**, sem esperar a próxima sincronização da Caixa de entrada. Feche e abra a conversa de novo para ver a resposta e conferir se ela ainda está sendo enviada. A resposta mostra o horário quando o serviço confirma o envio. Alguns serviços espaçam mensagens sucessivas ou pedem que você aguarde.

Se você abriu a conversa por uma tarefa, a resposta enviada conta para essa tarefa. Na Caixa de entrada, ela também pode contar quando há uma única tarefa claramente vinculada à conversa. **Abrir**, na notificação de envio, leva você à tarefa, se houver uma.

Escolha **Cancelar** ao lado de **Aguardando envio** para interromper uma resposta. Ela sai da conversa e o texto volta para a caixa de mensagem vazia. Se você já começou outro rascunho ou se a resposta tiver arquivos, escolha **Editar** para reabrir o rascunho cancelado. Quando a resposta mostrar **Enviando…**, já será tarde demais para cancelar por aqui.

Ao digitar em uma conversa do WhatsApp ou Signal, você envia uma mensagem simples, sem citar uma mensagem anterior, quer abra o chat pela Caixa de entrada, quer por uma tarefa.

Títulos de conversa e nomes de remetentes longos são encurtados para dar espaço aos controles. No computador, passe o cursor sobre eles para ver o texto completo.

Uma borda esmaecida em uma tabela de e-mail indica que há mais colunas fora da tela. Role a tabela para os lados para vê-las.

Nas respostas de e-mail e WhatsApp, toque no clipe para escolher um arquivo, cole uma captura de tela na resposta com Ctrl+V (Cmd+V no Mac) ou solte arquivos na conversa. No app para celular, toque na câmera para tirar uma foto. Confira a prévia dos anexos antes de enviar.

Solte os arquivos quando **Solte para anexar** aparecer no centro da conversa. Para remover um anexo, use o × no canto superior direito. Com o teclado, pressione Tab até o botão de remover e depois Enter.

Quando você cola um texto com uma imagem, o texto vai para a resposta. A imagem só é anexada se estiver na área de transferência como arquivo. Um link para uma imagem, sozinho, não anexa um arquivo.

Nas mensagens que você envia pelo WhatsApp, um tique cinza significa que a mensagem foi enviada, dois tiques cinza significam que foi entregue e dois tiques destacados significam que foi lida. Se não for possível saber o status, só o horário aparece. Abrir o chat por aqui não envia uma confirmação de leitura. Consulte [WhatsApp](whatsapp.md#what-it-reads).

O [Signal](signal-chats.md) usa tiques dentro de círculos, que ficam preenchidos quando a mensagem é lida. O [Telegram](telegram-chats.md) usa um tique para indicar que a mensagem foi enviada e dois para indicar que foi lida. O [LinkedIn](linkedin.md) mostra **Lida** abaixo da última mensagem que informa como lida. A prévia da Caixa de entrada mostra o mesmo indicador quando a mensagem mais recente tem um.

## Reagir a uma mensagem

Passe o cursor sobre uma mensagem, mantenha-a pressionada no celular ou use Tab até **Reagir à mensagem** e pressione Enter. Escolha um emoji ou abra **Mais reações**. Pressione Escape para fechar o seletor pelo teclado.

Selecione novamente uma reação sua para removê-la, quando o app permitir. O Gmail envia a reação como um e-mail e não é possível removê-la depois que é entregue. Se o seletor não aparecer, a mensagem ou a conexão não permite enviar reações por aqui.

Se a mensagem original não aparecer, uma linha curta informa quem reagiu e cita uma parte da mensagem, quando disponível.

## Informações da conversa e pessoas

Abra **Informações da conversa** pelo cabeçalho ou pelo menu **⋮**. A seção mostra quem participa da conversa e as tarefas, fotos, arquivos e links relacionados. Se a tela for larga o bastante, ela fica aberta à direita da conversa.

Nos e-mails do Salesflare, o cabeçalho da conversa e **Informações da conversa** mostram o mesmo cliente que a Caixa de entrada. **Pessoas** lista os outros participantes, inclusive colegas de equipe, mas não inclui você nem a pessoa que já aparece no início. Confira os destinatários na caixa de resposta para ver quem vai recebê-la.

Em outros e-mails com vários participantes, o cabeçalho da conversa mostra os nomes, quando conhecidos, e usa os endereços nos demais casos. **Informações da conversa** mostra o endereço de cada participante.

Selecione o nome ou a foto de alguém em uma mensagem ou em **Informações da conversa** para ver o [perfil](people.md) ou os dados de contato. Volte para continuar de onde parou.
