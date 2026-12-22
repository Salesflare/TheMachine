---
title: Caixa de entrada
area: getting-started
summary: Leia e responda a e-mails e chats, e veja quem está esperando uma resposta.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 0beaa69510b71300
---
## O que aparece na Caixa de entrada

Abra **Caixa de entrada** na barra lateral. No celular, abra o menu primeiro. A Caixa de entrada fica ativada por padrão e só você pode vê-la. Ela reúne conversas das suas contas de e-mail e chat conectadas, da mais recente para a mais antiga.

Cada linha leva à tarefa correspondente em **Para você**, mesmo que a notificação esteja programada para mais tarde. Uma tarefa em **Aguardando outras pessoas** tem um rótulo próprio, que não aparece quando o título da tarefa já começa com "Aguardando". Uma promessa em aberto informa quem prometeu o quê e a data, se houver, com um link para a promessa. Tarefas em **Parece feito** não aparecem abaixo da conversa, mesmo depois de serem concluídas.

Os e-mails do Salesflare aparecem com o nome do cliente, e o assunto é mostrado como no Gmail. Em uma conversa interna, aparece o nome da outra pessoa. Se o e-mail mais recente gerou uma tarefa marcada como feita ou como não necessária, a linha ainda leva até ela e mostra esse rótulo. Outras fontes não mostram tarefas concluídas.

- **Caixa de entrada** mostra todas as conversas em aberto, da mais recente para a mais antiga.
- **Tarefa** mostra conversas em aberto com uma tarefa ou promessa que você precisa cumprir.
- **Aguardando** mostra conversas em aberto em que alguém precisa responder ou dar o próximo passo.
- **Adiada**, **Feito** e **Todos** ficam no botão **⋯** no fim da linha. Depois que você escolhe uma opção, o botão mostra o nome dela. Em telas estreitas, **Aguardando** também pode ficar nesse menu. A lista **Adiada** mostra abaixo da prévia quando cada conversa vai voltar, começando pela que volta primeiro.

**Tarefa** e **Aguardando** consideram o que ainda está pendente, independentemente de quem escreveu por último. O seletor de canal filtra qualquer visualização. **Todos** inclui conversas em aberto, adiadas e concluídas.

A opção **Trabalho** ou **Pessoal** na barra lateral também filtra a Caixa de entrada. Quando uma delas está ativada, uma linha acima das conversas indica isso, por exemplo, **Só trabalho**. Toque em **Mostrar todas** para voltar a ver todas as conversas.

Cada conversa fica em Trabalho ou Pessoal de acordo com o assunto, não apenas com a conta por onde chegou. Um chat no WhatsApp com um colega sobre um negócio aparece em Trabalho, e um chat com a família continua em Pessoal. The Machine considera a área das tarefas da conversa e quem participa dela. Um grupo misto, ou um chat que ela não consegue identificar, fica na área da conta. E-mails de uma conta de trabalho sempre ficam em Trabalho.

Para mudar a área, abra a conversa e escolha **Mover para Trabalho** ou **Mover para Pessoal** no menu **⋮**. A Caixa de entrada mantém sua escolha. Isso só muda onde a conversa aparece: as tarefas continuam na própria área, e o que sua equipe vê não muda.

## Buscar

Selecione a lupa no cabeçalho da Caixa de entrada e comece a digitar um nome, canal ou assunto. Você pode digitar só o início de cada palavra. A busca também encontra palavras nas mensagens e mostra a mensagem correspondente mais recente de cada conversa. Abra um resultado e volte para continuar buscando de onde parou.

A busca inclui conversas em aberto, adiadas e concluídas. Os filtros de canal e de Trabalho ou Pessoal continuam valendo. Se houver resultados fora desses filtros, escolha **Buscar em todos os lugares** para removê-los.

## Marcar como feito ou adiar

No celular, deslize uma linha para a direita para marcá-la como feita ou para a esquerda para adiá-la. Deslize até o ícone aumentar ou faça o gesto rapidamente, depois solte. Um gesto mais curto coloca a linha de volta. Ao adiar, o seletor de horário é aberto. Se você fechá-lo sem escolher um horário, a linha volta. Em uma conversa adiada ou concluída, deslize para a esquerda para trazê-la de volta.

No computador, passe o cursor sobre uma linha ou selecione-a com o teclado e escolha **Marcar como feito** ou **Adiar**. Em uma conversa aberta, as duas ações ficam no cabeçalho, ao lado do menu **⋮**, quando ele aparece. Use **Desfazer** depois de qualquer uma dessas ações ou **Reabrir** em uma conversa concluída.

