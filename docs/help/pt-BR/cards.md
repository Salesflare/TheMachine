---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para sua aprovação. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: bdd24291e4f8b73e
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

## Onde ficam as tarefas

A página **Tarefas** agrupa tudo:

- **Feito agora**: no topo, fica por até um dia uma última etapa que você confirmou, como o envio de um formulário ou a resolução de um problema enquanto você estava fora. Toque em **Entendi** para dispensar. Seu celular também recebe uma notificação.
- **Para você**: tudo que está esperando por você, começando pelo que vence até amanhã. Cada tarefa indica **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a ação), **Precisa de você** (ela precisa primeiro da sua decisão ou resposta; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nisso) ou, no caso de um resumo para uma reunião ou do resumo diário, uma linha informa que é só para ler, sem nenhuma ação a fazer (**Feito** dispensa a tarefa).
- **Mais antigos**: tarefas recolhidas, sem novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, começando pelas mais recentes, com o horário de conclusão, como "Feito há 5 minutos". Tarefas que parecem concluídas são marcadas como **Parece feito**.

Depois que você envia algo, uma nota curta informa para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Uma resposta que só promete fazer algo, como "Vou enviar até terça-feira", mantém a tarefa aberta: "Enviado. Mantido em aberto." **Abrir** leva você até a tarefa. A pesquisa encontra tarefas pelo título ou pelo destinatário, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, em seguida os follow-ups de um quadro e, por fim, o restante. Dentro de cada grupo, as tarefas mais recentes aparecem primeiro. A tarefa mantém o lugar enquanto sua Machine a prepara e quando é concluída. Só o marcador muda. Nos outros grupos abertos, as tarefas atrasadas ou com vencimento até amanhã aparecem primeiro, e as demais, da mais recente para a mais antiga. A barra lateral mantém a mesma ordem.

**Parece feito** significa que sua Machine percebeu que a tarefa foi concluída, como "PR #3451 mesclado", mas ela ainda não foi encerrada. **Reabrir** coloca a tarefa de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando essa indicação aparece em uma mensagem, a tarefa é encerrada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, ela espera você tocar em **Marcar como feito**.

Uma tarefa que você já resolveu por conta própria, como ao responder pelo Gmail ou Slack, também é encerrada automaticamente. Uma resposta que diz que há um arquivo anexado quando não há nenhum não encerra a tarefa.

Quando uma mensagem vem de um endereço que parece ser de alguém que você conhece, mas não é, como sam@acme-corp.example em vez de sam@acmecorp.example, a tarefa informa isso claramente: "Esta pessoa não é Sam Lee." A mensagem mostra o endereço real da pessoa, nunca o nome usado por quem a enviou. Sua Machine confirma se a mensagem é legítima com a pessoa do endereço que você já conhece, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou resposta, indica **Aguardando:** e a etapa pendente. Ela fica recolhida em **Aguardando outras pessoas**, acima de Volta mais tarde, até que uma nova mensagem a traga de volta. O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio prazo se ele for mais tarde naquele dia, ou na manhã seguinte se o prazo já tiver passado. Ela informa de quem ainda está aguardando uma resposta.

Quando uma tarefa depende de um resultado que outra pessoa precisa entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não encerra a tarefa. Ela fica em **Aguardando outras pessoas** até que uma mensagem indique que o resultado chegou. Então, é encerrada automaticamente com o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, a tarefa volta com a opção **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, diga isso no chat.

Antes de encerrar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa se tudo estiver de acordo e informa o que verificou. Se algo for diferente, se a outra pessoa não esperar sua aprovação ou se a sua parte de uma troca ainda estiver pendente, a tarefa volta e explica o motivo.

Se a resposta da outra pessoa já estiver em outra tarefa, como uma resposta a uma mensagem sua, a tarefa que estava aguardando é encerrada e aponta para a outra, com a opção **Desfazer**. Assim, uma resposta gera apenas uma tarefa.

Quando o resultado for aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai listar você, sua Machine consulta essa página na hora de cobrar a pessoa. Se a página mostrar o resultado, e não mostrava quando a tarefa começou a aguardar, sua Machine faz a mesma verificação antes de encerrar a tarefa. Ela só lê a página, como qualquer visitante, e nunca envia nada.

