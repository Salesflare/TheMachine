---
title: Caixa de entrada
area: getting-started
summary: Leia e responda a e-mails e chats, e veja quem está aguardando uma resposta de quem.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 7c809a8d9f33cc34
---
## O que aparece na Caixa de entrada

Abra **Caixa de entrada** na barra lateral. No celular, abra primeiro o menu. A Caixa de entrada fica ativada por padrão e só você pode vê-la. Ela reúne conversas das suas contas de e-mail e chat conectadas, da mais recente para a mais antiga.

Cada linha leva à tarefa correspondente em **Para você**, mesmo que a notificação esteja programada para mais tarde. Uma tarefa em **Aguardando outras pessoas** tem o próprio rótulo, assim como uma promessa em aberto. Tarefas marcadas como **Parece feito** não aparecem na conversa, mesmo depois de serem encerradas.

Os e-mails do Salesflare aparecem com o nome do cliente, e o assunto é exibido como no Gmail. Uma conversa interna mostra o nome da outra pessoa. Se o e-mail mais recente gerou uma tarefa marcada como feita ou como não necessária, a linha ainda leva a ela com esse rótulo. Outras fontes não mostram tarefas encerradas.

- **Caixa de entrada** mostra todas as conversas em aberto, da mais recente para a mais antiga.
- **Tarefa** mostra conversas em aberto com uma tarefa ou promessa para você cumprir.
- **Aguardando** mostra conversas em aberto em que alguém precisa responder ou dar o próximo passo.
- **Adiada**, **Feito** e **Todos** aparecem na mesma linha. Em uma tela estreita, deslize a linha para o lado para acessá-los. A lista **Adiada** mostra abaixo da prévia quando cada conversa vai voltar, começando pela mais próxima.

**Tarefa** e **Aguardando** se baseiam no que ainda falta fazer, independentemente de quem escreveu por último. O seletor de canais filtra qualquer visualização. **Todos** inclui conversas em aberto, adiadas e feitas.

## Marcar como feito ou adiar

No celular, deslize uma linha para a direita para marcá-la como feita ou para a esquerda para adiá-la. Deslize além do ponto em que o ícone aumenta ou deslize rapidamente e solte. Um deslize mais curto faz a linha voltar ao lugar. Ao adiar, o seletor de horário é aberto. Se você fechá-lo sem escolher um horário, a linha volta. Em uma conversa adiada ou feita, deslize para a esquerda para trazê-la de volta.

No computador, passe o cursor sobre uma linha ou selecione-a e escolha **Marcar como feito** ou **Adiar**. Em uma conversa aberta, as duas ações ficam no cabeçalho, ao lado do menu **⋮**, quando ele aparece. Use **Desfazer** depois de qualquer uma das ações ou **Reabrir** em uma conversa marcada como feita.

Marcar uma conversa como feita ou adiá-la também faz o mesmo com as [tarefas](cards.md) em aberto vinculadas a ela. Ao **Adiar** uma tarefa, a conversa também é adiada. **Marcar como feito** encerra a conversa quando não há mais nenhuma tarefa vinculada em aberto. Ao reabrir ou deixar de adiar a tarefa, a conversa volta.

Quando o adiamento termina, a conversa e a tarefa adiada voltam para perto do topo das listas. Uma nova mensagem recebida traz a conversa e todas as tarefas adiadas vinculadas de volta, sem esperar por uma revisão. Uma tarefa concluída continua marcada como feita, a menos que a nova mensagem exija que você tome uma ação novamente.

Se a conexão com o Gmail já tiver permissão para mover mensagens, **Marcar como feito** arquiva a conversa no Gmail, e **Adiar** a tira da caixa de entrada do Gmail até que ela volte. Sem essa permissão, a alteração se aplica apenas na The Machine.

## Abrir e responder

Selecione uma conversa para abri-la. Em uma tela ampla, a lista continua à esquerda. No celular, use a seta para voltar à lista. Se você abriu uma conversa de outro lugar, escolha **Abrir na Caixa de entrada** no menu **⋮**, quando essa opção estiver disponível.

Os balões de chat e os e-mails deixam espaço entre os parágrafos. Uma única quebra de linha começa uma nova linha sem adicionar espaço. E-mails salvos há mais tempo podem levar um tempo para mostrar esse espaçamento. A The Machine atualiza esses e-mails em segundo plano, começando pelos mais recentes. No e-mail, selecione os três pontos abaixo de uma resposta para ler o histórico citado quando ele estiver recolhido.

