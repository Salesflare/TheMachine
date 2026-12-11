---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para você aprovar. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 4e30b1f0ec21e727
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

## Onde ficam as tarefas

A página **Tarefas** agrupa as tarefas:

- **Feito agora**: no topo, aparece a última etapa que você confirmou, como um formulário ou um problema, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo que está esperando por você, primeiro o que vence até amanhã. Cada tarefa indica **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (ela precisa primeiro de uma decisão ou resposta sua; quando o trabalho não pode continuar ou ser usado sem algo que só você pode fornecer, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo de reunião ou do resumo diário, uma linha que diz que é só para ler, sem nenhuma ação a fazer (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas sem novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cuja próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, começando pelas mais recentes, com o horário em que foram concluídas, como "Feito há 5 minutos". Tarefas que parecem já estar concluídas aparecem como **Parece feito**.

Depois que você envia algo, uma nota curta informa para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Uma resposta que apenas promete fazer o trabalho, como "Vou enviar até terça-feira", mantém a tarefa aberta: "Enviado. Mantido em aberto." **Abrir** leva você até ela. A pesquisa encontra tarefas pelo título ou pela pessoa para quem foram enviadas, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas da sua Fleet, depois os follow-ups de um quadro e, por fim, o restante. Em cada grupo, primeiro aparecem as tarefas mais recentes. Uma tarefa mantém a posição enquanto sua Machine a prepara e depois de concluída: só o status muda. Nos outros grupos abertos, primeiro aparecem as tarefas atrasadas ou que vencem até amanhã, e depois as mais recentes. A barra lateral mantém a mesma ordem.

**Parece feito** significa que sua Machine entende que a tarefa foi concluída, como "PR #3451 mesclado", mas ela ainda não foi fechada. **Reabrir** coloca a tarefa de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando essa indicação aparece em uma mensagem, a tarefa se fecha sozinha depois de um dia, com **Desfazer**. Caso contrário, ela aguarda você tocar em **Marcar como concluído**.

Uma tarefa que você já resolveu por conta própria, por exemplo respondendo pelo Gmail ou pelo Slack, também se fecha sozinha. Uma resposta dizendo que um arquivo está anexado quando não está não fecha a tarefa.

Quando uma mensagem vem de um endereço que parece ser de alguém que você conhece, como sam@acme-corp.example em vez de sam@acmecorp.example, a tarefa deixa isso claro: "Esta pessoa não é Sam Lee." Ela mostra a pessoa pelo endereço verdadeiro, nunca pelo nome que usou. Sua Machine confirma a mensagem com a pessoa do endereço que você já conhece, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou resposta, indica **Aguardando:** essa etapa. Ela fica em **Aguardando outras pessoas**, recolhida acima de Volta mais tarde, até uma nova mensagem trazê-la de volta. O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio dia do prazo se ele for mais tarde, ou na manhã seguinte se o prazo já tiver passado. Ela informa quem ainda precisa responder.

Quando a tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não fecha a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Então, ela se fecha sozinha e mostra o resultado e **Desfazer**. Se nada chegar até a hora de cobrar, ela volta com **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, diga isso no chat.

Antes de fechar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só fecha quando tudo bate e informa o que verificou. Se algo estiver diferente, se a outra pessoa não tiver esperado sua aprovação ou se a sua parte de uma troca ainda estiver pendente, a tarefa volta e explica o motivo.

Quando a resposta da outra pessoa já está em outra tarefa, como uma resposta a uma mensagem sua, a tarefa que estava aguardando é fechada e aponta para a outra, com **Desfazer**, para que uma resposta corresponda a uma só tarefa.

Quando o resultado vai aparecer em uma página pública da internet mencionada nas mensagens, como um artigo que vai listar você, sua Machine acessa a página na hora de cobrar a outra pessoa. Se o resultado aparecer lá e não aparecia quando a tarefa começou a aguardar, sua Machine verifica a página da mesma forma antes de fechar a tarefa. Ela apenas lê a página, como qualquer visitante faria, e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver chegado, sua Machine acessa a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com a indicação "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as mais recentes apareçam primeiro quando você voltar depois de alguns dias. Não há novidades quando não chegou nenhuma mensagem nova sobre ela e você não fez nada nela, como enviar uma mensagem no chat, editar ou adiar. Apenas abrir a tarefa não conta.

Tarefas urgentes, que vencem em breve ou cujo envio está em andamento continuam em Para você. **Descartar tudo** marca todas as tarefas em Mais antigos como desnecessárias depois de uma confirmação, assim como **Não precisa** faz com uma tarefa por vez, com **Desfazer**. Se algo novo acontecer em uma tarefa, ela volta para Para você.

Uma tarefa que ninguém tocou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** fecha a tarefa, com **Desfazer**. **Manter** mantém a tarefa, e ela nunca mais pergunta. Se não houver resposta por mais uma semana, a tarefa é recolhida em Volta mais tarde, e deixa de ser contabilizada no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma nova mensagem traz a tarefa de volta.

Uma vez por semana, um projeto que ficou parado e não tem nenhuma tarefa em aberto pode receber uma tarefa com uma próxima etapa específica, no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa com a lista vazia. Enquanto verifica, ela desperta e avisa. Se uma verificação falhar ou estiver atrasada, uma linha informa isso, com **Verificar agora** logo abaixo.

Os filtros **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou apenas um tipo. Seu celular e seu computador mostram a mesma seleção. Quando Trabalho ou Pessoal estiver selecionado, **Mostrar todas** volta para todas as tarefas. Um alerta sobre a própria Machine, como uma peça que fica reiniciando, não é de Trabalho nem Pessoal e aparece apenas em Todos.

A linha no topo da lista também permite alternar direto para outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do seu último resumo da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 em aberto. Toque nela para ler o resumo novamente. Use **Copiar** para colá-lo onde quiser. Depois de abrir o resumo ou tocar no **×**, ele fica disponível em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que ainda está em aberto, em Trabalho e Pessoal ou só na opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto** em **Detalhes** permite alterar o projeto ou removê-lo. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área** em **Detalhes** move uma tarefa para sua outra área. O que ela pode ler e enviar também muda junto. **Desfazer**, na mensagem, move a tarefa de volta.

Quando uma tarefa precisa da sua outra área para continuar e todas as mensagens que deram origem a ela estão nessa área, ela é movida para lá automaticamente e prossegue. Caso contrário, aparece **Mover para Trabalho**, e nada é movido até você tocar nessa opção. Uma tarefa que você criou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine encontra a área certa. Até lá, ela não aparece como Trabalho nem Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens que deram origem a ela. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa, e uma tarefa sobre sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega pela sua conta pessoal, como um cliente no WhatsApp, um pedido na sua caixa de e-mail pessoal ou uma [promessa](promises.md) sobre trabalho, é de Trabalho desde o início.

Uma tarefa que você moveu ou classificou por conta própria permanece onde você a colocou. Trabalho ou Pessoal determina onde a tarefa aparece e com quem é compartilhada, nunca para onde ela responde: a resposta sempre vai para a conversa original, mesmo depois de uma mudança, a menos que você escolha outra opção.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho para o qual o e-mail foi enviado e nunca aparece em uma Fleet de Trabalho nem no Graph da equipe.

Quando há duas ou mais tarefas aguardando, **Percorrer** no cabeçalho de Para você passa por elas uma de cada vez, na ordem da lista. Você vê cada rascunho completo, com **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar** e **Pular**.

**Feito** marca a tarefa como concluída e passa para a próxima, com Desfazer. Em um computador, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como concluída, `S` adia, `→` pula e Esc encerra. O cabeçalho informa quanto tempo o processo leva no seu ritmo, como "cerca de 2 min".

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o texto digitado, e Esc volta para a tarefa. A tarefa passa a mostrar **Reescrevendo…** com o texto que você escreveu. Você pode pressionar Enter para continuar enquanto o texto é reescrito. Quando o novo rascunho estiver pronto, ele volta no fim da sequência com a indicação **Novo rascunho**.

Uma tarefa que faz uma pergunta para você também entra na sequência: **Responder** registra sua resposta. Tarefas que ainda estão sendo preparadas entram quando ficam prontas. No fim, a sequência contabiliza o que foi enviado ou fechado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Novas mensagens do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica as mensagens recebidas quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está aguardando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, dentro de uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas: as mensagens novas continuam sendo lidas e armazenadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, as verificações mostram "Pausadas durante a noite. A atualização acontece às 06:30". Se você clicar, digitar ou rolar o conteúdo no app, escrever no chat ou tocar em uma tarefa à noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre faz uma verificação imediata.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas em aberto, toque na linha da sua Machine para vê-la, com **Detalhes**, que abre Verificações em Conexões. Se houver tarefas em aberto, essa opção aparece no topo em um computador. Uma linha curta só aparece enquanto uma verificação está em andamento ou quando ela falhou ou está atrasada. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu novas mensagens, uma linha acima das tarefas informa o que encontrou em todas as fontes consultadas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". Ela informa apenas o resultado daquela verificação: as tarefas que já estavam na lista continuam como estão. Quando uma tarefa nova fica aguardando um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa adiada até amanhã, às 08:30".

Toque na linha para ver cada conversa por e-mail, chat e notificação, junto com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras, e a nova tarefa ou o motivo para não criar uma, como "Você estava em cópia, um colega vai responder" ou "A reunião já está marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação encontrou apenas um motivo vago. Toque em uma delas para ler a mensagem e o que foi dito ao redor.

As primeiras 10 aparecem de início. Toque abaixo delas para ver o restante. Um número depois de um nome, como (3), indica quantas mensagens novas há naquele chat. Uma notificação do Android sobre uma mensagem que já está na lista aparece apenas uma vez. A linha fica visível por 12 horas depois da verificação.

A contagem inclui apenas e-mails enviados para você. Suas próprias respostas são lidas para entender o contexto e as promessas, mas não contam como e-mails novos. Os e-mails da The Machine para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, seu período de teste ou um convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

**Pedir mudanças** informa o que deve ser alterado: como fazer a tarefa ou, quando um rascunho estiver pronto, o que mudar nele. Se você deixar o texto pela metade, ele estará lá quando voltar. **Cancelar** descarta o texto.

**Marcar como concluído** indica que a tarefa foi resolvida. Em um computador, essa opção aparece junto com os outros botões quando cabe em uma linha. No celular, fica visível em uma tarefa pronta sem rascunho ou em uma que faz uma pergunta. Nos outros casos, fica no topo do menu **…**. A tarefa sai da lista na hora, com **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste-a com o mouse para fechá-la mais rápido. A alteração permanece.

Você resolveu a tarefa em outro lugar, como respondendo pelo Gmail ou Slack ou participando de uma reunião? Durante um dia depois de **Marcar como concluído**, sua Machine relaciona o que você fez em outro lugar à tarefa: seu próprio e-mail ou mensagem no chat para as pessoas envolvidas ou uma reunião com elas da qual você participou, nas contas da área de Trabalho ou Pessoal. Isso não aparece na tarefa. A informação faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa informação.

Para concluir a tarefa de outra forma, diga como no **Chat** dela. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não foi possível alterar algo, como a data de vencimento, ela avisa.

No menu **…**:

- **Passar…**: atribua a tarefa a um colega, ao [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta em intervalos regulares](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome** em **Detalhes** para renomear a tarefa. Você também pode pedir isso no chat, por exemplo: "Renomeie para…". O título escolhido permanece.

**Reabrir** traz de volta uma tarefa fechada. Ela também volta automaticamente quando acontece algo novo, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e é ordenada como nova. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você precisa pagar por conta própria, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior indica que a conta foi paga, como uma confirmação de recebimento do pagamento, a tarefa se fecha sozinha. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só importa até um horário determinado, como uma confirmação antes de uma reunião, se fecha sozinha depois desse horário. Ela vai para **Feito / descartado** com o status "Não precisa mais". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou repasse aparecer como pronto para outra pessoa, sua Machine verifica as conversas recentes com as pessoas envolvidas, inclusive conversas em grupo, e espera o Slack terminá-las de ler. Se uma mensagem posterior mostrar que a tarefa já foi concluída, como quando alguém foi solicitado e respondeu que sim, a tarefa se fecha sozinha. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** fica bloqueado: "Não enviado: há uma nova mensagem na conversa". A tarefa mostra a mensagem com **Ler** e **Refazer para esta mensagem**. Pressione **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa que mudou de lugar ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda importa acompanha os novos planos. Uma tarefa sem mais nada a fazer vai para **Feito / descartado** com o status "Não precisa". No chat, aparece "Atualizado:" e o motivo. **Desfazer** traz a tarefa de volta por um dia.

Nas suas primeiras tarefas, uma dica curta mostra as ações principais: **Pedir mudanças** e **Não precisa**, e avisa que nada é enviado até você pressionar **Enviar**. A dica desaparece de vez quando você usa o botão correspondente ou pressiona ×.

No seu primeiro dia, uma mensagem de boas-vindas aparece no topo de Tarefas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem se trata, a organização quando o assunto envolver uma organização (não apenas porque alguém trabalha nela), o projeto, se é de Trabalho ou Pessoal e quando chegou. Toque em um nome para abrir a página da pessoa no Graph.

Se o Graph tiver uma foto ou um logo, ele aparece junto ao nome da pessoa ou da organização. Caso contrário, aparecem as iniciais. Um logo que não dê para ler nesse tamanho, como texto branco em fundo transparente ou uma marca muito larga, também aparece como inicial.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail; nenhuma novidade desde então." Ela aparece quando a última conversa com a pessoa é antiga ou não foi respondida e indica canais que não estão conectados, como WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, toque em Conectar ao lado dele para abrir essa conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título, com o resultado logo abaixo, como "Feito: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta identifica a mensagem que deu origem a ele, com o logo do serviço. Toque na linha para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder diretamente, com o campo de texto, ou um e-mail como conversa, com **Responder** logo abaixo. O rascunho mostra o logo do destino para você ver de imediato se é uma resposta no Slack ou por e-mail.

Quando o rascunho considera uma contribuição de outra conversa, como uma sugestão de um colega no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Essa informação desaparece quando uma atualização substitui o rascunho.

Uma conversa de chat (Slack, WhatsApp, Telegram, Intercom…) aparece inteira, da mensagem mais antiga à mais recente: as mensagens anteriores àquela que originou a tarefa e as respostas seguintes. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa aparecem marcadas como "Esta tarefa" e abertas no chat ou na conversa por e-mail. **Mostrar mensagens anteriores** ou rolar para cima mostra mensagens mais antigas. Um e-mail mostra o restante da conversa recolhido acima e abaixo dele. **Voltar para a tarefa**, no menu **⋮**, com uma seta para trás, fecha a conversa e volta para a tarefa.

Se a conversa estiver na sua Caixa de entrada, **Abrir na Caixa de entrada** no menu **⋮** abre a conversa nessa caixa, na mesma mensagem. Use o botão Voltar do navegador para voltar à tarefa.

Em um e-mail de texto simples, as mensagens anteriores citadas ficam recolhidas atrás de **•••**, como no Gmail. Pressione o botão para vê-las. Links e endereços aparecem como links, nunca como texto puro `<mailto:…>`.

Leia e role o e-mail enquanto as imagens ainda estão carregando.

Uma mensagem também pode ser aberta dessa forma pela pesquisa, pelo Graph, pelas respostas do Ask ou pela última verificação. Ela aparece marcada como "Esta mensagem" (ou "Mensagens novas").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail que o recebeu. No Android, o e-mail abre no app Gmail se você o tiver instalado.

**Detalhes** de um e-mail mostram apenas o que não está no cabeçalho, como endereços completos em Cc, Bcc ou um endereço de resposta diferente. Se não houver mais informações, essa opção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou abrir no app correspondente aparece no menu **⋮**.

**Detalhes** mostram o nome, o projeto e a área da tarefa (toque em uma opção para alterá-la), sua última anotação e o resultado de um agente de programação. Toque no título para abrir o chat. Uma tarefa concluída fica resumida; a mensagem que deu origem a ela aparece em **Detalhes**.

Uma tarefa com status "Aguardando" tem um link para a última mensagem que você enviou à pessoa e pela qual está aguardando resposta: "E-mail para Pat · ter".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, em **+** no celular ou por `N`) cria uma tarefa para qualquer assunto. Criar uma tarefa não envia nada. Se você não selecionar **Trabalho** nem **Pessoal**, ela vai para a área certa de acordo com as pessoas e o assunto. Ela também encontra o e-mail ao qual a tarefa dá follow-up, mesmo que seja antigo.

Se você fechar a janela antes de adicionar a tarefa, o texto e as opções ficam salvos para a próxima vez. Os arquivos não são salvos. **Descartar** na mensagem remove o conteúdo.

- **Prazo**: digite um dia ou horário, como "amanhã", "sexta que vem", "3 nov", "14h" ou "daqui a 2 horas". Você também pode escrever em outros idiomas. O ícone de calendário oferece opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta em intervalos regulares. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule as pessoas ou empresas envolvidas, até 5.
- Ícone de mensagem: anexe a mensagem relacionada, como um e-mail, mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que The Machine tenha recebido. Pesquise pelo texto ou pelo remetente. Cada resultado mostra de onde veio, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou solte arquivos no formulário. No celular, toque na câmera ao lado para tirar uma foto. Você pode anexar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam com a tarefa e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como imagem pequena. Toque nela para vê-la em tamanho maior.
