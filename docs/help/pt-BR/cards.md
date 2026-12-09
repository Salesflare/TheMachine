---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para você aprovar. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 6c862ce72a8fddad
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

## Onde ficam as tarefas

A página **Tarefas** agrupa tudo:

- **Feito agora**: no topo, mostra uma última etapa que você confirmou, como um formulário ou uma solicitação, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e você também recebe uma notificação no celular.
- **Para você**: tudo que está esperando por você, começando pelo que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (ela precisa primeiro da sua decisão ou resposta; se o trabalho não puder continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de uma reunião ou do resumo diário, uma linha indicando que é só para ler, sem nada a fazer (**Feito** limpa a tarefa).
- **Mais antigos**: tarefas recolhidas, sem novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [serão enviadas mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, começando pelas mais recentes, com o horário em que foram concluídas, como "Concluída há 5 minutos". As tarefas que parecem já estar concluídas aparecem marcadas como **Parece feito**.

Depois que você envia algo, uma nota curta informa para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Uma resposta que apenas promete fazer o trabalho, como "Vou enviar até terça-feira", mantém a tarefa aberta: "Enviado. Mantido em aberto." **Abrir** leva você até ela. A pesquisa encontra tarefas pelo título ou pelo destinatário, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, os follow-ups de um quadro e, por último, o restante. Dentro de cada grupo, as tarefas aparecem da mais recente para a mais antiga. A tarefa mantém o lugar enquanto sua Machine a prepara e quando é concluída: só o indicador muda. Nos outros grupos abertos, as tarefas atrasadas ou que vencem até amanhã aparecem primeiro, e o restante, da mais recente para a mais antiga. A barra lateral mantém a mesma ordem.

**Parece feito** significa que sua Machine percebeu que a tarefa foi concluída, como "PR #3451 mesclado", mas ela ainda não foi encerrada. **Reabrir** coloca a tarefa de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando a indicação aparece em uma mensagem, a tarefa é encerrada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, ela espera você tocar em **Marcar como feito**.

Uma tarefa que você já resolveu por conta própria, como respondendo pelo Gmail ou Slack, também é encerrada automaticamente. Uma resposta dizendo que um arquivo está anexado, quando não está, não encerra a tarefa.

Quando uma mensagem vem de um endereço que parece ser de alguém que você conhece, como sam@acme-corp.example no lugar de sam@acmecorp.example, a tarefa informa claramente: "Esta pessoa não é Sam Lee." A pessoa aparece com o próprio endereço, nunca com o nome que usou. Sua Machine verifica a mensagem com a pessoa que tem o endereço que você já conhece, nunca com quem escreveu.

Uma tarefa que ainda está esperando outra pessoa, como uma revisão ou uma resposta, indica **Aguardando:** e a etapa. Ela fica em **Aguardando outras pessoas**, recolhida acima de Volta mais tarde, até uma nova mensagem trazê-la de volta. O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio prazo se ele for mais tarde no mesmo dia, ou na manhã seguinte se o prazo já tiver passado. Ela informa quem ainda precisa responder.

Quando uma tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Então, é encerrada automaticamente com o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, a tarefa volta com a opção **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, explique no chat.

Antes de encerrar a tarefa, sua Machine confere o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa se tudo corresponder e informa o que verificou. Se houver alguma diferença, se a pessoa tiver deixado de pedir sua aprovação ou se a sua parte de uma troca ainda estiver em aberto, a tarefa volta e explica o motivo.

Se a resposta da outra pessoa já estiver em outra tarefa, como uma resposta a ela, a tarefa que estava esperando é encerrada e aponta para a outra, com a opção **Desfazer**. Assim, uma resposta gera uma única tarefa.

Quando o resultado aparecer em uma página pública da Web mencionada nas mensagens, como um artigo que vai listar você, sua Machine lê a página na hora de cobrar a pessoa. Se a página mostrar o resultado, mas não mostrava quando a tarefa começou a aguardar, sua Machine verifica o resultado da mesma forma antes de encerrar a tarefa. Ela só lê a página, como qualquer visitante faria, e nunca envia nada.

Se a página não mostrar o resultado e o prazo ainda não tiver chegado, sua Machine lê a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas recentes apareçam primeiro depois de alguns dias fora. Não há novidades quando não chega nenhuma mensagem nova sobre a tarefa e você não faz nada nela, como enviar uma mensagem no chat, editar ou adiar. Apenas abrir a tarefa não conta.

Tarefas urgentes, que vencem em breve ou que têm um envio em andamento continuam em Para você. **Descartar tudo** marca todas as tarefas de Mais antigos como desnecessárias após uma confirmação. A opção **Não precisa** faz isso uma tarefa de cada vez, com a opção **Desfazer**. Se algo novo acontecer, a tarefa volta para Para você.

Uma tarefa sem nenhuma atividade por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa, que não voltará a perguntar. Se não houver resposta por mais uma semana, ela será recolhida em Volta mais tarde, e deixará de contar no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem nada em aberto pode gerar uma tarefa com uma próxima etapa específica, no máximo três vezes por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e a lista fica vazia. Enquanto verifica as mensagens, ela desperta e avisa. Se uma verificação falhar ou estiver atrasada, a linha informa isso e mostra **Verificar agora**.

As opções **Todos**, **Trabalho** e **Pessoal**, no topo da barra lateral, mostram todas as tarefas ou apenas um tipo. Seu celular e computador mostram a mesma opção. Quando Trabalho ou Pessoal estiver selecionado, **Mostrar todas** volta a mostrar tudo. Um alerta sobre a própria Machine, como uma peça que fica reiniciando, não é de Trabalho nem Pessoal e aparece apenas em Todos.

A linha no topo da lista também leva direto à outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o resumo mais recente da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 em aberto. Toque nela para ler o resumo novamente. Use **Copiar** para colá-lo onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele aparece em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, a linha mostra **Hoje até agora**: o que foi concluído hoje e o que ainda está em aberto, em Trabalho e Pessoal ou apenas na opção selecionada.

Uma tarefa de um projeto mostra o nome dele abaixo do título. Toque no nome para abrir o projeto. **Projeto**, em **Detalhes**, permite mudar o projeto ou removê-lo da tarefa. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para a outra área. O que ela pode ler e enviar também muda com ela. **Desfazer**, na nota, move a tarefa de volta.

Quando uma tarefa precisa da outra área para continuar, e todas as mensagens de origem estão lá, ela é movida para essa área automaticamente e prossegue. Caso contrário, aparece a opção **Mover para Trabalho**, e nada muda até você tocar nela. Uma tarefa que você adicionou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine descobre a área correta. Até lá, ela não aparece como Trabalho nem Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de que veio. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas daquela empresa. Já uma tarefa sobre a sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega a uma conta pessoal, como uma mensagem de cliente no WhatsApp, um pedido na sua caixa de e-mail pessoal ou uma [promessa](promises.md) sobre trabalho, é de Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área fica sempre onde você a deixou. Trabalho ou Pessoal define onde a tarefa aparece e com quem é compartilhada, mas não para onde ela envia respostas: elas sempre vão para onde está a conversa, mesmo depois de uma mudança de área, a menos que você escolha outro destino.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho em que o e-mail chegou e nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Quando houver duas ou mais tarefas aguardando, **Percorrer**, no cabeçalho de Para você, mostra uma de cada vez, na ordem da lista. Cada tarefa aparece com o rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Adiar** e **Pular**. No computador, Enter envia o que está na tela, `S` adia, `→` pula e Esc encerra. O cabeçalho informa quanto tempo leva no seu ritmo, como "cerca de 2 min".

Ao terminar, a lista mostra quantas tarefas foram enviadas ou encerradas e quantas ainda estão sendo preparadas.

Uma tarefa que faz uma pergunta fica de fora das duas opções: ela precisa da sua resposta, não de um toque.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Novas mensagens do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica as mensagens recebidas quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está aguardando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, dentro de uma hora.

À noite, das 00:00 às 06:30, as verificações são pausadas: as mensagens novas continuam sendo lidas e guardadas, mas são verificadas juntas às 06:30. Assim, suas tarefas ficam prontas antes do resumo da manhã. Em Conexões, a opção Verificações mostra "Pausadas durante a noite. Recuperação às 06:30". Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa à noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre verifica as mensagens imediatamente.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas em aberto, toque na linha da sua Machine para ver **Detalhes**, que abre Verificações em Conexões. Se houver tarefas em aberto, a opção fica no topo da lista no computador. Uma linha curta aparece ali apenas enquanto uma verificação está em andamento ou quando ela falhou ou está atrasada. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que foi encontrado em todas as fontes verificadas, como "Verificadas 13 mensagens às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". A linha se refere apenas àquela verificação: as tarefas que já estavam na lista continuam como estão. Quando uma tarefa nova fica aguardando o momento certo, como o resumo da manhã, a linha informa até quando: "1 tarefa adiada até amanhã às 08:30".

Toque na linha para ver cada conversa por e-mail, chat ou notificação, com o ícone da fonte. Você verá quem escreveu, o assunto ou as primeiras palavras da mensagem e a tarefa nova ou o motivo de ela não exigir ação, como "Você estava em cópia. Uma pessoa da equipe está respondendo" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação encontrou apenas uma explicação vaga. Toque em uma conversa para ler a mensagem e o que foi dito ao redor dela.

As 10 primeiras aparecem de início. Toque abaixo delas para ver o restante. Um número após um nome, como (3), indica quantas mensagens novas há naquele chat. Uma notificação do Android sobre uma mensagem que já está na lista aparece apenas uma vez. A linha fica visível por 12 horas após a verificação.

A contagem inclui apenas os e-mails enviados para você. Suas respostas são lidas para entender o contexto e as promessas, mas não contam como e-mails novos. Os e-mails que sua Machine envia para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem aparecem na lista. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, e a opção **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

**Pedir mudanças** informa o que você quer mudar: como fazer a tarefa ou, depois que um rascunho estiver pronto, o que mudar nele. Se você começar a escrever e sair antes de terminar, o texto estará lá quando voltar. **Cancelar** apaga o texto.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, aparece junto dos outros botões quando há espaço para eles em uma única linha. No celular, aparece à vista em uma tarefa pronta sem rascunho ou que faz uma pergunta. Caso contrário, fica no topo do menu **…**. A tarefa sai da lista imediatamente, e a mensagem mostra a opção **Desfazer**. Deslize a mensagem para o lado ou arraste-a com o mouse para encerrá-la antes. A alteração é mantida.

Resolveu por outro meio, como respondendo pelo Gmail ou Slack ou participando de uma reunião? Por um dia depois de **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seu e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas de que você participou, nas contas da área Trabalho ou Pessoal da tarefa. Essa informação não aparece na tarefa e faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa associação.

Para concluir a tarefa de outro jeito, diga como no **Chat** dela. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não for possível mudar algo, como o prazo, ela avisa.

No menu **…**:

- **Passar…**: passe a tarefa para alguém da equipe, para [Claude Code ou Codex](hand-to-agent.md) ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta periodicamente](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir no chat, por exemplo: "Mude o nome para…". O título que você escolher será mantido.

**Reabrir** traz uma tarefa encerrada de volta. Ela também volta automaticamente quando acontece algo novo, como uma nova mensagem da outra pessoa, mas não quando você mesmo responde. A tarefa mostra quando voltou e aparece como nova na lista. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você precisa pagar, de qualquer país, vira uma tarefa com o valor, o vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior indicar que a conta foi paga, como uma confirmação do remetente, a tarefa será encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só é necessária até determinado horário, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não é mais necessário". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou de uma tarefa passada para outra pessoa aparecer como pronta, sua Machine verifica as conversas recentes que você teve com as pessoas envolvidas, inclusive chats em grupo, e espera o Slack ler essas mensagens. Se uma mensagem posterior mostrar que a tarefa já foi resolvida, como quando alguém foi consultado e disse que sim, ela é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** fica bloqueado: "Não enviado: há uma mensagem nova na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Toque em **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa transferida para outro local ou uma reserva cancelada, a The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda é necessária acompanha os novos planos. Se não houver mais nada a fazer, ela vai para **Feito / descartado** como "Não precisa". O chat informa "Atualizado:" e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas suas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**. Ela também informa que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez quando você usa o botão indicado ou toca em ×.

No primeiro dia, o topo de Tarefas dá as boas-vindas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem ou do que se trata, a organização quando for relevante (não apenas porque alguém trabalha nela), o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

Se houver uma foto ou logotipo no Graph, o nome e a organização aparecem com essa imagem. Caso contrário, aparecem as iniciais. Se um logotipo não ficar legível nesse tamanho, como um logotipo branco em fundo transparente ou uma marca escrita muito larga, ele também aparece com as iniciais.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail. Nenhuma novidade desde então." Ela aparece quando a última conversa com a pessoa é antiga ou não teve resposta, e identifica canais que não estão conectados, como WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a linha identifica um canal que não está conectado, a opção Conectar ao lado dele abre essa conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título e mostra abaixo como foi encerrada, como "Concluída: Sam assinou na terça-feira".

Uma linha discreta acima do rascunho identifica a mensagem de origem e mostra o logotipo do serviço. Toque nela para ler a conversa. O rascunho mostra o logotipo do destino, para você saber de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho se baseia na opinião de alguém em outro lugar, como uma sugestão de uma pessoa da equipe no Slack, uma linha informa isso, como "Com base em Sam em #ops". Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma única conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas seguintes. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app. A mensagem da tarefa vem marcada como "Esta tarefa" e abre em destaque. **Mostrar mensagens anteriores** adiciona mensagens mais antigas. Um e-mail mostra o restante da conversa recolhido acima e abaixo dele.

Uma mensagem também abre da mesma forma na pesquisa, no Graph, nas respostas do Ask ou na última verificação, marcada como "Esta mensagem" (ou "Mensagens novas").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que chegou. No Android, ele abre no app Gmail, se você tiver o app.

Em **Detalhes**, um e-mail mostra apenas informações que não estão no cabeçalho, como os endereços completos em Cc, Bcc ou um endereço diferente para respostas. Se não houver nada a acrescentar, essa seção não aparece.

Uma resposta em uma conversa do Slack também mostra as mensagens anteriores ao início da conversa. O link de uma tarefa para a mensagem de origem também a abre aqui, com a opção **Abrir no Slack** no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em um deles para mudar), sua última nota e o resultado de um agente de programação. Toque no título para abrir o chat. Uma tarefa concluída aparece de forma compacta. A mensagem de origem fica em **Detalhes**.

Uma tarefa com o status "Aguardando" tem um link para sua última mensagem para a pessoa, aquela cuja resposta você espera: "E-mail para Pat · ter".

## Criar uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer assunto. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, ela vai para a área certa, de acordo com as pessoas e o assunto. Ela também encontra o e-mail relacionado, mesmo que seja antigo.

Se você fechar a tarefa antes de adicioná-la, o texto e as opções escolhidas estarão lá na próxima vez. Os arquivos não serão mantidos. **Descartar** na mensagem apaga tudo.

- **Prazo**: digite um dia ou horário, como "amanhã", "próxima sex", "3 nov", "14h" ou "daqui a 2 horas". Você também pode escrever no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta periodicamente. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: associe até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada, que pode ser um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou de qualquer outro serviço disponível na The Machine. Pesquise pelo texto ou pelo remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, toque na câmera ao lado para tirar uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam com a tarefa e sua Machine os lê enquanto trabalha nela. Só os arquivos já bastam: sua Machine preenche a tarefa usando um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para vê-la em tamanho grande.
