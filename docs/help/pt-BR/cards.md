---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para você aprovar. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 351a064abe034536
---
Sua Machine lê tudo o que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

Um chat que você já respondeu, uma conversa de suporte que sua equipe está cuidando ou uma proposta que ninguém pediu geralmente não aparece na sua lista.

## Onde ficam as tarefas

A página **Tarefas** organiza tudo assim:

- **Feito agora**: no topo, uma última etapa que você confirmou, como o envio de um formulário ou a resolução de um problema enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo o que está esperando por você, começando pelo que vence até amanhã. Cada tarefa indica **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (ela precisa primeiro da sua decisão ou resposta; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, aparece uma linha abaixo do título explicando o que falta), **Preparando…** (sua Machine está trabalhando nisso) ou, no caso de um resumo de reunião ou do resumo diário, uma linha indicando que é só para ler, sem nenhuma ação (**Feito** tira da lista).
- **Mais antigos**: tarefas recolhidas que não recebem novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cuja próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta a **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, começando pelas mais recentes, com o momento em que foram concluídas, como “Feito há 5 minutos”. As tarefas que parecem já estar concluídas aparecem como **Parece feito**.

Às vezes, uma tarefa preparada traz uma observação curta sobre uma decisão da sua Machine, como o motivo de ter escolhido outro horário. Toque na observação para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm observação. Ela usa fontes da área da própria tarefa e não inclui fontes mantidas em privado.

Depois que você envia algo, uma observação curta informa para onde a tarefa foi, como “Enviado. Movido para Feito.” ou “Enviado. Movido para Mais tarde até seg.”. Uma resposta que só promete fazer o trabalho, como “Vou enviar até terça-feira”, mantém a tarefa aberta: “Enviado. Mantido em aberto.” **Abrir** leva você até ela. A busca encontra tarefas pelo título ou pela pessoa para quem foram enviadas, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas da sua Fleet, em seguida os follow-ups de um quadro e, por fim, o restante. Em cada grupo, as mais recentes aparecem primeiro. A tarefa mantém o lugar enquanto sua Machine a prepara e quando é concluída: só o marcador muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã aparece primeiro; o restante vem em ordem das mais recentes. A barra lateral mantém a mesma ordem.

Depois do que vence em breve, vêm as tarefas mais importantes. As que estão perdendo a relevância ficam por último. Sua Machine avalia isso com base no que já sabe: a importância, uma promessa que você fez, um prazo nesta semana, o quanto você é próximo das pessoas e se esperar piora a situação ou a torna menos relevante. Não é preciso configurar nada, e não há custo extra de IA.

