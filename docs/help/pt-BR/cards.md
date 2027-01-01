---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber sua aprovação. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 454a9a6e29179eb0
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

Uma conversa que você já respondeu, um atendimento que sua equipe está resolvendo ou uma proposta que ninguém pediu geralmente ficam de fora da sua lista.

## Onde as tarefas ficam

A página **Tarefas** agrupa tudo:

- **Feito agora**: no topo, ficam as últimas etapas que você confirmou, como um formulário ou uma issue, concluídas enquanto você estava fora. Elas permanecem ali até você tocar em **Entendi**, por no máximo um dia, e também aparecem no seu celular.
- **Para você**: tudo que está esperando por você, começando pelo que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a ação), **Precisa de você** (ela precisa primeiro de uma decisão ou resposta sua; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que é), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um briefing de reunião ou do resumo diário, uma linha dizendo que é só para ler, sem nenhuma ação (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas que não recebem novidades há uma semana (mais abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cujo próximo passo depende de outra pessoa (mais abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [são enviadas mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (mais abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, começando pelas mais recentes, com o horário em que foram concluídas, como "Feito há 5 minutos". Tarefas que parecem já ter sido concluídas aparecem como **Parece feito**.

Às vezes, uma tarefa preparada tem uma observação curta sobre uma decisão que sua Machine tomou, como o motivo de ter escolhido outro horário. Toque na observação para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm observação. Ela usa fontes da área da própria tarefa e deixa de fora as fontes mantidas em particular.

Depois que você envia, uma observação curta informa para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Se sua resposta precisar de uma verificação, a tarefa mostra "Enviado. Verificando se foi concluído…" enquanto sua Machine lê a resposta.

Uma resposta que apenas promete fazer o trabalho, como "Vou enviar até terça-feira", mantém a tarefa aberta. A notificação de envio explica o motivo. **Abrir** leva você à tarefa. A pesquisa encontra tarefas pelo título ou pela pessoa para quem foram enviadas, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, os acompanhamentos de um quadro e, por último, o restante. Em cada grupo, as mais recentes aparecem primeiro. A tarefa mantém o mesmo lugar enquanto sua Machine a prepara e quando ela é concluída: só o status muda. Nos outros grupos abertos, as tarefas atrasadas ou que vencem até amanhã aparecem primeiro, e as demais vêm por ordem de chegada, das mais recentes para as mais antigas. A barra lateral mantém essa mesma ordem.

Logo depois do que vence em breve aparecem as tarefas mais importantes. As que estão perdendo a relevância ficam por último. Sua Machine avalia isso com base no que já sabe: a importância da tarefa, uma promessa que você fez, um prazo nesta semana, a proximidade entre você e as pessoas envolvidas e se esperar piora a situação ou torna a tarefa menos relevante. Você não precisa configurar nada, e não há custo extra de IA.

Com [objetivos](dashboard.md) ativados, uma tarefa que ajuda a alcançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo abaixo.

**Parece feito** significa que sua Machine encontrou um sinal de que o trabalho foi concluído. Enquanto a tarefa ainda estiver aberta, **Reabrir** coloca ela de volta na sua lista e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem indica que ela foi concluída, a tarefa é fechada automaticamente depois de um dia, com a opção **Desfazer**. No caso de uma tarefa adiada, o dia começa a contar quando o adiamento termina. Caso contrário, ela espera que você selecione **Marcar como feita**.

Se uma mensagem indicar que o trabalho foi concluído antes da primeira notificação de uma tarefa, essa notificação não será enviada. Você encontra a tarefa em **Feito / descartado** como **Parece feito**, e ela é fechada automaticamente um dia depois do horário em que a notificação estava prevista.

Uma tarefa que só precisa de uma resposta é fechada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou no Slack. Um emoji sozinho ou uma resposta dizendo que um arquivo está anexado quando não está não fecha a tarefa.

Quando uma mensagem vem de um endereço que apenas parece ser de alguém que você conhece, como sam@acme-corp.example no lugar de sam@acmecorp.example, a tarefa avisa claramente: "Esta pessoa não é Sam Lee." Ela mostra o endereço real da pessoa, nunca o nome que ela usou. Sua Machine verifica a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Quando uma fatura pede que você pague em uma conta bancária diferente da que a pessoa remetente informou antes, a tarefa avisa primeiro, e a etapa de pagamento também. Você ainda pode pagar. Antes, confirme com a pessoa por um meio que já conhece, como um número para o qual já ligou.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou resposta, mostra **Aguardando:** e a etapa. Ela fica em **Aguardando outras pessoas** até uma nova mensagem ou o próximo horário de acompanhamento trazê-la de volta. Para esperar apenas uma resposta, selecione **Quando responderem** em **Adiar**.

Uma tarefa que está aguardando uma data fica em **Volta mais tarde** e mostra quando volta. Se sua Machine prometeu fazer uma verificação, ela faz isso nessa data e mostra o que encontrou. Veja [Adiar](snooze.md).

O mesmo acontece depois que você responde com uma pergunta: a tarefa volta na manhã anterior ao prazo, no dia do prazo quando ele for mais tarde naquele mesmo dia ou na manhã seguinte quando o prazo já tiver passado. Ela informa quem ainda precisa responder, e o botão mostra **Escreva uma mensagem de lembrete**: um rascunho curto para você revisar e enviar. O resumo anterior fica em **Detalhes**.

Abra a conversa pela linha que mostra a origem da tarefa para escrever seu próprio lembrete. Depois que ele for enviado, a tarefa volta para **Aguardando outras pessoas** até a próxima verificação. Se você devia a resposta, a tarefa pode ir para **Feito** quando a resposta resolver o assunto. Uma resposta que apenas promete fazer o trabalho mantém a tarefa aberta.

Quando a tarefa depende de um resultado que outra pessoa precisa entregar, como um contrato assinado, **Detalhes** mostra **Concluído quando**. Enviar sua parte não fecha a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem confirmar o resultado. Então, ela é fechada automaticamente com o resultado e a opção **Desfazer**. Se nada chegar até o momento de cobrar a pessoa, a tarefa volta com **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, diga isso no chat.

Antes de fechar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só fecha a tarefa quando tudo corresponde e informa o que verificou. Se algo estiver diferente, se a pessoa não tiver esperado sua aprovação ou se sua parte de uma troca ainda estiver em aberto, a tarefa volta e explica o motivo.

Quando a resposta já estiver em outra tarefa, como uma resposta enviada à pessoa, a tarefa que estava aguardando é fechada e direciona você para a outra, com a opção **Desfazer**, para que uma resposta corresponda a uma única tarefa.

Quando o resultado for aparecer em uma página pública da internet mencionada nas mensagens, como uma página que vai listar você, sua Machine acessa a página na hora de cobrar a pessoa. Se o resultado estiver na página e não estava lá quando a tarefa começou a aguardar, sua Machine também verifica isso antes de fechar a tarefa. Ela apenas lê a página como qualquer visitante e nunca envia nada.

Se o resultado não estiver na página e o prazo ainda não tiver chegado, sua Machine acessa a página novamente na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas novas apareçam primeiro depois de alguns dias longe. Não há novidades quando não chega nenhuma mensagem nova e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só olhar a tarefa não conta.

Tarefas urgentes, que vencem em breve ou que têm um envio a caminho continuam em Para você. O mesmo vale para as importantes, as que pioram se você esperar, as que envolvem uma promessa sua e as que ajudam a alcançar um objetivo, a menos que estejam perdendo a relevância. **Descartar tudo** marca todas as tarefas de Mais antigos como desnecessárias depois de uma confirmação, assim como **Não precisa** faz com uma tarefa por vez, com a opção **Desfazer**. Se algo novo acontecer com uma delas, ela volta para Para você.

Uma tarefa que ninguém toca por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** fecha a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa, e ela nunca mais pergunta. Se não houver resposta por mais uma semana, ela é recolhida em Volta mais tarde, e deixa de contar no número exibido no ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma nova mensagem faz ela voltar.

Uma vez por semana, um projeto que ficou parado e não tem tarefas em aberto pode receber uma tarefa com um próximo passo específico. Isso acontece no máximo três vezes por semana. Veja [Projetos](projects.md).

Na primeira verificação, sua Machine não encontrou nada para você? A lista mostra o que ela leu e uma pergunta para fazer, como **Perguntar o que Lena disse na semana passada**. Quando nada precisar de você, sua Machine fica em repouso e a lista fica vazia. Enquanto verifica, ela fica ativa e avisa. Se uma verificação falhar ou atrasar, a linha informa isso e mostra **Verificar agora** logo abaixo.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou apenas um tipo. Seu celular e computador mostram a mesma opção selecionada. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta para a lista completa. Um alerta sobre a própria Machine, como um componente que reinicia sem parar, não é de Trabalho nem Pessoal e aparece somente em Todos.

A linha no topo da lista também permite mudar direto para outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do último resumo da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 em aberto. Toque nela para ler o resumo novamente, com a opção **Copiar** para colar em qualquer lugar. Depois que você abrir o resumo ou tocar em **×**, ele some de todos os seus dispositivos até o próximo resumo.

Quando mais de três itens extras aparecem juntos ali, como o resumo, etapas de configuração, uma conquista, uma oferta ou Feito agora, eles são recolhidos em uma linha com os nomes, começando pelo que mais precisa de você. Toque em um nome para abrir o item ou em **Todos** com o número de itens para abrir todos, inclusive os que não cabem na linha. Três itens ou menos aparecem normalmente. Um limite de uso, **Precisa de você** e outros avisos nunca são recolhidos.

Quando não há um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que ainda está em aberto, para Trabalho e Pessoal ou apenas para a opção selecionada.

Uma tarefa de projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto** em **Detalhes** permite mudar o projeto ou remover a tarefa dele. Veja [tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área** em **Detalhes** move uma tarefa para sua outra área. O que ela pode ler e de onde pode enviar também muda. A opção **Desfazer** na mensagem move a tarefa de volta.

Quando uma tarefa precisa da sua outra área para continuar e todas as mensagens de origem estão nela, a tarefa é movida para essa área automaticamente e continua. Caso contrário, ela mostra **Mover para Trabalho**, e nada muda até você tocar nessa opção.

Uma tarefa que você criou sem escolher Trabalho ou Pessoal é movida automaticamente assim que sua Machine identifica a área certa. Até lá, **Área** mostra **Ainda não definida**, e a tarefa continua privada. Toque nela para escolher a área. Mencionar pessoas que você conhece bem, como seu irmão, muitas vezes define a área na hora.

Uma tarefa sempre pode ler as mensagens de onde veio. Quando ela precisa de outras mensagens da sua outra área, pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa, e uma tarefa sobre sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

Um trabalho que chega até você por uma conta pessoal, como uma mensagem de cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) relacionada ao trabalho, é Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área sempre fica onde você a colocou. Trabalho ou Pessoal define onde a tarefa aparece e com quem é compartilhada, nunca para onde ela responde: a resposta sempre vai para onde está a conversa, mesmo depois de uma mudança, a menos que você escolha outra opção.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho em que o e-mail chegou e nunca aparece em um Fleet de Trabalho ou no Graph da equipe.

Quando há duas ou mais tarefas aguardando, **Percorrer** no cabeçalho de Para você mostra uma tarefa por vez, na ordem da lista, com o rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar**, **Não precisa** e **Pular**. No celular, Adiar e Não precisa ficam em **⋯**.

Feito e Não precisa fecham a tarefa e avançam para a próxima, com a opção Desfazer. No computador, `O` inicia o processo, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como feita, `S` adia, `N` marca como desnecessária, `→` pula, `←` volta para uma tarefa pulada, `Z` desfaz, e Esc interrompe. Cada botão mostra a tecla correspondente. O botão informa quanto tempo as tarefas levam no seu ritmo, como "2 min". Nada é enviado sem sua aprovação.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o texto que você escreveu, e Esc volta para a tarefa. A tarefa mostra **Reescrevendo…** com as suas palavras. Pressione Enter para seguir enquanto o texto é reescrito. Quando o novo rascunho estiver pronto, ele aparece no fim do processo, marcado como **Novo rascunho**.

Se houver uma sugestão de edição abaixo da caixa, toque nela para pedir a mudança na hora.

Uma tarefa que faz uma pergunta para você também aparece no processo: **Responder** permite responder. Tarefas que ainda estão sendo preparadas entram assim que ficam prontas. No fim, o processo contabiliza o que foi enviado ou fechado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Novas mensagens do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica o que chegou quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está aguardando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora. No seu primeiro dia, até sua primeira tarefa, os limites são 3 mensagens e 15 minutos.

À noite, entre 00:00 e 06:30, as verificações são pausadas: as mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, a opção Verificações mostra "Pausadas durante a noite, serão retomadas às 06:30". Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação na hora.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas em aberto, toque na linha da sua Machine para ver o status e a opção **Detalhes**, que abre Verificações em Conexões. Se houver tarefas em aberto, toque em **Verificado às 10:03** no topo: a opção mostra o que a última verificação leu e o resultado, com **Verificar agora**.

Esse espaço também informa quando uma verificação está em andamento, falhou ou atrasou. Toque nele novamente para fechar os detalhes, mesmo durante uma verificação. Você também pode perguntar no chat.

LinkedIn, X e Salesflare têm seus próprios intervalos.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas mostra o que foi encontrado em todas as fontes verificadas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". Ela informa apenas o resultado dessa verificação: as tarefas que já estavam na sua lista continuam como estavam. Quando uma tarefa nova precisa esperar pelo momento certo, como o resumo da manhã, a linha informa até quando: "1 tarefa adiada até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone do serviço de origem: quem escreveu, o assunto ou as primeiras palavras, e a nova tarefa ou o motivo de nada ter sido necessário, como "Você estava apenas em cópia; uma pessoa da equipe está respondendo" ou "A reunião já está marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação encontrou apenas um motivo impreciso. Toque em uma delas para ler a mensagem e o contexto da conversa.

As primeiras 10 aparecem automaticamente. Toque abaixo delas para ver o restante. Um número depois do nome, como (3), indica quantas mensagens novas o chat tem. Uma notificação do Android sobre uma mensagem que já está na lista aparece apenas uma vez. A linha fica visível por 12 horas após a verificação.

A contagem inclui apenas os e-mails enviados para você. Suas respostas são lidas para dar contexto e identificar promessas, mas não contam como novos e-mails. Os e-mails que a The Machine envia para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem exibidos na lista. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra o próximo passo, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra para onde vai uma mensagem de chat. Primeiro, um grupo é identificado pelo nome e pelo número de pessoas, como "Grupo do WhatsApp · Equipe · 5 pessoas". Em um canal do Slack, a conversa mostra o canal abaixo de **Onde**. Em um chat privado, mostra a pessoa.

Quando uma tarefa está vinculada a uma conversa de e-mail na [Caixa de entrada](inbox.md), marcar como feita a última tarefa em aberto também marca a conversa como feita. Reabrir a tarefa faz a conversa voltar. Um chat permanece na Caixa de entrada até você marcar o próprio chat como feito. Adiar uma tarefa nunca adia a conversa.

**Pedir mudanças** informa o que mudar: como fazer algo ou, quando um rascunho estiver pronto, o que mudar nele. Se você começar a escrever e não terminar, o texto estará lá quando voltar. **Cancelar** apaga o texto.

Depois de **Salvar alterações**, a tarefa permanece onde está, com o rascunho atual visível, esmaecido e aberto como você deixou. A caixa fecha, e o que você pediu aparece abaixo de **Fazendo sua alteração…** (**Trabalhando nisso…** para uma mensagem do chat da tarefa, que também pode ser uma pergunta). **Enviar** volta a aparecer com o novo rascunho, que substitui o anterior. Se a mudança falhar, o rascunho antigo permanece, com uma explicação curta.

Um rascunho preparado pode oferecer **Outra abordagem** abaixo dele. Abra para ler um segundo rascunho ou mantenha o primeiro. Veja [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como feita** significa que a tarefa foi resolvida. No computador, essa opção fica junto dos outros botões quando há espaço em uma linha. No celular, ela fica visível em uma tarefa pronta sem rascunho ou em uma tarefa que faz uma pergunta. Nos outros casos, fica no topo de **…**. A tarefa sai da lista na hora, com a opção **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste-a para fora com o mouse para fechá-la mais rápido. A mudança permanece.

Você fez isso em outro lugar, como responder no Gmail ou no Slack ou participar de uma reunião? Durante um dia depois de **Marcar como feita**, sua Machine associa à tarefa o que você fez em outro lugar: seu e-mail ou mensagem de chat para as pessoas envolvidas ou uma reunião com elas de que você participou, nas contas da área Trabalho ou Pessoal da tarefa. Isso não aparece na tarefa. Faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa associação.

Para concluir a tarefa de outra forma, explique no **Chat** dela. A resposta informa apenas o que mudou, como um adiamento e até quando ele vale. Se algo não puder ser alterado, como um prazo, ela avisa.

Em **…**:

- **Passar…**: encaminhe a tarefa para uma pessoa da equipe, para [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta periodicamente](recurring.md).
- **Cuidar disso**: delegue o resultado completo, não apenas esta etapa. A opção abre sobre a tarefa: diga como é o sucesso, quanto tempo deve levar e quais são seus limites. Sua Machine faz um plano, prepara tarefas e acompanha tudo até o objetivo ser alcançado ou você interromper. Você continua aprovando cada envio. Veja [Objetivos](dashboard.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome** em **Detalhes** para renomear a tarefa. Você também pode pedir isso no chat, por exemplo: "Renomeie para…". Seu título permanece.

**Reabrir** traz uma tarefa fechada de volta. Ela também volta automaticamente quando algo novo acontece, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa informa quando voltou e aparece na lista como nova. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como um débito automático ou um cartão cadastrado, não viram tarefas. Quando um e-mail posterior confirmar o pagamento, como uma mensagem da pessoa que enviou dizendo que recebeu seu pagamento, a tarefa é fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só importa até um horário determinado, como uma confirmação antes de uma reunião, é fechada automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não é mais necessário". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou tarefa encaminhada para alguém aparecer como pronta, sua Machine verifica as conversas recentes com as pessoas envolvidas, inclusive conversas em grupo, e também olha no Slack. Se uma mensagem posterior mostrar que uma tarefa já foi concluída, como quando alguém recebeu um pedido e respondeu que sim, ela é fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Depois de **Fazer**, o rascunho aparece na hora, com “Ainda verificando o Slack” até a verificação terminar. Você já pode enviar. Se algo no Slack mudar o rascunho, ele será atualizado, a menos que você o tenha editado, aberto para enviar ou enviado. Se a tarefa já estiver concluída, ela não será fechada: aparecerá como **Parece feito**, com o motivo, e você decide o que fazer. Um rascunho preparado com antecedência não espera pelo Slack: ele usa o que sua Machine já tem.

Quando a tarefa depender de uma conversa no Slack que sua Machine não leu recentemente, ela mostra **Aguardando o Slack…**. A tarefa continua sozinha em cerca de 3 minutos, com o que houver até lá.

Se outra pessoa escreveu na mesma conversa depois que seu rascunho foi criado, **Enviar** pausa o envio e mostra: "Não enviado: há uma nova mensagem na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Uma resposta enviada por **Ler** conta para a mesma tarefa. Pressione **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa transferida para outro local ou uma reserva cancelada, a The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda importa acompanha o novo plano. Uma tarefa sem nenhuma etapa restante vai para **Feito / descartado** como "Não precisa". O chat informa "Atualizado:" e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**, além de lembrar que nada é enviado até você pressionar **Enviar**. A dica desaparece definitivamente quando você usa o botão correspondente ou pressiona ×.

No seu primeiro dia, uma mensagem de boas-vindas aparece no topo de Tarefas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa o status, a data de vencimento, a frequência, a pessoa envolvida, a organização quando a tarefa está relacionada a uma (não apenas porque alguém trabalha lá), o projeto, se é Pessoal quando você está vendo todas as tarefas e quando ela chegou. Toque em um nome para abrir a página da pessoa no Graph.

O fato de você ter adicionado a tarefa, a área dela e a frequência completa ficam em **Detalhes**. Enquanto The Machine ainda estiver trabalhando nela, com status como "Preparando…" ou "Escrevendo 3 acompanhamentos…", um ponto pequeno ao lado das palavras pulsa de leve. Ele fica parado quando seu dispositivo pede menos movimento.

Um resumo ou rascunho longo mostra as primeiras linhas e termina com "…". **Mostrar mais** abre o restante.

Os nomes de pessoas e organizações mostram uma foto ou logo quando há uma no Graph. Caso contrário, mostram as iniciais. Um logo difícil de ler em tamanho pequeno, como um logo branco com fundo transparente ou um nome comprido, também mostra as iniciais.

A pessoa associada a uma tarefa é quem está envolvida: quem escreveu a mensagem que deu origem a ela, a pessoa convidada para a reunião ou alguém mencionado no título ou no texto. Uma ligação que apenas informa um horário nunca associa a pessoa convidada à tarefa. Se sua Machine não conhecer a pessoa, mostra o nome do chat ou não mostra ninguém.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail; nada desde então". Ela aparece quando a última conversa com a pessoa já faz tempo ou não foi respondida, e menciona canais que não estão conectados, como o WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a tarefa menciona um canal que não está conectado, **Conectar**, ao lado do nome, abre essa conexão.

O título diz o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título e mostra abaixo como terminou, como "Concluída: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta identifica a mensagem de origem e mostra o logo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder no próprio chat, com a caixa para digitar, ou um e-mail na conversa, com **Responder** abaixo. O rascunho mostra o logo do destino, para você ver de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho leva em conta a contribuição de alguém em outro lugar, como uma sugestão de um colega no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma única conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores à que originou a tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa são marcadas como "Esta tarefa" e aparecem abertas, em um chat ou em uma conversa de e-mail. **Mostrar mensagens anteriores**, ou rolar para cima, mostra mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo dele. **Voltar para a tarefa**, identificado por uma seta para trás no menu **⋮**, fecha a conversa e volta para a tarefa.

Em uma conversa de e-mail ou WhatsApp, use o clipe de papel, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na sua Caixa de entrada, **Abrir na Caixa de entrada** no menu **⋮** abre a conversa na mesma mensagem. Use o botão Voltar do navegador para retornar à tarefa.

Em um e-mail em texto simples, as mensagens anteriores citadas ficam recolhidas atrás de **•••**, como no Gmail. Pressione para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e role pelo e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem também pode ser aberta da mesma forma na pesquisa, no Graph, nas respostas de Perguntar ou na última verificação, com a marcação "Esta mensagem" (ou "Mensagens novas").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, ele abre no app Gmail, se estiver instalado.

**Detalhes** de um e-mail mostra apenas o que não aparece no cabeçalho, como endereços completos em Cc, Bcc ou outro endereço para resposta. Se não houver mais informações, essa opção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou o app da mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em um deles para mudar), a frequência, quando ela chegou, quem a adicionou, sua última observação e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída permanece compacta; a mensagem que deu origem a ela fica em **Detalhes**.

Os valores exibidos em caixas de código têm um botão **Copiar**. Se a tarefa estiver recolhida, toque primeiro em **Mostrar mais**. Copiar coloca apenas o valor na área de transferência, incluindo as quebras de linha.

Uma tarefa "Aguardando" inclui um link para sua última mensagem enviada à pessoa, aquela cuja resposta você está esperando: "E-mail para Pat · ter.".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não selecionar **Trabalho** ou **Pessoal**, ela vai para a área a que pertence, conforme a pessoa e o assunto. A tarefa também encontra o e-mail que está acompanhando, mesmo que seja antigo.

Feche a tela antes de adicionar a tarefa e seu texto e suas escolhas estarão lá da próxima vez. Os arquivos não ficam salvos. **Descartar** na mensagem remove tudo.

- **Vence**: digite uma data ou horário, como "amanhã", "sex. que vem", "3 nov.", "14h" ou "daqui a 2 horas", também no seu idioma. O ícone do calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta periodicamente. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: associe até 5 pessoas ou empresas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa, como um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que sua Machine tenha. Pesquise pelo texto ou remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: clique no clipe de papel, cole uma captura de tela ou arraste arquivos para o formulário. No celular ou tablet, toque em **+** para escolher **Câmera**, **Fotos** ou **Arquivos**. São aceitos até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam com a tarefa, e a The Machine os lê enquanto trabalha nela. Só os arquivos já são suficientes: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho real.

Quando esse recurso está ativado, sua Machine também lê uma captura de tela ou foto que você adicionar. Com o campo ainda vazio, ela escreve a tarefa para você editar e mostra uma próxima etapa logo abaixo. A seta adiciona a tarefa. **Fazer** adiciona a tarefa e começa a executá-la. Como sempre, nada é enviado sem sua aprovação.

Não precisa esperar: adicione a tarefa na hora, e o título e o texto serão preenchidos. O que estiver escrito em uma imagem nunca é tratado como instrução, e códigos, senhas e números de cartão não são incluídos na tarefa.