Se a página não mostrar o resultado e o prazo ainda não tiver chegado, sua Machine consulta a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com a indicação "Verificado" ou "Não foi possível abrir" e o link para a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas recentes apareçam primeiro quando você voltar depois de alguns dias. Não há novidades quando não chega nenhuma mensagem nova e você não faz nada na tarefa, como enviar uma mensagem pelo chat, editar ou adiar. Só abrir a tarefa não conta.

Tarefas urgentes, com vencimento próximo ou com um envio em andamento continuam em Para você. **Descartar tudo** marca como não necessárias, depois de uma confirmação, todas as tarefas em Mais antigos. É o mesmo que marcar cada uma como **Não precisa**, mas de uma só vez, com a opção **Desfazer**. Se uma tarefa receber novidades, ela volta para Para você.

Uma tarefa sem atividade por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa, e ela não pergunta de novo. Se não houver resposta por mais uma semana, a tarefa é recolhida em Volta mais tarde, e deixa de entrar na contagem do ícone do app e do resumo da manhã. Abrir a tarefa, enviar uma mensagem pelo chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem tarefas abertas pode gerar uma tarefa com uma próxima etapa específica. Isso pode acontecer até três vezes por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e a lista fica vazia. Enquanto verifica suas fontes, ela volta e avisa. Se uma verificação falhar ou atrasar, uma linha informa isso e mostra a opção **Verificar agora**.

As opções **Todos**, **Trabalho** e **Pessoal**, no topo da barra lateral, mostram todas as tarefas ou apenas um tipo. Seu celular e computador mantêm a mesma seleção. Com Trabalho ou Pessoal selecionado, **Mostrar todas** volta para a lista completa. Um alerta sobre a própria Machine, como uma parte que fica reiniciando, não é de Trabalho nem Pessoal e aparece somente em Todos.

A linha no topo da lista também permite mudar direto para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do seu último resumo da manhã ou do fim do dia e o que ele contou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo novamente e use **Copiar** para colá-lo onde quiser. Quando você abre o resumo ou toca no **×**, ele fica disponível em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que ainda está em aberto, em Trabalho e Pessoal ou apenas na categoria selecionada.

Uma tarefa de um projeto mostra o nome dele abaixo do título. Toque no nome para abrir o projeto. **Projeto**, em **Detalhes**, permite mudar o projeto ou removê-lo. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move a tarefa para a outra área. O que sua Machine pode ler e enviar também muda com ela. **Desfazer**, na mensagem, move a tarefa de volta.

Se uma tarefa precisar estar na outra área para continuar, e todas as mensagens de origem já estiverem lá, ela é movida automaticamente e o trabalho continua. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar nessa opção. Uma tarefa criada por você sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine descobre onde ela deve ficar. Até lá, ela não aparece em Trabalho nem em Pessoal e permanece privada.

Uma tarefa sempre pode ler as mensagens de que veio. Quando precisa de outras mensagens da sua outra área, sua Machine pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de entrada de trabalho marcada como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa. Uma tarefa sobre sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

O trabalho que chega a você por uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) relacionada ao trabalho, é de Trabalho desde o início.

Uma tarefa que você mesmo moveu ou colocou em uma área permanece onde você a colocou. Trabalho ou Pessoal determina onde a tarefa aparece e com quem é compartilhada, nunca para onde ela responde. A resposta sempre vai para a conversa de origem, mesmo depois de uma mudança de área, a menos que você escolha outro jeito.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho que recebeu o e-mail e nunca aparece em um Fleet de Trabalho ou no Graph da equipe.

Quando houver duas ou mais tarefas aguardando, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista. Você vê cada rascunho completo, com as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Adiar** e **Pular**. No computador, Enter envia o que está na tela, `S` adia, `→` pula e Esc encerra. O cabeçalho informa quanto tempo vai levar no seu ritmo, como "cerca de 2 min".

No final, ele conta o que foi enviado ou encerrado e o que ainda está sendo preparado.