Com os [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um sinal de que o trabalho foi concluído. Enquanto a tarefa continuar aberta, **Reabrir** coloca ela de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que algo foi concluído, a tarefa é encerrada automaticamente depois de um dia, com **Desfazer**. Caso contrário, ela espera você tocar em **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi concluído antes da primeira notificação programada, a tarefa será encerrada com **Desfazer** e a notificação será cancelada.

Uma tarefa que só precisa de uma resposta é encerrada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou no Slack. Um emoji sozinho ou uma resposta dizendo que há um arquivo anexado quando não há nenhum não encerra a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example no lugar de sam@acmecorp.example, a tarefa deixa isso claro: “Esta não é Sam Lee.” Ela identifica a pessoa pelo próprio endereço, nunca pelo nome usado por ela. Sua Machine confirma a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda está esperando outra pessoa, como uma revisão ou uma resposta, mostra **Aguardando:** e a etapa pendente. Ela fica recolhida em **Aguardando outras pessoas**, acima de Volta mais tarde, até uma nova mensagem trazê-la de volta. O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio dia do prazo se ele for mais tarde naquele dia, ou na manhã seguinte se o prazo já tiver passado. Ela informa de quem ainda está esperando uma resposta.

Quando a tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem indicar que o resultado chegou. Então, é encerrada automaticamente com o resultado e **Desfazer**. Se nada chegar até a hora de cobrar, ela volta com **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, diga isso no chat.

Antes de encerrar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa se tudo estiver de acordo e informa o que verificou. Se algo estiver diferente, se a outra pessoa não tiver esperado sua aprovação ou se a sua parte da troca ainda estiver em aberto, a tarefa volta e explica o motivo.

Quando a resposta da outra pessoa já está em outra tarefa, como uma resposta a uma mensagem enviada a ela, a tarefa que estava aguardando é encerrada e aponta para a outra, com **Desfazer**, para que uma resposta gere apenas uma tarefa.

Quando o resultado vai aparecer em uma página pública da internet mencionada nas mensagens, como um artigo que vai listar você, sua Machine acessa essa página na hora de cobrar a pessoa. Se o resultado estiver lá e não estava quando a tarefa começou a aguardar, ela é conferida da mesma forma antes de a tarefa ser encerrada. Sua Machine só lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado ainda não estiver na página e o prazo não tiver chegado, sua Machine acessa a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com “Verificado” ou “Não foi possível abrir” e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as novidades apareçam primeiro quando você voltar depois de alguns dias. Não há novidades quando não chega nenhuma mensagem nova e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só abrir a tarefa não conta.

Tarefas urgentes, que vencem em breve ou com um envio em andamento continuam em Para você. O mesmo vale para as importantes, as que pioram se você esperar, as que você prometeu fazer e as que ajudam em um objetivo, a menos que estejam perdendo a relevância. **Descartar tudo** marca todas as tarefas de Mais antigos como desnecessárias depois de uma confirmação, assim como **Não precisa** faz com uma tarefa por vez, com **Desfazer**. Se uma tarefa receber uma novidade, ela volta para Para você.

Uma tarefa que ninguém acessou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com **Desfazer**. **Manter** mantém a tarefa, e ela não pergunta de novo. Se você não responder por mais uma semana, ela será recolhida em Volta mais tarde, e deixará de ser contabilizada no ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem nada em aberto pode gerar uma tarefa com uma próxima etapa específica, no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa com a lista vazia. Enquanto verifica as fontes, ela desperta e avisa. Se uma verificação falhou ou está atrasada, a linha informa isso e mostra **Verificar agora**.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou apenas um tipo. Seu celular e computador mostram a mesma opção selecionada. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta para a lista completa. Um alerta sobre a própria Machine, como uma peça que fica reiniciando, não é Trabalho nem Pessoal e aparece apenas em Todos.

A linha no topo da lista também permite alternar direto para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o último resumo da manhã ou do fim do dia e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo novamente e use **Copiar** para colar onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica disponível em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, a linha mostra **Hoje até agora**: o que foi concluído hoje e o que ainda está em aberto, em Trabalho e Pessoal ou apenas na opção que você selecionou.

Uma tarefa de projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto** em **Detalhes** permite mudar o projeto ou removê-lo. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área** em **Detalhes** move a tarefa para a outra área. As fontes que ela pode ler e de onde pode enviar mensagens também mudam. **Desfazer** na observação move a tarefa de volta.

Quando uma tarefa precisa da outra área para continuar e todas as mensagens de origem estão lá, ela é movida automaticamente para essa área e continua. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar nela. Uma tarefa que você adicionou sem escolher Trabalho ou Pessoal é movida automaticamente assim que sua Machine encontra a área certa. Até lá, ela não aparece em Trabalho nem em Pessoal e fica privada.

Uma tarefa sempre pode ler as mensagens que deram origem a ela. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa, e uma tarefa sobre a sua vida pessoal, como uma mensagem da família enviada para o seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega a uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) sobre trabalho, é Trabalho desde o início.

Uma tarefa que você mesmo moveu ou criou fica sempre onde você a colocou. Trabalho ou Pessoal determina onde a tarefa aparece e com quem é compartilhada, nunca para onde ela responde: a resposta sempre vai para a conversa de origem, mesmo depois de uma mudança de área, a menos que você escolha outra opção.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho em que o e-mail chegou e nunca aparece em um Fleet de Trabalho ou no Graph da equipe.

Quando há duas ou mais tarefas esperando, **Percorrer** no cabeçalho de Para você passa por elas uma de cada vez, na ordem da lista, mostrando cada rascunho completo, com **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar** e **Pular**.

**Feito** marca a tarefa como concluída e passa para a próxima, com Desfazer. No computador, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como concluída, `S` adia, `→` pula e Esc interrompe. O cabeçalho informa quanto tempo elas levam no seu ritmo, como “cerca de 2 min”.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. Ela então mostra **Reescrevendo…** com as suas palavras, e Enter passa para a próxima enquanto o texto é reescrito. Quando o novo rascunho fica pronto, a tarefa volta no fim da sequência, marcada como **Novo rascunho**.

Se houver uma sugestão de edição abaixo da caixa, toque nela para pedir essa mudança na hora.

Uma tarefa que faz uma pergunta também entra na sequência: **Responder** permite enviar sua resposta. Tarefas que ainda estão sendo preparadas entram assim que ficam prontas. No fim, a sequência mostra o que foi enviado ou encerrado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, de dia e de noite. As mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica o que chegou quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está esperando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas: as mensagens novas ainda são lidas e guardadas, e todas são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Verificações, em Conexões, aparece “Pausada durante a noite. Atualiza às 06:30”. Clique, digite ou role a tela no app, escreva no chat ou toque em uma tarefa durante a noite para retomar as verificações normalmente, até você ficar uma hora sem usar o app. **Verificar agora** sempre faz uma verificação na hora.

