---
title: Caixa de entrada
area: getting-started
summary: Leia e responda a e-mails e chats, e veja quem está esperando uma resposta.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 0b7f719fcb17cd1c
---
## O que aparece na Caixa de entrada

Abra **Caixa de entrada** na barra lateral. No celular, abra o menu primeiro. A Caixa de entrada fica ativada por padrão e só você pode vê-la. Ela reúne conversas das suas contas de e-mail e chat conectadas, começando pelas mais recentes.

Cada linha tem um link para a tarefa correspondente em **Para você**, mesmo que a notificação esteja programada para mais tarde. Uma tarefa em **Aguardando outras pessoas** tem seu próprio rótulo, que não aparece se o título da tarefa já começar com "Aguardando". Uma promessa em aberto mostra quem prometeu o quê e a data, se houver, com um link para a promessa. As tarefas **Parece feito** não aparecem abaixo da conversa, mesmo depois de serem concluídas.

Os e-mails do Salesflare aparecem com o nome do cliente, e o assunto é exibido como no Gmail. Uma conversa interna mostra o nome da outra pessoa. Se o e-mail mais recente gerou uma tarefa marcada como feita ou como não necessária, a linha ainda leva a ela e mostra esse rótulo. Outras fontes não mostram tarefas concluídas.

- **Caixa de entrada** mostra todas as conversas em aberto, começando pelas mais recentes.
- **Tarefa** mostra conversas em aberto com uma tarefa ou promessa que você precisa cumprir.
- **Aguardando** mostra conversas em aberto em que alguém precisa responder ou dar o próximo passo.
- **Adiada**, **Feito** e **Todos** ficam no botão **⋯**, no fim da linha. Depois que você escolhe uma opção, o botão mostra o nome dela. Em telas estreitas, **Aguardando** também pode aparecer nesse menu. A lista **Adiada** mostra abaixo da prévia quando cada conversa vai voltar, começando pela mais próxima.

**Tarefa** e **Aguardando** dependem do que ainda precisa ser feito, independentemente de quem escreveu por último. O seletor de canais filtra qualquer visualização. **Todos** inclui conversas em aberto, adiadas e concluídas.

## Buscar

Selecione a lupa no cabeçalho da Caixa de entrada e comece a digitar um nome, canal ou assunto. Você pode digitar só o começo de cada palavra. A busca também encontra palavras nas mensagens e mostra a mensagem correspondente mais recente de cada conversa. Abra um resultado e volte para continuar buscando de onde parou.

A busca inclui conversas em aberto, adiadas e concluídas. Os filtros de canal e Trabalho ou Pessoal continuam valendo. Se houver resultados fora desses filtros, selecione **Buscar em todos os lugares** para removê-los.

## Marcar como feito ou adiar

No celular, deslize uma linha para a direita para marcá-la como feita ou para a esquerda para adiá-la. Deslize até o ícone aumentar ou faça um movimento rápido e solte. Com um deslize mais curto, a linha volta ao lugar. Ao adiar, o seletor de horário é aberto. Se você fechá-lo sem escolher um horário, a linha volta. Em uma conversa adiada ou concluída, deslize para a esquerda para trazê-la de volta.

No computador, passe o cursor sobre uma linha ou selecione-a com o teclado e escolha **Marcar como feito** ou **Adiar**. Em uma conversa aberta, as duas opções ficam no cabeçalho, ao lado do menu **⋮**, quando ele aparece. Use **Desfazer** depois de qualquer uma dessas ações ou **Reabrir** em uma conversa concluída.

Marcar uma conversa como feita ou adiá-la também faz isso com as [tarefas](cards.md) em aberto associadas a ela. Ao concluir a última tarefa associada, uma conversa por e-mail também é marcada como feita. Um chat, como WhatsApp, Signal, Telegram ou Slack, continua na Caixa de entrada até você marcá-lo como feito.

