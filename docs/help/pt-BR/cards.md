---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para sua aprovação. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 2ddc97b38d5ebec8
---
Sua Machine lê tudo o que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, não importa quantas mensagens ele envolva.

## Onde ficam as tarefas

A página **Tarefas** organiza tudo assim:

- **Feito agora**: no topo, fica uma etapa final que você confirmou, como o envio de um formulário ou a resolução de um problema, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia. Seu celular também avisa quando isso acontece.
- **Para você**: tudo o que está esperando por você, começando pelo que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (ela precisa primeiro da sua decisão ou resposta; quando o trabalho não pode continuar nem ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo para uma reunião ou do resumo diário, uma linha informa que é só para ler, sem nenhuma ação a fazer (**Feito** tira a tarefa da lista).
- **Mais antigos**: tarefas recolhidas que não têm novidades há uma semana (mais abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cujo próximo passo depende de outra pessoa (mais abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [ficam para depois](send-later.md) e tarefas sem resposta a **Ainda precisa?** (mais abaixo).
- **Promessas**: o que você prometeu e o que prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, começando pelas mais recentes, com o horário em que foram concluídas, como "Feito há 5 minutos". Tarefas que parecem já estar concluídas recebem a marca **Parece feito**.

Depois que você envia algo, uma nota curta informa para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Volta mais tarde até seg.". Uma resposta que só promete fazer o trabalho, como "Vou enviar até terça-feira", mantém a tarefa aberta: "Enviado. Mantido em aberto." **Abrir** leva você até ela. A pesquisa encontra tarefas pelo título ou pela pessoa para quem foram enviadas, inclusive em Volta mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, em seguida os follow-ups de um quadro e, por fim, o restante. Em cada grupo, as tarefas mais recentes aparecem primeiro. A tarefa mantém o lugar enquanto sua Machine a prepara e quando é concluída: só a marca muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã aparece primeiro, e o restante vem das tarefas mais recentes para as mais antigas. A barra lateral mantém a mesma ordem.

**Parece feito** significa que sua Machine percebeu que algo foi concluído, como "PR #3451 mesclado", mas a tarefa ainda não foi encerrada. **Reabrir** coloca a tarefa de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando essa marca aparece em uma mensagem, a tarefa é encerrada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, ela aguarda você selecionar **Marcar como feito**.

Uma tarefa que você já resolveu por conta própria, como respondendo no Gmail ou no Slack, também é encerrada automaticamente. Uma resposta que diz que há um arquivo anexado quando não há nenhum não encerra a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example para sam@acmecorp.example, a tarefa deixa isso claro: "Esta pessoa não é Sam Lee." Ela mostra a pessoa pelo endereço que realmente usou, nunca pelo nome informado. Sua Machine verifica a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda espera por outra pessoa, como uma revisão ou resposta, indica **Aguardando:** essa etapa. Ela fica em **Aguardando outras pessoas**, recolhida acima de Volta mais tarde, até uma nova mensagem trazê-la de volta. O mesmo vale depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio dia do prazo se ele for mais tarde, ou na manhã seguinte, se o prazo já passou. Ela informa quem ainda precisa responder.

Quando uma tarefa depende de um resultado que outra pessoa precisa entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem indicar que o resultado chegou. Então, é encerrada automaticamente com o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, a tarefa volta com a opção **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, diga isso no chat.

Antes de encerrar a tarefa, sua Machine confere o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa quando tudo corresponde ao combinado e informa o que conferiu. Se algo for diferente, a outra pessoa não tiver esperado sua aprovação ou sua parte de uma troca ainda estiver em aberto, a tarefa volta e explica o motivo.

Quando a resposta da outra pessoa já estiver em outra tarefa, como uma resposta a ela, a tarefa que estava aguardando é encerrada e aponta para a outra, com a opção **Desfazer**. Assim, uma resposta gera uma só tarefa.

Quando o resultado for aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai listar você, sua Machine lê essa página na hora de cobrar a pessoa. Se o resultado estiver lá e não estava quando a tarefa começou a aguardar, ela também confere isso antes de encerrar a tarefa. Sua Machine só lê a página, como qualquer visitante faria, e nunca envia nada.

Se o resultado não estiver na página e o prazo ainda não tiver chegado, sua Machine lê a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com a informação "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas recentes apareçam primeiro depois de alguns dias fora. Não há novidades quando não chega nenhuma mensagem nova sobre a tarefa e você não faz nada nela, como mandar uma mensagem no chat, editar ou adiar. Só abrir a tarefa não conta.

As tarefas urgentes, as que vencem em breve e as que têm um envio em andamento continuam em Para você. **Descartar tudo** marca todas as tarefas de Mais antigos como desnecessárias após uma confirmação, como **Não precisa** faz com uma tarefa por vez, com a opção **Desfazer**. Se surgir alguma novidade em uma delas, ela volta para Para você.

Uma tarefa que ninguém tocou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa e ela não pergunta de novo. Se não houver resposta por mais uma semana, a tarefa é recolhida em Volta mais tarde, e ela deixa de ser contabilizada no número do ícone do app e no resumo da manhã. Ao abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova, ela volta.

Uma vez por semana, um projeto que ficou parado e não tem nenhuma tarefa em aberto pode receber uma tarefa com uma próxima etapa específica, no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e a lista fica vazia. Enquanto verifica as fontes, ela volta e avisa. Se uma verificação falhar ou atrasar, a linha informa isso e mostra **Verificar agora**.

As opções **Todos**, **Trabalho** e **Pessoal**, no topo da barra lateral, mostram todas as tarefas ou apenas um tipo. Seu celular e computador mostram a mesma opção selecionada. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta a exibir todas as tarefas. Um alerta sobre a própria Machine, como uma peça que fica reiniciando, não é de Trabalho nem Pessoal e aparece apenas em Todos.

A linha no topo da lista também leva direto à outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o resumo mais recente da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 em aberto. Toque nela para ler o resumo novamente. Use **Copiar** para colá-lo onde quiser. Depois que você abre o resumo ou toca no **×**, ele fica disponível em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que ainda está em aberto, para Trabalho e Pessoal ou só para a opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite mudar o projeto ou remover a tarefa dele. Veja [tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para sua outra área. O que ela pode ler e enviar também muda com ela. **Desfazer**, na nota, move a tarefa de volta.

Quando uma tarefa precisa estar na sua outra área para continuar e todas as mensagens relacionadas estão lá, ela é movida automaticamente e prossegue. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar nessa opção. Uma tarefa que você adicionou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine identifica onde ela pertence. Até lá, ela não aparece em Trabalho nem em Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de que veio. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de entrada de trabalho que você marcou como Pessoal conta como Pessoal. Mensagens de outra empresa sua vão para as tarefas dessa empresa. Já uma tarefa sobre sua vida pessoal, como uma mensagem da família enviada ao seu endereço de trabalho, é Pessoal desde o começo.

Um assunto de trabalho que chega a uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) relacionada ao trabalho, é de Trabalho desde o começo.

Uma tarefa que você moveu ou colocou em uma área sempre fica onde você a deixou. Trabalho ou Pessoal define onde a tarefa aparece e com quem é compartilhada, nunca de onde ela responde: a resposta sempre vai para a conversa original, mesmo depois de uma mudança de área, a menos que você escolha outro jeito.

Mesmo sendo Pessoal, uma tarefa responde pelo endereço de trabalho em que o e-mail chegou e nunca aparece em um Fleet de Trabalho ou no Graph da equipe.

Quando duas ou mais tarefas estão aguardando, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista. Cada tarefa mostra o rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar** e **Pular**.

**Feito** marca a tarefa como concluída e segue para a próxima, com a opção Desfazer. No computador, Enter envia o que está na tela, `D` marca a tarefa como concluída, `S` adia, `→` pula e Esc encerra o percurso. O cabeçalho informa quanto tempo o percurso leva no seu ritmo, como "cerca de 2 min".

No final, o resumo mostra o que foi enviado ou encerrado e o que ainda está sendo preparado.

Uma tarefa que faz uma pergunta para você fica de fora das duas opções: ela precisa da sua resposta, não de um toque.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica o que chegou quando há 40 mensagens aguardando ou quando a mensagem mais antiga de alguém está esperando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, das 00:00 às 06:30, as verificações pausam. As mensagens novas ainda são lidas e armazenadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Verificações, em Conexões, aparece "Pausa noturna. Atualização às 06:30". Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa à noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação imediatamente.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas em aberto, toque na linha da sua Machine para ver o status e **Detalhes**, que abre Verificações em Conexões. Se houver tarefas em aberto, a opção aparece no topo da tela no computador. Uma linha curta só aparece enquanto uma verificação está em andamento, falhou ou atrasou. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que foi encontrado em todas as fontes verificadas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". A linha se refere apenas a essa verificação: as tarefas que já estavam na lista continuam como estão. Quando uma tarefa nova fica para um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa adiada até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte, quem escreveu, o assunto ou as primeiras palavras e a nova tarefa ou o motivo para não criar uma, como "Você só estava em cópia, uma pessoa da equipe está respondendo" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação encontrou apenas um motivo vago. Toque em uma mensagem para ler o que foi dito antes e depois dela.

As primeiras 10 mensagens aparecem na lista. Toque abaixo delas para ver o restante. Um número depois de um nome, como (3), indica quantas mensagens novas aquele chat tem. Uma notificação do Android sobre uma mensagem que já está na lista aparece apenas uma vez. A linha fica visível por 12 horas após a verificação.

A contagem inclui apenas e-mails enviados para você. Suas respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os e-mails que The Machine envia para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem aparecem na lista. E-mails sobre cobrança, período de avaliação ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

**Pedir mudanças** informa o que deve mudar: como fazer a tarefa ou, quando o rascunho já está pronto, o que mudar nele. Se você começar a escrever e sair antes de terminar, o texto estará lá quando voltar. **Cancelar** apaga o texto.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, essa opção fica junto dos outros botões quando todos cabem em uma linha. No celular, ela aparece em uma tarefa pronta sem rascunho ou que faz uma pergunta. Nos outros casos, fica no topo de **…**. A tarefa sai da lista na hora, com a opção **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste-a com o mouse para encerrá-la mais rápido. A alteração é mantida.

Resolveu a tarefa em outro lugar, como respondendo no Gmail ou no Slack, ou participando de uma reunião? Durante um dia depois de **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seu próprio e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas de que você participou, nas contas da área Trabalho ou Pessoal da tarefa. Essa informação não aparece na tarefa. Ela faz parte da sua [exportação de dados](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa associação.

Para concluir a tarefa de outro jeito, diga como no **Chat** dela. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não foi possível mudar algo, como a data de vencimento, ela avisa.

Em **…**:

- **Passar…**: passe a tarefa para alguém da equipe, para [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta em um intervalo regular](recurring.md).
- **Não precisa**: a tarefa some da lista. Se quiser, escolha um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir isso no chat, como em "Renomeie para…". O título escolhido por você será mantido.

**Reabrir** traz de volta uma tarefa encerrada. Ela também volta automaticamente quando acontece algo novo, como uma nova mensagem da outra pessoa, mas não quando você responde. Nesse caso, a tarefa informa quando voltou e aparece na lista como nova. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e as informações de pagamento da conta. Contas pagas automaticamente, como uma cobrança por débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior confirma o pagamento, por exemplo, com uma mensagem de confirmação do remetente, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só importa até um horário definido, como uma confirmação antes de uma reunião, é encerrada automaticamente quando esse horário passa. Ela vai para **Feito / descartado** com o status "Não precisa mais". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou de uma tarefa passada para outra pessoa aparecer como pronta, sua Machine verifica os chats recentes com as pessoas envolvidas, inclusive chats em grupo, e aguarda o Slack terminar de ler as mensagens. Quando uma mensagem posterior mostra que a tarefa já foi resolvida, como quando alguém pediu algo e recebeu uma resposta afirmativa, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** pausa o envio: "Não enviado: há uma mensagem nova na conversa". A tarefa mostra essa mensagem com as opções **Ler** e **Refazer para esta mensagem**. Pressione **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa que mudou de local ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda é necessária acompanha os novos planos. Uma tarefa que já não exige nenhuma ação vai para **Feito / descartado** com o status "Não precisa". O chat informa "Atualizado:" e explica o motivo. **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**. Ela também informa que nada é enviado até você pressionar **Enviar**. A dica some de vez quando você usa o botão ou pressiona ×.

No primeiro dia, uma mensagem de boas-vindas no topo de Tarefas informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem ou do que se trata, a organização quando houver uma (nunca apenas porque alguém trabalha nela), o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

Os nomes e as organizações mostram a foto ou o logotipo quando há um no Graph. Caso contrário, mostram as iniciais. Se o logotipo não for legível nesse tamanho, como um logo branco em fundo transparente ou um nome comprido, também aparecem as iniciais.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail. Nada desde então." Ela aparece quando a última conversa com alguém é antiga ou não teve resposta e indica os canais que não estão conectados, como o WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, a opção Conectar ao lado abre as configurações dessa conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título e mostra abaixo como terminou, como "Feito: Sam assinou na terça-feira".

Uma linha discreta acima do rascunho identifica a mensagem de origem, com o logotipo do serviço. Toque nela para ler a conversa. O rascunho mostra o logotipo do destino, para você ver de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho leva em conta a contribuição de alguém em outro lugar, como uma sugestão de uma pessoa da equipe no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Essa linha some quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela a que a tarefa se refere e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app. A mensagem da tarefa tem a marca "Esta tarefa" e fica aberta na conversa. **Mostrar mensagens anteriores** exibe mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo da mensagem.

Em um e-mail em texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Uma mensagem abre do mesmo jeito na pesquisa, no Graph, nas respostas do Ask ou na última verificação, com a marca "Esta mensagem" (ou "Mensagens novas").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, o e-mail abre no app Gmail, se estiver instalado.

Em **Detalhes** de um e-mail, aparecem apenas as informações que não estão no cabeçalho, como os endereços completos em Cc, Bcc ou um endereço diferente para respostas. Se não houver mais informações, nada aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. O link da tarefa para a mensagem original também a abre aqui, com a opção **Abrir no Slack** no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em um deles para mudar), sua última nota e o resultado de um agente de programação. Toque no título para abrir o chat. Uma tarefa concluída aparece de forma compacta. A mensagem de origem fica em **Detalhes**.

Uma tarefa com o status "Aguardando" inclui um link para sua última mensagem para a pessoa, aquela cuja resposta você está esperando: "E-mail para Pat · ter".

## Criar uma tarefa

**Nova tarefa** (em **Pesquisar** no computador, em **+** no celular ou com `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não selecionar **Trabalho** nem **Pessoal**, ela vai para a área correspondente, de acordo com quem ou com o que se refere. Ela também encontra o e-mail relacionado, inclusive mensagens antigas.

Se você fechar a tarefa antes de adicioná-la, o texto e as opções escolhidas estarão lá na próxima vez. Os arquivos não serão mantidos. **Descartar** na mensagem remove o que você escreveu.

- **Prazo**: digite um dia ou horário, como "amanhã", "próxima sex", "3 nov", "14h" ou "daqui a 2 horas". Você também pode usar seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta em um intervalo regular. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule as pessoas ou empresas relacionadas à tarefa, até 5.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa: um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que sua Machine tenha. Pesquise pelo texto ou pelo remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o formulário. No celular, toque na câmera ao lado para tirar uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam anexados à tarefa, e The Machine os lê enquanto trabalha nela. Você pode adicionar apenas arquivos: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho real.
