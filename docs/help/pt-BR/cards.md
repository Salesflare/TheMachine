---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber sua aprovação. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 36b1e29d5b3c28a5
---
Sua Machine lê tudo o que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

Uma conversa que você já respondeu, um atendimento que sua equipe está cuidando ou uma proposta que ninguém pediu geralmente não aparece na sua lista.

## Onde ficam as tarefas

A página **Tarefas** organiza tudo assim:

- **Feito agora**: no topo, mostra uma última etapa que você confirmou, como um formulário ou problema, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia. Seu celular também avisa você.
- **Para você**: tudo o que está esperando por você, começando pelo que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a etapa), **Precisa de você** (ela precisa primeiro de uma decisão ou resposta sua; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de uma preparação para reunião ou do resumo diário, uma linha indicando que é só para ler, sem nenhuma ação (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas sem novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cuja próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta a **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário em que foram concluídas, como "Feito há 5 minutos". Tarefas que parecem já concluídas são marcadas como **Parece feito**.

Às vezes, uma tarefa preparada inclui uma observação curta sobre uma decisão da sua Machine, como o motivo de ter escolhido outro horário. Toque na observação para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm observação. Ela usa fontes da própria área da tarefa e deixa de fora as fontes mantidas como privadas.

Depois que você envia, uma observação curta informa para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Se sua resposta precisar ser verificada, a tarefa mostra "Enviado. Verificando se foi concluído…" enquanto sua Machine a lê.

Uma resposta que apenas promete fazer o trabalho, como "Envio até terça-feira", mantém a tarefa aberta. O aviso de envio explica o motivo. **Abrir** leva você à tarefa. A pesquisa encontra tarefas pelo título ou pelo destinatário, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas da sua Fleet, os follow-ups de um quadro e, por fim, o restante. Dentro de cada grupo, as mais recentes aparecem primeiro. Uma tarefa continua no mesmo lugar enquanto sua Machine a prepara e depois que é concluída. Só o marcador muda. Nos outros grupos abertos, as tarefas atrasadas ou que vencem até amanhã aparecem primeiro, seguidas pelas mais recentes. A barra lateral mantém a mesma ordem.

Logo depois do que vence em breve, aparecem as tarefas mais importantes. As que estão perdendo a relevância ficam no fim. Sua Machine avalia isso com base no que já sabe: o quanto algo importa, uma promessa que você fez, um prazo nesta semana, sua proximidade com as pessoas e se esperar torna a situação pior ou menos relevante. Não é preciso configurar nada e não há custo extra de IA.

Com [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um sinal de que o trabalho foi concluído. Enquanto a tarefa ainda estiver aberta, **Reabrir** a coloca de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que a tarefa foi concluída, ela é fechada automaticamente depois de um dia, com **Desfazer**. Caso contrário, fica aguardando você **Marcar como concluída**.

Se uma mensagem mostrar que o trabalho foi feito antes do primeiro aviso programado, a tarefa é fechada com **Desfazer** e o aviso é cancelado.

Uma tarefa que só precisa de uma resposta é fechada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou no Slack. Só um emoji ou uma resposta dizendo que um arquivo está anexado quando não está não fecha a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example no lugar de sam@acmecorp.example, a tarefa deixa isso claro: "Esta não é Sam Lee." A pessoa aparece pelo próprio endereço, nunca pelo nome que usou. Sua Machine verifica a mensagem com a pessoa no endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou resposta, mostra a etapa com **Aguardando:**. Ela fica em **Aguardando outras pessoas** até uma nova mensagem ou o próximo horário de acompanhamento trazê-la de volta. Para aguardar só a resposta da pessoa, peça no chat da tarefa para não receber lembretes.

Uma tarefa que aguarda uma data fica em **Volta mais tarde** e mostra quando retorna. Se sua Machine prometeu fazer uma verificação, ela faz isso nessa data e traz o resultado. Veja [Adiar](snooze.md).

O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio prazo se ele for mais tarde no mesmo dia, ou na manhã seguinte se já tiver passado. Ela informa de quem ainda está aguardando uma resposta e mostra o botão **Escreva uma mensagem de lembrete**, que cria uma mensagem curta para você conferir e enviar. O resumo anterior fica em **Detalhes**.

Abra a conversa pela linha da fonte da tarefa para escrever seu próprio lembrete. Depois que ele for enviado, a tarefa volta para **Aguardando outras pessoas** até a próxima verificação. Se a resposta era sua responsabilidade, a tarefa pode ir para **Feito** quando a resposta resolver o assunto. Uma resposta que apenas promete fazer o trabalho mantém a tarefa aberta.

Quando uma tarefa depende de um resultado entregue por outra pessoa, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar sua parte não fecha a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem indicar que o resultado chegou. Então é fechada automaticamente, com o resultado e **Desfazer**. Se nada chegar até o momento de cobrar, ela volta com **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, diga isso no chat.

Antes de fechar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só fecha quando tudo corresponde e informa o que verificou. Se houver alguma diferença, se a outra pessoa tiver ignorado sua aprovação ou se sua parte da troca ainda estiver em aberto, a tarefa volta e explica o motivo.

Quando a resposta da outra pessoa já estiver em outra tarefa, como uma resposta para ela, a tarefa que aguardava é fechada e aponta para a outra, com **Desfazer**, para que uma resposta corresponda a uma tarefa.

Quando o resultado aparecer em uma página pública na internet mencionada nas mensagens, como um artigo que vai listar você, sua Machine lê essa página quando chega a hora de cobrar. Se a página mostrar o resultado e não mostrava quando a tarefa começou a aguardar, ela é verificada da mesma forma antes de ser fechada. Sua Machine só lê a página, como qualquer visitante, e nunca envia nada.

Se a página não mostrar o resultado e o prazo ainda não tiver chegado, sua Machine lê a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas recentes apareçam primeiro quando você voltar depois de alguns dias. Não há novidades quando não chega uma mensagem nova e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só visualizar não conta.

Tarefas urgentes, que vencem em breve ou com um envio a caminho continuam em Para você. O mesmo vale para as importantes, as que pioram com a espera, as que envolvem uma promessa sua e as que ajudam um objetivo, a menos que estejam perdendo a relevância. **Descartar tudo** marca todas as tarefas de Mais antigos como desnecessárias após uma confirmação, assim como **Não precisa** faz uma por vez, com **Desfazer**. Qualquer novidade em uma delas a traz de volta para Para você.

Uma tarefa sem nenhuma atividade por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** fecha a tarefa, com **Desfazer**. **Manter** mantém a tarefa, e ela nunca mais pergunta. Se não houver resposta por mais uma semana, a tarefa é recolhida em Volta mais tarde, e deixa de ser contada no ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma nova mensagem faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem nada em aberto pode gerar uma tarefa com uma próxima etapa específica, até três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa com a lista vazia. Enquanto verifica, ela acorda e avisa. Se uma verificação falhar ou atrasar, a linha informa isso, com **Verificar agora** logo abaixo.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou apenas um tipo. Seu celular e computador mostram a mesma opção. Quando Trabalho ou Pessoal estiver selecionado, **Mostrar todas** volta para a lista completa. Um aviso sobre sua própria Machine, como uma peça que fica reiniciando, não é de Trabalho nem Pessoal e aparece apenas em Todos.

A linha no topo da lista também leva direto à outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o último resumo da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo novamente, com **Copiar** para colá-lo onde quiser. Depois que você abre o resumo ou toca no **×**, ele continua nos seus dispositivos até o próximo resumo.

Quando mais de três itens extras aparecem ali, como o resumo, as etapas de configuração, um marco, uma oferta ou Feito agora, eles são agrupados em uma linha com seus nomes, começando pelo que mais precisa de você. Toque em um nome para abrir o item, ou em **Todos** com o número para abrir todos, inclusive os que não couberam na lista. Três itens ou menos aparecem normalmente. Um limite de uso, **Precisa de você** e outros avisos nunca são agrupados.

Se não houver um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que ainda está em aberto, em Trabalho e Pessoal ou apenas na área selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite alterá-lo ou removê-lo. Veja [Tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para sua outra área. O que ela pode ler e enviar também muda com ela. **Desfazer**, na mensagem, leva a tarefa de volta.

Quando uma tarefa precisa estar na sua outra área para continuar e todas as mensagens de origem já estão lá, ela é movida automaticamente e continua. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar no botão. Uma tarefa que você criou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine identifica a área correta. Até lá, ela não aparece como Trabalho nem Pessoal e permanece privada.

Uma tarefa sempre pode ler as mensagens de que veio. Quando precisa de outras mensagens da sua outra área, pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. Mensagens de outra empresa sua vão para as tarefas dessa empresa, e uma tarefa sobre sua vida pessoal, como uma mensagem da família enviada ao seu endereço de trabalho, começa como Pessoal.

Um assunto de trabalho que chega a uma conta pessoal, como um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) relacionada ao trabalho, começa como Trabalho.

Uma tarefa que você moveu ou definiu por conta própria sempre fica onde você a colocou. Trabalho ou Pessoal determina onde a tarefa aparece e com quem é compartilhada, nunca o destino da resposta: ela sempre vai para a conversa de origem, mesmo depois de uma mudança de área, a menos que você escolha outra opção.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho para o qual o e-mail foi enviado e nunca aparece em uma Fleet de Trabalho ou no Graph da equipe.

Quando há duas ou mais tarefas aguardando, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista. Cada tarefa mostra o rascunho completo, com **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar**, **Não precisa** e **Pular**. No celular, Adiar e Não precisa ficam em **⋯**.

Feito e Não precisa fecham a tarefa e avançam para a próxima, com Desfazer. No computador, `O` inicia o processo, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como concluída, `S` adia, `N` marca como desnecessária, `→` pula, `←` volta para uma tarefa pulada, `Z` desfaz e Esc interrompe. Cada botão mostra a tecla correspondente. O botão informa quanto tempo as tarefas levarão no seu ritmo, como "2 min". Nada é enviado sem sua aprovação.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. Ela mostra **Reescrevendo…** com suas palavras, e Enter avança enquanto o texto é reescrito. Quando o novo rascunho fica pronto, ele aparece no fim da sequência, com a marcação **Novo rascunho**.

Se houver uma sugestão de edição abaixo da caixa, toque nela para pedir essa mudança na hora.

Uma tarefa que faz uma pergunta também entra na sequência: **Responder** permite enviar sua resposta. Tarefas ainda em preparação entram assim que ficam prontas. No fim, a sequência contabiliza o que foi enviado ou fechado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Novas mensagens do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica as mensagens recebidas quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está aguardando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, da 00:00 até as 06:30, as verificações são pausadas: as novas mensagens continuam sendo lidas e armazenadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, as verificações mostram "Pausadas durante a noite, serão atualizadas às 06:30". Se você clicar, digitar ou rolar o app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre faz uma verificação na hora.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas abertas, toque na linha da sua Machine para ver o status, com **Detalhes**, que abre Verificações em Conexões. Se houver tarefas abertas, toque em **Verificado às 10:03** no topo: a tela mostra o que foi lido na última verificação e o resultado, com **Verificar agora**.

Esse espaço também informa quando uma verificação está acontecendo, falhou ou atrasou. Toque nele novamente para fechar os detalhes, mesmo enquanto uma verificação estiver em andamento. Você também pode perguntar no chat.

LinkedIn, X e Salesflare mantêm seu próprio ritmo.

## Última verificação

Depois de uma verificação que leu novas mensagens, uma linha acima das tarefas mostra o que foi encontrado em todas as fontes lidas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 novas tarefas". Ela se refere apenas àquela verificação: as tarefas que já estavam na lista continuam como estão. Quando uma nova tarefa precisa esperar um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa adiada até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras, e a tarefa nova ou o motivo de não precisar de uma, como "Você estava só em Cc, um colega está respondendo" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação retornou apenas uma resposta vaga. Toque em uma conversa para ler a mensagem e o contexto.

As 10 primeiras aparecem, e um toque abaixo delas mostra as demais. Um número depois de um nome, como (3), indica quantas mensagens novas aquele chat tem. Uma notificação do Android sobre uma mensagem que já aparece na lista só é mostrada uma vez. A linha fica visível por 12 horas depois da verificação.

Ela contabiliza apenas os e-mails enviados para você. Suas respostas são lidas para entender o contexto e as promessas, mas não contam como novos e-mails. Os e-mails que sua Machine envia para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra para onde vai uma mensagem de chat. Se for um grupo, isso aparece primeiro, com o nome e o número de pessoas, como "Grupo do WhatsApp · Equipe · 5 pessoas". Uma conversa do Slack em um canal mostra o canal abaixo de **Onde**. Um chat privado mostra a pessoa.

Quando uma tarefa está ligada a uma conversa de e-mail na [Caixa de entrada](inbox.md), marcar como concluída a última tarefa aberta também marca a conversa como concluída. Reabrir a tarefa traz a conversa de volta. Um chat continua na Caixa de entrada até você marcá-lo como concluído. Adiar uma tarefa nunca adia a conversa.

**Pedir mudanças** permite explicar o que alterar: como fazer ou, quando o rascunho estiver pronto, o que mudar nele. Se você deixar o texto pela metade, ele estará lá quando voltar. **Cancelar** descarta o texto.

Depois de **Salvar alterações**, a tarefa continua no mesmo lugar e mantém o rascunho atual visível, esmaecido e aberto como você deixou. A caixa fecha, e o que você pediu aparece abaixo de **Fazendo sua alteração…** (**Trabalhando nisso…** para uma mensagem do chat da tarefa, que também pode ser uma pergunta). **Enviar** volta a aparecer com o novo rascunho no lugar do anterior. Se a alteração falhar, o rascunho anterior permanece com uma breve explicação.

Um rascunho preparado pode mostrar **Outra abordagem** logo abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Veja [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como concluída** significa que a tarefa foi resolvida. No computador, aparece junto dos outros botões quando eles cabem em uma linha. No celular, fica visível em uma tarefa pronta sem rascunho ou em uma tarefa que faz uma pergunta. Caso contrário, fica no topo de **…**. A tarefa sai da lista imediatamente, com **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste-a para fora com o mouse para fechá-la antes. A mudança permanece.

Você resolveu a tarefa em outro lugar, como respondendo no Gmail ou Slack ou participando de uma reunião? Durante um dia depois de **Marcar como concluída**, sua Machine associa à tarefa o que você fez em outro lugar: seu e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas da qual você participou, nas contas da área de Trabalho ou Pessoal da tarefa. Isso não aparece na tarefa. Faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa associação.

Para concluí-la de outra forma, diga isso no **Chat** da tarefa. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não foi possível alterar algo, como a data de vencimento, ela avisa.

Em **…**:

- **Passar…**: passe a tarefa para um colega, [Claude Code ou Codex](hand-to-agent.md), ou [peça para alguém revisar](ask-to-review.md).
- **Repetir…**: a tarefa [volta com uma frequência definida](recurring.md).
- **Cuidar disso**: passe adiante o resultado completo, não apenas esta etapa. A opção abre sobre a tarefa. Diga como é o sucesso, quanto tempo deve levar e quais são seus limites. Sua Machine planeja, prepara tarefas e faz follow-up até atingir o objetivo ou você interromper. Você ainda aprova cada envio. Veja [Objetivos](dashboard.md).
- **Não precisa**: a tarefa desaparece. Você pode escolher um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir no chat, por exemplo: "Renomeie para…". O título escolhido permanece.

**Reabrir** traz de volta uma tarefa fechada. Ela também volta automaticamente quando acontece algo novo, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece na lista como nova. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você precisa pagar por conta própria, em qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior mostra que ela foi paga, como uma confirmação de recebimento do pagamento, a tarefa é fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só é importante até determinado horário, como uma confirmação antes de uma reunião, é fechada automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não precisa mais". **Desfazer** traz a tarefa de volta por um dia.

Antes que uma mensagem ou tarefa passada para outra pessoa apareça como pronta, sua Machine verifica as conversas recentes com as pessoas envolvidas, inclusive conversas em grupo, e pede ao Slack para lê-las. Quando uma mensagem posterior mostra que uma tarefa já foi concluída, como alguém ter recebido uma solicitação e respondido que sim, ela é fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Depois de **Fazer**, o rascunho aparece imediatamente, com "Ainda verificando o Slack" até a verificação terminar. Você já pode enviar. Se algo no Slack mudar o rascunho, ele será atualizado, a menos que você tenha editado, aberto para enviar ou enviado o texto. Se a tarefa já tiver sido concluída, ela não será fechada: aparecerá como **Parece feito**, com o motivo, para você decidir. Um rascunho preparado com antecedência aguarda a verificação do Slack.

Se outra pessoa escreveu na mesma conversa depois que seu rascunho foi criado, **Enviar** pausa o envio e mostra: "Não enviado: nova mensagem na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Uma resposta enviada por **Ler** conta para a mesma tarefa. Pressione **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa transferida para outro local ou uma reserva cancelada, The Machine atualiza as tarefas por conta própria. Uma tarefa que ainda importa acompanha o novo plano. Uma que não exige mais nenhuma ação vai para **Feito / descartado** como "Não precisa", e o chat informa "Atualizado:" e o motivo. **Desfazer** traz a tarefa de volta por um dia.

Nas suas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**, além de avisar que nada é enviado até você pressionar **Enviar**. A dica desaparece de vez quando você usa o botão ou pressiona ×.

No seu primeiro dia, o topo de Tarefas dá as boas-vindas e diz quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro para estar pronta quando você chegar.

Toda tarefa começa com o título. A linha abaixo informa o status, quando vence, se e como se repete, de quem trata, a organização quando o assunto envolve uma (nunca apenas porque alguém trabalha nela), o projeto, Pessoal quando você vê todas as tarefas e quando ela chegou. Toque em um nome para abrir a página da pessoa no Graph.

As informações de que você criou a tarefa, sua área e toda a frequência de repetição ficam em **Detalhes**. Enquanto The Machine estiver trabalhando, como em "Preparando…" ou "Escrevendo 3 follow-ups…", um pequeno ponto ao lado das palavras pulsa suavemente. Ele fica parado se seu dispositivo estiver configurado para reduzir animações.

Um resumo ou rascunho mais longo mostra as primeiras linhas e termina com "…". **Mostrar mais** abre o restante.

O nome e a organização mostram a foto ou o logotipo quando o Graph tem um. Caso contrário, mostram as iniciais. Um logotipo que não fique legível em tamanho pequeno, como um texto branco em fundo transparente ou uma marca muito larga, também aparece como inicial.

A pessoa associada a uma tarefa é aquela de quem ela trata: quem escreveu a mensagem de origem, o convidado da reunião ou alguém mencionado no título ou no texto. Uma chamada que só informa um horário nunca associa o convidado à tarefa. Se sua Machine não souber quem é a pessoa, mostra o nome do chat ou não mostra ninguém.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato por e-mail há 12 dias; nada desde então." Ela aparece quando a última conversa com a pessoa é antiga ou ainda não teve resposta, e menciona os canais que não estão conectados, como o WhatsApp. Sua Machine diz o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, **Conectar**, ao lado dele, abre essa conexão.

O título informa o que precisa ser feito e só muda quando a tarefa muda. Uma tarefa concluída mantém o título e mostra abaixo como terminou, como "Concluído: Sam assinou na terça-feira".

Uma linha discreta acima do rascunho identifica a mensagem de origem, com o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat pode ser respondido como conversa, pela caixa de texto, e um e-mail aparece como conversa, com **Responder** abaixo. O rascunho mostra o logotipo do destino para você ver de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho leva em conta a contribuição de alguém em outro lugar, como uma sugestão de um colega no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma única conversa, da mais antiga para a mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens ficam à direita, como no app.

As mensagens da tarefa são marcadas como "Esta tarefa" e aparecem abertas na conversa e no e-mail. **Mostrar mensagens anteriores** ou rolar para cima adiciona mensagens mais antigas. Em um e-mail, o restante da conversa aparece recolhido acima e abaixo. **Voltar para a tarefa**, identificado por uma seta para trás no menu **⋮**, fecha a conversa e mostra a tarefa.

Em uma conversa de e-mail ou WhatsApp, use o clipe, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a mensagem correspondente. Use o botão Voltar do navegador para retornar à tarefa.

Em um e-mail de texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque para ver essas mensagens. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e role um e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos de conversas longos, nomes de remetentes e tabelas largas.

Uma mensagem também pode ser aberta da mesma forma pela pesquisa, pelo Graph, pelas respostas do Ask ou pela última verificação. Ela aparece marcada como "Esta mensagem" ou "Novas mensagens".

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail para a qual ele foi enviado. No Android, ele abre no app do Gmail, se você tiver o app instalado.

**Detalhes** de um e-mail mostram apenas o que não aparece no cabeçalho, como endereços completos em Cc, Cco ou um endereço diferente para respostas. Se não houver nada para acrescentar, a seção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes de a conversa começar. **Abrir no Slack** ou o app da própria mensagem fica no menu **⋮**.

**Detalhes** mostram o nome, o projeto e a área (toque em um deles para alterar), a frequência de repetição, quando a tarefa chegou, quem a criou, sua última observação e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída fica resumida; a mensagem de origem aparece em **Detalhes**.

Os valores exibidos em caixas de código próprias têm um botão **Copiar**. Se a tarefa estiver recolhida, toque primeiro em **Mostrar mais**. Copiar coloca só o valor na área de transferência, incluindo as quebras de linha.

Uma tarefa "Aguardando" inclui um link para sua última mensagem enviada à pessoa, aquela cuja resposta você está esperando: "E-mail para Pat · ter".

## Criar uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar a tarefa não envia nada. Se Trabalho ou Pessoal não estiver selecionado, ela vai para a área correspondente, de acordo com a pessoa e o assunto. Ela também encontra o e-mail relacionado ao follow-up, mesmo que seja antigo.

Feche a tarefa antes de adicionar outra para manter seu texto e suas escolhas para a próxima vez. Os arquivos não são mantidos. **Descartar** na mensagem remove tudo.

- **Vence**: digite um dia ou horário, como "amanhã", "próxima sex", "3 nov", "14h" ou "daqui a 2 horas", também no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta com uma frequência definida. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: associe as pessoas ou empresas relacionadas, até 5.
- Ícone de mensagem: anexe a mensagem relacionada, como um e-mail, Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que The Machine tenha. Pesquise pelo texto ou pelo remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado tira uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). × remove um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para vê-la em tamanho real.
