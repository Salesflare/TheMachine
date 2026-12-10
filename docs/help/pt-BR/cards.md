---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber seu ok. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 759b7f8b1a211129
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, não importa quantas mensagens ele envolva.

## Onde ficam as tarefas

A página **Tarefas** organiza tudo:

- **Feito agora**: no alto, aparece uma última etapa que você confirmou, como um formulário ou uma solicitação, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo que está esperando por você, começando pelo que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (primeiro, ela precisa da sua decisão ou resposta; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, aparece uma linha abaixo do título explicando o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo de reunião ou do resumo diário, uma linha indicando que é só para ler, sem nenhuma ação (**Feito** limpa a tarefa).
- **Mais antigos**: tarefas recolhidas, sem novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que as outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário em que foram concluídas, como "Concluído há 5 minutos". Tarefas que parecem já concluídas aparecem marcadas como **Parece feito**.

Depois que você envia algo, uma nota curta indica para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Uma resposta que só promete concluir o trabalho, como "Vou enviar até terça-feira", mantém a tarefa aberta: "Enviado. Mantido em aberto." **Abrir** leva você até a tarefa. A pesquisa encontra tarefas pelo título ou pela pessoa para quem foram enviadas, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, em seguida os follow-ups de um quadro e, por fim, o restante. Dentro de cada grupo, as tarefas aparecem da mais recente para a mais antiga. A tarefa continua no mesmo lugar enquanto sua Machine a prepara e depois que ela é concluída. Só o marcador muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã aparece primeiro, e o restante, da tarefa mais recente para a mais antiga. A barra lateral mantém a mesma ordem.

**Parece feito** significa que sua Machine percebeu que a tarefa foi concluída, como "PR #3451 mesclado", mas ela ainda não foi encerrada. **Reabrir** coloca a tarefa de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando essa indicação aparece em uma mensagem, a tarefa se encerra automaticamente depois de um dia, com **Desfazer**. Caso contrário, ela espera você **Marcar como feito**.

Uma tarefa que você já resolveu por conta própria, como ao responder pelo Gmail ou Slack, também se encerra automaticamente. Uma resposta que diz que um arquivo está anexado quando não está não encerra a tarefa.

Quando uma mensagem vem de um endereço que só parece pertencer a alguém que você conhece, como sam@acme-corp.example no lugar de sam@acmecorp.example, a tarefa avisa claramente: "Esta pessoa não é Sam Lee." Ela mostra o endereço verdadeiro da pessoa, nunca o nome que ela usou. Sua Machine verifica esse tipo de mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou resposta, mostra **Aguardando:** seguido da etapa. Ela fica em **Aguardando outras pessoas**, recolhida acima de Volta mais tarde, até uma nova mensagem trazê-la de volta. O mesmo acontece depois que você faz uma pergunta: a tarefa retorna na manhã anterior ao prazo, no próprio dia do prazo se ele for mais tarde, ou na manhã seguinte quando o prazo já tiver passado. Ela indica quem ainda está sendo aguardado.

Quando uma tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Então, ela se encerra automaticamente, com o resultado e **Desfazer**. Se nada chegar até a hora de cobrar, ela retorna com **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, fale com ela no chat.

Antes de encerrar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa se tudo corresponder, e informa o que verificou. Se algo estiver diferente, se a outra pessoa não tiver esperado seu ok ou se a sua parte de uma troca ainda estiver em aberto, a tarefa volta e explica o motivo.

Quando a resposta da outra pessoa já está em outra tarefa, como uma resposta a ela, a tarefa que estava aguardando se encerra e aponta para a outra, com **Desfazer**. Assim, uma resposta resolve uma tarefa.

Quando o resultado deve aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai listar você, sua Machine acessa a página na hora de cobrar. Se o resultado estiver lá e não estava quando a tarefa começou a aguardar, ela faz a mesma verificação antes de encerrar a tarefa. Sua Machine só lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver chegado, sua Machine verifica a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa retorna como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana passa de Para você para **Mais antigos**, para que as mais recentes apareçam primeiro depois de alguns dias fora. Não há novidades quando a tarefa não recebe mensagens novas e você não faz nada nela, como enviar uma mensagem no chat, editar ou adiar. Só abrir a tarefa não conta.

Tarefas urgentes, que vencem em breve ou que estão com um envio a caminho continuam em Para você. **Descartar tudo** marca todas as tarefas em Mais antigos como desnecessárias depois de uma confirmação, assim como **Não precisa** faz com uma tarefa de cada vez, com **Desfazer**. Quando surge uma novidade em uma tarefa, ela volta para Para você.

Uma tarefa que ninguém tocou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com **Desfazer**. **Manter** mantém a tarefa, e ela não pergunta de novo. Se não houver resposta por mais uma semana, a tarefa fica recolhida em Volta mais tarde, e deixa de ser contabilizada no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem tarefas abertas pode receber uma tarefa com uma próxima etapa específica, no máximo três vezes por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e deixa a lista vazia. Enquanto verifica, ela desperta e avisa você. Se uma verificação falhou ou está atrasada, a linha informa isso e mostra **Verificar agora**.

As opções **Todos**, **Trabalho** e **Pessoal**, no alto da barra lateral, mostram todas as tarefas ou só um tipo. Seu celular e computador mostram a mesma opção selecionada. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta à lista completa. Um alerta sobre a própria Machine, como uma peça que reinicia sem parar, não é Trabalho nem Pessoal e aparece apenas em Todos.

A linha no alto da lista também leva direto à outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no alto da lista mostra o nome do seu último resumo da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo outra vez e use **Copiar** para colá-lo onde quiser. Depois que você abre o resumo ou toca no **×**, ele aparece em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, a linha mostra **Hoje até agora**: o que foi concluído hoje e o que continua em aberto, para Trabalho e Pessoal ou só para a opção que você selecionou.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite mudar o projeto ou removê-lo. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para a outra área. O que ela pode ler e enviar também muda com ela. **Desfazer**, na mensagem, move a tarefa de volta.

Quando uma tarefa precisa estar na outra área para continuar e todas as mensagens de origem estão lá, ela muda de área automaticamente e continua. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar nessa opção. Uma tarefa que você criou sem escolher Trabalho ou Pessoal muda de área automaticamente quando encontra a área certa. Até lá, ela não aparece em Trabalho nem em Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de origem. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa. Uma tarefa sobre a sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, já começa como Pessoal.

Trabalhos que chegam a você por uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) sobre trabalho, já começam como Trabalho.

