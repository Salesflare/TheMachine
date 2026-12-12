---
title: Caixa de entrada
area: getting-started
summary: Leia e responda a e-mails e chats, e veja quem está esperando uma resposta de quem.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, threads, delivery status, read receipts
translated: f8d8e37a01fd0b98
---
## O que aparece na Caixa de entrada

Abra **Caixa de entrada** na barra lateral. No celular, abra o menu primeiro. A Caixa de entrada fica ativada por padrão e só você pode vê-la. Ela reúne conversas das suas contas de e-mail e chat conectadas, começando pelas mais recentes.

Cada linha leva à tarefa correspondente em **Para você**, mesmo que a notificação esteja programada para mais tarde. Uma tarefa em **Aguardando outras pessoas** tem um rótulo próprio, assim como uma promessa em aberto. Tarefas em **Parece feito** não aparecem abaixo da conversa, mesmo depois de serem concluídas.

Os e-mails do Salesflare aparecem com o nome do cliente, e o assunto é exibido como no Gmail. Uma conversa interna mostra o nome da outra pessoa. Se o e-mail mais recente gerou uma tarefa marcada como feita ou como não necessária, a linha ainda leva até ela com esse rótulo. Outras fontes não mostram tarefas concluídas.

- **Caixa de entrada** mostra todas as conversas em aberto, começando pelas mais recentes.
- **Tarefa** mostra conversas em aberto com uma tarefa ou promessa que você precisa cumprir.
- **Aguardando** mostra conversas em aberto em que alguém precisa responder ou dar o próximo passo.
- Abra **…** para ver **Adiada**, **Feito** e **Todos**. A lista **Adiada** mostra quando cada conversa volta, abaixo da prévia, começando pelas que voltam primeiro.

**Tarefa** e **Aguardando** se baseiam no que ainda falta fazer, independentemente de quem enviou a última mensagem. O seletor de canais filtra qualquer visualização. **Todos** inclui conversas em aberto, adiadas e concluídas.

## Marcar como feito ou adiar

No computador, passe o cursor sobre uma linha ou coloque o foco nela. No celular, deslize para a esquerda ou toque e mantenha pressionado. Escolha **Marcar como feito** ou **Adiar**. Em uma conversa aberta, as duas ações ficam no cabeçalho, ao lado do menu **⋮**, quando ele aparece. Use **Desfazer** depois de qualquer uma das ações ou **Reabrir** em uma conversa concluída.

Marcar uma conversa como feita ou adiá-la também faz o mesmo com as [tarefas](cards.md) em aberto vinculadas a ela. **Adiar** uma tarefa também adia a conversa. **Marcar como feito** fecha a conversa quando não há mais tarefas vinculadas em aberto. Reabrir ou cancelar o adiamento da tarefa traz a conversa de volta.

Quando o adiamento termina, a conversa e a tarefa adiada aparecem perto do topo das listas. Uma nova mensagem recebida traz a conversa e todas as tarefas adiadas vinculadas de volta, sem esperar por uma revisão. Uma tarefa concluída continua feita, a menos que a nova mensagem exija que você volte a agir.

Se a conexão com o Gmail já tiver permissão para mover mensagens, **Marcar como feito** arquiva a conversa no Gmail, e **Adiar** a tira da caixa de entrada do Gmail até que ela volte. Sem essa permissão, a alteração se aplica somente na The Machine.

## Abrir e responder

Selecione uma conversa para abri-la. Em uma tela larga, a lista continua à esquerda. No celular, use a seta para voltar à lista. Se você abriu uma conversa de outro lugar, escolha **Abrir na Caixa de entrada** no menu **⋮**, quando essa opção estiver disponível.

Balões de chat e e-mails deixam espaço entre os parágrafos. Uma quebra de linha simples inicia outra linha sem adicionar espaço. E-mails salvos há mais tempo podem demorar para mostrar esse espaçamento: The Machine os atualiza em segundo plano, começando pelos e-mails mais recentes. No e-mail, selecione os três pontos abaixo de uma resposta para ler o histórico citado quando ele estiver recolhido.

Para e-mails, escolha **Responder** ou **Responder a todos**. Em um chat que permite resposta, digite na caixa na parte inferior. A resposta vai para a mesma conversa quando você seleciona **Enviar**. Se não for possível responder, a conversa explica o motivo.

