---
title: Caixa de entrada
area: getting-started
summary: Leia e responda a e-mails e chats, e veja quem está esperando uma resposta.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 3a37945628e129f1
---
## O que aparece na Caixa de entrada

Abra **Caixa de entrada** na barra lateral. No celular, abra o menu primeiro. A Caixa de entrada fica ativada por padrão e só você pode vê-la. Ela reúne conversas das suas contas de e-mail e chat conectadas, da mais recente para a mais antiga.

Cada linha leva à tarefa correspondente em **Para você**, mesmo que a notificação esteja programada para mais tarde. Uma tarefa em **Aguardando outras pessoas** tem um rótulo próprio, que não aparece quando o título da tarefa já começa com "Aguardando". Uma promessa em aberto mostra quem prometeu o quê e, se houver, a data, com um link para a promessa. Tarefas **Parece feito** não aparecem abaixo da conversa, mesmo depois de serem concluídas.

Os e-mails do Salesflare aparecem com o nome do cliente, e o assunto é mostrado como no Gmail. Uma conversa interna mostra o nome da outra pessoa. Se o e-mail mais recente gerou uma tarefa marcada como feita ou como não necessária, a linha ainda leva até ela e mostra esse rótulo. Outras fontes não mostram tarefas concluídas.

- **Caixa de entrada** mostra todas as conversas em aberto, da mais recente para a mais antiga.
- **Tarefa** mostra conversas em aberto com uma tarefa ou promessa que você precisa cumprir.
- **Aguardando** mostra conversas em aberto em que alguém precisa responder ou dar o próximo passo.
- **Adiada**, **Feito** e **Todos** ficam no botão **⋯**, no fim da linha. Depois que você escolhe uma opção, o botão mostra o nome dela. Em telas estreitas, **Aguardando** também pode aparecer ali. A lista **Adiada** mostra abaixo da prévia quando cada conversa vai voltar, começando pela que volta primeiro.

**Tarefa** e **Aguardando** dependem do que ainda falta fazer, independentemente de quem escreveu por último. O seletor de canais filtra qualquer visualização. **Todos** inclui conversas em aberto, adiadas e concluídas.

A opção **Trabalho** ou **Pessoal** na barra lateral também filtra a Caixa de entrada. Enquanto uma delas estiver selecionada, uma linha acima das conversas informa isso, como **Só trabalho**. Toque em **Mostrar todas** nessa linha para voltar a ver todas as conversas.

Cada conversa fica em Trabalho ou Pessoal conforme o assunto, não apenas pela conta em que chegou. Uma conversa do WhatsApp com um colega sobre um negócio aparece em Trabalho, enquanto uma conversa com a família fica em Pessoal. The Machine considera a área das tarefas da conversa e as pessoas que participam dela. Um grupo misto ou uma conversa que ela não consegue classificar fica na área da conta. E-mails de uma conta de trabalho ficam sempre em Trabalho.

Para mudar a área, abra a conversa e escolha **Mover para Trabalho** ou **Mover para Pessoal** no menu **⋮**. A Caixa de entrada guarda sua escolha. Isso só muda onde a conversa aparece: as tarefas continuam na área delas, e o que sua equipe vê não muda.

## Buscar

Selecione a lupa no cabeçalho da Caixa de entrada e comece a digitar um nome, canal ou assunto. Você pode digitar só o começo de cada palavra. A busca também encontra palavras nas mensagens e mostra a mensagem correspondente mais recente de cada conversa. Abra um resultado e volte para continuar a busca de onde parou.

A busca inclui conversas em aberto, adiadas e concluídas. Os filtros de canal e de Trabalho ou Pessoal continuam valendo. Se houver resultados fora desses filtros, escolha **Buscar em todos os lugares** para removê-los.

## Marcar como feita ou adiar

No celular, deslize uma linha para a direita para marcá-la como feita ou para a esquerda para adiá-la. Deslize até o ícone aumentar ou faça um movimento rápido e solte. Um deslize mais curto faz a linha voltar ao lugar. Ao adiar, o seletor de horário é aberto. Se você fechar sem escolher um horário, a linha volta. Em uma conversa adiada ou concluída, deslize para a esquerda para trazê-la de volta.

No computador, passe o cursor sobre uma linha ou selecione-a e escolha **Marcar como feita** ou **Adiar**. Em uma conversa aberta, as duas ações ficam no cabeçalho, ao lado do menu **⋮**, quando ele aparece. Use **Desfazer** depois de qualquer uma das ações ou **Reabrir** em uma conversa concluída.

