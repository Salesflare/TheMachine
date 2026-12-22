---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber seu ok. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 64217a1b6e2ad938
---
Sua Machine lê tudo o que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

Um chat que você já respondeu, uma conversa de suporte que sua equipe está resolvendo ou uma proposta que ninguém pediu geralmente não aparece na sua lista.

## Onde ficam as tarefas

A página **Tarefas** organiza tudo assim:

- **Feito agora**: no topo, mostra uma última etapa que você confirmou, como um formulário ou problema, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e seu celular também avisa.
- **Para você**: tudo o que está esperando por você, começando pelo que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a ação), **Precisa de você** (primeiro, ela precisa da sua decisão ou resposta; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nisso) ou, no caso de uma preparação para reunião ou do resumo diário, uma linha indicando que é só para ler, sem nenhuma ação (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas, sem novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cuja próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, começando pelas mais recentes, com o horário em que foram concluídas, como "Feito há 5 minutos". Tarefas que parecem já estar concluídas aparecem com a indicação **Parece feito**.

Às vezes, uma tarefa preparada traz uma observação curta sobre uma escolha que sua Machine fez, como o motivo de ter escolhido outro horário. Toque na observação para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm observação. Ela usa fontes da própria área da tarefa e não inclui fontes mantidas em sigilo.

Depois que você envia algo, uma observação curta informa para onde a tarefa foi, como "Enviado. Movida para Feito." ou "Enviado. Movida para Mais tarde até seg.". Se sua resposta precisar ser verificada, a tarefa mostra "Enviado. Verificando se foi concluído…" enquanto sua Machine a lê.

Uma resposta que só promete fazer o trabalho, como "Vou enviar até terça-feira", mantém a tarefa aberta. O aviso de envio explica o motivo. **Abrir** leva você à tarefa. A pesquisa encontra tarefas pelo título ou pela pessoa para quem foram enviadas, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, em seguida os follow-ups de um quadro e, por último, o restante. Dentro de cada grupo, as tarefas mais recentes aparecem primeiro. A tarefa mantém o mesmo lugar enquanto sua Machine a prepara e depois que ela é concluída: só o indicador muda. Nos outros grupos abertos, primeiro aparecem as tarefas atrasadas ou que vencem até amanhã, e depois as mais recentes. A barra lateral mantém a mesma ordem.

Logo depois do que vence em breve, aparecem as tarefas mais importantes. As que estão perdendo a relevância ficam no fim. Sua Machine avalia isso com base no que já sabe: o quanto a tarefa importa, uma promessa que você fez, um prazo nesta semana, sua proximidade com as pessoas envolvidas e se esperar pode piorar a situação ou tornar a tarefa menos relevante. Não é preciso configurar nada, e não há custo extra de IA.

Com [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um indício de que o trabalho foi concluído. Enquanto a tarefa ainda estiver aberta, **Reabrir** coloca ela de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que algo foi concluído, a tarefa é encerrada sozinha depois de um dia, com **Desfazer**. Caso contrário, ela espera você usar **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi concluído antes do primeiro aviso programado, a tarefa é encerrada com **Desfazer**, e o aviso é cancelado.

Uma tarefa que só precisa de uma resposta é encerrada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou no Slack. Um emoji sozinho ou uma resposta dizendo que um arquivo está anexado quando não há nenhum não encerra a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example para sam@acmecorp.example, a tarefa informa isso claramente: "Esta pessoa não é Sam Lee." Ela identifica a pessoa pelo próprio endereço, nunca pelo nome que usou. Sua Machine verifica esse tipo de mensagem com a pessoa do endereço que você já conhece, nunca com quem escreveu.

Uma tarefa que ainda está esperando outra pessoa, como uma revisão ou resposta, mostra **Aguardando:** e a etapa pendente. Ela fica em **Aguardando outras pessoas** até uma nova mensagem ou o horário do próximo lembrete trazê-la de volta. Para esperar apenas pela resposta da pessoa, peça para não receber um lembrete no chat da tarefa.

Uma tarefa que está esperando uma data fica em **Volta mais tarde** e mostra quando volta. Se sua Machine prometeu verificar algo, ela faz a verificação nessa data e traz o que encontrou. Veja [Adiar](snooze.md).

O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio prazo se ele for ainda hoje, ou na manhã seguinte se o prazo já tiver passado. Ela informa quem ainda precisa responder, e o botão é **Escreva uma mensagem de lembrete**: um rascunho curto para você revisar e enviar. O resumo anterior fica em **Detalhes**.

Abra a conversa pela linha da fonte da tarefa para escrever seu próprio lembrete. Depois do envio, a tarefa volta para **Aguardando outras pessoas** até a próxima verificação. Se você é quem devia responder, a tarefa pode ir para **Feito** quando a resposta resolver a questão. Uma resposta que só promete fazer o trabalho mantém a tarefa aberta.

Quando uma tarefa depende de um resultado que outra pessoa precisa entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem indicar que o resultado chegou. Então, ela é encerrada automaticamente com o resultado e **Desfazer**. Se nada chegar até a hora de cobrar, ela volta com **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, diga isso no chat.

Antes de encerrar a tarefa, sua Machine confere o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa quando tudo bate e informa o que verificou. Se algo estiver diferente, se a outra pessoa não tiver esperado seu ok ou se sua parte de uma troca ainda estiver pendente, a tarefa volta e explica o motivo.

Quando a resposta da outra pessoa já estiver em outra tarefa, como uma resposta a ela, a tarefa que estava esperando é encerrada e aponta para a outra, com **Desfazer**, para que uma resposta corresponda a uma única tarefa.

Quando o resultado for aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai listar você, sua Machine consulta essa página na hora de cobrar. Se ela mostrar o resultado, e não mostrava quando a tarefa começou a esperar, sua Machine faz a mesma verificação antes de encerrar a tarefa. Ela só lê a página, como qualquer visitante, e nunca envia nada.

Se a página não mostrar o resultado e o prazo ainda não tiver chegado, sua Machine consulta a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas recentes apareçam primeiro depois de alguns dias fora. Não haver novidades significa que não chegou nenhuma mensagem nova e que você não fez nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só abrir a tarefa não conta.

Tarefas urgentes, que vencem em breve ou que têm um envio a caminho continuam em Para você. O mesmo vale para tarefas importantes, que pioram com a espera, que você prometeu fazer ou que ajudam um objetivo, a menos que estejam perdendo a relevância. **Descartar tudo** marca todas as tarefas de Mais antigos como desnecessárias depois de uma confirmação, assim como **Não precisa** faz com uma tarefa por vez, com **Desfazer**. Qualquer novidade em uma tarefa a traz de volta para Para você.

Uma tarefa que ninguém tocou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com **Desfazer**. **Manter** mantém a tarefa, que nunca mais pergunta. Se não houver resposta por mais uma semana, ela vai para Volta mais tarde, e deixa de contar no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova traz ela de volta.

Uma vez por semana, um projeto que ficou parado e não tem nada em aberto pode receber uma tarefa com uma próxima etapa específica, no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e deixa a lista vazia. Enquanto verifica, ela acorda e avisa. Se uma verificação falhar ou atrasar, a linha informa isso e mostra **Verificar agora**.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou apenas um tipo. Seu celular e computador mostram a mesma seleção. Com Trabalho ou Pessoal selecionado, **Mostrar todas** volta para a lista completa. Um aviso sobre sua Machine, como uma peça que fica reiniciando, não é Trabalho nem Pessoal e aparece apenas em Todos.

A linha no topo da lista também permite ir direto para outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o resumo mais recente da manhã ou da noite e o que ele contou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo novamente. Use **Copiar** para colar onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica visível em todos os seus dispositivos até o próximo resumo.

Quando mais de três itens extras aparecem juntos ali, como o resumo, etapas de configuração, um marco, uma oferta ou Feito agora, eles são agrupados em uma linha com seus nomes, começando pelo que mais precisa de você. Toque em um nome para abrir o item ou em **Todos** com o número para ver todos, inclusive os que não couberam na linha. Três itens ou menos aparecem normalmente. Um limite de uso, **Precisa de você** e outros avisos nunca são agrupados.

Quando não há um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que continua aberto, em Trabalho e Pessoal ou apenas na área selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto** em **Detalhes** permite mudar o projeto ou removê-lo. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área** em **Detalhes** move uma tarefa para sua outra área. O que ela pode ler e enviar também muda. **Desfazer** na mensagem move a tarefa de volta.

Quando uma tarefa precisa da sua outra área para continuar e todas as mensagens de origem estão nessa área, ela é movida para lá automaticamente e continua. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar no botão. Uma tarefa que você adicionou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua área fica clara. Até lá, ela não aparece como Trabalho nem Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de que veio. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas daquela empresa. Uma tarefa sobre sua vida pessoal, como uma mensagem da família para seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega em uma conta pessoal, como uma mensagem de cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) sobre trabalho, é Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área fica sempre onde você a colocou. Trabalho ou Pessoal define onde a tarefa aparece e com quem é compartilhada, nunca para onde ela responde: a resposta sempre vai para a conversa de origem, mesmo depois de uma mudança, a menos que você escolha outro caminho.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho em que o e-mail chegou e nunca aparece em um Fleet de Trabalho ou no Graph da equipe.

Se houver duas ou mais tarefas esperando, **Percorrer** no cabeçalho de Para você passa por elas uma de cada vez, na ordem da lista, com cada rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar**, **Não precisa** e **Pular**. No celular, Adiar e Não precisa ficam em **⋯**.

Feito e Não precisa encerram a tarefa e avançam para a próxima, com Desfazer. No computador, `O` inicia a tarefa, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como feita, `S` adia, `N` marca como desnecessária, `→` pula, `←` volta para uma tarefa pulada, `Z` desfaz e Esc interrompe. Cada botão mostra o atalho correspondente. O botão informa quanto tempo as tarefas levam no seu ritmo, como "2 min". Nada é enviado sem sua aprovação.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter em um Mac) envia o que você escreveu, e Esc volta para a tarefa. A tarefa mostra **Reescrevendo…** com suas palavras. Pressione Enter para avançar enquanto o rascunho é reescrito. Quando o novo rascunho estiver pronto, ele volta no fim da sequência com a indicação **Novo rascunho**.

