---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para você aprovar. Veja o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 76efb83261182c11
---
Sua Machine lê tudo o que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

Uma conversa que você já respondeu, um atendimento que sua equipe está resolvendo ou uma proposta que ninguém pediu geralmente não aparece na sua lista.

## Onde as tarefas ficam

A página **Tarefas** agrupa as tarefas:

- **Feito agora**: no topo, mostra uma etapa final que você confirmou, como um formulário ou problema, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo o que está esperando por você, primeiro o que vence até amanhã. Cada tarefa indica **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a ação), **Precisa de você** (primeiro, ela precisa de uma decisão ou resposta sua; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo de reunião ou do resumo diário, uma linha informa que é só para ler, sem nenhuma ação (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas sem novidades há uma semana (mais abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cuja próxima etapa depende de outra pessoa (mais abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (mais abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário de conclusão, como "Concluída há 5 minutos". As tarefas que parecem já estar concluídas aparecem como **Parece feito**.

Às vezes, uma tarefa preparada tem uma observação curta sobre uma decisão que sua Machine tomou, como o motivo de ter escolhido outro horário. Toque na observação para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm observação. Ela usa fontes da própria área da tarefa e não inclui fontes mantidas em sigilo.

Depois que você envia, uma observação curta informa para onde a tarefa foi, como "Enviada. Movida para Feito." ou "Enviada. Movida para Volta mais tarde até segunda." Se sua resposta precisar de uma confirmação, a tarefa mostra "Enviada. Verificando se foi concluída…" enquanto sua Machine lê a resposta.

Uma resposta que só promete fazer o trabalho, como "Vou enviar até terça", mantém a tarefa aberta. O aviso de envio explica o motivo. **Abrir** leva você à tarefa. A pesquisa encontra a tarefa pelo título ou pelo destinatário, inclusive em Volta mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas da sua Fleet, em seguida os follow-ups de um quadro e, por último, o restante. Dentro de cada grupo, as tarefas mais recentes aparecem primeiro. Uma tarefa mantém sua posição enquanto sua Machine a prepara e quando ela é concluída: só o indicador muda. Nos outros grupos abertos, aparecem primeiro as tarefas atrasadas ou que vencem até amanhã, seguidas das mais recentes. A barra lateral mantém a mesma ordem.

Logo depois do que vence em breve, aparecem as tarefas mais importantes e, por último, as que estão perdendo a relevância. Sua Machine avalia isso com base no que já sabe: a importância, uma promessa sua, um prazo nesta semana, o quanto você é próximo das pessoas e se esperar piora a situação ou a torna menos relevante. Não é preciso configurar nada, e não há custo extra de IA.

Com [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo abaixo.

**Parece feito** significa que sua Machine encontrou indícios de que o trabalho foi concluído. Enquanto a tarefa ainda estiver aberta, **Reabrir** coloca ela de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que o trabalho foi concluído, a tarefa se fecha sozinha depois de um dia, com **Desfazer**. Caso contrário, ela espera você usar **Marcar como concluída**.

Se uma mensagem mostrar que o trabalho foi concluído antes da primeira notificação programada, a tarefa se fecha com **Desfazer**, e a notificação é cancelada.

Uma tarefa que só precisa de uma resposta sua se fecha sozinha quando sua Machine lê a resposta que você enviou, por exemplo, pelo Gmail ou Slack. Só um emoji ou uma resposta que diz que um arquivo está anexado quando não está não fecha a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example no lugar de sam@acmecorp.example, a tarefa avisa claramente: "Esta pessoa não é Sam Lee." Ela mostra a pessoa pelo endereço verdadeiro, nunca pelo nome que ela usou. Sua Machine confere a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda está esperando outra pessoa, como uma revisão ou resposta, mostra a etapa em **Aguardando:**. Ela fica em **Aguardando outras pessoas** até chegar uma nova mensagem ou até o horário do próximo lembrete, quando volta à lista. Para esperar apenas pela resposta, peça para não receber lembretes no chat da tarefa.

Uma tarefa que está esperando uma data aparece em **Volta mais tarde** e mostra quando voltará. Se sua Machine prometeu verificar algo, ela faz a verificação nessa data e traz o resultado. Veja [Adiar](snooze.md).

O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio dia do prazo se ele for mais tarde naquele dia, ou na manhã seguinte se o prazo já tiver passado. Ela informa quem ainda precisa responder, e o botão é **Escreva uma mensagem de lembrete**: um rascunho curto para você revisar e enviar. O resumo anterior fica em **Detalhes**.

Abra a conversa pela linha da fonte da tarefa para escrever seu próprio lembrete. Depois que ele for enviado, a tarefa volta para **Aguardando outras pessoas** até a próxima verificação. Se a resposta era responsabilidade sua, a tarefa pode passar para **Feito** quando a resposta resolver a questão. Uma resposta que só promete fazer o trabalho mantém a tarefa aberta.

Quando a tarefa depende de um resultado entregue por outra pessoa, como um contrato assinado, **Detalhes** mostra isso em **Concluído quando**. Enviar a sua parte não fecha a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem indicar que o resultado chegou, quando se fecha sozinha com o resultado e **Desfazer**. Se ninguém enviar nada até a hora de cobrar, ela volta com **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, diga isso no chat.

Antes de fechar a tarefa, sua Machine confere o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só fecha se tudo corresponder, e informa o que conferiu. Se algo estiver diferente, se a outra pessoa não tiver esperado sua aprovação ou se a sua parte de uma troca ainda estiver em aberto, a tarefa volta e explica o motivo.

Quando a resposta da outra pessoa já está em outra tarefa, como uma resposta a ela, a tarefa que estava esperando se fecha e aponta para a outra, com **Desfazer**, para que uma resposta gere uma só tarefa.

Quando o resultado aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai listar você, sua Machine lê essa página na hora de cobrar a pessoa. Se a página mostrar o resultado e não mostrava quando a tarefa começou a esperar, ela é conferida da mesma forma antes de a tarefa se fechar. Sua Machine só lê a página, como qualquer visitante, e nunca envia nada.

Se a página não mostrar o resultado e o prazo ainda não tiver chegado, sua Machine lê a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades há uma semana sai de Para você e vai para **Mais antigos**, para que as novas apareçam primeiro quando você voltar depois de alguns dias. Não há novidades quando não chega nenhuma mensagem nova e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só abrir a tarefa não conta.

Tarefas urgentes, que vencem em breve ou com um envio em andamento continuam em Para você. O mesmo vale para as importantes, as que pioram se você esperar, as que você prometeu fazer e as que ajudam em um objetivo, a menos que estejam perdendo a relevância. **Descartar tudo** marca todas as tarefas de Mais antigos como não necessárias após uma confirmação, como **Não precisa** faz em cada tarefa, com **Desfazer**. Se surgir algo novo em uma delas, ela volta para Para você.

Uma tarefa sem atividade por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** fecha a tarefa, com **Desfazer**. **Manter** mantém a tarefa e ela nunca mais pergunta. Se você não responder por mais uma semana, ela é recolhida em Volta mais tarde, e deixa de ser contabilizada no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz ela voltar.

Uma vez por semana, um projeto que ficou parado e não tem tarefas abertas pode receber uma tarefa com uma próxima etapa específica, até três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa com a lista vazia. Durante uma verificação, ela desperta e avisa. Se uma verificação falhou ou está atrasada, a linha informa isso, com **Verificar agora** logo abaixo.

**Todos**, **Trabalho** e **Pessoal**, no topo da barra lateral, mostram todas as tarefas ou só um tipo. Seu celular e computador mostram a mesma seleção. Quando Trabalho ou Pessoal estiver selecionado, **Mostrar todas** volta à lista completa. Um alerta sobre a própria Machine, como uma peça que fica reiniciando, não é Trabalho nem Pessoal, então aparece só em Todos.

A linha no topo da lista também permite mudar direto para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do último resumo da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque na linha para ler o resumo de novo, com **Copiar** para colar onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica nos seus dispositivos até o próximo resumo.

Quando mais de três itens extras aparecem ali, como o resumo, as etapas de configuração, uma conquista, uma oferta ou Feito agora, eles são agrupados em uma linha com seus nomes, começando pelo que mais precisa de você. Toque em um nome para abrir o item ou em **Todos** com o número para abrir todos, inclusive os que não cabem na linha. Até três itens aparecem sem ser agrupados. Limite de uso, **Precisa de você** e outros avisos nunca são agrupados.

Quando não há um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que ainda está em aberto, em Trabalho e Pessoal ou apenas na área selecionada.

Uma tarefa de um projeto mostra o nome dele abaixo do título. Toque no nome para abrir o projeto. **Projeto**, em **Detalhes**, permite alterar ou remover o projeto. Veja [Tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para sua outra área. O que ela pode ler e enviar também muda com ela. **Desfazer**, na mensagem, move a tarefa de volta.

Quando uma tarefa precisa da sua outra área para continuar e todas as mensagens de origem estão nela, a tarefa é movida automaticamente e continua. Caso contrário, aparece **Mover para Trabalho**, e nada é movido até você tocar nessa opção. Uma tarefa que você adicionou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine descobre a área correta. Até lá, ela não aparece em Trabalho nem em Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de origem. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa, e uma tarefa sobre sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, começa como Pessoal.

Um assunto de trabalho que chega a uma conta pessoal, como uma mensagem de um cliente no WhatsApp, uma encomenda na sua caixa de entrada pessoal ou uma [promessa](promises.md) relacionada ao trabalho, começa como Trabalho.

Uma tarefa que você moveu ou colocou em uma área sempre fica onde você a deixou. Trabalho ou Pessoal determina onde a tarefa aparece e com quem é compartilhada, nunca para onde ela responde: a resposta sempre vai para onde está a conversa, mesmo depois de uma mudança, a menos que você escolha outra opção.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho que recebeu o e-mail, e nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Quando há duas ou mais tarefas esperando por você, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista, mostrando cada rascunho completo, com **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar**, **Não precisa** e **Pular**. No celular, Adiar e Não precisa ficam em **⋯**.

Feito e Não precisa fecham a tarefa e avançam para a próxima, com Desfazer. No computador, `O` inicia a sequência, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como concluída, `S` adia, `N` marca como não necessária, `→` pula, `←` volta para uma tarefa pulada, `Z` desfaz e Esc interrompe. Cada botão mostra seu atalho. O botão informa quanto tempo as tarefas levam no seu ritmo, como "2 min". Nada é enviado sem sua aprovação.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. A tarefa mostra **Reescrevendo…** com suas palavras, e Enter avança enquanto ela é reescrita. Quando o novo rascunho fica pronto, ele aparece no fim da sequência, marcado como **Novo rascunho**.

Se uma edição sugerida aparecer abaixo da caixa, toque nela para pedir essa mudança na hora.

Uma tarefa que faz uma pergunta também entra na sequência: **Responder** registra sua resposta. Tarefas que ainda estão sendo preparadas entram assim que ficam prontas. No fim, aparece a quantidade de tarefas enviadas ou fechadas e das que ainda estão sendo preparadas.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica o que chegou quando há 40 mensagens esperando ou quando a mensagem mais antiga de alguém está esperando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas: as mensagens novas ainda são lidas e guardadas, e todas são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, a mensagem de verificação diz "Pausada durante a noite. Atualização às 06:30". Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre faz uma verificação na hora.

**Verificar agora** lê todas as fontes na hora. Se não houver tarefas abertas, toque na linha da sua Machine para ver as informações, com **Detalhes**, que abre Verificações em Conexões. Se houver tarefas abertas, toque em **Verificado às 10:03** no topo: aparece o que a última verificação leu e o resultado, com **Verificar agora**. Esse espaço também informa quando uma verificação está em andamento, falhou ou está atrasada. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem seu próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas mostra o que foi encontrado em todas as fontes lidas, como "Verificadas 13 mensagens às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". Ela se refere apenas àquela verificação: as tarefas que já estavam na lista continuam como estavam. Quando uma nova tarefa fica para depois, por exemplo, para o resumo da manhã, a linha informa até quando: "1 tarefa aguardando até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone do serviço de origem: quem escreveu, o assunto ou as primeiras palavras, e a tarefa criada ou o motivo de não precisar de uma, como "Você só estava em cópia; uma pessoa da equipe está respondendo" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra motivo quando a verificação só encontrou um motivo vago. Toque em uma conversa para ler a mensagem e o que foi dito ao redor dela.

As 10 primeiras aparecem, e um toque abaixo delas mostra o restante. Um número depois de um nome, como (3), indica quantas mensagens novas há naquele chat. Uma notificação do Android sobre uma mensagem que já aparece na lista só é mostrada uma vez. A linha fica visível por 12 horas após a verificação.

Só são contabilizados os e-mails enviados para você. Suas respostas são lidas para dar contexto e identificar promessas, mas não contam como novos e-mails. Os e-mails da própria The Machine enviados para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra para onde vai uma mensagem de chat. Primeiro, um grupo é identificado pelo nome e pelo tamanho, como "Grupo do WhatsApp · Equipe · 5 pessoas". Em um tópico do Slack dentro de um canal, o canal aparece abaixo de **Onde**. Em um chat privado, aparece a pessoa.

Quando uma tarefa está vinculada a uma conversa de e-mail na [Caixa de entrada](inbox.md), marcar como concluída a última tarefa aberta também marca a conversa como concluída, e reabrir a tarefa traz a conversa de volta. Um chat fica na Caixa de entrada até você marcar o próprio chat como concluído. Adiar uma tarefa nunca adia a conversa.

**Pedir mudanças** informa o que mudar: como fazer ou, quando um rascunho estiver pronto, o que mudar nele. Se você deixar o texto pela metade, ele continua ali quando você voltar; **Cancelar** descarta o texto.

Depois de **Salvar alterações**, a tarefa fica onde está e mantém à vista o rascunho atual, esmaecido e aberto como você deixou. A caixa se fecha, e o que você pediu aparece abaixo de **Fazendo sua alteração…**. **Enviar** volta a aparecer com o novo rascunho, que substitui o anterior. Se não der para fazer a alteração, o rascunho anterior continua, com um breve motivo.

Um rascunho preparado pode mostrar **Outra abordagem** logo abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Veja [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como concluída** significa que a tarefa foi resolvida. No computador, ela fica junto dos outros botões quando há espaço para uma única linha. No celular, fica visível em uma tarefa pronta sem rascunho ou que faz uma pergunta. Nos outros casos, fica no topo de **…**. A tarefa sai da lista na hora, com **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste-a para fora com o mouse para fechá-la mais rápido. A alteração continua valendo.

Você resolveu a tarefa em outro lugar, como respondendo no Gmail ou Slack ou participando de uma reunião? Durante um dia depois de **Marcar como concluída**, sua Machine vincula à tarefa o que você fez em outro lugar: seu e-mail ou mensagem de chat para as pessoas envolvidas ou uma reunião com elas de que você participou, nas contas da área Trabalho ou Pessoal. Isso não aparece na tarefa. Faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove esse vínculo.

Para concluir a tarefa de outra forma, diga como no **Chat** dela. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não foi possível mudar algo, como a data de vencimento, ela avisa.

Em **…**:

- **Passar…**: encaminhe a tarefa para uma pessoa da equipe, para [Claude Code ou Codex](hand-to-agent.md) ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta periodicamente](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir isso no chat, como "Renomeie para…". O título continua como você definiu.

**Reabrir** traz de volta uma tarefa fechada. Ela também pode voltar automaticamente quando acontece algo novo, como uma nova mensagem da outra pessoa, mas não quando você responde. Nesse caso, ela mostra quando voltou e aparece entre as novas. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar por conta própria, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior informa que ela foi paga, como uma confirmação de recebimento do pagamento, a tarefa se fecha sozinha. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só era relevante até certo horário, como uma confirmação antes de uma reunião, se fecha sozinha depois desse horário. Ela vai para **Feito / descartado** como "Não é mais necessário". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou de uma tarefa encaminhada para alguém aparecer como pronta, sua Machine verifica as conversas recentes com as pessoas envolvidas, incluindo conversas em grupo, e espera o Slack terminar de ler as mensagens. Quando uma mensagem posterior mostra que a tarefa já foi concluída, como quando alguém recebeu um pedido e respondeu que sim, ela se fecha sozinha. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** pausa o envio e mostra: "Não enviado: há uma mensagem nova na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Uma resposta enviada por **Ler** conta para a mesma tarefa. Pressione **Enviar** de novo para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa que mudou de local ou uma reserva que foi cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda for relevante acompanha os novos planos. Uma tarefa sem mais nada a fazer vai para **Feito / descartado** como "Não precisa". O chat mostra "Atualizado:" e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**, e avisa que nada é enviado até você pressionar **Enviar**. A dica desaparece de vez quando você usa o botão ou pressiona ×.

No seu primeiro dia, o topo da página Tarefas dá boas-vindas e informa quem está esperando há mais tempo pela sua resposta. Essa resposta é preparada primeiro para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa o status, o vencimento, a repetição, as pessoas envolvidas, a organização quando a tarefa estiver relacionada a uma (não apenas porque alguém trabalha nela), o projeto, a indicação Pessoal quando você está vendo todas as tarefas e quando ela chegou. Toque em um nome para abrir a página da pessoa no Graph.

A indicação de que você adicionou a tarefa, a área e a repetição completa ficam em **Detalhes**. Enquanto The Machine ainda estiver trabalhando nela, com mensagens como "Preparando…" ou "Escrevendo 3 follow-ups…", um ponto pequeno ao lado pulsa suavemente. Ele fica parado se o dispositivo estiver configurado para reduzir animações.

Um resumo ou rascunho mais longo mostra as primeiras linhas e termina com "…". **Mostrar mais** abre o restante.

Um nome e uma organização mostram a foto ou o logotipo quando o Graph tem um. Caso contrário, aparecem as iniciais. Um logotipo difícil de ler em tamanho pequeno, como texto branco em fundo transparente ou uma marca muito larga, também aparece como inicial.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato por e-mail há 12 dias; nenhuma novidade desde então." Ela aparece quando a última conversa com a pessoa é antiga ou não teve resposta e indica canais que não estão conectados, como o WhatsApp. Sua Machine diz o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, toque em Conectar ao lado dele para abrir essa conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título, com a forma como terminou logo abaixo, como "Concluída: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta mostra a mensagem de origem e o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder como se fosse o próprio chat, com o campo de texto, ou um e-mail com a conversa e **Responder** abaixo. O rascunho mostra o logotipo do destino para você ver de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho considera a contribuição de alguém em outro lugar, como a sugestão de uma pessoa da equipe no Slack, uma linha informa isso, como "Com base em Sam em #ops". Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma única conversa, da mais antiga para a mais recente: as mensagens anteriores à que deu origem à tarefa e as respostas que vieram depois. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa aparecem marcadas como "Esta tarefa" e abertas, no chat e na conversa de e-mail. **Mostrar mensagens anteriores** ou rolar para cima mostra as mensagens mais antigas. Um e-mail mostra o restante da conversa recolhido acima e abaixo dele. **Voltar para a tarefa**, identificado por uma seta para trás no menu **⋮**, fecha a conversa e volta para a tarefa.

Em uma conversa de e-mail ou WhatsApp, use o clipe, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a mensagem correspondente. Use o botão Voltar do navegador para voltar à tarefa.

Em um e-mail de texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque para vê-las. Links e endereços aparecem como links, nunca como texto `<mailto:…>` sem formatação.

Leia e role o e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem também pode ser aberta da mesma forma na pesquisa, no Graph, nas respostas do Ask ou na última verificação, marcada como "Esta mensagem" (ou "Mensagens novas").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, o e-mail abre no app Gmail, se você tiver o app.

**Detalhes** de um e-mail mostram apenas o que não aparece no cabeçalho, como endereços completos em Cc, Bcc ou um endereço diferente para respostas. Se não houver nada a acrescentar, não aparece nenhuma informação.

Uma resposta em um tópico do Slack também mostra o que foi dito antes do início do tópico. **Abrir no Slack** ou o app da própria mensagem ficam no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área (toque em um deles para mudar), a repetição, quando a tarefa chegou e quem a adicionou, sua última observação e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída aparece de forma resumida; a mensagem de origem fica em **Detalhes**.

Valores que aparecem em caixas de código próprias têm o botão **Copiar**. Se a tarefa estiver recolhida, toque em **Mostrar mais** primeiro. Copiar coloca apenas o valor na área de transferência, incluindo as quebras de linha.

Uma tarefa "Aguardando" traz um link para sua última mensagem para a pessoa, aquela cuja resposta você está esperando: "E-mail para Pat · ter".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, ela vai para a área adequada, conforme quem e o que estiverem relacionados a ela. Também encontra o e-mail a que ela dá follow-up, mesmo que seja antigo.

Se você fechar a janela antes de adicionar a tarefa, o texto e as opções continuam lá na próxima vez. Os arquivos não ficam salvos. **Descartar** na mensagem remove o texto.

- **Vence**: digite um dia ou horário, como "amanhã", "próxima sexta", "3 de nov", "14h" ou "daqui a 2 horas", também no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta periodicamente. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule as pessoas ou empresas relacionadas à tarefa, até 5.
- Ícone de mensagem: anexe a mensagem relacionada, como um e-mail, mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que sua Machine tenha. Pesquise pelo texto ou pelo remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, use a câmera ao lado para tirar uma foto. Você pode anexar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche a tarefa a partir de um PDF ou arquivo de texto. Uma foto aparece como imagem pequena. Toque nela para ver em tamanho real.
