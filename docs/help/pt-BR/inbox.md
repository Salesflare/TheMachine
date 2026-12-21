---
title: Caixa de entrada
area: getting-started
summary: Leia e responda a e-mails e chats, e veja quem está esperando uma resposta.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: a95102850cf64b17
---
## O que aparece na Caixa de entrada

Abra **Caixa de entrada** na barra lateral. No celular, abra o menu primeiro. A Caixa de entrada vem ativada por padrão e só você pode vê-la. Ela reúne conversas das suas contas de e-mail e chat conectadas, começando pelas mais recentes.

Cada linha leva à tarefa correspondente em **Para você**, mesmo que a notificação esteja programada para mais tarde. Uma tarefa em **Aguardando outras pessoas** tem um rótulo próprio, que não aparece quando o título da tarefa já começa com “Aguardando”. Uma promessa em aberto informa quem prometeu o quê e, se houver, a data, além de um link para a promessa. Tarefas em **Parece feito** não aparecem abaixo da conversa, mesmo depois de serem concluídas.

E-mails do Salesflare aparecem com o nome do cliente, e o assunto é exibido da mesma forma que no Gmail. Uma conversa interna mostra o nome da outra pessoa. Se o e-mail mais recente gerou uma tarefa marcada como feita ou como não necessária, a linha ainda leva à tarefa com esse rótulo. Outras fontes não mostram tarefas concluídas.

- **Caixa de entrada** mostra todas as conversas em aberto, começando pelas mais recentes.
- **Tarefa** mostra conversas em aberto com uma tarefa ou promessa para você cumprir.
- **Aguardando** mostra conversas em aberto em que alguém precisa responder ou dar o próximo passo.
- **Adiada**, **Feito** e **Todos** ficam no botão **⋯** no fim da linha. Depois que você seleciona uma opção, o botão passa a mostrar o nome dela. Em telas estreitas, **Aguardando** também pode ficar nesse menu. A lista **Adiada** mostra, abaixo da prévia, quando cada conversa vai voltar, começando pela mais próxima.

**Tarefa** e **Aguardando** consideram o que ainda falta, independentemente de quem escreveu por último. O seletor de canal filtra qualquer visualização. **Todos** inclui conversas em aberto, adiadas e concluídas.

A opção **Trabalho** ou **Pessoal** na barra lateral também filtra a Caixa de entrada. Quando uma delas está selecionada, uma linha acima das conversas informa isso, como **Só trabalho**. Toque em **Mostrar todas** nessa linha para voltar a ver todas as conversas.

## Buscar

Selecione a lupa no cabeçalho da Caixa de entrada e comece a digitar um nome, canal ou assunto. Você pode digitar só o começo de cada palavra. A busca também encontra palavras nas mensagens e mostra a mensagem correspondente mais recente de cada conversa. Abra um resultado e volte para continuar buscando de onde parou.

A busca inclui conversas em aberto, adiadas e concluídas. Os filtros de canal e de Trabalho ou Pessoal continuam ativos. Se houver resultados fora desses filtros, selecione **Buscar em todos os lugares** para removê-los.

## Marcar como feito ou adiar

No celular, deslize uma linha para a direita para marcá-la como feita ou para a esquerda para adiá-la. Deslize até o ícone aumentar ou faça um gesto rápido e solte. Um gesto mais curto restaura a linha. Ao adiar, o seletor de horário é aberto. Se você fechar sem escolher um horário, a linha volta. Em uma conversa adiada ou concluída, deslize para a esquerda para restaurá-la.

No computador, passe o cursor sobre uma linha ou selecione-a com o teclado e escolha **Marcar como feito** ou **Adiar**. Em uma conversa aberta, as duas ações ficam no cabeçalho, ao lado do menu **⋮**, quando ele aparece. Use **Desfazer** depois de qualquer uma dessas ações ou **Reabrir** em uma conversa concluída.

Marcar uma conversa como feita ou adiá-la também faz o mesmo com as [tarefas](cards.md) em aberto vinculadas a ela. Concluir a última tarefa vinculada também marca uma conversa por e-mail como feita. Um chat, como WhatsApp, Signal, Telegram ou Slack, continua na Caixa de entrada até você marcá-lo como feito.

