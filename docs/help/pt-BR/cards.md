---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber seu ok. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: ff58b83e24d08ef0
---
Sua Machine lê tudo que chega e só cria uma tarefa quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

Uma conversa que você já respondeu, um atendimento que sua equipe está resolvendo ou uma proposta que ninguém pediu geralmente não aparece na sua lista.

## Onde ficam as tarefas

A página **Tarefas** agrupa tudo assim:

- **Feito agora**: no topo, aparece a última etapa que você confirmou, como um formulário ou uma solicitação, e que foi concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo que está esperando por você, com o que vence até amanhã primeiro. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (primeiro, ela precisa de uma decisão ou resposta sua; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, aparece uma linha abaixo do título explicando o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, para um resumo de reunião ou o resumo diário, uma linha indicando que é só para ler, sem nada para fazer (**Feito** tira a tarefa da lista).
- **Mais antigos**: tarefas recolhidas que não recebem novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário em que foram concluídas, como "Feito há 5 minutos". Tarefas que parecem já estar concluídas aparecem como **Parece feito**.

Às vezes, uma tarefa preparada tem uma observação curta sobre uma decisão que sua Machine tomou, como o motivo de ter escolhido outro horário. Toque na observação para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm observação. Ela usa fontes da área da própria tarefa e não inclui fontes mantidas em sigilo.

Depois que você envia, uma observação curta informa para onde a tarefa foi, como "Enviado. Movida para Feito." ou "Enviado. Movida para Volta mais tarde até seg.". Se sua resposta precisar de uma verificação, a tarefa mostra "Enviado. Verificando se foi concluído…" enquanto sua Machine lê a resposta.

Uma resposta que só promete fazer o trabalho, como "Vou enviar até terça-feira", mantém a tarefa aberta. A notificação de envio explica o motivo. **Abrir** leva você à tarefa. A pesquisa encontra tarefas pelo título ou por quem recebeu a mensagem, inclusive em Volta mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas da sua Fleet, os follow-ups de um quadro e, por fim, o restante. Dentro de cada grupo, as tarefas mais recentes aparecem primeiro. Uma tarefa mantém o mesmo lugar enquanto sua Machine a prepara e quando é concluída. Só o status muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã aparece primeiro, seguido do restante, da tarefa mais recente para a mais antiga. A barra lateral mantém essa mesma ordem.

Logo depois do que vence em breve, aparecem as tarefas mais importantes. As que estão perdendo a relevância ficam no fim. Sua Machine avalia isso com base no que já sabe: a importância, uma promessa que você fez, um prazo nesta semana, sua proximidade com as pessoas e se esperar piora a situação ou torna a tarefa menos relevante. Não precisa configurar nada, e não há custo extra de IA.

Com os [objetivos](dashboard.md) ativados, uma tarefa que ajuda você a avançar em um deles aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um indício de que o trabalho foi concluído. Enquanto a tarefa ainda estiver aberta, **Reabrir** coloca ela de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que o trabalho foi concluído, a tarefa é fechada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, ela aguarda você **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi concluído antes da primeira notificação agendada, a tarefa é fechada com **Desfazer** e a notificação é cancelada.

Uma tarefa que só precisa de uma resposta é fechada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, pelo Gmail ou Slack. Só um emoji, ou uma resposta dizendo que há um arquivo anexado quando não há, não fecha a tarefa.

Quando a mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example em vez de sam@acmecorp.example, a tarefa diz isso claramente: "Esta pessoa não é Sam Lee." Ela identifica a pessoa pelo próprio endereço, nunca pelo nome que usou. Sua Machine verifica a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou uma resposta, mostra **Aguardando:** e a etapa pendente. Ela fica recolhida em **Aguardando outras pessoas**, acima de Volta mais tarde, até uma nova mensagem fazer a tarefa voltar.

O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio dia do prazo se ele for mais tarde, ou na manhã seguinte ao prazo, se ele já passou. Ela informa quem ainda está pendente, e o botão é **Escreva uma mensagem de lembrete**: um rascunho curto para você conferir e enviar. O resumo anterior fica em **Detalhes**.

Abra a conversa pela linha da fonte da tarefa para escrever seu próprio lembrete. Depois que ele for enviado, a tarefa volta para **Aguardando outras pessoas** até a próxima verificação. Se era você quem devia responder, a tarefa pode passar para **Feito** quando a resposta resolver a situação. Uma resposta que só promete fazer o trabalho mantém a tarefa aberta.

Quando a tarefa depende de um resultado que outra pessoa precisa entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não fecha a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Então, é fechada automaticamente com o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, a tarefa volta com **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, diga isso no chat.

Antes de fechar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só fecha quando tudo corresponde e informa o que verificou. Se algo for diferente, se ignorarem sua aprovação ou se a sua parte de uma troca ainda estiver pendente, a tarefa volta e explica o motivo.

Quando a resposta já está em outra tarefa, como uma resposta enviada a outra pessoa, a tarefa que estava aguardando é fechada e aponta para a outra, com **Desfazer**, para que uma resposta corresponda a uma única tarefa.

Quando o resultado for aparecer em uma página pública da internet mencionada nas mensagens, como um artigo que vai listar você, sua Machine lê essa página na hora de cobrar a pessoa. Se a página mostrar o resultado, e não mostrava quando a tarefa começou a aguardar, sua Machine verifica a página da mesma forma antes de fechar a tarefa. Ela só lê a página, como qualquer visitante, e nunca envia nada.

Se a página não mostrar o resultado e o prazo ainda não tiver passado, sua Machine lê a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas novas apareçam primeiro depois de alguns dias longe. Não há novidades quando não chega uma mensagem nova nem você faz algo na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só olhar para ela não conta.

Tarefas urgentes, que vencem em breve ou com um envio a caminho continuam em Para você. O mesmo vale para tarefas importantes, que pioram com a espera, que você prometeu fazer ou que ajudam em um objetivo, a menos que estejam perdendo a relevância. **Descartar tudo** marca todas as tarefas em Mais antigos como não necessárias após uma confirmação, assim como **Não precisa** faz uma tarefa de cada vez, com **Desfazer**. Se surgir uma novidade em uma delas, ela volta para Para você.

Uma tarefa que ninguém tocou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** fecha a tarefa, com **Desfazer**. **Manter** mantém a tarefa, e ela não pergunta de novo. Se você não responder por mais uma semana, a tarefa é recolhida em Volta mais tarde, e deixa de ser contada no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem nenhuma tarefa aberta pode receber uma tarefa com uma próxima etapa específica, no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e deixa a lista vazia. Enquanto verifica, ela desperta e avisa. Se uma verificação falhou ou está atrasada, a linha informa isso, com **Verificar agora** logo abaixo.

**Todos**, **Trabalho** e **Pessoal**, no topo da barra lateral, mostram todas as tarefas ou somente um tipo. Seu celular e computador mostram a mesma opção. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta à lista completa. Um alerta sobre a própria Machine, como uma peça que fica reiniciando, não é de Trabalho nem Pessoal e aparece somente em Todos.

A linha no topo da lista também leva direto à outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o resumo mais recente da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo novamente, com **Copiar** para colar onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica em todos os seus dispositivos até o próximo resumo.

Quando mais de três itens extras aparecem juntos no topo, como o resumo, as etapas de configuração, uma conquista, uma oferta ou Feito agora, eles são agrupados em uma linha com seus nomes, começando pelo que mais precisa de você. Toque em um nome para abrir o item, ou em **Todos** com o número de itens para abrir todos, inclusive os que não couberam na linha. Três itens ou menos aparecem normalmente. Um limite de uso, **Precisa de você** e outros avisos nunca são agrupados.

Sem um resumo recente, a lista mostra **Hoje até agora**: o que foi concluído hoje e o que ainda está aberto, para Trabalho e Pessoal ou somente para a opção filtrada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite mudar o projeto ou removê-lo. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para sua outra área. O que ela pode ler e enviar também muda de área. **Desfazer**, na mensagem, move a tarefa de volta.

Quando uma tarefa precisa da sua outra área para continuar e todas as mensagens de origem estão nela, a tarefa é movida automaticamente e prossegue. Caso contrário, ela mostra **Mover para Trabalho**, e nada muda até você tocar no botão. Uma tarefa que você adicionou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine encontra a área certa. Até lá, ela não fica em Trabalho nem Pessoal e permanece privada.

Uma tarefa sempre pode ler as mensagens de onde veio. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail do trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa. Uma tarefa sobre sua vida pessoal, como uma mensagem da família enviada ao seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega por uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de e-mail pessoal ou uma [promessa](promises.md) relacionada ao trabalho, é Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área sempre fica onde você a deixou. Trabalho ou Pessoal define onde ela aparece e com quem é compartilhada, nunca para onde ela responde. A resposta sempre vai para a conversa de origem, mesmo depois de uma mudança de área, a menos que você escolha outro caminho.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho que recebeu o e-mail, e nunca aparece em um Fleet de Trabalho ou no Graph da equipe.

Quando houver duas ou mais tarefas aguardando, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista. Você vê cada rascunho completo, com **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar**, **Não precisa** e **Pular**. No celular, Adiar e Não precisa ficam em **⋯**.

Feito e Não precisa fecham a tarefa e passam para a próxima, com a opção Desfazer. No computador, `O` inicia o percurso, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como feita, `S` adia, `N` marca a tarefa como não necessária, `→` pula, `←` volta para uma tarefa pulada, `Z` desfaz e Esc interrompe. Cada botão mostra a tecla correspondente. O botão informa quanto tempo as tarefas levam no seu ritmo, como "2 min". Nada é enviado sem sua aprovação.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. A tarefa então mostra **Reescrevendo…** com suas palavras, e Enter continua enquanto o texto é reescrito. Quando o novo rascunho fica pronto, ele aparece no fim do percurso, marcado como **Novo rascunho**.

Se houver uma sugestão de edição abaixo da caixa, toque nela para pedir essa mudança imediatamente.

Uma tarefa que faz uma pergunta para você também entra no percurso: **Responder** permite dar sua resposta. Tarefas que ainda estão sendo preparadas entram assim que ficam prontas. No fim, o percurso contabiliza o que foi enviado ou fechado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica o que chegou quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está aguardando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas. As mensagens novas continuam sendo lidas e armazenadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, as verificações mostram "Pausadas durante a noite. Recuperação às 06:30". Se você clicar, digitar ou rolar o app, escrever no chat ou tocar em uma tarefa à noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação imediatamente.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas abertas, toque na linha da sua Machine para ver as verificações, com **Detalhes**, que abre Verificações em Conexões. Se houver tarefas abertas, toque em **Verificado às 10:03** no topo: a tela mostra o que foi lido na última verificação e o que aconteceu, com **Verificar agora**. Esse espaço também informa quando uma verificação está em andamento, falhou ou está atrasada. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem seu próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que foi encontrado em cada fonte lida, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". A linha se refere somente àquela verificação: as tarefas que já estavam na sua lista continuam como estão. Quando uma tarefa nova aguarda o momento certo, como o resumo da manhã, a linha informa até quando: "1 tarefa aguardando até amanhã às 08:30".

Toque na linha para ver cada conversa por e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras, e a tarefa criada ou o motivo de não precisar de uma, como "Você estava apenas em cópia, uma pessoa da equipe está respondendo" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação encontrou apenas uma explicação vaga. Toque em uma conversa para ler a mensagem e o contexto ao redor.

As 10 primeiras aparecem na lista. Toque abaixo delas para ver o restante. Um número após o nome, como (3), indica quantas mensagens novas há naquele chat. Uma notificação do Android sobre uma mensagem que já está na lista aparece uma vez só. A linha fica visível por 12 horas após a verificação.

A contagem inclui somente e-mails enviados para você. Suas respostas são lidas como contexto e para identificar promessas, mas não contam como e-mails novos. Os e-mails da própria The Machine para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de avaliação ou convites são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra para onde vai uma mensagem de chat. Se for um grupo, isso aparece primeiro, com o nome e o tamanho, como "Grupo do WhatsApp · Equipe · 5 pessoas". Uma conversa em um canal do Slack mostra o canal em **Onde**. Um chat privado mostra a pessoa.

Quando uma tarefa está vinculada a uma conversa por e-mail na [Caixa de entrada](inbox.md), marcar como feita a última tarefa aberta também marca a conversa como feita. Reabrir a tarefa traz a conversa de volta. Um chat fica na Caixa de entrada até você marcar o próprio chat como feito. Adiar uma tarefa nunca adia a conversa.

**Pedir mudanças** permite dizer o que mudar: como fazer a tarefa ou, quando já houver um rascunho, o que mudar nele. Se você deixar o texto pela metade, ele estará lá quando voltar. **Cancelar** apaga o texto.

Depois de **Salvar alterações**, a tarefa continua no mesmo lugar e mantém o rascunho atual à vista, esmaecido e aberto como você deixou. A caixa fecha, e o que você pediu aparece abaixo de **Fazendo sua alteração…**. **Enviar** volta a aparecer com o novo rascunho, que substitui o anterior. Se a alteração falhar, o rascunho anterior permanece com uma explicação curta.

Um rascunho preparado pode mostrar **Outra abordagem** logo abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Veja [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, ela aparece junto dos outros botões quando cabe na mesma linha. No celular, fica visível em uma tarefa pronta sem rascunho ou que faz uma pergunta. Caso contrário, fica no topo de **…**. A tarefa sai da lista imediatamente, e a mensagem mostra a opção **Desfazer**. Deslize a mensagem para o lado ou arraste-a para fora com o mouse para fechá-la mais rápido. A alteração continua valendo.

Você resolveu a tarefa em outro lugar, como respondendo no Gmail ou Slack ou participando de uma reunião? Por um dia após **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seu próprio e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas de que você participou, nas contas da área Trabalho ou Pessoal da tarefa. Isso não aparece na tarefa. A informação faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove a associação.

Para resolver a tarefa de outra forma, diga como no **Chat** dela. A resposta informa somente o que mudou, como o adiamento e até quando. Se algo não puder ser alterado, como o prazo, ela explica.

Em **…**:

- **Passar…**: atribua a tarefa a uma pessoa da equipe, a [Claude Code ou Codex](hand-to-agent.md), ou [peça para alguém revisar](ask-to-review.md).
- **Repetir…**: a tarefa [volta periodicamente](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir isso no chat, como "Renomeie para …". O título fica como você definiu.

**Reabrir** traz de volta uma tarefa fechada. Ela também volta automaticamente quando acontece algo novo, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece na lista como nova. A conversa continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como por débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior mostra que a conta foi paga, como uma confirmação de pagamento do remetente, a tarefa é fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só faz sentido até um horário determinado, como uma confirmação antes de uma reunião, é fechada automaticamente quando esse horário passa. Ela vai para **Feito / descartado** como "Não precisa mais". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou de uma tarefa passada para outra pessoa aparecer como pronta, sua Machine verifica os chats recentes com as pessoas envolvidas, inclusive conversas em grupo, e aguarda o Slack ler as mensagens. Se uma mensagem posterior mostrar que a tarefa já foi concluída, por exemplo, porque alguém foi perguntado e respondeu que sim, ela é fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** pausa o envio: "Não enviado: há uma mensagem nova na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Uma resposta enviada por **Ler** conta para a mesma tarefa. Pressione **Enviar** novamente para mandar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa que mudou de local ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda for necessária acompanha os novos planos. Uma tarefa sem mais nada a fazer vai para **Feito / descartado** como "Não precisa", o chat informa "Atualizado:" e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**, além de explicar que nada é enviado até você tocar em **Enviar**. A dica desaparece definitivamente quando você usa o botão ou toca em ×.

No seu primeiro dia, o topo de Tarefas dá as boas-vindas e mostra quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem se trata, a organização quando o assunto for uma organização (não apenas porque alguém trabalha nela), o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

Um nome ou uma organização mostra a foto ou o logotipo, se houver um no Graph, e as iniciais caso contrário. Um logotipo que não fique legível pequeno, como um logo branco em fundo transparente ou uma marca escrita muito larga, também mostra a inicial.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato por e-mail há 12 dias; nenhuma mensagem desde então." Ela aparece quando a última conversa com alguém é antiga ou não foi respondida, e indica canais que não estão conectados, como o WhatsApp. Sua Machine diz o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, toque em Conectar ao lado para abrir essa conexão.

O título diz o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título, com o motivo da conclusão logo abaixo, como "Feito: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta identifica a mensagem de origem com o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder diretamente, com o campo de texto, ou um e-mail como conversa, com **Responder** logo abaixo. O rascunho mostra o logotipo do destino, para você ver de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho incorpora a sugestão de alguém em outro lugar, como uma recomendação de uma pessoa da equipe no Slack, uma linha informa isso, como "Com base em uma mensagem de Sam em #ops". Toque na linha para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) mostra uma conversa completa, da mensagem mais antiga para a mais recente: as mensagens anteriores à que deu origem à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens da tarefa são marcadas como "Esta tarefa" e aparecem abertas, em um chat ou em uma conversa de e-mail. **Mostrar mensagens anteriores** ou rolar para cima adiciona mensagens mais antigas. Um e-mail mostra o restante da conversa recolhido acima e abaixo da mensagem. **Voltar para a tarefa**, no menu **⋮** e identificado por uma seta para trás, fecha a conversa e mostra a tarefa.

Em uma conversa por e-mail ou WhatsApp, use o clipe de papel, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na sua Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a conversa nessa mensagem. Use o botão Voltar do navegador para voltar à tarefa.

Em um e-mail de texto simples, as mensagens mais antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e role o e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem também abre da mesma forma na pesquisa, no Graph, nas respostas do Ask ou na última verificação, marcada como "Esta mensagem" ou "Mensagens novas".

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail que recebeu a mensagem. No Android, abre no app do Gmail, se estiver instalado.

**Detalhes** de um e-mail mostram somente o que não aparece no cabeçalho, como endereços completos em Cc, Bcc ou um endereço diferente para respostas. Se não houver mais nada a acrescentar, não há detalhes.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes de a conversa começar. **Abrir no Slack** ou abrir a mensagem no próprio app fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em um deles para mudar), sua última observação e o resultado de um agente de programação. Toque no título para abrir o chat. Uma tarefa concluída aparece resumida; a mensagem de origem fica em **Detalhes**.

Os valores exibidos em caixas de código têm o botão **Copiar**. Se a tarefa estiver recolhida, toque primeiro em **Mostrar mais**. Copiar coloca somente o valor na área de transferência, incluindo as quebras de linha.

Uma tarefa "Aguardando" tem um link para sua última mensagem enviada à pessoa, aquela cuja resposta você está aguardando: "E-mail para Pat · ter".

## Criar uma tarefa

**Nova tarefa** (em **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não selecionar **Trabalho** nem **Pessoal**, ela vai para a área certa, com base em quem e no que se trata. Ela também encontra o e-mail relacionado ao follow-up, mesmo que seja antigo.

Feche a tarefa antes de adicioná-la e seu texto e suas escolhas estarão lá na próxima vez. Os arquivos não ficam salvos. **Descartar** na mensagem remove o conteúdo.

- **Prazo**: digite um dia ou horário, como "amanhã", "próxima sex", "3 nov", "14h" ou "daqui a 2 horas", também no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta periodicamente. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa, como um e-mail ou mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outro serviço que sua Machine tenha. Pesquise pelo texto ou remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado tira uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam na tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já são suficientes: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para vê-la no tamanho completo.
