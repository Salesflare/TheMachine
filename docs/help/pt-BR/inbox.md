---
title: Caixa de entrada
area: getting-started
summary: Leia e responda a e-mails e chats. Veja quem está aguardando quem.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: c96b46204ef92f37
---
## O que aparece na Caixa de entrada

Abra **Caixa de entrada** na barra lateral. No celular, abra o menu primeiro. A Caixa de entrada fica ativada por padrão e só você pode vê-la. Ela reúne conversas das suas contas de e-mail e chat conectadas, começando pelas mais recentes.

Cada linha leva à tarefa correspondente em **Para você**, mesmo que a notificação esteja programada para mais tarde. Uma tarefa em **Aguardando outras pessoas** tem um rótulo próprio. Uma promessa em aberto mostra quem prometeu o quê e, se houver, a data, além de um link para a promessa. As tarefas em **Parece feito** não aparecem abaixo da conversa, mesmo depois de serem encerradas.

Os e-mails do Salesflare aparecem com o nome do cliente e o assunto, como no Gmail. Uma conversa interna mostra o nome da outra pessoa. Se o e-mail mais recente gerou uma tarefa marcada como feita ou como não necessária, a linha ainda leva até ela e mostra esse rótulo. Outras fontes não mostram tarefas encerradas.

- **Caixa de entrada** mostra todas as conversas em aberto, começando pelas mais recentes.
- **Tarefa** mostra conversas em aberto com uma tarefa ou promessa que você precisa cumprir.
- **Aguardando** mostra conversas em aberto em que alguém precisa responder ou dar o próximo passo.
- **Adiada**, **Feito** e **Todos** aparecem na mesma linha. Em telas estreitas, deslize a linha para o lado para acessá-los. A lista **Adiada** mostra abaixo da prévia quando cada conversa vai voltar, começando pelas mais próximas.

**Tarefa** e **Aguardando** levam em conta o que ainda falta, independentemente de quem escreveu por último. O seletor de canais filtra qualquer visualização. **Todos** inclui conversas em aberto, adiadas e concluídas.

## Marcar como concluída ou adiar

No celular, deslize uma linha para a direita para marcá-la como concluída ou para a esquerda para adiá-la. Deslize até o ícone aumentar ou faça um movimento rápido e solte. Um deslize mais curto coloca a linha de volta. Ao adiar, o seletor de horário é aberto. Feche-o sem escolher um horário para a linha voltar. Em uma conversa adiada ou concluída, deslize para a esquerda para trazê-la de volta.

No computador, passe o cursor sobre uma linha ou selecione-a com o teclado e escolha **Marcar como concluída** ou **Adiar**. Em uma conversa aberta, as duas ações ficam no cabeçalho, ao lado do menu **⋮**, quando ele aparece. Use **Desfazer** depois de qualquer uma das ações ou **Reabrir** em uma conversa concluída.

Marcar uma conversa como concluída ou adiá-la faz o mesmo com as [tarefas](cards.md) abertas vinculadas a ela. **Marcar como concluída** encerra a conversa quando não restar nenhuma tarefa vinculada em aberto.

A opção **Adiar** de uma tarefa também adia a conversa. Quando todas as tarefas abertas de uma conversa estão em **Depois**, independentemente de onde foram adiadas, a conversa aparece em **Adiada**, não em **Tarefa** nem em **Aguardando**. Reabrir ou deixar de adiar a tarefa traz a conversa de volta.

Quando o adiamento termina, a conversa e a tarefa adiada voltam para perto do topo das listas. Na Caixa de entrada, a conversa fica na posição correspondente ao horário em que voltou e mostra esse horário. Até você abri-la, ela se destaca como nova e mostra há quanto tempo foi adiada, por exemplo, "Adiada há 3 dias".

Ao abrir uma conversa, você vê entre as mensagens o que fez com ela e quando: "Adiada até qua., 15:11", "Voltou do adiamento", "Adiamento encerrado", "Marcada como concluída", "Reaberta" e "Não precisa". Isso também vale para as tarefas, independentemente de onde você fez a escolha: no painel, no Telegram, em uma IA conectada ou no seu app de tarefas ("Concluída no Todoist"). Uma alteração repetida pelo app de tarefas aparece uma só vez.

Uma nova mensagem recebida traz de volta a conversa e as tarefas adiadas vinculadas a ela, sem esperar uma revisão. Uma tarefa concluída continua concluída, a menos que a nova mensagem exija que você aja novamente.

Se a conexão com o Gmail já tiver permissão para mover mensagens, **Marcar como concluída** arquiva a conversa no Gmail, e **Adiar** a tira da Caixa de entrada do Gmail até ela voltar. Sem essa permissão, a alteração se aplica apenas na The Machine.

## Abrir e responder

Selecione uma conversa para abri-la. Em uma tela larga, a lista continua à esquerda. No celular, use a seta para voltar à lista. Se você abriu uma conversa em outro lugar, escolha **Abrir na Caixa de entrada** no menu **⋮**, quando disponível.

