---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa da sua atenção, pronta para você aprovar. Veja o que significa cada parte de uma tarefa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 07e7d10b3661a35d
---
Sua Machine lê tudo o que chega e cria uma tarefa só quando algo precisa da sua atenção. Uma tarefa por assunto, mesmo que envolva várias mensagens.

## Onde ficam as tarefas

A página **Tarefas** agrupa tudo:

- **Feito agora**: no topo, mostra uma última etapa que você confirmou, como um formulário ou um problema, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e seu celular também recebe a notificação.
- **Para você**: tudo o que está esperando por você, começando pelo que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a ação), **Precisa de você** (precisa primeiro de uma decisão ou resposta sua; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, um fato ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nisso) ou, no caso de um resumo de reunião ou do resumo diário, uma linha avisando que é só para ler, sem nenhuma ação a fazer (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas que não tiveram novidades por uma semana (abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, começando pelas mais recentes, com o horário em que foram concluídas, como "Feito há 5 minutos". Tarefas que parecem já ter sido concluídas aparecem como **Parece feito**.

Depois que você envia algo, uma nota curta informa para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Volta mais tarde até segunda." Uma resposta que só promete fazer o trabalho, como "Vou enviar até terça", mantém a tarefa aberta: "Enviado. Mantido em aberto." **Abrir** leva você até ela. A pesquisa encontra tarefas pelo título ou por quem recebeu a mensagem, inclusive em Volta mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, os follow-ups de um quadro e, por último, o restante. Dentro de cada grupo, as mais recentes aparecem primeiro. A tarefa mantém o lugar enquanto sua Machine a prepara e quando é concluída. Só o marcador muda. Nos outros grupos abertos, aparecem primeiro as tarefas atrasadas ou que vencem até amanhã, e depois as mais recentes. A barra lateral mantém a mesma ordem.

Logo depois do que vence em breve aparecem as tarefas mais importantes. As que estão perdendo a relevância ficam por último. Sua Machine avalia isso com base no que já sabe: a importância do assunto, uma promessa que você fez, um prazo nesta semana, a proximidade com as pessoas envolvidas e se esperar pode piorar a situação ou tornar a tarefa menos relevante. Você não precisa configurar nada, e isso não tem custo extra de IA.

Com os [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um sinal de que o trabalho foi concluído. Enquanto a tarefa ainda estiver aberta, **Reabrir** a coloca de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que o trabalho foi concluído, a tarefa é fechada automaticamente depois de um dia, com **Desfazer**. Caso contrário, ela espera você **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi concluído antes do primeiro aviso programado, a tarefa será fechada com **Desfazer** e o aviso será cancelado.

Uma tarefa que você já resolveu por conta própria, por exemplo, respondendo no Gmail ou no Slack, também é fechada automaticamente. Uma resposta que diz que um arquivo está anexado quando não está não fecha a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example em vez de sam@acmecorp.example, a tarefa informa isso claramente: "Esta pessoa não é Sam Lee." A pessoa aparece com o próprio endereço, nunca com o nome usado na mensagem. Sua Machine verifica a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou resposta, mostra a etapa em **Aguardando:**. Ela fica recolhida em **Aguardando outras pessoas**, acima de Volta mais tarde, até uma nova mensagem trazê-la de volta. O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no dia do prazo se ele for mais tarde, ou na manhã seguinte quando o prazo já tiver passado. Ela informa quem ainda precisa responder.

Quando a tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não fecha a tarefa. Ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Então, fecha automaticamente, com o resultado e **Desfazer**. Se nada chegar até a hora de cobrar, ela volta com **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, diga isso no chat.

Antes de fechar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só fecha quando tudo corresponde e informa o que verificou. Se algo estiver diferente, se a outra pessoa não tiver esperado sua aprovação ou se a sua parte de uma troca ainda estiver em aberto, a tarefa volta e informa o motivo.

Quando a resposta da outra pessoa já estiver em outra tarefa, como uma resposta a uma mensagem sua, a tarefa que estava aguardando é fechada e aponta para a outra, com **Desfazer**, para que uma resposta gere apenas uma tarefa.

Quando o resultado for aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai listar você, sua Machine acessa essa página na hora de cobrar a outra pessoa. Se o resultado estiver lá e não estivesse quando a tarefa começou a aguardar, ele será verificado da mesma forma antes de a tarefa ser fechada. Sua Machine só lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver chegado, sua Machine acessa a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as novas apareçam primeiro depois de alguns dias fora. Não há novidades quando não chega nenhuma mensagem nova e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só olhar a tarefa não conta.

Tarefas urgentes, que vencem em breve ou têm um envio em andamento continuam em Para você. O mesmo vale para tarefas importantes, que podem piorar se você esperar, que envolvem uma promessa sua ou ajudam um objetivo, a menos que estejam perdendo a relevância. **Descartar tudo** marca todas as tarefas de Mais antigos como desnecessárias depois de uma confirmação, da mesma forma que **Não precisa** faz uma por vez, com **Desfazer**. Se surgir uma novidade em alguma tarefa, ela volta para Para você.

Uma tarefa que ninguém tocou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** fecha a tarefa, com **Desfazer**. **Manter** mantém a tarefa, que não perguntará de novo. Se não houver resposta por mais uma semana, ela vai para Volta mais tarde, e deixa de ser contada no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem nada em aberto pode receber uma tarefa com uma próxima etapa específica, no máximo três vezes por semana. Veja [Projetos](projects.md).

Quando nada precisa da sua atenção, sua Machine fica em repouso e a lista fica vazia. Enquanto verifica, ela desperta e avisa. Se uma verificação falhar ou atrasar, a linha informa isso, com **Verificar agora** logo abaixo.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou apenas um tipo. Seu celular e computador mostram a mesma opção. Quando Trabalho ou Pessoal estiver selecionado, **Mostrar todas** volta para a lista completa. Um alerta sobre a própria Machine, como uma parte que fica reiniciando, não é Trabalho nem Pessoal e aparece apenas em Todos.

A linha no topo da lista também permite mudar direto para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o último resumo da manhã ou do fim do dia e quantas tarefas ele incluiu, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo novamente. Use **Copiar** para colá-lo onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica disponível em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, a lista mostra **Hoje até agora**: o que foi concluído hoje e o que ainda está em aberto, para Trabalho e Pessoal ou apenas para a opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite mudar o projeto ou remover a tarefa dele. Veja [Tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move a tarefa para a outra área. O que ela pode ler e enviar também muda com ela. **Desfazer**, na mensagem, move a tarefa de volta.

Quando uma tarefa precisa da outra área para continuar e todas as mensagens de origem estão nela, a tarefa é movida automaticamente e o trabalho continua. Caso contrário, ela mostra **Mover para Trabalho**, e nada muda até você tocar nessa opção. Uma tarefa criada por você sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine descobre a área certa. Até lá, ela não aparece como Trabalho nem Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de que veio. Quando precisa de outras mensagens da outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua ficam nas tarefas dessa empresa. Uma tarefa sobre a sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega por uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) relacionada ao trabalho, é Trabalho desde o início.

Uma tarefa que você moveu ou classificou por conta própria sempre fica onde você a colocou. Trabalho ou Pessoal define onde a tarefa aparece e com quem é compartilhada, nunca para onde ela responde. A resposta sempre vai para onde está a conversa, mesmo depois de uma mudança, a menos que você escolha outra opção.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho em que o e-mail chegou e nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Quando há duas ou mais tarefas aguardando, **Percorrer**, no cabeçalho de Para você, mostra uma tarefa de cada vez, na ordem da lista, com o rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar** e **Pular**.

**Feito** marca a tarefa como concluída e passa para a próxima, com Desfazer. No computador, Enter envia o que está na tela, `C` pede mudanças, `D` marca como concluída, `S` adia, `→` pula e Esc encerra. O cabeçalho informa quanto tempo as tarefas levam no seu ritmo, como "cerca de 2 min".

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. Ela mostra **Reescrevendo…** com as suas palavras, e Enter passa para a próxima enquanto o texto é reescrito. Quando o novo rascunho estiver pronto, a tarefa volta no fim da sequência, marcada como **Novo rascunho**.

Se houver uma sugestão de edição abaixo da caixa, toque nela para pedir essa mudança na hora.

Uma tarefa que faz uma pergunta também aparece nessa sequência: **Responder** permite enviar sua resposta. Tarefas que ainda estão sendo preparadas entram assim que ficam prontas. No final, a sequência informa o que foi enviado ou fechado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica o que chegou quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está esperando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, dentro de uma hora.

À noite, das 00:00 às 06:30, as verificações são pausadas. As mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, a seção Verificações informa: "Pausadas durante a noite. Recuperação às 06:30". Se você clicar, digitar ou rolar no app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação na hora.

**Verificar agora** lê todas as fontes imediatamente. Quando não há nada em aberto, toque na linha da sua Machine para ver o status e **Detalhes**, que abre Verificações em Conexões. Quando há tarefas em aberto, a opção fica no topo da lista no computador. Uma linha curta aparece ali apenas enquanto uma verificação está em andamento ou quando alguma falhou ou atrasou. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que encontrou em todas as fontes verificadas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". A linha se refere apenas àquela verificação. As tarefas que já estavam na sua lista continuam como estavam. Quando uma tarefa nova aguarda o melhor momento, como o resumo da manhã, a linha informa até quando: "1 tarefa aguardando até amanhã às 08:30".

Toque na linha para ver cada conversa por e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras, e a nova tarefa ou o motivo para não criar uma, como "Você estava em cópia, uma pessoa da equipe está respondendo" ou "A reunião já está marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação encontrou apenas um motivo pouco específico. Toque em uma conversa para ler a mensagem e o que foi dito ao redor dela.

As primeiras 10 aparecem de início. Toque abaixo delas para ver o restante. Um número depois de um nome, como (3), mostra quantas mensagens novas aquele chat tem. Uma notificação do Android sobre uma mensagem que já aparece na lista é exibida apenas uma vez. A linha fica visível por 12 horas depois da verificação.

A contagem inclui apenas os e-mails enviados para você. Suas próprias respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os e-mails da própria The Machine para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Quando uma tarefa está vinculada a uma conversa da [Caixa de entrada](inbox.md), adiá-la também adia a conversa. Marcar como concluída a última tarefa em aberto também marca a conversa como concluída. Reabrir ou cancelar o adiamento da tarefa traz a conversa de volta.

**Pedir mudanças** informa o que você quer mudar: como fazer a tarefa ou, quando um rascunho estiver pronto, o que mudar nele. Se você começar a escrever e sair sem enviar, o texto estará lá quando voltar. **Cancelar** descarta o texto.

Um rascunho preparado pode mostrar **Outra abordagem** logo abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Veja em [Fazer](do-it.md) como usar o segundo rascunho ou pedir uma edição.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, aparece com os outros botões quando há espaço para todos em uma linha. No celular, fica visível em uma tarefa pronta sem rascunho ou que faz uma pergunta. Nos outros casos, aparece no topo de **…**. A tarefa sai da lista na hora, com **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste-a com o mouse para fechá-la mais cedo. A alteração é mantida.

Resolveu em outro lugar, como respondendo no Gmail ou no Slack, ou participando de uma reunião? Durante um dia depois de **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seu e-mail ou mensagem de chat para as pessoas envolvidas ou uma reunião de que você participou com elas, nas contas da área de Trabalho ou Pessoal da tarefa. Essa informação não aparece na tarefa. Ela faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa associação.

Para concluir a tarefa de outra forma, diga como no **Chat**. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não foi possível mudar algo, como a data de vencimento, ela avisa.

Em **…**:

- **Passar…**: atribua a tarefa a uma pessoa da equipe, ao [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta com uma frequência definida](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir isso no chat, por exemplo: "Renomeie para…". O título escolhido é mantido.

**Reabrir** traz de volta uma tarefa fechada. Ela também volta automaticamente quando acontece algo novo, como uma mensagem nova da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece na lista como nova. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você precisa pagar por conta própria, em qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como por débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior mostra que você pagou, como uma confirmação do remetente, a tarefa é fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só faz sentido até um horário determinado, como uma confirmação antes de uma reunião, é fechada automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não é mais necessária". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou de um repasse para outra pessoa aparecer como pronto, sua Machine verifica os chats recentes com as pessoas envolvidas, incluindo chats em grupo, e espera o Slack terminar de lê-los. Se uma mensagem posterior mostrar que o assunto já foi resolvido, por exemplo, porque alguém foi consultado e respondeu que sim, a tarefa é fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** fica bloqueado: "Não enviado: há uma mensagem nova na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Pressione **Enviar** de novo para enviar o rascunho como está.

Quando uma mensagem mais recente muda o plano, como uma festa que mudou de lugar ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda for necessária acompanha o novo plano. Se não houver mais nada a fazer, ela vai para **Feito / descartado** como "Não precisa". O chat informa "Atualizado:" e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as ações principais: **Pedir mudanças** e **Não precisa**. Ela também avisa que nada é enviado até você pressionar **Enviar**. A dica desaparece de vez depois que você usa o botão ou pressiona ×.

No seu primeiro dia, o topo de Tarefas dá as boas-vindas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem se trata, a organização quando o assunto envolver uma (não apenas porque alguém trabalha lá), o projeto, se é Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

O nome e a organização mostram uma foto ou um logotipo quando há um no Graph. Caso contrário, mostram as iniciais. Um logotipo que não seja legível nesse tamanho, como um branco em fundo transparente ou uma marca muito larga, também aparece com as iniciais.

Às vezes, uma linha discreta informa o que ainda não se sabe, como "Último contato por e-mail há 12 dias. Nada desde então." Ela aparece quando a última conversa com a pessoa é antiga ou não teve resposta e informa os canais que não estão conectados, como o WhatsApp. Sua Machine diz o que não sabe em vez de adivinhar.

Quando a tarefa mencionar um canal que não está conectado, **Conectar**, ao lado do canal, abre essa conexão.

O título diz o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título, com a forma como foi concluída logo abaixo, como "Concluída: Sam assinou na terça-feira".

Uma linha discreta acima do rascunho identifica a mensagem de origem e mostra o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder no próprio chat, com o campo de texto, ou um e-mail que aparece como uma conversa, com **Responder** logo abaixo. O rascunho mostra o logotipo do destino, para você identificar de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho se baseia na contribuição de alguém em outro lugar, como uma sugestão de uma pessoa da equipe no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. A linha desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) mostra uma conversa completa, da mais antiga à mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa aparecem marcadas como "Esta tarefa" e abertas na visualização, em um chat ou em uma conversa por e-mail. **Mostrar mensagens anteriores**, ou rolar para cima, mostra as mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo da mensagem. **Voltar para a tarefa**, identificado por uma seta para trás no menu **⋮**, fecha a conversa e mostra a tarefa.

Em uma conversa por e-mail ou WhatsApp, use o clipe de papel, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a conversa na mesma mensagem. Use o botão Voltar do navegador para retornar à tarefa.

Em um e-mail de texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Pressione para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e role o e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem é aberta da mesma forma pela pesquisa, pelo Graph, pelas respostas do Ask ou pela última verificação. Ela aparece marcada como "Esta mensagem" (ou "Mensagens novas").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, abre o app Gmail, se estiver instalado.

**Detalhes** de um e-mail mostra apenas as informações que não aparecem no cabeçalho, como endereços completos em Cc, Bcc ou um endereço de resposta diferente. Se não houver informações adicionais, nada é mostrado.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes de a conversa começar. **Abrir no Slack**, ou abrir no app da mensagem, fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em um deles para mudar), sua última observação e o resultado de um agente de programação. Toque no título para abrir o chat. Uma tarefa concluída fica resumida; a mensagem de origem aparece em **Detalhes**.

Uma tarefa com "Aguardando" inclui um link para a última mensagem enviada à pessoa, que você está esperando: "E-mail para Pat · ter".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, em **+** no celular ou em `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, ela vai para onde pertence, com base em quem e no que diz respeito. A tarefa também encontra o e-mail do follow-up, mesmo que seja antigo.

Feche o formulário antes de criar a tarefa e seu texto e suas escolhas estarão lá quando você voltar. Os arquivos não são mantidos. **Descartar** na mensagem remove o que você escreveu.

- **Vence**: digite um dia ou horário, como "amanhã", "sex. que vem", "3 nov.", "14h" ou "daqui a 2 horas", inclusive no seu idioma. O ícone do calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta com uma frequência definida. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada, como um e-mail, mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que sua Machine tenha. Pesquise por texto ou remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado tira uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche a tarefa a partir de um PDF ou arquivo de texto. Uma foto aparece como imagem pequena. Toque nela para vê-la em tamanho real.
