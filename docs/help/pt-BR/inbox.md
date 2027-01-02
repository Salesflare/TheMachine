---
title: Caixa de entrada
area: getting-started
summary: Leia e responda a e-mails e chats. Veja também quem está esperando uma resposta de quem.
covers: tab:conversations
code: machine/app/inbox.py, machine/app/archive_on_done.py, dashboard/todos-archive.js, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: ad5e6e4d283846f0
---
## O que aparece na Caixa de entrada

Abra **Caixa de entrada** na barra lateral. No celular, abra o menu primeiro. A Caixa de entrada fica ativada por padrão e só você pode vê-la. Ela reúne conversas das suas contas de e-mail e chat conectadas, começando pelas mais recentes.

Cada linha leva à tarefa correspondente em **Para você**, mesmo que a notificação esteja programada para mais tarde. Uma tarefa em **Aguardando outras pessoas** tem o próprio rótulo, que não aparece quando o título da tarefa já começa com "Aguardando". Uma promessa em aberto informa quem prometeu o quê e, se houver, a data, além de um link para a promessa. As tarefas de **Parece feito** não aparecem abaixo da conversa, mesmo depois de serem concluídas.

Os e-mails do Salesflare aparecem com o nome do cliente, e o assunto é exibido como no Gmail. Uma conversa interna mostra o nome da outra pessoa. Se o e-mail mais recente gerou uma tarefa marcada como feita ou como não necessária, a linha ainda leva até ela com esse rótulo. Outras fontes não mostram tarefas encerradas.

- **Caixa de entrada** mostra todas as conversas em aberto, começando pelas mais recentes.
- **A fazer** mostra conversas em aberto com uma tarefa ou promessa que você precisa cumprir.
- **Aguardando** mostra conversas em aberto em que alguém precisa responder ou dar o próximo passo.
- **Adiada**, **Feito** e **Todos** ficam no botão **⋯** no fim da linha. Depois que você escolhe uma opção, o botão mostra o nome dela. Em telas estreitas, **Aguardando** também pode aparecer ali. A lista **Adiada** mostra, abaixo da prévia, quando cada conversa vai voltar, começando pela que volta primeiro.

**A fazer** e **Aguardando** se baseiam no que ainda falta, independentemente de quem escreveu por último. O seletor de canal filtra qualquer visualização. **Todos** inclui conversas em aberto, adiadas e concluídas.

A opção **Trabalho** ou **Pessoal** na barra lateral também filtra a Caixa de entrada. Quando uma delas está ativada, aparece uma linha acima das conversas, como **Só trabalho**. Toque em **Mostrar todas** para voltar a ver todas as conversas.

Cada conversa fica em Trabalho ou Pessoal conforme o assunto, não apenas pela conta em que chegou. Um chat do WhatsApp com um colega sobre um negócio aparece em Trabalho, enquanto uma conversa com a família fica em Pessoal. A Machine considera a área das tarefas da conversa e quem participa dela. Um grupo misto, ou um chat que ela não consegue identificar, fica na área da conta correspondente. E-mails de uma conta de trabalho ficam sempre em Trabalho.

Para mudar a área, abra a conversa e escolha **Mover para Trabalho** ou **Mover para Pessoal** no menu **⋮**. A Caixa de entrada mantém sua escolha. Ela muda apenas onde a conversa aparece: as tarefas continuam na área delas, e o que sua equipe vê não muda.

## Buscar

Selecione a lupa no cabeçalho da Caixa de entrada e comece a digitar um nome, canal ou assunto. Você pode digitar só o começo de cada palavra. A busca também encontra palavras nas mensagens e mostra a mensagem correspondente mais recente de cada conversa. Abra um resultado e depois volte para continuar a busca de onde parou.

A busca inclui conversas em aberto, adiadas e concluídas. Os filtros de canal e de Trabalho ou Pessoal continuam valendo. Se houver resultados fora desses filtros, escolha **Buscar em todos os lugares** para removê-los.