Marcar uma conversa como feita ou adiá-la também faz o mesmo com as [tarefas](cards.md) em aberto vinculadas a ela. Concluir a última tarefa vinculada também marca uma conversa por e-mail como feita. Um chat, como os do WhatsApp, Signal, Telegram ou Slack, continua na Caixa de entrada até você marcá-lo como feito.

Adiar uma tarefa adia apenas a tarefa, não importa onde você faça isso: em Tarefas, no Telegram, no seu app de tarefas ou em um chat. A conversa continua onde as mensagens a colocaram, com uma linha como "Tarefa adiada até seg. às 09:00 · Enviar a apresentação" abaixo dela. Uma tarefa adiada não entra em **Tarefa** nem em **Aguardando** até voltar.

Quando o adiamento de uma conversa termina, ela volta para perto do início da Caixa de entrada. A posição é definida pelo horário em que voltou, que também aparece na conversa. Até você abri-la, ela fica destacada como nova, com uma linha que informa quando foi adiada, como "Adiada há 3 dias".

Quando outra pessoa escreve em uma conversa adiada, ela volta na hora: para o início da lista, na posição correspondente ao horário da mensagem, e fica como nova até você abri-la. As tarefas adiadas da conversa continuam adiadas até o horário marcado. Suas próprias mensagens, reações e avisos automáticos não fazem a conversa voltar.

Ao abrir uma conversa, você vê entre as mensagens o que fez e quando fez: "Conversa adiada até qua. às 15:11", "Voltou do adiamento", "Adiamento desfeito", "Marcada como feita", "Reaberta" e "Não precisa". Isso também inclui as tarefas, independentemente de onde você fez a alteração ("Feita no Todoist", "Tarefa adiada até seg. às 09:00"). Se o app de tarefas repetir uma alteração, ela aparece uma só vez.

Uma tarefa concluída continua feita, a menos que uma nova mensagem exija que você volte a agir.

Se sua conexão com o Gmail já tiver permissão para mover mensagens, **Marcar como feita** arquiva a conversa no Gmail, e **Adiar** tira a conversa da caixa de entrada do Gmail até ela voltar. Sem essa permissão, e nas contas do Outlook e de outros serviços de e-mail, a alteração acontece apenas na The Machine.

## Abrir e responder

Selecione uma conversa para abri-la. Em uma tela ampla, a lista continua à esquerda. No celular, use a seta para voltar à lista. Se você abriu uma conversa em outro lugar, escolha **Abrir na Caixa de entrada** no menu **⋮**, quando disponível.

Se uma mensagem do LinkedIn, X ou Teams chegar primeiro pelas [Notificações do Android](android.md), uma prévia identificada pode aparecer no fim da conversa. Sua Machine só mostra essa prévia quando consegue identificar a qual chat ela pertence. A mensagem completa substitui a prévia quando a conexão é atualizada.

Os anexos de uma mensagem do [LinkedIn](linkedin.md) aparecem abaixo do texto. Selecione um deles para abrir a conversa no LinkedIn. Se a mensagem mais recente for apenas uma foto, GIF, vídeo ou mensagem de voz, a prévia da Caixa de entrada informa o que foi anexado.

Os balões de chat e os e-mails deixam espaço entre os parágrafos. Uma quebra de linha simples começa uma nova linha sem deixar espaço. E-mails salvos há mais tempo podem demorar para mostrar esse espaçamento: The Machine os atualiza em segundo plano, começando pelos e-mails mais recentes. Em e-mails, selecione os três pontos abaixo de uma resposta para ler o histórico citado quando ele estiver recolhido.

Em e-mails, escolha **Responder** ou **Responder a todos**. Em um chat, digite na caixa na parte de baixo para responder. Ao selecionar **Enviar**, a resposta vai para a mesma conversa, mesmo que você tenha sido a última pessoa a escrever. Em uma mensagem direta do Slack, a resposta vai para a própria mensagem, não para uma conversa em thread. Se não for possível responder, a conversa informa o motivo.

As respostas começam a ser enviadas assim que você seleciona **Enviar**, sem esperar a próxima sincronização da Caixa de entrada. Feche e reabra a conversa para ver a resposta e saber se ela ainda está sendo enviada. O horário da resposta aparece quando o serviço confirma o envio. Alguns serviços espaçam o envio de mensagens seguidas ou pedem que você espere.