Adiar uma tarefa adia somente a tarefa, onde quer que você faça isso: em Tarefas, no Telegram, no seu aplicativo de tarefas ou em um chat. A conversa continua no lugar determinado pelas mensagens, com uma linha como “Tarefa adiada até seg. às 09:00 · Enviar a apresentação”. Uma tarefa adiada não conta para **Tarefa** nem para **Aguardando** até voltar.

Quando o adiamento de uma conversa termina, ela volta para perto do topo da Caixa de entrada. Ela é posicionada pelo horário em que voltou e mostra esse horário. Até você abri-la, ela aparece como nova, com uma linha informando quando você a adiou, como “Adiada há 3 dias”.

Quando outra pessoa escreve em uma conversa adiada, ela volta na hora: aparece no topo, na posição indicada pelo horário da mensagem, e fica como nova até você abri-la. As tarefas adiadas vinculadas a ela continuam adiadas até o horário definido. Suas próprias mensagens, reações e avisos automáticos não fazem a conversa voltar.

Uma conversa aberta mostra, entre as mensagens, o que você fez e quando: “Conversa adiada até qua. às 15:11”, “Voltou do adiamento”, “Adiamento cancelado”, “Marcada como feita”, “Reaberta” e “Não precisa”. Isso também vale para as tarefas, independentemente de onde você fez a alteração (“Concluída no Todoist”, “Tarefa adiada até seg. às 09:00”). Uma alteração repetida pelo seu aplicativo de tarefas aparece uma única vez.

Uma tarefa concluída continua feita, a menos que uma nova mensagem exija que você aja nela novamente.

Se a conexão com o Gmail já tiver permissão para mover mensagens, **Marcar como feito** arquiva a conversa no Gmail, e **Adiar** a tira da caixa de entrada do Gmail até a hora de voltar. Sem essa permissão, a alteração só vale na The Machine.

## Abrir e responder

Selecione uma conversa para abri-la. Em uma tela larga, a lista continua à esquerda. No celular, use a seta para voltar à lista. Se você abriu uma conversa de outro lugar, selecione **Abrir na Caixa de entrada** no menu **⋮**, quando essa opção estiver disponível.

Se uma mensagem do LinkedIn, X ou Teams chegou primeiro por meio das [Notificações do Android](android.md), uma prévia identificada pode aparecer no fim da conversa. Sua Machine só a mostra quando consegue identificar a qual chat ela pertence. A mensagem completa substitui a prévia quando a conexão é atualizada.

Os anexos de uma mensagem do [LinkedIn](linkedin.md) aparecem abaixo do texto. Selecione um deles para abrir a conversa no LinkedIn. Se a mensagem mais recente for apenas uma foto, GIF, vídeo ou mensagem de voz, a prévia na Caixa de entrada informa o que foi anexado.

Os balões de chat e os e-mails deixam um espaço entre os parágrafos. Uma única quebra de linha começa uma nova linha sem adicionar espaço. E-mails salvos há mais tempo podem demorar para mostrar esse espaçamento: a The Machine atualiza esses e-mails em segundo plano, começando pelos mais recentes. Em um e-mail, selecione os três pontos abaixo de uma resposta para ler o histórico citado quando ele estiver recolhido.

Em e-mails, escolha **Responder** ou **Responder a todos**. Em um chat que aceita respostas, digite na caixa na parte inferior. A resposta vai para a mesma conversa quando você seleciona **Enviar**, mesmo que tenha sido você quem escreveu por último. Em uma mensagem direta do Slack, ela vai para a própria mensagem, não para uma conversa em thread. Se não for possível responder, a conversa informa o motivo.

As respostas começam a ser enviadas quando você seleciona **Enviar**, sem esperar a próxima sincronização da Caixa de entrada. Feche e abra a conversa novamente para ver a resposta e saber se ela ainda está sendo enviada. A resposta mostra o horário quando o serviço confirma o envio. Alguns serviços espaçam mensagens enviadas em sequência ou pedem que você aguarde.

Se você abriu a conversa a partir de uma tarefa, a resposta enviada conta para essa tarefa. Na Caixa de entrada, ela também pode contar quando há uma única tarefa claramente vinculada à conversa. **Abrir** no aviso de envio leva à tarefa, se houver uma.