Se uma sugestão de edição aparecer abaixo da caixa, toque nela para pedir essa mudança na hora.

Uma tarefa que faz uma pergunta para você também entra na sequência: **Responder** permite enviar sua resposta. Tarefas que ainda estão sendo preparadas entram quando ficam prontas. No fim, a sequência conta o que foi enviado ou encerrado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica as mensagens recebidas quando há 40 mensagens esperando ou quando a mensagem mais antiga de uma pessoa está esperando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, dentro de uma hora.

À noite, entre 00:00 e 06:30, as verificações ficam pausadas: as mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, as verificações mostram "Pausadas durante a noite, atualizam às 06:30". Se você clicar, digitar ou rolar no app, escrever no chat ou tocar em uma tarefa à noite, as verificações voltam a funcionar normalmente até você ficar uma hora sem usar o app. **Verificar agora** sempre faz uma verificação na hora.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas abertas, toque na linha da sua Machine para ver o status e **Detalhes**, que abre Verificações em Conexões. Com tarefas abertas, toque em **Verificado 10:03** no topo: você verá o que foi lido na última verificação e o resultado, com **Verificar agora**.

Esse espaço também informa quando uma verificação está em andamento, falhou ou atrasou. Toque nele novamente para fechar os detalhes, inclusive enquanto uma verificação estiver em andamento. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem seu próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que encontrou em todas as fontes consultadas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". Ela se refere apenas àquela verificação: as tarefas que já estavam na sua lista continuam como estão. Quando uma tarefa nova fica esperando um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa aguardando até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte. Você verá quem escreveu, o assunto ou as primeiras palavras, e a nova tarefa ou o motivo para não criar uma, como "Só em cópia, uma pessoa da equipe está respondendo" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra um motivo quando a verificação encontrou apenas um motivo vago. Toque em uma delas para ler a mensagem e o contexto.