Uma tarefa que você moveu ou posicionou sempre fica onde você colocou. Trabalho ou Pessoal define onde a tarefa aparece e com quem ela é compartilhada, nunca o local de resposta: a resposta sempre vai para a conversa de origem, mesmo depois de uma mudança, a menos que você escolha outra opção.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho que recebeu o e-mail, e nunca aparece em um Fleet ou Graph da equipe.

Quando houver duas ou mais tarefas aguardando, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista. Cada rascunho aparece completo, com as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar** e **Pular**.

**Feito** marca a tarefa como concluída e segue para a próxima, com Desfazer. No computador, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como concluída, `S` adia, `→` pula e Esc encerra. O cabeçalho informa quanto tempo isso leva no seu ritmo, como "cerca de 2 min".

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta à tarefa. A tarefa mostra **Reescrevendo…** com o texto que você enviou. Pressione Enter para seguir enquanto ela é reescrita. Quando o novo rascunho estiver pronto, ele volta no fim da sequência, marcado como **Novo rascunho**.

Uma tarefa que faz uma pergunta para você também aparece na sequência: **Responder** permite enviar sua resposta. Tarefas que ainda estão sendo preparadas entram assim que ficam prontas. No fim, a sequência contabiliza o que foi enviado ou encerrado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica o que chegou quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está aguardando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, dentro de uma hora.