Marcar uma conversa como feita ou adiá-la também faz isso com as [tarefas](cards.md) em aberto vinculadas a ela. Concluir a última tarefa vinculada também marca uma conversa por e-mail como feita. Um chat, como os do WhatsApp, Signal, Telegram ou Slack, continua na Caixa de entrada até você marcá-lo como feito.

Adiar uma tarefa adia apenas a tarefa, não importa onde você faça isso: em Tarefas, no Telegram, no seu app de tarefas ou em um chat. A conversa continua no lugar definido pelas mensagens, com uma linha como "Tarefa adiada até seg. às 09:00 · Enviar a apresentação" abaixo dela. Uma tarefa adiada não conta para **Tarefa** ou **Aguardando** até voltar.

Quando o adiamento de uma conversa termina, ela volta para perto do início da Caixa de entrada. A posição é definida pelo horário em que voltou, que também aparece na conversa. Até você abri-la, ela se destaca como nova e mostra uma linha com o horário em que você a adiou, como "Adiada há 3 dias".

Quando outra pessoa escreve em uma conversa adiada, ela volta imediatamente: aparece no início, na posição definida pelo horário da mensagem, e fica marcada como nova até você abri-la. As tarefas adiadas da conversa continuam adiadas até o horário definido. Suas próprias mensagens, reações e notificações automáticas não fazem a conversa voltar.

Ao abrir uma conversa, você vê entre as mensagens o que fez e quando: "Conversa adiada até qua. às 15:11", "Voltou do adiamento", "Adiantamento cancelado", "Marcada como feita", "Reaberta" e "Não precisa". Isso também vale para as tarefas, onde quer que você tenha feito a escolha ("Concluída no Todoist", "Tarefa adiada até seg. às 09:00"). Se o app de tarefas repetir uma alteração, ela aparece uma única vez.

Uma tarefa concluída continua feita, a menos que uma nova mensagem exija que você aja novamente.

Se a conexão do Gmail já tiver permissão para mover mensagens, **Marcar como feito** arquiva a conversa no Gmail, e **Adiar** a tira da caixa de entrada do Gmail até ela voltar. Sem essa permissão, e no Outlook e em outras contas de e-mail, a alteração vale apenas na The Machine.

## Abrir e responder

Selecione uma conversa para abri-la. Em uma tela larga, a lista continua à esquerda. No celular, use a seta para voltar à lista. Se você abriu uma conversa em outro lugar, escolha **Abrir na Caixa de entrada** no menu **⋮**, quando disponível.

Se uma mensagem do LinkedIn, X ou Teams chegou primeiro pelas [Notificações do Android](android.md), uma prévia identificada pode aparecer no fim da conversa. Sua Machine só a mostra quando consegue identificar a qual chat ela pertence. A mensagem completa aparece no lugar da prévia quando a conexão é atualizada.

Os anexos de uma mensagem do [LinkedIn](linkedin.md) aparecem abaixo do texto. Selecione um anexo para abrir a conversa no LinkedIn. Se a mensagem mais recente for apenas uma foto, GIF, vídeo ou mensagem de voz, a prévia na Caixa de entrada informa o que foi anexado.

Os balões de chat e os e-mails deixam espaço entre os parágrafos. Uma única quebra de linha começa uma nova linha sem adicionar espaço. E-mails antigos salvos podem demorar para mostrar esse espaçamento: The Machine os atualiza em segundo plano, começando pelos e-mails mais recentes. Em um e-mail, selecione os três pontos abaixo da resposta para ler o histórico citado quando ele estiver recolhido.

No e-mail, escolha **Responder** ou **Responder a todos**. Em um chat que aceita respostas, digite no campo na parte de baixo. Ao pressionar **Enviar**, a resposta vai para a mesma conversa, mesmo que você tenha sido a última pessoa a escrever. Em uma mensagem direta do Slack, ela vai para a própria mensagem, não para uma conversa em thread. Se não for possível responder, a conversa explica o motivo.

As respostas começam a ser enviadas quando você pressiona **Enviar**, sem esperar a próxima sincronização da Caixa de entrada. Feche e abra a conversa novamente para ver a resposta e saber se ela ainda está sendo enviada. O horário aparece quando o serviço confirma o envio. Alguns serviços espaçam o envio de mensagens consecutivas ou pedem que você espere.

