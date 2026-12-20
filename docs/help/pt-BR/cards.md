---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber seu ok. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: d2499e3d78ce8494
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

Uma conversa que você já respondeu, um atendimento que sua equipe está resolvendo ou uma proposta que ninguém pediu geralmente não aparece na sua lista.

## Onde ficam as tarefas

A página **Tarefas** agrupa tudo:

- **Feito agora**: no topo, mostra uma última etapa que você confirmou, como um formulário ou uma solicitação, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo que está esperando por você, começando pelo que vence até amanhã. Cada tarefa indica **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (ela precisa primeiro de uma decisão ou resposta sua; quando o trabalho não pode continuar nem ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo de reunião ou do resumo diário, uma indicação de que é só para ler, sem nenhuma ação (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas que não tiveram novidades por uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [vão ser enviadas mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, começando pela mais recente, com o horário em que foram concluídas, como "Feito há 5 minutos". Tarefas que parecem já estar concluídas aparecem com a indicação **Parece feito**.

Às vezes, uma tarefa preparada tem uma observação curta sobre uma decisão da sua Machine, como o motivo de ela ter escolhido outro horário. Toque na observação para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm observações. Ela usa fontes da área da própria tarefa e deixa de fora as fontes mantidas em sigilo.

Depois que você envia, uma observação curta diz para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Se sua resposta precisar ser verificada, a tarefa mostra "Enviado. Verificando se está concluído…" enquanto sua Machine a lê.

Uma resposta que só promete fazer o trabalho, como "Vou enviar até terça-feira", mantém a tarefa em aberto. O aviso de envio explica o motivo. **Abrir** leva você à tarefa. A busca encontra a tarefa pelo título ou por quem recebeu a mensagem, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas da sua Fleet, em seguida os follow-ups de um quadro e, por fim, o restante. Em cada grupo, as tarefas mais recentes aparecem primeiro. Uma tarefa mantém sua posição enquanto sua Machine a prepara e quando é concluída: só o indicador muda. Nos outros grupos em aberto, aparecem primeiro as tarefas atrasadas ou que vencem até amanhã, seguidas das mais recentes. A barra lateral mantém a mesma ordem.

Logo depois do que vence em breve, vêm as tarefas mais importantes. As que estão perdendo a relevância aparecem por último. Sua Machine avalia isso com base no que já sabe: a importância, uma promessa que você fez, um prazo nesta semana, sua proximidade com as pessoas e se esperar piora a situação ou torna a tarefa menos relevante. Não há nada para configurar nem custo extra de IA.

Com os [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um sinal de que o trabalho foi concluído. Enquanto a tarefa ainda estiver em aberto, **Reabrir** a coloca de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que o trabalho foi concluído, a tarefa é encerrada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, ela aguarda você tocar em **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi concluído antes do primeiro aviso agendado, a tarefa é encerrada com a opção **Desfazer**, e o aviso é cancelado.

Uma tarefa que só precisa de uma resposta sua é encerrada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou no Slack. Um emoji sozinho ou uma resposta dizendo que há um arquivo anexado quando não há nenhum não encerra a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example no lugar de sam@acmecorp.example, a tarefa avisa claramente: "Esta pessoa não é Sam Lee." Ela mostra o endereço real da pessoa, nunca o nome que ela usou. Sua Machine verifica a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda está esperando por outra pessoa, como uma revisão ou resposta, indica **Aguardando:** e a etapa pendente. Ela fica em **Aguardando outras pessoas** até uma nova mensagem ou o próximo horário de acompanhamento trazê-la de volta. Para esperar só pela resposta da pessoa, peça para não receber um lembrete no chat da tarefa.

Uma tarefa que está esperando por uma data aparece em **Volta mais tarde** e mostra quando voltará. Se sua Machine prometeu verificar algo, ela faz a verificação nessa hora e traz o resultado. Veja [Adiar](snooze.md).

O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio prazo quando ele for mais tarde no mesmo dia ou na manhã seguinte quando o prazo já tiver passado. Ela informa quem ainda precisa responder, e o botão é **Escreva uma mensagem de lembrete**: um rascunho curto para você revisar e enviar. O resumo anterior aparece em **Detalhes**.

Abra a conversa pela linha da origem da tarefa para escrever seu próprio lembrete. Depois que ele for enviado, a tarefa volta para **Aguardando outras pessoas** até a próxima verificação. Se a resposta era sua responsabilidade, a tarefa pode ir para **Feito** quando a resposta resolver a situação. Uma resposta que só promete fazer o trabalho mantém a tarefa em aberto.

Quando uma tarefa depende de um resultado entregue por outra pessoa, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Então, é encerrada automaticamente e mostra o resultado, com a opção **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, ela volta com a opção **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, diga isso no chat.

Antes de encerrar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa se tudo corresponder e informa o que verificou. Se houver alguma diferença, se a pessoa não tiver esperado seu ok ou se sua parte de uma troca ainda estiver em aberto, a tarefa volta e explica o motivo.

Quando a resposta da pessoa já estiver em outra tarefa, como uma resposta a ela, a tarefa que estava aguardando é encerrada e aponta para a outra, com a opção **Desfazer**, para que uma resposta corresponda a uma só tarefa.

Quando o resultado aparecer em uma página pública na internet mencionada nas mensagens, como um artigo que vai listar você, sua Machine acessa essa página na hora de cobrar a pessoa. Se o resultado aparecer nela e não aparecia quando a tarefa começou a aguardar, sua Machine também o verifica antes de encerrar a tarefa. Ela só lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver chegado, sua Machine acessa a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com a indicação "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas recentes apareçam primeiro depois de alguns dias fora. Não há novidades quando não chega nenhuma mensagem nova e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só olhar a tarefa não conta.

Tarefas urgentes, que vencem em breve ou estão prestes a ser enviadas continuam em Para você. O mesmo vale para as importantes, as que pioram com a espera, as que envolvem uma promessa sua e as que ajudam um objetivo, a menos que estejam perdendo a relevância. **Descartar tudo** marca todas as tarefas de Mais antigos como desnecessárias com uma só confirmação, assim como **Não precisa** faz com uma tarefa por vez, com a opção **Desfazer**. Quando há uma novidade em uma tarefa, ela volta para Para você.

Uma tarefa que ninguém tocou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa, que não volta a perguntar. Se não houver resposta por mais uma semana, ela é recolhida em Volta mais tarde, e deixa de ser contabilizada no ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma nova mensagem faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem tarefas em aberto pode receber uma tarefa com uma próxima etapa específica. São no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e deixa a lista vazia. Enquanto faz uma verificação, ela desperta e avisa. Se uma verificação falhou ou está atrasada, a linha indica isso, com a opção **Verificar agora** logo abaixo.

**Todos**, **Trabalho** e **Pessoal**, no topo da barra lateral, mostram todas as tarefas ou só um tipo. Seu celular e computador mostram a mesma seleção. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta a mostrar tudo. Um aviso sobre a própria Machine, como uma parte que não para de reiniciar, não é de Trabalho nem Pessoal e só aparece em Todos.

A linha no topo da lista também leva direto à outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do seu último resumo da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 em aberto. Toque nela para ler o resumo novamente e use **Copiar** para colá-lo onde quiser. Depois que você abre o resumo ou toca no **×**, ele aparece em todos os seus dispositivos até o próximo resumo.

Quando mais de três itens extras aparecem juntos ali, como o resumo, as etapas de configuração, uma conquista, uma oferta ou Feito agora, eles são recolhidos em uma linha com seus nomes, começando pelo que mais precisa de você. Toque em um nome para abrir o item ou em **Todos** com o número ao lado para abrir todos, inclusive os que não cabem na linha. Três itens ou menos aparecem normalmente. Um limite de uso, **Precisa de você** e outros avisos nunca são recolhidos.

Quando não houver um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que ainda está em aberto, em Trabalho e Pessoal, ou só na área que você selecionou.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite alterar o projeto ou removê-lo. Veja [Tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para sua outra área. O que ela pode ler e enviar também muda. **Desfazer**, na observação, move a tarefa de volta.

Quando uma tarefa precisa da sua outra área para continuar e todas as mensagens de origem estão lá, ela é movida automaticamente para essa área e prossegue. Caso contrário, aparece **Mover para Trabalho**, e nada é movido até você tocar nessa opção. Uma tarefa que você adicionou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine descobre a área certa. Até lá, ela não aparece em Trabalho nem em Pessoal e permanece privada.

Uma tarefa sempre pode ler as mensagens de que veio. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa, e uma tarefa sobre sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega a uma conta pessoal, como um cliente no WhatsApp, um pedido na sua caixa de e-mail pessoal ou uma [promessa](promises.md) sobre trabalho, é de Trabalho desde o início.

Uma tarefa que você moveu ou classificou manualmente sempre permanece onde você a colocou. Trabalho ou Pessoal define onde a tarefa aparece e com quem é compartilhada, nunca de onde ela responde: a resposta sempre vai para onde está a conversa, mesmo depois de uma mudança, a menos que você escolha outra opção.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho que recebeu o e-mail e nunca aparece em uma Fleet de Trabalho nem no Graph da equipe.

Quando duas ou mais tarefas estão esperando, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista, com cada rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar**, **Não precisa** e **Pular**. No celular, Adiar e Não precisa ficam em **⋯**.

Feito e Não precisa encerram a tarefa e avançam para a próxima, com a opção Desfazer. No computador, `O` inicia o processo, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como feita, `S` adia, `N` marca a tarefa como desnecessária, `→` pula, `←` volta para uma tarefa pulada, `Z` desfaz e Esc encerra o processo. Cada botão mostra sua tecla. O botão indica quanto tempo as tarefas levam no seu ritmo, como "2 min". Nada é enviado sem sua aprovação.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o texto que você escreveu, e Esc volta à tarefa. A tarefa então mostra **Reescrevendo…** com suas palavras, e Enter avança enquanto ela é reescrita. Quando o novo rascunho fica pronto, ele volta no fim do processo, marcado como **Novo rascunho**.

Se houver uma sugestão de edição abaixo da caixa, toque nela para pedir essa mudança na hora.

Uma tarefa que faz uma pergunta para você também aparece no processo: **Responder** permite enviar sua resposta. Tarefas que ainda estão sendo preparadas entram assim que ficam prontas. No final, o processo contabiliza o que foi enviado ou encerrado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Novas mensagens do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica o que chegou quando há 40 mensagens esperando ou quando a mensagem mais antiga de alguém está esperando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, da meia-noite às 06:30, as verificações são pausadas. As novas mensagens continuam sendo lidas e guardadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Verificações, em Conexões, aparece "Pausada durante a noite, continua às 06:30". Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa à noite, as verificações voltam a funcionar normalmente até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação na hora.

**Verificar agora** lê todas as fontes na hora. Quando não há tarefas em aberto, toque na linha da sua Machine para vê-la, com **Detalhes**, que abre Verificações em Conexões. Quando há tarefas em aberto, toque em **Verificado às 10:03** no topo: você verá o que a última verificação leu e o que aconteceu, com **Verificar agora**. Esse espaço também mostra quando uma verificação está em andamento, falhou ou está atrasada. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu novas mensagens, uma linha acima das tarefas mostra o que ela encontrou em cada fonte lida, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". Ela se refere apenas a essa verificação: as tarefas que já estavam na sua lista continuam como estão. Quando uma tarefa nova fica esperando por um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa aguardando até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras, e a tarefa nova ou o motivo pelo qual não precisava de nenhuma, como "Você estava só em cópia, outra pessoa da equipe está respondendo" ou "A reunião já está marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação só encontrou um motivo vago. Toque em uma para ler a mensagem e o contexto ao redor dela.

As 10 primeiras aparecem. Toque abaixo delas para ver o restante. Um número depois de um nome, como (3), indica quantas mensagens novas aquele chat tem. Uma notificação do Android sobre uma mensagem que já aparece na lista é mostrada uma só vez. A linha fica visível por 12 horas depois da verificação.

Ela contabiliza apenas os e-mails enviados para você. Suas respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os próprios e-mails da The Machine para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de avaliação ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra o destino de uma mensagem de chat. Primeiro, um grupo é identificado pelo nome e pelo número de pessoas, como "Grupo do WhatsApp · Equipe · 5 pessoas". Em uma conversa do Slack em um canal, o canal aparece em **Onde**. Um chat privado mostra a pessoa.

Quando uma tarefa está ligada a uma conversa por e-mail na [Caixa de entrada](inbox.md), marcar como feita a última tarefa em aberto também marca a conversa como feita. Reabrir a tarefa faz com que a conversa volte. Um chat permanece na Caixa de entrada até você marcar o próprio chat como feito. Adiar uma tarefa nunca adia a conversa.

**Pedir mudanças** permite dizer o que alterar: como fazer a tarefa ou, quando um rascunho estiver pronto, o que mudar nele. Se você deixar o texto pela metade, ele estará lá quando voltar. **Cancelar** descarta o texto.

Depois de **Salvar alterações**, a tarefa permanece onde está e mantém à vista o rascunho atual, esmaecido e aberto como você deixou. A caixa se fecha, e o que você pediu aparece em **Fazendo sua alteração…** (**Trabalhando nisso…** para uma mensagem do chat da tarefa, que também pode ser uma pergunta). **Enviar** volta a aparecer com o novo rascunho, que substitui o anterior. Se não for possível fazer a alteração, o rascunho anterior permanece com uma explicação curta.

Um rascunho preparado pode oferecer **Outra abordagem** logo abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Veja [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, a opção aparece junto dos outros botões quando cabe na mesma linha. No celular, aparece à vista em uma tarefa pronta sem rascunho ou que faz uma pergunta. Nos outros casos, fica no topo de **…**. A tarefa sai da lista na hora, com a opção **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste-a com o mouse para encerrá-la antes. A alteração permanece.

Resolveu por outro lugar, como respondendo no Gmail ou no Slack, ou participando de uma reunião? Durante um dia após **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seu próprio e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas da qual você participou, nas contas da área de Trabalho ou Pessoal da tarefa. Isso não aparece na tarefa. Faz parte da sua [exportação de dados](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa associação.

Para fazer a tarefa de outra maneira, diga como no **Chat** dela. A resposta informa só o que mudou, como o adiamento e até quando. Se não foi possível mudar alguma coisa, como a data de vencimento, ela avisa.

Em **…**:

- **Passar…**: passe a tarefa para alguém da equipe, para [Claude Code ou Codex](hand-to-agent.md) ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta seguindo uma frequência](recurring.md).
- **Cuidar disso**: passe a responsabilidade pelo resultado completo, não só por esta etapa. Diga como é o sucesso e quais são seus limites. Sua Machine planeja, prepara tarefas e faz follow-up até alcançar o resultado ou você interromper o processo. Você ainda aprova cada envio. Veja [Objetivos](dashboard.md).
- **Não precisa**: a tarefa desaparece. Opcionalmente, escolha um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para mudar o nome da tarefa. Você também pode pedir isso no chat, por exemplo: "Mude o nome para…". O título fica como você escolheu.

**Reabrir** traz uma tarefa encerrada de volta. Ela também volta automaticamente quando algo acontece, como uma nova mensagem da outra pessoa, mas não quando você mesmo responde. A tarefa mostra quando voltou e aparece como nova. A conversa continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar por conta própria, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como débito automático ou cartão cadastrado, não viram tarefa. Quando um e-mail posterior indica que a conta foi paga, como uma confirmação do remetente de que recebeu o pagamento, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só era importante até determinado horário, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** com o motivo "Não é mais necessária". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou tarefa passada para outra pessoa aparecer como pronta, sua Machine verifica as conversas recentes com as pessoas envolvidas, inclusive chats em grupo, e aguarda o Slack lê-las. Quando uma mensagem posterior mostra que a tarefa já foi resolvida, como uma pessoa que recebeu um pedido e aceitou, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois da criação do rascunho, **Enviar** pausa o envio: "Não enviado: há uma nova mensagem na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Uma resposta enviada por **Ler** é contabilizada na mesma tarefa. Toque em **Enviar** outra vez para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa que mudou de lugar ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda for importante acompanha os novos planos. Uma tarefa sem mais nada a fazer vai para **Feito / descartado** com o motivo "Não precisa". O chat explica "Atualização:" e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas suas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**, além de avisar que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez quando você usa um dos botões ou toca em ×.

No seu primeiro dia, uma mensagem no topo de Tarefas dá as boas-vindas e diz quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro para ficar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo mostra o status, o prazo, a frequência, as pessoas envolvidas, a organização quando o assunto é sobre ela (não apenas porque alguém trabalha lá), o projeto, a indicação Pessoal quando você vê todas as tarefas e quando a tarefa chegou. Toque no nome de alguém para abrir a página dessa pessoa no Graph.

A indicação de que você criou a tarefa, a área e a frequência completa aparecem em **Detalhes**. Enquanto The Machine ainda está trabalhando nela, como em "Preparando…" ou "Escrevendo 3 follow-ups…", um pequeno ponto ao lado da indicação pulsa suavemente. Ele fica parado se seu dispositivo estiver configurado para reduzir movimentos.

Um resumo ou rascunho mais longo mostra as primeiras linhas e termina com "…". **Mostrar mais** abre o restante.

O nome de uma pessoa e o de uma organização aparecem com foto ou logotipo quando o Graph tem um. Caso contrário, aparecem as iniciais. Se o logotipo não ficar legível nesse tamanho, como uma imagem branca em fundo transparente ou uma marca horizontal, as iniciais também aparecem.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail; nenhuma novidade desde então". Ela aparece quando o último contato com a pessoa é antigo ou não teve resposta e indica os canais que não estão conectados, como o WhatsApp. Sua Machine diz o que não sabe em vez de adivinhar.

Quando a linha indica um canal que não está conectado, toque em Conectar ao lado dele para abrir a conexão.

O título diz o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título e mostra abaixo como terminou, como "Feito: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta indica a mensagem de origem, com o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder diretamente, com o campo de texto, ou um e-mail na conversa, com **Responder** logo abaixo. O rascunho mostra o logotipo do destino, para você ver na hora se é uma resposta no Slack ou um e-mail.

Quando o rascunho se baseia no que outra pessoa disse em outro lugar, como uma sugestão de alguém da equipe no Slack, uma linha indica isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. A linha desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) mostra uma conversa só, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela a que a tarefa se refere e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens da tarefa são marcadas como "Esta tarefa" e ficam abertas na visualização, em um chat e em uma conversa de e-mail. **Mostrar mensagens anteriores**, ou rolar para cima, adiciona mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo dele. **Voltar para a tarefa**, com uma seta para trás no menu **⋮**, fecha a conversa e volta a mostrar a tarefa.

Em uma conversa de e-mail ou WhatsApp, use o clipe de papel, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a conversa na mesma mensagem. Use o botão Voltar do navegador para voltar à tarefa.

Em um e-mail de texto simples, as mensagens anteriores citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque para vê-las. Links e endereços aparecem como links, nunca como texto `<mailto:…>` puro.

Leia e role pelo e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem também abre da mesma forma na busca, no Graph, nas respostas do Ask ou na última verificação, marcada como "Esta mensagem" (ou "Novas mensagens").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail que o recebeu. No Android, ele abre no app Gmail, se você tiver o app instalado.

**Detalhes** de um e-mail mostra só o que não aparece no cabeçalho, como endereços completos em Cc, Cco ou um endereço diferente para respostas. Se não houver mais nada a acrescentar, a seção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou o app da própria mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em um deles para alterar), a frequência, quando ela chegou, quem a adicionou, sua última observação e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída permanece compacta; a mensagem de origem aparece em **Detalhes**.

Valores mostrados em caixas de código têm o botão **Copiar**. Se a tarefa estiver recolhida, toque primeiro em **Mostrar mais**. Copiar coloca só o valor na área de transferência, incluindo as quebras de linha.

Uma tarefa com a indicação "Aguardando" tem um link para sua última mensagem para a pessoa, aquela cuja resposta você está esperando: "E-mail para Pat · ter".

## Criar uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, em **+** no celular ou com `N`) cria uma tarefa para qualquer coisa. Criá-la não envia nada. Se você não selecionar **Trabalho** nem **Pessoal**, ela vai para a área certa, de acordo com as pessoas envolvidas e o assunto. Ela também encontra o e-mail relacionado ao follow-up, mesmo que seja antigo.

Se você fechar a tarefa antes de adicioná-la, o texto e as opções estarão lá quando você voltar, mas não os arquivos. **Descartar** na mensagem remove tudo.

- **Vence**: digite um dia ou horário, como "amanhã", "próxima sex", "3 nov", "14h" ou "daqui a 2 horas", também no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta seguindo uma frequência. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: associe as pessoas ou empresas envolvidas, até 5.
- Ícone de mensagem: anexe a mensagem relacionada, como um e-mail, mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que The Machine tenha. Pesquise pelo texto ou remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado permite tirar uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam na tarefa, e The Machine os lê quando trabalha nela. Só os arquivos já bastam: ela preenche a tarefa a partir de um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para vê-la em tamanho real.