As primeiras 10 aparecem de início. Toque abaixo delas para ver o restante. Um número depois de um nome, como (3), indica quantas mensagens novas aquele chat tem. Uma notificação do Android sobre uma mensagem que já está na lista aparece apenas uma vez. A linha fica visível por 12 horas depois da verificação.

Só são contados os e-mails enviados para você. Suas próprias respostas são lidas para entender o contexto e as promessas, mas não contam como e-mails novos. E-mails da própria The Machine para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra para onde vai uma mensagem de chat. Primeiro, um grupo é identificado pelo nome e pelo número de pessoas, como "Grupo do WhatsApp · Equipe · 5 pessoas". Uma conversa em um canal do Slack mostra o canal em **Onde**. Um chat privado mostra a pessoa.

Quando uma tarefa está vinculada a uma conversa de e-mail na [Caixa de entrada](inbox.md), marcar como feita a última tarefa aberta também marca a conversa como feita. Reabrir a tarefa traz a conversa de volta. Um chat permanece na Caixa de entrada até você marcá-lo como feito. Adiar uma tarefa nunca adia a conversa.

**Pedir mudanças** informa o que mudar: como fazer a tarefa ou, quando um rascunho estiver pronto, o que mudar nele. Se você deixar a mensagem pela metade, ela estará lá quando voltar. **Cancelar** apaga o texto.

