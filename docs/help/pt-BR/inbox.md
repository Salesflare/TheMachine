---
title: Caixa de entrada
area: getting-started
summary: Leia e responda a e-mails e chats, e veja quem está esperando uma resposta de quem.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 8f0dfdabe12c4744
---
## O que aparece na Caixa de entrada

Abra **Caixa de entrada** na barra lateral. No celular, abra o menu primeiro. A Caixa de entrada fica ativada por padrão e só você pode vê-la. Ela reúne conversas das suas contas de e-mail e chat conectadas, começando pelas mais recentes.

Cada linha leva à tarefa correspondente em **Para você**, mesmo que a notificação esteja programada para mais tarde. Uma tarefa em **Aguardando outras pessoas** tem um rótulo próprio, que não aparece quando o título da tarefa já começa com "Aguardando". Uma promessa em aberto informa quem prometeu o quê e, se houver, a data, com um link para a promessa. As tarefas **Parece feito** não aparecem na conversa, mesmo depois de serem concluídas.

Os e-mails do Salesflare aparecem com o nome do cliente, e o assunto é exibido como no Gmail. Uma conversa interna mostra o nome da outra pessoa. Se o e-mail mais recente gerou uma tarefa marcada como feita ou como não necessária, a linha ainda leva a ela e mostra esse rótulo. Outras fontes não mostram tarefas concluídas.

- **Caixa de entrada** mostra todas as conversas em aberto, começando pelas mais recentes.
- **Tarefa** mostra conversas em aberto com uma tarefa ou promessa que você precisa cumprir.
- **Aguardando** mostra conversas em aberto em que alguém precisa responder ou dar o próximo passo.
- **Adiada**, **Feito** e **Todos** ficam no botão **⋯** no fim da linha. Depois que você escolhe uma opção, o botão mostra o nome dela. Em uma tela estreita, **Aguardando** também pode ficar nesse menu. A lista **Adiada** mostra, abaixo da prévia, quando cada conversa vai voltar, começando pela mais próxima.

**Tarefa** e **Aguardando** dependem do que ainda precisa ser feito, independentemente de quem escreveu por último. O seletor de canais filtra qualquer visualização. **Todos** inclui conversas em aberto, adiadas e concluídas.

## Marcar como feito ou adiar

No celular, deslize uma linha para a direita para marcá-la como feita ou para a esquerda para adiá-la. Deslize até o ícone aumentar ou faça um movimento rápido e solte. Um deslize mais curto coloca a linha de volta no lugar. Ao adiar, o seletor de horário é aberto. Se você fechar sem escolher um horário, a linha volta. Em uma conversa adiada ou concluída, deslize para a esquerda para trazê-la de volta.

No computador, passe o cursor sobre uma linha, ou selecione-a, e escolha **Marcar como feito** ou **Adiar**. Em uma conversa aberta, as duas opções ficam no cabeçalho, ao lado do menu **⋮**, quando ele aparece. Use **Desfazer** depois de qualquer uma das ações ou **Reabrir** em uma conversa concluída.

Marcar uma conversa como feita ou adiá-la também faz o mesmo com as [tarefas](cards.md) em aberto vinculadas a ela. Ao concluir a última tarefa vinculada, uma conversa por e-mail também é marcada como feita. Um chat, como WhatsApp, Signal, Telegram ou Slack, continua na Caixa de entrada até você marcar o próprio chat como feito.

Adiar uma tarefa adia somente a tarefa, não importa onde você faça isso: em Tarefas, Telegram, no seu app de tarefas ou em um chat. A conversa continua no lugar determinado pelas mensagens, com uma linha como "Tarefa adiada até seg. 09:00 · Enviar a apresentação" abaixo dela. Uma tarefa adiada não entra em **Tarefa** nem em **Aguardando** até voltar.

Quando o adiamento de uma conversa termina, ela volta para perto do início da Caixa de entrada. Ela é posicionada pelo horário em que voltou e mostra esse horário. Até você abri-la, ela aparece como nova, com uma linha que informa quando foi adiada, como "Adiada há 3 dias".

Se outra pessoa escrever em uma conversa adiada, ela volta na hora: aparece no início, posicionada pelo horário da mensagem, e fica como nova até você abri-la. As tarefas adiadas da conversa continuam adiadas até o horário definido. Suas próprias mensagens, reações e notificações automáticas não fazem a conversa voltar.

Ao abrir uma conversa, você vê entre as mensagens o que fez nela e quando: "Conversa adiada até qua. 15:11", "Voltou do adiamento", "Adiamento cancelado", "Marcada como feita", "Reaberta" e "Não precisa". Isso também inclui as tarefas, independentemente de onde você fez a alteração ("Concluída no Todoist", "Tarefa adiada até seg. 09:00"). Se o seu app de tarefas repetir uma alteração, ela aparece uma única vez.

Uma tarefa concluída continua feita, a menos que uma nova mensagem exija que você volte a agir.

Se a conexão com o Gmail já tiver permissão para mover mensagens, **Marcar como feito** arquiva a conversa no Gmail, e **Adiar** tira a conversa da caixa de entrada do Gmail até ela voltar. Sem essa permissão, a alteração vale apenas na The Machine.

## Abrir e responder

Selecione uma conversa para abri-la. Em uma tela larga, a lista continua à esquerda. No celular, use a seta para voltar à lista. Se você abriu uma conversa em outro lugar, escolha **Abrir na Caixa de entrada** no menu **⋮**, quando disponível.

