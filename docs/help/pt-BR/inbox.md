---
title: Caixa de entrada
area: getting-started
summary: Leia e responda a e-mails e chats. Veja quem está esperando uma resposta de quem.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: eb30630a2d8ab3b5
---
## O que aparece na Caixa de entrada

Abra **Caixa de entrada** na barra lateral. No celular, abra o menu primeiro. A Caixa de entrada fica ativada por padrão e só você pode vê-la. Ela reúne as conversas das suas contas de e-mail e chat conectadas, começando pelas mais recentes.

Cada linha leva à tarefa correspondente em **Para você**, mesmo que a notificação esteja programada para mais tarde. Uma tarefa em **Aguardando outras pessoas** tem esse rótulo, que não aparece quando o título da tarefa já começa com "Aguardando". Uma promessa em aberto mostra quem prometeu o quê e, se houver, a data, com um link para a promessa. Tarefas com **Parece feito** não aparecem abaixo da conversa, mesmo depois de serem encerradas.

Os e-mails do Salesflare aparecem com o nome do cliente, e o assunto é exibido como no Gmail. Uma conversa interna mostra o nome da outra pessoa. Se o e-mail mais recente gerou uma tarefa marcada como feita ou como não necessária, a linha ainda leva até ela com esse rótulo. Outras fontes não mostram tarefas encerradas.

- **Caixa de entrada** mostra todas as conversas em aberto, começando pelas mais recentes.
- **Tarefa** mostra conversas em aberto com uma tarefa ou promessa que você precisa cumprir.
- **Aguardando** mostra conversas em aberto em que alguém precisa responder ou dar o próximo passo.
- **Adiada**, **Feito** e **Todos** aparecem na mesma linha. Em telas estreitas, deslize a linha para o lado para acessá-las. A lista **Adiada** mostra abaixo da prévia quando cada conversa volta, começando pelas que voltam primeiro.

**Tarefa** e **Aguardando** consideram o que ainda está pendente, independentemente de quem escreveu por último. O seletor de canais filtra qualquer visualização. **Todos** inclui conversas em aberto, adiadas e concluídas.

## Marcar como feita ou adiar

No celular, deslize uma linha para a direita para marcá-la como feita ou para a esquerda para adiá-la. Deslize até o ícone aumentar ou faça um movimento rápido e solte. Um deslize mais curto faz a linha voltar ao lugar. Ao adiar, o seletor de horário é aberto. Feche-o sem escolher um horário para a linha voltar. Em uma conversa adiada ou concluída, deslize para a esquerda para trazê-la de volta.

No computador, passe o cursor sobre uma linha ou use o teclado para selecioná-la e escolha **Marcar como feita** ou **Adiar**. Em uma conversa aberta, as duas ações ficam no cabeçalho, ao lado do menu **⋮**, quando ele aparece. Use **Desfazer** depois de qualquer uma dessas ações ou **Reabrir** em uma conversa concluída.

Marcar uma conversa como feita ou adiá-la também faz o mesmo com as [tarefas](cards.md) em aberto vinculadas a ela. **Marcar como feita** encerra a conversa quando não restar nenhuma tarefa vinculada em aberto.

Adiar uma tarefa adia somente a tarefa, não importa onde você faça isso: em Tarefas, no Telegram, no seu app de tarefas ou em um chat. A conversa continua no lugar determinado pelas mensagens, com uma linha como "Tarefa adiada até seg. 09:00" abaixo dela. Uma tarefa adiada não entra em **Tarefa** nem em **Aguardando** até voltar.

Quando o adiamento de uma conversa termina, ela volta para perto do topo da Caixa de entrada. A posição é definida pelo horário em que voltou, que também é exibido. Até você abrir a conversa, ela aparece em destaque como nova, com uma linha indicando quando você a adiou, como "Adiada há 3 dias".

Se outra pessoa escrever em uma conversa adiada, ela volta na hora: aparece no topo, na posição determinada pelo horário da mensagem, e fica marcada como nova até você abri-la. As tarefas adiadas da conversa continuam adiadas até o horário definido. Suas próprias mensagens, reações e avisos automáticos não fazem a conversa voltar.

Ao abrir uma conversa, você vê entre as mensagens o que fez e quando: "Conversa adiada até qua. 15:11", "Voltou do adiamento", "Você cancelou o adiamento", "Marcada como feita", "Reaberta" e "Não precisa". Isso também vale para as tarefas, independentemente de onde você fez a alteração ("Concluída no Todoist", "Tarefa adiada até seg. 09:00"). Se o app de tarefas repetir uma alteração, ela aparece uma só vez.

Uma tarefa concluída continua feita, a menos que uma nova mensagem exija que você aja novamente.

Se a conexão com o Gmail já tiver permissão para mover mensagens, **Marcar como feita** arquiva a conversa lá, e **Adiar** a tira da caixa de entrada do Gmail até ela voltar. Sem essa permissão, a alteração vale somente na The Machine.

## Abrir e responder

Selecione uma conversa para abri-la. Em uma tela larga, a lista continua à esquerda. No celular, use a seta para voltar à lista. Se você abriu uma conversa de outro lugar, escolha **Abrir na Caixa de entrada** no menu **⋮**, quando disponível.

