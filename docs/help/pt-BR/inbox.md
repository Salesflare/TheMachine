---
title: Caixa de entrada
area: getting-started
summary: Leia e responda a e-mails e chats, e veja quem está esperando por quem.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: f8c8450d70a47abd
---
## O que aparece na Caixa de entrada

Abra **Caixa de entrada** na barra lateral. No celular, abra o menu primeiro. A Caixa de entrada fica ativada por padrão e só você pode vê-la. Ela reúne conversas das suas contas de e-mail e chat conectadas, começando pelas mais recentes.

Cada linha leva à tarefa correspondente em **Para você**, mesmo que a notificação esteja programada para aparecer mais tarde. Uma tarefa em **Aguardando outras pessoas** tem um rótulo próprio, que não aparece quando o título da tarefa já começa com "Aguardando". Uma promessa em aberto informa quem prometeu o quê e a data, se houver, além de um link para a promessa. Tarefas **Parece feito** não aparecem abaixo da conversa, mesmo depois de serem encerradas.

Os e-mails do Salesflare aparecem com o nome do cliente, e o assunto é exibido como no Gmail. Uma conversa interna mostra o nome da outra pessoa. Se o e-mail mais recente gerou uma tarefa marcada como feita ou como não necessária, a linha ainda leva até ela com esse rótulo. Outras fontes não mostram tarefas encerradas.

- **Caixa de entrada** mostra todas as conversas em aberto, começando pelas mais recentes.
- **Tarefa** mostra conversas em aberto com uma tarefa ou promessa que você precisa cumprir.
- **Aguardando** mostra conversas em aberto em que alguém precisa responder ou dar o próximo passo.
- **Adiada**, **Feito** e **Todos** ficam no botão **⋯** no fim da linha. Depois que você escolhe uma opção, o botão mostra o nome dela. Em telas estreitas, **Aguardando** também pode aparecer nesse menu. A lista **Adiada** mostra abaixo da prévia quando cada conversa vai voltar, começando pela que retorna primeiro.

**Tarefa** e **Aguardando** dependem do que ainda está pendente, independentemente de quem escreveu por último. O seletor de canais filtra qualquer visualização. **Todos** inclui conversas em aberto, adiadas e concluídas.

## Marcar como feito ou adiar

No celular, deslize uma linha para a direita para marcá-la como feita ou para a esquerda para adiá-la. Deslize até o ícone aumentar ou faça um movimento rápido e solte. Um deslize mais curto faz a linha voltar ao lugar. Ao adiar, o seletor de horário é aberto. Se você fechar sem escolher um horário, a linha volta. Em uma conversa adiada ou concluída, deslize para a esquerda para trazê-la de volta.

No computador, passe o cursor sobre uma linha ou selecione-a com o teclado e escolha **Marcar como feito** ou **Adiar**. Em uma conversa aberta, as duas ações ficam no cabeçalho, ao lado do menu **⋮**, quando ele aparece. Use **Desfazer** depois de qualquer uma das ações ou **Reabrir** em uma conversa concluída.

Marcar uma conversa como feita ou adiá-la também faz o mesmo com as [tarefas](cards.md) em aberto vinculadas a ela. **Marcar como feito** encerra a conversa quando não há mais tarefas vinculadas em aberto.

Adiar uma tarefa adia somente a tarefa, independentemente de onde você fizer isso: em Tarefas, no Telegram, no app de tarefas ou em um chat. A conversa continua no lugar determinado pelas mensagens, com uma linha como "Tarefa adiada até seg. 09:00 · Enviar a apresentação" abaixo dela. Uma tarefa adiada não conta para **Tarefa** nem para **Aguardando** até voltar.

Quando o adiamento de uma conversa termina, ela volta para perto do topo da Caixa de entrada. A posição depende do horário em que voltou, que também é exibido. Até você abri-la, ela aparece destacada como nova, com uma linha que informa quando foi adiada, como "Adiada há 3 dias".

Quando outra pessoa escreve em uma conversa adiada, ela volta na hora: aparece no topo, na posição correspondente ao horário da mensagem, e fica marcada como nova até você abri-la. As tarefas adiadas da conversa continuam adiadas até o horário definido. Suas próprias mensagens, reações e avisos automáticos não fazem a conversa voltar.

Ao abrir uma conversa, você vê entre as mensagens o que fez e quando: "Conversa adiada até qua. 15:11", "Voltou do adiamento", "Adiamento cancelado", "Marcada como feita", "Reaberta" e "Não precisa". Isso também inclui as tarefas, independentemente de onde você fez a alteração ("Feita no Todoist", "Tarefa adiada até seg. 09:00"). Uma alteração repetida pelo app de tarefas aparece uma única vez.

Uma tarefa concluída continua feita, a menos que uma nova mensagem exija que você volte a agir.

Se a conexão do Gmail já tiver permissão para mover mensagens, **Marcar como feito** arquiva a conversa no Gmail, e **Adiar** a tira da Caixa de entrada do Gmail até ela voltar. Sem essa permissão, a alteração se aplica somente na The Machine.

## Abrir e responder

Selecione uma conversa para abri-la. Em uma tela larga, a lista continua à esquerda. No celular, use a seta para voltar à lista. Se você abriu a conversa em outro lugar, escolha **Abrir na Caixa de entrada** no menu **⋮**, se disponível.