Se uma mensagem do LinkedIn, X ou Teams chegou primeiro pelas [Notificações do Android](android.md), uma prévia identificada pode aparecer no fim da conversa. Sua Machine só mostra essa prévia quando consegue identificar a qual chat ela pertence. Quando a conexão é atualizada, a mensagem completa substitui a prévia.

Os balões de chat e os e-mails deixam espaço entre os parágrafos. Uma única quebra de linha começa uma nova linha sem adicionar espaço. Pode levar um tempo para e-mails antigos salvos aparecerem com esse espaçamento: A The Machine os atualiza em segundo plano, começando pelas mensagens mais recentes. No e-mail, selecione os três pontos abaixo de uma resposta para ler o histórico citado quando ele estiver recolhido.

No e-mail, escolha **Responder** ou **Responder a todos**. Em um chat em que você pode responder, escreva na caixa na parte de baixo. Ao pressionar **Enviar**, a resposta vai para a mesma conversa, mesmo que você tenha sido a última pessoa a escrever. Em uma mensagem direta do Slack, ela vai para a própria mensagem, não para uma conversa em thread. Se não for possível responder, a conversa explica o motivo.

As respostas começam a ser enviadas quando você pressiona **Enviar**, sem esperar a próxima sincronização da Caixa de entrada. O horário da resposta aparece quando o serviço confirma o envio. Alguns serviços espaçam mensagens consecutivas ou pedem que você aguarde.

Escolha **Cancelar** ao lado de **Aguardando envio** para interromper uma resposta. Ela sai da conversa, e o texto volta para a caixa de mensagem vazia. Se você já começou outro rascunho ou se a resposta tiver arquivos, escolha **Editar** para reabrir o rascunho cancelado. Quando a resposta mostra **Enviando…**, já é tarde para cancelar por aqui.

Ao escrever em uma conversa do WhatsApp ou Signal, você envia uma mensagem simples, sem citar uma mensagem anterior, seja ao abrir o chat pela Caixa de entrada ou por uma tarefa.

Títulos longos de conversas e nomes de remetentes são encurtados para dar espaço aos controles. No computador, passe o cursor sobre eles para ver o texto completo.

Uma borda esmaecida em uma tabela de e-mail indica que há mais colunas fora da área visível. Role a tabela para os lados para vê-las.

Nas respostas por e-mail e WhatsApp, toque no clipe para escolher um arquivo, cole uma captura de tela na resposta com Ctrl+V (Cmd+V em um Mac) ou solte arquivos na conversa. No app para celular, toque na câmera para tirar uma foto. Confira a prévia do anexo antes de enviar.

Solte os arquivos quando **Solte para anexar** aparecer no centro da conversa. Para remover um anexo, use o × no canto superior direito dele. Com o teclado, pressione Tab até o botão de remoção e, em seguida, Enter.

Quando você cola um texto com uma imagem, o texto vai para a resposta. A imagem só é anexada se estiver na área de transferência como um arquivo. Um link para uma imagem, por si só, não anexa um arquivo.

Nas suas mensagens do WhatsApp, um tique cinza significa que a mensagem foi enviada, dois tiques cinza significam que foi entregue, e dois tiques destacados significam que foi lida. Se não for possível saber o status, só o horário aparece. Abrir o chat aqui não envia uma confirmação de leitura. Consulte [WhatsApp](whatsapp.md#what-it-reads).

O [Signal](signal-chats.md) usa tiques circulados, que ficam preenchidos quando a mensagem é lida. O [Telegram](telegram-chats.md) usa um tique para indicar que a mensagem foi enviada e dois para indicar que foi lida. O [LinkedIn](linkedin.md) mostra **Lida** abaixo da última mensagem que indica como lida. A prévia da Caixa de entrada mostra o mesmo indicador quando a mensagem mais recente tem um.

## Reagir a uma mensagem

Passe o cursor sobre uma mensagem, toque e segure nela no celular ou use Tab até **Reagir à mensagem** e pressione Enter. Escolha um emoji ou abra **Mais reações**. Pressione Escape para fechar o seletor usando o teclado.

Selecione novamente uma das suas reações para removê-la, se o app permitir. O Gmail envia a reação como um e-mail e não é possível removê-la depois da entrega. Se o seletor não aparecer, a mensagem ou a conexão não permite enviar reações por aqui.

Se a mensagem original não aparecer, uma linha curta informa quem reagiu e cita uma parte da mensagem, quando disponível.

## Informações da conversa e pessoas

Abra **Informações da conversa** pelo cabeçalho ou pelo menu **⋮**. Essa opção mostra quem está na conversa e as tarefas, fotos, arquivos e links relacionados. Em uma tela larga o bastante, ela permanece aberta à direita da conversa.

Nos e-mails do Salesflare, o cabeçalho da conversa e **Informações da conversa** mostram o mesmo cliente que aparece na Caixa de entrada. **Pessoas** lista os outros participantes, incluindo colegas da equipe, mas não inclui você nem a pessoa que já aparece no topo. Confira os destinatários na caixa de resposta para ver quem vai recebê-la.

Em outros e-mails com vários participantes, o cabeçalho da conversa mostra os nomes, quando conhecidos, e usa os endereços caso contrário. **Informações da conversa** mostra o endereço de cada participante.

Selecione o nome ou a foto de uma pessoa em uma mensagem ou em **Informações da conversa** para ver o [perfil](people.md) ou os dados de contato dela. Volte para continuar de onde parou.