Os balões de chat e os e-mails deixam um espaço entre parágrafos. Uma quebra de linha simples começa uma nova linha sem adicionar espaço. Pode levar um tempo para e-mails antigos salvos mostrarem esse espaçamento: a The Machine os atualiza em segundo plano, começando pelas mensagens recentes. Em e-mails, selecione os três pontos abaixo de uma resposta para ler o histórico citado quando ele estiver recolhido.

Para responder a um e-mail, escolha **Responder** ou **Responder a todos**. Em um chat que permite respostas, digite na caixa na parte de baixo. Quando você pressiona **Enviar**, a resposta vai para a mesma conversa. Se não for possível responder, a conversa explica o motivo.

As respostas começam a ser enviadas quando você pressiona **Enviar**, sem esperar a próxima sincronização da Caixa de entrada. O horário da resposta aparece quando o serviço confirma o envio. Alguns serviços espaçam o envio de mensagens sucessivas ou pedem que você aguarde.

Escolha **Cancelar** ao lado de **Aguardando envio** para cancelar uma resposta. Ela sai da conversa, e o texto volta para a caixa de mensagem vazia. Se você já começou outro rascunho ou se a resposta tem arquivos, escolha **Editar** para reabrir o rascunho cancelado. Quando a resposta mostra **Enviando…**, já é tarde demais para cancelá-la aqui.

Ao digitar em uma conversa do WhatsApp ou do Signal, você envia uma mensagem simples, sem citar uma mensagem anterior, quer abra o chat pela Caixa de entrada, quer por uma tarefa.

Títulos longos de conversa e nomes de remetentes são encurtados para dar espaço aos controles. No computador, passe o cursor sobre eles para ver o texto completo.

Uma borda esmaecida em uma tabela de e-mail indica que há mais colunas fora da tela. Role a tabela para o lado para vê-las.

Nas respostas de e-mail e WhatsApp, toque no clipe para escolher um arquivo, cole uma captura de tela na resposta com Ctrl+V (Cmd+V no Mac) ou solte arquivos na conversa. No app para celular, toque na câmera para tirar uma foto. Confira a prévia dos anexos antes de enviar.

Solte os arquivos quando **Solte para anexar** aparecer no centro da conversa. Para remover um anexo, use o × no canto superior direito. Com o teclado, pressione Tab até o botão de remoção e depois Enter.

Quando você cola um texto com uma imagem, o texto vai para a resposta. A imagem só é anexada se estiver na área de transferência como arquivo. Um link para uma imagem não anexa um arquivo.

Nas suas mensagens do WhatsApp, uma marca de seleção cinza significa que a mensagem foi enviada, duas marcas cinzas significam que foi entregue e duas marcas destacadas significam que foi lida. Se o status for desconhecido, só o horário aparece. Abrir o chat aqui não envia uma confirmação de leitura. Consulte [WhatsApp](whatsapp.md#what-it-reads).

O [Signal](signal-chats.md) usa marcas de seleção circuladas, que ficam preenchidas quando a mensagem é lida. O [Telegram](telegram-chats.md) usa uma marca para mensagens enviadas e duas para mensagens lidas. O [LinkedIn](linkedin.md) mostra **Lida** abaixo da última mensagem que informa como lida. A prévia da Caixa de entrada mostra a mesma marca quando a mensagem mais recente tem uma.

## Reagir a uma mensagem

Passe o cursor sobre uma mensagem, mantenha-a pressionada no celular ou use Tab até **Reagir à mensagem** e pressione Enter. Escolha um emoji ou abra **Mais reações**. Pressione Escape para fechar o seletor usando o teclado.

Selecione novamente uma reação sua para removê-la, se o app permitir. O Gmail envia a reação como um e-mail, que não pode ser desfeito depois da entrega. Se não houver seletor, a mensagem ou a conexão não permite enviar reações aqui.

Se a mensagem original não aparecer, uma linha curta informa quem reagiu e cita parte da mensagem, quando disponível.

## Informações da conversa e pessoas

Abra **Informações da conversa** pelo cabeçalho ou pelo menu **⋮**. Você verá quem está na conversa e as tarefas, fotos, arquivos e links relacionados. Em uma tela larga o suficiente, essa área fica aberta à direita da conversa.

Nos e-mails do Salesflare, o cabeçalho da conversa e **Informações da conversa** mostram o mesmo cliente que a Caixa de entrada. **Pessoas** lista os outros participantes, inclusive colegas de equipe, mas não você nem a pessoa que já aparece no topo. Confira os destinatários na caixa de resposta para ver quem vai recebê-la.

Em outros e-mails com vários participantes, o cabeçalho da conversa mostra os nomes, quando conhecidos, e usa os endereços nos outros casos. **Informações da conversa** mostra o endereço de cada participante.

Selecione o nome ou a foto de uma pessoa em uma mensagem ou em **Informações da conversa** para ver o [perfil](people.md) ou os dados de contato. Volte para continuar de onde parou.
