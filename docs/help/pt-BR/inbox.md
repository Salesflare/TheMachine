---
title: Caixa de entrada
area: getting-started
summary: Leia e responda a e-mails e chats, e veja quem está esperando uma resposta de quem.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 1974470f66f820ed
---
## O que aparece na Caixa de entrada

Abra **Caixa de entrada** na barra lateral. No celular, abra o menu primeiro. A Caixa de entrada fica ativada por padrão e só você pode vê-la. Ela reúne conversas das suas contas de e-mail e chat conectadas, começando pelas mais recentes.

Cada linha leva à tarefa correspondente em **Para você**, mesmo que a notificação esteja programada para mais tarde. Uma tarefa em **Aguardando outras pessoas** tem um rótulo próprio, que não aparece quando o título da tarefa já começa com "Aguardando". Uma promessa em aberto mostra quem prometeu o quê e, se houver, a data, com um link para a promessa. Tarefas em **Parece feito** não aparecem na conversa, mesmo depois de serem encerradas.

Os e-mails do Salesflare aparecem com o nome do cliente, e o assunto é exibido como no Gmail. Uma conversa interna mostra o nome da outra pessoa. Se o e-mail mais recente levou a uma tarefa marcada como feita ou como não precisa, a linha ainda leva a ela com esse rótulo. Outras fontes não mostram tarefas encerradas.

- **Caixa de entrada** mostra todas as conversas em aberto, começando pelas mais recentes.
- **Tarefa** mostra conversas em aberto com uma tarefa ou promessa que você precisa cumprir.
- **Aguardando** mostra conversas em aberto em que alguém precisa responder ou dar o próximo passo.
- **Adiada**, **Feito** e **Todos** aparecem na mesma linha. Em uma tela estreita, deslize a linha para o lado para acessá-las. A lista **Adiada** mostra abaixo da prévia quando cada conversa vai voltar, começando pela mais próxima.

**Tarefa** e **Aguardando** dependem do que ainda falta fazer, independentemente de quem enviou a última mensagem. O seletor de canal filtra qualquer visualização. **Todos** inclui conversas em aberto, adiadas e concluídas.

## Marcar como feito ou adiar

No celular, deslize uma linha para a direita para marcá-la como feita ou para a esquerda para adiá-la. Deslize até o ícone aumentar ou faça um movimento rápido e solte. Um movimento mais curto devolve a linha ao lugar. Ao adiar, o seletor de horário é aberto. Feche-o sem escolher um horário para a linha voltar. Em uma conversa adiada ou concluída, deslize para a esquerda para trazê-la de volta.

No computador, passe o cursor sobre uma linha ou selecione-a com o teclado e escolha **Marcar como feito** ou **Adiar**. Em uma conversa aberta, as duas ações ficam no cabeçalho, ao lado do menu **⋮**, quando ele aparece. Use **Desfazer** depois de qualquer uma das ações ou **Reabrir** em uma conversa concluída.

Marcar uma conversa como feita ou adiá-la faz o mesmo com as [tarefas](cards.md) em aberto vinculadas a ela. **Marcar como feito** encerra a conversa quando não há mais tarefas vinculadas em aberto.

Ao **Adiar** uma tarefa, a conversa também é adiada. Quando todas as tarefas em aberto de uma conversa estão em **Depois**, não importa por quanto tempo foram adiadas, a conversa aparece em **Adiada**, e não em **Tarefa** ou **Aguardando**. Reabrir ou cancelar o adiamento da tarefa traz a conversa de volta.

Quando o adiamento termina, a conversa e a tarefa adiada voltam para perto do topo das listas. Na Caixa de entrada, a conversa fica na posição correspondente ao horário em que voltou, que também é exibido. Até você abrir a conversa, ela aparece destacada como nova, com uma linha indicando quando foi adiada, como "Adiada há 3 dias".

Ao abrir uma conversa, você vê o que fez entre as mensagens e quando fez: "Adiada até qua. 15:11", "Voltou do adiamento", "Adiamento cancelado", "Marcada como feita", "Reaberta" e "Não precisa". Isso também vale para as tarefas da conversa, seja qual for o lugar em que você escolheu a ação: o painel, o Telegram, uma IA conectada ou seu app de tarefas ("Feito no Todoist"). Se o app de tarefas repetir uma alteração, ela aparece uma só vez.

Uma nova mensagem recebida traz de volta a conversa e as tarefas adiadas vinculadas a ela, sem esperar por uma revisão. Uma tarefa concluída continua feita, a menos que a nova mensagem exija que você aja novamente.

Se sua conexão com o Gmail já tiver permissão para mover mensagens, **Marcar como feito** arquiva a conversa lá, e **Adiar** tira a conversa da Caixa de entrada do Gmail até ela voltar. Sem essa permissão, a alteração vale só na The Machine.

## Abrir e responder

Selecione uma conversa para abri-la. Em uma tela ampla, a lista continua à esquerda. No celular, use a seta para voltar à lista. Se você abriu uma conversa de outro lugar, escolha **Abrir na Caixa de entrada** no menu **⋮**, quando disponível.

