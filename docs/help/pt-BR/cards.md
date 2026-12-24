---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para você aprovar. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: b4247a9e63300256
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

Um chat que você já respondeu, uma conversa de suporte que sua equipe está cuidando ou uma proposta que ninguém pediu geralmente não aparece na sua lista.

## Onde ficam as tarefas

A página **Tarefas** agrupa as tarefas:

- **Feito agora**: no topo, aparece uma etapa final que você confirmou, como um formulário ou problema, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo que está esperando por você, primeiro o que vence até amanhã. Cada tarefa indica **Preparada** (há um rascunho ou resultado pronto, e **Fazer** ou **Enviar** conclui a ação), **Precisa de você** (ela precisa primeiro de uma decisão ou resposta sua; quando o trabalho não pode continuar ou ser usado sem algo que só você pode fornecer, como um preço, uma informação ou uma escolha, há uma linha abaixo do título explicando o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo de reunião ou do resumo diário, uma indicação de que é só para ler, sem nada a fazer (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas que não têm novidades há uma semana (mais abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cuja próxima etapa depende de outra pessoa (mais abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta à pergunta **Ainda precisa?** (mais abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário em que foram concluídas, como "Feito há 5 minutos". Tarefas que parecem já ter sido concluídas recebem a indicação **Parece feito**.

Às vezes, uma tarefa preparada tem uma observação curta sobre uma decisão que sua Machine tomou, como o motivo de ter escolhido outro horário. Toque na observação para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm observação. Ela usa fontes da área da própria tarefa e não inclui fontes mantidas em sigilo.

Depois que você envia, uma observação curta informa para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Se sua resposta precisar ser conferida, a tarefa mostra "Enviado. Verificando se foi concluído…" enquanto sua Machine a lê.

Uma resposta que só promete fazer o trabalho, como "Vou enviar até terça-feira", mantém a tarefa aberta. O aviso de envio explica o motivo. **Abrir** leva você à tarefa. A pesquisa encontra tarefas pelo título ou pela pessoa para quem foram enviadas, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois perguntas da sua Fleet, em seguida follow-ups de um quadro e, por fim, o restante. Dentro de cada grupo, as mais recentes aparecem primeiro. A tarefa mantém o lugar enquanto sua Machine a prepara e quando é concluída: só o status muda. Nos outros grupos abertos, primeiro aparecem as tarefas atrasadas ou que vencem até amanhã, e depois as mais recentes. A barra lateral mantém a mesma ordem.

Logo depois do que vence em breve aparecem as tarefas mais importantes. As que estão perdendo a relevância ficam por último. Sua Machine avalia isso com base no que já sabe: a importância, uma promessa que você fez, um prazo nesta semana, o quanto você é próximo das pessoas e se esperar piora a situação ou a torna menos relevante. Não há nada para configurar nem custo extra de IA.

Com [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um indício de que o trabalho foi concluído. Enquanto a tarefa ainda estiver aberta, **Reabrir** a coloca de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que o trabalho foi concluído, a tarefa é fechada automaticamente depois de um dia, com **Desfazer**. No caso de uma tarefa adiada, esse dia começa quando o adiamento termina. Nos outros casos, ela espera você **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi concluído antes da primeira notificação de uma tarefa, essa notificação não será enviada. Você encontra a tarefa em **Feito / descartado**, com o status **Parece feito**, e ela é fechada automaticamente um dia depois do horário em que a notificação estava prevista.

Uma tarefa que só precisa de uma resposta é fechada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou no Slack. Um emoji sozinho ou uma resposta que diz que um arquivo está anexado quando não está não fecha a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example em vez de sam@acmecorp.example, a tarefa deixa isso claro: "Esta pessoa não é Sam Lee." Ela mostra o endereço verdadeiro, nunca o nome usado pela pessoa. Sua Machine confirma a mensagem com a pessoa do endereço que você já conhece, nunca com quem a enviou.

Uma tarefa que ainda está esperando outra pessoa, como uma revisão ou resposta, indica **Aguardando:** essa etapa. Ela fica em **Aguardando outras pessoas** até uma nova mensagem ou o próximo horário de acompanhamento trazê-la de volta. Para esperar apenas pela resposta da pessoa, peça no chat da tarefa para não enviar lembretes.

Uma tarefa que está esperando uma data fica em **Volta mais tarde** e mostra quando retorna. Se sua Machine prometeu fazer uma verificação, ela verifica nessa data e traz de volta o que encontrou. Veja [Adiar](snooze.md).

O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio prazo se ele for mais tarde no mesmo dia, ou na manhã seguinte se o prazo já tiver passado. Ela informa de quem ainda está esperando e mostra o botão **Escreva uma mensagem de lembrete**: um rascunho curto para você revisar e enviar. O resumo anterior fica em **Detalhes**.

Abra a conversa pela linha da fonte da tarefa para escrever seu próprio lembrete. Quando ele for enviado, a tarefa volta para **Aguardando outras pessoas** até a próxima verificação. Se a resposta era sua responsabilidade, a tarefa pode passar para **Feito** quando a resposta resolver o assunto. Uma resposta que só promete fazer o trabalho mantém a tarefa aberta.

Quando a tarefa depende de um resultado que outra pessoa precisa entregar, como um contrato assinado, **Detalhes** mostra isso em **Concluído quando**. Enviar a sua parte não fecha a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem confirmar o resultado. Então, é fechada automaticamente com o resultado e **Desfazer**. Se nada chegar até a hora de cobrar, ela volta com **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, diga isso no chat.

Antes de fechar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só fecha quando tudo corresponde e informa o que conferiu. Se algo for diferente, se a pessoa tiver ignorado sua aprovação ou se sua parte de uma troca ainda estiver pendente, a tarefa volta e explica o motivo.

Quando a resposta da pessoa já está em outra tarefa, como uma resposta a ela, a tarefa que estava esperando é fechada e aponta para a outra, com **Desfazer**, para que uma resposta gere uma só tarefa.

Quando o resultado aparecer em uma página pública da internet mencionada nas mensagens, como um artigo que vai listar você, sua Machine lê essa página na hora de cobrar. Se o resultado aparecer na página e não aparecia quando a tarefa começou a esperar, ele é conferido da mesma forma antes de a tarefa ser fechada. Sua Machine só lê a página, como qualquer visitante faria, e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver chegado, sua Machine lê a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas recentes apareçam primeiro depois de alguns dias fora. Não há novidades quando a tarefa não recebe mensagens novas nem é atualizada por você, por exemplo, com uma mensagem no chat, uma edição ou um adiamento. Só olhar a tarefa não conta.

Tarefas urgentes, que vencem em breve ou com um envio em andamento continuam em Para você. O mesmo vale para tarefas importantes, que pioram com a espera, que você prometeu fazer e que ajudam um objetivo, a menos que estejam perdendo a relevância. **Descartar tudo** marca todas as tarefas de Mais antigos como não necessárias após uma confirmação, assim como **Não precisa** faz uma por vez, com **Desfazer**. Se algo novo acontecer em uma delas, ela volta para Para você.

Uma tarefa sem atividade por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** fecha a tarefa, com **Desfazer**. **Manter** mantém a tarefa, e ela nunca mais pergunta. Se não houver resposta por mais uma semana, a tarefa é recolhida em Volta mais tarde, e deixa de contar no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma nova mensagem faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem nada em aberto pode gerar uma tarefa com uma próxima etapa específica, no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa com a lista vazia. Enquanto verifica, ela desperta e avisa. Se uma verificação falhar ou atrasar, a linha informa isso e mostra **Verificar agora**.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou apenas um tipo. Seu celular e computador mostram a mesma opção selecionada. Quando Trabalho ou Pessoal estiver selecionado, **Mostrar todas** volta para a lista completa. Um alerta sobre a própria Machine, como uma parte que continua reiniciando, não é Trabalho nem Pessoal e aparece apenas em Todos.

A linha no topo da lista também permite mudar direto para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o resumo mais recente da manhã ou da noite e o que ele contou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo de novo e use **Copiar** para colá-lo onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica visível em todos os seus dispositivos até o próximo resumo.

Quando mais de três itens extras aparecem ali juntos, como o resumo, as etapas de configuração, um marco, uma oferta ou Feito agora, eles são agrupados em uma linha com seus nomes, começando pelo que mais precisa de você. Toque em um nome para abrir o item ou em **Todos** com o número para abrir todos, inclusive os que não couberam na linha. Três itens ou menos aparecem normalmente. Um limite de uso, **Precisa de você** e outros avisos nunca são agrupados.

Se não houver um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que continua em aberto, em Trabalho e Pessoal ou apenas na opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite alterar o projeto ou removê-lo. Veja [tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para sua outra área. O que ela pode ler e enviar também muda com ela. **Desfazer**, na notificação, move a tarefa de volta.

Quando uma tarefa precisa da sua outra área para continuar e todas as mensagens de origem estão nela, ela é movida automaticamente e continua. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar nessa opção. Uma tarefa que você adicionou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine descobre onde ela pertence. Até lá, não aparece como Trabalho nem Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de onde veio. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você identificou como Pessoal conta como Pessoal. E-mails de outra empresa sua ficam nas tarefas dessa empresa. Uma tarefa sobre sua vida pessoal, como uma mensagem da família para seu endereço de trabalho, é Pessoal desde o início.

Trabalhos que chegam a você em uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) sobre trabalho, são Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área sempre fica onde você a deixou. Trabalho ou Pessoal determina onde a tarefa aparece e com quem é compartilhada, nunca para onde ela responde: a resposta sempre vai para a conversa original, mesmo depois de uma mudança, a menos que você escolha outra forma.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho em que o e-mail chegou e nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Quando há duas ou mais tarefas esperando, **Percorrer**, no cabeçalho de Para você, passa por elas uma a uma, na ordem da lista, mostrando cada rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar**, **Não precisa** e **Pular**. No celular, Adiar e Não precisa ficam em **⋯**.

Feito e Não precisa fecham a tarefa e passam para a próxima, com Desfazer. No computador, `O` inicia o percurso, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como feita, `S` adia, `N` marca como não necessária, `→` pula, `←` volta a uma tarefa pulada, `Z` desfaz a ação e Esc encerra. Cada botão mostra seu atalho. O botão informa quanto tempo as tarefas levam no seu ritmo, como "2 min". Nada é enviado sem sua aprovação.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você digitou, e Esc volta para a tarefa. A tarefa mostra **Reescrevendo…** com suas palavras, e Enter passa para a próxima enquanto ela é reescrita. Quando o novo rascunho fica pronto, a tarefa volta no fim do percurso com a indicação **Novo rascunho**.

Se houver uma sugestão de edição abaixo da caixa, toque nela para pedir essa mudança na hora.

Uma tarefa que faz uma pergunta para você também aparece no percurso: **Responder** permite enviar sua resposta. Tarefas ainda em preparação entram assim que estiverem prontas. No fim, aparece a quantidade de tarefas enviadas ou fechadas e quantas ainda estão sendo preparadas.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Novas mensagens do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica o que chegou quando há 40 mensagens esperando ou quando a mensagem mais antiga de uma pessoa está esperando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, das 00:00 às 06:30, as verificações são pausadas: as mensagens novas ainda são lidas e guardadas, e verificadas em conjunto às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, a opção Verificações mostra "Pausadas durante a noite. Atualização às 06:30". Se você clicar, digitar ou rolar no app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre faz uma verificação na hora.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas em aberto, toque na linha da sua Machine para ver os detalhes, com **Detalhes**, que abre Verificações em Conexões. Se houver tarefas em aberto, toque em **Verificado às 10:03** no topo: você verá o que a última verificação leu e o que aconteceu, com **Verificar agora**.

Esse espaço também informa quando uma verificação está em andamento, falhou ou atrasou. Toque de novo para fechar os detalhes, mesmo durante uma verificação. Você também pode perguntar no chat.

LinkedIn, X e Salesflare têm seu próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que encontrou em todas as fontes lidas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". A informação se refere apenas àquela verificação: as tarefas que já estavam na sua lista continuam como estavam. Quando uma tarefa nova fica esperando o momento certo, como o resumo da manhã, a linha informa até quando: "1 tarefa adiada até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras e a nova tarefa ou o motivo de não ser necessária, como "Você estava em cópia, uma pessoa da equipe está respondendo" ou "A reunião de quinta-feira já está marcada". Uma conversa não mostra o motivo quando a verificação deu apenas uma explicação vaga. Toque em uma conversa para ler a mensagem e o contexto.

As 10 primeiras aparecem de início; toque abaixo delas para ver o restante. Um número depois de um nome, como (3), indica quantas mensagens novas esse chat tem. Uma notificação do Android sobre uma mensagem que já está na lista aparece só uma vez. A linha fica visível por 12 horas após a verificação.

A contagem inclui apenas e-mails enviados para você. Suas respostas são lidas para dar contexto e identificar promessas, mas não são e-mails novos. Os próprios e-mails da The Machine para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, seu período de teste ou um convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra para onde vai a mensagem do chat. Primeiro, um grupo é identificado pelo nome e pelo número de pessoas, como "Grupo do WhatsApp · Equipe · 5 pessoas". Uma conversa em um canal do Slack mostra o canal em **Onde**. Um chat privado mostra a pessoa.

Quando uma tarefa está vinculada a uma conversa de e-mail na [Caixa de entrada](inbox.md), marcar como feita a última tarefa em aberto também marca a conversa como feita. Reabrir a tarefa traz a conversa de volta. Um chat continua na Caixa de entrada até você marcá-lo como feito. Adiar uma tarefa nunca adia a conversa.

**Pedir mudanças** permite explicar o que deve mudar: como fazer ou, quando já há um rascunho, o que mudar nele. Se você deixar o texto pela metade, ele estará lá quando voltar. **Cancelar** descarta o texto.

Depois de **Salvar alterações**, a tarefa continua onde está e mantém o rascunho atual visível, esmaecido e aberto como você deixou. A caixa fecha, e o que você pediu aparece em **Fazendo sua alteração…** (**Trabalhando nisso…** para uma mensagem do chat da tarefa, que também pode ser uma pergunta). **Enviar** volta a aparecer com o novo rascunho, que substitui o anterior. Se a alteração falhar, o rascunho antigo permanece, com uma explicação curta.

Um rascunho preparado pode oferecer **Outra abordagem** logo abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Veja em [Fazer](do-it.md) como usar o segundo rascunho ou pedir uma edição.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, essa opção fica junto dos outros botões quando há espaço em uma linha. No celular, fica visível em uma tarefa pronta sem rascunho ou que faz uma pergunta para você. Nos outros casos, fica no topo de **…**. A tarefa sai da lista na hora, com **Desfazer** na notificação. Deslize a notificação para dispensá-la ou arraste-a para fora com o mouse para fechá-la mais rápido. A alteração continua valendo.

Você resolveu a tarefa em outro lugar, como respondendo no Gmail ou Slack ou participando de uma reunião? Durante um dia depois de **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seu próprio e-mail ou mensagem de chat para as pessoas envolvidas ou uma reunião com elas da qual você participou, nas contas da área Trabalho ou Pessoal. Isso não aparece na tarefa. Faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa associação.

Para resolver de outra forma, diga isso no **Chat** da tarefa. A resposta informa apenas o que mudou, como o adiamento e até quando. Se algo não puder ser alterado, como a data de vencimento, ela avisa.

Em **…**:

- **Passar…**: encaminhe para alguém da equipe, para [Claude Code ou Codex](hand-to-agent.md) ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta periodicamente](recurring.md).
- **Cuidar disso**: delegue o resultado completo, não apenas esta etapa. A opção abre sobre a tarefa: diga como é o sucesso, quanto tempo pode levar e quais são seus limites. Sua Machine planeja, prepara tarefas e faz follow-up até atingir o resultado ou você parar. Você ainda aprova cada envio. Veja [Objetivos](dashboard.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir isso no chat, por exemplo, "Mude o nome para…". O título fica salvo.

**Reabrir** traz de volta uma tarefa fechada. Ela também volta automaticamente quando algo novo acontece, como uma nova mensagem da pessoa, mas não quando você responde. A tarefa mostra quando voltou e é ordenada como nova. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior confirma o pagamento, como uma mensagem do remetente confirmando que recebeu, a tarefa é fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só é importante até certo horário, como uma confirmação antes de uma reunião, é fechada automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não precisa mais". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou repasse para alguém aparecer como pronto, sua Machine verifica seus chats recentes com as pessoas envolvidas, incluindo chats em grupo, e pede ao Slack para lê-los. Quando uma mensagem posterior mostra que uma tarefa já foi concluída, como quando alguém recebeu um pedido e aceitou, ela é fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Depois de tocar em **Fazer**, o rascunho aparece na hora, com a indicação "Verificando o Slack" até a verificação terminar. Você já pode enviar. Se algo no Slack mudar, o rascunho é atualizado, a menos que você o tenha editado, aberto para enviar ou enviado. Se a tarefa já tiver sido concluída, ela não é fechada: aparece como **Parece feito**, com o motivo, e você decide. Um rascunho preparado com antecedência espera primeiro a verificação do Slack.

Se outra pessoa escreveu na mesma conversa depois que seu rascunho foi criado, **Enviar** pausa o envio: "Não enviado: há uma nova mensagem na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Uma resposta enviada por **Ler** conta para a mesma tarefa. Toque em **Enviar** de novo para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa transferida para outro local ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda é necessária acompanha os novos planos. Uma tarefa sem nada a fazer vai para **Feito / descartado** como "Não precisa", o chat informa "Atualização:" e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica rápida mostra as principais ações: **Pedir mudanças** e **Não precisa**, e explica que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez quando você usa o botão indicado ou toca em ×.

No seu primeiro dia, uma mensagem de boas-vindas aparece no topo de Tarefas e identifica quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro para estar pronta quando você chegar.

Cada tarefa começa com um título. A linha abaixo informa o status, quando vence, se é recorrente, de quem se trata, a organização quando ela for relevante (não apenas porque alguém trabalha nela), o projeto, a indicação Pessoal quando você vê todas as tarefas e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

A informação de que você adicionou a tarefa, a área dela e o intervalo completo de recorrência ficam em **Detalhes**. Enquanto The Machine ainda está trabalhando nela, por exemplo, com "Preparando…" ou "Escrevendo 3 mensagens de follow-up…", um ponto pequeno ao lado do texto pulsa suavemente. Ele fica parado se seu dispositivo estiver configurado para reduzir movimentos.

Um resumo ou rascunho mais longo mostra as primeiras linhas e termina com "…". **Mostrar mais** abre o restante.

O nome de uma pessoa e o de uma organização aparecem com foto ou logotipo quando o Graph tem um. Caso contrário, aparecem as iniciais. Se um logotipo não ficar legível nesse tamanho, como um desenho branco em fundo transparente ou uma marca muito larga, as iniciais também aparecem.

A pessoa de uma tarefa é aquela a quem ela se refere: quem escreveu a mensagem de origem, quem foi convidado para a reunião ou alguém mencionado no título ou no texto. Uma chamada que só informa um horário nunca associa a pessoa convidada à tarefa. Quando sua Machine não conhece a pessoa, ela mostra o nome do chat ou não mostra ninguém.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail; nenhuma novidade desde então." Ela aparece quando a última conversa com a pessoa é antiga ou não foi respondida e identifica canais que não estão conectados, como o WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, toque em Conectar ao lado dele para abrir essa conexão.

O título informa o que precisa ser feito e só muda quando isso também muda. Uma tarefa concluída mantém o título e mostra abaixo como terminou, como "Feito: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta identifica a mensagem de origem com o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder diretamente, com a caixa de texto, ou um e-mail com a conversa e a opção **Responder** abaixo. O rascunho mostra o logotipo do destino para você ver de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho considera uma contribuição de outra pessoa, como uma sugestão de alguém da equipe no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. A linha desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma única conversa, da mais antiga para a mais recente: as mensagens anteriores àquela a que a tarefa se refere e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens da tarefa são identificadas como "Esta tarefa" e ficam abertas para visualização no chat e na conversa de e-mail. **Mostrar mensagens anteriores**, ou rolar para cima, adiciona mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo da mensagem. **Voltar para a tarefa**, identificado por uma seta para trás no menu **⋮**, fecha a conversa e mostra a tarefa.

Em uma conversa de e-mail ou WhatsApp, use o clipe, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na sua Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a conversa na mesma mensagem. Use o botão Voltar do navegador para retornar à tarefa.

Em um e-mail de texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e role o e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem também abre da mesma forma na pesquisa, no Graph, nas respostas do Ask ou na última verificação, identificada como "Esta mensagem" (ou "Novas mensagens").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, ele abre no app Gmail, se você tiver o app.

**Detalhes** de um e-mail mostra apenas o que não está no cabeçalho, como os endereços completos em Cc, Bcc ou um endereço de resposta diferente. Se não houver mais nada para mostrar, a seção fica vazia.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou abrir no app da própria mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em um deles para alterar), se ela se repete, quando chegou e quem a adicionou, sua última observação e o resultado de um agente de programação. Toque no título para abrir o chat. Uma tarefa concluída fica resumida; a mensagem de origem aparece em **Detalhes**.

Valores exibidos em caixas de código próprias têm um botão **Copiar**. Se a tarefa estiver recolhida, toque primeiro em **Mostrar mais**. Copiar coloca apenas o valor na área de transferência, incluindo as quebras de linha.

Uma tarefa com o status "Aguardando" inclui um link para sua última mensagem para a pessoa, aquela cuja resposta você está esperando: "E-mail para Pat · ter".

## Criar uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, em **+** no celular ou por `N`) cria uma tarefa para qualquer coisa. Criá-la não envia nada. Se você não selecionar **Trabalho** nem **Pessoal**, ela vai para a área a que pertence, com base em quem e no que ela diz respeito. Ela também encontra o e-mail relacionado, mesmo que seja antigo.

Feche a janela antes de adicionar a tarefa para manter o texto e as escolhas para a próxima vez. Os arquivos não são mantidos. **Descartar** na mensagem remove o conteúdo.

- **Prazo**: digite um dia ou horário, como "amanhã", "próxima sex", "3 nov", "14h" ou "daqui a 2 horas", inclusive no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta periodicamente. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: associe as pessoas ou empresas relacionadas, até 5.
- Ícone de mensagem: anexe a mensagem relacionada, como um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que sua Machine tenha. Pesquise por texto ou remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, use a câmera ao lado para tirar uma foto. Você pode anexar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). × remove um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê enquanto trabalha nela. Os arquivos são suficientes: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho real.
