---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber seu ok. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 118b39b7c0a34f3d
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, não importa quantas mensagens ele envolva.

Um chat que você já respondeu, uma conversa de suporte que sua equipe está resolvendo ou uma proposta que ninguém pediu geralmente não aparece na sua lista.

## Onde as tarefas ficam

A página **Tarefas** organiza tudo assim:

- **Feito agora**: no alto, aparece uma última etapa que você confirmou, como um formulário ou problema, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo que está esperando por você, primeiro o que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (ela precisa primeiro da sua decisão ou resposta; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo para uma reunião ou do resumo diário, uma linha informando que é só para ler, sem nenhuma ação (**Feito** encerra a tarefa).
- **Mais antigos**: tarefas recolhidas sem novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cuja próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [serão enviadas mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário em que foram concluídas, como “Feito há 5 minutos”. Tarefas que parecem já estar concluídas são marcadas como **Parece feito**.

Às vezes, uma tarefa preparada tem uma nota curta sobre uma decisão da sua Machine, como o motivo de ela ter escolhido outro horário. Toque na nota para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm nota. Ela usa fontes da própria área da tarefa e deixa de fora as fontes mantidas em sigilo.

Depois que você envia algo, uma nota curta informa para onde a tarefa foi, como “Enviado. Movido para Feito.” ou “Enviado. Movido para Mais tarde até seg.”. Uma resposta que só promete o trabalho, como “Vou enviar até terça”, mantém a tarefa aberta: “Enviado. Mantido em aberto.” **Abrir** leva você até ela. A busca encontra tarefas pelo título ou pela pessoa para quem foram enviadas, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, os follow-ups de um quadro e, por fim, o restante. Em cada grupo, as mais recentes aparecem primeiro. A tarefa mantém o lugar enquanto sua Machine a prepara e quando é concluída: só o status muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã aparece primeiro, e o restante vem da tarefa mais recente para a mais antiga. A barra lateral mantém a mesma ordem.

Depois do que vence em breve, aparecem as tarefas mais importantes. As que estão perdendo a importância ficam no fim. Sua Machine avalia isso com base no que já sabe: o quanto a tarefa importa, uma promessa que você fez, um prazo nesta semana, sua proximidade com as pessoas e se esperar piora a situação ou torna a tarefa menos relevante. Não é preciso configurar nada e não há custo extra de IA.

Com os [objetivos](dashboard.md) ativados, uma tarefa que ajude a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um sinal de que o trabalho foi concluído. Enquanto a tarefa ainda estiver aberta, **Reabrir** coloca ela de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que o trabalho foi concluído, a tarefa se encerra sozinha depois de um dia, com **Desfazer**. Caso contrário, ela espera você usar **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi concluído antes do primeiro aviso programado, a tarefa se encerra com **Desfazer** e o aviso é cancelado.

Uma tarefa que só precisa de uma resposta se encerra sozinha quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou no Slack. Um emoji sozinho ou uma resposta que diga que um arquivo está anexado quando não está não encerra a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example em vez de sam@acmecorp.example, a tarefa avisa com clareza: “Esta pessoa não é Sam Lee.” Ela mostra a pessoa pelo endereço verdadeiro, nunca pelo nome que usou. Sua Machine verifica a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou resposta, informa qual é a etapa com **Aguardando:**. Ela fica em **Aguardando outras pessoas**, recolhida acima de Volta mais tarde, até uma nova mensagem trazê-la de volta.

O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio dia do prazo se ele for mais tarde, ou na manhã seguinte quando o prazo já passou. Ela informa de quem ainda está aguardando uma resposta e mostra o botão **Escreva uma mensagem de lembrete**: um rascunho curto para você revisar e enviar. O resumo anterior fica em **Detalhes**.

Quando uma tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Então, ela se encerra sozinha com o resultado e **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, ela volta com **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, diga isso no chat.

Antes de encerrar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa quando tudo corresponde e informa o que verificou. Se algo estiver diferente, se a pessoa não tiver esperado seu ok ou se sua parte da troca ainda estiver em aberto, a tarefa volta e informa o motivo.

Quando a resposta da outra pessoa já estiver em outra tarefa, como uma resposta para ela, a tarefa que estava aguardando se encerra e aponta para a outra, com **Desfazer**, para que uma resposta gere só uma tarefa.

Quando o resultado aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai listar você, sua Machine acessa essa página na hora de cobrar a pessoa. Se a página mostrar o resultado e ele não estivesse lá quando a tarefa começou a aguardar, a sua Machine faz a mesma verificação antes de encerrar a tarefa. Ela só lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver passado, sua Machine acessa a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com “Verificado” ou “Não foi possível abrir” e a página no chat dela.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas novas apareçam primeiro depois de alguns dias fora. Não há novidade quando não chega nenhuma mensagem nem você faz nada na tarefa, como mandar uma mensagem no chat, editar ou adiar. Só olhar a tarefa não conta.

As tarefas urgentes, que vencem em breve ou têm um envio em andamento ficam em Para você. O mesmo vale para as importantes, as que pioram quando você espera, as tarefas que você prometeu e as que ajudam um objetivo, a menos que estejam perdendo a importância. **Descartar tudo** marca todas as tarefas em Mais antigos como desnecessárias após uma confirmação, assim como **Não precisa** faz uma por vez, com **Desfazer**. Se uma tarefa receber uma novidade, ela volta para Para você.

Uma tarefa que ninguém abriu por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com **Desfazer**. **Manter** mantém a tarefa, e ela nunca mais pergunta. Se não houver resposta por mais uma semana, a tarefa fica recolhida em Volta mais tarde e deixa de contar no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova traz ela de volta.

Uma vez por semana, um projeto que ficou parado e sem tarefas em aberto pode receber uma tarefa com uma próxima etapa específica, no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa com a lista vazia. Enquanto verifica, ela acorda e avisa. Se uma verificação falhar ou atrasar, a linha informa isso, com **Verificar agora** logo abaixo.

As opções **Todos**, **Trabalho** e **Pessoal** no alto da barra lateral mostram todas as tarefas ou só um tipo. Seu celular e computador mostram a mesma opção. Quando Trabalho ou Pessoal estiver selecionado, **Mostrar todas** volta a mostrar todas. Um aviso sobre a sua própria Machine, como uma parte que fica reiniciando, não é de Trabalho nem Pessoal e aparece somente em Todos.

A linha no alto da lista também permite alternar diretamente para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no alto da lista mostra o resumo mais recente da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo novamente, com **Copiar** para colar onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica em todos os seus dispositivos até o próximo resumo.

Quando mais de três itens extras aparecem juntos ali, como o resumo, as etapas de configuração, um marco, uma oferta ou Feito agora, eles ficam recolhidos em uma linha com seus nomes, começando pelo que mais precisa de você. Toque em um nome para abrir o item correspondente ou em **Todos** com o número de itens para ver todos, inclusive os que não couberam na linha. Três itens ou menos aparecem normalmente. Um limite de uso, **Precisa de você** e outros avisos nunca ficam recolhidos.

Quando não houver um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que ainda está em aberto, para Trabalho e Pessoal, ou só para a opção selecionada no filtro.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto** em **Detalhes** permite mudar ou remover o projeto. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área** em **Detalhes** move uma tarefa para a outra área. O que ela pode ler e enviar também muda com ela. **Desfazer** na mensagem move a tarefa de volta.

Quando uma tarefa precisa da sua outra área para continuar e todas as mensagens de origem estão lá, ela se move para essa área e continua sozinha. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar no botão. Uma tarefa que você adicionou sem escolher Trabalho ou Pessoal se move sozinha quando descobre a qual área pertence. Até lá, ela não aparece em Trabalho nem Pessoal e fica privada.

Uma tarefa sempre pode ler as mensagens de origem. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas daquela empresa. Já uma tarefa sobre a sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

O trabalho que chega a uma conta pessoal, como uma mensagem de um cliente pelo WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) sobre trabalho, é de Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área sempre fica onde você deixou. Trabalho ou Pessoal decide onde a tarefa aparece e com quem é compartilhada, nunca para onde ela responde: uma resposta sempre vai para a conversa de origem, mesmo depois de uma mudança, a menos que você escolha outra forma.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho que recebeu o e-mail e nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Quando há duas ou mais tarefas aguardando, **Percorrer** no cabeçalho de Para você passa por elas uma de cada vez, na ordem da lista, mostrando cada rascunho completo com **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar**, **Não precisa** e **Pular**. No celular, Adiar e Não precisa ficam em **⋯**.

Feito e Não precisa encerram a tarefa e passam para a próxima, com Desfazer. No computador, `O` inicia a sequência, Enter envia o que está na tela, `C` pede mudanças, `D` marca como feito, `S` adia, `N` marca como não necessário, `→` pula, `←` volta a uma tarefa pulada, `Z` desfaz e Esc para. Cada botão mostra a tecla correspondente. O botão informa quanto tempo as tarefas levam no seu ritmo, como “2 min”. Nada é enviado sem a sua aprovação.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. Ela mostra **Reescrevendo…** com as suas palavras. Pressione Enter para continuar enquanto o rascunho é reescrito. Quando o novo rascunho estiver pronto, ele volta no fim da sequência, marcado como **Novo rascunho**.

Se aparecer uma sugestão de edição abaixo da caixa, toque nela para pedir essa mudança na hora.

Uma tarefa que faz uma pergunta para você também aparece na sequência: **Responder** permite enviar sua resposta. Tarefas que ainda estão sendo preparadas entram quando ficam prontas. No fim, a sequência mostra quantas tarefas foram enviadas ou encerradas e quantas ainda estão sendo preparadas.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, de dia e de noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Sua Machine verifica o que chegou quando houver 40 mensagens ou quando a mensagem mais antiga de uma pessoa tiver aguardado 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, dentro de uma hora.

À noite, das 00:00 às 06:30, as verificações são pausadas. As mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, as verificações mostram “Pausadas durante a noite, serão retomadas às 06:30”. Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre faz uma verificação na hora.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas em aberto, toque na linha da sua Machine para ver o que está acontecendo, com **Detalhes**, que abre Verificações em Conexões. Se houver tarefas em aberto, toque em **Verificado 10:03** no alto: você verá o que a última verificação leu e o que aconteceu, com **Verificar agora**. Esse espaço também informa quando uma verificação está em andamento, falhou ou atrasou. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem seu próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que encontrou em todas as fontes consultadas, como “Verificadas 13 mensagens às 16:11 · nenhuma tarefa nova” ou “· 2 tarefas novas”. Ela se refere apenas a essa verificação: as tarefas que já estavam na sua lista continuam como estavam. Quando uma nova tarefa aguarda o momento certo, como o resumo da manhã, a linha informa até quando: “1 tarefa aguardando até amanhã às 08:30”.

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras, e a nova tarefa ou o motivo de não precisar de nada, como “Você recebeu cópia, uma pessoa da equipe está respondendo” ou “A reunião já está marcada para quinta-feira”. Uma conversa não mostra o motivo quando a verificação só encontrou um motivo vago. Toque em uma conversa para ler a mensagem e o que foi dito ao redor dela.

As primeiras 10 aparecem, e um botão abaixo mostra o restante. Um número depois de um nome, como (3), indica quantas mensagens novas há naquele chat. Uma notificação do Android sobre uma mensagem que já está na lista aparece uma vez só. A linha fica visível por 12 horas depois da verificação.

São contabilizados apenas os e-mails enviados para você. Suas próprias respostas são lidas para entender o contexto e as promessas, mas não contam como e-mails novos. Os e-mails que The Machine envia para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra o destino de uma mensagem de chat. Primeiro, um grupo é identificado pelo nome e pelo número de pessoas, como “Grupo do WhatsApp · Equipe · 5 pessoas”. Em uma conversa do Slack em um canal, o canal aparece abaixo de **Onde**. Um chat privado mostra o nome da pessoa.

Quando uma tarefa está ligada a uma conversa da [Caixa de entrada](inbox.md), adiá-la também adia a conversa. Marcar como feito a última tarefa em aberto também marca a conversa como feita. Reabrir ou deixar de adiar a tarefa traz a conversa de volta.

**Pedir mudanças** indica o que deve ser alterado: como fazer a tarefa ou, quando um rascunho estiver pronto, o que mudar nele. Se você deixar o texto pela metade, ele estará lá quando voltar. **Cancelar** descarta o texto.

Depois de **Salvar alterações**, a tarefa continua no mesmo lugar e mantém o rascunho atual à vista, esmaecido e aberto como você deixou. O que você pediu aparece abaixo de **Fazendo sua alteração…**, no lugar onde você escreveu. **Enviar** volta com o novo rascunho, que substitui o anterior. Se a alteração falhar, o rascunho anterior continua lá, com uma explicação curta.

Um rascunho preparado pode mostrar **Outra abordagem** logo abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Veja [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como feito** significa que a tarefa foi resolvida. No computador, ela fica junto dos outros botões quando cabe tudo em uma linha. No celular, aparece na tela em uma tarefa pronta sem rascunho ou em uma tarefa que faz uma pergunta. Nos outros casos, fica no alto do menu **…**. A tarefa sai da lista na hora, com **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste-a com o mouse para fechá-la antes. A alteração é mantida.

Você resolveu a tarefa em outro lugar, como respondendo no Gmail ou Slack, ou participando de uma reunião? Por um dia depois de **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seu próprio e-mail ou mensagem de chat para as pessoas da tarefa, ou uma reunião com elas de que você participou, nas contas de Trabalho ou Pessoal. Isso não aparece na tarefa. Faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa associação.

Para resolver a tarefa de outra forma, diga isso no **Chat** dela. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não foi possível mudar algo, como uma data de vencimento, ela avisa.

No menu **…**:

- **Passar…**: encaminhe a tarefa a alguém da equipe, ao [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta a se repetir em um intervalo](recurring.md).
- **Não precisa**: a tarefa desaparece. Você pode escolher o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome** em **Detalhes** para renomear a tarefa. Você também pode pedir isso no chat, por exemplo: “Renomeie para…”. O título escolhido fica salvo.

**Reabrir** traz uma tarefa encerrada de volta. Ela também volta sozinha quando algo novo acontece, como uma mensagem nova da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece entre as mais recentes. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior mostrar que a conta foi paga, como uma confirmação do remetente, a tarefa se encerra sozinha. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só importa até um horário definido, como uma confirmação antes de uma reunião, se encerra sozinha depois desse horário. Ela vai para **Feito / descartado** como “Não é mais necessário”. **Desfazer** traz a tarefa de volta por um dia.

Antes que uma mensagem ou tarefa encaminhada para outra pessoa apareça como pronta, sua Machine verifica suas conversas recentes com as pessoas envolvidas, inclusive chats em grupo, e aguarda o Slack terminar de ler as mensagens. Quando uma mensagem posterior mostrar que a tarefa já foi concluída, como quando alguém foi consultado e respondeu que sim, ela se encerra sozinha. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** pausa o envio: “Não enviado: nova mensagem na conversa”. A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Pressione **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente mudar os planos, como uma festa transferida para outro local ou uma reserva cancelada, The Machine atualiza as tarefas sozinha. Uma tarefa que ainda fizer sentido acompanha os novos planos. Se não houver mais nada a fazer, ela vai para **Feito / descartado** como “Não precisa”. O chat informa “Atualizado:” e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as ações principais: **Pedir mudanças** e **Não precisa**, além de avisar que nada é enviado até você pressionar **Enviar**. A dica desaparece de vez quando você usa o botão correspondente ou pressiona ×.

No seu primeiro dia, uma mensagem de boas-vindas aparece no alto de Tarefas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo mostra de quem ou do que se trata, a organização quando o assunto é sobre ela, e não só porque alguém trabalha lá, o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

Os nomes de pessoas e organizações mostram a foto ou o logotipo quando o Graph tem um. Caso contrário, mostram as iniciais. Um logotipo que não fique legível nesse tamanho, como texto branco em fundo transparente ou um nome muito largo, também aparece como inicial.

Às vezes, uma linha discreta informa o que não se sabe, como “Último contato há 12 dias por e-mail; nenhuma mensagem desde então”. Ela aparece quando a última conversa com alguém é antiga ou não teve resposta e menciona canais que não estão conectados, como o WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, **Conectar** ao lado dele abre a conexão correspondente.

O título informa o que precisa ser feito e só muda quando a tarefa muda. Uma tarefa concluída mantém o título, com o resultado logo abaixo, como “Feito: Sam assinou na terça-feira”.

Acima do rascunho, uma linha discreta identifica a mensagem de origem e mostra o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder como no próprio app, com o campo de texto, ou um e-mail aberto na conversa, com **Responder** logo abaixo. O rascunho mostra o logotipo do destino para você ver de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho se basear na contribuição de alguém em outro lugar, como uma sugestão de alguém da equipe no Slack, uma linha informa isso, como “Com base na mensagem de Sam em #ops”. Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa aparecem como “Esta tarefa” e ficam abertas para você ver, no chat e na conversa de e-mail. **Mostrar mensagens anteriores** ou rolar para cima mostra mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo da mensagem. **Voltar para a tarefa**, identificado por uma seta para trás no menu **⋮**, fecha a conversa e mostra a tarefa.

Em uma conversa de e-mail ou WhatsApp, use o clipe de papel, cole uma captura de tela na resposta ou solte arquivos na conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na sua Caixa de entrada, **Abrir na Caixa de entrada** no menu **⋮** abre a conversa na mesma mensagem. Use o botão Voltar do navegador para retornar à tarefa.

Em um e-mail de texto simples, as mensagens anteriores citadas ficam recolhidas atrás de **•••**, como no Gmail. Pressione para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e role o e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem abre da mesma forma na busca, no Graph, nas respostas do Ask ou na última verificação, marcada como “Esta mensagem” (ou “Mensagens novas”).

**Abrir no Gmail**, no menu **⋮** no alto à direita, abre o e-mail na conta do Gmail que o recebeu. No Android, o e-mail abre no app Gmail se ele estiver instalado.

**Detalhes** de um e-mail mostra apenas o que não aparece no cabeçalho, como os endereços completos em Cc, Bcc ou um endereço diferente para respostas. Se não houver mais nada, essa seção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou abrir no próprio app da mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em um deles para alterar), sua última nota e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída aparece de forma resumida; a mensagem de origem fica em **Detalhes**.

Uma tarefa “Aguardando” tem um link para a sua última mensagem para a pessoa, aquela cuja resposta você está esperando: “E-mail para Pat · ter”.

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, a tarefa vai para a área certa com base em quem ou no que ela trata. Ela também encontra o e-mail relacionado ao follow-up, mesmo que seja antigo.

Feche a tarefa antes de adicionar outra para manter o texto e as opções escolhidas para a próxima vez. Os arquivos não são mantidos. **Descartar** na mensagem remove tudo.

- **Prazo**: digite um dia ou horário, como “amanhã”, “próxima sex.”, “3 nov.”, “14h” ou “daqui a 2 horas”, também no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta a se repetir em um intervalo. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa: um e-mail, mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que The Machine tenha. Pesquise por texto ou remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe de papel, cole uma captura de tela ou solte arquivos no formulário. No celular, use a câmera ao lado para tirar uma foto. É possível adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). × remove um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho real.