Os balões de chat e os e-mails deixam um espaço entre os parágrafos. Uma quebra de linha simples começa uma nova linha sem adicionar espaço. E-mails salvos há mais tempo podem demorar para mostrar esse espaçamento: a The Machine os atualiza em segundo plano, começando pelos e-mails mais recentes. No e-mail, selecione os três pontos abaixo de uma resposta para ler o histórico citado quando ele estiver recolhido.

No e-mail, escolha **Responder** ou **Responder a todos**. Em um chat, se for possível responder, digite na caixa na parte de baixo. Ao pressionar **Enviar**, a resposta vai para a mesma conversa, mesmo que você tenha enviado a última mensagem. Em uma mensagem direta do Slack, ela vai para a própria mensagem, não para uma conversa em tópico. Se não for possível responder, a conversa explica o motivo.

As respostas começam a ser enviadas assim que você pressiona **Enviar**, sem esperar pela próxima sincronização da Caixa de entrada. O horário da resposta aparece quando o serviço confirma o envio. Alguns serviços espaçam mensagens sucessivas ou pedem que você espere.

Escolha **Cancelar**, ao lado de **Aguardando envio**, para interromper o envio de uma resposta. Ela sai da conversa, e o texto volta para a caixa de mensagem vazia. Se você já começou outro rascunho ou se a resposta tem arquivos, escolha **Editar** para reabrir o rascunho cancelado. Quando a resposta mostra **Enviando…**, já é tarde demais para cancelá-la aqui.

Ao digitar em uma conversa do WhatsApp ou Signal, você envia uma mensagem simples, sem citar uma mensagem anterior, tanto se abrir o chat pela Caixa de entrada quanto por uma tarefa.

Títulos longos de conversas e nomes de remetentes são encurtados para dar espaço aos controles. No computador, passe o cursor sobre qualquer um deles para ver o texto completo.

Uma borda esmaecida em uma tabela de e-mail indica que há mais colunas fora da tela. Role a tabela para o lado para vê-las.

Nas respostas por e-mail e WhatsApp, toque no clipe para escolher um arquivo, cole uma captura de tela na resposta com Ctrl+V (Cmd+V no Mac) ou solte arquivos na conversa. No app para celular, toque na câmera para tirar uma foto. Confira a prévia dos anexos antes de enviar.

Solte os arquivos quando **Solte para anexar** aparecer no centro da conversa. Para remover um anexo, use o × no canto superior direito. Com o teclado, pressione Tab até o botão de remoção e depois Enter.

Quando você cola um texto com uma imagem, o texto vai para a resposta. A imagem só é anexada se estiver na área de transferência como arquivo. Um link de imagem sozinho não anexa um arquivo.

Nas suas mensagens do WhatsApp, uma marca de seleção cinza significa que a mensagem foi enviada, duas marcas de seleção cinza significam que foi entregue e duas marcas de seleção destacadas significam que foi lida. Se o status for desconhecido, só o horário será exibido. Abrir o chat aqui não envia uma confirmação de leitura. Veja [WhatsApp](whatsapp.md#what-it-reads).

O [Signal](signal-chats.md) usa marcas de seleção circuladas, preenchidas quando a mensagem é lida. O [Telegram](telegram-chats.md) usa uma marca para indicar que a mensagem foi enviada e duas para indicar que foi lida. O [LinkedIn](linkedin.md) mostra **Lida** abaixo da última mensagem que informa como lida. A prévia da Caixa de entrada mostra a mesma marca quando ela aparece na mensagem mais recente.

## Reagir a uma mensagem

Passe o cursor sobre uma mensagem, mantenha-a pressionada no celular ou use Tab até **Reagir à mensagem** e pressione Enter. Escolha um emoji ou abra **Mais reações**. Pressione Escape para fechar o seletor pelo teclado.

Selecione novamente uma das suas reações para removê-la, se o app permitir. O Gmail envia a reação como e-mail, e não é possível removê-la depois da entrega. Se o seletor não aparecer, a mensagem ou a conexão não permite enviar reações por aqui.

Se a mensagem original não aparecer, uma linha curta informa quem reagiu e cita parte da mensagem, quando disponível.

## Informações da conversa e pessoas

Abra **Informações da conversa** pelo cabeçalho ou pelo menu **⋮**. Você verá quem participa da conversa e as tarefas, fotos, arquivos e links relacionados. Em uma tela suficientemente ampla, essa seção fica aberta à direita da conversa.

Nos e-mails do Salesflare, o cabeçalho da conversa e **Informações da conversa** mostram o mesmo cliente que a Caixa de entrada. **Pessoas** lista os outros participantes, incluindo colegas de equipe, mas não inclui você nem a pessoa que já aparece no topo. Confira os destinatários na caixa de resposta para ver quem vai recebê-la.

Em outros e-mails com vários participantes, o cabeçalho da conversa mostra os nomes, quando conhecidos, e usa os endereços nos outros casos. **Informações da conversa** mostra o endereço de cada participante.

Selecione o nome ou a foto de alguém em uma mensagem ou em **Informações da conversa** para ver o [perfil](people.md) ou os dados de contato. Volte para continuar de onde parou.
