---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber seu ok. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 535edd221e88a5a2
---
Sua Machine lê tudo o que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

Um chat que você já respondeu, uma conversa com o suporte que sua equipe está cuidando ou uma proposta que ninguém pediu geralmente não aparece na sua lista.

## Onde ficam as tarefas

A página **Tarefas** agrupa as tarefas:

- **Feito agora**: no topo, uma última etapa que você confirmou, como um formulário ou problema, foi concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e seu celular também recebe uma notificação.
- **Para você**: tudo o que está esperando por você, começando pelo que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (ela precisa primeiro da sua decisão ou resposta; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, para um resumo de reunião ou o resumo diário, uma linha dizendo que é só para ler, sem nada a fazer (**Feito** a remove).
- **Mais antigos**: tarefas recolhidas, sem novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta a **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Consulte [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com a hora em que foram concluídas, como "Feito há 5 minutos". Tarefas que parecem já estar concluídas aparecem como **Parece feito**.

Às vezes, uma tarefa preparada tem uma observação breve sobre uma escolha da sua Machine, como o motivo de ter escolhido outro horário. Toque na observação para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm observação. Ela usa fontes da própria área da tarefa e não inclui fontes mantidas em sigilo.

Depois que você envia, uma observação breve diz para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Uma resposta que apenas promete fazer o trabalho, como "Envio até terça", mantém a tarefa aberta: "Enviado. Mantido em aberto." **Abrir** leva você até ela. A busca encontra uma tarefa pelo título ou pelo destinatário, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, os follow-ups de um quadro e, por fim, o restante. Dentro de cada grupo, as tarefas mais recentes aparecem primeiro. Uma tarefa mantém a posição enquanto sua Machine a prepara e quando é concluída: só o indicador muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã aparece primeiro, e o restante fica em ordem da tarefa mais recente para a mais antiga. A barra lateral mantém a mesma ordem.

Logo depois do que vence em breve, vêm as tarefas mais importantes. As que estão perdendo a relevância ficam por último. Sua Machine avalia isso com base no que já sabe: o quanto algo importa, uma promessa que você fez, um prazo nesta semana, sua proximidade com as pessoas e se esperar torna a situação pior ou menos relevante. Não é preciso configurar nada e não há custo extra de IA.

Com os [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo abaixo.

**Parece feito** significa que sua Machine encontrou um indício de que o trabalho foi concluído. Enquanto a tarefa estiver aberta, **Reabrir** coloca ela de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que a tarefa foi concluída, ela é fechada automaticamente após um dia, com a opção **Desfazer**. Caso contrário, ela aguarda você usar **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi concluído antes do primeiro aviso programado, a tarefa será fechada com a opção **Desfazer**, e o aviso será cancelado.

Uma tarefa que só precisa de uma resposta é fechada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou no Slack. Um emoji sozinho ou uma resposta dizendo que um arquivo está anexado quando não está não fecha a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example em vez de sam@acmecorp.example, a tarefa deixa isso claro: "Esta pessoa não é Sam Lee." Ela mostra a pessoa pelo próprio endereço, nunca pelo nome que ela usou. Sua Machine verifica esse tipo de mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou resposta, mostra **Aguardando:** essa etapa. Ela fica em **Aguardando outras pessoas**, recolhida acima de Volta mais tarde, até uma nova mensagem trazê-la de volta. O mesmo acontece depois que você faz uma pergunta: ela volta na manhã anterior ao prazo, no próprio prazo se ele for mais tarde naquele dia ou na manhã seguinte, se o prazo já tiver passado, e indica quem ainda precisa responder.

Quando uma tarefa depende de um resultado entregue por outra pessoa, como um contrato assinado, **Detalhes** mostra **Concluído quando**. Enviar sua parte não fecha a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Depois, fecha automaticamente com o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, a tarefa volta com **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, diga isso no chat.

Antes de fechar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só fecha quando os dois correspondem e informa o que verificou. Se algo estiver diferente, se a pessoa não tiver esperado seu ok ou se a sua parte de uma troca ainda estiver pendente, a tarefa volta e informa o motivo.

Quando a resposta da outra pessoa já estiver em outra tarefa, como uma resposta a ela, a tarefa que estava aguardando é fechada e aponta para a outra, com a opção **Desfazer**, para que uma resposta corresponda a uma única tarefa.

Quando o resultado aparecer em uma página pública da web mencionada nas mensagens, como um artigo em que seu nome será listado, sua Machine lê essa página na hora de cobrar a pessoa. Se o resultado estiver na página e não estava lá quando a tarefa começou a aguardar, ela também é verificada antes do fechamento. Sua Machine só lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado não estiver na página e o prazo ainda não tiver chegado, sua Machine lê a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com a indicação "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana passa de Para você para **Mais antigos**, para que as tarefas novas apareçam primeiro depois de alguns dias fora. Não há novidades quando não chega uma mensagem nova e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Apenas abrir a tarefa não conta.

Tarefas urgentes, que vencem em breve ou com um envio a caminho continuam em Para você. O mesmo vale para as importantes, as que pioram se você esperar, as que você prometeu fazer e as que ajudam um objetivo, a menos que estejam perdendo a relevância. **Descartar tudo** marca todas as tarefas de Mais antigos como desnecessárias depois de uma confirmação, assim como **Não precisa** faz com uma tarefa de cada vez, com a opção **Desfazer**. Uma novidade em uma tarefa faz com que ela volte para Para você.

Uma tarefa que ninguém tocou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** fecha a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa, e ela não pergunta de novo. Se não houver resposta por mais uma semana, a tarefa é recolhida em Volta mais tarde, e deixa de ser contada no ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem tarefas abertas pode receber uma tarefa com uma próxima etapa específica, até três por semana. Consulte [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa com a lista vazia. Enquanto verifica, ela desperta e avisa. Se uma verificação falhou ou está atrasada, a linha informa isso, com **Verificar agora** logo abaixo.

**Todos**, **Trabalho** e **Pessoal**, no topo da barra lateral, mostram todas as tarefas ou apenas um tipo. Seu celular e computador mostram a mesma opção. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta para todas as tarefas. Um alerta sobre a própria Machine, como uma parte que fica reiniciando, não é de Trabalho nem Pessoal e aparece apenas em Todos.

A linha no topo da lista também leva direto à outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do seu último resumo da manhã ou do fim do dia e o que ele contou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo novamente, com **Copiar** para colar onde quiser. Depois que você abre o resumo ou toca no **×**, ele aparece em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que continua aberto, em Trabalho e Pessoal ou apenas na área selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite mudar o projeto ou removê-lo. Consulte [Tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para sua outra área. O que ela pode ler e enviar também muda com ela. **Desfazer**, na observação, move a tarefa de volta.

Quando uma tarefa precisa da sua outra área para continuar e todas as mensagens de origem estão nessa área, ela é movida para lá automaticamente e continua. Caso contrário, aparece **Mover para Trabalho**, e nada é movido até você tocar nessa opção. Uma tarefa que você criou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine identifica a área correta. Até lá, ela não aparece em Trabalho nem em Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de que veio. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de trabalho que você identificou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa. Uma tarefa sobre sua vida pessoal, como uma mensagem de um familiar para seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega a uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) relacionada ao trabalho, é de Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área sempre fica onde você a colocou. Trabalho ou Pessoal define onde a tarefa aparece e com quem é compartilhada, nunca o local de onde ela responde: uma resposta sempre vai para onde está a conversa, mesmo depois de uma mudança, a menos que você escolha outra opção.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho em que o e-mail chegou, e nunca aparece em um Fleet de Trabalho ou no Graph da equipe.

Quando há duas ou mais tarefas aguardando, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista, com o rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar** e **Pular**.

Feito marca a tarefa como concluída e avança, com a opção Desfazer. No computador, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como concluída, `S` adia, `→` pula e Esc interrompe. O cabeçalho informa quanto tempo as tarefas levam no seu ritmo, como "cerca de 2 min".

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. A tarefa mostra **Reescrevendo…** com suas palavras, e Enter avança enquanto o texto é reescrito. Quando o novo rascunho fica pronto, ele volta no fim da sequência, marcado como **Novo rascunho**.

Se houver uma sugestão de edição abaixo da caixa, toque nela para pedir essa mudança na hora.

Uma tarefa que faz uma pergunta para você também entra na sequência: **Responder** envia sua resposta. Tarefas que ainda estão sendo preparadas entram quando ficam prontas. No fim, a sequência conta o que foi enviado ou fechado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Novas mensagens do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica o que chegou assim que há 40 mensagens esperando ou quando a mensagem mais antiga de alguém está esperando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, das 00:00 às 06:30, as verificações são pausadas: as novas mensagens continuam sendo lidas e armazenadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, Verificações mostra "Pausadas durante a noite, atualização às 06:30". Se você clicar, digitar ou rolar o app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações voltam a funcionar normalmente até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação na hora.

**Verificar agora** lê todas as fontes na hora. Se não houver tarefas abertas, toque na linha da sua Machine para ver a opção, com **Detalhes**, que abre Verificações em Conexões. Se houver tarefas abertas, a opção fica no topo da tela no computador. Uma linha breve aparece ali apenas durante uma verificação ou quando ela falha ou atrasa. Você também pode pedir isso no chat.

LinkedIn, X e Salesflare têm seu próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, aparece uma linha acima das tarefas com o que ela encontrou em todas as fontes lidas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". A linha mostra apenas o resultado dessa verificação: as tarefas que já estavam na sua lista continuam como estavam. Quando uma tarefa nova fica aguardando até um momento mais adequado, como o resumo da manhã, a linha informa até quando: "1 tarefa aguardando até amanhã às 08:30".

Toque na linha para ver cada conversa por e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras, e a nova tarefa ou o motivo para não criar uma, como "Você estava em cópia, um colega está respondendo" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra motivo quando a verificação deu apenas uma explicação vaga. Toque em uma delas para ler a mensagem e o que foi dito ao redor.

As primeiras 10 aparecem de início. Toque abaixo delas para ver o restante. Um número depois de um nome, como (3), indica quantas mensagens novas aquele chat tem. Uma notificação do Android sobre uma mensagem que já está na lista aparece uma vez só. A linha fica visível por 12 horas após a verificação.

A contagem inclui apenas os e-mails enviados para você. Suas próprias respostas são lidas para entender o contexto e as promessas, mas não contam como e-mails novos. Os e-mails que a própria The Machine envia para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Consulte [Fazer](do-it.md) e [Adiar](snooze.md).

Quando uma tarefa está vinculada a uma conversa da [Caixa de entrada](inbox.md), adiá-la também adia a conversa. Marcar como concluída a última tarefa aberta também marca a conversa como concluída. Reabrir ou deixar de adiar a tarefa traz a conversa de volta.

**Pedir mudanças** informa o que mudar: como fazer ou, quando o rascunho estiver pronto, o que mudar nele. Se você deixar o texto pela metade, ele estará lá quando voltar. **Cancelar** descarta o texto.

Um rascunho preparado pode mostrar **Outra abordagem** logo abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Consulte [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, fica junto com os outros botões quando cabe na mesma linha. No celular, fica à vista em uma tarefa pronta sem rascunho ou que faz uma pergunta; caso contrário, aparece no topo de **…**. A tarefa sai da lista na hora, com a opção **Desfazer** na mensagem. Dispense a mensagem com um gesto ou arraste-a com o mouse para fechá-la mais rápido. A alteração fica salva.

Você resolveu de outra forma, como respondendo no Gmail ou no Slack, ou participando de uma reunião? Durante um dia após **Marcar como feito**, sua Machine vincula à tarefa o que você fez em outro lugar: seu próprio e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas de que você participou, nas contas da área de Trabalho ou Pessoal. Isso não aparece na tarefa. Faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa informação.

Para concluir a tarefa de outra forma, diga como no **Chat** dela. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não foi possível mudar algo, como uma data de vencimento, ela avisa.

Em **…**:

- **Passar…**: atribua a tarefa a um colega, ao [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta em um ritmo definido](recurring.md).
- **Não precisa**: a tarefa desaparece. Você pode escolher um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir isso no chat dela, como "Renomeie para…". O título escolhido permanece.

**Reabrir** traz uma tarefa fechada de volta. Ela também volta automaticamente quando algo novo acontece, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece como nova na lista. O chat continua de onde parou, mesmo depois de várias semanas.

Uma conta que você ainda precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como débito automático ou cartão cadastrado, não viram tarefa. Quando um e-mail posterior mostrar que ela foi paga, como uma confirmação do remetente, a tarefa será fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só fazia sentido até determinado horário, como uma confirmação antes de uma reunião, fecha automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não é mais necessário". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou de um repasse para alguém aparecer como pronto, sua Machine verifica seus chats recentes com as pessoas envolvidas, inclusive chats em grupo, e aguarda o Slack lê-los. Quando uma mensagem posterior mostra que a tarefa já foi concluída, como quando alguém foi consultado e aceitou, ela fecha automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois da criação do rascunho, **Enviar** fica bloqueado: "Não enviado: há uma nova mensagem na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Pressione **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda o plano, como uma festa transferida para outro local ou uma reserva cancelada, The Machine atualiza as tarefas por conta própria. Uma tarefa que ainda é necessária acompanha o novo plano. Uma tarefa que não tem mais nada a fazer vai para **Feito / descartado** como "Não precisa". O chat dela informa "Atualizado:" e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas suas primeiras tarefas, aparece uma dica breve com as principais ações: **Pedir mudanças** e **Não precisa**, além do aviso de que nada é enviado até você pressionar **Enviar**. A dica desaparece de vez quando você usa o botão ou pressiona ×.

No seu primeiro dia, o topo de Tarefas dá as boas-vindas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa quem está envolvido, a organização quando o assunto é sobre ela (nunca apenas porque alguém trabalha nela), o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

Um nome ou uma organização mostra a foto ou o logotipo quando o Graph tem um. Caso contrário, mostra as iniciais. Um logotipo que não ficaria legível nesse tamanho, como letras brancas em um fundo transparente ou um logotipo horizontal, também mostra as iniciais.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail; nada desde então." Ela aparece quando o último contato com a pessoa é antigo ou ainda não teve resposta e menciona canais que não estão conectados, como WhatsApp. Sua Machine diz o que não sabe em vez de adivinhar.

Quando a tarefa menciona um canal que não está conectado, **Conectar**, ao lado dele, abre essa conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título, com a forma como foi concluída logo abaixo, como "Feito: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta indica a mensagem de origem, com o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder diretamente, com o campo de texto, ou um e-mail na conversa, com **Responder** logo abaixo. O rascunho mostra o logotipo do destino para você ver de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho se baseia na contribuição de alguém em outro lugar, como uma sugestão de um colega no Slack, uma linha informa isso, como "Com base em Sam em #ops". Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa são marcadas como "Esta tarefa" e abertas na visualização, no chat ou na conversa de e-mail. **Mostrar mensagens anteriores**, ou rolar para cima, adiciona mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo dele. **Voltar para a tarefa**, com uma seta para trás no menu **⋮**, fecha a conversa e mostra a tarefa.

Em uma conversa por e-mail ou WhatsApp, use o clipe, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Consulte [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a conversa na mesma mensagem. Use o botão Voltar do navegador para retornar à tarefa.

Em um e-mail de texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Pressione para vê-las. Links e endereços aparecem como links, nunca como texto `<mailto:…>` sem formatação.

Leia e role pelo e-mail enquanto as imagens ainda estão carregando.

Consulte [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversa, nomes de remetentes e tabelas largas.

Uma mensagem é aberta da mesma forma na busca, no Graph, nas respostas do Ask ou na última verificação, marcada como "Esta mensagem" (ou "Mensagens novas").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, ele abre no app Gmail, se você tiver o app.

**Detalhes** de um e-mail mostra apenas o que não aparece no cabeçalho, como endereços completos em Cc, Bcc ou um endereço de resposta diferente. Se não houver mais nada para mostrar, a seção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes de a conversa começar. **Abrir no Slack** ou abrir no app da própria mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em um deles para alterar), sua última observação e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída continua resumida; a mensagem de origem fica em **Detalhes**.

Uma tarefa "Aguardando" cria um link para sua última mensagem para a pessoa, aquela pela qual você está esperando: "E-mail para Pat · ter.".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não selecionar **Trabalho** ou **Pessoal**, ela vai para a área correta, com base em quem e no que o assunto envolve. Ela também encontra o e-mail relacionado ao follow-up, mesmo que seja antigo.

Se você fechar a janela antes de adicionar a tarefa, o texto e as opções escolhidas estarão lá quando você voltar. Os arquivos não ficam salvos. **Descartar** na mensagem remove tudo.

- **Vence**: digite um dia ou horário, como "amanhã", "próxima sex", "3 nov", "14h" ou "em 2 horas", também no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta em um ritmo definido. Consulte [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa, como um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que The Machine tenha. Pesquise pelo texto ou remetente. Cada resultado mostra de onde veio, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado tira uma foto. Você pode adicionar até 5 arquivos, como no chat (consulte [Adicionar arquivos](card-chat.md#add-files)). × remove um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê ao trabalhar nela. Só os arquivos já bastam: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho real.