Depois de **Salvar alterações**, a tarefa continua no mesmo lugar e mantém o rascunho atual visível, esmaecido e aberto como você deixou. A caixa fecha, e o que você pediu aparece abaixo de **Fazendo sua alteração…** (**Trabalhando nisso…** no caso de uma mensagem do chat da tarefa, que também pode ser uma pergunta). **Enviar** volta com o novo rascunho no lugar do anterior. Se a alteração falhar, o rascunho antigo continua, com uma explicação curta.

Um rascunho preparado pode mostrar **Outra abordagem** logo abaixo. Abra essa opção para ler o segundo rascunho ou mantenha o primeiro. Veja [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, essa opção fica junto dos outros botões quando todos cabem em uma linha. No celular, ela fica visível em uma tarefa pronta sem rascunho ou que faz uma pergunta. Nos outros casos, fica no topo do menu **…**. A tarefa sai da lista na hora, com **Desfazer** na mensagem. Dispense a mensagem com um gesto ou arraste para fora com o mouse para fechá-la antes. A alteração continua valendo.

Você resolveu isso em outro lugar, como respondendo no Gmail ou Slack ou participando de uma reunião? Por um dia depois de **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seu e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas de que você participou, nas contas de Trabalho ou Pessoal da tarefa. Isso não aparece na tarefa e faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa associação.

Para resolver de outra forma, diga isso no **Chat** da tarefa. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não foi possível mudar algo, como o prazo, ela avisa.

No menu **…**:

- **Passar…**: passe a tarefa para uma pessoa da equipe, [Claude Code ou Codex](hand-to-agent.md), ou [peça para alguém revisar](ask-to-review.md).
- **Repetir…**: a tarefa [volta com uma certa frequência](recurring.md).
- **Cuidar disso**: passe adiante o resultado todo, não apenas esta etapa. Diga como é o sucesso e quais são seus limites. Sua Machine planeja, prepara tarefas e faz follow-up até o objetivo ser alcançado ou você interromper o processo. Você ainda aprova cada envio. Veja [Objetivos](dashboard.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome** em **Detalhes** para renomear a tarefa. Você também pode pedir isso no chat, como em "Mude o nome para…". O título continua como você definiu.

**Reabrir** traz de volta uma tarefa encerrada. Ela também volta automaticamente quando algo novo acontece, como uma mensagem nova da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece na lista como nova. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como débito automático ou um cartão cadastrado, não viram tarefas. Quando um e-mail posterior confirma o pagamento, por exemplo, a confirmação de que o remetente recebeu seu pagamento, a tarefa é encerrada automaticamente. **Desfazer** traz ela de volta por um dia.

Uma tarefa que só importa até determinado horário, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** com a indicação "Não precisa mais". **Desfazer** traz ela de volta por um dia.

Antes de uma mensagem ou repasse para alguém aparecer como pronto, sua Machine verifica os chats recentes que você teve com as pessoas envolvidas, inclusive chats em grupo, e espera o Slack ler as mensagens. Se uma mensagem posterior mostrar que a tarefa já foi resolvida, como quando alguém recebeu um pedido e respondeu que sim, ela é encerrada automaticamente. **Desfazer** traz ela de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho estiver pronto, **Enviar** fica bloqueado: "Não enviado: há uma mensagem nova na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Uma resposta enviada por **Ler** conta para a mesma tarefa. Pressione **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa que mudou de local ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda importa acompanha o novo plano. Uma tarefa que não tem mais nenhuma etapa vai para **Feito / descartado** com a indicação "Não precisa", e o chat informa "Atualizado:" e o motivo. **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica rápida mostra as principais ações: **Pedir mudanças** e **Não precisa**, além de explicar que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez quando você usa o botão correspondente ou toca em ×.

No seu primeiro dia, o topo de Tarefas dá as boas-vindas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro para estar pronta quando você chegar.

Cada tarefa começa com um título. A linha abaixo informa o status, o prazo, a frequência, as pessoas envolvidas, a organização quando a tarefa se refere a uma (não apenas porque alguém trabalha lá), o projeto, a indicação Pessoal quando você está vendo todas as tarefas e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

O fato de você ter criado a tarefa, sua área e a frequência completa aparecem em **Detalhes**. Enquanto The Machine ainda estiver trabalhando na tarefa, como em "Preparando…" ou "Escrevendo 3 follow-ups…", um pequeno ponto ao lado das palavras pulsa suavemente. Ele fica parado se seu dispositivo estiver configurado para reduzir animações.

Um resumo ou rascunho mais longo mostra as primeiras linhas e termina com "…". **Mostrar mais** abre o restante.

Os nomes de pessoas e organizações mostram a foto ou o logotipo, se houver no Graph. Caso contrário, mostram as iniciais. Um logotipo difícil de ler em tamanho pequeno, como letras brancas em um fundo transparente ou uma marca horizontal, também aparece como inicial.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail; nenhuma novidade desde então." Ela aparece quando a última conversa com alguém é antiga ou não teve resposta e identifica canais que não estão conectados, como WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a linha identifica um canal que não está conectado, **Conectar** ao lado dele abre essa conexão.

O título informa o que precisa ser feito e só muda quando a tarefa muda. Uma tarefa concluída mantém o título e mostra abaixo como terminou, como "Feito: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta identifica a mensagem de origem com o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder como conversa, com um campo para digitar, ou um e-mail aberto na conversa, com **Responder** abaixo. O rascunho mostra o logotipo do destino para você ver de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho leva em conta uma contribuição de outra pessoa, como a sugestão de alguém da equipe no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. A linha desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa, da mensagem mais antiga para a mais recente: primeiro as mensagens anteriores àquela relacionada à tarefa e depois as respostas. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa são marcadas como "Esta tarefa" e abertas na visualização, tanto no chat quanto na conversa de e-mail. **Mostrar mensagens anteriores** ou rolar para cima adiciona mensagens mais antigas. Em um e-mail, o restante da conversa aparece recolhido acima e abaixo da mensagem. **Voltar para a tarefa**, identificada por uma seta para trás no menu **⋮**, fecha a conversa e mostra a tarefa.

Em uma conversa de e-mail ou WhatsApp, use o clipe de papel, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na Caixa de entrada, **Abrir na Caixa de entrada** no menu **⋮** abre a mensagem correspondente. Use o botão Voltar do navegador para retornar à tarefa.

Em um e-mail de texto simples, as mensagens anteriores citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e role pelo e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem também abre da mesma forma pela pesquisa, pelo Graph, pelas respostas do Ask ou pela última verificação, marcada como "Esta mensagem" (ou "Mensagens novas").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, ele abre no app Gmail, se estiver instalado.

**Detalhes** de um e-mail mostram apenas o que não aparece no cabeçalho, como endereços completos em Cc, Bcc ou outro endereço para respostas. Se não houver nada mais a mostrar, essa opção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou o app da própria mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área (toque em um deles para alterar), a frequência, quando a tarefa chegou e quem a adicionou, sua última observação e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída continua compacta. A mensagem de origem aparece em **Detalhes**.

Os valores mostrados em caixas de código têm um botão **Copiar**. Se a tarefa estiver recolhida, toque primeiro em **Mostrar mais**. Copiar coloca apenas o valor na área de transferência, incluindo as quebras de linha.

Uma tarefa "Aguardando" inclui um link para a última mensagem que você enviou à pessoa e cuja resposta está esperando: "E-mail para Pat · ter".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não selecionar **Trabalho** ou **Pessoal**, ela vai para a área correspondente, com base em quem e no que diz respeito. Ela também encontra o e-mail ao qual a tarefa dá follow-up, mesmo que seja antigo.

Se você fechar antes de adicionar a tarefa, o texto e as opções continuarão disponíveis na próxima vez. Os arquivos não ficam salvos. **Descartar** na mensagem remove tudo.

- **Vence**: digite um dia ou horário, como "amanhã", "sex. que vem", "3 nov.", "14h" ou "daqui a 2 horas", também no seu idioma. O ícone de calendário mostra sugestões rápidas e **Escolher data**.
- **Repete**: a tarefa volta com uma certa frequência. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada, como um e-mail, mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra que The Machine tenha. Pesquise por texto ou remetente. Cada resultado mostra a fonte, quem enviou e quando.
- **Arquivos**: toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado tira uma foto. É possível adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam na tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche a tarefa com base em um arquivo PDF ou de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho real.