Selecione **Cancelar** ao lado de **Aguardando envio** para interromper uma resposta. Ela sai da conversa, e o texto volta para a caixa de mensagem vazia. Se você já tiver começado outro rascunho ou se a resposta tiver arquivos, selecione **Editar** para reabrir o rascunho cancelado. Quando a resposta mostrar **Enviando…**, já será tarde demais para cancelá-la por aqui.

Digitar em uma conversa do WhatsApp ou Signal envia uma mensagem simples, sem citar uma mensagem anterior, quer você abra o chat pela Caixa de entrada ou por uma tarefa.

Títulos longos de conversas e nomes de remetentes são encurtados para dar espaço aos controles. No computador, passe o cursor sobre eles para ver o texto completo.

Uma borda esmaecida em uma tabela de e-mail indica que há mais colunas fora da tela. Role a tabela para o lado para vê-las.

Nas respostas por e-mail e WhatsApp, toque no clipe para escolher um arquivo, cole uma captura de tela na resposta com Ctrl+V (Cmd+V no Mac) ou solte arquivos na conversa. No aplicativo para celular, toque na câmera para tirar uma foto. Confira a prévia do anexo antes de enviar.

Solte os arquivos quando **Solte para anexar** aparecer no centro da conversa. Para remover um anexo, use o × no canto superior direito. Com o teclado, pressione Tab até o botão de remoção e depois Enter.

Quando você cola um texto com uma imagem, o texto vai para a resposta. A imagem só é anexada se estiver na área de transferência como arquivo. Um link para uma imagem não anexa um arquivo.

Nas mensagens que você envia pelo WhatsApp, uma marca de seleção cinza significa que a mensagem foi enviada, duas marcas cinzas significam que foi entregue e duas marcas destacadas significam que foi lida. Se o status for desconhecido, só o horário aparece. Abrir o chat aqui não envia uma confirmação de leitura. Consulte [WhatsApp](whatsapp.md#what-it-reads).

O [Signal](signal-chats.md) usa marcas de seleção circuladas, que ficam preenchidas quando a mensagem é lida. O [Telegram](telegram-chats.md) usa uma marca para indicar que a mensagem foi enviada e duas para indicar que foi lida. O [LinkedIn](linkedin.md) mostra **Lida** abaixo da última mensagem que informa como lida. A prévia na Caixa de entrada mostra a mesma marca quando a mensagem mais recente tem uma.

## Reagir a uma mensagem

Passe o cursor sobre uma mensagem, toque e segure nela no celular ou use Tab até **Reagir à mensagem** e pressione Enter. Escolha um emoji ou abra **Mais reações**. Pressione Escape para fechar o seletor usando o teclado.

Selecione novamente uma reação sua para removê-la, quando o aplicativo permitir. O Gmail envia a reação como um e-mail e não permite removê-la depois da entrega. Se não houver seletor, a mensagem ou a conexão não permite enviar reações por aqui.

Se a mensagem original não aparecer, uma linha curta informa quem reagiu e cita um trecho da mensagem, quando disponível.

## Informações da conversa e pessoas

Abra **Informações da conversa** pelo cabeçalho ou pelo menu **⋮**. A tela mostra quem está na conversa e as tarefas, fotos, arquivos e links relacionados. Em uma tela suficientemente larga, ela continua aberta à direita da conversa.

Nos e-mails do Salesflare, o cabeçalho da conversa e **Informações da conversa** mostram o mesmo cliente que aparece na Caixa de entrada. **Pessoas** lista os outros participantes, incluindo colegas de equipe, mas não inclui você nem a pessoa que já aparece no topo. Confira os destinatários na caixa de resposta para saber quem vai recebê-la.

Em outros e-mails com vários participantes, o cabeçalho da conversa mostra os nomes, quando conhecidos, e usa os endereços nos demais casos. **Informações da conversa** mostra o endereço de cada participante.

Selecione o nome ou a foto de alguém em uma mensagem ou em **Informações da conversa** para ver o [perfil](people.md) ou os dados de contato. Volte para continuar de onde estava na leitura.
