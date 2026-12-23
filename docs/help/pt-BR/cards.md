---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber seu ok. Entenda cada parte de uma tarefa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 9ff1b2cbaebc8b11
---
Sua Machine lê tudo o que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, independentemente de quantas mensagens ele envolva.

Um chat que você já respondeu, uma conversa de suporte atendida pela sua equipe ou uma proposta que ninguém pediu geralmente fica fora da sua lista.

## Onde ficam as tarefas

A página **Tarefas** organiza as tarefas:

- **Feito agora**: no topo, uma última etapa que você confirmou, como um formulário ou uma solicitação, foi concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo o que está esperando por você, começando pelo que vence até amanhã. Cada tarefa indica **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** executa a ação), **Precisa de você** (primeiro, ela precisa de uma decisão ou resposta sua; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de uma preparação para reunião ou do resumo diário, uma linha dizendo que é só para ler, sem nenhuma ação (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas que não tiveram novidades por uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cuja próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [serão enviadas mais tarde](send-later.md) e tarefas sem resposta à pergunta **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário da conclusão, como “Feito há 5 minutos”. As tarefas que parecem concluídas recebem a marca **Parece feito**.

Às vezes, uma tarefa preparada traz uma observação curta sobre uma decisão da sua Machine, como o motivo de ter escolhido outro horário. Toque na observação para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm observação. Ela usa fontes da própria área da tarefa e não inclui fontes mantidas em privado.

Depois que você envia, uma observação curta informa para onde a tarefa foi, como “Enviado. Movido para Feito.” ou “Enviado. Movido para Mais tarde até seg.”. Se sua resposta precisar ser verificada, a tarefa mostra “Enviado. Verificando se foi concluído…” enquanto sua Machine a lê.

Uma resposta que só promete fazer o trabalho, como “Vou enviar até terça”, mantém a tarefa aberta. O aviso de envio explica o motivo. **Abrir** leva você à tarefa. A pesquisa encontra tarefas pelo título ou pela pessoa a quem foram enviadas, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, em seguida os follow-ups de um quadro e, por fim, o restante. Dentro de cada grupo, as tarefas aparecem da mais recente para a mais antiga. A tarefa mantém a posição enquanto sua Machine a prepara e depois que ela é concluída: só a marca muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã aparece primeiro, e o restante vem da tarefa mais recente para a mais antiga. A barra lateral mantém a mesma ordem.

Logo depois do que vence em breve, vêm as tarefas mais importantes. As que estão perdendo a importância ficam no fim. Sua Machine avalia isso com base no que já sabe: a importância, uma promessa sua, um prazo nesta semana, o quanto você é próximo das pessoas e se esperar torna a tarefa mais difícil ou menos relevante. Você não precisa configurar nada e não há custo extra de IA.

Com os [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um sinal de que o trabalho foi concluído. Enquanto a tarefa ainda estiver aberta, **Reabrir** coloca a tarefa de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que a tarefa foi concluída, ela é fechada automaticamente depois de um dia, com **Desfazer**. Caso contrário, ela espera você tocar em **Marcar como concluída**.

Se uma mensagem mostrar que o trabalho foi concluído antes do primeiro aviso agendado, a tarefa é fechada com **Desfazer** e o aviso é cancelado.

Uma tarefa que só precisa de uma resposta sua é fechada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou no Slack. Um emoji sozinho ou uma resposta dizendo que há um arquivo anexado quando não há nenhum não fecha a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example para sam@acmecorp.example, a tarefa informa isso claramente: “Esta pessoa não é Sam Lee.” Ela identifica a pessoa pelo endereço dela, nunca pelo nome que usou. Sua Machine verifica a mensagem com a pessoa do endereço que você já tem, nunca com quem a escreveu.

Uma tarefa que ainda está esperando outra pessoa, como uma revisão ou resposta, mostra **Aguardando:** e a etapa. Ela fica em **Aguardando outras pessoas** até uma nova mensagem ou o próximo horário de verificação trazê-la de volta. Para esperar apenas pela resposta da outra pessoa, peça no chat da tarefa para não receber lembretes.

Uma tarefa que está esperando uma data fica em **Volta mais tarde** e mostra quando volta. Se sua Machine prometeu verificar, ela faz isso nessa hora e traz o que encontrou. Veja [Adiar](snooze.md).

O mesmo acontece depois que você devolve uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio prazo se ele for mais tarde no mesmo dia, ou na manhã seguinte se o prazo já tiver passado. Ela informa quem ainda está aguardando, e o botão é **Escreva uma mensagem de lembrete**: um rascunho curto para você revisar e enviar. O resumo anterior fica em **Detalhes**.

Abra a conversa pela linha da fonte da tarefa para escrever seu próprio lembrete. Depois de enviado, a tarefa volta para **Aguardando outras pessoas** até a próxima verificação. Se era você quem devia responder, a tarefa pode passar para **Feito** quando a resposta resolver a questão. Uma resposta que só promete fazer o trabalho mantém a tarefa aberta.

Quando a tarefa depende de um resultado entregue por outra pessoa, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não fecha a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem confirmar o resultado e, então, fecha automaticamente com o resultado e **Desfazer**. Se nada chegar até a hora de cobrar, a tarefa volta com **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, diga isso no chat.

Antes de fechar, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só fecha quando os dois correspondem e informa o que verificou. Se algo estiver diferente, se a outra pessoa tiver pulado sua aprovação ou se a sua parte de uma troca ainda estiver em aberto, a tarefa volta e explica o motivo.

Quando a resposta já estiver em outra tarefa, como uma resposta para a outra pessoa, a tarefa que estava aguardando é fechada e aponta para a outra, com **Desfazer**, para que uma resposta gere uma única tarefa.

Quando o resultado aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai listar você, sua Machine acessa a página na hora de cobrar. Se o resultado aparecer nela, mas não aparecia quando a tarefa começou a aguardar, sua Machine faz a mesma verificação antes de fechar. Ela só lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver chegado, sua Machine acessa a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com “Verificado” ou “Não foi possível abrir” e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas recentes apareçam primeiro depois de alguns dias fora. Não há novidades quando não chega nenhuma mensagem nova e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Apenas visualizá-la não conta.

Tarefas urgentes, com vencimento próximo ou com um envio a caminho continuam em Para você. O mesmo vale para tarefas importantes, que pioram com a espera, que você prometeu fazer ou que ajudam um objetivo, a menos que estejam perdendo a importância. **Descartar tudo** marca todas as tarefas em Mais antigos como não necessárias após uma confirmação, assim como **Não precisa** faz com uma tarefa de cada vez, com **Desfazer**. Uma novidade em uma tarefa a traz de volta para Para você.

Uma tarefa que ninguém mexeu por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** fecha a tarefa, com **Desfazer**. **Manter** mantém a tarefa, e ela nunca mais pergunta. Se não houver resposta por mais uma semana, a tarefa fica recolhida em Volta mais tarde, e deixa de contar no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e sem tarefas abertas pode receber uma tarefa com uma próxima etapa específica, no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa com a lista vazia. Enquanto verifica, ela desperta e avisa. Se uma verificação falhar ou atrasar, a linha informa isso, com **Verificar agora** logo abaixo.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou apenas um tipo. Seu celular e computador mostram a mesma opção. Quando Trabalho ou Pessoal estiver selecionado, **Mostrar todas** volta para a lista completa. Um aviso sobre a própria Machine, como uma peça que fica reiniciando, não é de Trabalho nem Pessoal e aparece apenas em Todos.

A linha no topo da lista também leva diretamente à outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do seu último resumo da manhã ou do fim do dia e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque na linha para ler o resumo novamente, com **Copiar** para colá-lo onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica visível em todos os seus dispositivos até o próximo resumo.

Quando mais de três itens extras aparecem ali, como o resumo, as etapas de configuração, uma conquista, uma oferta ou Feito agora, eles são agrupados em uma linha com seus nomes, começando pelo que mais precisa de você. Toque em um nome para abrir aquele item, ou em **Todos** com o número de itens para abrir todos, inclusive os que não cabem na linha. Três itens ou menos aparecem normalmente. Um limite de uso, **Precisa de você** e outros avisos nunca são agrupados.

Sem um resumo recente, a linha mostra **Hoje até agora**: o que foi concluído hoje e o que continua em aberto, para Trabalho e Pessoal ou apenas para a opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite mudar o projeto ou removê-lo. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para a outra área. O que ela pode ler e enviar também muda. **Desfazer** na observação move a tarefa de volta.

Quando uma tarefa precisa da outra área para continuar e todas as mensagens de origem estão nela, ela muda de área automaticamente e continua. Caso contrário, mostra **Mover para Trabalho**, e nada muda até você tocar no botão. Uma tarefa que você criou sem escolher Trabalho ou Pessoal muda automaticamente quando encontra a área certa. Até lá, ela não aparece em Trabalho nem Pessoal e permanece privada.

Uma tarefa sempre pode ler as mensagens de que veio. Quando precisa de outras mensagens da outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa, e uma tarefa sobre sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega a uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de e-mail pessoal ou uma [promessa](promises.md) relacionada ao trabalho, é Trabalho desde o início.

Uma tarefa que você moveu ou classificou fica sempre onde você a colocou. Trabalho ou Pessoal define onde a tarefa aparece e com quem é compartilhada, nunca onde ela responde: a resposta sempre vai para a conversa de origem, mesmo depois de uma mudança, a menos que você escolha outro caminho.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho em que o e-mail chegou, e nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Quando houver duas ou mais tarefas esperando, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista, mostrando cada rascunho completo, com **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar**, **Não precisa** e **Pular**. No celular, Adiar e Não precisa ficam em **⋯**.

Feito e Não precisa fecham a tarefa e avançam para a próxima, com Desfazer. No computador, `O` inicia o processo, Enter envia o que está na tela, `C` pede mudanças, `D` marca como concluída, `S` adia, `N` marca como não necessária, `→` pula, `←` volta a uma tarefa pulada, `Z` desfaz e Esc interrompe. Cada botão mostra a tecla correspondente. O botão informa quanto tempo as tarefas levam no seu ritmo, como “2 min”. Nada é enviado sem sua aprovação.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. Ela então mostra **Reescrevendo…** com as suas palavras, e Enter avança enquanto o texto é reescrito. Quando o novo rascunho fica pronto, ele volta no fim da sequência, com a marca **Novo rascunho**.

Se houver uma sugestão de edição abaixo da caixa, toque nela para pedir essa mudança imediatamente.

Uma tarefa que faz uma pergunta para você também entra na sequência: **Responder** permite responder. Tarefas que ainda estão sendo preparadas entram assim que ficam prontas. No fim, a sequência contabiliza o que foi enviado ou fechado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Mensagens novas no WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica as mensagens recebidas quando há 40 mensagens esperando ou quando a mensagem mais antiga de alguém está esperando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, dentro de uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas: as mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, a seção Verificações mostra “Pausadas durante a noite, retomadas às 06:30”. Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação imediatamente.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas abertas, toque na linha da sua Machine para ver o status e **Detalhes**, que abre Verificações em Conexões. Se houver tarefas abertas, toque em **Verificado às 10:03** no topo: o status mostra o que a última verificação leu e o resultado, com **Verificar agora**.

Esse espaço também informa quando uma verificação está em andamento, falhou ou atrasou. Toque de novo para fechar os detalhes, mesmo durante uma verificação. Você também pode perguntar no chat.

LinkedIn, X e Salesflare têm seu próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que encontrou em cada fonte lida, como “13 mensagens verificadas às 16:11 · nenhuma tarefa nova” ou “· 2 tarefas novas”. Ela se refere somente àquela verificação: as tarefas que já estavam na sua lista continuam como estão. Quando uma tarefa nova espera por um momento melhor, como o resumo da manhã, a linha informa até quando: “1 tarefa aguardando até amanhã às 08:30”.

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras e a nova tarefa ou o motivo de não ter sido necessária, como “Você estava em cópia, outra pessoa da equipe está respondendo” ou “Reunião já marcada para quinta-feira”. Uma conversa não mostra o motivo quando a verificação encontrou apenas um motivo vago. Toque em uma conversa para ler a mensagem e o contexto.

As primeiras 10 aparecem de início. Toque abaixo delas para ver o restante. Um número depois de um nome, como (3), indica quantas mensagens novas aquele chat tem. Uma notificação do Android sobre uma mensagem que já aparece na lista é mostrada apenas uma vez. A linha fica visível por 12 horas após a verificação.

Ela conta somente os e-mails enviados para você. Suas próprias respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os e-mails da própria The Machine para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra o destino de uma mensagem de chat. Se for um grupo, isso aparece primeiro, com o nome e o tamanho do grupo, como “Grupo do WhatsApp · Equipe · 5 pessoas”. Uma conversa do Slack em um canal mostra o canal em **Onde**. Um chat privado mostra a pessoa.

Quando uma tarefa está vinculada a uma conversa de e-mail na [Caixa de entrada](inbox.md), marcar como concluída a última tarefa aberta também marca a conversa como concluída. Reabrir a tarefa traz a conversa de volta. Um chat permanece na Caixa de entrada até você marcá-lo como concluído. Adiar uma tarefa nunca adia a conversa.

**Pedir mudanças** informa o que você quer mudar: como fazer ou, quando o rascunho já está pronto, o que mudar nele. Se você deixar o texto pela metade, ele continuará lá quando voltar; **Cancelar** descarta o texto.

Depois de **Salvar alterações**, a tarefa continua no mesmo lugar e mantém o rascunho atual visível, esmaecido e aberto como você deixou. A caixa fecha, e o que você pediu aparece em **Fazendo sua alteração…** (**Trabalhando nisso…** para uma mensagem do chat da tarefa, que também pode ser uma pergunta). **Enviar** volta com o novo rascunho no lugar do anterior. Se a alteração falhar, o rascunho anterior permanece com uma justificativa curta.

Um rascunho preparado pode oferecer **Outra abordagem** logo abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Veja [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como concluída** significa que o assunto foi resolvido. No computador, essa opção fica junto dos outros botões quando todos cabem em uma linha. No celular, aparece à vista em uma tarefa pronta sem rascunho ou que faz uma pergunta; nos outros casos, fica no topo de **…**. A tarefa sai da lista imediatamente, com **Desfazer** na mensagem. Deslize a mensagem para fora da tela ou arraste-a com o mouse para fechá-la mais rápido. A alteração permanece.

Você resolveu por outro lugar, como uma resposta no Gmail ou no Slack, ou uma reunião? Por um dia após **Marcar como concluída**, sua Machine associa à tarefa o que você fez em outro lugar: um e-mail ou uma mensagem de chat sua para as pessoas envolvidas, ou uma reunião com elas de que você participou, nas contas da área de Trabalho ou Pessoal da tarefa. Isso não aparece na tarefa. Faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa associação.

Para resolver de outra forma, diga isso no **Chat** da tarefa. A resposta informa apenas o que mudou, como um adiamento e até quando. Se não foi possível alterar algo, como uma data de vencimento, ela avisa.

Em **…**:

- **Passar…**: encaminhe para alguém da equipe, para [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta de tempos em tempos](recurring.md).
- **Cuidar disso**: passe o resultado completo, não apenas esta etapa, para outra pessoa. A opção abre uma janela sobre a tarefa: explique como será o sucesso, quanto tempo há e quais são os limites. Sua Machine faz o planejamento, prepara tarefas e acompanha até o objetivo ser alcançado ou você interromper. Você ainda aprova cada envio. Veja [Objetivos](dashboard.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir no chat, como “Renomeie para…”. O título que você escolher permanece.

**Reabrir** traz de volta uma tarefa fechada. Ela também volta automaticamente quando acontece algo novo, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e é ordenada como nova. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar por conta própria, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados para pagamento informados na conta. Contas pagas automaticamente, como débito automático ou cobrança em um cartão cadastrado, não viram tarefas. Quando um e-mail posterior informa que o pagamento foi feito, como uma confirmação do remetente, a tarefa fecha automaticamente. **Desfazer** a traz de volta por um dia.

Uma tarefa que só fazia sentido até um horário determinado, como uma confirmação antes de uma reunião, fecha automaticamente depois desse horário. Ela vai para **Feito / descartado** com o status “Não precisa mais”. **Desfazer** a traz de volta por um dia.

Antes de uma mensagem ou transferência para alguém aparecer como pronta, sua Machine verifica os chats recentes com as pessoas envolvidas, inclusive chats em grupo, e consulta as mensagens do Slack. Quando uma mensagem posterior mostra que uma tarefa já foi concluída, por exemplo, porque alguém foi consultado e respondeu que sim, ela fecha automaticamente. **Desfazer** a traz de volta por um dia.

Depois de **Fazer**, o rascunho aparece imediatamente, com “Verificando o Slack” até a verificação terminar. Você já pode enviá-lo. Se algo no Slack mudar o rascunho, ele é atualizado, a menos que você o tenha editado, aberto para enviar ou enviado. Se a verificação mostrar que a tarefa já foi concluída, ela não fecha: aparece como **Parece feito**, com o motivo, e você decide o que fazer. Um rascunho preparado com antecedência espera a verificação do Slack.

Se outra pessoa escrever na mesma conversa depois da criação do seu rascunho, **Enviar** fica bloqueado: “Não enviado: há uma mensagem nova na conversa”. A tarefa mostra a mensagem com **Ler** e **Refazer para esta mensagem**. Uma resposta enviada por **Ler** conta para a mesma tarefa. Pressione **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa que mudou de local ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que continua importante acompanha os novos planos. Uma tarefa sem nada a fazer vai para **Feito / descartado** como “Não precisa”, seu chat informa “Atualizado:” e o motivo, e **Desfazer** a traz de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**, e lembra que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez quando você usa o botão correspondente ou toca em ×.

No seu primeiro dia, o topo de Tarefas dá as boas-vindas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa o status, quando vence, se é recorrente, de quem se trata, a organização quando o assunto for sobre ela (não apenas porque alguém trabalha lá), o projeto, a indicação Pessoal quando você estiver vendo todas as tarefas e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

A informação de que você adicionou a tarefa, a área e a recorrência completa ficam em **Detalhes**. Enquanto The Machine ainda trabalha na tarefa, como em “Preparando…” ou “Escrevendo 3 follow-ups…”, um pequeno ponto ao lado das palavras pulsa suavemente. Ele fica parado se o dispositivo estiver configurado para reduzir animações.

Um resumo ou rascunho mais longo mostra as primeiras linhas e termina com “...”. **Mostrar mais** abre o restante.

O nome de uma pessoa e o de uma organização aparecem com a foto ou o logotipo, quando disponíveis no Graph, ou com as iniciais. Um logotipo que não fique legível nesse tamanho, como texto branco em fundo transparente ou um nome comprido, também aparece como inicial.

Às vezes, uma linha discreta informa o que não se sabe, como “Último contato há 12 dias por e-mail; nenhuma novidade desde então.” Ela aparece quando a última conversa com a pessoa é antiga ou não teve resposta, e cita canais que não estão conectados, como o WhatsApp. Sua Machine diz o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, toque em Conectar ao lado dele para abrir essa conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título, com o resultado logo abaixo, como “Feito: Sam assinou na terça-feira”.

Acima do rascunho, uma linha discreta identifica a mensagem de origem e mostra o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder como parte da própria conversa, com o campo de texto, ou um e-mail como conversa, com **Responder** logo abaixo. O rascunho mostra o logotipo do destino, para você identificar de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho se baseia na contribuição de alguém em outro lugar, como uma sugestão de um colega no Slack, uma linha informa isso, como “Com base em Sam em #ops”. Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela que originou a tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa são marcadas como “Esta tarefa” e aparecem abertas em um chat ou em uma conversa de e-mail. **Mostrar mensagens anteriores** ou rolar para cima adiciona mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo da mensagem. **Voltar para a tarefa**, identificada por uma seta para trás no menu **⋮**, fecha a conversa e mostra a tarefa.

Em uma conversa por e-mail ou WhatsApp, use o clipe, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a conversa na mesma mensagem. Use o botão Voltar do navegador para retornar à tarefa.

Em um e-mail de texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque para vê-las. Links e endereços aparecem como links, nunca como texto `<mailto:…>` sem formatação.

Leia e role o e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem também abre dessa forma na pesquisa, no Graph, nas respostas do Ask ou na última verificação, com a marca “Esta mensagem” (ou “Novas mensagens”).

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, ele abre no app Gmail, se você tiver o app instalado.

**Detalhes** de um e-mail mostra apenas o que não aparece no cabeçalho, como endereços completos em Cc, Bcc ou um endereço diferente para resposta. Se não houver mais nada a acrescentar, essa seção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou abrir no próprio app da mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em um deles para mudar), se ela é recorrente, quando chegou, quem a adicionou, sua última observação e o resultado de um agente de programação. O título da tarefa abre o chat. Uma tarefa concluída permanece resumida; a mensagem de origem aparece em **Detalhes**.

Valores exibidos em blocos de código têm um botão **Copiar**. Se a tarefa estiver recolhida, toque primeiro em **Mostrar mais**. Copiar coloca apenas o valor na área de transferência, incluindo as quebras de linha.

Uma tarefa “Aguardando” inclui um link para sua última mensagem enviada à pessoa, aquela cuja resposta você aguarda: “E-mail para Pat · ter”.

## Criar uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, em **+** no celular ou com `N`) cria uma tarefa para qualquer coisa. Criá-la não envia nada. Se você não selecionar **Trabalho** ou **Pessoal**, ela vai para a área certa, de acordo com a pessoa e o assunto. A tarefa também encontra o e-mail relacionado ao follow-up, mesmo que seja antigo.

Se fechar o formulário antes de adicionar a tarefa, o texto e as escolhas estarão lá quando você voltar; os arquivos não. **Descartar** na mensagem remove tudo.

- **Vence**: digite um dia ou horário, como “amanhã”, “próxima sexta”, “3 de nov.”, “14h” ou “daqui a 2 horas”, inclusive no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta de tempos em tempos. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule as pessoas ou empresas relacionadas à tarefa, até 5.
- Ícone de mensagem: anexe a mensagem relacionada, como um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que The Machine tenha. Pesquise por texto ou remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, use a câmera ao lado para tirar uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam na tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como imagem pequena. Toque nela para ver em tamanho real.
