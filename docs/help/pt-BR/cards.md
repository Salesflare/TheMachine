---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber seu sim. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 847134ee9ae0ee93
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, não importa quantas mensagens ele envolva.

## Onde ficam as tarefas

A página **Tarefas** organiza tudo assim:

- **Feito agora**: no topo, aparece uma última etapa que você confirmou, como o envio de um formulário ou a resolução de um problema enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo que está esperando por você, primeiro o que vence até amanhã. Cada tarefa indica **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (ela precisa primeiro de uma decisão ou resposta sua; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, um dado ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo de reunião ou do resumo diário, uma linha dizendo que é só para ler, sem nada a fazer (**Feito** tira a tarefa da lista).
- **Mais antigos**: tarefas sem novidades há uma semana, recolhidas abaixo.
- **Aguardando outras pessoas**: tarefas em que a próxima etapa depende de outra pessoa, recolhidas abaixo.
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta à pergunta **Ainda precisa?** (abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com a hora em que foram concluídas, como “Feito há 5 minutos”. Tarefas que parecem já concluídas aparecem com a indicação **Parece feito**.

Depois que você envia, uma nota curta informa para onde a tarefa foi, como “Enviado. Movido para Feito.” ou “Enviado. Movido para Volta mais tarde até seg.”. Uma resposta que só promete fazer o trabalho, como “Vou enviar até terça-feira”, mantém a tarefa aberta: “Enviado. Mantido em aberto.” **Abrir** leva você até ela. A pesquisa encontra tarefas pelo título ou pelo destinatário, inclusive em Volta mais tarde e Feito.

Em **Para você**, primeiro aparecem o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, os follow-ups de um quadro e, por último, o restante. Dentro de cada grupo, a ordem é da mais recente para a mais antiga. A tarefa não muda de lugar enquanto sua Machine a prepara nem quando é concluída. Só o indicador muda. Nos outros grupos abertos, primeiro aparecem as tarefas atrasadas ou que vencem até amanhã, e depois as mais recentes. A barra lateral mantém a mesma ordem.

**Parece feito** significa que sua Machine percebeu que a tarefa foi concluída, como “PR #3451 mesclado”, mas ela ainda não foi encerrada. **Reabrir** coloca a tarefa de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando a indicação aparece em uma mensagem, a tarefa é encerrada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, ela espera você tocar em **Marcar como feito**.

Uma tarefa que você já resolveu, por exemplo, respondendo no Gmail ou no Slack, também é encerrada automaticamente. Uma resposta dizendo que um arquivo está anexado quando ele não está não encerra a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example no lugar de sam@acmecorp.example, a tarefa avisa claramente: “Essa pessoa não é Sam Lee.” Ela identifica a pessoa pelo endereço real, nunca pelo nome usado na mensagem. Sua Machine verifica esse tipo de mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou resposta, indica **Aguardando:** e a etapa pendente. Ela fica em **Aguardando outras pessoas**, recolhida acima de Volta mais tarde, até uma nova mensagem trazê-la de volta. O mesmo vale depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio prazo quando ele é mais tarde hoje, ou na manhã seguinte quando o prazo já passou. Ela informa quem ainda precisa responder.

Quando a tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não encerra a tarefa. Ela fica em **Aguardando outras pessoas** até uma mensagem indicar que o resultado chegou e, então, é encerrada automaticamente, com o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar, a tarefa volta com a opção **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, diga isso no chat.

Antes de encerrar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa se tudo corresponder e informa o que verificou. Se algo estiver diferente, se a outra pessoa tiver ignorado sua aprovação ou se a sua parte da troca ainda estiver pendente, a tarefa volta e explica o motivo.

Quando a resposta da outra pessoa já estiver em outra tarefa, como uma resposta a ela, a tarefa que estava aguardando é encerrada e aponta para a outra, com a opção **Desfazer**. Assim, uma resposta gera uma só tarefa.

Quando o resultado for aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai listar você, sua Machine acessa essa página na hora de cobrar a outra pessoa. Se o resultado estiver lá e não estava quando a tarefa começou a aguardar, ela verifica tudo da mesma forma antes de encerrar. Sua Machine só lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver chegado, sua Machine acessa a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com a indicação “Verificado” ou “Não foi possível abrir” e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as novas apareçam primeiro quando você voltar depois de alguns dias. Não há novidades quando não chega nenhuma mensagem nova e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só abrir a tarefa não conta.

Tarefas urgentes, com prazo próximo ou com um envio a caminho continuam em Para você. **Descartar tudo** marca todas as tarefas de Mais antigos como não necessárias, após uma confirmação, da mesma forma que **Não precisa** faz com cada tarefa, com a opção **Desfazer**. Se algo novo acontecer em uma tarefa, ela volta para Para você.

Uma tarefa que ninguém tocou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa e ela nunca mais pergunta. Se não houver resposta por mais uma semana, ela vai para Volta mais tarde, e deixa de contar no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem tarefas abertas pode ganhar uma tarefa com uma próxima etapa específica, no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e a lista fica vazia. Enquanto verifica, ela desperta e avisa. Se uma verificação falhar ou atrasar, a linha informa isso e mostra **Verificar agora**.

**Todos**, **Trabalho** e **Pessoal**, no topo da barra lateral, mostram todas as tarefas ou só um tipo. Seu celular e computador mostram a mesma seleção. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta para a lista completa. Um alerta sobre a própria Machine, como uma peça que fica reiniciando, não é de Trabalho nem Pessoal e aparece somente em Todos.

A linha no topo da lista também permite ir direto para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do último resumo da manhã ou do fim do dia e quantas tarefas ele incluiu, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo outra vez. Use **Copiar** para colá-lo onde quiser. Depois que você abre o resumo ou toca no **×**, ele continua nos seus dispositivos até o próximo resumo.

Se não houver um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que continua em aberto, em Trabalho e Pessoal ou só na opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite mudar o projeto ou removê-lo. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para sua outra área. O que ela pode ler e enviar também muda com ela. **Desfazer**, na mensagem, move a tarefa de volta.

Quando uma tarefa precisa estar na sua outra área para continuar, e todas as mensagens de origem estão nela, a tarefa é movida automaticamente e segue adiante. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar nessa opção. Uma tarefa que você criou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine identifica a área certa. Até lá, ela não aparece como Trabalho nem Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de origem. Quando precisa acessar outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa. Já uma tarefa sobre sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

O trabalho que chega a uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) sobre trabalho, é Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área permanece nela. Trabalho ou Pessoal define onde a tarefa aparece e com quem é compartilhada, nunca para onde ela responde. A resposta sempre vai para onde está a conversa, mesmo depois de uma mudança, a menos que você escolha outro caminho.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho em que o e-mail chegou, e nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Quando há duas ou mais tarefas aguardando, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista, mostrando cada rascunho completo, com **Enviar** ou **Fazer**, **Pedir mudanças**, **Adiar** e **Pular**. No computador, Enter envia o que está na tela, `S` adia, `→` pula e Esc encerra. O cabeçalho informa quanto tempo isso leva no seu ritmo, como “cerca de 2 min”.

No fim, o resumo mostra o que foi enviado ou encerrado e o que ainda está sendo preparado.

Uma tarefa que faz uma pergunta fica fora das duas opções: ela precisa da sua resposta, não de um toque.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, de dia e de noite. Novas mensagens do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica as mensagens quando há 40 mensagens aguardando ou quando a mensagem mais antiga de alguém está aguardando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, dentro de uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas. As mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30, para deixar suas tarefas prontas antes do resumo da manhã. Em Conexões, a indicação das verificações diz “Pausadas durante a noite. Atualização às 06:30”. Se você clicar, digitar ou rolar no app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações são retomadas normalmente até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação na hora.

**Verificar agora** lê todas as fontes na hora. Se não houver tarefas abertas, toque na linha da sua Machine para ver **Detalhes**, que abre Verificações em Conexões. Se houver tarefas abertas, a opção fica no topo da tela no computador. Uma linha curta aparece ali somente enquanto uma verificação está em andamento ou quando uma falhou ou atrasou. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas mostra o que foi encontrado em todas as fontes lidas, como “13 mensagens verificadas às 16:11 · nenhuma tarefa nova” ou “· 2 tarefas novas”. A linha se refere somente àquela verificação. As tarefas que já estavam na lista continuam como estavam. Quando uma tarefa nova aguarda um momento melhor, como o resumo da manhã, a linha informa até quando: “1 tarefa adiada até amanhã, 08:30”.

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte, quem escreveu, o assunto ou as primeiras palavras, além da nova tarefa ou do motivo para não criar uma, como “Você estava em cópia, uma pessoa da equipe está respondendo” ou “Reunião já marcada para quinta-feira”. Uma conversa não mostra o motivo quando a verificação deu apenas uma justificativa vaga. Toque em uma delas para ler a mensagem e o que foi dito antes e depois.

As primeiras 10 aparecem de início. Toque abaixo delas para ver o restante. Um número depois de um nome, como (3), indica quantas mensagens novas aquele chat tem. Uma notificação do Android sobre uma mensagem que já está na lista aparece uma só vez. A linha fica visível por 12 horas após a verificação.

A contagem inclui apenas os e-mails enviados para você. Suas próprias respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os e-mails da própria The Machine, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

**Pedir mudanças** informa o que precisa mudar: como fazer a tarefa ou, quando um rascunho estiver pronto, o que mudar nele. Se você começar a digitar e sair antes de terminar, o texto estará lá quando voltar. **Cancelar** descarta o texto.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, fica junto dos outros botões quando todos cabem em uma linha. No celular, aparece na tela em tarefas prontas sem rascunho ou que fazem uma pergunta. Nos outros casos, fica no topo de **…**. A tarefa sai da lista na hora, com a opção **Desfazer** na mensagem. Deslize a mensagem ou arraste-a com o mouse para fechá-la mais rápido. A alteração é mantida.

Você resolveu a tarefa por outro caminho, como respondendo no Gmail ou no Slack ou participando de uma reunião? Durante um dia depois de **Marcar como feito**, sua Machine associa o que você fez por outro caminho à tarefa: seu e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas de que você participou, nas contas do lado Trabalho ou Pessoal da tarefa. Essa informação não aparece na tarefa. Ela faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa associação.

Para resolver a tarefa de outra forma, diga isso no **Chat**. A resposta menciona somente o que mudou, como o adiamento e até quando. Se algo não puder ser alterado, como o prazo, ela avisa.

Em **…**:

- **Passar…**: encaminhe a tarefa para uma pessoa da equipe, para [Claude Code ou Codex](hand-to-agent.md) ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta seguindo uma frequência](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir isso no chat, como “Renomeie para …”. O título escolhido é mantido.

**Reabrir** traz uma tarefa encerrada de volta. Ela também volta automaticamente quando algo novo acontece, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece como nova na lista. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento que constam na conta. Contas pagas automaticamente, como débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior mostra que a conta foi paga, como uma confirmação de pagamento do remetente, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só importa até determinado horário, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** com a indicação “Não é mais necessário”. **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou repasse para alguém aparecer como pronto, sua Machine verifica suas conversas recentes com as pessoas envolvidas, incluindo chats em grupo, e espera o Slack lê-las. Quando uma mensagem posterior mostra que a tarefa já foi resolvida, como quando alguém recebeu o pedido e aceitou, ela é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** fica bloqueado e aparece a mensagem: “Não enviado: chegou uma mensagem nova na conversa”. A tarefa mostra essa mensagem com as opções **Ler** e **Refazer para esta mensagem**. Toque em **Enviar** de novo para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa que mudou de local ou uma reserva que foi cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda importa acompanha os novos planos. Uma tarefa sem mais nenhuma etapa vai para **Feito / descartado** com a indicação “Não precisa”. No chat, aparece “Atualizado:” com o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**, além de avisar que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez depois que você usa o botão correspondente ou toca em ×.

No primeiro dia, uma mensagem de boas-vindas aparece no topo de Tarefas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem se trata, a organização quando o assunto é uma organização (nunca apenas porque alguém trabalha nela), o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

O nome e a organização mostram uma foto ou um logotipo, se houver no Graph, e as iniciais se não houver. Se o logotipo não ficar legível nesse tamanho, como um logo branco em fundo transparente ou uma marca nominativa larga, também aparecem as iniciais.

Às vezes, uma linha discreta indica o que não se sabe, como “Último contato há 12 dias por e-mail; nada desde então”. Ela aparece quando a última conversa com a pessoa é antiga ou não teve resposta e informa os canais que não estão conectados, como WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, toque em Conectar ao lado dele para abrir essa conexão.

O título informa o que precisa ser feito e só muda quando a tarefa muda. Uma tarefa concluída mantém o título e mostra abaixo como terminou, como “Feito: Sam assinou na terça-feira”.

Acima do rascunho, uma linha discreta identifica a mensagem de origem com o logotipo do serviço. Toque nela para ler a conversa. O rascunho mostra o logotipo do destino, para você saber de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho usa informações de alguém em outro lugar, como uma sugestão de uma pessoa da equipe no Slack, uma linha informa isso, como “Com base na mensagem de Sam em #ops”. Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Uma conversa (Slack, WhatsApp, Telegram, Intercom…) aparece como um único chat, da mensagem mais antiga para a mais recente: primeiro, as mensagens anteriores à mensagem da tarefa e, depois, as respostas. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app. A mensagem da tarefa vem marcada como “Esta tarefa” e aparece em destaque. **Mostrar mensagens anteriores** adiciona mensagens mais antigas. O restante da conversa por e-mail aparece recolhido acima e abaixo da mensagem.

Uma mensagem também abre da mesma forma na pesquisa, no Graph, nas respostas do Ask ou na última verificação, marcada como “Esta mensagem” ou “Mensagens novas”.

**Abrir no Gmail** abre o e-mail na conta do Gmail que o recebeu. No Android, ele abre no app Gmail, se você tiver o app.

**Detalhes** de um e-mail mostram somente o que não aparece no cabeçalho, como endereços completos em Cc, Bcc ou um endereço diferente para respostas. Se não houver mais nada a mostrar, essa seção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. O link da tarefa para a própria mensagem também a abre aqui, com **Abrir no Slack** na parte inferior.

**Detalhes** mostram o nome, o projeto e a área (toque em um deles para mudar), sua última observação e o resultado de um agente de programação. Toque no título para abrir o chat. Uma tarefa concluída continua compacta. A mensagem de origem fica em **Detalhes**.

Uma tarefa com a indicação “Aguardando” inclui um link para sua última mensagem à pessoa, aquela pela qual você está esperando: “E-mail para Pat · ter”.

## Crie uma tarefa

**Nova tarefa** (em **Pesquisar** no computador, em **+** no celular ou com `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, a tarefa vai para a área certa de acordo com quem e com o que ela se relaciona. Ela também encontra o e-mail relacionado ao follow-up, mesmo que seja antigo.

Feche a tarefa antes de adicioná-la, e seu texto e suas escolhas estarão lá da próxima vez. Os arquivos não serão mantidos. **Descartar** na mensagem remove o conteúdo.

- **Vence**: digite um dia ou horário, como “amanhã”, “próxima sex.”, “3 nov.”, “14h” ou “daqui a 2 horas”, também no seu idioma. O ícone do calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta seguindo uma frequência. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa, seja um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra que The Machine tenha. Pesquise por texto ou remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado tira uma foto. É possível adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê enquanto trabalha nela. Os arquivos já são suficientes: The Machine preenche a tarefa usando um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para vê-la em tamanho real.
