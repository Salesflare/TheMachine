---
title: Caixa de entrada
area: getting-started
summary: Leia e responda a e-mails e chats e veja quem está esperando por quem.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 063b8cd0ccd2f0f1
---
## O que aparece na Caixa de entrada

Abra **Caixa de entrada** na barra lateral. No celular, abra o menu primeiro. A Caixa de entrada fica ativada por padrão e só você pode vê-la. Ela reúne conversas das suas contas de e-mail e chat conectadas, começando pelas mais recentes.

Cada linha leva à tarefa correspondente em **Para você**, mesmo que a notificação esteja programada para mais tarde. Uma tarefa em **Aguardando outras pessoas** tem um rótulo próprio. Uma promessa em aberto mostra quem prometeu o quê e, se houver, a data, além de um link para a promessa. As tarefas **Parece feito** não aparecem abaixo da conversa, mesmo depois de serem encerradas.

Os e-mails do Salesflare aparecem com o nome do cliente e o assunto, como no Gmail. Uma conversa interna mostra o nome da outra pessoa. Se o e-mail mais recente gerou uma tarefa marcada como feita ou como não necessária, a linha continua levando à tarefa com esse rótulo. Outras fontes não mostram tarefas encerradas.

- **Caixa de entrada** mostra todas as conversas em aberto, começando pelas mais recentes.
- **Tarefa** mostra conversas em aberto com uma tarefa ou promessa que você precisa cumprir.
- **Aguardando** mostra conversas em aberto em que alguém precisa responder ou dar o próximo passo.
- **Adiada**, **Feito** e **Todos** aparecem na mesma linha. Em uma tela estreita, deslize a linha para o lado para acessá-las. A lista **Adiada** mostra abaixo da prévia quando cada conversa vai voltar, começando pelas que voltam primeiro.

**Tarefa** e **Aguardando** dependem do que ainda falta fazer, independentemente de quem escreveu por último. O seletor de canais filtra qualquer visualização. **Todos** inclui conversas em aberto, adiadas e feitas.

## Marcar como feito ou adiar

No celular, deslize uma linha para a direita para marcá-la como feita ou para a esquerda para adiá-la. Deslize até o ícone aumentar ou deslize rapidamente e solte. Um deslize mais curto faz a linha voltar ao lugar. Ao adiar, o seletor de horário é aberto. Se você fechar sem escolher um horário, a linha volta. Em uma conversa adiada ou feita, deslize para a esquerda para trazê-la de volta.

No computador, passe o cursor sobre uma linha ou selecione-a com o teclado e escolha **Marcar como feito** ou **Adiar**. Em uma conversa aberta, as duas ações ficam no cabeçalho, ao lado do menu **⋮**, quando ele aparece. Use **Desfazer** depois de qualquer uma das ações ou **Reabrir** em uma conversa feita.

Marcar uma conversa como feita ou adiá-la também faz o mesmo com as [tarefas](cards.md) em aberto vinculadas a ela. **Marcar como feito** encerra a conversa quando não houver mais nenhuma tarefa vinculada em aberto.

Ao **Adiar** uma tarefa, você também adia a conversa. Quando todas as tarefas em aberto de uma conversa estão em **Depois**, independentemente de quando foram adiadas, a conversa fica em **Adiada**, e não em **Tarefa** ou **Aguardando**. Reabrir ou deixar de adiar a tarefa faz a conversa voltar.

Quando o adiamento termina, a conversa e a tarefa adiada voltam para perto do topo das listas. Uma nova mensagem recebida faz a conversa e as tarefas adiadas vinculadas a ela voltarem sem esperar por uma revisão. Uma tarefa concluída continua feita, a menos que a nova mensagem exija que você volte a agir.

Se a conexão com o Gmail já tiver permissão para mover mensagens, **Marcar como feito** arquiva a conversa no Gmail, e **Adiar** a tira da caixa de entrada do Gmail até ela voltar. Sem essa permissão, a alteração vale apenas na The Machine.

## Abrir e responder

Selecione uma conversa para abri-la. Em uma tela larga, a lista continua à esquerda. No celular, use a seta para voltar à lista. Se você abriu uma conversa de outro lugar, escolha **Abrir na Caixa de entrada** no menu **⋮**, quando disponível.

Os balões de chat e os e-mails deixam um espaço entre os parágrafos. Uma única quebra de linha inicia uma nova linha sem adicionar espaço. E-mails salvos há mais tempo podem demorar para mostrar esse espaçamento: a The Machine os atualiza em segundo plano, começando pelos mais recentes. No e-mail, selecione os três pontos abaixo de uma resposta para ler o histórico citado, quando ele estiver recolhido.