**Verificar agora** lê todas as fontes na hora. Se não houver tarefas abertas, toque na linha da sua Machine para ver **Detalhes**, que abre Verificações em Conexões. Se houver tarefas abertas, a opção fica no topo da tela no computador. Uma linha curta aparece ali apenas enquanto uma verificação está em andamento ou quando ela falha ou atrasa. Você também pode perguntar no chat.

LinkedIn, X e Salesflare têm seu próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, aparece uma linha acima das tarefas com o que foi encontrado em todas as fontes lidas, como “13 mensagens verificadas às 16:11 · nenhuma tarefa nova” ou “· 2 tarefas novas”. Ela mostra apenas o resultado dessa verificação: as tarefas que já estavam na sua lista continuam aguardando. Quando uma tarefa nova fica esperando o melhor momento, como o resumo da manhã, a linha informa até quando: “1 tarefa aguardando até amanhã às 08:30”.

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras, e a tarefa criada ou o motivo de nada precisar ser feito, como “Você só estava em cópia; uma pessoa da equipe está respondendo” ou “Reunião já marcada para quinta-feira”. Uma conversa não mostra o motivo quando a verificação encontrou apenas uma justificativa vaga. Toque em uma para ler a mensagem e o que foi dito ao redor dela.

As 10 primeiras aparecem de início. Toque abaixo delas para ver as demais. Um número depois de um nome, como (3), indica quantas mensagens novas aquele chat tem. Uma notificação do Android sobre uma mensagem que já está na lista aparece apenas uma vez. A linha fica visível por 12 horas após a verificação.

Ela contabiliza apenas os e-mails enviados para você. Suas respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os e-mails da The Machine para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convites são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra para onde vai uma mensagem de chat. Se for um grupo, isso aparece primeiro, junto com o nome e o tamanho, como “Grupo do WhatsApp · Equipe · 5 pessoas”. Uma conversa em um canal do Slack mostra o canal em **Onde**. Em um chat privado, aparece a pessoa.

Quando uma tarefa está vinculada a uma conversa da [Caixa de entrada](inbox.md), adiá-la também adia a conversa. Marcar a última tarefa aberta como concluída também conclui a conversa. Reabrir a tarefa ou tirar o adiamento faz a conversa voltar.

**Pedir mudanças** informa o que alterar: como fazer a tarefa ou, quando o rascunho estiver pronto, o que mudar nele. Se você deixar o texto pela metade, ele estará lá quando voltar; **Cancelar** descarta o que você escreveu.