## Marcar como feito ou adiar

No celular, deslize uma linha para a direita para marcá-la como feita ou para a esquerda para adiá-la. Deslize até o ícone aumentar ou faça o movimento rapidamente e solte. Um deslize mais curto faz a linha voltar ao lugar. Ao adiar, o seletor de horário é aberto. Se você fechá-lo sem escolher um horário, a linha volta. Em uma conversa adiada ou concluída, deslize para a esquerda para trazê-la de volta.

No computador, passe o cursor sobre uma linha ou selecione-a com o teclado e escolha **Marcar como feita** ou **Adiar**. Em uma conversa aberta, as duas ações ficam no cabeçalho, ao lado do menu **⋮**, quando ele aparece. Use **Desfazer** depois de qualquer uma dessas ações ou **Reabrir** em uma conversa concluída.

Marcar uma conversa como feita ou adiá-la também faz o mesmo com as [tarefas](cards.md) em aberto vinculadas a ela. Concluir a última tarefa vinculada também marca uma conversa de e-mail como feita, a menos que ainda haja uma mensagem mais recente aguardando revisão. Um chat, como WhatsApp, Signal, Telegram ou Slack, continua na Caixa de entrada até você marcá-lo como feito.

Adiar uma tarefa adia apenas a tarefa, não importa onde você faça isso: em Tarefas, no Telegram, no app de tarefas ou em um chat. A conversa continua no lugar determinado pelas mensagens, com uma linha como "Tarefa adiada até seg. às 09:00 · Enviar a apresentação". Uma tarefa adiada não conta para **A fazer** nem para **Aguardando** até voltar.

Quando o adiamento de uma conversa termina, ela volta perto do topo da Caixa de entrada. A posição depende do horário em que voltou, que também é exibido. Até você abrir a conversa, ela aparece como nova, com uma linha informando quando você a adiou, como "Adiada há 3 dias".

Quando outra pessoa escreve em uma conversa adiada, ela volta na hora: aparece no topo, na posição correspondente ao horário da mensagem, e fica como nova até você abri-la. As tarefas adiadas dessa conversa continuam adiadas até o horário definido. Suas próprias mensagens, reações e avisos automáticos não fazem a conversa voltar.

Em uma conversa aberta, você vê o que fez entre as mensagens e quando fez: "Conversa adiada até qua. às 15:11", "Voltou do adiamento", "Adiamento cancelado", "Marcada como feita", "Reaberta" e "Não precisa". Isso também vale para as tarefas, independentemente de onde você fez a alteração ("Concluída no Todoist", "Tarefa adiada até seg. às 09:00"). Se o app de tarefas repetir uma alteração, ela aparece uma só vez.

Uma tarefa concluída continua feita, a menos que uma nova mensagem exija que você volte a agir.

Se a conexão com o Gmail já tiver permissão para mover mensagens, **Marcar como feita** arquiva a conversa nele, e **Adiar** a remove da caixa de entrada do Gmail até que volte. Sem essa permissão, e nas contas do Outlook e de outros serviços de e-mail, a alteração vale apenas na The Machine.

## Arquivar o e-mail de uma tarefa concluída

Esse recurso está sendo testado primeiro em algumas Machines. Nelas, ao marcar como feita a última [tarefa](cards.md) de uma conversa por e-mail, aparece a pergunta: **Concluído. Quer arquivar o e-mail também?** Escolha **Arquivar** para tirar a conversa da caixa de entrada do Gmail ou Outlook. Se você deixar o aviso como está ou dispensá-lo com um gesto, a conversa continua na caixa de entrada.

Depois que você arquiva duas vezes, aparece uma oferta única para fazer isso sempre. Se você dispensar o aviso com um gesto duas vezes seguidas ou ignorá-lo cinco vezes, ele não aparece por 30 dias. Altere essa opção em **Configurações**, **Geral**, **Arquivar e-mails quando eu marcar como concluído**: **Perguntar**, **Sempre** ou **Nunca**. Com **Sempre**, marcar uma tarefa como feita no Telegram também arquiva o e-mail.

