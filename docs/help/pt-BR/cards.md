---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para você aprovar. Saiba o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: a73eddb3a3be4e59
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

Uma conversa por chat à qual você já respondeu, uma conversa de suporte que sua equipe está resolvendo ou uma proposta que ninguém pediu geralmente não aparece na sua lista.

## Onde ficam as tarefas

A página **Tarefas** agrupa as tarefas:

- **Feito agora**: no topo, aparece a última etapa que você confirmou, como um formulário ou um problema, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo que está esperando por você, primeiro o que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a ação), **Precisa de você** (primeiro, ela precisa de uma decisão ou resposta sua; se o trabalho não puder continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo de reunião ou do resumo diário, uma linha que indica que é só para ler, sem nenhuma ação a fazer (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas que não têm novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário em que foram concluídas, como "Concluída há 5 minutos". As tarefas que parecem já ter sido concluídas são marcadas como **Parece feito**.

Às vezes, uma tarefa preparada mostra uma nota curta sobre uma escolha que sua Machine fez, como o motivo de ter escolhido outro horário. Toque na nota para ler a mensagem anterior ou saber o que sua Machine aprendeu. Etapas comuns não têm nota. Ela usa informações da área da própria tarefa e não inclui fontes mantidas em sigilo.

Depois que você envia, uma nota curta informa para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Volta mais tarde até seg.". Uma resposta que apenas promete fazer o trabalho, como "Vou enviar até terça-feira", mantém a tarefa aberta: "Enviado. Mantido aberto." **Abrir** leva você até ela. A pesquisa encontra uma tarefa pelo título ou pela pessoa para quem foi enviada, inclusive em Volta mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas da sua Fleet, os follow-ups de um quadro e, por fim, o restante. Dentro de cada grupo, as mais recentes aparecem primeiro. A tarefa mantém a posição enquanto sua Machine a prepara e quando é concluída: só o marcador muda. Nos outros grupos abertos, as tarefas atrasadas ou que vencem até amanhã aparecem primeiro, e o restante fica da mais recente para a mais antiga. A barra lateral mantém a mesma ordem.

Logo depois do que vence em breve, vêm as tarefas mais importantes. As que estão perdendo a relevância ficam por último. Sua Machine avalia isso com base no que já sabe: a importância, uma promessa sua, um prazo nesta semana, o quanto você é próximo das pessoas e se esperar pode piorar a situação ou torná-la menos relevante. Não é preciso configurar nada nem pagar a mais pelo uso da IA.

Com [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um indício de que o trabalho foi concluído. Enquanto a tarefa continuar aberta, **Reabrir** coloca ela de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que o trabalho foi concluído, a tarefa é fechada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, ela espera você **Marcar como concluído**.

Se uma mensagem mostrar que o trabalho foi concluído antes do primeiro aviso programado, a tarefa é fechada com **Desfazer** e o aviso é cancelado.

Uma tarefa que só precisa de uma resposta sua é fechada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou no Slack. Um emoji sozinho ou uma resposta que diga que um arquivo está anexado quando não há nenhum não fecha a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example para sam@acmecorp.example, a tarefa avisa claramente: "Esta pessoa não é Sam Lee." Ela mostra a pessoa pelo próprio endereço, nunca pelo nome que ela usou. Sua Machine verifica a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda está esperando outra pessoa, como uma revisão ou resposta, indica **Aguardando:** e a etapa. Ela fica em **Aguardando outras pessoas**, recolhida acima de Volta mais tarde, até uma nova mensagem fazer com que volte.

O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio dia do prazo se ele for mais tarde, ou na manhã seguinte se o prazo já tiver passado. Ela informa quem ainda precisa responder, e o botão é **Escreva uma mensagem de lembrete**: um rascunho curto para você revisar e enviar. O resumo anterior fica em **Detalhes**.

Quando uma tarefa depende de algo que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra isso em **Concluído quando**. Enviar a sua parte não fecha a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Então, ela é fechada automaticamente com o resultado e **Desfazer**. Se nada chegar até a hora de cobrar, ela volta com **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, diga isso no chat.

Antes de fechar a tarefa, sua Machine confere o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só fecha quando tudo corresponde e informa o que conferiu. Se algo for diferente, se a outra pessoa não tiver esperado sua aprovação ou se a sua parte de uma troca ainda estiver pendente, a tarefa volta e explica o motivo.

Quando a resposta da outra pessoa já está em outra tarefa, como uma resposta a ela, a tarefa que estava aguardando é fechada e aponta para a outra, com **Desfazer**, para que uma resposta corresponda a uma só tarefa.

Quando o resultado vai aparecer em uma página pública da Web mencionada nas mensagens, como um artigo que vai citar você, sua Machine consulta essa página na hora de cobrar a pessoa. Se o resultado aparecer na página e não aparecia quando a tarefa começou a aguardar, ela confere isso da mesma forma antes de fechar a tarefa. Sua Machine só lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver chegado, sua Machine consulta a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas recentes apareçam primeiro depois de alguns dias fora. Não há novidades quando não chega nenhuma mensagem nova e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só olhar para ela não conta.

Tarefas urgentes, que vencem em breve ou cujo envio está em andamento continuam em Para você. O mesmo vale para tarefas importantes, que podem piorar se você esperar, que você prometeu fazer e que ajudam um objetivo, a menos que estejam perdendo a relevância. **Descartar tudo** marca todas as tarefas em Mais antigos como desnecessárias após uma confirmação, como **Não precisa** faz com cada uma, com **Desfazer**. Uma novidade em uma delas faz com que volte para Para você.

Uma tarefa que ninguém abriu por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** fecha a tarefa, com **Desfazer**. **Manter** mantém a tarefa, e ela não pergunta de novo. Se não houver resposta por mais uma semana, ela é recolhida em Volta mais tarde, e o número no ícone do app e no resumo da manhã para de incluí-la. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma nova mensagem faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem nada em aberto pode gerar uma tarefa com uma próxima etapa específica, no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa com a lista vazia. Enquanto verifica, ela acorda e avisa. Se uma verificação falhou ou está atrasada, a linha informa isso, com **Verificar agora** logo abaixo.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou apenas um tipo. Seu celular e computador mostram a mesma opção. Com Trabalho ou Pessoal selecionado, **Mostrar todas** volta a mostrar tudo. Um alerta sobre a sua Machine, como uma parte que não para de reiniciar, não é de Trabalho nem Pessoal, então aparece apenas em Todos.

A linha no topo da lista também muda direto para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do último resumo da manhã ou do fim do dia e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque na linha para ler o resumo outra vez, com **Copiar** para colar onde quiser. Depois de abrir o resumo ou tocar no **×**, ele fica em todos os seus dispositivos até o próximo resumo.

Quando mais de três itens extras aparecem ali, como o resumo, as etapas de configuração, um marco, uma oferta ou Feito agora, eles são agrupados em uma linha com seus nomes, começando pelo que mais precisa de você. Toque em um nome para abrir o item, ou em **Todos** com o número deles para ver todos, inclusive os que não cabem na linha. Com três itens ou menos, eles aparecem separados. Um limite de uso, **Precisa de você** e outros avisos nunca são agrupados.

Quando não há um resumo recente, a linha mostra **Hoje até agora**: o que foi concluído hoje e o que continua em aberto, em Trabalho e Pessoal ou apenas na opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto** em **Detalhes** permite mudar o projeto ou remover a tarefa dele. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área** em **Detalhes** move uma tarefa para a outra área. O que ela pode ler e enviar muda junto. **Desfazer** na mensagem move a tarefa de volta.

Quando uma tarefa precisa da outra área para continuar e todas as mensagens de origem estão lá, ela é movida automaticamente e continua. Caso contrário, ela mostra **Mover para Trabalho**, e nada é movido até você tocar nessa opção. Uma tarefa que você adicionou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua área fica clara. Até lá, ela não aparece em Trabalho nem em Pessoal, e continua privada.

Uma tarefa sempre pode ler as mensagens de que veio. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de entrada de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa. Uma tarefa sobre a sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

O trabalho que chega a uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) sobre o trabalho, é Trabalho desde o início.

Uma tarefa que você moveu ou posicionou fica sempre onde você colocou. Trabalho ou Pessoal determina onde a tarefa aparece e com quem é compartilhada, nunca para onde ela responde: a resposta sempre vai para onde está a conversa, mesmo depois de mover a tarefa, a menos que você escolha outro caminho.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho em que o e-mail chegou e nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Com duas ou mais tarefas aguardando, **Percorrer** no cabeçalho de Para você passa por elas uma de cada vez, na ordem da lista, mostrando cada rascunho completo, com **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar**, **Não precisa** e **Pular**. No celular, Adiar e Não precisa ficam em **⋯**.

Feito e Não precisa fecham a tarefa e passam para a próxima, com Desfazer. No computador, `O` inicia o fluxo, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como concluída, `S` adia, `N` marca a tarefa como desnecessária, `→` pula, `←` volta para uma tarefa pulada, `Z` desfaz e Esc interrompe. Cada botão mostra a tecla correspondente. O botão informa quanto tempo as tarefas levam no seu ritmo, como "2 min". Nada é enviado até você aprovar.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você digitou, e Esc volta para a tarefa. Ela mostra **Reescrevendo…** com as suas palavras, e Enter passa para a próxima enquanto o texto é reescrito. Quando o novo rascunho fica pronto, ele aparece no fim do fluxo, marcado como **Novo rascunho**.

Se houver uma sugestão de edição abaixo da caixa, toque nela para pedir essa mudança na hora.

Uma tarefa que faz uma pergunta também aparece no fluxo: **Responder** permite enviar sua resposta. Tarefas que ainda estão sendo preparadas entram assim que ficam prontas. No fim, o fluxo contabiliza o que foi enviado ou fechado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Novas mensagens do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica o que chegou quando há 40 mensagens aguardando ou quando a mensagem mais antiga de alguém está aguardando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, das 00:00 às 06:30, as verificações pausam. As mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Verificações, em Conexões, aparece "Pausada durante a noite, recupera tudo às 06:30". Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre verifica na hora.

**Verificar agora** lê todas as fontes na hora. Se não houver nada em aberto, toque na linha da sua Machine para ver as informações, com **Detalhes**, que abre Verificações em Conexões. Se houver tarefas em aberto, toque em **Verificada às 10:03**, no topo: você verá o que foi lido na última verificação e o resultado, com **Verificar agora**. Nesse espaço também aparece quando uma verificação vai acontecer, falhou ou está atrasada. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas mostra o que foi encontrado em todas as fontes lidas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". A linha fala apenas dessa verificação. As tarefas que já estavam na lista continuam aguardando como antes. Quando uma tarefa nova fica aguardando um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa aguardando até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone do serviço de origem: quem escreveu, o assunto ou as primeiras palavras e a tarefa nova ou o motivo de ela não ter sido criada, como "Só em cópia, uma pessoa da equipe está respondendo" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação deu apenas um motivo vago. Toque em uma conversa para ler a mensagem e o que foi dito em volta dela.

As 10 primeiras aparecem na lista, e um toque abaixo delas mostra o restante. Um número depois de um nome, como (3), indica quantas mensagens novas esse chat tem. Uma notificação do Android sobre uma mensagem que já está na lista aparece uma só vez. A linha fica visível por 12 horas após a verificação.

São contabilizados apenas os e-mails enviados para você. Suas próprias respostas são lidas para dar contexto e identificar promessas, mas não são e-mails novos. Os e-mails da The Machine para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem aparecem na lista. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra para onde vai a mensagem de chat. Um grupo é identificado primeiro pelo nome e pelo tamanho, como "Grupo do WhatsApp · Equipe · 5 pessoas". Uma conversa em um canal do Slack mostra o canal abaixo de **Onde**. Um chat privado mostra a pessoa.

Quando uma tarefa está vinculada a uma conversa por e-mail na [Caixa de entrada](inbox.md), marcar como concluída a última tarefa em aberto também marca a conversa como concluída, e reabrir a tarefa faz a conversa voltar. Um chat continua na Caixa de entrada até você marcar o próprio chat como concluído. Adiar uma tarefa nunca adia a conversa.

**Pedir mudanças** explica o que você pode mudar: como fazer ou, quando um rascunho estiver pronto, o que mudar nele. Se você começar a digitar e sair antes de terminar, o texto estará lá quando voltar. **Cancelar** apaga o texto.

Depois de tocar em **Salvar alterações**, a tarefa continua no mesmo lugar e mostra o rascunho atual, esmaecido e aberto como você deixou. O que você pediu aparece em **Fazendo sua alteração…**, no lugar em que você digitou. **Enviar** volta a aparecer com o novo rascunho, que substitui o anterior. Se não for possível fazer a alteração, o rascunho anterior continua disponível com uma explicação curta.

Um rascunho preparado pode mostrar **Outra abordagem** logo abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Veja [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como concluído** indica que a tarefa foi resolvida. No computador, essa opção aparece junto com os outros botões quando todos cabem em uma linha. No celular, ela fica visível em uma tarefa pronta sem rascunho ou que faz uma pergunta. Nos outros casos, fica no topo de **…**. A tarefa sai da lista na hora, com **Desfazer** na mensagem. Deslize a mensagem ou arraste-a para fora com o mouse para fechá-la mais rápido. A alteração permanece.

Você resolveu isso em outro lugar, como respondendo no Gmail ou no Slack ou participando de uma reunião? Durante um dia após **Marcar como concluído**, sua Machine vincula à tarefa o que você fez em outro lugar: seu próprio e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas da qual você participou, nas contas da área de Trabalho ou Pessoal da tarefa. Isso não aparece na tarefa. Faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove o registro.

Para concluir a tarefa de outra forma, diga isso no **Chat** dela. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não foi possível mudar algo, como o prazo, ela avisa.

Em **…**:

- **Passar…**: passe a tarefa para uma pessoa da equipe, [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta regularmente](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir isso no chat, por exemplo, "Mude o nome para…". O título que você escolher será mantido.

**Reabrir** faz uma tarefa fechada voltar. Ela também volta sozinha quando algo novo acontece, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece como nova na lista. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento indicados na conta. Contas pagas automaticamente, como por débito automático ou com um cartão cadastrado, não viram tarefas. Quando um e-mail posterior mostra que o pagamento foi feito, como uma confirmação do remetente, a tarefa é fechada automaticamente. **Desfazer** faz com que ela volte por um dia.

Uma tarefa que só é relevante até determinado horário, como uma confirmação antes de uma reunião, é fechada automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não é mais necessário". **Desfazer** faz com que ela volte por um dia.

Antes que uma mensagem ou um repasse para outra pessoa apareça como pronto, sua Machine verifica as conversas recentes com as pessoas envolvidas, inclusive chats em grupo, e espera o Slack lê-las. Quando uma mensagem posterior mostra que a tarefa já foi resolvida, como alguém ter recebido o pedido e respondido que sim, ela é fechada automaticamente. **Desfazer** faz com que ela volte por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** fica bloqueado: "Não enviado: há uma nova mensagem na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Toque em **Enviar** de novo para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa que mudou de local ou uma reserva cancelada, The Machine atualiza as tarefas sozinha. Uma tarefa que ainda é necessária acompanha os novos planos. Se não houver mais nada a fazer, ela vai para **Feito / descartado** como "Não precisa", o chat mostra "Atualizado:" e explica o motivo, e **Desfazer** faz com que ela volte por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**, além de avisar que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez quando você usa o botão correspondente ou toca em ×.

No seu primeiro dia, o topo de Tarefas dá boas-vindas a você e informa quem está esperando há mais tempo pela sua resposta. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo mostra as pessoas envolvidas, a organização quando a tarefa diz respeito a uma (não apenas porque alguém trabalha nela), o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

Os nomes das pessoas e das organizações mostram a foto ou o logotipo quando disponível no Graph. Caso contrário, mostram as iniciais. Logotipos que não ficariam legíveis nesse tamanho, como um logo branco em fundo transparente ou uma marca escrita muito larga, também aparecem como uma inicial.

Às vezes, uma linha discreta explica o que não se sabe, como "Último contato há 12 dias por e-mail; nada desde então". Ela aparece quando a última conversa com a pessoa é antiga ou não teve resposta e informa canais que não estão conectados, como o WhatsApp. Sua Machine diz o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, **Conectar** ao lado dele abre essa conexão.

O título explica o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título, com o motivo do encerramento logo abaixo, como "Concluída: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta identifica a mensagem de origem, com o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder como chat, com o campo para digitar, ou um e-mail como conversa, com **Responder** logo abaixo. O rascunho mostra o logotipo do serviço para o qual vai, para você ver na hora se é uma resposta no Slack ou um e-mail.

Quando o rascunho usa informações de outra conversa, como a sugestão de uma pessoa da equipe no Slack, uma linha avisa, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa única, da mais antiga para a mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens ficam à direita, como no app.

As mensagens da tarefa são marcadas como "Esta tarefa" e abertas na visualização, em um chat e em uma conversa por e-mail. **Mostrar mensagens anteriores** ou rolar para cima carrega mensagens mais antigas. O restante da conversa por e-mail fica recolhido acima e abaixo da mensagem. **Voltar para a tarefa**, com uma seta para voltar no menu **⋮**, fecha a conversa e mostra a tarefa.

Em uma conversa por e-mail ou WhatsApp, use o clipe de papel, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a conversa nessa seção, na mesma mensagem. Use o botão Voltar do navegador para retornar à tarefa.

Em um e-mail de texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque ali para vê-las. Links e endereços aparecem como links, nunca como texto puro `<mailto:…>`.

Leia e role a tela de um e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem também abre da mesma forma na pesquisa, no Graph, nas respostas do Ask ou na última verificação. Ela aparece marcada como "Esta mensagem" (ou "Mensagens novas").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, ele abre no app do Gmail, se estiver instalado.

**Detalhes** de um e-mail mostram apenas as informações que não aparecem no cabeçalho, como endereços completos em Cc, Cco ou um endereço diferente para resposta. Se não houver mais informações, essa seção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou abrir no app da própria mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa. Toque em um deles para mudar. Também mostra sua última anotação e o resultado de um agente de programação. Toque no título para abrir o chat. Uma tarefa concluída continua resumida. A mensagem de origem fica em **Detalhes**.

Uma tarefa "Aguardando" inclui um link para sua última mensagem enviada à pessoa, aquela cuja resposta você está esperando: "E-mail para Pat · ter.".

## Criar uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criá-la não envia nada. Se você não escolher **Trabalho** nem **Pessoal**, a tarefa vai para a área correspondente, de acordo com as pessoas e o assunto. Ela também encontra o e-mail relacionado, mesmo que seja antigo.

Se você fechar a tarefa antes de adicionar, o texto e as opções escolhidas estarão lá quando você voltar. Os arquivos não ficam salvos. **Descartar** na mensagem remove o texto.

- **Vence**: digite um dia ou horário, como "amanhã", "próxima sex.", "3 nov.", "14h" ou "daqui a 2 horas", inclusive no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta regularmente. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa: um e-mail, mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que The Machine tenha. Pesquise por texto ou remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado tira uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: The Machine preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho real.
