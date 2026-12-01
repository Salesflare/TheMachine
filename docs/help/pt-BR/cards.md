---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para sua aprovação. Entenda o que significa cada parte de uma tarefa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: ea848f450ed53e2d
---
Sua Machine lê tudo o que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, não importa quantas mensagens ele envolva.

## Onde ficam as tarefas

A página **Tarefas** agrupa tudo:

- **Feito agora**: no topo, uma última etapa que você confirmou, como o envio de um formulário ou a resolução de um problema, foi concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e seu celular também avisa.
- **Para você**: tudo o que está esperando por você, primeiro o que vence até amanhã. Cada tarefa indica **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (ela precisa primeiro de uma decisão ou resposta sua; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que é), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo de reunião ou do resumo diário, uma linha avisando que é só para ler, sem nenhuma ação (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas que não tiveram novidades por uma semana (mais abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (mais abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (mais abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário de conclusão, como “Feito há 5 minutos”. Tarefas que parecem concluídas recebem a marcação **Parece feito**.

Depois que você envia algo, uma nota curta informa para onde a tarefa foi, como “Enviado. Movido para Feito.” ou “Enviado. Movido para Mais tarde até segunda.” Uma resposta que só promete concluir o trabalho, como “Vou enviar até terça-feira”, mantém a tarefa aberta: “Enviado. Mantido em aberto.” **Abrir** leva você até ela. A pesquisa encontra tarefas pelo título ou por quem as recebeu, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, os follow-ups de um quadro e, por fim, o restante. Em cada grupo, a mais recente aparece primeiro. A tarefa mantém a mesma posição enquanto sua Machine a prepara e quando ela é concluída: só a marcação muda. Nos outros grupos abertos, aparecem primeiro as tarefas atrasadas ou que vencem até amanhã, e depois as mais recentes. A barra lateral mantém a mesma ordem.

**Parece feito** significa que sua Machine identificou que a tarefa foi concluída, como “PR #3451 aprovado”, mas ela ainda não foi encerrada. **Reabrir** coloca a tarefa de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando essa marcação aparece em uma mensagem, a tarefa é encerrada automaticamente depois de um dia, e você pode usar **Desfazer**. Nos outros casos, ela aguarda você tocar em **Marcar como feito**.

Uma tarefa que você já resolveu por conta própria, como responder no Gmail ou no Slack, também é encerrada automaticamente. Uma resposta que diz que um arquivo está anexado, quando não está, não encerra a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example em vez de sam@acmecorp.example, a tarefa avisa claramente: “Esta pessoa não é Sam Lee.” Ela mostra o endereço verdadeiro da pessoa, nunca o nome que ela usou. Sua Machine confirma a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou uma resposta, mostra a etapa em **Aguardando:**. Ela fica recolhida em **Aguardando outras pessoas**, acima de Volta mais tarde, até uma mensagem nova trazê-la de volta. O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio dia do prazo se ele for mais tarde, ou na manhã seguinte quando o prazo já passou. Ela informa quem ainda está sendo aguardado.

Quando a tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem confirmar o resultado. Então, é encerrada automaticamente, com o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, a tarefa volta com a opção **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, diga no chat.

Antes de encerrar a tarefa, sua Machine confere o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa quando tudo corresponde e informa o que conferiu. Se houver alguma diferença, se a outra pessoa não tiver esperado sua aprovação ou se a sua parte de uma troca ainda estiver em aberto, a tarefa volta e explica o motivo.

Quando o resultado aparecer em uma página pública da Web mencionada nas mensagens, como um artigo que vai listar você, sua Machine acessa essa página na hora de cobrar a pessoa. Se o resultado estiver lá e não estivesse quando a tarefa começou a aguardar, ele também será conferido antes de a tarefa ser encerrada. Sua Machine só lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver chegado, sua Machine acessa a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com a indicação “Verificado” ou “Não foi possível abrir” e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas recentes apareçam primeiro depois de alguns dias fora. Novidade significa uma nova mensagem na tarefa ou uma ação sua, como uma mensagem no chat, uma edição ou um adiamento. Só abrir a tarefa não conta.

Tarefas urgentes, que vencem em breve ou que já têm um envio a caminho continuam em Para você. **Descartar tudo** marca todas as tarefas em Mais antigos como desnecessárias depois de uma confirmação, assim como **Não precisa** faz com uma tarefa por vez. Você pode usar **Desfazer**. Se uma tarefa receber uma novidade, ela volta para Para você.

Uma tarefa que ninguém tocou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, e você pode usar **Desfazer**. **Manter** mantém a tarefa e ela não pergunta novamente. Se não houver resposta por mais uma semana, ela é recolhida em Volta mais tarde, e deixa de ser contabilizada no ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem nada em aberto pode receber uma tarefa com uma próxima etapa específica, no máximo três vezes por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e deixa a lista vazia. Enquanto faz uma verificação, ela acorda e avisa. Se uma verificação falhar ou atrasar, a linha informa isso e mostra **Verificar agora**.

As opções **Todos**, **Trabalho** e **Pessoal**, no topo da barra lateral, mostram todas as tarefas ou só as de um tipo. Seu celular e computador mantêm a mesma seleção. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta a exibir tudo. Um alerta sobre a própria Machine, como uma parte que fica reiniciando, não é de Trabalho nem Pessoal e aparece apenas em Todos.

A linha no topo da lista também permite ir direto para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do seu último resumo da manhã ou do fim do dia e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 em aberto. Toque nela para ler o resumo novamente. Use **Copiar** para colá-lo onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica disponível em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que ainda está em aberto, em Trabalho e Pessoal ou apenas na categoria selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite trocar de projeto ou remover a tarefa do projeto. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para a outra área. O que ela pode ler e enviar também muda com ela. Use **Desfazer** na nota para mover a tarefa de volta.

Quando uma tarefa precisa estar na outra área para continuar e todas as mensagens relacionadas estão lá, ela muda de área e continua automaticamente. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar nessa opção. Uma tarefa criada por você sem escolher Trabalho ou Pessoal muda de área automaticamente quando encontra a categoria certa. Até lá, não aparece como Trabalho nem Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de que veio. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa. Uma tarefa sobre a sua vida pessoal, como uma mensagem da sua família enviada para o seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega a uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) relacionada ao trabalho, é Trabalho desde o início.

Uma tarefa que você mesmo moveu ou classificou sempre fica onde você colocou. Trabalho ou Pessoal determina onde a tarefa aparece e com quem é compartilhada, nunca para onde ela responde: a resposta sempre vai para a conversa original, mesmo depois de uma mudança de área, a menos que você escolha outra opção.

Mesmo sendo Pessoal, uma tarefa desse tipo responde pelo endereço de trabalho em que o e-mail chegou. Ela nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Quando duas ou mais tarefas estiverem aguardando, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista. Você vê cada rascunho completo, com as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Adiar** e **Pular**. No computador, Enter envia o que está na tela, `S` adia, `→` pula e Esc interrompe. O cabeçalho informa quanto tempo leva no seu ritmo, como “cerca de 2 min”.

No final, a lista mostra o que foi enviado ou encerrado e o que ainda está sendo preparado.

Uma tarefa que faz uma pergunta para você não entra na lista: ela precisa da sua resposta, não de um toque.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Ela verifica o que chegou quando há 40 mensagens aguardando ou quando a mensagem mais antiga de alguém está esperando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, dentro de uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas. As mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30 para deixar suas tarefas prontas antes do resumo da manhã. Em Conexões, a indicação das verificações diz “Pausadas durante a noite. Atualizadas às 06:30”. Se você clicar, digitar ou rolar no app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação imediatamente.

**Verificar agora** lê todas as fontes imediatamente. Se não houver nada em aberto, toque na linha da sua Machine para ver a opção, com **Detalhes**, que abre Verificações em Conexões. Se houver tarefas em aberto, a opção fica no topo da tela no computador. Uma linha curta aparece ali somente enquanto uma verificação está em andamento ou quando uma falhou ou está atrasada. Você também pode pedir isso no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que foi encontrado em todas as fontes consultadas, como “13 mensagens verificadas às 16:11 · nenhuma tarefa nova” ou “· 2 tarefas novas”. Ela se refere apenas àquela verificação: as tarefas que já estavam na sua lista continuam como estão. Quando uma tarefa nova precisa esperar o momento certo, como o resumo da manhã, a linha informa até quando: “1 tarefa aguardando até amanhã às 08:30”.

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte, quem escreveu, o assunto ou as primeiras palavras e a tarefa criada ou o motivo para não criar uma, como “Você estava em cópia; uma pessoa da equipe está respondendo” ou “A reunião já está marcada para quinta-feira”. Uma conversa não mostra motivo quando a verificação só encontrou um motivo vago. Toque em uma conversa para ler a mensagem e o que foi dito antes e depois dela.

As 10 primeiras aparecem de início. Toque abaixo delas para ver as demais. Um número depois do nome, como (3), mostra quantas mensagens novas aquele chat recebeu. Uma notificação do Android sobre uma mensagem que já está na lista aparece apenas uma vez. A linha fica visível por 12 horas após a verificação.

A contagem inclui apenas e-mails enviados para você. Suas respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os e-mails da The Machine para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

**Pedir mudanças** permite dizer o que precisa mudar: como fazer a tarefa ou, quando um rascunho estiver pronto, o que mudar nele. Se você começar a escrever e sair antes de terminar, o texto fica salvo para quando voltar. **Cancelar** descarta o texto.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, aparece junto dos outros botões quando há espaço para eles em uma linha. No celular, fica visível em uma tarefa pronta sem rascunho ou em uma que faz uma pergunta. Nos outros casos, fica no topo do menu **…**. A tarefa sai da lista na hora, e a mensagem mostra **Desfazer**. Deslize a mensagem para o lado ou arraste-a para fora com o mouse para encerrá-la antes. A alteração é mantida.

Para concluir a tarefa de outra forma, diga como no **Chat**. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não foi possível mudar alguma coisa, como a data de vencimento, ela avisa.

No menu **…**:

- **Passar…**: atribua a tarefa a alguém da equipe, a [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta com uma frequência definida](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir no chat, por exemplo: “Mude o nome para…”. O título escolhido por você é mantido.

**Reabrir** traz de volta uma tarefa encerrada. Ela também volta automaticamente quando acontece algo novo, como uma mensagem da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece na lista como nova. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você precisa pagar por conta própria, em qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento indicados na conta. Contas pagas automaticamente, como um débito automático ou uma cobrança em um cartão cadastrado, não viram tarefas. Quando um e-mail posterior confirma o pagamento, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só é importante até um horário específico, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** com a indicação “Não precisa mais”. **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou de um repasse para alguém aparecer como pronto, sua Machine verifica as conversas recentes que você teve com as pessoas envolvidas, inclusive em chats em grupo, e aguarda o Slack ler as mensagens. Se uma mensagem posterior mostrar que a tarefa já foi resolvida, como quando alguém foi solicitado e respondeu que sim, ela é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** fica bloqueado: “Não enviado: há uma mensagem nova na conversa”. A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Toque em **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda o plano, como uma festa que mudou de local ou uma reserva que foi cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda é necessária acompanha o novo plano. Uma tarefa sem nada a fazer vai para **Feito / descartado** com a indicação “Não precisa”. O chat informa “Atualizado:” e explica o motivo. **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais opções: **Pedir mudanças** e **Não precisa**. Ela também avisa que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez quando você usa o botão indicado ou toca em ×.

No seu primeiro dia, uma mensagem de boas-vindas aparece no topo de Tarefas e informa quem está esperando há mais tempo pela sua resposta. Essa resposta é preparada primeiro para estar pronta quando você chegar.

Cada tarefa começa com um título. A linha abaixo informa de quem se trata, a organização quando o assunto envolve uma (não apenas porque alguém trabalha lá), o projeto, se é Trabalho ou Pessoal e quando chegou. Toque no nome de alguém para abrir a página dessa pessoa no Graph.

Os nomes e as organizações mostram a foto ou o logotipo quando há um no Graph. Caso contrário, mostram as iniciais. Se o logotipo não puder ser lido em tamanho pequeno, como quando tem texto branco em um fundo transparente ou é uma marca nominativa larga, as iniciais também aparecem.

Às vezes, uma linha discreta informa o que não se sabe, como “Último contato por e-mail há 12 dias; nada desde então”. Ela aparece quando a última conversa com a pessoa é antiga ou está sem resposta, e indica canais que não estão conectados, como o WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a linha indica um canal que não está conectado, toque em **Conectar** ao lado para abrir essa conexão.

O título informa o que precisa ser feito e só muda quando isso também muda. Uma tarefa concluída mantém o título, com a forma como foi encerrada abaixo dele, como “Feito: Sam assinou na terça-feira”.

Uma linha discreta acima do rascunho indica a mensagem de origem e mostra o logotipo do serviço. Toque nela para ler a conversa. O rascunho mostra o logotipo do destino para você identificar de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho leva em conta uma sugestão de alguém em outro lugar, como uma mensagem de uma pessoa da equipe no Slack, uma linha informa isso, como “Com base na mensagem de Sam em #ops”. Toque nela para ler a mensagem. A linha desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens ficam à direita, como no app. A mensagem relacionada à tarefa é marcada como “Esta tarefa” e aparece aberta. **Mostrar mensagens anteriores** exibe mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo da mensagem.

Uma mensagem também abre da mesma forma na pesquisa, no Graph, nas respostas do Ask ou na última verificação, marcada como “Esta mensagem” ou “Mensagens novas”.

**Abrir no Gmail** abre o e-mail na conta do Gmail em que ele chegou. No Android, o e-mail abre no app Gmail, se estiver instalado.

**Detalhes** de um e-mail mostram apenas as informações que não aparecem no cabeçalho, como endereços completos em Cc, Bcc ou outro endereço para respostas. Se não houver mais informações, nada aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes de a conversa começar. O link da tarefa para a própria mensagem também abre essa visualização, com **Abrir no Slack** no fim.

**Detalhes** mostram o nome da tarefa, o projeto e a área (toque em um deles para mudar), sua última nota e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída continua compacta. A mensagem que deu origem a ela aparece em **Detalhes**.

Uma tarefa com a indicação “Aguardando” tem um link para sua última mensagem à pessoa, aquela cuja resposta você está esperando: “E-mail para Pat · ter”.

## Criar uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não selecionar **Trabalho** nem **Pessoal**, ela vai para a categoria correspondente ao assunto e às pessoas envolvidas. Ela também encontra o e-mail relacionado, mesmo que seja antigo.

Se você fechar a tarefa antes de adicioná-la, o texto e as opções ficam salvos para a próxima vez. Os arquivos não ficam salvos. Toque em **Descartar** na mensagem para removê-los.

- **Vence**: digite um dia ou horário, como “amanhã”, “sexta que vem”, “3 de nov.”, “14h” ou “daqui a 2 horas”. Você também pode usar seu próprio idioma. O ícone do calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta com uma frequência definida. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule as pessoas ou empresas relacionadas, até 5.
- Ícone de mensagem: anexe a mensagem relacionada, como um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra que The Machine tenha. Pesquise por texto ou remetente. Cada resultado mostra de onde veio, quem enviou e quando.
- **Arquivos**: toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o formulário. No celular, use a câmera ao lado para tirar uma foto. Você pode anexar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam anexados à tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho real.