Se você abriu a conversa a partir de uma tarefa, a resposta enviada conta para essa tarefa. Na Caixa de entrada, ela também pode contar quando há uma única tarefa claramente vinculada à conversa. **Abrir** no aviso de envio leva você até a tarefa, se houver uma.

Escolha **Cancelar** ao lado de **Aguardando envio** para cancelar uma resposta. Ela sai da conversa, e o texto volta para a caixa de mensagem vazia. Se você já começou outro rascunho ou se a resposta tem arquivos, escolha **Editar** para reabrir o rascunho cancelado. Quando a resposta mostrar **Enviando…**, já será tarde para cancelá-la por aqui.

Ao digitar em uma conversa do WhatsApp ou Signal, você envia uma mensagem simples, sem citar uma mensagem anterior, quer abra o chat pela Caixa de entrada ou por uma tarefa.

Títulos longos de conversas e nomes de remetentes são encurtados para dar espaço aos controles. No computador, passe o cursor sobre eles para ver o texto completo.

Uma borda esmaecida em uma tabela de e-mail indica que há mais colunas fora da tela. Role a tabela para os lados para vê-las.

Nas respostas por e-mail e WhatsApp, toque no clipe para escolher um arquivo, cole uma captura de tela na resposta com Ctrl+V (Cmd+V no Mac) ou arraste arquivos até a conversa. No app para celular, toque na câmera para tirar uma foto. Confira a prévia do anexo antes de enviar.

Solte os arquivos quando **Solte para anexar** aparecer no centro da conversa. Para remover um anexo, use o × no canto superior direito dele. Com o teclado, pressione Tab até o botão de remoção e depois Enter.

Quando você cola um texto com uma imagem, o texto vai para a resposta. A imagem só é anexada se estiver na área de transferência como arquivo. Um link para uma imagem não anexa o arquivo.

Nas mensagens que você envia pelo WhatsApp, um tique cinza significa que a mensagem foi enviada, dois tiques cinza significam que foi entregue, e dois tiques destacados significam que foi lida. Se não for possível saber o status, só o horário aparece. Abrir o chat aqui não envia uma confirmação de leitura. Consulte [WhatsApp](whatsapp.md#what-it-reads).

O [Signal](signal-chats.md) usa tiques dentro de círculos, que ficam preenchidos quando a mensagem é lida. O [Telegram](telegram-chats.md) usa um tique para indicar que a mensagem foi enviada e dois para indicar que foi lida. O [LinkedIn](linkedin.md) mostra **Lida** abaixo da última mensagem que informa como lida. A prévia da Caixa de entrada mostra a mesma marca quando ela aparece na mensagem mais recente.

## Reagir a uma mensagem

Passe o cursor sobre uma mensagem, mantenha o dedo sobre ela no celular ou use Tab até **Reagir à mensagem** e pressione Enter. Escolha um emoji ou abra **Mais reações**. Pressione Escape para fechar o seletor pelo teclado.

Selecione novamente uma reação sua para removê-la, se o app permitir. O Gmail envia a reação como um e-mail, e não é possível removê-la depois que for entregue. Se o seletor não aparecer, a mensagem ou a conexão não permite enviar reações por aqui.

Se a mensagem original não aparecer, uma linha curta informa quem reagiu e cita parte da mensagem, quando disponível.

## Informações da conversa e pessoas

Abra **Informações da conversa** pelo cabeçalho ou pelo menu **⋮**. Você verá quem participa da conversa e as tarefas, fotos, arquivos e links relacionados. Em uma tela larga o suficiente, essa seção fica aberta à direita da conversa.

Nos e-mails do Salesflare, o cabeçalho da conversa e **Informações da conversa** mostram o mesmo cliente que a Caixa de entrada. **Pessoas** lista os outros participantes, incluindo colegas de equipe, mas não você nem a pessoa que já aparece no início. Confira os destinatários na caixa de resposta para ver quem vai recebê-la.

Em outros e-mails com vários participantes, o cabeçalho da conversa mostra os nomes, quando conhecidos, e os endereços de e-mail nos demais casos. **Informações da conversa** mostra o endereço de cada participante.

Selecione o nome ou a foto de alguém em uma mensagem ou em **Informações da conversa** para ver o [perfil](people.md) ou os dados de contato dessa pessoa. Volte para continuar de onde parou.