Para responder a um e-mail, escolha **Responder** ou **Responder a todos**. Em um chat em que você pode responder, digite na caixa na parte inferior. Ao pressionar **Enviar**, sua resposta vai para a mesma conversa. Se não for possível responder, a conversa explica o motivo.

As respostas começam a ser enviadas assim que você pressiona **Enviar**, sem esperar pela próxima sincronização da Caixa de entrada. A resposta mostra o horário quando o serviço confirma o envio. Alguns serviços espaçam o envio de mensagens consecutivas ou pedem que você espere.

Escolha **Cancelar**, ao lado de **Aguardando envio**, para interromper uma resposta. Ela sai da conversa e o texto volta para a caixa de mensagem vazia. Se você já começou outro rascunho ou se a resposta tem arquivos, escolha **Editar** para reabrir o rascunho cancelado. Quando a resposta mostra **Enviando…**, já é tarde para cancelá-la por aqui.

Ao digitar em uma conversa do WhatsApp ou Signal, você envia uma mensagem simples, sem citar uma mensagem anterior, quer abra o chat pela Caixa de entrada ou por uma tarefa.

Títulos de conversa e nomes de remetentes longos são encurtados para dar espaço aos controles. No computador, passe o cursor sobre eles para ver o texto completo.

Uma borda esmaecida em uma tabela de e-mail indica que há mais colunas fora da tela. Role a tabela para o lado para vê-las.

Nas respostas por e-mail e WhatsApp, toque no clipe para escolher um arquivo, cole uma captura de tela na resposta com Ctrl+V (Cmd+V no Mac) ou solte arquivos na conversa. No app para celular, toque na câmera para tirar uma foto. Confira a prévia do anexo antes de enviar.

Solte os arquivos quando **Solte para anexar** aparecer no centro da conversa. Para remover um anexo, use o × no canto superior direito. Com o teclado, pressione Tab até o botão de remoção e depois Enter.

Quando você cola um texto com uma imagem, o texto vai para a resposta. A imagem só é anexada se estiver na área de transferência como arquivo. Um link para uma imagem, sozinho, não anexa um arquivo.

Nas mensagens que você envia pelo WhatsApp, um tique cinza significa que a mensagem foi enviada, dois tiques cinza significam que foi entregue e dois tiques destacados significam que foi lida. Se o status for desconhecido, só o horário aparece. Abrir o chat aqui não envia uma confirmação de leitura. Consulte [WhatsApp](whatsapp.md#what-it-reads).

O [Signal](signal-chats.md) usa tiques circulados, preenchidos quando a mensagem é lida. O [Telegram](telegram-chats.md) usa um tique para indicar que a mensagem foi enviada e dois para indicar que foi lida. O [LinkedIn](linkedin.md) mostra **Lida** abaixo da última mensagem que informa como lida. A prévia da Caixa de entrada mostra o mesmo indicador quando a mensagem mais recente tem um.

## Reagir a uma mensagem

Passe o cursor sobre uma mensagem, mantenha o dedo pressionado sobre ela no celular ou use Tab para selecionar **Reagir à mensagem** e pressione Enter. Escolha um emoji ou abra **Mais reações**. Pressione Escape para fechar o seletor com o teclado.

Selecione novamente uma reação sua para removê-la, quando o app permitir. O Gmail envia a reação como um e-mail, e não é possível removê-la depois que é entregue. Se o seletor não aparecer, a mensagem ou a conexão não permite enviar reações por aqui.

Se a mensagem original não estiver visível, uma linha curta informa quem reagiu e cita um trecho da mensagem, quando disponível.

## Informações da conversa e pessoas

Abra **Informações da conversa** pelo cabeçalho ou pelo menu **⋮**. Ali, você vê quem está na conversa e as tarefas, fotos, arquivos e links relacionados. Em uma tela larga o bastante, o painel permanece aberto à direita da conversa.

Nos e-mails do Salesflare, o cabeçalho da conversa e **Informações da conversa** mostram o mesmo cliente que aparece na Caixa de entrada. **Pessoas** lista os outros participantes, incluindo colegas de equipe, mas não inclui você nem a pessoa que já aparece no topo. Confira os destinatários na caixa de resposta para ver quem vai receber sua resposta.

Em outros e-mails com vários participantes, o cabeçalho da conversa mostra os nomes, quando conhecidos, e usa os endereços nos outros casos. **Informações da conversa** mostra o endereço de cada participante.

Selecione o nome ou a foto de uma pessoa em uma mensagem ou em **Informações da conversa** para ver o [perfil](people.md) ou os dados de contato. Volte para continuar de onde estava lendo.
