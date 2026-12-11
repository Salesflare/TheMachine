---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber sua aprovação. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: a2eab6dd955c0f8f
---
Sua Machine lê tudo o que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa para cada assunto, não importa quantas mensagens ele envolva.

## Onde ficam as tarefas

A página **Tarefas** agrupa as tarefas:

- **Feito agora**: no topo, fica uma etapa final que você confirmou, como o envio de um formulário ou a resolução de um problema enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo o que está esperando por você, começando pelo que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** executa a ação), **Precisa de você** (primeiro, precisa de uma decisão ou resposta sua; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de uma reunião ou do resumo diário, uma indicação de que é só para ler, sem nada a fazer (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas que não têm novidades há uma semana (mais abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (mais abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [vão para mais tarde](send-later.md) e tarefas sem resposta a **Ainda precisa?** (mais abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário em que foram concluídas, como “Feito há 5 minutos”. Tarefas que parecem já estar concluídas são marcadas como **Parece feito**.

Depois que você envia algo, uma nota curta informa para onde a tarefa foi, como “Enviado. Movido para Feito.” ou “Enviado. Movido para Mais tarde até seg.”. Uma resposta que só promete realizar o trabalho, como “Vou enviar até terça-feira”, mantém a tarefa aberta: “Enviado. Mantido em aberto.” **Abrir** leva você até ela. A pesquisa encontra tarefas pelo título ou pelo destinatário, inclusive em Mais tarde e Feito.

Em **Para você**, aparecem primeiro as tarefas atrasadas ou que vencem até amanhã, depois as perguntas do seu Fleet, depois os follow-ups dos quadros e, por fim, o restante. Dentro de cada grupo, as mais recentes aparecem primeiro. A tarefa mantém a posição enquanto sua Machine a prepara e quando ela é concluída: só o indicador muda. Nos outros grupos abertos, as tarefas atrasadas ou que vencem até amanhã aparecem primeiro, seguidas das mais recentes. A barra lateral mantém a mesma ordem.

**Parece feito** significa que sua Machine percebeu que a tarefa foi concluída, como “PR #3451 mesclado”, mas ela ainda não foi encerrada. **Reabrir** coloca a tarefa de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que a tarefa foi concluída, ela é encerrada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, ela aguarda você selecionar **Marcar como feito**.

Uma tarefa que você já resolveu por conta própria, por exemplo, respondendo no Gmail ou no Slack, também é encerrada automaticamente. Uma resposta que diz que há um arquivo anexado quando não há nenhum não encerra a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example em vez de sam@acmecorp.example, a tarefa deixa isso claro: “Esta pessoa não é Sam Lee.” Ela mostra a pessoa pelo endereço verdadeiro, nunca pelo nome que ela usou. Sua Machine confirma a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou resposta, indica **Aguardando:** essa etapa. Ela fica recolhida em **Aguardando outras pessoas**, acima de Volta mais tarde, até uma nova mensagem trazê-la de volta. O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio dia do prazo se ele for mais tarde, ou na manhã seguinte depois que o prazo passar. Ela informa de quem ainda está esperando uma resposta.

Quando a tarefa depende de um resultado que outra pessoa precisa entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem indicar que o resultado chegou. Então, é encerrada automaticamente com o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, a tarefa volta com a opção **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, explique no chat.

Antes de encerrar a tarefa, sua Machine confere o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa se estiver tudo de acordo e informa o que conferiu. Se algo estiver diferente, se a pessoa não tiver esperado sua aprovação ou se a sua parte de uma troca ainda estiver em aberto, a tarefa volta e explica o motivo.

Quando a resposta da outra pessoa já está em outra tarefa, como uma resposta a ela, a tarefa que estava aguardando é encerrada e aponta para a outra, com a opção **Desfazer**. Assim, uma resposta só gera uma tarefa.

Quando o resultado precisa aparecer em uma página pública da internet mencionada nas mensagens, como um artigo em que seu nome será listado, sua Machine lê a página na hora de cobrar a pessoa. Se o resultado aparecer na página e não aparecia quando a tarefa começou a aguardar, ele é conferido da mesma forma antes de a tarefa ser encerrada. Sua Machine só lê a página, como qualquer visitante faria, e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver passado, sua Machine lê a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com a indicação “Verificado” ou “Não foi possível abrir” e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as novas apareçam primeiro quando você voltar depois de alguns dias. Não há novidades quando não chega uma nova mensagem e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só abrir a tarefa não conta.

Tarefas urgentes, que vencem em breve ou com um envio a caminho continuam em Para você. **Descartar tudo** marca todas as tarefas em Mais antigos como desnecessárias depois de uma confirmação. A opção **Não precisa** faz isso uma tarefa de cada vez, com a opção **Desfazer**. Se algo novo acontecer em uma tarefa, ela volta para Para você.

Uma tarefa que ninguém tocou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa, e ela não pergunta de novo. Se você não responder por mais uma semana, a tarefa fica recolhida em Volta mais tarde, e deixa de ser contada no ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem tarefas abertas pode receber uma tarefa com uma próxima etapa específica, até três vezes por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e deixa a lista vazia. Enquanto verifica as fontes, ela volta a funcionar e avisa você. Se uma verificação falhar ou atrasar, a linha informa isso, com a opção **Verificar agora** logo abaixo.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou apenas as de um tipo. No celular e no computador, a seleção é a mesma. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta à lista completa. Um alerta sobre a própria Machine, como uma peça que continua reiniciando, não é de Trabalho nem Pessoal e aparece apenas em Todos.

A linha no topo da lista também leva direto à outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o resumo mais recente da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 em aberto. Toque para ler o resumo novamente, com a opção **Copiar** para colar onde quiser. Depois que você abre o resumo ou toca no **×**, ele fica disponível em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que continua em aberto, em Trabalho e Pessoal ou apenas na opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite alterar o projeto ou remover a tarefa dele. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move a tarefa para a outra área. O que ela pode ler e enviar também muda. **Desfazer** na nota move a tarefa de volta.

Quando uma tarefa precisa da outra área para continuar e todas as mensagens relacionadas estão nela, a tarefa é movida para lá automaticamente e continua. Caso contrário, aparece **Mover para Trabalho**, e nada é movido até você tocar nessa opção. Uma tarefa criada por você sem selecionar Trabalho ou Pessoal é movida automaticamente quando sua Machine descobre onde ela se encaixa. Até lá, ela não aparece como Trabalho nem Pessoal e permanece privada.

A tarefa sempre pode ler as mensagens relacionadas a ela. Quando precisa de outras mensagens da outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua ficam nas tarefas dessa empresa. Já uma tarefa sobre sua vida pessoal, como uma mensagem da sua família enviada para o endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega a uma conta pessoal, como uma mensagem de cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) de trabalho, é de Trabalho desde o início.

Uma tarefa que você mesmo moveu ou classificou sempre fica onde você a colocou. Trabalho ou Pessoal define onde a tarefa aparece e com quem é compartilhada, mas nunca para onde a resposta vai: ela sempre é enviada na conversa de origem, inclusive depois que a tarefa é movida, a menos que você escolha outra opção.

Uma tarefa Pessoal assim ainda responde pelo endereço de trabalho em que o e-mail chegou e nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Quando houver duas ou mais tarefas aguardando, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista, mostrando cada rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar** e **Pular**.

**Feito** marca a tarefa como concluída e passa para a próxima, com a opção Desfazer. No computador, Enter envia o que está na tela, `C` pede mudanças, `D` marca como concluída, `S` adia, `→` pula e Esc interrompe. O cabeçalho informa quanto tempo leva no seu ritmo, como “cerca de 2 min”.

**Pedir mudanças** abre um campo no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você digitou, e Esc volta à tarefa. A tarefa mostra **Reescrevendo…** com suas instruções, e Enter passa para a próxima enquanto o texto é reescrito. Quando o novo rascunho fica pronto, ele aparece no fim da sequência, marcado como **Novo rascunho**.

Uma tarefa que faz uma pergunta para você também entra na sequência: **Responder** permite responder. Tarefas que ainda estão sendo preparadas entram quando ficam prontas. No fim, a sequência contabiliza o que foi enviado ou encerrado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, de dia e de noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica as mensagens recebidas quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está aguardando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, dentro de uma hora.

À noite, das 00:00 às 06:30, as verificações são pausadas. As mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, as verificações mostram “Pausadas durante a noite. Recuperação às 06:30”. Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa à noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação imediatamente.

**Verificar agora** lê todas as fontes na hora. Se não houver tarefas abertas, toque na linha da sua Machine para ver a opção, com **Detalhes**, que abre as verificações em Conexões. Se houver tarefas abertas, a opção fica no topo da tela no computador. Uma linha curta aparece ali apenas enquanto uma verificação está em andamento ou quando uma falha ou atraso. Você também pode pedir no chat.

LinkedIn, X e Salesflare têm seu próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que encontrou em todas as fontes consultadas, como “13 mensagens verificadas às 16:11 · nenhuma tarefa nova” ou “· 2 tarefas novas”. A linha se refere apenas àquela verificação: as tarefas que já estavam na sua lista continuam como estavam. Quando uma tarefa nova aguarda um momento melhor, como o resumo da manhã, a linha informa até quando: “1 tarefa adiada até amanhã às 08:30”.

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone do serviço de origem: quem escreveu, o assunto ou as primeiras palavras e a nova tarefa ou o motivo de não ter sido preciso criar uma, como “Você estava em cópia, outra pessoa da equipe vai responder” ou “A reunião já está marcada para quinta-feira”. Uma conversa não mostra um motivo quando a verificação encontrou apenas um motivo vago. Toque em uma delas para ler a mensagem e o que foi dito ao redor dela.

As primeiras 10 aparecem na lista. Toque abaixo delas para ver o restante. Um número depois de um nome, como (3), indica quantas mensagens novas aquele chat tem. Uma notificação do Android sobre uma mensagem que já está na lista aparece apenas uma vez. A linha fica visível por 12 horas após a verificação.

A contagem inclui apenas e-mails enviados para você. Suas próprias respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os e-mails que The Machine envia para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

**Pedir mudanças** permite dizer o que deve ser alterado: como fazer a tarefa ou, quando um rascunho estiver pronto, o que mudar nele. Se você começar a digitar e sair antes de terminar, o texto estará lá quando voltar. **Cancelar** apaga o que você escreveu.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, essa opção fica junto aos outros botões quando cabe na mesma linha. No celular, aparece em uma tarefa pronta sem rascunho ou em uma tarefa que faz uma pergunta. Caso contrário, fica no topo do menu **…**. A tarefa sai da lista na hora, e a mensagem mostra a opção **Desfazer**. Deslize a mensagem para dispensá-la ou arraste-a com o mouse para encerrá-la mais rápido. A alteração é mantida.

Você resolveu a tarefa em outro lugar, como respondendo no Gmail ou no Slack ou participando de uma reunião? Por um dia após **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seus próprios e-mails ou mensagens de chat enviados às pessoas envolvidas ou uma reunião com elas de que você participou, nas contas da área de Trabalho ou Pessoal da tarefa. Essa informação não aparece na tarefa. Ela faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove a associação.

Para resolver a tarefa de outro jeito, explique no **Chat**. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não for possível alterar algo, como o prazo, ela explica o motivo.

No menu **…**:

- **Passar…**: encaminhe a tarefa a alguém da equipe, ao [Claude Code ou Codex](hand-to-agent.md) ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta com uma frequência definida](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir no chat, por exemplo, “Renomeie para…”. Sua alteração no título é mantida.

**Reabrir** traz de volta uma tarefa encerrada. Ela também volta automaticamente quando algo novo acontece, como uma mensagem nova da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece na lista como nova. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar, em qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como por débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior confirma o pagamento, como uma confirmação de recebimento enviada pela empresa, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só era importante até um horário específico, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** como “Não precisa mais”. **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou de um repasse para alguém aparecer como pronto, sua Machine verifica as conversas recentes com as pessoas envolvidas, inclusive chats em grupo, e aguarda o Slack terminar de lê-las. Se uma mensagem posterior indicar que o assunto já foi resolvido, como quando alguém foi solicitado e aceitou, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho ficar pronto, **Enviar** é pausado: “Não enviado: há uma nova mensagem na conversa”. A tarefa mostra essa mensagem com as opções **Ler** e **Refazer para esta mensagem**. Pressione **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa que mudou de local ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda importa acompanha o novo plano. Se não houver mais nada a fazer, ela vai para **Feito / descartado** como “Não precisa”, o chat informa “Atualizado:” e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**. Ela também informa que nada é enviado até você pressionar **Enviar**. A dica desaparece de vez quando você usa o botão ou pressiona ×.

No seu primeiro dia, uma mensagem de boas-vindas aparece no topo de Tarefas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com um título. A linha abaixo informa de quem se trata, a organização quando ela é relevante, nunca apenas porque alguém trabalha lá, o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

Um nome e uma organização mostram a foto ou o logotipo quando o Graph tem essa informação. Caso contrário, mostram as iniciais. Um logotipo que não ficaria legível nesse tamanho, como letras brancas em um fundo transparente ou um nome em formato largo, também mostra as iniciais.

Às vezes, uma linha discreta informa o que não se sabe, como “Último contato há 12 dias por e-mail. Nada desde então.” Ela aparece quando a última conversa com a pessoa é antiga ou não teve resposta e menciona os canais que não estão conectados, como o WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, **Conectar**, ao lado dele, abre a conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título e mostra abaixo como terminou, como “Concluído: Sam assinou na terça-feira”.

Acima do rascunho, uma linha discreta identifica a mensagem que deu origem à tarefa, com o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder diretamente, com o campo para digitar, ou um e-mail que aparece na conversa, com **Responder** logo abaixo. O rascunho mostra o logotipo do serviço para o qual será enviado, assim você vê na hora se é uma resposta no Slack ou um e-mail.

Quando o rascunho leva em conta uma sugestão de alguém em outro lugar, como uma ideia de um colega no Slack, uma linha informa isso, como “Com base na mensagem de Sam em #ops”. Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma única conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela que deu origem à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no próprio app.

As mensagens relacionadas à tarefa são marcadas como “Esta tarefa” e aparecem abertas na visualização, no chat e na conversa de e-mail. **Mostrar mensagens anteriores** ou rolar para cima mostra mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo da mensagem. **Voltar para a tarefa**, no menu **⋮**, fecha a conversa e mostra a tarefa.

Em uma conversa de e-mail ou WhatsApp, use o clipe de papel, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na sua Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a conversa na mesma mensagem. Use o botão Voltar do navegador para voltar à tarefa.

Em um e-mail de texto simples, as mensagens anteriores citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e role pelo e-mail enquanto as imagens ainda estão carregando.

Uma mensagem também pode ser aberta da mesma forma na pesquisa, no Graph, nas respostas do Ask ou na última verificação. Ela aparece marcada como “Esta mensagem” ou “Mensagens novas”.

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, o e-mail abre no app Gmail, se você tiver o app.

**Detalhes** de um e-mail mostram apenas o que não aparece no cabeçalho, como os endereços completos em Cc, Cco ou um endereço diferente para respostas. Se não houver mais nada para mostrar, essa seção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes de a conversa começar. **Abrir no Slack** ou o app da própria mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa. Toque em qualquer um deles para alterar. Também mostra sua última nota e o resultado de um agente de programação. Toque no título para abrir o chat. Uma tarefa concluída fica resumida. A mensagem que deu origem a ela aparece em **Detalhes**.

Uma tarefa com “Aguardando” inclui um link para sua última mensagem enviada à pessoa, aquela cuja resposta você está esperando: “E-mail para Pat · ter”.

## Crie uma tarefa

**Nova tarefa** (em **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não selecionar **Trabalho** ou **Pessoal**, ela vai para a área certa, de acordo com a pessoa e o assunto. A tarefa também encontra o e-mail relacionado, mesmo que seja antigo.

Se você fechar a tarefa antes de adicioná-la, o texto e as opções escolhidas estarão lá quando você voltar. Os arquivos não ficam salvos. **Descartar** na mensagem remove o que você adicionou.

- **Vence**: digite um dia ou horário, como “amanhã”, “próxima sex.”, “3 nov.”, “14h” ou “daqui a 2 horas”. Você também pode escrever no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta com uma frequência definida. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa, como um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que The Machine tenha. Pesquise por texto ou remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o formulário. No celular, toque na câmera ao lado para tirar uma foto. Você pode anexar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam na tarefa, e The Machine os lê enquanto trabalha nela. Você pode anexar apenas arquivos: sua Machine preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma miniatura. Toque nela para vê-la em tamanho real.
