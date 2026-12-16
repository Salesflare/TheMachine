---
title: Caixa de entrada
area: getting-started
summary: Leia e responda a e-mails e chats, e veja quem está esperando uma resposta de quem.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: e425b920e653a40e
---
## O que aparece na Caixa de entrada

Abra **Caixa de entrada** na barra lateral. No celular, abra o menu primeiro. A Caixa de entrada fica ativada por padrão e só você pode vê-la. Ela reúne conversas das suas contas de e-mail e chat conectadas, das mais recentes às mais antigas.

Cada linha leva à tarefa correspondente em **Para você**, mesmo que a notificação esteja programada para aparecer mais tarde. Uma tarefa em **Aguardando outras pessoas** tem um rótulo próprio, que não aparece se o título da tarefa já começar com "Aguardando". Uma promessa em aberto informa quem prometeu o quê e, se houver, a data, além de um link para a promessa. Tarefas com o rótulo **Parece feito** não aparecem abaixo da conversa, mesmo depois de serem encerradas.

Os e-mails do Salesflare aparecem com o nome do cliente, e o assunto é exibido como no Gmail. Uma conversa interna mostra o nome da outra pessoa. Se o e-mail mais recente gerou uma tarefa marcada como feita ou como não necessária, a linha ainda leva até ela e mostra esse rótulo. Outras fontes não mostram tarefas encerradas.

- **Caixa de entrada** mostra todas as conversas em aberto, das mais recentes às mais antigas.
- **Tarefa** mostra conversas em aberto com uma tarefa ou promessa que você precisa cumprir.
- **Aguardando** mostra conversas em aberto nas quais alguém precisa responder ou dar o próximo passo.
- **Adiada**, **Feito** e **Todos** ficam no botão **⋯** no fim da linha. Depois que você escolhe uma opção, o botão mostra o nome dela. Em telas estreitas, **Aguardando** também pode ficar nesse menu. A lista **Adiada** mostra abaixo da prévia quando cada conversa vai voltar, começando pelas mais próximas.

**Tarefa** e **Aguardando** dependem do que ainda falta fazer, não de quem enviou a última mensagem. O seletor de canais filtra qualquer visualização. **Todos** inclui conversas em aberto, adiadas e concluídas.

## Marcar como feito ou adiar

No celular, deslize uma linha para a direita para marcá-la como feita ou para a esquerda para adiá-la. Deslize até o ícone aumentar ou faça o movimento rapidamente e solte. Um deslize mais curto faz a linha voltar ao lugar. Ao adiar, o seletor de horário é aberto. Se você fechá-lo sem escolher um horário, a linha volta. Em uma conversa adiada ou concluída, deslize para a esquerda para trazê-la de volta.

No computador, passe o cursor sobre uma linha ou selecione-a e escolha **Marcar como feito** ou **Adiar**. Em uma conversa aberta, as duas ações ficam no cabeçalho, ao lado do menu **⋮**, quando ele aparece. Use **Desfazer** depois de qualquer uma das ações ou **Reabrir** em uma conversa concluída.

Marcar uma conversa como feita ou adiá-la também faz isso com as [tarefas](cards.md) em aberto vinculadas a ela. **Marcar como feito** encerra a conversa quando não houver mais nenhuma tarefa vinculada em aberto.

Adiar uma tarefa adia apenas a tarefa, independentemente de onde você fizer isso: em Tarefas, Telegram, no seu app de tarefas ou em um chat. A conversa continua no lugar determinado pelas mensagens, com uma linha como "Tarefa adiada até seg. 09:00" abaixo dela. Uma tarefa adiada não conta para **Tarefa** nem para **Aguardando** até voltar.

Quando o adiamento de uma conversa termina, ela volta perto do topo da Caixa de entrada. A posição é determinada pelo horário em que ela voltou, que também é exibido. Até você abrir a conversa, ela aparece como nova e mostra quando foi adiada, por exemplo, "Adiada há 3 dias".

Se outra pessoa escrever em uma conversa adiada, ela volta na hora: vai para o topo, fica na posição correspondente ao horário da mensagem e aparece como nova até você abri-la. As tarefas adiadas da conversa continuam adiadas até o horário definido. Suas próprias mensagens, reações e avisos automáticos não fazem a conversa voltar.

Ao abrir uma conversa, você vê entre as mensagens o que fez com ela e quando: "Conversa adiada até qua. 15:11", "Voltou do adiamento", "Adiamento cancelado", "Marcada como feita", "Reaberta" e "Não precisa". Isso também vale para as tarefas, independentemente de onde você fez a escolha ("Concluída no Todoist", "Tarefa adiada até seg. 09:00"). Se o seu app de tarefas repetir uma alteração, ela aparece uma só vez.

Uma tarefa concluída continua feita, a menos que uma nova mensagem exija que você volte a agir.

Se a conexão com o Gmail já tiver permissão para mover mensagens, **Marcar como feito** arquiva a conversa no Gmail, e **Adiar** a tira da Caixa de entrada do Gmail até o momento de voltar. Sem essa permissão, a alteração vale apenas na The Machine.

## Abrir e responder

Selecione uma conversa para abri-la. Em uma tela larga, a lista continua à esquerda. No celular, use a seta para voltar à lista. Se você abriu uma conversa de outro lugar, escolha **Abrir na Caixa de entrada** no menu **⋮**, quando disponível.

