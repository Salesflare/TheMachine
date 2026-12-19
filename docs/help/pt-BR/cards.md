---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber seu ok. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 15ccb907ff5085ec
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

Um chat que você já respondeu, uma conversa de suporte que sua equipe resolve ou uma proposta que ninguém pediu geralmente não entra na sua lista.

## Onde ficam as tarefas

A página **Tarefas** organiza tudo assim:

- **Feito agora**: no topo, fica uma etapa final que você confirmou, como um formulário ou problema, e que foi concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e seu celular também recebe a notificação.
- **Para você**: tudo que está esperando por você, primeiro o que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (é preciso decidir ou responder antes; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nisso) ou, no caso de um resumo de reunião ou do resumo diário, uma linha indicando que é só para ler, sem nada a fazer (**Feito** tira a tarefa da lista).
- **Mais antigos**: tarefas recolhidas que não têm novidades há uma semana (mais abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cuja próxima etapa depende de outra pessoa (mais abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (mais abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Consulte [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, começando pelas mais recentes, com o horário em que foram concluídas, como "Feito há 5 minutos". As tarefas que parecem já estar concluídas mostram **Parece feito**.

Às vezes, uma tarefa preparada inclui uma observação curta sobre uma escolha que sua Machine fez, como o motivo de ter escolhido outro horário. Toque na observação para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm observação. Ela usa fontes da área da própria tarefa e deixa de fora as fontes mantidas em sigilo.

Depois que você envia algo, uma observação curta informa para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até segunda." Se sua resposta precisar de uma verificação, a tarefa mostra "Enviado. Verificando se está concluído…" enquanto sua Machine a lê.

Uma resposta que só promete fazer o trabalho, como "Vou enviar até terça-feira", mantém a tarefa aberta. A notificação de envio explica o motivo. **Abrir** leva você à tarefa. A pesquisa encontra tarefas pelo título ou pela pessoa para quem foram enviadas, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas da sua Fleet, os follow-ups de um quadro e, por fim, o restante. Em cada grupo, as tarefas mais recentes aparecem primeiro. A tarefa mantém a posição enquanto sua Machine a prepara e quando é concluída. Só o marcador muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã aparece primeiro, seguido do restante, das tarefas mais recentes para as mais antigas. A barra lateral mantém a mesma ordem.

Logo depois do que vence em breve, vêm as tarefas mais importantes. As que estão perdendo a relevância ficam por último. Sua Machine avalia isso com base no que já sabe: a importância, uma promessa que você fez, um prazo nesta semana, a proximidade com as pessoas e se esperar piora a situação ou torna a tarefa menos relevante. Não é preciso configurar nada e não há custo extra de IA.

Com [objetivos](dashboard.md) ativados, uma tarefa que ajuda você a avançar em um objetivo aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um indício de que o trabalho foi concluído. Enquanto a tarefa ainda estiver aberta, **Reabrir** coloca ela de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem indica que o trabalho foi concluído, a tarefa é encerrada automaticamente depois de um dia, com **Desfazer**. Caso contrário, ela espera você **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi concluído antes da primeira notificação programada, a tarefa é encerrada com **Desfazer** e a notificação é cancelada.

Uma tarefa que só precisa de uma resposta é encerrada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou no Slack. Um emoji sozinho ou uma resposta dizendo que um arquivo está anexado quando não há nenhum não encerra a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example para sam@acmecorp.example, a tarefa avisa claramente: "Esta pessoa não é Sam Lee." Ela identifica a pessoa pelo próprio endereço, nunca pelo nome que ela usou. Sua Machine verifica esse tipo de mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou uma resposta, mostra **Aguardando:** e a etapa. Ela fica em **Aguardando outras pessoas** até uma nova mensagem ou o próximo horário de verificação. Para esperar apenas pela resposta da pessoa, peça para não receber um lembrete no chat da tarefa.

Uma tarefa que está esperando por uma data fica em **Volta mais tarde** e mostra quando volta. Se sua Machine prometeu fazer uma verificação, ela faz isso na data indicada e traz o resultado. Consulte [Adiar](snooze.md).

O mesmo acontece quando você fez uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio prazo se ele for mais tarde naquele dia, ou na manhã seguinte se o prazo já tiver passado. Ela informa quem ainda precisa responder, e o botão é **Escreva uma mensagem de lembrete**: um rascunho curto para você revisar e enviar. O resumo anterior fica em **Detalhes**.

Abra a conversa pela linha da fonte da tarefa para escrever seu próprio lembrete. Depois que ele for enviado, a tarefa volta para **Aguardando outras pessoas** até a próxima verificação. Se a resposta era sua responsabilidade, a tarefa pode ir para **Feito** quando a resposta resolver a questão. Uma resposta que só promete fazer o trabalho mantém a tarefa aberta.

Quando uma tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra isso em **Concluído quando**. Enviar sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Depois, é encerrada automaticamente com o resultado e **Desfazer**. Se nada chegar até a hora de cobrar, ela volta com **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, diga isso no chat.

Antes de encerrar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa quando tudo confere e informa o que verificou. Se algo for diferente, a pessoa não tiver esperado sua aprovação ou sua parte da troca ainda estiver pendente, a tarefa volta e explica o motivo.

Quando a resposta já estiver em outra tarefa, como uma resposta para a outra pessoa, a tarefa que estava aguardando é encerrada e indica onde está a resposta, com **Desfazer**, para que uma resposta resulte em uma única tarefa.

Quando o resultado for aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai listar você, sua Machine lê essa página na hora de cobrar a pessoa. Se a página mostrar o resultado, e não mostrava quando a tarefa começou a aguardar, ela é verificada da mesma forma antes de ser encerrada. Sua Machine só lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver chegado, sua Machine lê a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas novas apareçam primeiro depois de alguns dias fora. Não há novidades quando não chegou nenhuma mensagem nova e você não fez nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só olhar a tarefa não conta.

Tarefas urgentes, que vencem em breve ou com um envio em andamento continuam em Para você. O mesmo vale para as importantes, as que pioram se você esperar, as que você prometeu fazer e as que ajudam em um objetivo, a menos que estejam perdendo a relevância. **Descartar tudo** marca todas as tarefas de Mais antigos como não necessárias depois de uma confirmação, assim como **Não precisa** faz com uma tarefa de cada vez, com **Desfazer**. Se algo novo acontecer em uma tarefa, ela volta para Para você.

Uma tarefa que ninguém mexeu por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com **Desfazer**. **Manter** mantém a tarefa, e ela não pergunta de novo. Se ninguém responder por mais uma semana, a tarefa é recolhida em Volta mais tarde, e deixa de contar no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem tarefas abertas pode receber uma tarefa com uma próxima etapa específica, até três por semana. Consulte [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e deixa a lista vazia. Enquanto faz uma verificação, ela desperta e avisa. Se uma verificação falhar ou atrasar, a linha informa isso e mostra **Verificar agora**.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou só um tipo. Seu celular e computador mostram a mesma opção. Quando Trabalho ou Pessoal estiver selecionado, **Mostrar todas** volta a mostrar tudo. Um alerta sobre a própria Machine, como uma peça que fica reiniciando, não é de Trabalho nem Pessoal e aparece apenas em Todos.

A linha no topo da lista também permite mudar direto para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do último resumo da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo de novo, com **Copiar** para colar onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica em todos os seus dispositivos até o próximo resumo.

Quando mais de três itens extras aparecem ali, como o resumo, as etapas de configuração, um marco, uma oferta ou Feito agora, eles são agrupados em uma linha com seus nomes, começando pelo que mais precisa de você. Toque em um nome para abrir o item ou em **Todos** com o número de itens para abrir todos, inclusive os que não cabem na linha. Três itens ou menos aparecem normalmente. Um limite de uso, **Precisa de você** e outros avisos nunca são agrupados.

Quando não há um resumo recente, aparece **Hoje até agora**: o que foi feito hoje e o que ainda está aberto, em Trabalho e Pessoal, ou apenas na opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite mudar o projeto ou remover a tarefa dele. Consulte [Tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para sua outra área. As fontes que ela pode ler e de onde pode enviar mensagens também mudam. **Desfazer** na observação move a tarefa de volta.

Quando uma tarefa precisa da outra área para continuar e todas as mensagens de origem estão nela, ela é movida para essa área automaticamente e continua. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar no botão. Uma tarefa que você criou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine encontra a área certa. Até lá, ela não aparece como Trabalho nem Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de onde veio. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. Mensagens de outra empresa sua vão para as tarefas dessa empresa, e uma tarefa sobre sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o começo.

Um assunto de trabalho que chega por uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de e-mail pessoal ou uma [promessa](promises.md) sobre trabalho, é Trabalho desde o começo.

Uma tarefa que você moveu ou classificou sempre fica onde você colocou. Trabalho ou Pessoal define onde a tarefa aparece e com quem é compartilhada, nunca onde ela responde: a resposta sempre vai para a conversa de origem, mesmo depois de uma mudança, a menos que você escolha outra opção.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho para o qual o e-mail foi enviado e nunca aparece em uma Fleet de Trabalho nem no Graph da equipe.

Quando há duas ou mais tarefas aguardando, **Percorrer**, no cabeçalho de Para você, percorre cada uma de cada vez, na ordem da lista, com o rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar**, **Não precisa** e **Pular**. No celular, Adiar e Não precisa ficam em **⋯**.

Feito e Não precisa encerram a tarefa e passam para a próxima, com Desfazer. No computador, `O` inicia o processo, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como feita, `S` adia, `N` marca como não necessária, `→` pula, `←` volta para uma tarefa pulada, `Z` desfaz e Esc encerra. Cada botão mostra a tecla correspondente. O botão informa quanto tempo as tarefas levam no seu ritmo, como "2 min". Nada é enviado sem sua aprovação.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. A tarefa mostra **Reescrevendo…** com suas palavras, e Enter avança enquanto ela é reescrita. Quando o novo rascunho fica pronto, a tarefa volta no fim da sequência, marcada como **Novo rascunho**.

Se houver uma alteração sugerida abaixo da caixa, toque nela para pedir essa mudança na hora.

Uma tarefa que faz uma pergunta para você também aparece na sequência: **Responder** permite enviar sua resposta. As tarefas que ainda estão sendo preparadas entram na sequência quando ficam prontas. No final, aparece a quantidade de tarefas enviadas ou encerradas e quantas ainda estão sendo preparadas.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. As mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica o que chegou quando há 40 mensagens ou quando a mensagem mais antiga de uma pessoa está esperando há 15 minutos. Newsletters, notificações e comprovantes entram na próxima verificação, dentro de uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas: as mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30 para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, a seção de verificações informa "Pausadas durante a noite. Retomadas às 06:30". Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa à noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação na hora.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas abertas, toque na linha da sua Machine para ver essa opção, com **Detalhes**, que abre Verificações em Conexões. Se houver tarefas abertas, toque em **Verificado às 10:03** no topo: a tela mostra o que foi lido na última verificação e o resultado, com **Verificar agora**. Esse local também informa quando uma verificação está em andamento, falhou ou atrasou. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem seu próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que encontrou em todas as fontes lidas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". Ela se refere apenas àquela verificação: as tarefas que já estavam na sua lista continuam como estão. Quando uma tarefa nova fica esperando por um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa aguardando até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone do serviço de origem: quem escreveu, o assunto ou as primeiras palavras, e a tarefa nova ou o motivo para não criar uma, como "Você estava em cópia, uma pessoa da equipe está respondendo" ou "A reunião já está marcada para quinta-feira". Uma conversa não mostra um motivo quando a verificação encontrou apenas um motivo vago. Toque em uma delas para ler a mensagem e o contexto.

As 10 primeiras aparecem na tela. Toque abaixo delas para ver o restante. Um número depois do nome, como (3), indica quantas mensagens novas aquele chat tem. Uma notificação do Android sobre uma mensagem que já está na lista aparece uma única vez. A linha fica visível por 12 horas após a verificação.

A contagem inclui apenas e-mails enviados para você. Suas próprias respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os e-mails que The Machine envia para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, seu período de teste ou um convite são lidos normalmente.

## Os botões

Uma tarefa mostra sua próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Consulte [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra para onde vai uma mensagem de chat. Se for um grupo, isso aparece primeiro, com o nome e o número de pessoas, como "Grupo do WhatsApp · Equipe · 5 pessoas". Em um thread do Slack em um canal, o canal aparece em **Onde**. Em um chat privado, aparece o nome da pessoa.

Quando uma tarefa está vinculada a uma conversa de e-mail na [Caixa de entrada](inbox.md), marcar como feita a última tarefa aberta também marca a conversa como feita. Reabrir a tarefa traz a conversa de volta. Um chat fica na Caixa de entrada até você marcar o próprio chat como feito. Adiar uma tarefa nunca adia a conversa.

**Pedir mudanças** indica o que deve ser alterado: como fazer a tarefa ou, quando um rascunho estiver pronto, o que mudar nele. Se você deixar a mensagem pela metade, ela vai estar lá quando voltar. **Cancelar** descarta a mensagem.

Depois de **Salvar alterações**, a tarefa continua no mesmo lugar e mantém o rascunho atual à vista, esmaecido e aberto como você deixou. A caixa fecha, e o que você pediu aparece abaixo de **Fazendo sua alteração…**. **Enviar** volta a aparecer com o novo rascunho, que substitui o anterior. Se a alteração falhar, o rascunho antigo continua lá, com uma explicação curta.

Um rascunho preparado pode mostrar **Outra abordagem** abaixo dele. Abra essa opção para ler o segundo rascunho ou mantenha o primeiro. Consulte [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma alteração.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, aparece junto dos outros botões quando todos cabem em uma linha. No celular, fica à vista em uma tarefa pronta sem rascunho ou que faz uma pergunta. Nos outros casos, fica no topo de **…**. A tarefa sai da lista na hora, com **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste-a para fora com o mouse para encerrá-la mais rápido. A alteração permanece.

Você resolveu a tarefa em outro lugar, como respondendo no Gmail ou no Slack, ou participando de uma reunião? Durante um dia depois de **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seu próprio e-mail ou mensagem de chat para as pessoas envolvidas ou uma reunião com elas da qual você participou, nas contas de Trabalho ou Pessoal da tarefa. Isso não aparece na tarefa. A informação faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove a associação.

Para concluir a tarefa de outra forma, diga isso no **Chat** dela. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não for possível mudar algo, como uma data de vencimento, ela avisa.

Em **…**:

- **Passar…**: encaminhe a tarefa para uma pessoa da equipe, para [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta seguindo uma frequência](recurring.md).
- **Cuidar disso**: passe adiante o resultado completo, não apenas esta etapa. Explique como é um bom resultado e quais são seus limites. Sua Machine planeja, prepara tarefas e faz follow-up até atingir o objetivo ou você interromper. Você ainda aprova cada envio. Consulte [Objetivos](dashboard.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Ou peça isso no chat, como "Mude o nome para…". O título continua como você definiu.

**Reabrir** traz de volta uma tarefa encerrada. Ela também volta automaticamente quando algo novo acontece, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece na lista como nova. A conversa continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento indicados na conta. Contas pagas automaticamente, como por débito automático ou cartão salvo, não viram tarefas. Quando um e-mail posterior informa que a conta foi paga, como uma confirmação do remetente, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só era importante até determinado horário, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não precisa mais". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou de um repasse aparecer como pronto, sua Machine verifica seus chats recentes com as pessoas envolvidas, inclusive chats em grupo, e espera o Slack ler as mensagens. Quando uma mensagem posterior mostra que a tarefa já foi resolvida, como quando alguém foi consultado e aceitou, ela é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escreveu na mesma conversa depois que seu rascunho foi criado, **Enviar** fica bloqueado: "Não enviado: há uma nova mensagem no thread". A tarefa mostra a mensagem, com **Ler** e **Refazer para esta mensagem**. Uma resposta enviada por **Ler** conta para a mesma tarefa. Pressione **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa transferida para outro local ou uma reserva cancelada, The Machine atualiza as tarefas. Se a tarefa ainda for necessária, ela segue o novo plano. Se não houver mais nada a fazer, ela vai para **Feito / descartado** como "Não precisa", o chat informa "Atualização:" e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, aparece uma dica rápida sobre as principais ações: **Pedir mudanças** e **Não precisa**, e sobre como nada é enviado até você tocar em **Enviar**. A dica desaparece de vez quando você usa o botão ou toca em ×.

No seu primeiro dia, uma mensagem de boas-vindas aparece no topo de Tarefas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa o status, o prazo, a frequência, as pessoas envolvidas, a organização quando houver uma (não apenas porque alguém trabalha nela), o projeto, a indicação Pessoal quando você vê todas as tarefas e quando a tarefa chegou. Toque no nome de uma pessoa para abrir a página dela no Graph.

O fato de você ter criado a tarefa, sua área e toda a frequência ficam em **Detalhes**. Enquanto The Machine ainda estiver trabalhando na tarefa, como em "Preparando…" ou "Escrevendo 3 follow-ups…", um pequeno ponto ao lado das palavras pulsa suavemente. Ele fica parado se seu dispositivo estiver configurado para reduzir movimentos.

Um resumo ou rascunho mais longo mostra as primeiras linhas e termina com "…". **Mostrar mais** abre o restante.

Os nomes de pessoas e organizações mostram uma foto ou logotipo, se houver um no Graph. Caso contrário, mostram as iniciais. Um logotipo que não ficaria legível nesse tamanho, como texto branco em fundo transparente ou um nome muito largo, também aparece como uma inicial.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail. Nenhuma mensagem desde então." Ela aparece quando a última conversa com a pessoa é antiga ou não teve resposta e menciona canais que não estão conectados, como o WhatsApp. Sua Machine diz o que não sabe em vez de adivinhar.

Quando a tarefa menciona um canal que não está conectado, **Conectar**, ao lado dele, abre a conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título, e mostra abaixo como terminou, por exemplo: "Feito: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta identifica a mensagem de origem, com o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat pode ser respondido no próprio chat, pela caixa de texto, e um e-mail aparece como thread, com **Responder** abaixo. O rascunho mostra o logotipo do destino para você saber logo se é uma resposta no Slack ou um e-mail.

Quando o rascunho se baseia na contribuição de alguém em outro lugar, como uma sugestão de uma pessoa da equipe no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas seguintes. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa são marcadas como "Esta tarefa" e aparecem abertas na visualização, no chat e no thread de e-mail. **Mostrar mensagens anteriores** ou rolar para cima mostra mensagens mais antigas. Em um e-mail, o restante do thread fica recolhido acima e abaixo da mensagem. **Voltar para a tarefa**, com uma seta para voltar no menu **⋮**, fecha a conversa e mostra a tarefa.

Em uma conversa por e-mail ou WhatsApp, use o clipe, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Consulte [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a conversa na mesma mensagem. Use o botão Voltar do navegador para voltar à tarefa.

Em um e-mail em texto simples, as mensagens anteriores citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque para ver as mensagens. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e role o e-mail enquanto as imagens ainda estão carregando.

Consulte [Caixa de entrada](inbox.md#open-and-reply) para ver como são exibidos títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem também abre da mesma forma pela pesquisa, pelo Graph, pelas respostas do Ask ou pela última verificação. Ela aparece marcada como "Esta mensagem" (ou "Mensagens novas").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail que recebeu a mensagem. No Android, abre no app do Gmail se ele estiver instalado.

**Detalhes** de um e-mail mostra apenas o que não aparece no cabeçalho, como endereços completos em Cc, Bcc ou outro endereço de resposta. Se não houver mais nada para mostrar, a seção fica vazia.

Uma resposta em um thread do Slack também mostra o que foi dito antes do início do thread. **Abrir no Slack** ou abrir no próprio app da mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área (toque em um deles para mudar), a frequência, quando a tarefa chegou e quem a criou, sua última observação e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída aparece de forma compacta. A mensagem de origem fica em **Detalhes**.

Os valores exibidos em caixas de código têm um botão **Copiar**. Se a tarefa estiver recolhida, toque em **Mostrar mais** primeiro. Copiar coloca apenas o valor na área de transferência, com as quebras de linha.

Uma tarefa "Aguardando" tem um link para sua última mensagem para a pessoa, aquela cuja resposta você está esperando: "E-mail para Pat · ter.".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, ela vai para a área adequada, de acordo com quem ou com o que está relacionada. Ela também encontra o e-mail ao qual a tarefa dá follow-up, mesmo que seja antigo.

Se você fechar o formulário antes de adicionar a tarefa, o texto e as opções escolhidas estarão lá na próxima vez. Os arquivos não são mantidos. **Descartar** na mensagem remove o conteúdo.

- **Prazo**: digite um dia ou horário, como "amanhã", "próxima sexta", "3 nov", "14h" ou "daqui a 2 horas", também no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta seguindo uma frequência. Consulte [Tarefas recorrentes](recurring.md).
- **Pessoa**: associe as pessoas ou empresas relacionadas, até 5.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa: um e-mail, mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que The Machine tenha. Pesquise pelo texto ou pelo remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado tira uma foto. Até 5 arquivos, como no chat (consulte [Adicionar arquivos](card-chat.md#add-files)). × remove um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche os detalhes da tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho grande.