À noite, entre 00:00 e 06:30, as verificações pausam. As mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Verificações, em Conexões, aparece "Pausadas durante a noite, serão atualizadas às 06:30". Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa à noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre faz uma verificação imediata.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas abertas, toque na linha da sua Machine para ver as opções, incluindo **Detalhes**, que abre Verificações em Conexões. Se houver tarefas abertas, a opção aparece no alto da tela do computador. Uma linha curta aparece ali somente enquanto uma verificação está em andamento, falhou ou está atrasada. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que encontrou em todas as fontes consultadas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". Ela se refere somente a essa verificação. As tarefas que já estavam na lista continuam como estavam. Quando uma tarefa nova espera por um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa aguardando até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras, e a nova tarefa ou o motivo para não criar uma, como "Só estava em cópia, outra pessoa da equipe vai responder" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação encontrou apenas um motivo vago. Toque em uma conversa para ler a mensagem e o contexto.

As 10 primeiras aparecem na tela. Toque abaixo delas para ver o restante. Um número depois do nome, como (3), indica quantas mensagens novas aquele chat tem. Uma notificação do Android sobre uma mensagem que já está na lista aparece apenas uma vez. A linha fica disponível por 12 horas depois da verificação.

A contagem inclui somente e-mails enviados para você. Suas próprias respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os e-mails da The Machine para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem aparecem na lista. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

**Pedir mudanças** indica o que você pode alterar: como fazer a tarefa ou, quando um rascunho está pronto, o que mudar nele. Se você deixar o texto pela metade, ele continua ali quando voltar. **Cancelar** descarta o texto.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, aparece junto dos outros botões quando todos cabem em uma linha. No celular, fica visível em uma tarefa pronta sem rascunho ou que faz uma pergunta. Nos outros casos, aparece no alto do menu **…**. A tarefa sai da lista na hora, com **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste-a para fora com o mouse para encerrá-la antes. A alteração continua valendo.

Você resolveu a tarefa em outro lugar, como ao responder pelo Gmail ou Slack ou participar de uma reunião? Durante um dia depois de **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seu e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas de que você participou, nas contas da área de Trabalho ou Pessoal da tarefa. Essa informação não aparece na tarefa. Ela faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** a remove.

Para concluir de outra forma, explique no **Chat** da tarefa. A resposta informa somente o que mudou, como uma alteração de adiamento e até quando. Se não foi possível mudar algo, como uma data de vencimento, ela avisa.

No menu **…**:

- **Passar…**: passe a tarefa para alguém da equipe, para o [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta periodicamente](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir isso no chat, como em "Renomeie para…". O título escolhido por você permanece.

**Reabrir** traz de volta uma tarefa encerrada. Ela também volta automaticamente quando algo novo acontece, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece na lista como nova. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você precisa pagar por conta própria, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior confirma o pagamento, como uma mensagem da pessoa que enviou a conta dizendo que recebeu, a tarefa se encerra automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só é importante até determinado horário, como uma confirmação antes de uma reunião, se encerra automaticamente depois desse horário. Ela vai para **Feito / descartado** com o status "Não é mais necessário". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou repasse para outra pessoa aparecer como pronto, sua Machine verifica as conversas recentes com as pessoas envolvidas, inclusive conversas em grupo, e espera o Slack terminar de lê-las. Quando uma mensagem posterior mostra que a tarefa já foi resolvida, como uma solicitação que recebeu um sim, ela se encerra automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho estiver pronto, **Enviar** é bloqueado: "Não enviado: há uma mensagem nova na conversa". A tarefa mostra a mensagem com as opções **Ler** e **Refazer para esta mensagem**. Pressione **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa transferida para outro local ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda importa acompanha o novo plano. Uma tarefa sem mais nada a fazer vai para **Feito / descartado** como "Não precisa". No chat, aparece "Atualizado:" com o motivo. **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**, e avisa que nada é enviado até você pressionar **Enviar**. A dica desaparece de vez quando você usa o botão ou pressiona ×.

No seu primeiro dia, uma mensagem de boas-vindas aparece no alto de Tarefas e indica quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro para já estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem se trata, a organização quando ela é relevante, e não apenas porque alguém trabalha lá, o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

O nome de uma pessoa ou organização aparece com foto ou logotipo quando há um no Graph. Caso contrário, aparecem as iniciais. Logotipos difíceis de ler em tamanho pequeno, como um nome branco em fundo transparente ou uma marca muito larga, também aparecem como iniciais.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail. Depois disso, nada." Ela aparece quando a última conversa com a pessoa é antiga ou não teve resposta, e indica canais que não estão conectados, como o WhatsApp. Sua Machine diz o que não sabe em vez de tentar adivinhar.

Quando uma linha menciona um canal que não está conectado, toque em Conectar ao lado dele para abrir a conexão.

O título diz o que precisa ser feito e só muda quando a tarefa muda. Uma tarefa concluída mantém o título e mostra abaixo como terminou, como "Concluída: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta mostra a mensagem de origem e o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat abre como conversa, com o campo para responder, e um e-mail abre como uma conversa com **Responder** abaixo. O rascunho mostra o logotipo do destino para você identificar de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho se baseia na contribuição de alguém em outro lugar, como uma sugestão de um colega no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela que originou a tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa aparecem marcadas como "Esta tarefa" e abertas, tanto no chat quanto na conversa de e-mail. **Mostrar mensagens anteriores**, ou rolar para cima, mostra as mensagens mais antigas. Em um e-mail, o restante da conversa aparece recolhido acima e abaixo. **Voltar para a tarefa**, no menu **⋮**, fecha a conversa e mostra a tarefa.

Em um e-mail de texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Pressione para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Uma mensagem abre do mesmo jeito na pesquisa, no Graph, nas respostas do Ask ou na última verificação, marcada como "Esta mensagem" ou "Mensagens novas".

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail que o recebeu. No Android, o e-mail abre no app Gmail se ele estiver instalado.

**Detalhes** de um e-mail mostram somente as informações que não aparecem no cabeçalho, como os endereços completos de Cc, Bcc ou um endereço diferente para resposta. Se não houver mais nada a mostrar, essa seção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou abrir no app da mensagem aparece no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa, toque em um deles para alterar, além da última nota sua e do resultado de um agente de programação. O título abre o chat. Uma tarefa concluída aparece de forma resumida. A mensagem de origem fica em **Detalhes**.

Uma tarefa com o status "Aguardando" inclui um link para sua última mensagem para a outra pessoa, aquela que você está esperando: "E-mail para Pat · ter.".

## Criar uma tarefa

**Nova tarefa**, abaixo de **Pesquisar** no computador, **+** no celular ou `N`, cria uma tarefa para qualquer coisa. Criar a tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, ela vai para a área certa com base em quem e no que ela trata. Ela também encontra o e-mail relacionado ao follow-up, mesmo que seja antigo.

Se você fechar a tarefa antes de adicionar algo, o texto e as opções escolhidas estarão lá da próxima vez. Os arquivos não ficam. **Descartar** na mensagem remove tudo.

- **Prazo**: digite um dia ou horário, como "amanhã", "sexta que vem", "3 nov", "14h" ou "daqui a 2 horas", também no seu idioma. O ícone de calendário mostra sugestões e a opção **Escolher data**.
- **Repete**: a tarefa volta periodicamente. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada, como um e-mail, mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que sua Machine tenha. Pesquise pelo texto ou por quem enviou. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o formulário. No celular, use a câmera ao lado para tirar uma foto. Você pode anexar até 5 arquivos, como no chat. Veja [Adicionar arquivos](card-chat.md#add-files). Toque em × para remover um arquivo.

Os arquivos ficam na tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela cria a tarefa a partir de um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho real.