Os balões de chat e os e-mails deixam espaço entre os parágrafos. Uma quebra de linha simples começa uma nova linha sem adicionar espaço. E-mails antigos salvos podem demorar para mostrar esse espaçamento: a The Machine atualiza esses e-mails em segundo plano, começando pelos mais recentes. Em um e-mail, selecione os três pontos abaixo de uma resposta para ler o histórico citado quando ele estiver recolhido.

Para e-mails, escolha **Responder** ou **Responder a todos**. Em um chat que aceita respostas, digite na caixa na parte de baixo. Ao pressionar **Enviar**, a resposta vai para a mesma conversa, mesmo que você tenha sido a última pessoa a escrever. Em uma mensagem direta do Slack, ela vai para a própria mensagem, não para uma conversa em sequência. Se não for possível responder, a conversa explica o motivo.

As respostas começam a ser enviadas quando você pressiona **Enviar**, sem esperar pela próxima sincronização da Caixa de entrada. A resposta mostra o horário quando o serviço confirma o envio. Alguns serviços espaçam mensagens enviadas em sequência ou pedem que você espere.

Escolha **Cancelar** ao lado de **Aguardando envio** para cancelar uma resposta. Ela sai da conversa, e o texto volta para a caixa de mensagem vazia. Se você já começou outro rascunho ou se a resposta tem arquivos, escolha **Editar** para reabrir o rascunho cancelado. Quando a resposta mostrar **Enviando…**, não será mais possível cancelá-la por aqui.

Ao digitar em uma conversa do WhatsApp ou do Signal, você envia uma mensagem simples, sem citar uma mensagem anterior, seja ao abrir o chat pela Caixa de entrada ou por uma tarefa.

Títulos longos de conversas e nomes de remetentes são encurtados para deixar espaço para os controles. No computador, passe o cursor sobre eles para vê-los por inteiro.

Uma borda esmaecida em uma tabela de e-mail indica que há mais colunas fora da tela. Role a tabela para o lado para vê-las.

Nas respostas de e-mail e WhatsApp, toque no clipe para escolher um arquivo, cole uma captura de tela na resposta com Ctrl+V (Cmd+V em um Mac) ou solte arquivos na conversa. No app para celular, toque na câmera para tirar uma foto. Confira a prévia do anexo antes de enviar.

Solte os arquivos quando **Solte para anexar** aparecer no centro da conversa. Para remover um anexo, use o × no canto superior direito dele. Com o teclado, use Tab para ir até o botão de remover e pressione Enter.

Quando você cola um texto com uma imagem, o texto vai para a resposta. Uma imagem só é anexada se estiver na área de transferência como arquivo. Um link para uma imagem, por si só, não anexa um arquivo.

Nas suas mensagens do WhatsApp, uma marca de seleção cinza significa que a mensagem foi enviada, duas marcas cinzas significam que foi entregue e duas marcas destacadas significam que foi lida. Se o status for desconhecido, só o horário aparece. Abrir o chat aqui não envia uma confirmação de leitura. Consulte [WhatsApp](whatsapp.md#what-it-reads).

O [Signal](signal-chats.md) usa marcas de seleção circuladas, que ficam preenchidas quando a mensagem é lida. O [Telegram](telegram-chats.md) usa uma marca para indicar que a mensagem foi enviada e duas para indicar que foi lida. O [LinkedIn](linkedin.md) mostra **Lida** abaixo da última mensagem que informa como lida. A prévia da Caixa de entrada mostra a mesma marca quando a mensagem mais recente tem uma.

## Reagir a uma mensagem

Passe o cursor sobre uma mensagem, toque e segure nela no celular ou use Tab para ir até **Reagir à mensagem** e pressione Enter. Escolha um emoji ou abra **Mais reações**. Pressione Escape para fechar o seletor pelo teclado.

Selecione de novo uma reação sua para removê-la, se o app permitir. O Gmail envia a reação como um e-mail, que não pode ser removido depois da entrega. Se o seletor não aparecer, a mensagem ou a conexão não permite enviar reações por aqui.

Se a mensagem original não aparecer, uma linha curta informa quem reagiu e cita um trecho da mensagem, quando disponível.

## Informações da conversa e pessoas

Abra **Informações da conversa** pelo cabeçalho ou pelo menu **⋮**. Ali você vê quem participa da conversa e as tarefas, fotos, arquivos e links relacionados. Em uma tela larga o suficiente, o painel fica aberto à direita da conversa.

Nos e-mails do Salesflare, o cabeçalho da conversa e **Informações da conversa** mostram o mesmo cliente que a Caixa de entrada. **Pessoas** lista os outros participantes, incluindo colegas de equipe, mas não você nem a pessoa que já aparece no topo. Confira os destinatários na caixa de resposta para ver quem vai recebê-la.

Em outros e-mails com vários participantes, o cabeçalho da conversa mostra os nomes, quando conhecidos, e usa os endereços nos outros casos. **Informações da conversa** mostra o endereço de cada participante.

Selecione o nome ou a foto de uma pessoa em uma mensagem ou em **Informações da conversa** para ver o [perfil](people.md) ou os dados de contato dela. Volte para continuar de onde parou.