Um rascunho preparado pode oferecer **Outra abordagem** logo abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Veja [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, o botão aparece junto com os outros quando todos cabem em uma linha. No celular, fica visível em uma tarefa pronta sem rascunho ou que faz uma pergunta. Caso contrário, fica no topo de **…**. A tarefa sai da lista na hora, com **Desfazer** na mensagem. Dispense a mensagem com um gesto ou arraste-a com o mouse para fechá-la antes. A alteração é mantida.

Você resolveu a tarefa em outro lugar, como respondendo no Gmail ou Slack ou participando de uma reunião? Durante um dia após **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seu e-mail ou mensagem de chat para as pessoas envolvidas ou uma reunião com elas da qual você participou, nas contas da área de Trabalho ou Pessoal. Essa informação não aparece na tarefa. Ela faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa associação.

Para concluir a tarefa de outra forma, diga como no **Chat** da tarefa. A resposta informa apenas o que mudou, como o adiamento e até quando. Se ela não puder alterar algo, como a data de vencimento, vai avisar.

Em **…**:

- **Passar…**: atribua a tarefa a uma pessoa da equipe, ao [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta com uma frequência definida](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome** em **Detalhes** para renomear a tarefa, ou peça isso no chat, como “Mude o nome para…”. O título que você escolher será mantido.

**Reabrir** traz de volta uma tarefa encerrada. Ela também volta automaticamente quando algo novo acontece, como uma nova mensagem da outra pessoa, mas não quando você mesmo responde. A tarefa informa quando voltou e aparece na lista como nova. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como um débito automático ou uma cobrança em um cartão cadastrado, não viram tarefa. Quando um e-mail posterior confirmar o pagamento, por exemplo, o remetente avisar que recebeu, a tarefa será encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só faz sentido até um horário definido, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** como “Não precisa mais”. **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou de um repasse para outra pessoa aparecer como pronto, sua Machine verifica seus chats recentes com as pessoas envolvidas, inclusive os de grupo, e espera o Slack ler as mensagens. Se uma mensagem posterior mostrar que a tarefa já foi concluída, como quando alguém recebeu um pedido e respondeu que sim, ela será encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** fica bloqueado: “Não enviado: há uma mensagem nova na conversa”. A tarefa mostra a mensagem, com **Ler** e **Refazer para esta mensagem**. Toque em **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa que foi para outro local ou uma reserva que foi cancelada, The Machine atualiza as tarefas. Uma tarefa que ainda é necessária acompanha os novos planos. Se não houver mais nada a fazer, ela vai para **Feito / descartado** como “Não precisa”, o chat mostra “Atualizado:” e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas suas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**, e explica que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez quando você usa o botão correspondente ou toca em ×.

No seu primeiro dia, o topo de Tarefas dá as boas-vindas e informa quem está esperando há mais tempo pela sua resposta. Essa resposta é preparada primeiro para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem ou do que se trata, a organização quando relevante, o projeto, se é Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

O nome e a organização mostram uma foto ou um logotipo se houver um no Graph; caso contrário, mostram as iniciais. Se um logotipo não ficar legível nesse tamanho, como um branco em fundo transparente ou um logotipo horizontal com o nome, as iniciais também aparecem.

Às vezes, uma linha discreta informa o que não se sabe, como “Último contato há 12 dias por e-mail; nenhuma novidade desde então”. Ela aparece quando a última conversa com essa pessoa é antiga ou não teve resposta, e cita canais que não estão conectados, como o WhatsApp. Sua Machine diz o que não sabe em vez de adivinhar.

Quando a linha cita um canal que não está conectado, **Conectar** ao lado dele abre essa conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título e mostra abaixo como terminou, como “Concluído: Sam assinou na terça-feira”.

Acima do rascunho, uma linha discreta identifica a mensagem de origem e mostra o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder como se estivesse no próprio app de chat, com o campo de texto, ou um e-mail aberto como conversa, com **Responder** logo abaixo. O rascunho mostra o logotipo do destino para você ver de imediato se está respondendo no Slack ou por e-mail.

Quando o rascunho usa uma informação enviada por alguém em outro lugar, como uma sugestão de uma pessoa da equipe no Slack, uma linha indica isso, como “Com base na mensagem de Sam em #ops”. Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma única conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela que originou a tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa aparecem marcadas como “Esta tarefa” e abertas, tanto no chat quanto na conversa de e-mail. **Mostrar mensagens anteriores** ou rolar para cima mostra as mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo da mensagem. **Voltar para a tarefa**, no menu **⋮** e identificado por uma seta para trás, fecha a conversa e mostra a tarefa.

Em uma conversa de e-mail ou WhatsApp, use o clipe, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na sua Caixa de entrada, **Abrir na Caixa de entrada** no menu **⋮** abre a conversa na mesma mensagem. Use o botão Voltar do navegador para retornar à tarefa.

Em um e-mail de texto simples, as mensagens anteriores citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque ali para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e role o e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem também abre da mesma forma pela busca, pelo Graph, pelas respostas do Ask ou pela última verificação, marcada como “Esta mensagem” (ou “Mensagens novas”).

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, ele abre no app do Gmail, se você tiver o app instalado.

**Detalhes** de um e-mail mostra apenas o que não aparece no cabeçalho, como os endereços completos de Cc, Bcc ou um endereço diferente para respostas. Se não houver mais nada para mostrar, essa opção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes de a conversa começar. **Abrir no Slack** ou o app original da mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em uma dessas opções para mudar), sua última observação e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída fica resumida; a mensagem de origem aparece em **Detalhes**.

Uma tarefa “Aguardando” vincula a última mensagem que você enviou à outra pessoa com aquela por que está esperando: “E-mail para Pat · ter”.

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, ela vai para a área certa, com base em quem e no que diz respeito. Ela também encontra o e-mail relacionado ao follow-up, mesmo que seja antigo.

Se você fechar a tarefa antes de adicioná-la, o texto e as opções escolhidas estarão lá quando voltar. Os arquivos não serão mantidos. **Descartar** na mensagem remove tudo.

- **Prazo**: digite uma data ou horário, como “amanhã”, “próxima sex.”, “3 nov.”, “14h” ou “daqui a 2 horas”, também no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta com uma frequência definida. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: associe as pessoas ou empresas envolvidas, até 5.
- Ícone de mensagem: anexe a mensagem relacionada, como um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que The Machine tenha. Pesquise por texto ou remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, use a câmera ao lado para tirar uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já são suficientes: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como imagem pequena. Toque nela para ver em tamanho real.