A conversa continua na caixa de entrada enquanto houver algo em aberto nela: outra tarefa, mesmo que adiada, uma promessa, uma resposta em rascunho, agendada ou a caminho, ou uma mensagem mais recente que você ainda não leu. Sua Machine verifica isso novamente antes de mover qualquer coisa. Se algo surgir depois de **Concluído e arquivado.**, ela avisa uma vez que o e-mail continuará na caixa de entrada.

**Desfazer** e **Reabrir** restauram a tarefa e a conversa. Se, nesse meio-tempo, você tiver movido ou excluído o e-mail, ele continua onde você o deixou.

Funciona com o Outlook quando a The Machine pode enviar e-mails por essa conta e com o Gmail somente quando sua conexão já tem permissão para mover mensagens. Nos outros serviços, a pergunta não aparece. **Marcar como feita** em uma conversa na própria Caixa de entrada é uma ação separada: no Gmail, ela também arquiva o e-mail, mesmo com **Nunca**.

## Abrir e responder

Selecione uma conversa para abri-la. Em uma tela larga, a lista continua à esquerda. No celular, use a seta para voltar à lista. Se você abriu uma conversa de outro lugar, escolha **Abrir na Caixa de entrada** no menu **⋮**, quando essa opção estiver disponível.

Se uma mensagem do LinkedIn, X ou Teams chegou primeiro pelas [Notificações do Android](android.md), uma prévia identificada pode aparecer na parte de baixo da conversa. Sua Machine só mostra essa prévia quando consegue identificar a qual chat ela pertence. Quando a conexão é atualizada, a mensagem completa substitui a prévia.

Os anexos de uma mensagem do [LinkedIn](linkedin.md) aparecem abaixo do texto. Selecione um para abrir a conversa no LinkedIn. Se a mensagem mais recente for só uma foto, GIF, vídeo ou mensagem de voz, a prévia na Caixa de entrada informa o que foi anexado.

Os balões de chat e os e-mails deixam um espaço entre parágrafos. Uma quebra de linha simples começa uma nova linha sem adicionar espaço. E-mails antigos salvos podem demorar para aparecer com esse espaçamento: a The Machine os atualiza em segundo plano, começando pelos mais recentes. No e-mail, selecione os três pontos abaixo de uma resposta para ler o histórico citado quando ele estiver recolhido.

No e-mail, escolha **Responder** ou **Responder a todos**. Em um chat em que você pode responder, digite na caixa na parte de baixo. Ao pressionar **Enviar**, a resposta vai para a mesma conversa, mesmo que você tenha escrito por último. Em uma mensagem direta do Slack, ela vai para a própria conversa, não como resposta separada a uma mensagem. Se não for possível responder, a conversa informa o motivo.

