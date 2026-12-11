---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber seu ok. Saiba o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 22988daf81ab94ec
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

## Onde ficam as tarefas

A página **Tarefas** organiza tudo assim:

- **Feito agora**: no topo, fica por até um dia a última etapa que você confirmou, como um formulário ou problema resolvido enquanto estava fora. Toque em **Entendi** para dispensá-la. Você também recebe uma notificação no celular.
- **Para você**: tudo que está esperando por você, começando pelo que vence até amanhã. Cada tarefa indica se está **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), se **Precisa de você** (primeiro, precisa de uma decisão ou resposta sua; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), se está **Preparando…** (sua Machine está trabalhando nela) ou, no caso de uma preparação para reunião ou do resumo diário, se é só para ler, sem nenhuma ação (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas que não tiveram novidades por uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cuja próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [serão enviadas mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário em que foram concluídas, como "Feito há 5 minutos". Tarefas que parecem já ter sido concluídas aparecem como **Parece feito**.

Depois que você envia, uma nota curta diz para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Uma resposta que só promete concluir o trabalho, como "Envio até terça", mantém a tarefa aberta: "Enviado. Mantido em aberto." **Abrir** leva você até a tarefa. A pesquisa encontra tarefas pelo título ou pelo destinatário, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, depois os follow-ups de um quadro e, por fim, o restante. Dentro de cada grupo, da mais recente para a mais antiga. A tarefa mantém a posição enquanto sua Machine a prepara e quando é concluída. Só o status muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã aparece primeiro, seguido pelo restante, da tarefa mais recente para a mais antiga. A barra lateral mantém a mesma ordem.

**Parece feito** significa que sua Machine percebeu que algo foi concluído, como "PR #3451 mesclado", mas a tarefa ainda não foi encerrada. **Reabrir** coloca a tarefa de volta na sua lista e ajuda sua Machine a aprender. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem indica que foi concluída, a tarefa é encerrada automaticamente depois de um dia, e você pode usar **Desfazer**. Caso contrário, ela aguarda você usar **Marcar como feito**.

Uma tarefa que você já resolveu, por exemplo, respondendo no Gmail ou no Slack, também é encerrada automaticamente. Uma resposta que diz que um arquivo está anexado, quando não está, não encerra a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example no lugar de sam@acmecorp.example, a tarefa deixa isso claro: "Esta pessoa não é Sam Lee." Ela mostra o endereço verdadeiro da pessoa, nunca o nome que ela usou. Sua Machine confere a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou resposta, indica **Aguardando:** essa etapa. Ela fica recolhida em **Aguardando outras pessoas**, acima de Volta mais tarde, até uma mensagem nova trazê-la de volta. O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio dia do prazo se ele for mais tarde, ou na manhã seguinte se o prazo já tiver passado. Ela informa quem ainda precisa responder.

Quando a tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra o resultado em **Concluído quando**. Enviar a sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Então, é encerrada automaticamente com o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, a tarefa volta com **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, diga isso no chat.

Antes de encerrar a tarefa, sua Machine confere o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa quando tudo corresponde ao combinado e informa o que conferiu. Se algo estiver diferente, se a pessoa não tiver esperado seu ok ou se a sua parte de uma troca ainda estiver em aberto, a tarefa volta e explica o motivo.

Quando a resposta da outra pessoa já está em outra tarefa, como uma resposta que você está esperando, a tarefa que estava aguardando é encerrada e aponta para a outra. Você pode usar **Desfazer**. Assim, uma resposta gera uma única tarefa.

Quando o resultado vai aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai listar você, sua Machine consulta a página na hora de cobrar a pessoa. Se o resultado estiver lá, mas não estava quando a tarefa começou a aguardar, sua Machine também confere a página antes de encerrar a tarefa. Ela só lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado não estiver na página e o prazo ainda não tiver chegado, sua Machine consulta a página de novo na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas recentes apareçam primeiro depois de alguns dias longe. Não há novidades quando não chega nenhuma mensagem nova e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só olhar para a tarefa não conta.

Tarefas urgentes, que vencem em breve ou têm um envio a caminho permanecem em Para você. **Descartar tudo** marca todas as tarefas de Mais antigos como desnecessárias depois de uma confirmação, assim como **Não precisa** faz com uma tarefa por vez, com a opção **Desfazer**. Qualquer novidade faz a tarefa voltar para Para você.

Uma tarefa sem atividade por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa e ela não pergunta de novo. Se não houver resposta por mais uma semana, ela vai para Volta mais tarde e deixa de ser contabilizada no ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem tarefas abertas pode receber uma tarefa com uma próxima etapa específica, até três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e mostra uma lista vazia. Enquanto verifica tudo, ela acorda e avisa. Se uma verificação falhar ou estiver atrasada, a linha informa isso e mostra **Verificar agora**.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou só um tipo. No celular e no computador, a opção selecionada é a mesma. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta a mostrar todas as tarefas. Um alerta sobre a própria Machine, como uma parte que fica reiniciando, não é de Trabalho nem Pessoal e só aparece em Todos.

A linha no topo da lista também permite mudar diretamente para outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do seu último resumo da manhã ou do fim do dia e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 em aberto. Toque na linha para ler o resumo de novo. Use **Copiar** para colá-lo onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica disponível em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, a linha mostra **Hoje até agora**: o que foi concluído hoje e o que ainda está em aberto, para Trabalho e Pessoal ou só para a opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque no nome para abrir o projeto. **Projeto**, em **Detalhes**, permite mudar ou remover o projeto. Veja [Tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para sua outra área. O que ela pode ler e enviar também muda de área. **Desfazer**, na mensagem, move a tarefa de volta.

Quando uma tarefa precisa da sua outra área para continuar e todas as mensagens de origem estão lá, ela é movida para essa área e continua automaticamente. Caso contrário, aparece **Mover para Trabalho** e nada é movido até você tocar nessa opção. Uma tarefa que você criou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine identifica a área correta. Até lá, ela não aparece em Trabalho nem em Pessoal e fica privada.

Uma tarefa sempre pode ler as mensagens que deram origem a ela. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Um e-mail de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa. Uma tarefa sobre sua vida pessoal, como uma mensagem da família para seu endereço de trabalho, é Pessoal desde o início.

O trabalho que chega por uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) de trabalho, é Trabalho desde o início.

Uma tarefa que você moveu ou criou sempre fica onde você colocou. Trabalho ou Pessoal determina onde a tarefa aparece e com quem é compartilhada, nunca de onde ela responde: ela sempre responde no canal da conversa, mesmo depois de ser movida, a menos que você escolha outra opção.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho para o qual o e-mail foi enviado. Ela nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Quando há duas ou mais tarefas esperando, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista. Cada tarefa aparece com o rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar** e **Pular**.

**Feito** marca a tarefa como concluída e passa para a próxima, com a opção Desfazer. No computador, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como concluída, `S` adia, `→` pula e Esc encerra a sequência. O cabeçalho informa quanto tempo as tarefas vão levar no seu ritmo, como "cerca de 2 min".

**Pedir mudanças** abre um campo no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. Ela mostra **Reescrevendo…** junto com as suas instruções. Você pode pressionar Enter para continuar enquanto o texto é reescrito. Quando o novo rascunho estiver pronto, ele aparece no fim da sequência como **Novo rascunho**.

Uma tarefa que faz uma pergunta também entra na sequência: **Responder** permite enviar sua resposta. Tarefas que ainda estão sendo preparadas entram quando ficam prontas. No fim, a sequência contabiliza o que foi enviado ou encerrado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, de dia e de noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Sua Machine verifica as mensagens recebidas quando há 40 mensagens esperando ou quando a mensagem mais antiga de uma pessoa está esperando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, das 00:00 às 06:30, as verificações ficam pausadas. As mensagens novas ainda são lidas e guardadas, mas só são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Verificações, nas Conexões, aparece "Pausadas durante a noite. Atualização às 06:30". Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa à noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação na hora.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas em aberto, toque na linha da sua Machine para ver os detalhes e acessar Verificações em Conexões. Se houver tarefas em aberto, a opção fica no topo da lista no computador. Uma linha curta aparece ali só enquanto uma verificação está em andamento, ou quando ela falhou ou está atrasada. Você também pode pedir isso no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que encontrou em todas as fontes consultadas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". A linha informa apenas o que aconteceu nessa verificação. As tarefas que já estavam na lista continuam esperando como antes. Quando uma tarefa nova fica para mais tarde, como para o resumo da manhã, a linha informa até quando: "1 tarefa adiada até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras, e a nova tarefa ou o motivo de não ser necessária, como "Você estava em Cc. Uma pessoa da equipe está respondendo" ou "A reunião já está marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação apresentou apenas um motivo vago. Toque em uma conversa para ler a mensagem e o que foi dito antes e depois.

As primeiras 10 aparecem na lista. Toque abaixo delas para ver o restante. Um número depois do nome, como (3), indica quantas mensagens novas há naquele chat. Uma notificação do Android sobre uma mensagem que já aparece na lista só é mostrada uma vez. A linha fica visível por 12 horas após a verificação.

A contagem inclui apenas e-mails enviados para você. Suas respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os e-mails que sua Machine envia para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem aparecem na lista. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

**Pedir mudanças** permite dizer o que deve mudar: como fazer a tarefa ou, quando um rascunho estiver pronto, o que mudar nele. Se você deixar o texto pela metade, ele vai estar lá quando voltar. **Cancelar** descarta o texto.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, aparece junto dos outros botões quando eles cabem em uma linha. No celular, fica visível em uma tarefa pronta sem rascunho ou que pede uma resposta. Nas outras, fica no topo do menu **…**. A tarefa sai da lista na hora, e a mensagem mostra a opção **Desfazer**. Dispense a mensagem deslizando o dedo ou arrastando-a com o mouse para encerrar a tarefa mais rápido. A mudança continua valendo.

Você resolveu a tarefa em outro lugar, como respondendo no Gmail ou no Slack ou participando de uma reunião? Durante um dia depois de **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seus e-mails ou mensagens de chat enviados para as pessoas envolvidas, ou uma reunião com elas de que você participou, nas contas de Trabalho ou Pessoal da tarefa. Essa informação não aparece na tarefa. Ela faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa associação.

Para concluir a tarefa de outra forma, diga como no **Chat**. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não foi possível mudar algo, como o prazo, sua Machine avisa.

No menu **…**:

- **Passar…**: passe a tarefa para uma pessoa da equipe, para [Claude Code ou Codex](hand-to-agent.md) ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta com uma frequência definida](recurring.md).
- **Não é relevante**: a tarefa é removida. Se quiser, escolha o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir isso no chat, por exemplo: "Renomeie para…". O título escolhido por você é mantido.

**Reabrir** traz de volta uma tarefa encerrada. Ela também volta automaticamente quando algo novo acontece, como uma mensagem nova da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece como nova na lista. A conversa continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar, de qualquer país, vira uma tarefa com o valor, o prazo e os dados de pagamento informados na conta. Contas pagas automaticamente, como por débito em conta ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior informa que a conta foi paga, como uma confirmação de pagamento do remetente, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só era necessária até um horário definido, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não é mais necessária". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou repasse para outra pessoa aparecer como pronto, sua Machine confere as conversas recentes que você teve com as pessoas envolvidas, incluindo chats em grupo, e aguarda o Slack terminar de ler as mensagens. Se uma mensagem posterior mostrar que a tarefa já foi concluída, como quando alguém foi solicitado a fazer algo e aceitou, ela é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escreveu na mesma conversa depois da criação do seu rascunho, **Enviar** pausa o envio e mostra: "Não enviado: há uma mensagem nova na conversa". A tarefa mostra essa mensagem e as opções **Ler** e **Refazer para esta mensagem**. Pressione **Enviar** de novo para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa que mudou de local ou uma reserva cancelada, a The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda é necessária acompanha o novo plano. Se não houver mais nada a fazer, ela vai para **Feito / descartado** como "Não precisa". O chat informa "Atualização:" e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais opções: **Pedir mudanças** e **Não precisa**. Ela também explica que nada é enviado até você pressionar **Enviar**. A dica desaparece de vez quando você usa o botão indicado ou pressiona ×.

No seu primeiro dia, uma mensagem de boas-vindas aparece no topo de Tarefas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem ou do que se trata, a organização quando ela é relevante (não só porque alguém trabalha lá), o projeto, se é de Trabalho ou Pessoal e quando chegou. Toque em um nome para abrir a página da pessoa no Graph.

O nome de uma pessoa ou organização aparece com foto ou logotipo, se houver um no Graph. Caso contrário, aparecem as iniciais. Se o logotipo não ficar legível nesse tamanho, por exemplo, por ter texto branco em um fundo transparente ou ser uma marca horizontal, ele também aparece como inicial.

Às vezes, uma linha discreta informa algo que não se sabe, como "Último contato há 12 dias por e-mail. Nenhuma mensagem desde então." Ela aparece quando a última mensagem da pessoa é antiga ou não teve resposta, e indica canais que não estão conectados, como o WhatsApp. Sua Machine diz o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, **Conectar**, ao lado do canal, abre as configurações dessa conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título e mostra abaixo como terminou, por exemplo, "Concluída: Sam assinou na terça-feira".

Uma linha em tom mais claro, acima do rascunho, identifica a mensagem de origem e mostra o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder diretamente no chat, usando o campo de texto, ou um e-mail, que aparece como uma conversa com **Responder** abaixo. O rascunho mostra o logotipo do destino para você identificar de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho usa a contribuição de alguém em outro lugar, como uma sugestão de uma pessoa da equipe no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. A linha desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas que vieram depois. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa aparecem como "Esta tarefa" e são abertas na conversa ou no chat de e-mail. **Mostrar mensagens anteriores** ou rolar para cima mostra mensagens mais antigas. Um e-mail mostra o restante da conversa recolhido acima e abaixo dele. **Voltar para a tarefa**, no menu **⋮** e identificado por uma seta para voltar, fecha a conversa e mostra a tarefa.

Se a conversa estiver na sua Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a conversa na mesma mensagem. Use o botão Voltar do navegador para voltar à tarefa.

Em um e-mail em texto simples, as mensagens mais antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque nos pontos para vê-las. Links e endereços aparecem como links, nunca como texto puro `<mailto:…>`.

Uma mensagem também pode ser aberta da mesma forma pela pesquisa, pelo Graph, pelas respostas do Ask ou pela última verificação. Ela aparece como "Esta mensagem" ou "Mensagens novas".

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, ele é aberto no app Gmail, se você tiver o app.

**Detalhes** de um e-mail mostram apenas o que não aparece no cabeçalho, como os endereços completos em Cc, Bcc ou um endereço diferente para respostas. Se não houver nada a acrescentar, **Detalhes** não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou abrir no app da mensagem fica no menu **⋮**.

**Detalhes** mostram o nome, o projeto e a área da tarefa (toque em um deles para mudar), sua última anotação e o resultado de um agente de programação. Toque no título para abrir o chat. Uma tarefa concluída continua resumida. A mensagem de origem fica em **Detalhes**.

Uma tarefa com o status "Aguardando" inclui um link para sua última mensagem para a pessoa, aquela que você está esperando: "E-mail para Pat · ter.".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, em **+** no celular ou com `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, ela vai para a área correspondente ao assunto e às pessoas envolvidas. A tarefa também encontra o e-mail relacionado ao follow-up, mesmo que seja antigo.

Se você fechar o formulário antes de criar a tarefa, o texto e as escolhas vão estar lá da próxima vez. Os arquivos não são mantidos. **Descartar** na mensagem remove tudo.

- **Prazo**: digite uma data ou horário, como "amanhã", "próxima sexta", "3 nov", "14h" ou "daqui a 2 horas". Você também pode usar seu próprio idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta com uma frequência definida. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule as pessoas ou empresas relacionadas à tarefa, até 5.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa: um e-mail, mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que sua Machine tenha. Pesquise pelo texto ou por quem enviou. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, use a câmera ao lado para tirar uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam na tarefa e sua Machine os lê enquanto trabalha nela. Só os arquivos já são suficientes: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para vê-la em tamanho real.