Adiar uma tarefa adia só a tarefa, onde quer que você faça isso: em Tarefas, no Telegram, no seu app de tarefas ou em um chat. A conversa continua no lugar determinado pelas mensagens, com uma linha como "Tarefa adiada até seg. às 09:00 · Enviar a apresentação" abaixo dela. Uma tarefa adiada não conta para **Tarefa** ou **Aguardando** até voltar.

Quando o adiamento de uma conversa termina, ela volta para perto do topo da Caixa de entrada. Ela é posicionada pelo horário em que voltou, que também é exibido. Até você abri-la, ela aparece em destaque como nova, com uma linha informando quando você a adiou, como "Adiada há 3 dias".

Se outra pessoa escrever em uma conversa adiada, ela volta na hora: aparece no topo, na posição correspondente ao horário da mensagem, e como nova até você abri-la. As tarefas adiadas associadas a ela continuam adiadas até o horário definido. Suas próprias mensagens, reações e notificações automáticas não fazem a conversa voltar.

Ao abrir uma conversa, você vê entre as mensagens o que fez nela e quando: "Conversa adiada até qua. às 15:11", "Voltou do adiamento", "Adiamento cancelado", "Marcada como feita", "Reaberta" e "Não precisa". Isso também inclui as tarefas, independentemente de onde você tomou a decisão ("Concluída no Todoist", "Tarefa adiada até seg. às 09:00"). Uma alteração repetida pelo seu app de tarefas aparece uma vez só.

Uma tarefa concluída continua feita, a menos que uma nova mensagem exija que você volte a agir.

Se a conexão com o Gmail já tiver permissão para mover mensagens, **Marcar como feito** arquiva a conversa no Gmail, e **Adiar** a remove da Caixa de entrada do Gmail até que ela volte. Sem essa permissão, a alteração vale apenas na The Machine.

## Abrir e responder

Selecione uma conversa para abri-la. Em uma tela larga, a lista continua à esquerda. No celular, use a seta para voltar à lista. Se você abriu uma conversa de outro lugar, escolha **Abrir na Caixa de entrada** no menu **⋮**, quando essa opção estiver disponível.

Se uma mensagem do LinkedIn, X ou Teams chegou primeiro por meio das [Notificações do Android](android.md), uma prévia identificada pode aparecer na parte inferior da conversa. Sua Machine só mostra essa prévia quando consegue identificar a qual chat ela pertence. A mensagem completa substitui a prévia quando a conexão é atualizada.

Os balões de chat e os e-mails têm espaço entre os parágrafos. Uma quebra de linha simples inicia uma nova linha sem adicionar espaço. E-mails salvos há mais tempo podem levar um tempo para mostrar esse espaçamento: The Machine os atualiza em segundo plano, começando pelos e-mails mais recentes. Em e-mails, selecione os três pontos abaixo de uma resposta para ler o histórico citado quando ele estiver recolhido.

Em e-mails, escolha **Responder** ou **Responder a todos**. Em um chat em que você pode responder, digite na caixa na parte inferior. Ao pressionar **Enviar**, a resposta vai para a mesma conversa, mesmo que você tenha sido a última pessoa a escrever. Em uma mensagem direta do Slack, ela vai para a própria mensagem, não para uma conversa em thread. Se não for possível responder, a conversa explica o motivo.

O envio da resposta começa quando você pressiona **Enviar**, sem esperar a próxima sincronização da Caixa de entrada. O horário da resposta aparece assim que o serviço confirma o envio. Alguns serviços espaçam mensagens enviadas em sequência ou pedem que você espere.

Se você abriu a conversa a partir de uma tarefa, a resposta enviada conta para essa tarefa. Ao responder pela Caixa de entrada, a resposta também pode contar se houver uma única tarefa em espera claramente associada à mensagem ou à conversa de e-mail. **Abrir** na notificação de envio leva você à tarefa, se houver uma.

