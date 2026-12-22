---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber seu ok. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: f3b5cfc4d924279c
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, não importa quantas mensagens ele envolva.

Uma conversa que você já respondeu, um atendimento que sua equipe está resolvendo ou uma apresentação que ninguém pediu normalmente não aparece na sua lista.

## Onde ficam as tarefas

A página **Tarefas** organiza tudo assim:

- **Feito agora**: no topo, aparece uma última etapa que você confirmou, como o envio de um formulário ou a resolução de um problema enquanto você estava fora. Ela fica ali por até um dia, até você tocar em **Entendi**, e também aparece no seu celular.
- **Para você**: tudo que está esperando por você, começando pelo que vence até amanhã. Cada tarefa indica **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a ação), **Precisa de você** (primeiro, ela precisa de uma decisão ou resposta sua; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de uma reunião ou do resumo diário, uma indicação de que é só para ler, sem nenhuma ação (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas que não tiveram novidades por uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cuja próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [ficam para depois](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, começando pelas mais recentes, com o horário em que foram concluídas, como "Feito há 5 minutos". As tarefas que parecem concluídas aparecem como **Parece feito**.

Às vezes, uma tarefa preparada tem uma observação curta sobre uma escolha que sua Machine fez, como o motivo de ter escolhido outro horário. Toque na observação para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm observações. Ela usa fontes da própria área da tarefa e não inclui fontes mantidas em sigilo.

Depois que você envia algo, uma observação curta informa para onde a tarefa foi, como "Enviado. Movida para Feito." ou "Enviado. Movida para Mais tarde até seg.". Se sua resposta precisar de uma verificação, a tarefa mostra "Enviado. Verificando se foi concluído…" enquanto sua Machine lê a resposta.

Uma resposta que apenas promete concluir o trabalho, como "Vou enviar até terça", mantém a tarefa aberta. O aviso de envio explica o motivo. **Abrir** leva você à tarefa. A busca encontra tarefas pelo título ou pelo destinatário, inclusive em Mais tarde e Feito.

**Para você** coloca primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, em seguida os follow-ups de um quadro e, por fim, o restante. Dentro de cada grupo, as mais recentes aparecem primeiro. A tarefa mantém o lugar enquanto sua Machine a prepara e quando é concluída: só o indicador muda. Nos outros grupos abertos, as tarefas atrasadas ou que vencem até amanhã aparecem primeiro, seguidas pelas mais recentes. A barra lateral mantém a mesma ordem.

Logo depois do que vence em breve, aparecem as tarefas mais importantes. As que estão perdendo a relevância ficam por último. Sua Machine avalia isso com base no que já sabe: a importância, uma promessa que você fez, um prazo nesta semana, o quanto você conhece as pessoas e se esperar torna a tarefa mais difícil ou menos relevante. Não é preciso configurar nada e não há custo extra de IA.

Com os [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um indício de que o trabalho foi concluído. Enquanto a tarefa ainda estiver aberta, **Reabrir** coloca-a de volta na sua lista e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem indica que a tarefa foi concluída, ela é encerrada automaticamente depois de um dia, com **Desfazer**. Caso contrário, ela espera você usar **Marcar como feito**.

Se uma mensagem indicar que o trabalho foi concluído antes da primeira notificação agendada, a tarefa é encerrada com **Desfazer**, e a notificação é cancelada.

Uma tarefa que precisa apenas de uma resposta é encerrada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou no Slack. Só um emoji ou uma resposta dizendo que há um arquivo anexado quando não há nenhum não encerra a tarefa.

Quando a mensagem vem de um endereço que parece ser de alguém que você conhece, mas não é, como sam@acme-corp.example em vez de sam@acmecorp.example, a tarefa avisa claramente: "Esta pessoa não é Sam Lee." Ela mostra o endereço verdadeiro da pessoa, nunca o nome que ela usou. Sua Machine verifica a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda está esperando outra pessoa, como uma revisão ou uma resposta, mostra **Aguardando:** e a etapa pendente. Ela fica em **Aguardando outras pessoas** até chegar uma mensagem nova ou a hora da próxima verificação. Para esperar apenas a resposta da pessoa, peça no chat da tarefa para não receber lembretes.

Uma tarefa que está esperando uma data fica em **Volta mais tarde** e mostra quando volta. Se sua Machine prometeu verificar algo, ela faz a verificação nessa data e traz o que encontrou. Veja [Adiar](snooze.md).

O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio prazo se ele for mais tarde naquele dia, ou na manhã seguinte se o prazo já tiver passado. Ela informa quem ainda precisa responder, e o botão **Escreva uma mensagem de lembrete** prepara um rascunho curto para você revisar e enviar. O resumo anterior fica em **Detalhes**.

Abra a conversa pela linha da fonte da tarefa para escrever seu próprio lembrete. Depois do envio, a tarefa volta para **Aguardando outras pessoas** até a próxima verificação. Se você precisava responder, a tarefa pode passar para **Feito** quando a resposta resolver a questão. Uma resposta que apenas promete concluir o trabalho mantém a tarefa aberta.

Quando a tarefa depende de um resultado que outra pessoa precisa entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Depois, é encerrada automaticamente com o resultado e **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, a tarefa volta com **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, diga isso no chat.

Antes de encerrar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa quando tudo corresponde e informa o que verificou. Se algo estiver diferente, se a pessoa tiver ignorado sua aprovação ou se a sua parte de uma troca ainda estiver pendente, a tarefa volta e explica o motivo.

Quando a resposta já aparece em outra tarefa, como uma resposta que você estava esperando, a tarefa pendente é encerrada e aponta para a outra, com **Desfazer**, para que uma resposta corresponda a uma única tarefa.

Quando o resultado deve aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai incluir seu nome, sua Machine lê essa página na hora de cobrar a pessoa. Se a informação estiver lá e ainda não estivesse quando a tarefa começou a esperar, ela faz a mesma verificação antes de encerrar a tarefa. Sua Machine só lê a página, como qualquer visitante, e nunca envia nada.

Se a informação não aparecer na página e o prazo ainda não tiver chegado, sua Machine lê a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas novas apareçam primeiro depois de alguns dias fora. Não há novidades quando a tarefa não recebe mensagens novas nem sofre alterações suas, como uma mensagem no chat, uma edição ou um adiamento. Só olhar a tarefa não conta.

Tarefas urgentes, que vencem em breve ou com um envio em andamento continuam em Para você. O mesmo vale para as importantes, as que pioram com a espera, as que você prometeu concluir e as que ajudam em um objetivo, a menos que estejam perdendo a relevância. **Descartar tudo** marca todas as tarefas em Mais antigos como não necessárias após uma confirmação, assim como **Não precisa** faz com uma tarefa de cada vez, com **Desfazer**. Se uma tarefa tiver novidades, ela volta para Para você.

Uma tarefa sem atividade por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com **Desfazer**. **Manter** mantém a tarefa e ela não pergunta de novo. Se você não responder por mais uma semana, ela vai para Volta mais tarde, e deixa de ser contabilizada no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem tarefas abertas pode ganhar uma tarefa com uma próxima etapa específica, no máximo três vezes por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e deixa a lista vazia. Enquanto verifica algo, ela desperta e avisa. Se uma verificação falhar ou estiver atrasada, ela informa isso e mostra **Verificar agora**.

**Todos**, **Trabalho** e **Pessoal**, no topo da barra lateral, mostram todas as tarefas ou apenas um tipo. Seu celular e computador mantêm a mesma seleção. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta à lista completa. Um aviso sobre a sua própria Machine, como uma parte que fica reiniciando, não é Trabalho nem Pessoal e aparece apenas em Todos.

A linha no topo da lista também permite mudar direto para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do último resumo da manhã ou do fim do dia e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo novamente e use **Copiar** para colar onde quiser. Depois de abrir o resumo ou tocar no **×**, ele continua aparecendo em todos os seus dispositivos até o próximo resumo.

Quando mais de três itens extras aparecem ali ao mesmo tempo, como o resumo, etapas de configuração, uma conquista, uma oferta ou Feito agora, eles são agrupados em uma linha com os nomes, começando pelo que mais precisa de você. Toque em um nome para abrir o item ou em **Todos** e no número ao lado para abrir todos, inclusive os que não couberam na linha. Três itens ou menos aparecem normalmente. Um limite de uso, **Precisa de você** e outros avisos nunca são agrupados.

Se não houver um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que continua aberto, em Trabalho e Pessoal, ou apenas na área selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. Em **Detalhes**, **Projeto** permite alterar o projeto ou removê-lo. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

Em **Detalhes**, **Área** move uma tarefa para a outra área. O que ela pode ler e enviar também muda. **Desfazer**, na mensagem, move a tarefa de volta.

Quando uma tarefa precisa da outra área para continuar e todas as mensagens de origem estão lá, ela é movida para essa área e continua automaticamente. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar no botão. Uma tarefa que você criou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine descobre onde ela se encaixa. Até lá, ela não aparece como Trabalho nem Pessoal e permanece privada.

Uma tarefa sempre pode ler as mensagens de origem. Quando precisa de outras mensagens da outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. Mensagens de outra empresa sua vão para as tarefas dessa empresa. Uma tarefa sobre sua vida pessoal, como uma mensagem da família no seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega a uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) sobre trabalho, é Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área sempre fica onde você a deixou. Trabalho ou Pessoal determina onde a tarefa aparece e com quem é compartilhada, nunca de onde ela responde: a resposta sempre vai para a conversa de origem, mesmo depois de uma mudança de área, a menos que você escolha outra opção.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho em que o e-mail chegou e nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Quando há duas ou mais tarefas esperando, **Percorrer**, no cabeçalho de Para você, mostra uma de cada vez, na ordem da lista, com cada rascunho completo e as opções **Enviar**, **Fazer**, **Pedir mudanças**, **Feito**, **Adiar**, **Não precisa** e **Pular**. No celular, **Adiar** e **Não precisa** ficam em **⋯**.

**Feito** e **Não precisa** encerram a tarefa e avançam para a próxima, com Desfazer. No computador, `O` inicia o processo, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como concluída, `S` adia, `N` marca a tarefa como não necessária, `→` pula, `←` volta para uma tarefa pulada, `Z` desfaz e Esc encerra o processo. Cada botão mostra sua tecla de atalho. O botão informa quanto tempo as tarefas levam no seu ritmo, como "2 min". Nada é enviado sem sua aprovação.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. A tarefa mostra **Reescrevendo…** e o que você escreveu. Pressione Enter para continuar enquanto o texto é reescrito. Quando o novo rascunho fica pronto, ele volta no fim da sequência, marcado como **Novo rascunho**.

Se houver uma sugestão de edição abaixo da caixa, toque nela para pedir essa alteração na hora.

Uma tarefa que faz uma pergunta para você também aparece na sequência: **Responder** permite enviar sua resposta. Tarefas que ainda estão sendo preparadas entram quando ficam prontas. No final, aparece a quantidade de tarefas enviadas ou encerradas e das que ainda estão sendo preparadas.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica as mensagens recebidas quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está aguardando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, dentro de uma hora.

À noite, entre 00:00 e 06:30, as verificações ficam pausadas. As mensagens novas continuam sendo lidas e armazenadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, as verificações mostram "Pausadas durante a noite, atualizam às 06:30". Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa à noite, as verificações voltam a acontecer normalmente até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação na hora.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas abertas, toque na linha da sua Machine para ver **Detalhes**, que abre Verificações em Conexões. Se houver tarefas abertas, toque em **Verificado às 10:03** no topo: o app mostra o que foi lido na última verificação e o resultado, com **Verificar agora**.

Esse espaço também informa quando uma verificação está em andamento, falhou ou atrasou. Toque nele novamente para fechar os detalhes, mesmo durante uma verificação. Você também pode perguntar no chat.

LinkedIn, X e Salesflare mantêm o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que foi encontrado em todas as fontes consultadas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". Ela se refere apenas àquela verificação: as tarefas que já estavam na lista continuam como estavam. Quando uma tarefa nova precisa esperar o momento certo, como o resumo da manhã, a linha informa até quando: "1 tarefa aguardando até amanhã às 08:30".

Toque na linha para ver cada conversa por e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras, e a nova tarefa ou o motivo para não criar uma, como "Só estava em cópia, um colega está respondendo" ou "A reunião já está marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação encontrou apenas um motivo vago. Toque em uma conversa para ler a mensagem e o contexto ao redor.

As 10 primeiras aparecem na tela. Toque abaixo delas para ver o restante. Um número depois do nome, como (3), indica quantas mensagens novas há naquele chat. Uma notificação do Android sobre uma mensagem que já está na lista aparece apenas uma vez. A linha fica visível por 12 horas após a verificação.

A contagem inclui apenas e-mails enviados para você. Suas respostas são lidas para entender o contexto e as promessas, mas não contam como e-mails novos. Os e-mails que The Machine envia para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem aparecem na lista. E-mails sobre cobrança, período de avaliação ou convites são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra o destino da mensagem de chat. No caso de um grupo, isso aparece primeiro, com o nome e o tamanho do grupo, como "Grupo do WhatsApp · Equipe · 5 pessoas". Em uma conversa de thread no Slack, o canal aparece abaixo de **Onde**. Em um chat privado, aparece a pessoa.

Quando uma tarefa está vinculada a uma conversa por e-mail na [Caixa de entrada](inbox.md), marcar como concluída a última tarefa aberta também marca a conversa como concluída. Reabrir a tarefa faz a conversa voltar. Um chat continua na Caixa de entrada até você marcá-lo como concluído. Adiar uma tarefa nunca adia a conversa.

**Pedir mudanças** permite dizer o que mudar: como fazer ou, quando um rascunho já estiver pronto, o que alterar nele. Se você deixar o texto pela metade, ele estará lá quando voltar. **Cancelar** descarta o texto.

Depois de **Salvar alterações**, a tarefa continua no mesmo lugar e o rascunho atual permanece visível, esmaecido e aberto como você deixou. A caixa se fecha, e o que você pediu aparece abaixo de **Fazendo sua alteração…** (**Trabalhando nisso…** para uma mensagem do chat da tarefa, que também pode ser uma pergunta). **Enviar** volta a aparecer com o novo rascunho, que substitui o anterior. Se a alteração falhar, o rascunho anterior permanece, com uma explicação curta.

Um rascunho preparado pode mostrar **Outra abordagem** logo abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Veja [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como feito** significa que a tarefa foi resolvida. No computador, essa opção aparece junto com os outros botões quando todos cabem em uma linha. No celular, aparece na tela para uma tarefa pronta sem rascunho ou que faz uma pergunta. Nos outros casos, fica no topo de **…**. A tarefa sai da lista na hora, com **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste-a para fora com o mouse para fechá-la antes. A alteração permanece.

Você resolveu por outro lugar, como respondendo no Gmail ou no Slack ou participando de uma reunião? Por um dia depois de **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seus e-mails ou mensagens de chat para as pessoas envolvidas ou uma reunião da qual você participou com elas, nas contas da área de Trabalho ou Pessoal da tarefa. Essa informação não aparece na tarefa. Ela faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove a associação.

Para concluir a tarefa de outra forma, diga como no **Chat** dela. A resposta informa apenas o que mudou, como o adiamento e até quando. Se algo não puder ser alterado, como o prazo, sua Machine avisa.

Em **…**:

- **Passar…**: atribua a tarefa a alguém da equipe, a [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta com uma frequência definida](recurring.md).
- **Cuidar disso**: delegue o resultado inteiro, não apenas esta etapa. A opção abre sobre a tarefa. Descreva como será o resultado, quanto tempo pode levar e quais são seus limites. Sua Machine faz o planejamento, prepara tarefas e acompanha o trabalho até a conclusão ou até você interrompê-lo. Você ainda aprova cada envio. Veja [Objetivos](dashboard.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir no chat, por exemplo: "Renomeie para…". O título que você escolher permanece.

**Reabrir** traz de volta uma tarefa encerrada. Ela também volta automaticamente quando acontece algo novo, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa informa quando voltou e aparece como nova na lista. A conversa continua de onde parou, mesmo depois de semanas.

Uma conta que você precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento fornecidos na conta. Contas pagas automaticamente, como débito automático ou cobrança em um cartão cadastrado, não viram tarefas. Quando um e-mail posterior confirmar o pagamento, como uma mensagem do remetente dizendo que recebeu o valor, a tarefa será encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só faz sentido até um horário específico, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não é mais necessário". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou de um repasse aparecer como pronto, sua Machine verifica as conversas recentes com as pessoas envolvidas, inclusive conversas em grupo, e espera o Slack terminar de lê-las. Se uma mensagem posterior indicar que a tarefa já foi concluída, por exemplo, porque alguém pediu algo e recebeu uma resposta positiva, ela é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** pausa o envio e mostra: "Não enviado: chegou uma mensagem nova na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Uma resposta enviada por **Ler** conta para a mesma tarefa. Toque em **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa que mudou de local ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda é necessária acompanha os novos planos. Uma tarefa sem etapas pendentes vai para **Feito / descartado** como "Não precisa". O chat informa "Atualização:" e explica o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta apresenta as principais ações: **Pedir mudanças** e **Não precisa**, e lembra que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez depois que você usa o botão correspondente ou toca em ×.

No seu primeiro dia, uma mensagem no topo de Tarefas dá as boas-vindas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa o status, o prazo, a frequência, quem está envolvido, a organização quando a tarefa é sobre ela (não apenas porque alguém trabalha lá), o projeto, Pessoal quando você está vendo todas as tarefas e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

O fato de você ter criado a tarefa, a área dela e a frequência completa aparecem em **Detalhes**. Enquanto The Machine ainda está trabalhando, como em "Preparando…" ou "Escrevendo 3 follow-ups…", um pequeno ponto ao lado das palavras pulsa devagar. Se o seu dispositivo estiver configurado para reduzir movimento, o ponto fica parado.

Um resumo ou rascunho mais longo mostra as primeiras linhas e termina com "…". **Mostrar mais** abre o restante.

O nome de uma pessoa e o de uma organização aparecem com uma foto ou logotipo quando o Graph tem um. Caso contrário, aparecem as iniciais. Se o logotipo não ficar legível nesse tamanho, como uma imagem branca em fundo transparente ou uma marca muito larga, também aparecem as iniciais.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail; nenhum contato desde então". Ela aparece quando a última conversa com a pessoa já faz tempo ou está sem resposta, e informa os canais que não estão conectados, como o WhatsApp. Sua Machine diz o que não sabe em vez de tentar adivinhar.

Quando a linha menciona um canal que não está conectado, toque em Conectar ao lado dele para abrir essa conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título, e mostra abaixo como terminou, por exemplo: "Feito: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta identifica a mensagem de origem, com o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder como chat, com o campo de texto, ou um e-mail como conversa, com **Responder** abaixo. O rascunho mostra o logotipo do destino para você saber de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho usa a contribuição de alguém em outro lugar, como a sugestão de um colega no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. A linha desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa, começando pelas mensagens mais antigas: as mensagens anteriores àquela a que a tarefa se refere e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa aparecem marcadas como "Esta tarefa" e abertas na conversa, tanto no chat quanto na conversa por e-mail. **Mostrar mensagens anteriores**, ou rolar para cima, carrega mensagens mais antigas. Um e-mail mostra o restante da conversa recolhido acima e abaixo dele. **Voltar para a tarefa**, identificado por uma seta para trás no menu **⋮**, fecha a conversa e mostra a tarefa.

Em uma conversa por e-mail ou WhatsApp, use o clipe de papel, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na sua Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a mesma mensagem. Use o botão Voltar do navegador para retornar à tarefa.

Em um e-mail de texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque no botão para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e percorra um e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber sobre títulos de conversa longos, nomes de remetentes e tabelas largas.

Uma mensagem também abre da mesma forma pela busca, pelo Graph, pelas respostas do Ask ou pela última verificação, marcada como "Esta mensagem" (ou "Mensagens novas").

**Abrir no Gmail**, no menu **⋮**, no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, abre no app Gmail, se você tiver o app instalado.

Em **Detalhes**, um e-mail mostra apenas as informações que não aparecem no cabeçalho, como endereços completos em Cc, Cco ou um endereço de resposta diferente. Se não houver outras informações, essa seção não aparece.

Uma resposta em uma thread do Slack também mostra o que foi dito antes de a conversa começar. **Abrir no Slack** ou o app de origem da mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área (toque em um deles para alterar), a frequência, quando a tarefa chegou, quem a adicionou, sua última observação e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída permanece resumida. A mensagem de origem fica em **Detalhes**.

Os valores exibidos em caixas de código têm um botão **Copiar**. Se a tarefa estiver recolhida, toque em **Mostrar mais** primeiro. Copiar coloca apenas o valor na área de transferência, incluindo as quebras de linha.

Uma tarefa que mostra "Aguardando" inclui um link para sua última mensagem à pessoa, aquela cuja resposta você está esperando: "E-mail para Pat · ter".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer assunto. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, a tarefa vai para a área adequada, de acordo com as pessoas envolvidas e o assunto. Ela também encontra o e-mail relacionado ao follow-up, mesmo que seja antigo.

Se você fechar o formulário antes de criar a tarefa, o texto e as opções estarão lá quando voltar. Os arquivos não são mantidos. **Descartar** no formulário remove a tarefa.

- **Prazo**: digite uma data ou horário, como "amanhã", "próxima sex", "3 nov", "14h" ou "daqui a 2 horas", também no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta com uma frequência definida. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada, como um e-mail, mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que The Machine tenha. Pesquise pelo texto ou pelo remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o formulário. No celular, use a câmera ao lado para tirar uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam na tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche as informações da tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para vê-la em tamanho real.
