---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para você aprovar. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 1de90b8d9b8d0023
---
Sua Machine lê tudo o que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, não importa quantas mensagens ele envolva.

Um chat que você já respondeu, uma conversa de suporte que sua equipe está resolvendo ou uma proposta que ninguém pediu geralmente ficam fora da sua lista.

## Onde as tarefas ficam

A página **Tarefas** organiza tudo assim:

- **Feito agora**: no topo, mostra a última etapa que você confirmou, como um formulário ou chamado, concluída enquanto você estava ausente. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo o que está esperando por você, com o que vence até amanhã no início. Cada tarefa mostra **Preparada** (há um rascunho ou resultado pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (primeiro, ela precisa de uma decisão ou resposta sua; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo para uma reunião ou do resumo diário, uma linha indicando que é só para ler, sem nada a fazer (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas sem novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cuja próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário em que foram concluídas, como "Feito há 5 minutos". Tarefas que parecem já ter sido concluídas são marcadas como **Parece feito**.

Às vezes, uma tarefa preparada traz uma observação curta sobre uma decisão da sua Machine, como o motivo de ter escolhido outro horário. Toque na observação para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm observação. A tarefa usa fontes da própria área e deixa de fora as fontes mantidas em privado.

Depois que você envia algo, uma observação curta informa para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Se sua resposta precisar ser verificada, a tarefa mostra "Enviado. Verificando se foi concluído…" enquanto sua Machine lê a resposta.

Uma resposta que só promete realizar o trabalho, como "Vou enviar até terça-feira", não conclui a tarefa. O aviso de envio explica o motivo. **Abrir** leva você à tarefa. A pesquisa encontra tarefas pelo título ou pela pessoa para quem foram enviadas, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, os follow-ups de um quadro e, por último, o restante. Em cada grupo, a ordem é da mais recente para a mais antiga. Uma tarefa mantém a posição enquanto sua Machine a prepara e quando é concluída. Só o indicador muda. Nos outros grupos abertos, as tarefas atrasadas ou que vencem até amanhã aparecem primeiro, e o restante fica em ordem da mais recente para a mais antiga. A barra lateral mantém a mesma ordem.

Logo depois do que vence em breve, aparecem as tarefas mais importantes. As que estão perdendo a relevância ficam no fim. Sua Machine avalia isso com base no que já sabe: a importância, uma promessa que você fez, um prazo nesta semana, sua proximidade com as pessoas e se esperar piora a situação ou torna a tarefa menos relevante. Não é preciso configurar nada nem há custo extra de IA.

Com [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um indício de que o trabalho foi concluído. Enquanto a tarefa ainda estiver aberta, **Reabrir** coloca a tarefa de volta na sua lista e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem indica que o trabalho foi concluído, a tarefa é encerrada automaticamente depois de um dia, com **Desfazer**. Caso contrário, ela espera você **Marcar como feito**.

Se uma mensagem indicar que o trabalho foi concluído antes do primeiro aviso programado, a tarefa é encerrada com **Desfazer**, e o aviso é cancelado.

Uma tarefa que só precisa de uma resposta sua é encerrada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou no Slack. Um emoji sozinho ou uma resposta que diz que há um arquivo anexado quando não há nenhum não encerra a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example para sam@acmecorp.example, a tarefa avisa isso claramente: "Esta não é a Sam Lee.". Ela identifica a pessoa pelo endereço dela, nunca pelo nome que usou. Sua Machine verifica esse tipo de mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda está esperando outra pessoa, como uma revisão ou resposta, indica **Aguardando:** e a etapa. Ela fica em **Aguardando outras pessoas** até uma nova mensagem ou o próximo horário de acompanhamento trazê-la de volta. Para esperar somente a resposta da pessoa, peça para não receber lembretes no chat da tarefa.

Uma tarefa que está esperando uma data fica em **Volta mais tarde** e mostra quando retorna. Se sua Machine prometeu verificar algo, ela faz a verificação nessa data e traz o que encontrou. Veja [Adiar](snooze.md).

O mesmo acontece depois que você envia uma pergunta: a tarefa retorna na manhã anterior ao prazo, no próprio prazo se ele for mais tarde no mesmo dia, ou na manhã seguinte depois do prazo. Ela informa quem ainda precisa responder e mostra o botão **Escreva uma mensagem de lembrete**: um rascunho curto para você revisar e enviar. O resumo anterior fica em **Detalhes**.

Abra a conversa pela linha da fonte da tarefa para escrever seu próprio lembrete. Depois do envio, a tarefa volta para **Aguardando outras pessoas** até a próxima verificação. Se você estava devendo a resposta, a tarefa pode ir para **Feito** quando a resposta resolver o assunto. Uma resposta que só promete realizar o trabalho não encerra a tarefa.

Quando a tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem indicar que o resultado chegou. Então, ela é encerrada automaticamente com o resultado e **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, a tarefa volta com **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, diga isso no chat.

Antes de encerrar a tarefa, sua Machine confere o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra quando tudo corresponde ao combinado e informa o que verificou. Se houver alguma diferença, se a pessoa não esperou sua aprovação ou se a sua parte de uma troca ainda estiver pendente, a tarefa volta e explica o motivo.

Quando a resposta da outra pessoa já está em outra tarefa, como uma resposta a ela, a tarefa que estava aguardando é encerrada e aponta para a outra, com **Desfazer**, para que uma resposta corresponda a uma tarefa só.

Quando o resultado aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai listar você, sua Machine acessa a página na hora de cobrar a pessoa. Se o resultado estiver na página e não estava lá quando a tarefa começou a aguardar, ela também é verificada dessa forma antes de ser encerrada. Sua Machine só lê a página, como qualquer visitante faria, e nunca envia nada.

Se o resultado não estiver na página e o prazo ainda não tiver passado, sua Machine acessa a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas recentes apareçam primeiro depois de alguns dias longe. Não há novidades quando não chega nenhuma mensagem nova e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só abrir a tarefa não conta.

Tarefas urgentes, que vencem em breve ou que têm um envio em andamento continuam em Para você. O mesmo vale para as importantes, as que pioram com a espera, as que você prometeu e as que ajudam um objetivo, a menos que estejam perdendo a relevância. **Descartar tudo** marca todas as tarefas de Mais antigos como desnecessárias depois de uma confirmação, assim como **Não precisa** faz uma por vez, com **Desfazer**. Quando uma delas recebe uma novidade, volta para Para você.

Uma tarefa que ninguém abriu por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com **Desfazer**. **Manter** mantém a tarefa e ela não pergunta de novo. Se ninguém responder durante mais uma semana, a tarefa fica recolhida em Volta mais tarde, e deixa de ser contabilizada no ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma nova mensagem faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem nada em aberto pode receber uma tarefa com uma próxima etapa específica, no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa com a lista vazia. Enquanto faz uma verificação, ela desperta e avisa. Se uma verificação falhar ou atrasar, a linha informa isso e mostra **Verificar agora** logo abaixo.

**Todos**, **Trabalho** e **Pessoal**, no topo da barra lateral, mostram todas as tarefas ou só um tipo. Seu celular e computador mostram a mesma opção. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta à lista completa. Um aviso sobre a própria Machine, como uma peça que reinicia sem parar, não é de Trabalho nem Pessoal e só aparece em Todos.

A linha no topo da lista também permite mudar diretamente para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do último resumo da manhã ou do fim do dia e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo de novo e use **Copiar** para colar em qualquer lugar. Depois que você abre o resumo ou toca no **×**, ele aparece em todos os seus dispositivos até o próximo resumo.

Quando mais de três itens extras aparecem ali juntos, como o resumo, as etapas de configuração, uma conquista, uma oferta ou Feito agora, eles são recolhidos em uma linha com seus nomes, começando pelo que mais precisa de você. Toque em um nome para abrir esse item ou em **Todos** com o número para abrir todos, inclusive os que não couberam na linha. Com três itens ou menos, eles aparecem normalmente. Um limite de uso, **Precisa de você** e outros avisos nunca são recolhidos.

Quando não há um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que ainda está em aberto, em Trabalho e Pessoal ou somente na área selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite trocar o projeto ou removê-lo. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para a outra área. O que ela pode ler e enviar também muda. **Desfazer**, na mensagem, move a tarefa de volta.

Quando uma tarefa precisa da outra área para continuar e todas as mensagens de origem estão nela, a tarefa muda de área automaticamente e continua. Caso contrário, aparece **Mover para Trabalho**, e nada é movido até você tocar nele. Uma tarefa que você adicionou sem escolher Trabalho ou Pessoal muda de área automaticamente quando encontra a área certa. Até lá, ela não aparece como Trabalho nem Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de origem. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa. Já uma tarefa sobre a sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega por uma conta pessoal, como um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) sobre trabalho, é de Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área sempre permanece onde você a deixou. Trabalho ou Pessoal define onde a tarefa aparece e com quem é compartilhada, nunca para onde ela responde. A resposta sempre vai para a conversa de origem, mesmo depois de uma mudança de área, a menos que você escolha outra opção.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho em que o e-mail chegou e nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Quando há duas ou mais tarefas aguardando, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista, e mostra cada rascunho completo, com **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar**, **Não precisa** e **Pular**. No celular, **Adiar** e **Não precisa** ficam em **⋯**.

Feito e Não precisa encerram a tarefa e passam para a próxima, com Desfazer. No computador, `O` inicia o processo, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como feita, `S` adia, `N` marca como desnecessária, `→` pula, `←` volta para uma tarefa pulada, `Z` desfaz e Esc interrompe. Cada botão mostra sua tecla. O botão informa quanto tempo as tarefas levam no seu ritmo, como "2 min". Nada é enviado sem sua aprovação.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta à tarefa. A tarefa mostra **Reescrevendo…** com as suas palavras, e Enter continua enquanto o texto é reescrito. Quando o novo rascunho fica pronto, ele volta no fim do processo, marcado como **Novo rascunho**.

Se houver uma sugestão de edição abaixo da caixa, toque nela para pedir essa mudança na hora.

Uma tarefa que faz uma pergunta para você também entra no processo: **Responder** registra sua resposta. Tarefas que ainda estão sendo preparadas entram assim que ficam prontas. No fim, o processo contabiliza o que foi enviado ou encerrado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Novas mensagens do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica o que chegou quando há 40 mensagens esperando ou quando a mensagem mais antiga de uma pessoa está esperando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas. As novas mensagens continuam sendo lidas e guardadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, a opção Verificações mostra "Pausadas durante a noite, serão retomadas às 06:30". Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa à noite, as verificações funcionam normalmente até você ficar uma hora sem usar o app. **Verificar agora** sempre faz uma verificação na hora.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas em aberto, toque na linha da sua Machine para abrir **Detalhes**, que leva às verificações em Conexões. Se houver tarefas em aberto, toque em **Verificado às 10:03** no topo: a tela mostra o que a última verificação leu e o que aconteceu, além de **Verificar agora**. Esse espaço também informa quando uma verificação está em andamento, falhou ou atrasou. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem seu próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que encontrou em todas as fontes consultadas, como "Verificadas 13 mensagens às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". Ela mostra apenas o resultado dessa verificação: as tarefas que já estavam na sua lista continuam como estão. Quando uma tarefa nova espera o momento certo, como o resumo da manhã, a linha informa até quando ela fica esperando: "1 tarefa aguardando até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras e a nova tarefa ou o motivo de não precisar de nada, como "Só em cópia, uma pessoa da equipe está respondendo" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação só encontrou um motivo vago. Toque em uma delas para ler a mensagem e o que foi dito antes ou depois.

As 10 primeiras aparecem na tela. Toque abaixo delas para ver o restante. Um número depois do nome, como (3), indica quantas mensagens novas aquele chat tem. Uma notificação do Android sobre uma mensagem que já está na lista aparece uma vez só. A linha fica visível por 12 horas após a verificação.

A contagem inclui apenas os e-mails enviados para você. Suas respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os e-mails que a própria The Machine envia para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra para onde vai uma mensagem de chat. Primeiro, um grupo é identificado com o nome e o tamanho, como "Grupo do WhatsApp · Equipe · 5 pessoas". Em um canal do Slack, a linha **Onde** mostra o canal. Em um chat privado, aparece a pessoa.

Quando uma tarefa está vinculada a uma conversa de e-mail na [Caixa de entrada](inbox.md), marcar como feita a última tarefa em aberto também marca a conversa como feita. Reabrir a tarefa também reabre a conversa. Um chat continua na Caixa de entrada até você marcá-lo como feito. Adiar uma tarefa nunca adia a conversa.

**Pedir mudanças** permite explicar o que mudar: como fazer a tarefa ou, quando há um rascunho pronto, o que mudar nele. Se você deixar o texto pela metade, ele estará ali quando voltar. **Cancelar** descarta o texto.

Depois de **Salvar alterações**, a tarefa continua no mesmo lugar e mantém o rascunho atual à vista, esmaecido e aberto como você deixou. A caixa fecha, e o que você pediu aparece abaixo de **Fazendo sua alteração…**. **Enviar** volta a aparecer com o novo rascunho, que substitui o anterior. Se a alteração falhar, o rascunho anterior continua, com uma explicação curta.

Um rascunho preparado pode mostrar **Outra abordagem** logo abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Veja [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como feito** significa que a tarefa foi resolvida. No computador, o botão fica com os outros quando cabe em uma linha. No celular, ele aparece em uma tarefa pronta sem rascunho ou que faz uma pergunta. Caso contrário, fica no topo de **…**. A tarefa sai da lista na hora, com **Desfazer** na mensagem. Deslize a mensagem para dispensá-la ou arraste-a para fora com o mouse para fechá-la antes. A alteração continua valendo.

Você resolveu por outro meio, como responder no Gmail ou Slack ou participar de uma reunião? Durante um dia depois de **Marcar como feito**, sua Machine vincula à tarefa o que você fez em outro lugar: seu próprio e-mail ou mensagem de chat para as pessoas envolvidas ou uma reunião com elas de que você participou, nas contas da área de Trabalho ou Pessoal. Isso não aparece na tarefa. Faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove esse registro.

Para resolver a tarefa de outro jeito, diga como no **Chat** dela. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não foi possível mudar algo, como uma data de vencimento, ela avisa.

Em **…**:

- **Passar…**: atribua a tarefa a alguém da equipe, ao [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta em uma frequência definida](recurring.md).
- **Não precisa**: a tarefa é removida. Se quiser, escolha um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir isso no chat dela, como em "Renomeie para…". O título fica como você definiu.

**Reabrir** traz de volta uma tarefa encerrada. Ela também volta automaticamente quando algo novo acontece, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e entra na lista como nova. A conversa continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior indica que a conta foi paga, como uma confirmação do remetente, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só fazia sentido até um horário definido, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não é mais necessário". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou repasse para outra pessoa aparecer como pronto, sua Machine confere os chats recentes que você teve com as pessoas envolvidas, inclusive chats em grupo, e espera o Slack ler as mensagens. Quando uma mensagem posterior indica que a tarefa já foi concluída, como quando alguém foi consultado e disse que sim, ela é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** fica bloqueado: "Não enviado: nova mensagem na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Uma resposta enviada por **Ler** conta para a mesma tarefa. Toque em **Enviar** de novo para enviar o rascunho como está.

Quando uma mensagem mais recente mudar o plano, como uma festa transferida para outro local ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda for necessária acompanha o novo plano. Uma tarefa sem nada a fazer vai para **Feito / descartado** como "Não precisa". O chat informa "Atualizado:" e explica o motivo. **Desfazer** traz a tarefa de volta por um dia.

Nas suas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**, além de avisar que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez depois que você usa o botão ou toca em ×.

No seu primeiro dia, uma mensagem no topo de Tarefas dá as boas-vindas e identifica quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo mostra de quem ou do que ela trata, a organização quando for relevante (não apenas porque alguém trabalha lá), o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

Um nome ou uma organização mostra a foto ou o logotipo quando o Graph tem um. Caso contrário, aparecem as iniciais. Um logotipo difícil de ler nesse tamanho, como texto branco em fundo transparente ou uma marca muito larga, também aparece como inicial.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail; nada desde então". Ela aparece quando a última conversa com a pessoa é antiga ou não teve resposta e indica canais que não estão conectados, como WhatsApp. Sua Machine diz o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, **Conectar**, ao lado dele, abre essa conexão.

O título diz o que precisa ser feito e só muda quando isso também muda. Uma tarefa concluída mantém o título e mostra como foi encerrada logo abaixo, como "Feito: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta identifica a mensagem de origem, com o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder no próprio chat, com o campo para digitar, ou um e-mail como conversa, com **Responder** logo abaixo. O rascunho mostra o logotipo do destino, para você ver na hora se é uma resposta no Slack ou um e-mail.

Quando o rascunho se baseia na contribuição de alguém em outro lugar, como uma sugestão de uma pessoa da equipe no Slack, uma linha informa isso, como "Com base em Sam em #ops". Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores à que deu origem à tarefa e as respostas que vieram depois. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens da tarefa são marcadas como "Esta tarefa" e ficam abertas na visualização, no chat e na conversa de e-mail. **Mostrar mensagens anteriores**, ou rolar para cima, adiciona mensagens mais antigas. O restante da conversa de e-mail fica recolhido acima e abaixo da mensagem. **Voltar para a tarefa**, no menu **⋮** e marcado com uma seta para trás, fecha a conversa e mostra a tarefa.

Em uma conversa de e-mail ou WhatsApp, use o clipe de papel, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a conversa na mesma mensagem. Use o botão Voltar do navegador para voltar à tarefa.

Em um e-mail em texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque para vê-las. Links e endereços aparecem como links, nunca como texto `<mailto:…>` puro.

Leia e percorra um e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem também abre dessa forma pela pesquisa, pelo Graph, pelas respostas do Ask ou pela última verificação, marcada como "Esta mensagem" (ou "Mensagens novas").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, o e-mail abre no app Gmail, se você tiver o app.

**Detalhes** de um e-mail mostram somente as informações que não aparecem no cabeçalho, como endereços completos em Cc, Cco ou um endereço diferente para respostas. Se não houver mais nada para mostrar, essa seção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou abrir no próprio app da mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em um deles para mudar), sua última observação e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída fica resumida; a mensagem de origem aparece em **Detalhes**.

Os valores exibidos em caixas de código têm um botão **Copiar**. Se a tarefa estiver recolhida, toque primeiro em **Mostrar mais**. Copiar coloca só o valor na área de transferência, inclusive as quebras de linha.

Uma tarefa "Aguardando" tem um link para sua última mensagem à pessoa, aquela cuja resposta você está esperando: "E-mail para Pat · ter".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criá-la não envia nada. Se você não escolher **Trabalho** nem **Pessoal**, ela vai para a área adequada, de acordo com as pessoas e o assunto. Ela também encontra o e-mail ao qual o follow-up está relacionado, mesmo que seja antigo.

Se você fechar o formulário antes de adicionar a tarefa, o texto e as opções continuarão lá quando você voltar, mas os arquivos não. **Descartar** na mensagem remove o conteúdo.

- **Vence**: digite um dia ou horário, como "amanhã", "sex. que vem", "3 nov.", "14h" ou "daqui a 2 horas", também no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta em uma frequência definida. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa, como um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que The Machine tenha. Pesquise pelo texto ou remetente. Cada resultado mostra de onde veio, quem enviou e quando.
- **Arquivos**: toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado tira uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê ao trabalhar nela. Só os arquivos já bastam: The Machine preenche a tarefa a partir de um arquivo PDF ou de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho real.