As respostas começam a ser enviadas assim que você seleciona **Enviar**, sem esperar pela próxima sincronização da Caixa de entrada. A resposta mostra o horário quando o serviço confirma o envio. Alguns serviços espaçam o envio de mensagens consecutivas ou pedem que você espere.

Selecione **Cancelar** ao lado de **Aguardando envio** para interromper uma resposta. Ela sai da conversa, e o texto volta para a caixa de mensagem vazia. Se você já começou outro rascunho ou se a resposta tem arquivos, selecione **Editar** para reabrir o rascunho cancelado. Quando a resposta mostrar **Enviando…**, já será tarde demais para cancelar por aqui.

Ao digitar em uma conversa do WhatsApp ou do Signal, você envia uma mensagem simples, sem citar uma mensagem anterior, quer abra o chat pela Caixa de entrada, quer por uma tarefa.

Títulos longos de conversa e nomes de remetentes são encurtados para dar espaço aos controles. No computador, passe o cursor sobre eles para ver o texto completo.

Uma borda esmaecida em uma tabela de e-mail indica que há mais colunas fora da tela. Role a tabela para os lados para vê-las.

Nas respostas por e-mail e WhatsApp, toque no clipe para escolher um arquivo, cole uma captura de tela na resposta com Ctrl+V (Cmd+V no Mac) ou solte arquivos na conversa. No app para celular, toque na câmera para tirar uma foto. Confira a prévia do anexo antes de enviar.

Solte os arquivos quando **Solte para anexar** aparecer no centro da conversa. Para remover um anexo, use o × no canto superior direito. Com o teclado, pressione Tab até o botão de remoção e depois Enter.

Quando você cola texto com uma imagem, o texto vai para a resposta. A imagem só é anexada se estiver na área de transferência como arquivo. Um link de imagem, sozinho, não anexa um arquivo.

Nas suas mensagens do WhatsApp, uma marca de seleção cinza significa que a mensagem foi enviada, duas marcas cinzas significam que foi entregue e duas marcas destacadas significam que foi lida. Se o status for desconhecido, só o horário aparece. Abrir o chat aqui não envia uma confirmação de leitura. Consulte [WhatsApp](whatsapp.md#what-it-reads).

O [Signal](signal-chats.md) usa marcas de seleção circuladas, que ficam preenchidas quando a mensagem é lida. O [Telegram](telegram-chats.md) usa uma marca para indicar que a mensagem foi enviada e duas para indicar que foi lida. O [LinkedIn](linkedin.md) mostra **Lida** abaixo da última mensagem que informa como lida. A prévia da Caixa de entrada mostra a mesma marca quando ela aparece na mensagem mais recente.

## Reagir a uma mensagem

Passe o cursor sobre uma mensagem, toque e mantenha pressionado no celular ou pressione Tab até **Reagir à mensagem** e depois Enter. Escolha um emoji ou abra **Mais reações**. Pressione Escape para fechar o seletor usando o teclado.

Selecione novamente uma reação sua para removê-la, quando o app permitir. O Gmail envia a reação como um e-mail, e não é possível removê-la depois que ela é entregue. Se o seletor não aparecer, a mensagem ou a conexão não permite enviar reações por aqui.

Se a mensagem original não aparecer, uma linha curta informa quem reagiu e cita parte da mensagem, quando disponível.

## Informações da conversa e pessoas

Abra **Informações da conversa** pelo cabeçalho ou pelo menu **⋮**. Você verá quem participa da conversa e as tarefas, fotos, arquivos e links relacionados. Em uma tela larga o bastante, o painel permanece aberto à direita da conversa.

Nos e-mails do Salesflare, o cabeçalho da conversa e **Informações da conversa** mostram o mesmo cliente que a Caixa de entrada. **Pessoas** lista os outros participantes, incluindo colegas de equipe, e não inclui você nem a pessoa que já aparece no topo. Confira os destinatários na caixa de resposta para ver quem vai recebê-la.

Em outros e-mails com vários participantes, o cabeçalho da conversa mostra os nomes, quando conhecidos, e usa os endereços nos demais casos. **Informações da conversa** mostra o endereço de cada participante.

Selecione o nome ou a foto de alguém em uma mensagem ou em **Informações da conversa** para ver o [perfil](people.md) ou os dados de contato da pessoa. Volte para continuar de onde parou.