Uma tarefa que faz uma pergunta para você fica de fora das duas opções: ela precisa da sua resposta, não de um toque.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Sua Machine verifica o que chegou quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está aguardando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, dentro de uma hora.

À noite, entre 00:00 e 06:30, as verificações ficam pausadas. As mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30, para que as tarefas estejam prontas antes do resumo da manhã. Em Verificações, em Conexões, aparece "Pausada durante a noite, atualiza às 06:30". Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa à noite, as verificações funcionam normalmente até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação na hora.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas em aberto, toque na linha da sua Machine para ver a opção **Detalhes**, que abre Verificações em Conexões. Se houver tarefas em aberto, a opção fica no topo da tela no computador. Uma linha curta aparece ali somente durante uma verificação ou quando ela falha ou atrasa. Você também pode pedir no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que foi encontrado em todas as fontes consultadas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". Ela se refere somente àquela verificação. As tarefas que já estavam na sua lista continuam como estavam. Quando uma tarefa nova fica aguardando um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa adiada até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte, quem escreveu, o assunto ou as primeiras palavras e a nova tarefa, ou o motivo de não ter sido criada, como "Você estava em cópia, uma pessoa da equipe está respondendo" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação só identificou algo vago. Toque em uma mensagem para lê-la com o contexto do que foi dito.

As 10 primeiras aparecem de início. Toque abaixo delas para ver o restante. Um número depois do nome, como (3), indica quantas mensagens novas há naquele chat. Uma notificação do Android sobre uma mensagem que já está na lista aparece apenas uma vez. A linha fica visível por 12 horas após a verificação.

A contagem inclui apenas e-mails enviados para você. Suas próprias respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os e-mails da The Machine para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, seu período de teste ou um convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com a opção **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

**Pedir mudanças** permite dizer o que deve mudar: como fazer a tarefa ou, quando o rascunho estiver pronto, o que mudar nele. Se você começar a escrever e não terminar, o texto fica salvo para quando voltar. **Cancelar** descarta o que você escreveu.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, fica junto das outras opções quando cabe na mesma linha. No celular, aparece em uma tarefa pronta sem rascunho ou que faz uma pergunta. Caso contrário, fica no topo de **…**. A tarefa sai da lista na hora, e a mensagem mostra a opção **Desfazer**. Deslize a mensagem para o lado ou arraste-a com o mouse para encerrá-la mais rápido. A alteração é mantida.

Você resolveu a tarefa em outro lugar, como ao responder pelo Gmail ou Slack ou ao participar de uma reunião? Durante um dia depois de **Marcar como feito**, sua Machine associa à tarefa o que você fez fora dela: seu e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas da qual você participou, nas contas da área de Trabalho ou Pessoal da tarefa. Isso não aparece na tarefa, mas faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa associação.

Para concluir a tarefa de outro jeito, diga como no **Chat** dela. A resposta informa somente o que mudou, como o adiamento e até quando. Se não foi possível mudar algo, como o prazo, sua Machine avisa.

Em **…**:

