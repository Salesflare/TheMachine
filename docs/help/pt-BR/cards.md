---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para você aprovar. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 2a58ce1b061025be
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

## Onde ficam as tarefas

A página **Tarefas** agrupa as tarefas:

- **Feito agora**: no topo, mostra uma etapa final que você confirmou, como um formulário ou problema, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo que está esperando por você, primeiro o que vence até amanhã. Cada tarefa indica **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (ela precisa primeiro da sua decisão ou resposta; quando o trabalho não pode continuar ou ser usado sem algo que só você pode fornecer, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um briefing de reunião ou do resumo diário, uma linha dizendo que é só para ler, sem nada a fazer (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas que não recebem novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário em que foram concluídas, como “Feito há 5 minutos”. Tarefas que parecem já estar concluídas aparecem como **Parece feito**.

Depois que você envia, uma nota curta diz para onde a tarefa foi, como “Enviada. Movida para Feito.” ou “Enviada. Movida para Mais tarde até seg.”. Uma resposta que só promete fazer o trabalho, como “Vou enviar até terça-feira”, mantém a tarefa aberta: “Enviada. Mantida aberta.” **Abrir** leva você até ela. A busca encontra tarefas pelo título ou pela pessoa para quem foram enviadas, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, depois os follow-ups de um quadro e, por fim, o restante. Em cada grupo, a mais recente aparece primeiro. Uma tarefa mantém sua posição enquanto sua Machine a prepara e quando é concluída: só o indicador muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã aparece primeiro, e o restante vem da tarefa mais recente para a mais antiga. A barra lateral mantém a mesma ordem.

Com os [objetivos](dashboard.md) ativados, uma tarefa que ajuda a alcançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um sinal de que o trabalho foi concluído. Enquanto a tarefa ainda estiver aberta, **Reabrir** coloca a tarefa de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que o trabalho foi concluído, a tarefa é encerrada automaticamente depois de um dia, com **Desfazer**. Caso contrário, ela espera você tocar em **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi concluído antes da primeira notificação agendada, a tarefa é encerrada com **Desfazer**, e a notificação é cancelada.

Uma tarefa que você já resolveu, por exemplo, respondendo no Gmail ou no Slack, também é encerrada automaticamente. Uma resposta que diz que há um arquivo anexado quando não há nenhum não encerra a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example em vez de sam@acmecorp.example, a tarefa deixa isso claro: “Esta pessoa não é Sam Lee.” Ela identifica a pessoa pelo próprio endereço, nunca pelo nome que usou. Sua Machine verifica a mensagem com a pessoa do endereço que você já tem, nunca com quem a escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou resposta, indica **Aguardando:** e qual é a etapa. Ela fica em **Aguardando outras pessoas**, recolhida acima de Volta mais tarde, até uma nova mensagem trazê-la de volta. O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio dia do prazo se ele for mais tarde, ou na manhã seguinte quando o prazo já passou. Ela indica de quem ainda está esperando uma resposta.

Quando a tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra o resultado em **Concluído quando**. Enviar a sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Então, é encerrada automaticamente, com o resultado e **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, a tarefa volta com **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, diga isso no chat.

Antes de encerrar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa quando tudo corresponde, e informa o que verificou. Se algo for diferente, se a pessoa tiver ignorado sua aprovação ou se a sua parte de uma troca ainda estiver pendente, a tarefa volta e explica o motivo.

Quando a resposta da outra pessoa já está em outra tarefa, como uma resposta a uma mensagem enviada a ela, a tarefa que estava aguardando é encerrada e aponta para a outra, com **Desfazer**, para que uma resposta gere uma única tarefa.

Quando o resultado for aparecer em uma página pública da Web mencionada nas mensagens, como um artigo que vai listar você, sua Machine consulta a página na hora de cobrar a pessoa. Se o resultado estiver lá e não estivesse quando a tarefa começou a aguardar, ela também verifica a página antes de encerrar a tarefa. Sua Machine apenas lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado não estiver na página e o prazo ainda não tiver chegado, sua Machine consulta a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com “Verificado” ou “Não foi possível abrir” e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas recentes apareçam primeiro depois de alguns dias fora. Não ter novidades significa que não chegou nenhuma mensagem nova e que você não fez nada na tarefa, como enviar uma mensagem pelo chat, editar ou adiar. Apenas olhar para ela não conta.

Tarefas urgentes, que vencem em breve ou cujo envio já está a caminho continuam em Para você. **Descartar tudo** marca como não necessárias todas as tarefas em Mais antigos após uma confirmação, assim como **Não precisa** faz com uma tarefa por vez, com **Desfazer**. Quando uma tarefa recebe uma novidade, ela volta para Para você.

Uma tarefa que ninguém tocou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com **Desfazer**. **Manter** mantém a tarefa, e ela nunca mais pergunta. Se não houver resposta por mais uma semana, a tarefa é recolhida em Volta mais tarde, e deixa de ser contada no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem tarefas abertas pode ganhar uma tarefa com uma próxima etapa específica, até três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e a lista fica vazia. Enquanto verifica, ela desperta e avisa. Se uma verificação falhar ou atrasar, a linha informa isso e mostra **Verificar agora**.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou só um tipo. Seu celular e computador mostram a mesma seleção. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta a mostrar tudo. Um alerta sobre a própria Machine, como uma peça que continua reiniciando, não é de Trabalho nem Pessoal e só aparece em Todos.

A linha no topo da lista também permite alternar direto para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do seu último resumo da manhã ou do fim do dia e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo novamente, com **Copiar** para colá-lo onde quiser. Depois que você abre o resumo ou toca no **×**, ele aparece em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, a linha mostra **Hoje até agora**: o que foi concluído hoje e o que continua em aberto, em Trabalho e Pessoal, ou apenas na opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto** em **Detalhes** permite mudar o projeto ou removê-lo. Veja [tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área** em **Detalhes** move uma tarefa para a outra área. O que ela pode ler e de onde pode enviar mensagens também muda. **Desfazer** na nota move a tarefa de volta.

Quando uma tarefa precisa estar na outra área para continuar e todas as mensagens de que ela veio estão nessa área, ela é movida para lá automaticamente e continua. Caso contrário, aparece **Mover para Trabalho**, e nada é movido até você tocar na opção. Uma tarefa que você criou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine identifica a área certa. Até lá, ela não aparece como Trabalho nem Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de que veio. Quando precisa de outras mensagens da outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de entrada de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa. Uma tarefa sobre a sua vida pessoal, como uma mensagem da família enviada ao seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega a uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) relacionada ao trabalho, é Trabalho desde o início.

Uma tarefa que você moveu ou definiu por conta própria sempre fica onde você a colocou. Trabalho ou Pessoal define onde a tarefa aparece e com quem é compartilhada, nunca para onde ela responde: a resposta sempre vai para onde está a conversa, mesmo depois de uma mudança, a menos que você escolha outro meio.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho em que o e-mail chegou e nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Quando há duas ou mais tarefas aguardando, **Percorrer** no cabeçalho de Para você percorre uma por vez, na ordem da lista, com cada rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar** e **Pular**.

Feito marca a tarefa como concluída e avança para a próxima, com Desfazer. No computador, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como concluída, `S` adia, `→` pula e Esc encerra. O cabeçalho informa quanto tempo as tarefas levam no seu ritmo, como “cerca de 2 min”.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. Ela passa a mostrar **Reescrevendo…** com as suas palavras, e Enter avança enquanto o texto é reescrito. Quando o novo rascunho fica pronto, a tarefa volta no fim da sessão, marcada como **Novo rascunho**.

Uma tarefa que faz uma pergunta também entra na sessão: **Responder** permite enviar sua resposta. Tarefas que ainda estão sendo preparadas entram assim que ficam prontas. No fim, a sessão contabiliza o que foi enviado ou encerrado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, de dia e de noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Sua Machine verifica o que chegou quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está aguardando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, dentro de uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas: as mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, a mensagem das verificações diz “Pausadas durante a noite, serão atualizadas às 06:30”. Clique, digite ou role a tela no app, escreva no chat ou toque em uma tarefa durante a noite para que as verificações voltem ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre faz uma verificação na hora.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas abertas, toque na linha da sua Machine para vê-la, junto com **Detalhes**, que abre Verificações em Conexões. Se houver tarefas abertas, a opção fica no topo da lista no computador. Uma linha curta aparece ali apenas enquanto uma verificação está em andamento, falhou ou atrasou. Você também pode pedir isso no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das suas tarefas informa o que encontrou em todas as fontes consultadas, como “13 mensagens verificadas às 16:11 · nenhuma tarefa nova” ou “· 2 tarefas novas”. Ela informa apenas o resultado dessa verificação: as tarefas que já estavam na sua lista continuam como estão. Quando uma tarefa nova espera por um momento melhor, como o resumo da manhã, a linha informa até quando: “1 tarefa aguardando até amanhã às 08:30”.

Toque na linha para ver cada conversa por e-mail, chat e notificação, com o ícone do serviço de origem: quem escreveu, o assunto ou as primeiras palavras, e a nova tarefa ou o motivo de não precisar fazer nada, como “Você estava em cópia, uma pessoa da equipe está respondendo” ou “Reunião já marcada para quinta-feira”. Uma conversa não mostra um motivo quando a verificação só encontrou um motivo vago. Toque em uma conversa para ler a mensagem e o que foi dito em volta dela.

As 10 primeiras aparecem na lista. Toque abaixo delas para ver o restante. O número depois de um nome, como (3), indica quantas mensagens novas há naquele chat. Uma notificação do Android sobre uma mensagem que já aparece na lista só é mostrada uma vez. A linha fica visível por 12 horas depois da verificação.

A contagem inclui apenas e-mails enviados para você. Suas próprias respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os e-mails que sua Machine envia para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Quando uma tarefa está vinculada a uma conversa da [Caixa de entrada](inbox.md), adiá-la também adia a conversa. Marcar como concluída a última tarefa aberta também marca a conversa como concluída. Reabrir ou retomar a tarefa traz a conversa de volta.

**Pedir mudanças** permite dizer o que mudar: como fazer a tarefa ou, quando um rascunho estiver pronto, o que mudar nele. Se você começar a escrever e deixar pela metade, o texto continua lá quando você voltar. **Cancelar** descarta o texto.

**Marcar como feito** significa que a tarefa foi resolvida. No computador, a opção fica junto dos outros botões quando cabe em uma linha. No celular, fica visível em uma tarefa pronta sem rascunho ou que faz uma pergunta. Nos outros casos, fica no topo do menu **…**. A tarefa sai da lista imediatamente, com **Desfazer** na mensagem. Dispense a mensagem com um gesto ou arraste-a para fora com o mouse para fechá-la mais rápido. A mudança é mantida.

Você resolveu de outra forma, como respondendo no Gmail ou no Slack ou participando de uma reunião? Por um dia depois de **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seu e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas de que você participou, nas contas de Trabalho ou Pessoal da tarefa. Essa informação não aparece na tarefa. Ela faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove a associação.

Para concluir a tarefa de outra forma, diga como no **Chat**. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não foi possível mudar algo, como a data de vencimento, ela avisa.

Em **…**:

- **Passar…**: passe a tarefa para uma pessoa da equipe, para o [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta periodicamente](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome** em **Detalhes** para renomear a tarefa. Você também pode pedir no chat, por exemplo: “Renomeie para …”. O título escolhido é mantido.

**Reabrir** traz de volta uma tarefa encerrada. Ela também volta automaticamente quando algo novo acontece, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece na lista como nova. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar por conta própria, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento indicados na conta. Contas pagas automaticamente, como débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior mostra que ela foi paga, como uma confirmação de recebimento do pagamento, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só era importante até um horário definido, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** como “Não precisa mais”. **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou repasse para outra pessoa aparecer como pronto, sua Machine verifica as conversas recentes com as pessoas envolvidas, inclusive chats em grupo, e espera o Slack terminar de lê-las. Quando uma mensagem posterior mostra que o assunto já foi resolvido, como alguém ter recebido um pedido e respondido que sim, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** pausa o envio: “Não enviado: há uma nova mensagem na conversa”. A tarefa mostra a mensagem com **Ler** e **Refazer para esta mensagem**. Pressione **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente mudar os planos, como uma festa transferida para outro local ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda for necessária acompanha os novos planos. Uma tarefa sem nada mais a fazer vai para **Feito / descartado** como “Não precisa”, o chat informa “Atualizado:” e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as ações principais: **Pedir mudanças** e **Não precisa**, e informa que nada é enviado até você pressionar **Enviar**. A dica desaparece de vez quando você usa o botão ou pressiona ×.

No seu primeiro dia, uma mensagem de boas-vindas aparece no topo de Tarefas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é redigida primeiro para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem se trata, a organização quando for relevante (não apenas porque alguém trabalha nela), o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página dessa pessoa no Graph.

Um nome e uma organização mostram a foto ou o logotipo, se houver um no Graph. Caso contrário, mostram as iniciais. Se um logotipo não ficar legível em tamanho pequeno, como um logo branco em fundo transparente ou uma marca composta por uma palavra larga, ele também mostra a inicial.

Às vezes, uma linha discreta informa o que não se sabe, como “Último contato há 12 dias por e-mail; nada desde então”. Ela aparece quando a última conversa com a pessoa é antiga ou não teve resposta, e indica os canais que não estão conectados, como o WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, **Conectar** ao lado dele abre essa conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título, com a forma como terminou logo abaixo, como “Concluída: Sam assinou na terça-feira”.

Acima do rascunho, uma linha discreta identifica a mensagem de origem com o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder no próprio chat, com o campo de texto, ou um e-mail como conversa com **Responder** abaixo. O rascunho mostra o logotipo do destino para você saber de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho se baseia na contribuição de alguém em outro lugar, como uma sugestão de uma pessoa da equipe no Slack, uma linha informa isso, como “Com base na mensagem de Sam em #ops”. Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens da tarefa aparecem como “Esta tarefa” e são abertas em um modo de visualização, em um chat e em uma conversa por e-mail. **Mostrar mensagens anteriores** ou rolar para cima adiciona mensagens mais antigas. Um e-mail mostra o restante da conversa recolhido acima e abaixo dele. **Voltar para a tarefa**, com uma seta para voltar no menu **⋮**, fecha a conversa e mostra a tarefa.

Em uma conversa por e-mail ou WhatsApp, use o clipe de papel, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na sua Caixa de entrada, **Abrir na Caixa de entrada** no menu **⋮** abre a conversa na mesma mensagem. Use o botão Voltar do navegador para retornar à tarefa.

Em um e-mail em texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Pressione para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e percorra um e-mail mesmo enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos de conversas longos, nomes de remetentes e tabelas largas.

Uma mensagem é aberta da mesma forma na busca, no Graph, nas respostas do Ask ou na última verificação, marcada como “Esta mensagem” (ou “Mensagens novas”).

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, o e-mail abre no app Gmail, se você tiver o app.

**Detalhes** de um e-mail mostram apenas o que não aparece no cabeçalho, como endereços completos em Cc, Bcc ou um endereço diferente para respostas. Se não houver nada a acrescentar, essa opção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou o próprio app da mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em um deles para mudar), sua última nota e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída fica resumida; a mensagem de origem aparece em **Detalhes**.

Uma tarefa “Aguardando” inclui um link para sua última mensagem à pessoa, aquela cuja resposta você está esperando: “E-mail para Pat · ter”.

## Criar uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, ela vai para a área certa com base em quem e no que se refere. Ela também encontra o e-mail ao qual a tarefa dá continuidade, mesmo que seja antigo.

Se você fechar a tarefa antes de adicioná-la, o texto e as opções escolhidas estarão lá da próxima vez. Os arquivos não são mantidos. **Descartar** na mensagem remove o conteúdo.

- **Prazo**: digite um dia ou horário, como “amanhã”, “sexta que vem”, “3 nov”, “14h” ou “daqui a 2 horas”, também no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta periodicamente. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa, como um e-mail, mensagem no Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que sua Machine tenha. Pesquise por texto ou remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado tira uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: The Machine preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para vê-la em tamanho real.