Se você abriu a conversa por uma tarefa, a resposta enviada conta para essa tarefa. Na Caixa de entrada, ela também pode contar quando houver uma única tarefa claramente vinculada à conversa. **Abrir** na notificação de envio leva até a tarefa, se houver uma.

Escolha **Cancelar** ao lado de **Aguardando envio** para interromper o envio de uma resposta. Ela sai da conversa, e o texto volta para o campo de mensagem vazio. Se você já começou outro rascunho ou se a resposta tiver arquivos, escolha **Editar** para reabrir o rascunho cancelado. Quando a resposta mostrar **Enviando…**, já é tarde demais para cancelar por aqui.

Ao digitar em uma conversa do WhatsApp ou Signal, você envia uma mensagem simples, sem citar uma mensagem anterior, quer abra o chat pela Caixa de entrada, quer por uma tarefa.

Títulos longos de conversas e nomes de remetentes são encurtados para dar espaço aos controles. No computador, passe o cursor sobre eles para ver o texto completo.

Uma borda esmaecida em uma tabela de e-mail indica que há mais colunas fora da tela. Role a tabela para os lados para vê-las.

Nas respostas por e-mail e WhatsApp, toque no clipe de papel para escolher um arquivo, cole uma captura de tela na resposta com Ctrl+V (Cmd+V no Mac) ou solte arquivos na conversa. No app para celular, toque na câmera para tirar uma foto. Confira a prévia do anexo antes de enviar.

Solte os arquivos quando **Solte para anexar** aparecer no centro da conversa. Para remover um anexo, use o × no canto superior direito. Com o teclado, pressione Tab até chegar ao botão de remoção e pressione Enter.

Quando você cola um texto com uma imagem, o texto vai para a resposta. A imagem só é anexada se estiver na área de transferência como arquivo. Um link de imagem sozinho não anexa um arquivo.

Nas mensagens que você envia pelo WhatsApp, um tique cinza significa que a mensagem foi enviada, dois tiques cinza significam que foi entregue e dois tiques destacados significam que foi lida. Se o status for desconhecido, só o horário aparece. Abrir o chat aqui não envia uma confirmação de leitura. Consulte [WhatsApp](whatsapp.md#what-it-reads).

O [Signal](signal-chats.md) usa tiques circulados, que ficam preenchidos quando a mensagem é lida. O [Telegram](telegram-chats.md) usa um tique para indicar que a mensagem foi enviada e dois para indicar que foi lida. O [LinkedIn](linkedin.md) mostra **Lida** abaixo da última mensagem que informa como lida. A prévia na Caixa de entrada mostra o mesmo indicador quando a mensagem mais recente tem um.

## Reagir a uma mensagem

Passe o cursor sobre uma mensagem, pressione e segure-a no celular ou navegue até **Reagir à mensagem** com a tecla Tab e pressione Enter. Escolha um emoji ou abra **Mais reações**. Pressione Escape para fechar o seletor usando o teclado.

Selecione novamente uma das suas reações para removê-la, se o app permitir. O Gmail envia a reação como um e-mail, e não é possível removê-la depois da entrega. Se o seletor não aparecer, a mensagem ou a conexão não permite enviar reações por aqui.

A reação aparece como um emoji pequeno no canto da mensagem a que se refere, inclusive em reações antigas do WhatsApp. Se a mensagem ainda não estiver aparecendo, a reação será mostrada quando você carregar mensagens anteriores.

## Informações da conversa e pessoas

Abra **Informações da conversa** pelo cabeçalho ou pelo menu **⋮**. Ele mostra quem participa da conversa e as tarefas, fotos, arquivos e links relacionados. Em uma tela larga o suficiente, ele fica aberto à direita da conversa.

Nos e-mails do Salesflare, o cabeçalho da conversa e **Informações da conversa** mostram o mesmo cliente que a Caixa de entrada. **Pessoas** lista os outros participantes, incluindo colegas de equipe, mas não inclui você nem a pessoa que já aparece no topo. Confira os destinatários no campo de resposta para ver quem vai recebê-la.

Em outros e-mails com vários participantes, o cabeçalho da conversa mostra os nomes, quando conhecidos, e usa os endereços nos outros casos. **Informações da conversa** mostra o endereço de cada participante.

Selecione o nome ou a foto de alguém em uma mensagem ou em **Informações da conversa** para ver o [perfil](people.md) ou os dados de contato. Volte para continuar de onde parou.
