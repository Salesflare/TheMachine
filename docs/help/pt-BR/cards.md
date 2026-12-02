---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para você aprovar. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 4471cfb0ee7f553f
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, não importa quantas mensagens ele tenha.

## Onde ficam as tarefas

A página **Tarefas** agrupa as tarefas:

- **Feito agora**: no topo, mostra uma última etapa que você confirmou, como um formulário ou problema, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e seu celular também avisa.
- **Para você**: tudo que está esperando por você, começando pelo que vence até amanhã. Cada tarefa indica **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (ela precisa primeiro da sua decisão ou resposta; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, um fato ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo de reunião ou do resumo diário, uma linha indicando que é só para ler, sem nenhuma ação (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas que não recebem novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [ficam para depois](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário em que foram concluídas, como "Feito há 5 minutos". Tarefas que parecem já ter sido concluídas são marcadas como **Parece feito**.

Depois que você envia algo, uma nota curta indica para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Uma resposta que só promete fazer o trabalho, como "Vou enviar até terça-feira", mantém a tarefa aberta: "Enviado. Mantido em aberto." **Abrir** leva você até a tarefa. A busca encontra tarefas pelo título ou pelo destinatário, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, os follow-ups de um quadro e, por fim, o restante. Em cada grupo, as tarefas mais recentes aparecem primeiro. Uma tarefa mantém o lugar enquanto sua Machine a prepara e quando é concluída. Só o status muda. Nos outros grupos abertos, as tarefas atrasadas ou que vencem até amanhã aparecem primeiro, seguidas das mais recentes. A barra lateral mantém a mesma ordem.

**Parece feito** significa que sua Machine percebeu que a tarefa foi concluída, como "PR #3451 mesclado", mas ela ainda não foi encerrada. **Reabrir** coloca a tarefa de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem indica que ela foi concluída, a tarefa é encerrada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, ela espera você tocar em **Marcar como feito**.

Uma tarefa que você já resolveu, por exemplo, respondendo no Gmail ou no Slack, também é encerrada automaticamente. Uma resposta que diz que um arquivo está anexado quando não está não encerra a tarefa.

Quando uma mensagem vem de um endereço que parece ser de alguém conhecido, mas não é, como sam@acme-corp.example em vez de sam@acmecorp.example, a tarefa deixa isso claro: "Esta pessoa não é Sam Lee." Ela mostra a pessoa pelo endereço verdadeiro, nunca pelo nome usado na mensagem. Sua Machine confirma a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou resposta, indica qual é a próxima etapa em **Aguardando:**. Ela fica recolhida em **Aguardando outras pessoas**, acima de Volta mais tarde, até uma nova mensagem fazê-la voltar. O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio prazo quando ele é mais tarde naquele dia ou na manhã seguinte quando o prazo já passou. Ela informa de quem ainda está esperando uma resposta.

Quando a tarefa depende de um resultado entregue por outra pessoa, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem indicar que o resultado chegou. Então, é encerrada automaticamente com o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, a tarefa volta com a opção **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, diga isso no chat.

Antes de encerrar a tarefa, sua Machine confere o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa quando tudo confere e informa o que verificou. Se algo estiver diferente, se a pessoa não tiver esperado sua aprovação ou se a sua parte de uma troca ainda estiver em aberto, a tarefa volta e explica o motivo.

Quando o resultado aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai mencionar você, sua Machine lê essa página na hora de cobrar a pessoa. Se a página mostrar o resultado e não mostrava isso quando a tarefa começou a aguardar, sua Machine faz a mesma verificação antes de encerrar. Ela só lê a página, como qualquer visitante, e nunca envia nada.

Se a página não mostrar o resultado e o prazo ainda não tiver chegado, sua Machine lê a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas recentes apareçam primeiro depois de alguns dias fora. Não há novidades quando a tarefa não recebe uma mensagem nova nem tem nenhuma ação sua, como uma mensagem no chat, uma edição ou um adiamento. Só olhar a tarefa não conta.

Tarefas urgentes, que vencem em breve ou com um envio em andamento continuam em Para você. **Descartar tudo** marca todas as tarefas de Mais antigos como desnecessárias após uma confirmação, assim como **Não precisa** faz uma por vez, com a opção **Desfazer**. Se surgir uma novidade em uma tarefa, ela volta para Para você.

Uma tarefa que ninguém tocou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa e ela nunca mais pergunta. Se não houver resposta por mais uma semana, a tarefa fica recolhida em Volta mais tarde, e deixa de ser contada no ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem nenhuma tarefa em aberto pode receber uma tarefa com uma próxima etapa específica, no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e deixa a lista vazia. Enquanto faz uma verificação, ela desperta e avisa. Se uma verificação falhou ou está atrasada, a linha informa isso e mostra **Verificar agora**.

**Todos**, **Trabalho** e **Pessoal**, no topo da barra lateral, mostram todas as tarefas ou só um tipo. Seu celular e computador mostram a mesma opção. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta para todas as tarefas. Um alerta sobre a sua Machine, como uma peça que fica reiniciando, não é de Trabalho nem Pessoal. Ele aparece somente em Todos.

A linha no topo da lista também permite mudar direto para outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do resumo mais recente da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 feitas, 3 em aberto. Toque nela para ler o resumo novamente e usar **Copiar** para colar onde quiser. Depois que você abre o resumo ou toca no **×**, ele fica disponível em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, a linha mostra **Hoje até agora**: o que foi concluído hoje e o que continua em aberto, para Trabalho e Pessoal ou só para a opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite mudar o projeto ou removê-lo. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para a sua outra área. O que ela pode ler e de onde pode enviar também muda. **Desfazer**, na nota, move a tarefa de volta.

Quando uma tarefa precisa estar na sua outra área para continuar e todas as mensagens de origem estão lá, ela é movida automaticamente e o trabalho continua. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar nessa opção. Uma tarefa que você adicionou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine descobre onde ela se encaixa. Até lá, ela não aparece como Trabalho nem Pessoal e permanece privada.

Uma tarefa sempre pode ler as mensagens que deram origem a ela. Quando precisa ler outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa. Já uma tarefa sobre a sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega a uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) relacionada ao trabalho, é Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área sempre fica onde você a colocou. Trabalho ou Pessoal define onde a tarefa aparece e com quem é compartilhada, mas não para onde ela responde. A resposta sempre vai para onde está a conversa, mesmo depois de uma mudança de área, a menos que você escolha outro jeito.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho que recebeu o e-mail e nunca aparece em um Fleet de Trabalho ou no Graph da equipe.

Quando há duas ou mais tarefas aguardando, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista, com cada rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Adiar** e **Pular**. No computador, Enter envia o que está na tela, `S` adia, `→` pula e Esc interrompe. O cabeçalho informa quanto tempo elas levam no seu ritmo, como "cerca de 2 min".

No fim, ele mostra quantas tarefas foram enviadas ou encerradas e quantas ainda estão sendo preparadas.

Uma tarefa que faz uma pergunta para você não entra nessa sequência: ela precisa da sua resposta, não de um toque.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, de dia e de noite. Ela verifica o que chegou quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está aguardando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, dentro de uma hora.

À noite, da 00:00 às 06:30, as verificações são pausadas. As mensagens novas continuam sendo lidas e guardadas e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, a opção Verificações diz "Pausadas durante a noite, serão retomadas às 06:30". Se você clicar, digitar ou rolar no app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações acontecem normalmente até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação na hora.

**Verificar agora** lê todas as fontes na hora. Se não houver tarefas em aberto, toque na linha da sua Machine para ver **Detalhes**, que abre Verificações em Conexões. Se houver tarefas em aberto, a opção aparece no topo da tela no computador. Uma linha curta aparece ali somente enquanto uma verificação está em andamento, falhou ou está atrasada. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que foi encontrado em todas as fontes consultadas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". A linha se refere somente a essa verificação. As tarefas que já estavam na lista continuam como estavam. Quando uma tarefa nova precisa esperar o momento certo, como o resumo da manhã, a linha informa até quando: "1 tarefa aguardando até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras e a tarefa nova ou o motivo para não criar uma, como "Você estava em cópia, outra pessoa está respondendo" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação encontrou apenas um motivo vago. Toque em uma delas para ler a mensagem e o que foi dito em volta dela.

As 10 primeiras aparecem na lista. Toque abaixo delas para ver as restantes. Um número depois do nome, como (3), indica quantas mensagens novas há naquele chat. Uma notificação do Android sobre uma mensagem que já está na lista aparece só uma vez. A linha fica disponível por 12 horas depois da verificação.

A contagem inclui somente e-mails enviados para você. Suas respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os e-mails que sua Machine envia para você, como o resumo da manhã ou um aviso sobre uma correção, nunca são lidos nem aparecem na lista. E-mails sobre cobrança, seu período de teste ou um convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer** ou **Revisar e enviar**, com a opção **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

**Pedir mudanças** informa o que mudar: como fazer a tarefa ou, quando um rascunho já está pronto, o que mudar nele. Se você começar a digitar e deixar o texto pela metade, ele estará lá quando você voltar. **Cancelar** descarta o texto.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, ela fica junto dos outros botões quando todos cabem em uma linha. No celular, aparece na tela em uma tarefa pronta sem rascunho ou em uma que faz uma pergunta. Nos outros casos, fica no topo de **…**. A tarefa sai da lista na hora, com a opção **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste-a com o mouse para encerrá-la antes. A alteração é mantida.

Resolveu de outro jeito, como respondendo no Gmail ou no Slack, ou participando de uma reunião? Durante um dia depois de **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seu próprio e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas de que você participou, nas contas da área Trabalho ou Pessoal da tarefa. Essa informação não aparece na tarefa. Ela faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove a associação.

Para concluir a tarefa de outro jeito, explique como no **Chat** dela. A resposta informa somente o que mudou, como o adiamento e até quando. Se algo não puder ser alterado, como o prazo, ela avisa.

Em **…**:

- **Passar…**: passe a tarefa para alguém da equipe, para [Claude Code ou Codex](hand-to-agent.md) ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta seguindo uma frequência](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir isso no chat, por exemplo: "Mude o nome para…". O título escolhido por você é mantido.

**Reabrir** traz uma tarefa encerrada de volta. Ela também volta automaticamente quando algo novo acontece, como uma mensagem nova da outra pessoa, mas não quando você responde. A tarefa indica quando voltou e aparece na lista como nova. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como débito automático ou cobrança em um cartão salvo, não viram tarefas. Quando um e-mail posterior indica que a conta foi paga, como uma confirmação de recebimento do pagamento, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só é importante até um horário definido, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não precisa mais". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou repasse para alguém aparecer como pronto, sua Machine verifica as conversas recentes com as pessoas envolvidas, inclusive as conversas em grupo, e espera o Slack terminar de lê-las. Quando uma mensagem posterior indica que a tarefa já foi resolvida, como quando alguém foi chamado e aceitou, ela é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho foi criado, **Enviar** fica bloqueado: "Não enviado: há uma mensagem nova na conversa". A tarefa mostra a mensagem com **Ler** e **Refazer para esta mensagem**. Toque em **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda o plano, como uma festa transferida para outro local ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda é necessária acompanha o novo plano. Uma tarefa que não tem mais nenhuma ação a fazer vai para **Feito / descartado** como "Não precisa". No chat, ela informa "Atualizado:" e o motivo. **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**, e informa que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez quando você usa o botão correspondente ou toca em ×.

No seu primeiro dia, uma mensagem de boas-vindas aparece no topo de Tarefas e informa quem está esperando há mais tempo pela sua resposta. Essa resposta é preparada primeiro para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa a quem ela se refere, a organização quando houver uma (não só porque alguém trabalha lá), o projeto, se é de Trabalho ou Pessoal e quando chegou. Toque em um nome para abrir a página da pessoa no Graph.

Quando o Graph tem uma foto ou um logotipo, o nome e a organização mostram essa imagem. Caso contrário, mostram as iniciais. Se o logotipo não ficar legível pequeno, por exemplo, por ter letras brancas em um fundo transparente ou por ser uma marca muito larga, as iniciais também aparecem.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail; nenhuma mensagem desde então". Ela aparece quando a última conversa com a pessoa já faz tempo ou ficou sem resposta, e identifica canais que não estão conectados, como o WhatsApp. Sua Machine diz o que não sabe em vez de adivinhar.

Quando a linha indica um canal que não está conectado, toque em **Conectar** ao lado para abrir essa conexão.

O título diz o que precisa ser feito e só muda quando isso também muda. Uma tarefa concluída mantém o título e mostra abaixo como terminou, como "Feito: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta identifica a mensagem de origem com o logotipo do serviço. Toque nela para ler a conversa. O rascunho mostra o logotipo do destino, para você ver de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho considera uma contribuição de outra pessoa, como a sugestão de alguém da equipe no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Ela some quando uma atualização substitui o rascunho.

Uma conversa no chat (Slack, WhatsApp, Telegram, Intercom…) é mostrada como uma só conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app. A mensagem da tarefa vem marcada como "Esta tarefa" e é aberta na conversa. **Mostrar mensagens anteriores** adiciona mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo da mensagem.

Uma mensagem também abre desse jeito na busca, no Graph, nas respostas do Ask ou na última verificação, marcada como "Esta mensagem" (ou "Mensagens novas").

**Abrir no Gmail** abre o e-mail na conta do Gmail que o recebeu. No Android, ele abre no app Gmail, se você tiver o app.

Em um e-mail, **Detalhes** mostra apenas o que não aparece no cabeçalho, como os endereços completos de Cc, Bcc ou um endereço diferente para respostas. Se não houver mais nada para mostrar, a opção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. O link da tarefa para a própria mensagem também abre a conversa aqui, com a opção **Abrir no Slack** na parte inferior.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em um deles para alterar), sua última nota e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída fica compacta. A mensagem de origem aparece em **Detalhes**.

Uma tarefa "Aguardando" tem um link para sua última mensagem para a pessoa, aquela cuja resposta você está esperando: "E-mail para Pat · ter.".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, em **+** no celular ou com `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** nem **Pessoal**, ela vai para a área correspondente, de acordo com a pessoa e o assunto. Ela também encontra o e-mail relacionado, mesmo que seja antigo.

Se você fechar o formulário antes de adicionar a tarefa, seu texto e suas escolhas estarão lá na próxima vez. Os arquivos não ficam salvos. **Descartar** na mensagem remove o formulário.

- **Prazo**: digite um dia ou horário, como "amanhã", "sex. que vem", "3 nov.", "14h" ou "daqui a 2 horas". Você também pode usar o seu idioma. O ícone do calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta seguindo uma frequência. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa, como um e-mail, mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que sua Machine tenha. Pesquise por texto ou remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado tira uma foto. É possível adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam anexados à tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para vê-la no tamanho original.
