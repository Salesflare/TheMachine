---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber seu ok. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 89216e783d12a640
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

Uma conversa que você já respondeu, um atendimento que sua equipe está resolvendo ou uma proposta que ninguém pediu geralmente não aparece na sua lista.

## Onde ficam as tarefas

A página **Tarefas** organiza tudo assim:

- **Feito agora**: no topo, fica uma última etapa que você confirmou, como um formulário ou uma solicitação que foi concluída enquanto você estava ausente. Ela permanece ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo que está esperando por você, primeiro o que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (primeiro, ela precisa de uma decisão ou resposta sua; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo de reunião ou do resumo diário, uma linha indicando que é só para ler, sem nada a fazer (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas sem novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [vão ser enviadas mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, começando pela mais recente, com o horário da conclusão, como "Concluída há 5 minutos". As tarefas que parecem já estar concluídas aparecem como **Parece feito**.

Às vezes, uma tarefa preparada tem uma nota curta sobre uma escolha que sua Machine fez, como o motivo de ter escolhido outro horário. Toque na nota para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm nota. Ela usa fontes da área da própria tarefa e não inclui fontes mantidas em privado.

Depois que você envia, uma nota curta informa para onde a tarefa foi, como "Enviada. Movida para Feito." ou "Enviada. Movida para Mais tarde até seg.". Uma resposta que só promete fazer o trabalho, como "Vou enviar até terça", mantém a tarefa aberta: "Enviada. Mantida aberta." **Abrir** leva você até ela. A pesquisa encontra tarefas pelo título ou por quem recebeu a mensagem, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, os follow-ups de um quadro e, por fim, o restante. Dentro de cada grupo, as tarefas aparecem da mais recente para a mais antiga. Uma tarefa mantém sua posição enquanto sua Machine a prepara e quando é concluída: só o marcador muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã aparece primeiro, e o restante vem da tarefa mais recente para a mais antiga. A barra lateral mantém a mesma ordem.

Depois do que vence em breve, vêm as tarefas mais importantes. As que estão perdendo a relevância ficam por último. Sua Machine avalia isso com base no que já sabe: o quanto importa, uma promessa que você fez, um prazo nesta semana, sua proximidade com as pessoas e se esperar piora a situação ou reduz a relevância. Você não precisa configurar nada e não há custo extra de IA.

Com os [objetivos](dashboard.md) ativados, uma tarefa que ajuda a alcançar um dos seus objetivos aparece antes de outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um indício de que o trabalho foi concluído. Enquanto a tarefa continuar aberta, **Reabrir** a coloca de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que a tarefa foi concluída, ela é encerrada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, ela aguarda você tocar em **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi concluído antes do primeiro aviso programado, a tarefa será encerrada com a opção **Desfazer** e o aviso será cancelado.

Uma tarefa que só precisa de uma resposta sua é encerrada automaticamente quando sua Machine lê a resposta enviada, por exemplo, no Gmail ou no Slack. Um emoji sozinho ou uma resposta dizendo que um arquivo está anexado quando não está não encerra a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example para sam@acmecorp.example, a tarefa informa isso claramente: "Esta pessoa não é Sam Lee." Ela identifica a pessoa pelo próprio endereço, nunca pelo nome usado na mensagem. Sua Machine confirma a mensagem com a pessoa do endereço que você já tem, nunca com quem a enviou.

Uma tarefa que ainda está esperando outra pessoa, como uma revisão ou resposta, mostra a etapa em **Aguardando:**. Ela fica em **Aguardando outras pessoas**, recolhida acima de Volta mais tarde, até uma nova mensagem trazê-la de volta.

O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio dia do prazo se ele for mais tarde, ou na manhã seguinte quando o prazo já passou. Ela informa quem ainda precisa responder, e o botão é **Escreva uma mensagem de lembrete**: um rascunho curto para você conferir e enviar. O resumo anterior fica em **Detalhes**.

Abra a conversa pela linha da fonte da tarefa para escrever seu próprio lembrete. Depois que ele for enviado, a tarefa volta para **Aguardando outras pessoas** até a próxima verificação. Se era você quem devia responder, a tarefa pode ir para **Feito** quando a resposta resolver a questão. Uma resposta que só promete fazer o trabalho mantém a tarefa aberta.

Quando a tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem confirmar o resultado. Então, ela é encerrada automaticamente com o resultado e a opção **Desfazer**. Se ninguém responder até a hora de cobrar, a tarefa volta com **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, fale com ela no chat.

Antes de encerrar a tarefa, sua Machine confere o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa quando tudo corresponde e informa o que conferiu. Se algo estiver diferente, se não tiverem esperado sua aprovação ou se sua parte de uma troca ainda estiver pendente, a tarefa volta e informa o motivo.

Quando a resposta da outra pessoa já aparece em outra tarefa, como uma resposta a ela, a tarefa que estava esperando é encerrada e aponta para a outra, com a opção **Desfazer**, para que uma resposta corresponda a uma só tarefa.

Quando o resultado for aparecer em uma página pública que as mensagens mencionam, como um artigo que vai listar você, sua Machine consulta a página na hora de cobrar. Se o resultado aparecer lá, mas não aparecia quando a tarefa começou a aguardar, ela confere a página do mesmo jeito antes de encerrar a tarefa. Sua Machine apenas lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver chegado, sua Machine consulta a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com a indicação "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas recentes apareçam primeiro quando você voltar depois de alguns dias. Não há novidades quando não chegam mensagens novas e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só olhar a tarefa não conta.

Tarefas urgentes, que vencem em breve ou que têm um envio em andamento continuam em Para você. O mesmo vale para tarefas importantes, que pioram com a espera, que envolvem uma promessa sua ou que ajudam a alcançar um objetivo, a menos que estejam perdendo a relevância. **Descartar tudo** marca todas as tarefas de Mais antigos como não necessárias depois de uma confirmação, assim como **Não precisa** faz com cada uma, com a opção **Desfazer**. Qualquer novidade em uma tarefa a traz de volta para Para você.

Uma tarefa sem atividade por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa e ela não pergunta de novo. Se não houver resposta por mais uma semana, ela é recolhida em Volta mais tarde, e deixa de contar no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem tarefas abertas pode receber uma tarefa com uma próxima etapa específica. No máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e deixa a lista vazia. Enquanto verifica, ela desperta e avisa. Se uma verificação falhar ou atrasar, a linha informa isso, com **Verificar agora** logo abaixo.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou só um tipo. Seu celular e computador mostram a mesma opção. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta à lista completa. Um alerta sobre a própria Machine, como uma peça que fica reiniciando, não é de Trabalho nem Pessoal e aparece somente em Todos.

A linha no topo da lista também permite alternar diretamente para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do último resumo da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo novamente, com a opção **Copiar** para colá-lo onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica em todos os seus dispositivos até o próximo resumo.

Quando mais de três itens extras aparecem juntos ali em cima, como o resumo, as etapas de configuração, um marco, uma oferta ou Feito agora, eles são recolhidos em uma linha com seus nomes, começando pelo que mais precisa de você. Toque em um nome para abrir esse item ou em **Todos** e no número ao lado para abrir todos, inclusive os que não couberam na linha. Três itens ou menos aparecem normalmente. Um limite de uso, **Precisa de você** e outros avisos nunca são recolhidos.

Quando não há um resumo recente, aparece **Hoje até agora**: o que foi feito hoje e o que ainda está em aberto, em Trabalho e Pessoal ou somente na opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite alterar o projeto ou removê-lo. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para a outra área. O acesso ao que ela pode ler e enviar também muda. **Desfazer**, na mensagem, move a tarefa de volta.

Quando uma tarefa precisa da outra área para continuar e todas as mensagens de origem estão lá, ela é movida para essa área e continua sozinha. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar no botão. Uma tarefa que você criou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine descobre a área a que pertence. Até lá, ela não aparece em Trabalho nem Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens que deram origem a ela. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de entrada de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa, e uma tarefa sobre a sua vida pessoal, como uma mensagem da família para seu endereço de trabalho, é Pessoal desde o início.

Um trabalho que chega a uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) relacionada ao trabalho, é de Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área sempre fica onde você a colocou. Trabalho ou Pessoal determina onde a tarefa aparece e com quem é compartilhada, nunca para onde ela responde: a resposta sempre vai para onde está a conversa, mesmo depois de uma mudança, a menos que você escolha outra opção.

Mesmo sendo Pessoal, essa tarefa responde pelo endereço de trabalho onde o e-mail chegou, e nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Quando há duas ou mais tarefas aguardando, **Percorrer**, no cabeçalho de Para você, permite passar por elas uma de cada vez, na ordem da lista, com cada rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar**, **Não precisa** e **Pular**. No celular, Adiar e Não precisa ficam em **⋯**.

Feito e Não precisa encerram a tarefa e avançam para a próxima, com a opção Desfazer. No computador, `O` inicia a sequência, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como concluída, `S` adia, `N` marca como não necessária, `→` pula, `←` volta para uma tarefa pulada, `Z` desfaz a ação e Esc interrompe a sequência. Cada botão mostra o atalho correspondente. O botão informa quanto tempo as tarefas levam no seu ritmo, como "2 min". Nada é enviado sem sua aprovação.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o texto que você escreveu, e Esc volta para a tarefa. A tarefa mostra **Reescrevendo…** e o texto que você enviou. Enter avança enquanto ela é reescrita. Quando o novo rascunho fica pronto, a tarefa volta no fim da sequência, marcada como **Novo rascunho**.

Se houver uma sugestão de edição abaixo da caixa, toque nela para pedir essa mudança imediatamente.

Uma tarefa que faz uma pergunta também entra na sequência: **Responder** permite enviar sua resposta. Tarefas que ainda estão sendo preparadas entram assim que ficam prontas. No fim, a sequência contabiliza o que foi enviado ou encerrado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Mensagens novas no WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica as mensagens recebidas quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está aguardando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas: as mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Verificações, em Conexões, aparece "Pausadas durante a noite. Atualização às 06:30". Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações continuam normalmente até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação imediatamente.

**Verificar agora** lê todas as fontes na hora. Se não houver tarefas abertas, toque na linha da sua Machine para vê-la, com **Detalhes**, que abre Verificações em Conexões. Se houver tarefas abertas, toque em **Verificado às 10:03** no topo: aparece o que foi lido na última verificação e o resultado, com a opção **Verificar agora**. Esse espaço também informa quando uma verificação está em andamento, falhou ou atrasou. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que foi encontrado em todas as fontes lidas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". Ela mostra somente o resultado dessa verificação: as tarefas que já estavam na lista continuam como estavam. Quando uma tarefa nova fica aguardando um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa aguardando até amanhã às 08:30".

Toque na linha para ver cada conversa por e-mail, chat e notificação, junto do ícone do serviço de origem: quem escreveu, o assunto ou as primeiras palavras, e a nova tarefa ou o motivo de não ter sido necessário fazer nada, como "Só em cópia, uma pessoa da equipe está respondendo" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação encontrou apenas um motivo vago. Toque em uma delas para ler a mensagem e o que foi dito ao redor.

As primeiras 10 aparecem na lista. Toque abaixo delas para ver o restante. Um número depois de um nome, como (3), indica quantas mensagens novas esse chat tem. Uma notificação do Android sobre uma mensagem que já aparece na lista é mostrada uma só vez. A linha fica visível por 12 horas após a verificação.

A contagem inclui apenas os e-mails que chegam para você. Suas próprias respostas são lidas para entender o contexto e as promessas, mas não contam como e-mails novos. Os e-mails que sua Machine envia para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com a opção **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra para onde vai uma mensagem de chat. Se for um grupo, isso aparece primeiro, com o nome e o número de pessoas, como "Grupo do WhatsApp · Equipe · 5 pessoas". Em um thread de um canal do Slack, o canal aparece abaixo de **Onde**. Em um chat privado, aparece a pessoa.

Quando uma tarefa está ligada a uma conversa por e-mail na [Caixa de entrada](inbox.md), marcar como concluída a última tarefa aberta também marca a conversa como concluída. Reabrir a tarefa traz a conversa de volta. Um chat permanece na Caixa de entrada até você marcar o próprio chat como concluído. Adiar uma tarefa nunca adia a conversa.

**Pedir mudanças** pergunta o que você quer alterar: como fazer a tarefa ou, quando o rascunho estiver pronto, o que mudar nele. Se você deixar o texto pela metade, ele estará lá quando voltar. **Cancelar** apaga o texto.

Depois de tocar em **Salvar alterações**, a tarefa continua no mesmo lugar e o rascunho atual permanece visível, esmaecido e aberto como você deixou. O que você pediu aparece em **Fazendo sua alteração…**, no lugar onde digitou. **Enviar** volta com o novo rascunho, que substitui o anterior. Se a alteração falhar, o rascunho antigo permanece com uma explicação curta.

Um rascunho preparado pode oferecer **Outra abordagem** logo abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Veja [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como feito** significa que a tarefa foi resolvida. No computador, a opção aparece junto dos outros botões quando todos cabem em uma linha. No celular, fica visível em uma tarefa pronta sem rascunho ou que faz uma pergunta. Nos outros casos, fica no topo de **…**. A tarefa sai da lista imediatamente, com a opção **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste-a para fora com o mouse para fechá-la mais rápido. A alteração é mantida.

Você resolveu a tarefa em outro lugar, como respondendo no Gmail ou no Slack, ou participando de uma reunião? Durante um dia depois de **Marcar como feito**, sua Machine vincula o que você fez em outro lugar à tarefa: seu próprio e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas da qual você participou, nas contas da área de Trabalho ou Pessoal da tarefa. Isso não aparece na tarefa. Faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove o vínculo.

Para concluir a tarefa de outro jeito, diga como no **Chat** dela. A resposta informa somente o que mudou, como o adiamento e até quando. Se não foi possível alterar algo, como uma data de vencimento, ela avisa.

Em **…**:

- **Passar…**: encaminhe a tarefa a uma pessoa da equipe, ao [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta periodicamente](recurring.md).
- **Não precisa**: a tarefa é removida. Você também pode escolher o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir no chat, por exemplo: "Mude o nome para…". O título escolhido fica salvo.

**Reabrir** traz de volta uma tarefa encerrada. Ela também volta automaticamente quando acontece algo novo, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece como nova na lista. A conversa continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como débito automático ou cartão já cadastrado, não viram tarefas. Quando um e-mail posterior confirma o pagamento, como uma mensagem do remetente avisando que o pagamento foi recebido, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só faz sentido até um horário específico, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** com a indicação "Não precisa mais". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou de um repasse para outra pessoa aparecer como pronto, sua Machine verifica os chats recentes com as pessoas envolvidas, inclusive conversas em grupo, e aguarda o Slack lê-los. Quando uma mensagem posterior mostra que a tarefa já foi concluída, por exemplo, porque fizeram o pedido e a pessoa aceitou, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** será pausado: "Não enviado: mensagem nova no thread". A tarefa mostra essa mensagem com as opções **Ler** e **Refazer para esta mensagem**. Toque em **Enviar** novamente para mandar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa que mudou de local ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que continua relevante acompanha o novo plano. Se não houver mais nada a fazer, ela vai para **Feito / descartado** com a indicação "Não precisa", o chat informa "Atualizado:" e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**, além de explicar que nada é enviado até você tocar em **Enviar**. A dica desaparece definitivamente depois que você usa o botão correspondente ou toca em ×.

No seu primeiro dia, o topo de Tarefas dá as boas-vindas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem se trata, a organização quando o assunto envolve uma (não apenas porque alguém trabalha lá), o projeto, se é de Trabalho ou Pessoal e quando chegou. Toque em um nome para abrir a página da pessoa no Graph.

Os nomes de pessoas e organizações mostram uma foto ou um logotipo quando há um no Graph, e as iniciais quando não há. Um logotipo que não fique legível em tamanho pequeno, como texto branco em fundo transparente ou um logotipo horizontal com o nome, também é substituído pela inicial.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail. Nenhuma novidade desde então." Ela aparece quando a última mensagem da pessoa é antiga ou não foi respondida, e menciona canais que não estão conectados, como o WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a linha mencionar um canal que não está conectado, toque em Conectar ao lado dele para abrir essa conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título, com o resultado abaixo, como "Concluída: Sam assinou na terça-feira".

Uma linha discreta acima do rascunho identifica a mensagem de origem, com o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder como uma conversa, com o campo para digitar, ou um e-mail aberto como thread, com **Responder** logo abaixo. O rascunho mostra o logotipo do serviço para o qual será enviado, para você saber na hora se é uma resposta no Slack ou por e-mail.

Quando o rascunho se baseia na contribuição de alguém em outro lugar, como uma sugestão de uma pessoa da equipe no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa, da mensagem mais antiga à mais recente: as mensagens anteriores à que originou a tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa são marcadas como "Esta tarefa" e ficam abertas no chat ou na conversa por e-mail. **Mostrar mensagens anteriores** ou rolar a tela para cima mostra mensagens mais antigas. Em um e-mail, o restante do thread fica recolhido acima e abaixo da mensagem. **Voltar para a tarefa**, identificada por uma seta para trás no menu **⋮**, fecha a conversa e volta à tarefa.

Em uma conversa por e-mail ou WhatsApp, use o clipe, cole uma captura de tela na resposta ou solte arquivos na conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a conversa na mesma mensagem. Use o botão Voltar do navegador para retornar à tarefa.

Em um e-mail de texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque ali para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e role o e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem também é aberta do mesmo jeito na pesquisa, no Graph, nas respostas do Ask ou na última verificação, marcada como "Esta mensagem" ou "Mensagens novas".

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, ele abre no app do Gmail, se você tiver o app.

**Detalhes** de um e-mail mostra somente o que não aparece no cabeçalho, como os endereços completos em Cc, Bcc ou outro endereço para resposta. Se não houver nada a acrescentar, a seção não aparece.

Uma resposta em um thread do Slack também mostra o que foi dito antes de o thread começar. **Abrir no Slack** ou abrir no próprio app da mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto, a área (toque para alterar), sua última nota e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída aparece de forma resumida; a mensagem de origem fica em **Detalhes**.

Uma tarefa "Aguardando" vincula a última mensagem que você enviou à outra pessoa, aquela cuja resposta você está esperando: "E-mail para Pat · ter".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, a tarefa vai para a área correta, de acordo com as pessoas e o assunto. Ela também encontra o e-mail ao qual a tarefa dá follow-up, mesmo que seja antigo.

Se você fechar a tarefa antes de adicioná-la, o texto e as opções estarão lá na próxima vez. Os arquivos não ficam salvos. **Descartar** na mensagem os remove.

- **Vence**: digite um dia ou horário, como "amanhã", "sex. que vem", "3 nov.", "14h" ou "daqui a 2 horas", inclusive no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta periodicamente. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule as pessoas ou empresas relacionadas à tarefa, até 5.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa: um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que sua Machine tenha. Pesquise pelo texto ou remetente. Cada resultado mostra de onde veio, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou solte arquivos no formulário. No celular, a câmera ao lado tira uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). × remove um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche a tarefa usando um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para vê-la em tamanho original.
