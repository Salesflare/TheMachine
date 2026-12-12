---
title: Caixa de entrada
area: getting-started
summary: Leia e responda a e-mails e chats e veja quem está esperando uma resposta de quem.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 6ad2d9a3831ecfae
---
## O que aparece na Caixa de entrada

Abra **Caixa de entrada** na barra lateral. No celular, abra o menu primeiro. A Caixa de entrada fica ativada por padrão e só você pode vê-la. Ela reúne conversas das suas contas de e-mail e chat conectadas, começando pelas mais recentes.

Cada linha leva à tarefa correspondente em **Para você**, mesmo que a notificação esteja programada para mais tarde. Uma tarefa em **Aguardando outras pessoas** tem um rótulo próprio. Uma promessa em aberto mostra quem prometeu o quê e, se houver, a data, além de um link para a promessa. As tarefas **Parece feito** não aparecem abaixo da conversa, mesmo depois de serem encerradas.

Os e-mails do Salesflare aparecem com o nome do cliente, e o assunto é exibido como no Gmail. Uma conversa interna mostra o nome da outra pessoa. Se o e-mail mais recente gerou uma tarefa marcada como feita ou como não necessária, a linha ainda leva até ela com esse rótulo. Outras fontes não mostram tarefas encerradas.

- **Caixa de entrada** mostra todas as conversas em aberto, começando pelas mais recentes.
- **Tarefa** mostra conversas em aberto com uma tarefa ou promessa que você precisa cumprir.
- **Aguardando** mostra conversas em aberto em que alguém precisa responder ou dar o próximo passo.
- **Adiada**, **Feito** e **Todos** aparecem na mesma linha. Em uma tela estreita, deslize a linha para o lado para acessá-los. A lista **Adiada** mostra abaixo da prévia quando cada conversa vai voltar, começando pela mais próxima.

**Tarefa** e **Aguardando** dependem do que ainda precisa ser feito, independentemente de quem escreveu por último. O seletor de canal filtra qualquer visualização. **Todos** inclui conversas em aberto, adiadas e feitas.

## Marcar como feito ou adiar

No celular, deslize uma linha para a direita para marcá-la como feita ou para a esquerda para adiá-la. Deslize até o ícone aumentar ou faça um movimento rápido e solte. Um movimento mais curto coloca a linha de volta no lugar. Ao adiar, o seletor de horário é aberto. Se você fechá-lo sem escolher um horário, a linha volta para o lugar. Em uma conversa adiada ou feita, deslize para a esquerda para trazê-la de volta.

No computador, passe o cursor sobre uma linha ou selecione-a e escolha **Marcar como feito** ou **Adiar**. Em uma conversa aberta, as duas ações ficam no cabeçalho, ao lado do menu **⋮**, quando ele aparece. Use **Desfazer** depois de qualquer uma das ações ou **Reabrir** em uma conversa feita.

Marcar uma conversa como feita ou adiá-la também faz o mesmo com as [tarefas](cards.md) em aberto vinculadas a ela. **Marcar como feito** encerra a conversa quando não há mais tarefas vinculadas em aberto.

A opção **Adiar** de uma tarefa também adia a conversa. Quando todas as tarefas em aberto de uma conversa estão em **Depois**, independentemente de quando foram adiadas, a conversa fica em **Adiada**, não em **Tarefa** nem em **Aguardando**. Reabrir a tarefa ou cancelar o adiamento faz a conversa voltar.

Quando o adiamento termina, a conversa e a tarefa adiada voltam para perto do início das listas. Na Caixa de entrada, a conversa aparece na posição correspondente ao horário em que voltou, que também é exibido. Até você abri-la, ela se destaca como nova e mostra há quanto tempo foi adiada, por exemplo, "Adiada há 3 dias".

Uma nova mensagem recebida traz de volta a conversa e as tarefas vinculadas que foram adiadas, sem esperar uma revisão. Uma tarefa concluída continua feita, a menos que a nova mensagem exija que você aja novamente.

Se a conexão com o Gmail já tiver permissão para mover mensagens, **Marcar como feito** arquiva a conversa no Gmail, e **Adiar** a tira da caixa de entrada do Gmail até que ela volte. Sem essa permissão, a alteração se aplica somente na The Machine.

## Abrir e responder

Selecione uma conversa para abri-la. Em uma tela larga, a lista continua à esquerda. No celular, use a seta para voltar à lista. Se você abriu uma conversa de outro lugar, escolha **Abrir na Caixa de entrada** no menu **⋮**, se essa opção estiver disponível.

Balões de chat e e-mails deixam um espaço entre os parágrafos. Uma única quebra de linha começa uma nova linha sem adicionar espaço. E-mails salvos há mais tempo podem demorar para mostrar esse espaçamento: a The Machine os atualiza em segundo plano, começando pelos e-mails mais recentes. Em um e-mail, selecione os três pontos abaixo de uma resposta para ler o histórico citado quando ele estiver recolhido.