Balões de chat e e-mails deixam um espaço entre os parágrafos. Uma única quebra de linha inicia uma nova linha sem adicionar espaço. E-mails salvos há mais tempo podem levar um pouco para mostrar esse espaçamento: a The Machine os atualiza em segundo plano, começando pelos e-mails mais recentes. Em um e-mail, selecione os três pontos abaixo de uma resposta para ler o histórico citado quando ele estiver recolhido.

Para e-mails, escolha **Responder** ou **Responder a todos**. Em um chat que aceita respostas, digite na caixa na parte inferior. A resposta vai para a mesma conversa quando você seleciona **Enviar**, mesmo que tenha sido você quem escreveu por último. Em uma mensagem direta do Slack, ela vai para a própria mensagem, não para uma conversa em thread. Se não for possível responder, a conversa informa o motivo.

As respostas começam a ser enviadas assim que você seleciona **Enviar**, sem esperar pela próxima sincronização da Caixa de entrada. O horário da resposta aparece quando o serviço confirma o envio. Alguns serviços espaçam mensagens enviadas em sequência ou pedem que você aguarde.

Selecione **Cancelar** ao lado de **Aguardando envio** para cancelar uma resposta. Ela sai da conversa, e o texto volta para a caixa de mensagem vazia. Se você já começou outro rascunho ou se a resposta tiver arquivos, selecione **Editar** para reabrir o rascunho cancelado. Quando a resposta mostrar **Enviando…**, já é tarde demais para cancelá-la por aqui.

Ao digitar em uma conversa do WhatsApp ou do Signal, você envia uma mensagem simples, sem citar uma mensagem anterior, quer abra o chat pela Caixa de entrada ou por uma tarefa.

Títulos longos de conversas e nomes de remetentes são encurtados para dar espaço aos controles. No computador, passe o cursor sobre eles para ver o texto completo.

Uma borda esmaecida em uma tabela de e-mail indica que há mais colunas fora da tela. Role a tabela para os lados para vê-las.

Nas respostas de e-mail e WhatsApp, toque no clipe para escolher um arquivo, cole uma captura de tela na resposta com Ctrl+V (Cmd+V no Mac) ou solte arquivos na conversa. No app para celular, toque na câmera para tirar uma foto. Confira a prévia do anexo antes de enviar.

Solte os arquivos quando **Solte para anexar** aparecer no centro da conversa. Para remover um anexo, use o × no canto superior direito. Com o teclado, use Tab até o botão de remoção e pressione Enter.

Quando você cola um texto com uma imagem, o texto vai para a resposta. A imagem só é anexada se estiver na área de transferência como um arquivo. Um link para uma imagem, por si só, não anexa um arquivo.

Nas suas mensagens do WhatsApp, uma marca de verificação cinza significa que a mensagem foi enviada, duas marcas cinzas significam que foi entregue e duas marcas destacadas significam que foi lida. Se o status for desconhecido, só o horário aparece. Abrir o chat por aqui não envia uma confirmação de leitura. Consulte [WhatsApp](whatsapp.md#what-it-reads).

O [Signal](signal-chats.md) usa marcas de verificação circulares, preenchidas quando a mensagem é lida. O [Telegram](telegram-chats.md) usa uma marca para mensagens enviadas e duas para mensagens lidas. O [LinkedIn](linkedin.md) mostra **Lida** abaixo da última mensagem que informa como lida. A prévia da Caixa de entrada mostra a mesma marca quando a mensagem mais recente tem uma.

## Reagir a uma mensagem

Passe o cursor sobre uma mensagem, mantenha o dedo pressionado nela no celular ou use Tab até **Reagir à mensagem** e pressione Enter. Escolha um emoji ou abra **Mais reações**. Pressione Escape para fechar o seletor usando o teclado.

Selecione novamente uma das suas reações para removê-la, quando o app permitir. O Gmail envia a reação como um e-mail e não permite removê-la depois da entrega. Se o seletor não aparecer, a mensagem ou a conexão não permite enviar reações por aqui.

Se a mensagem original não aparecer, uma linha curta informa quem reagiu e cita parte da mensagem, quando disponível.

## Informações da conversa e pessoas

Abra **Informações da conversa** pelo cabeçalho ou pelo menu **⋮**. Essa seção mostra quem participa da conversa e as tarefas, fotos, arquivos e links relacionados. Em uma tela larga o suficiente, ela fica aberta à direita da conversa.

Nos e-mails do Salesflare, o cabeçalho da conversa e **Informações da conversa** mostram o mesmo cliente que a Caixa de entrada. **Pessoas** lista os outros participantes, incluindo colegas de equipe, mas não mostra você nem a pessoa que já aparece no topo. Confira os destinatários na caixa de resposta para ver quem vai receber sua resposta.

Em outros e-mails com vários participantes, o cabeçalho da conversa mostra os nomes, quando disponíveis, e usa os endereços caso contrário. **Informações da conversa** mostra o endereço de cada participante.

Selecione o nome ou a foto de uma pessoa em uma mensagem ou em **Informações da conversa** para ver o [perfil](people.md) ou os dados de contato. Volte para continuar de onde parou.
