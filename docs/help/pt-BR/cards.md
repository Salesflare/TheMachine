---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa da sua atenção, pronta para você aprovar. Veja o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 4eb23ffe514ff9be
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa da sua atenção. Uma tarefa por assunto, não importa quantas mensagens ele envolva.

## Onde ficam as tarefas

A página **Tarefas** agrupa as tarefas:

- **Feito agora**: no topo, uma última etapa que você confirmou, como um formulário ou problema, foi concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e você também recebe uma notificação no celular.
- **Para você**: tudo que está esperando por você, começando pelo que vence até amanhã. Cada tarefa indica **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (primeiro, ela precisa da sua decisão ou resposta; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, informação ou escolha, uma linha sob o título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo de reunião ou do resumo diário, uma linha informa que é só para ler, sem nada a fazer (**Feito** a remove).
- **Mais antigos**: tarefas recolhidas sem nenhuma novidade há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cuja próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta a **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, começando pelas mais recentes, com o horário em que foram concluídas, como "Concluída há 5 minutos". Tarefas que parecem já estar concluídas aparecem marcadas como **Parece feito**.

Depois que você envia algo, uma nota curta informa para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Uma resposta que apenas promete fazer o trabalho, como "Vou enviar até terça-feira", mantém a tarefa aberta: "Enviado. Mantida aberta." **Abrir** leva você até ela. A pesquisa encontra tarefas pelo título ou por quem as recebeu, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, os follow-ups de um quadro e, por fim, o restante. Dentro de cada grupo, as tarefas mais recentes aparecem primeiro. Uma tarefa mantém a posição enquanto sua Machine a prepara e quando é concluída: só o marcador muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã aparece primeiro, seguido do restante, das tarefas mais recentes às mais antigas. A barra lateral mantém a mesma ordem.

**Parece feito** significa que sua Machine percebeu que algo foi concluído, como "PR #3451 mesclado", mas a tarefa ainda não foi fechada. **Reabrir** coloca a tarefa de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem indica que a tarefa foi concluída, ela se fecha sozinha depois de um dia, com a opção **Desfazer**. Caso contrário, ela espera você usar **Marcar como feito**.

Uma tarefa que você já resolveu por conta própria, por exemplo respondendo no Gmail ou no Slack, também se fecha sozinha. Uma resposta dizendo que há um arquivo anexado, quando não há nenhum, não fecha a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example em vez de sam@acmecorp.example, a tarefa informa isso com clareza: "Esta pessoa não é Sam Lee." A pessoa aparece pelo próprio endereço, nunca pelo nome que usou. Sua Machine verifica a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda espera outra pessoa, como uma revisão ou resposta, mostra **Aguardando:** e a etapa pendente. Ela fica em **Aguardando outras pessoas**, recolhida acima de Volta mais tarde, até uma nova mensagem trazê-la de volta. O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio prazo se ele for mais tarde no mesmo dia, ou na manhã seguinte depois que o prazo passar. Ela informa quem ainda está sendo aguardado.

Quando uma tarefa depende de um resultado que outra pessoa deve entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não fecha a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem indicar que o resultado chegou. Então, fecha sozinha e mostra o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar, ela volta com a opção **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, diga isso no chat.

Antes de fechar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só fecha quando tudo corresponde e informa o que verificou. Se algo estiver diferente, se a outra pessoa não tiver esperado sua aprovação ou se a sua parte de uma troca ainda estiver em aberto, a tarefa volta e explica o motivo.

Quando a resposta da outra pessoa já está em outra tarefa, como uma resposta que você está esperando, a tarefa que aguardava é fechada e aponta para a outra, com a opção **Desfazer**. Assim, uma resposta gera apenas uma tarefa.

Quando o resultado deve aparecer em uma página pública da internet mencionada nas mensagens, como um artigo que vai listar você, sua Machine lê essa página na hora de cobrar a pessoa. Se o resultado estiver lá e não estivesse quando a tarefa começou a aguardar, ele é verificado da mesma forma antes de a tarefa ser fechada. Sua Machine só lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado não estiver na página e o prazo ainda não tiver chegado, sua Machine lê a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as novas apareçam primeiro depois de alguns dias longe. Não há novidades quando a tarefa não recebeu mensagens novas nem teve nenhuma ação sua, como uma mensagem no chat, uma edição ou um adiamento. Só olhar a tarefa não conta.

Tarefas urgentes, que vencem em breve ou que têm um envio em andamento continuam em Para você. **Descartar tudo** marca todas as tarefas de Mais antigos como desnecessárias depois de uma confirmação, assim como **Não precisa** faz com uma tarefa de cada vez, com a opção **Desfazer**. Se houver uma novidade em uma delas, ela volta para Para você.

Uma tarefa que ninguém tocou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** fecha a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa e ela não pergunta de novo. Se ninguém responder por mais uma semana, ela é recolhida em Volta mais tarde, e deixa de ser contada no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar ou adiar a tarefa ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem nada em aberto pode receber uma tarefa com uma próxima etapa específica, no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa da sua atenção, sua Machine descansa e deixa a lista vazia. Enquanto verifica, ela desperta e avisa você. Se uma verificação falhou ou está atrasada, a linha informa isso, com a opção **Verificar agora** abaixo.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou só um tipo. Seu celular e computador mostram a mesma seleção. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta para a lista completa. Um alerta sobre a própria Machine, como uma parte que fica reiniciando, não é de Trabalho nem Pessoal e aparece apenas em Todos.

A linha no topo da lista também permite mudar direto para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do seu último resumo da manhã ou do fim do dia e o que ele contou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque na linha para ler o resumo novamente e use **Copiar** para colá-lo onde quiser. Depois que você abre o resumo ou toca no **×**, ele fica disponível em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, a linha mostra **Hoje até agora**: o que foi concluído hoje e o que continua em aberto, em Trabalho e Pessoal ou só na opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto sob o título. Toque nele para abrir o projeto. **Projeto** em **Detalhes** permite mudar o projeto ou removê-lo. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área** em **Detalhes** move uma tarefa para a outra área. O que ela pode ler e enviar também muda. **Desfazer** na nota move a tarefa de volta.

Quando uma tarefa precisa da outra área para continuar e todas as mensagens de origem estão lá, ela é movida automaticamente e continua. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar nessa opção. Uma tarefa que você criou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine identifica a área certa. Até lá, ela não aparece em Trabalho nem Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens que deram origem a ela. Quando precisa de outras mensagens da outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa, e uma tarefa sobre a sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega a você por uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de e-mail pessoal ou uma [promessa](promises.md) relacionada ao trabalho, é de Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área sempre fica onde você a colocou. Trabalho ou Pessoal define onde a tarefa aparece e com quem é compartilhada, nunca para onde ela responde: a resposta sempre vai para onde está a conversa, mesmo depois de uma mudança, a menos que você escolha outra opção.

Mesmo assim, uma tarefa Pessoal responde pelo endereço de trabalho que recebeu o e-mail e nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Quando há duas ou mais tarefas esperando, **Percorrer** no cabeçalho de Para você passa por elas uma de cada vez, na ordem da lista. Cada rascunho aparece completo, com as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar** e **Pular**.

**Feito** marca a tarefa como concluída e passa para a próxima, com a opção Desfazer. No computador, Enter envia o que está na tela, `D` marca a tarefa como concluída, `S` adia, `→` pula e Esc encerra. O cabeçalho informa quanto tempo isso leva no seu ritmo, como "cerca de 2 min".

No fim, o resumo informa o que foi enviado ou fechado e o que ainda está sendo preparado.

Uma tarefa que faz uma pergunta fica de fora: ela precisa da sua resposta, não de um toque.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Novas mensagens do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. A verificação acontece quando há 40 mensagens esperando ou quando a mensagem mais antiga de uma pessoa está esperando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas: as mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30 para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, a seção Verificações informa "Pausadas durante a noite. Atualização às 06:30". Se você clicar, digitar ou rolar o app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação na hora.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas em aberto, toque na linha da sua Machine para ver as opções, incluindo **Detalhes**, que abre Verificações em Conexões. Se houver tarefas em aberto, a opção fica no topo no computador. Uma linha curta aparece ali apenas durante uma verificação ou quando uma falhou ou está atrasada. Você também pode pedir no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que encontrou em todas as fontes que leu, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". A linha se refere apenas àquela verificação: as tarefas que já estavam na sua lista continuam como estavam. Quando uma tarefa nova fica esperando por um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa aguardando até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras, além da tarefa nova ou do motivo para não criar uma, como "Você estava em cópia, uma pessoa da equipe está respondendo" ou "A reunião já está marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação recebeu apenas uma justificativa vaga. Toque em uma delas para ler a mensagem e o contexto ao redor.

As 10 primeiras aparecem de início. Toque abaixo delas para ver o restante. Um número depois de um nome, como (3), indica quantas mensagens novas aquele chat tem. Uma notificação do Android sobre uma mensagem que já está na lista aparece apenas uma vez. A linha fica disponível por 12 horas depois da verificação.

A contagem inclui apenas e-mails enviados para você. Suas respostas são lidas para entender o contexto e as promessas, mas não contam como e-mails novos. Os e-mails da própria The Machine para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

**Pedir mudanças** informa o que mudar: como fazer a tarefa ou, quando um rascunho estiver pronto, o que mudar nele. Se você deixar o texto pela metade, ele estará lá quando voltar. **Cancelar** apaga o texto.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, aparece junto dos outros botões quando todos cabem em uma linha. No celular, fica à vista em uma tarefa pronta sem rascunho ou em uma tarefa que faz uma pergunta. Nos outros casos, fica no topo do menu **…**. A tarefa sai da lista na hora, com a opção **Desfazer** na mensagem. Deslize a mensagem ou arraste-a para fora com o mouse para fechá-la mais cedo. A alteração permanece.

Você resolveu a tarefa em outro lugar, como respondendo no Gmail ou no Slack, ou participando de uma reunião? Por um dia depois de **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seu e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas à qual você compareceu, nas contas da área Trabalho ou Pessoal da tarefa. Essa atividade não aparece na tarefa. Ela faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove a associação.

Para concluir a tarefa de outra forma, explique no **Chat** dela. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não foi possível mudar algo, como a data de vencimento, ela avisa.

No menu **…**:

- **Passar…**: atribua a tarefa a alguém da equipe, a [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta em intervalos regulares](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir no chat, por exemplo: "Renomeie para …". O título escolhido permanece.

**Reabrir** traz de volta uma tarefa fechada. Ela também volta sozinha quando algo novo acontece, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece na lista como nova. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar por conta própria, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como por débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior informa que o pagamento foi feito, como uma confirmação do remetente, a tarefa se fecha sozinha. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só importa até um horário determinado, como uma confirmação antes de uma reunião, se fecha sozinha depois desse horário. Ela vai para **Feito / descartado** como "Não é mais necessária". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou repasse para outra pessoa aparecer como pronta, sua Machine verifica suas conversas recentes com as pessoas envolvidas, inclusive chats em grupo, e espera o Slack lê-las. Se uma mensagem posterior indicar que a tarefa já foi resolvida, como quando alguém foi consultado e respondeu que sim, ela se fecha sozinha. **Desfazer** traz a tarefa de volta por um dia.

Se alguém escrever na mesma conversa depois que o rascunho foi criado, **Enviar** fica bloqueado: "Não enviado: nova mensagem na conversa". A tarefa mostra a mensagem com as opções **Ler** e **Refazer para esta mensagem**. Pressione **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa transferida para outro local ou uma reserva cancelada, The Machine atualiza as tarefas por conta própria. Uma tarefa que ainda for necessária segue o novo plano. Se não houver mais nada a fazer, ela vai para **Feito / descartado** como "Não precisa", e o chat informa "Atualizada:" seguido do motivo. **Desfazer** traz a tarefa de volta por um dia.

Nas suas primeiras tarefas, uma dica curta mostra as principais opções: **Pedir mudanças** e **Não precisa**. Ela também informa que nada é enviado até você pressionar **Enviar**. A dica desaparece de vez quando você usa o botão ou pressiona ×.

No seu primeiro dia, o topo de Tarefas dá as boas-vindas e mostra quem está esperando há mais tempo pela sua resposta. Essa resposta é preparada primeiro para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem se trata, a organização quando ela for relevante, o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

Quando o Graph tem uma foto ou um logotipo, eles aparecem ao lado do nome ou da organização. Caso contrário, aparecem as iniciais. Um logotipo que não dê para ler em tamanho pequeno, como letras brancas em fundo transparente ou um logotipo comprido com o nome por extenso, também aparece como inicial.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail; nada desde então". Ela aparece quando a última conversa com a pessoa é antiga ou ficou sem resposta, e informa quais canais não estão conectados, como o WhatsApp. Sua Machine diz o que não sabe em vez de fazer suposições.

Quando a linha menciona um canal que não está conectado, a opção Conectar ao lado dele abre essa conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título, com o resultado logo abaixo, como "Concluída: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta identifica a mensagem de origem e mostra o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat aparece como conversa, com o campo para responder; um e-mail aparece como conversa, com **Responder** abaixo. O rascunho mostra o logotipo do destino para você ver de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho considera a contribuição de alguém em outro lugar, como uma sugestão de uma pessoa da equipe no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma única conversa, das mensagens mais antigas às mais recentes: as mensagens anteriores àquela relacionada à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa aparecem marcadas como "Esta tarefa" e ficam abertas na tela, tanto no chat quanto na conversa de e-mail. **Mostrar mensagens anteriores** ou rolar para cima carrega mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo da mensagem. **Voltar para a tarefa**, no menu **⋮**, fecha a conversa e mostra a tarefa.

Em um e-mail de texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Pressione para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Uma mensagem também abre da mesma forma pela pesquisa, pelo Graph, pelas respostas do Assistente ou pela última verificação, marcada como "Esta mensagem" ou "Mensagens novas".

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail que o recebeu. No Android, ele abre no app Gmail, se você tiver o app instalado.

**Detalhes** de um e-mail mostra apenas o que não aparece no cabeçalho, como os endereços completos de Cc, Cco ou um endereço de resposta diferente. Se não houver mais informações, a seção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou o app da própria mensagem aparece no menu **⋮**.

**Detalhes** mostra o nome, o projeto, a área (toque em um deles para mudar), sua última nota e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída fica compacta, e a mensagem de origem aparece em **Detalhes**.

Uma tarefa com "Aguardando" inclui um link para sua última mensagem para a pessoa, aquela cuja resposta você está esperando: "E-mail para Pat · ter".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** nem **Pessoal**, ela vai para a área certa de acordo com quem e com o que se trata. Ela também encontra o e-mail relacionado ao follow-up, mesmo que seja antigo.

Se você fechar a tarefa antes de adicioná-la, o texto e as opções escolhidas estarão lá na próxima vez. Os arquivos não são mantidos. **Descartar** na mensagem remove o texto e as opções.

- **Vence**: digite um dia ou horário, como "amanhã", "próxima sex", "3 nov", "14h" ou "daqui a 2 horas". Você também pode usar seu próprio idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta em intervalos regulares. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule as pessoas ou empresas relacionadas, até 5.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa, como um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que sua Machine tenha. Pesquise pelo texto ou pelo remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado tira uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). × remove um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como imagem pequena. Toque nela para ver em tamanho grande.