Para responder a um e-mail, escolha **Responder** ou **Responder a todos**. Em um chat, digite na caixa na parte inferior para responder. A resposta vai para a mesma conversa quando você pressiona **Enviar**. Se não for possível responder, a conversa explica o motivo.

As respostas começam a ser enviadas quando você pressiona **Enviar**, sem esperar a próxima sincronização da Caixa de entrada. O horário da resposta aparece quando o serviço confirma o envio. Alguns serviços espaçam o envio de mensagens consecutivas ou pedem que você espere.

Escolha **Cancelar** ao lado de **Aguardando envio** para interromper uma resposta. Ela é removida da conversa, e o texto volta para a caixa de mensagem vazia. Se você já começou outro rascunho ou se a resposta tem arquivos, escolha **Editar** para reabrir o rascunho cancelado. Quando a resposta mostrar **Enviando…**, já é tarde demais para cancelá-la por aqui.

Ao digitar em uma conversa do WhatsApp ou do Signal, você envia uma mensagem simples, sem citar uma mensagem anterior, seja ao abrir o chat pela Caixa de entrada ou por uma tarefa.

Títulos longos de conversas e nomes de remetentes são abreviados para deixar espaço para os controles. No computador, passe o cursor sobre eles para ver o texto completo.

Uma borda esmaecida em uma tabela de e-mail indica que há mais colunas fora da tela. Deslize pela tabela para ver as outras colunas.

Nas respostas por e-mail e WhatsApp, toque no clipe para escolher um arquivo, cole uma captura de tela na resposta com Ctrl+V (Cmd+V no Mac) ou solte arquivos na conversa. No app para celular, toque na câmera para tirar uma foto. Confira a prévia dos anexos antes de enviar.

Solte os arquivos quando **Solte para anexar** aparecer no centro da conversa. Para remover um anexo, use o × no canto superior direito. Com o teclado, pressione Tab até o botão de remoção e depois Enter.

Se você colar um texto junto com uma imagem, o texto vai para a resposta. A imagem só será anexada se estiver na área de transferência como arquivo. Um link de imagem, por si só, não anexa um arquivo.

Nas suas mensagens do WhatsApp, uma marca de seleção cinza significa que a mensagem foi enviada, duas marcas cinzas significam que foi entregue e duas marcas destacadas significam que foi lida. Se o status for desconhecido, só o horário será exibido. Abrir o chat aqui não envia uma confirmação de leitura. Consulte [WhatsApp](whatsapp.md#what-it-reads).

O [Signal](signal-chats.md) usa marcas de seleção dentro de círculos, que ficam preenchidos quando a mensagem é lida. O [Telegram](telegram-chats.md) usa uma marca para indicar que a mensagem foi enviada e duas para indicar que foi lida. O [LinkedIn](linkedin.md) mostra **Lida** abaixo da última mensagem que informa como lida. A prévia da Caixa de entrada mostra a mesma marca quando a mensagem mais recente tem uma.

## Reagir a uma mensagem

Passe o cursor sobre uma mensagem, pressione e segure-a no celular ou use Tab até **Reagir à mensagem** e pressione Enter. Escolha um emoji ou abra **Mais reações**. Pressione Escape para fechar o seletor usando o teclado.

Selecione novamente uma das suas reações para removê-la, quando o app permitir. O Gmail envia a reação como um e-mail, e não é possível removê-la depois da entrega. Se o seletor não aparecer, a mensagem ou a conexão não permite enviar reações por aqui.

Se a mensagem original não aparecer, uma linha curta informa quem reagiu e cita parte da mensagem, quando disponível.

## Informações da conversa e participantes

Abra **Informações da conversa** pelo cabeçalho ou pelo menu **⋮**. A seção mostra quem está na conversa e as tarefas, fotos, arquivos e links relacionados. Em uma tela larga o suficiente, ela permanece aberta à direita da conversa.

Nos e-mails do Salesflare, o cabeçalho da conversa e **Informações da conversa** mostram o mesmo cliente que aparece na Caixa de entrada. **Pessoas** lista os outros participantes, incluindo colegas de equipe, sem incluir você nem a pessoa que já aparece no topo. Confira os destinatários na caixa de resposta para ver quem vai receber sua mensagem.

Em outros e-mails com vários participantes, o cabeçalho da conversa mostra os nomes quando são conhecidos e, caso contrário, os endereços. **Informações da conversa** mostra o endereço de cada participante.

Selecione o nome ou a foto de alguém em uma mensagem ou em **Informações da conversa** para ver o [perfil](people.md) ou os dados de contato. Volte para continuar de onde parou.