- **Passar…**: atribua a tarefa a uma pessoa da equipe, ao [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta com uma frequência definida](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir isso no chat, por exemplo, "Mude o nome para …". O título que você escolher será mantido.

**Reabrir** traz de volta uma tarefa encerrada. Ela também volta automaticamente quando algo novo acontece, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece como nova na lista. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você precisa pagar por conta própria, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior informa que a conta foi paga, como uma confirmação de pagamento enviada por quem cobrou, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só faz sentido até determinado horário, como uma confirmação necessária antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** com a indicação "Não precisa mais". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou repasse para outra pessoa aparecer como pronto, sua Machine verifica as conversas recentes com as pessoas envolvidas, inclusive chats em grupo, e espera o Slack terminar de ler as mensagens. Se uma mensagem posterior indicar que a tarefa já foi resolvida, como quando alguém foi consultado e aceitou, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** pausa o envio: "Não enviado: há uma mensagem nova na conversa". A tarefa mostra essa mensagem com as opções **Ler** e **Refazer para esta mensagem**. Toque em **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa que mudou de local ou uma reserva que foi cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda importa acompanha os novos planos. Se não houver mais nada a fazer, ela vai para **Feito / descartado** com a indicação "Não precisa", o chat informa "Atualizado:" e explica o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**. Ela também informa que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez quando você usa o botão correspondente ou toca em ×.

No primeiro dia, uma mensagem de boas-vindas aparece no topo de Tarefas e informa quem está esperando há mais tempo pela sua resposta. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem se trata, a organização quando o assunto for sobre ela, e não apenas porque alguém trabalha lá, o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

Quando o Graph tiver uma foto ou um logotipo, ele aparece ao lado do nome ou da organização. Caso contrário, aparecem as iniciais. Um logotipo que não ficaria legível nesse tamanho, como um branco em fundo transparente ou um nome comprido, também aparece com a inicial.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail, sem novidades desde então". Ela aparece quando a última conversa com a pessoa é antiga ou não teve resposta e informa os canais que não estão conectados, como o WhatsApp. Sua Machine diz o que não sabe em vez de tentar adivinhar.

Quando a linha menciona um canal que não está conectado, toque em **Conectar** ao lado dele para abrir a conexão.

O título informa o que precisa ser feito e só muda quando isso também muda. Uma tarefa concluída mantém o título, com o motivo do encerramento logo abaixo, como "Concluído: Sam assinou na terça-feira".

Uma linha discreta acima do rascunho identifica a mensagem de origem e mostra o logotipo do serviço. Toque nela para ler a conversa. O rascunho mostra o logotipo do destino, para você ver de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho é baseado na contribuição de alguém em outro lugar, como uma sugestão de uma pessoa da equipe no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Uma conversa (Slack, WhatsApp, Telegram, Intercom…) mostra as mensagens da mais antiga para a mais recente: as que vieram antes da mensagem relacionada à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app. A mensagem relacionada à tarefa é marcada como "Esta tarefa" e aparece aberta na conversa. **Mostrar mensagens anteriores** inclui as mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo da mensagem.

Em um e-mail de texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Uma mensagem abre do mesmo jeito na pesquisa, no Graph, nas respostas do Ask ou na última verificação, marcada como "Esta mensagem" ou "Mensagens novas".

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail que o recebeu. No Android, o e-mail abre no app Gmail se ele estiver instalado.

**Detalhes** de um e-mail mostra apenas o que não aparece no cabeçalho, como os endereços completos em Cc, Bcc ou um endereço de resposta diferente. Se não houver mais informações, a seção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. O link de uma tarefa para a mensagem original também a abre aqui, com a opção **Abrir no Slack** no menu **⋮**.

**Detalhes** mostra o nome, o projeto, a área, sua última observação e o resultado de um agente de programação. Toque no projeto ou na área para alterar. Toque no título para abrir o chat. Uma tarefa concluída aparece de forma resumida. A mensagem de origem fica em **Detalhes**.

Uma tarefa com o status "Aguardando" tem um link para sua última mensagem enviada à pessoa, aquela cuja resposta você espera: "E-mail para Pat · ter".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar a tarefa não envia nada. Se você não selecionar **Trabalho** ou **Pessoal**, ela vai para a área adequada, de acordo com quem e com o que ela está relacionada. Sua Machine também encontra o e-mail ao qual a tarefa dá follow-up, mesmo que seja antigo.

Se você fechar o formulário antes de criar a tarefa, o texto e as opções continuam lá quando você voltar. Os arquivos não são mantidos. Toque em **Descartar** na mensagem para removê-la.

- **Prazo**: digite um dia ou horário, como "amanhã", "na próxima sex", "3 nov", "14h" ou "daqui a 2 horas". Você também pode escrever no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta com uma frequência definida. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa. Pode ser um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que The Machine tenha. Pesquise pelo texto ou pelo remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, toque na câmera ao lado para tirar uma foto. Você pode anexar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê ao trabalhar nela. Você pode anexar apenas arquivos, e sua Machine preenche a tarefa com as informações de um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para vê-la em tamanho grande.