Balões de chat e e-mails deixam espaço entre os parágrafos. Uma quebra de linha simples começa uma nova linha sem adicionar espaço. E-mails salvos há mais tempo podem demorar para mostrar esse espaçamento. A The Machine os atualiza em segundo plano, começando pelos e-mails mais recentes. Em um e-mail, selecione os três pontos abaixo de uma resposta para ler o histórico citado quando ele estiver recolhido.

Para e-mails, escolha **Responder** ou **Responder a todos**. Em um chat em que você pode responder, digite na caixa na parte de baixo. Ao pressionar **Enviar**, sua resposta vai para a mesma conversa, mesmo que você tenha sido a última pessoa a escrever. Em uma mensagem direta do Slack, ela vai para a própria mensagem, não para uma conversa em thread. Se não for possível responder, a conversa explica o motivo.

As respostas começam a ser enviadas assim que você pressiona **Enviar**, sem esperar a próxima sincronização da Caixa de entrada. O horário da resposta aparece quando o serviço confirma o envio. Alguns serviços espaçam mensagens sucessivas ou pedem que você espere.

Escolha **Cancelar** ao lado de **Aguardando envio** para cancelar uma resposta. Ela sai da conversa, e o texto volta para a caixa de mensagem vazia. Se você já começou outro rascunho ou se a resposta tiver arquivos, escolha **Editar** para reabrir o rascunho cancelado. Quando a resposta mostrar **Enviando…**, já será tarde demais para cancelá-la aqui.

Ao digitar em uma conversa do WhatsApp ou Signal, você envia uma mensagem simples, sem citar uma mensagem anterior, tanto ao abrir o chat pela Caixa de entrada quanto por uma tarefa.

Títulos longos de conversas e nomes de remetentes são abreviados para dar espaço aos controles. No computador, passe o cursor sobre um deles para ver o texto completo.

Uma borda esmaecida em uma tabela de e-mail indica que há mais colunas fora da tela. Role para os lados dentro da tabela para vê-las.

Nas respostas por e-mail e WhatsApp, toque no clipe para escolher um arquivo, cole uma captura de tela na resposta com Ctrl+V (Cmd+V no Mac) ou arraste arquivos para a conversa. No app para celular, toque na câmera para tirar uma foto. Confira a prévia do anexo antes de enviar.

Solte os arquivos quando **Solte para anexar** aparecer no centro da conversa. Para remover um anexo, use o × no canto superior direito dele. Com o teclado, pressione Tab até o botão de remoção e depois Enter.

Quando você cola um texto com uma imagem, o texto vai para a resposta. A imagem só é anexada se estiver na área de transferência como arquivo. Um link para uma imagem, sozinho, não anexa um arquivo.

Nas suas mensagens do WhatsApp, uma marca de seleção cinza significa que a mensagem foi enviada, duas marcas de seleção cinza significam que foi entregue e duas marcas de seleção destacadas significam que foi lida. Se o status for desconhecido, só o horário aparece. Abrir o chat aqui não envia uma confirmação de leitura. Consulte [WhatsApp](whatsapp.md#what-it-reads).

O [Signal](signal-chats.md) usa marcas de seleção circuladas, que ficam preenchidas quando a mensagem é lida. O [Telegram](telegram-chats.md) usa uma marca para indicar que a mensagem foi enviada e duas para indicar que foi lida. O [LinkedIn](linkedin.md) mostra **Lida** abaixo da última mensagem que informa como lida. A prévia da Caixa de entrada mostra a mesma marca quando a mensagem mais recente tem uma.

## Reagir a uma mensagem

Passe o cursor sobre uma mensagem, toque nela e segure no celular, ou use Tab para selecionar **Reagir à mensagem** e pressione Enter. Escolha um emoji ou abra **Mais reações**. Pressione Escape para fechar o seletor pelo teclado.

Selecione novamente uma reação sua para removê-la, quando o app permitir. O Gmail envia a reação como um e-mail, e não é possível removê-la depois que ela é entregue. Se o seletor não aparecer, a mensagem ou a conexão não permite enviar reações aqui.

Se a mensagem original não aparecer, uma linha curta informa quem reagiu e cita parte da mensagem, quando disponível.

## Informações da conversa e pessoas

Abra **Informações da conversa** pelo cabeçalho ou pelo menu **⋮**. Você verá quem participa da conversa e as tarefas, fotos, arquivos e links relacionados. Em uma tela larga o suficiente, esse painel fica aberto à direita da conversa.

Nos e-mails do Salesflare, o cabeçalho da conversa e **Informações da conversa** mostram o mesmo cliente que a Caixa de entrada. **Pessoas** lista os outros participantes, incluindo colegas de equipe, mas não mostra você nem a pessoa que já aparece no topo. Confira os destinatários na caixa de resposta para ver quem vai recebê-la.

Em outros e-mails com vários participantes, o cabeçalho da conversa mostra os nomes conhecidos e usa os endereços nos demais casos. **Informações da conversa** mostra o endereço de cada participante.

Selecione o nome ou a foto de alguém em uma mensagem ou em **Informações da conversa** para ver o [perfil](people.md) ou os dados de contato dessa pessoa. Volte para continuar de onde parou.