Em um Fleet de Trabalho, uma linha acima da caixa pode avisar que [uma pessoa da equipe acabou de falar](team-graph.md#before-you-write-to-someone) com a pessoa para quem você está respondendo.

As respostas começam a ser enviadas quando você pressiona **Enviar**, sem esperar pela próxima sincronização da Caixa de entrada. Feche e abra a conversa novamente para ver a resposta e saber se ela ainda está sendo enviada. A resposta mostra o horário quando o serviço confirma o envio. Alguns serviços espaçam o envio de mensagens consecutivas ou pedem que você espere.

Se você abriu a conversa a partir de uma tarefa, a resposta enviada conta para essa tarefa. Na Caixa de entrada, ela também pode contar quando há uma única tarefa claramente vinculada à conversa. **Abrir** no aviso de envio leva até essa tarefa, se houver uma.

Escolha **Cancelar** ao lado de **Aguardando envio** para interromper uma resposta. Ela sai da conversa, e o texto volta para a caixa de mensagem vazia. Se você já começou outro rascunho ou se a resposta tem arquivos, escolha **Editar** para reabrir o rascunho cancelado. Quando a resposta mostra **Enviando…**, já é tarde para cancelá-la aqui.

Ao digitar em uma conversa do WhatsApp ou Signal, você envia uma mensagem simples, sem citar uma mensagem anterior, tanto quando abre o chat pela Caixa de entrada quanto por uma tarefa.

Títulos longos de conversas e nomes de remetentes são encurtados para deixar espaço para os controles. No computador, passe o cursor sobre um deles para ver o nome completo.

Uma borda esmaecida em uma tabela de e-mail indica que há mais colunas fora da tela. Role a tabela para os lados para vê-las.

Nas respostas de e-mail e do WhatsApp, toque no clipe para escolher um arquivo, cole uma captura de tela na resposta com Ctrl+V (Cmd+V no Mac) ou solte arquivos na conversa. No app para celular, toque na câmera para tirar uma foto. Confira a prévia do anexo antes de enviar.

Solte os arquivos quando **Solte para anexar** aparecer no centro da conversa. Para remover um anexo, use o × no canto superior direito. Com o teclado, pressione Tab até chegar ao botão de remover e depois Enter.

Quando você cola um texto com uma imagem, o texto vai para a resposta. A imagem só é anexada se estiver na área de transferência como um arquivo. Um link para uma imagem, por si só, não anexa um arquivo.

Nas mensagens que você envia pelo WhatsApp, um tique cinza significa que a mensagem foi enviada, dois tiques cinza significam que foi entregue, e dois tiques destacados significam que foi lida. Se o status for desconhecido, só o horário aparece. Abrir o chat aqui não envia uma confirmação de leitura. Veja [WhatsApp](whatsapp.md#what-it-reads).

O [Signal](signal-chats.md) usa tiques dentro de círculos, que ficam preenchidos quando a mensagem é lida. O [Telegram](telegram-chats.md) usa um tique para indicar o envio e dois para indicar a leitura. O [LinkedIn](linkedin.md) mostra **Lida** abaixo da última mensagem que informa como lida. A prévia na Caixa de entrada mostra o mesmo indicador quando a mensagem mais recente tiver um.

## Reagir a uma mensagem

Passe o cursor sobre uma mensagem, mantenha-a pressionada no celular ou use Tab para chegar a **Reagir à mensagem** e pressione Enter. Escolha um emoji ou abra **Mais reações**. Pressione Escape para fechar o seletor usando o teclado.

Para remover sua reação, abra o mesmo seletor e escolha **Remover reação**, quando essa opção estiver disponível. O Gmail envia a reação como um e-mail, e não é possível removê-la depois que ela é entregue. Se o seletor não aparecer, a mensagem ou a conexão não permite enviar reações por aqui.

A reação aparece como um emoji pequeno no canto da mensagem correspondente, inclusive nas reações antigas do WhatsApp. Se essa mensagem ainda não estiver visível, a reação aparecerá quando você carregar mensagens anteriores.

## Informações da conversa e pessoas

Abra **Informações da conversa** pelo cabeçalho ou pelo menu **⋮**. Ali você vê quem participa da conversa e as tarefas, fotos, arquivos e links relacionados. Em uma tela larga o bastante, essa seção fica aberta à direita da conversa.

Nos e-mails do Salesflare, o cabeçalho da conversa e **Informações da conversa** mostram o mesmo cliente que aparece na Caixa de entrada. **Pessoas** lista os outros participantes, incluindo colegas da equipe, mas não inclui você nem a pessoa que já aparece no topo. Confira os destinatários na caixa de resposta para saber quem vai recebê-la.

Em outros e-mails com várias pessoas, o cabeçalho da conversa mostra os nomes dos participantes quando conhecidos e, nos outros casos, os endereços. **Informações da conversa** mostra o endereço de cada participante.

Selecione o nome ou a foto de uma pessoa em uma mensagem ou em **Informações da conversa** para ver o [perfil](people.md) ou os dados de contato. Volte para continuar de onde estava.
