---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber seu ok. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 1ea4d89ae3368946
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

## Onde ficam as tarefas

A página **Tarefas** agrupa tudo:

- **Feito agora**: no topo, aparece a última etapa que você confirmou, como um formulário ou uma solicitação, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e seu celular também avisa.
- **Para você**: tudo que está esperando por você, primeiro o que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (primeiro, ela precisa da sua decisão ou resposta; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, um fato ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo de reunião ou do resumo diário, uma linha indicando que é só para ler, sem nada a fazer (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas, sem novidades há uma semana (mais abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (mais abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta a **Ainda precisa?** (mais abaixo).
- **Promessas**: o que você prometeu e o que prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário em que foram concluídas, como "Feito há 5 minutos". Tarefas que parecem já ter sido concluídas vêm marcadas como **Parece feito**.

Depois que você envia algo, uma nota curta diz para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Uma resposta que só promete fazer o trabalho, como "Vou enviar até terça", mantém a tarefa aberta: "Enviado. Mantido em aberto." **Abrir** leva você até ela. A pesquisa encontra tarefas pelo título ou por quem recebeu a mensagem, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, em seguida os follow-ups de um quadro e, por fim, o restante. Em cada grupo, as tarefas mais recentes aparecem primeiro. A tarefa mantém o lugar enquanto sua Machine a prepara e quando é concluída: só a marca muda. Nos outros grupos abertos, aparecem primeiro as tarefas atrasadas ou que vencem até amanhã, e depois as mais recentes. A barra lateral mantém a mesma ordem.

**Parece feito** significa que sua Machine encontrou um sinal de que o trabalho foi concluído. Enquanto a tarefa ainda estiver aberta, **Reabrir** coloca ela de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que o trabalho foi concluído, a tarefa é fechada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, ela aguarda você tocar em **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi concluído antes do primeiro aviso programado, a tarefa é fechada com a opção **Desfazer** e o aviso é cancelado.

Uma tarefa que você já resolveu por conta própria, por exemplo, respondendo no Gmail ou no Slack, também é fechada automaticamente. Uma resposta que diz que um arquivo está anexado, quando não está, não fecha a tarefa.

Quando uma mensagem vem de um endereço que parece ser de alguém que você conhece, mas não é, como sam@acme-corp.example em vez de sam@acmecorp.example, a tarefa avisa com clareza: "Esta pessoa não é Sam Lee." A pessoa aparece pelo próprio endereço, nunca pelo nome que usou. Sua Machine confirma a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda está esperando outra pessoa, como por uma revisão ou resposta, mostra **Aguardando:** e a etapa pendente. Ela fica em **Aguardando outras pessoas**, recolhida acima de Volta mais tarde, até uma nova mensagem fazer com que volte. O mesmo vale depois que você faz uma pergunta: ela volta na manhã anterior ao prazo, no próprio dia do prazo se ele for mais tarde, ou na manhã seguinte se o prazo já tiver passado. A tarefa informa quem ainda precisa responder.

Quando a tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não fecha a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Então, é fechada automaticamente com o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, a tarefa volta com a opção **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, diga no chat.

Antes de fechar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só fecha quando tudo corresponde e informa o que verificou. Se algo estiver diferente, se a outra pessoa não tiver aguardado seu ok ou se a sua parte da troca ainda estiver pendente, a tarefa volta e informa o motivo.

Quando a resposta da outra pessoa já estiver em outra tarefa, como uma resposta a uma mensagem enviada, a tarefa que estava aguardando é fechada e aponta para a outra, com a opção **Desfazer**. Assim, uma resposta gera uma única tarefa.

Quando o resultado for aparecer em uma página pública da Web mencionada nas mensagens, como um artigo em que seu nome será listado, sua Machine lê a página na hora de cobrar a pessoa. Se o resultado estiver lá, mas não estivesse quando a tarefa começou a aguardar, sua Machine também verifica isso antes de fechar a tarefa. Ela só lê a página, como qualquer visitante faria, e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver chegado, sua Machine lê a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com a indicação "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas recentes apareçam primeiro depois de alguns dias fora. Sem novidades significa que não chegou nenhuma mensagem nova e que você não fez nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só olhar não conta.

Tarefas urgentes, que vencem em breve ou que estão prestes a ser enviadas ficam em Para você. **Descartar tudo** marca todas as tarefas em Mais antigos como desnecessárias depois de uma confirmação, assim como **Não precisa** faz uma por uma, com a opção **Desfazer**. Se algo novo acontecer em uma tarefa, ela volta para Para você.

Uma tarefa sem atividade por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** fecha a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa, e ela não pergunta de novo. Se não houver resposta por mais uma semana, a tarefa é recolhida em Volta mais tarde, e deixa de ser contabilizada no ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem tarefas abertas pode gerar uma tarefa com uma próxima etapa específica, no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine fica em repouso e a lista fica vazia. Enquanto verifica, ela desperta e avisa. Se uma verificação falhar ou atrasar, uma linha informa isso, com a opção **Verificar agora**.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou apenas um tipo. Seu celular e computador usam a mesma opção. Quando Trabalho ou Pessoal estiver selecionado, **Mostrar todas** volta a mostrar tudo. Um aviso sobre a própria Machine, como uma parte que fica reiniciando, não é de Trabalho nem Pessoal, então aparece só em Todos.

A linha no topo da lista também permite mudar direto para outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do último resumo da manhã ou do fim do dia e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque para ler o resumo novamente e use **Copiar** para colar onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica disponível em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que continua aberto, em Trabalho e Pessoal ou apenas na opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. Em **Detalhes**, **Projeto** permite mudar ou remover o projeto. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

Em **Detalhes**, **Área** move uma tarefa para a outra área. O que ela pode ler e enviar também muda com ela. A opção **Desfazer** na mensagem move a tarefa de volta.

Quando uma tarefa precisa estar na outra área para continuar e todas as mensagens de origem estão lá, ela é movida automaticamente e continua. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar na opção. Uma tarefa que você criou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine identifica a área. Até lá, ela não aparece como Trabalho nem Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de que veio. Quando precisa de outras mensagens da outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de entrada de trabalho que você identificou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa, e uma tarefa sobre a sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

O trabalho que chega por uma conta pessoal, como um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) relacionada ao trabalho, é Trabalho desde o início.

Uma tarefa que você mesmo moveu ou criou fica sempre onde você colocou. Trabalho ou Pessoal define onde uma tarefa aparece e com quem é compartilhada, nunca para onde ela responde: a resposta sempre vai para onde está a conversa, mesmo depois de uma mudança de área, a não ser que você escolha outra opção.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho em que o e-mail chegou, e nunca aparece em um Fleet de Trabalho ou no Graph da equipe.

Quando há duas ou mais tarefas aguardando, **Percorrer** no cabeçalho de Para você passa por elas uma de cada vez, na ordem da lista, mostrando cada rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar** e **Pular**.

**Feito** marca a tarefa como concluída e avança para a próxima, com a opção Desfazer. No computador, Enter envia o que está na tela, `C` pede mudanças, `D` marca como feito, `S` adia, `→` pula e Esc encerra. O cabeçalho mostra quanto tempo elas vão levar no seu ritmo, como "cerca de 2 min".

**Pedir mudanças** abre um campo no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. A tarefa mostra **Reescrevendo…** com o que você escreveu. Enter avança enquanto o rascunho é refeito. Quando o novo rascunho fica pronto, ele volta no fim da sequência, marcado como **Novo rascunho**.

Uma tarefa que faz uma pergunta para você também aparece na sequência: **Responder** registra sua resposta. Tarefas ainda em preparação entram quando ficam prontas. No final, a sequência conta o que foi enviado ou concluído e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica as mensagens recebidas quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está aguardando há 15 minutos. Informativos, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, entre 00:00 e 06:30, as verificações ficam pausadas: as mensagens novas ainda são lidas e guardadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, a seção Verificações mostra "Pausadas durante a noite. A atualização será feita às 06:30". Se você clicar, digitar ou rolar o conteúdo do app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações são retomadas normalmente até você ficar uma hora sem usar o app. **Verificar agora** sempre faz uma verificação imediata.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas abertas, toque na linha da sua Machine para ver as opções, incluindo **Detalhes**, que abre Verificações em Conexões. Se houver tarefas abertas, a opção fica no topo da tela no computador. Uma linha curta aparece ali apenas enquanto uma verificação está em andamento ou quando ela falhou ou está atrasada. Você também pode pedir no chat.

LinkedIn, X e Salesflare têm o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas mostra o que ela encontrou em todas as fontes consultadas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". A linha se refere apenas àquela verificação: as tarefas que já estavam na sua lista continuam como estavam. Quando uma tarefa nova aguarda um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa aguardando até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras e a nova tarefa ou o motivo de ela não ter gerado uma tarefa, como "Só está em cópia, outra pessoa da equipe vai responder" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação indicou apenas um motivo vago. Toque em uma conversa para ler a mensagem e o contexto.

As 10 primeiras aparecem, e um toque abaixo delas mostra as demais. Um número depois do nome, como (3), indica quantas mensagens novas há naquele chat. Uma notificação do Android sobre uma mensagem que já aparece na lista é mostrada apenas uma vez. A linha fica visível por 12 horas após a verificação.

São contabilizados apenas os e-mails enviados para você. Suas próprias respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os e-mails da The Machine para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

**Pedir mudanças** indica o que você pode mudar: como fazer a tarefa ou, quando o rascunho estiver pronto, o que mudar nele. Se você deixar o texto pela metade, ele estará lá quando voltar. **Cancelar** descarta o texto.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, aparece junto com os outros botões quando cabe na mesma linha. No celular, fica visível em uma tarefa pronta sem rascunho ou em uma tarefa que faz uma pergunta. Nos outros casos, aparece no topo do menu **…**. A tarefa sai da lista na hora, com a opção **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste para fora com o mouse para fechá-la mais rápido. A mudança é mantida.

Você resolveu de outra forma, como respondendo no Gmail ou no Slack, ou participando de uma reunião? Por um dia depois de **Marcar como feito**, sua Machine relaciona o que você fez em outro lugar à tarefa: seu próprio e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas de que você participou, nas contas da área de Trabalho ou Pessoal. Isso não aparece na tarefa. Faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa informação.

Para concluir de outra forma, diga como no **Chat** da tarefa. A resposta menciona apenas o que mudou, como o adiamento e até quando. Se não foi possível mudar algo, como o prazo, ela avisa.

No menu **…**:

- **Passar…**: atribua a tarefa a alguém da equipe, ao [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta seguindo uma frequência](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir no chat, por exemplo: "Renomeie para…". O título que você escolheu é mantido.

**Reabrir** traz uma tarefa fechada de volta. Ela também volta automaticamente quando algo novo acontece, como uma nova mensagem da outra pessoa, mas não quando você mesmo responde. A tarefa mostra quando voltou e aparece como nova na lista. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior mostra que ela foi paga, como uma confirmação do remetente, a tarefa é fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só é necessária até um horário específico, como uma confirmação antes de uma reunião, é fechada automaticamente depois desse horário. Ela vai para **Feito / descartado** com a indicação "Não é mais necessário". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou de uma tarefa passada para outra pessoa aparecer como pronta, sua Machine verifica suas conversas recentes com as pessoas envolvidas, inclusive chats em grupo, e aguarda a leitura do Slack. Se uma mensagem posterior mostrar que o trabalho já foi concluído, por exemplo, porque alguém foi solicitado e respondeu que sim, a tarefa é fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** pausa o envio: "Não enviado: há uma mensagem nova na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Pressione **Enviar** de novo para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa transferida para outro local ou uma reserva cancelada, a The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda for necessária acompanha os novos planos. Se não houver mais nada a fazer, ela vai para **Feito / descartado** com a indicação "Não precisa", o chat informa "Atualizado:" e explica o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais opções: **Pedir mudanças** e **Não precisa**. Ela também explica que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez quando você usa o botão correspondente ou toca em ×.

No seu primeiro dia, uma mensagem de boas-vindas aparece no topo de Tarefas e informa quem está esperando há mais tempo pela sua resposta. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com um título. A linha abaixo informa de quem ou do que se trata, a organização se houver uma (não apenas porque alguém trabalha nela), o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

Quando o Graph tem uma foto ou um logotipo, o nome e a organização mostram essa imagem. Caso contrário, mostram as iniciais. Um logotipo que não dê para ler em tamanho pequeno, como texto branco em fundo transparente ou uma marca horizontal, também aparece com as iniciais.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail; nenhuma mensagem desde então". Ela aparece quando a última conversa com a pessoa é antiga ou não teve resposta, e identifica os canais que não estão conectados, como o WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, toque em Conectar ao lado dele para abrir a conexão.

O título diz o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título e mostra abaixo como terminou, como "Feito: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta identifica a mensagem de origem com o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder diretamente, com o campo para digitar, ou um e-mail na conversa, com **Responder** abaixo. O rascunho mostra o logotipo do destino, para você identificar de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho leva em conta algo que outra pessoa disse em outro lugar, como uma sugestão de alguém da equipe no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Essa linha desaparece quando uma atualização substitui o rascunho.

Uma conversa no Slack, WhatsApp, Telegram, Intercom ou outro serviço aparece como uma única conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas que vieram depois. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa aparecem marcadas como "Esta tarefa" e abrem na visualização, em um chat ou em uma conversa de e-mail. **Mostrar mensagens anteriores**, ou rolar para cima, mostra mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo dele. **Voltar para a tarefa**, no menu **⋮** e marcado com uma seta para trás, fecha a conversa e volta para a tarefa.

Em uma conversa por e-mail ou WhatsApp, use o clipe, cole uma captura de tela na resposta ou solte arquivos na conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na sua Caixa de entrada, **Abrir na Caixa de entrada** no menu **⋮** abre a conversa na mesma mensagem. Use o botão Voltar do navegador para retornar à tarefa.

Em um e-mail de texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e role o e-mail enquanto as imagens ainda estão carregando.

Uma mensagem também abre da mesma forma na pesquisa, no Graph, nas respostas do Ask ou na última verificação, marcada como "Esta mensagem" ou "Mensagens novas".

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, abre no app do Gmail, se estiver instalado.

Em **Detalhes** do e-mail, aparecem apenas as informações que não estão no cabeçalho, como endereços completos em Cc, Bcc ou um endereço diferente para respostas. Se não houver mais nada para mostrar, essa seção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou abrir no app da mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em um item para alterar), sua última observação e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída fica compacta, e a mensagem de origem aparece em **Detalhes**.

Uma tarefa marcada como "Aguardando" tem um link para sua última mensagem para a pessoa e para a mensagem que você está esperando: "E-mail para Pat · ter.".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, em **+** no celular ou com `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, ela vai para a área correspondente, de acordo com quem e com o que se trata. A tarefa também encontra o e-mail relacionado, mesmo que seja antigo.

Se você fechar o formulário antes de criar a tarefa, o texto e as opções escolhidas estarão lá da próxima vez. Os arquivos não são mantidos. Toque em **Descartar** na mensagem para removê-la.

- **Vence**: digite um dia ou horário, como "amanhã", "próxima sexta", "3 nov", "14h" ou "daqui a 2 horas", também no seu idioma. O ícone de calendário oferece opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta seguindo uma frequência. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule as pessoas ou empresas relacionadas à tarefa, até 5.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa, como um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que sua Machine tenha. Pesquise pelo texto ou pelo remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou solte arquivos no formulário. No celular, a câmera ao lado tira uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam com a tarefa, e sua Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para vê-la em tamanho real.