Escolha **Cancelar** ao lado de **Aguardando envio** para cancelar uma resposta. Ela sai da conversa e o texto volta para a caixa de mensagem vazia. Se você já começou outro rascunho ou se a resposta tem arquivos, escolha **Editar** para reabrir o rascunho cancelado. Quando a resposta mostra **Enviando…**, já é tarde demais para cancelá-la por aqui.

Ao digitar em uma conversa do WhatsApp ou Signal, você envia uma mensagem simples, sem citar uma mensagem anterior, quer abra o chat pela Caixa de entrada ou por uma tarefa.

Títulos longos de conversas e nomes de remetentes são encurtados para dar espaço aos controles. No computador, passe o cursor sobre eles para ver o texto completo.

Uma borda esmaecida em uma tabela de e-mail indica que há mais colunas fora da tela. Role a tabela para os lados para vê-las.

Em respostas por e-mail e WhatsApp, toque no clipe para escolher um arquivo, cole uma captura de tela na resposta com Ctrl+V (Cmd+V no Mac) ou solte arquivos na conversa. No app para celular, toque na câmera para tirar uma foto. Confira a prévia do anexo antes de enviar.

Solte os arquivos quando **Solte para anexar** aparecer no centro da conversa. Para remover um anexo, use o × no canto superior direito dele. Com o teclado, pressione Tab até o botão de remoção e depois Enter.

Ao colar um texto com uma imagem, o texto vai para a resposta. A imagem só é anexada se estiver na área de transferência como arquivo. Um link para uma imagem não anexa um arquivo.

Nas suas mensagens do WhatsApp, um tique cinza significa que a mensagem foi enviada, dois tiques cinza significam que foi entregue e dois tiques destacados significam que foi lida. Se não houver informação sobre o status, só o horário será mostrado. Abrir o chat aqui não envia uma confirmação de leitura. Veja [WhatsApp](whatsapp.md#what-it-reads).

O [Signal](signal-chats.md) usa tiques circulados, que ficam preenchidos quando a mensagem é lida. O [Telegram](telegram-chats.md) usa um tique para indicar que a mensagem foi enviada e dois para indicar que foi lida. O [LinkedIn](linkedin.md) mostra **Lida** abaixo da última mensagem que informa como lida. A prévia da Caixa de entrada mostra o mesmo sinal quando a mensagem mais recente tem um.

## Reagir a uma mensagem

Passe o cursor sobre uma mensagem, toque nela e segure no celular, ou use Tab para selecionar **Reagir à mensagem** e pressione Enter. Escolha um emoji ou abra **Mais reações**. Pressione Escape para fechar o seletor usando o teclado.

Selecione novamente uma das suas reações para removê-la, quando o app permitir. O Gmail envia a reação como e-mail e não é possível removê-la depois que ela é entregue. Se o seletor não aparecer, a mensagem ou a conexão não permite enviar reações por aqui.

Se a mensagem original não aparecer, uma linha curta informa quem reagiu e, quando disponível, cita parte da mensagem.

## Informações da conversa e pessoas

Abra **Informações da conversa** pelo cabeçalho ou pelo menu **⋮**. Essa seção mostra quem participa da conversa e as tarefas, fotos, arquivos e links relacionados. Em uma tela larga o suficiente, ela fica aberta à direita da conversa.

Nos e-mails do Salesflare, o cabeçalho da conversa e **Informações da conversa** mostram o mesmo cliente que a Caixa de entrada. **Pessoas** lista os outros participantes, inclusive colegas de equipe, mas não inclui você nem a pessoa que já aparece no topo. Confira os destinatários na caixa de resposta para saber quem vai recebê-la.

Em outros e-mails com vários participantes, o cabeçalho da conversa mostra os nomes, quando conhecidos, e usa os endereços nos outros casos. **Informações da conversa** mostra o endereço de cada participante.

Selecione o nome ou a foto de alguém em uma mensagem ou em **Informações da conversa** para ver o [perfil](people.md) ou os dados de contato. Volte para continuar de onde parou na leitura.