No e-mail, escolha **Responder** ou **Responder a todos**. Em um chat que permite resposta, digite na caixa na parte inferior. Ao pressionar **Enviar**, a resposta vai para a mesma conversa. Se não for possível responder, a conversa informa o motivo.

As respostas começam a ser enviadas quando você pressiona **Enviar**, sem esperar pela próxima sincronização da Caixa de entrada. A resposta mostra o horário depois que o serviço confirma o envio. Alguns serviços espaçam o envio de mensagens consecutivas ou pedem que você aguarde.

Escolha **Cancelar** ao lado de **Aguardando envio** para interromper uma resposta. Ela sai da conversa, e o texto volta para a caixa de mensagem vazia. Se você já começou outro rascunho ou se a resposta tiver arquivos, escolha **Editar** para reabrir o rascunho cancelado. Quando a resposta mostrar **Enviando…**, já é tarde demais para cancelá-la aqui.

Ao digitar em uma conversa do WhatsApp ou Signal, você envia uma mensagem simples, sem citar uma mensagem anterior, quer abra o chat pela Caixa de entrada, quer por uma tarefa.

Títulos longos de conversas e nomes de remetentes são encurtados para deixar espaço para os controles. No computador, passe o cursor sobre eles para ver o texto completo.

Uma borda esmaecida em uma tabela de e-mail indica que há mais colunas fora da tela. Role para o lado dentro da tabela para vê-las.

Nas respostas de e-mail e WhatsApp, toque no clipe para escolher um arquivo, cole uma captura de tela na resposta com Ctrl+V (Cmd+V no Mac) ou solte arquivos na conversa. No aplicativo para celular, toque na câmera para tirar uma foto. Confira a prévia dos anexos antes de enviar.

Solte os arquivos quando **Solte para anexar** aparecer no centro da conversa. Para remover um anexo, use o × no canto superior direito. Com o teclado, pressione Tab até o botão de remoção e pressione Enter.

Quando você cola um texto com uma imagem, o texto vai para a resposta. A imagem só é anexada se estiver na área de transferência como arquivo. Um link para uma imagem, sozinho, não anexa um arquivo.

Nas suas mensagens do WhatsApp, uma marca de seleção cinza significa que a mensagem foi enviada, duas marcas de seleção cinzas significam que foi entregue e duas marcas de seleção destacadas significam que foi lida. Se o status for desconhecido, só o horário aparece. Abrir o chat aqui não envia uma confirmação de leitura. Consulte [WhatsApp](whatsapp.md#what-it-reads).

O [Signal](signal-chats.md) usa marcas de seleção dentro de círculos, que ficam preenchidos quando a mensagem é lida. O [Telegram](telegram-chats.md) usa uma marca de seleção para indicar que a mensagem foi enviada e duas para indicar que foi lida. O [LinkedIn](linkedin.md) mostra **Lida** abaixo da última mensagem que informa como lida. A prévia da Caixa de entrada mostra a mesma marca quando a mensagem mais recente tiver uma.

## Reagir a uma mensagem

Passe o cursor sobre uma mensagem, pressione e segure nela no celular ou use Tab para selecionar **Reagir à mensagem** e pressione Enter. Escolha um emoji ou abra **Mais reações**. Pressione Escape para fechar o seletor pelo teclado.

Selecione novamente uma reação sua para removê-la, quando o aplicativo permitir. O Gmail envia a reação como um e-mail, e não é possível removê-la depois que é entregue. Se o seletor não aparecer, a mensagem ou a conexão não permite enviar reações aqui.

Se a mensagem original não aparecer, uma linha curta informa quem reagiu e cita parte da mensagem, quando disponível.

## Informações da conversa e pessoas

Abra **Informações da conversa** pelo cabeçalho ou pelo menu **⋮**. Essa área mostra quem participa da conversa e todas as tarefas, fotos, arquivos e links relacionados. Em uma tela larga o suficiente, ela fica aberta à direita da conversa.

Nos e-mails do Salesflare, o cabeçalho da conversa e **Informações da conversa** mostram o mesmo cliente que aparece na Caixa de entrada. **Pessoas** lista os outros participantes, incluindo colegas de equipe, sem incluir você nem a pessoa que já aparece no topo. Confira os destinatários na caixa de resposta para saber quem vai recebê-la.

Em outros e-mails com vários participantes, o cabeçalho da conversa mostra os nomes, quando conhecidos, e usa os endereços nos demais casos. **Informações da conversa** mostra o endereço de cada participante.

Selecione o nome ou a foto de alguém em uma mensagem ou em **Informações da conversa** para ver o [perfil](people.md) ou os dados de contato. Volte para continuar de onde parou.
