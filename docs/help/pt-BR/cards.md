---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para sua aprovação. Veja o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 175705e6ca77ddb6
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

## Onde ficam as tarefas

A página **Tarefas** agrupa tudo:

- **Feito agora**: no topo, mostra a última etapa que você confirmou, como um formulário ou problema, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia. Seu celular também avisa.
- **Para você**: tudo que está esperando por você, começando pelo que vence até amanhã. Cada tarefa indica se está **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a ação), **Precisa de você** (é preciso decidir ou responder antes; se o trabalho não puder continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo para uma reunião ou do resumo diário, mostra que é só para ler, sem nenhuma ação (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas que não recebem novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cuja próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta a **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, começando pela mais recente, com o horário de conclusão, como "Feito há 5 minutos". Tarefas que parecem já estar concluídas recebem a marca **Parece feito**.

Às vezes, uma tarefa preparada tem uma breve observação sobre uma decisão da sua Machine, como o motivo de ter escolhido outro horário. Toque na observação para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm observação. Sua Machine usa fontes da área da própria tarefa e não inclui fontes mantidas em sigilo.

Depois que você envia, uma breve observação informa para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Uma resposta que só promete fazer o trabalho, como "Envio até terça-feira", mantém a tarefa aberta: "Enviado. Mantido aberto." **Abrir** leva você até a tarefa. A pesquisa encontra tarefas pelo título ou pelo destinatário, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, os follow-ups de um quadro e, por fim, o restante. Em cada grupo, as mais recentes aparecem primeiro. A tarefa mantém a posição enquanto sua Machine a prepara e depois que é concluída. Só o status muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã aparece primeiro; o restante vem das tarefas mais recentes para as mais antigas. A barra lateral mantém a mesma ordem.

Logo depois do que vence em breve, aparecem as tarefas mais importantes. As que estão perdendo o sentido ficam por último. Sua Machine avalia isso com base no que já sabe: a importância, uma promessa que você fez, um prazo nesta semana, sua proximidade com as pessoas e se esperar pode piorar a situação ou tornar a tarefa menos relevante. Não é preciso configurar nada nem há custo extra de IA.

Com [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um indício de que o trabalho foi concluído. Enquanto a tarefa estiver aberta, **Reabrir** coloca ela de volta na sua lista e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que o trabalho foi concluído, a tarefa é encerrada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, ela espera você tocar em **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi feito antes do primeiro aviso programado, a tarefa é encerrada com a opção **Desfazer** e o aviso é cancelado.

Uma tarefa que você já resolveu, como ao responder no Gmail ou no Slack, também é encerrada automaticamente. Uma resposta que diz que um arquivo está anexado quando não está não encerra a tarefa.

Se uma mensagem vier de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example em vez de sam@acmecorp.example, a tarefa deixa isso claro: "Esta pessoa não é Sam Lee." A pessoa aparece pelo próprio endereço, nunca pelo nome que usou. Sua Machine confirma a mensagem com a pessoa do endereço que você já conhece, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou resposta, indica essa etapa em **Aguardando:**. Ela fica recolhida em **Aguardando outras pessoas**, acima de Volta mais tarde, até uma nova mensagem fazê-la voltar. O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio prazo se ele for mais tarde naquele dia ou na manhã seguinte quando o prazo já tiver passado. Ela informa quem ainda precisa responder.

Quando a tarefa depende de um resultado que outra pessoa precisa entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Então, é encerrada automaticamente com o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, a tarefa volta com **Escreva um lembrete curto** no chat. Para mudar o que conta como conclusão, fale com sua Machine no chat.

Antes de encerrar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa quando tudo confere e informa o que verificou. Se algo for diferente, se a pessoa não tiver esperado sua aprovação ou se a sua parte de uma troca ainda estiver pendente, a tarefa volta e explica o motivo.

Quando a resposta já está em outra tarefa, como uma resposta que você está aguardando, a tarefa que estava esperando é encerrada e aponta para a outra, com a opção **Desfazer**. Assim, uma resposta gera só uma tarefa.

Quando o resultado deve aparecer em uma página pública da internet mencionada nas mensagens, como um artigo que vai listar seu nome, sua Machine acessa a página na hora de cobrar a pessoa. Se o resultado aparecer lá e não aparecia quando a tarefa começou a aguardar, sua Machine confere a página da mesma forma antes de encerrar a tarefa. Ela só lê a página como qualquer visitante faria e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver chegado, sua Machine acessa a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com a informação "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as recentes apareçam primeiro quando você voltar depois de alguns dias. Não há novidades quando não chega uma nova mensagem e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só olhar para ela não conta.

Tarefas urgentes, que vencem em breve ou que têm um envio a caminho continuam em Para você. O mesmo vale para as importantes, as que pioram com a espera, as que você prometeu fazer e as que ajudam um objetivo, a menos que estejam perdendo o sentido. **Descartar tudo** marca como desnecessárias todas as tarefas de Mais antigos, depois de uma confirmação, assim como **Não precisa** faz com uma tarefa por vez. Você pode **Desfazer**. Qualquer novidade em uma delas faz com que volte para Para você.

Uma tarefa sem atividade por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa e permite **Desfazer**. **Manter** mantém a tarefa e ela não pergunta de novo. Se você não responder por mais uma semana, a tarefa vai para Volta mais tarde e deixa de ser contabilizada no ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma nova mensagem faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem tarefas abertas pode receber uma tarefa com uma próxima etapa específica, até três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e mostra uma lista vazia. Enquanto verifica, ela desperta e avisa. Se uma verificação falhar ou atrasar, a mensagem informa isso e mostra **Verificar agora**.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou apenas um tipo. Seu celular e computador mostram a mesma opção. Quando Trabalho ou Pessoal estiver selecionado, **Mostrar todas** volta para a lista completa. Um alerta sobre a própria Machine, como uma parte que fica reiniciando, não é de Trabalho nem Pessoal. Ele aparece apenas em Todos.

A linha no topo da lista também permite ir direto para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o resumo mais recente da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo de novo. Use **Copiar** para colar onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica disponível em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, a linha mostra **Hoje até agora**: o que foi concluído hoje e o que continua aberto, em Trabalho e Pessoal ou apenas na opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite mudar o projeto ou removê-lo. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para a outra área. O que ela pode ler e enviar também muda com ela. Use **Desfazer** na observação para mover a tarefa de volta.

Quando uma tarefa precisa da outra área para continuar e todas as mensagens que a originaram estão lá, ela é movida automaticamente para essa área e continua. Caso contrário, a tarefa mostra **Mover para Trabalho** e nada muda até você tocar nessa opção. Uma tarefa criada por você sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine descobre onde ela pertence. Até lá, não aparece como Trabalho nem Pessoal e fica privada.

Uma tarefa sempre pode ler as mensagens que a originaram. Se precisar de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de entrada de trabalho que você marcou como Pessoal conta como Pessoal. Os e-mails de outras empresas suas vão para as tarefas da empresa correspondente. Já uma tarefa sobre sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega por uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) sobre trabalho, é Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área sempre fica onde você deixou. Trabalho ou Pessoal determina onde a tarefa aparece e com quem é compartilhada, nunca onde ela responde: a resposta sempre vai para a conversa original, mesmo depois de uma mudança, a menos que você escolha outro caminho.

Mesmo sendo Pessoal, uma tarefa desse tipo responde pelo endereço de trabalho em que o e-mail chegou e nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Quando há duas ou mais tarefas esperando, **Percorrer**, no cabeçalho de Para você, permite revisar cada uma em sequência, na ordem da lista. Você vê cada rascunho completo e pode usar **Enviar**, **Fazer**, **Pedir mudanças**, **Feito**, **Adiar** ou **Pular**.

Feito marca a tarefa como concluída e segue para a próxima, com a opção Desfazer. No computador, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como concluída, `S` adia, `→` pula e Esc encerra a revisão. O cabeçalho informa quanto tempo isso leva no seu ritmo, como "cerca de 2 min".

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. A tarefa mostra **Reescrevendo…** com as suas palavras. Pressione Enter para avançar enquanto ela é reescrita. Quando o novo rascunho estiver pronto, ele volta no fim da sequência, com a marca **Novo rascunho**.

Se houver uma sugestão de edição abaixo da caixa, toque nela para pedir essa mudança na hora.

Uma tarefa que faz uma pergunta para você também entra na sequência: **Responder** envia sua resposta. Tarefas que ainda estão sendo preparadas entram quando ficam prontas. No fim, aparece o total enviado ou encerrado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, de dia e de noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Sua Machine verifica as mensagens recebidas quando houver 40 mensagens ou quando a mensagem mais antiga de alguém tiver esperado 15 minutos. Boletins informativos, notificações e recibos entram na próxima verificação, dentro de uma hora.

À noite, das 00:00 às 06:30, as verificações são pausadas. As mensagens novas ainda são lidas e guardadas, mas só são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, a seção Verificações mostra "Pausadas durante a noite. Atualização às 06:30". Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa à noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação imediatamente.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas abertas, toque na linha da sua Machine para ver essa opção e **Detalhes**, que abre a seção Verificações em Conexões. Quando há tarefas abertas, a opção aparece no topo da tela no computador. Uma linha breve aparece ali apenas enquanto uma verificação está em andamento ou quando alguma falhou ou atrasou. Você também pode pedir isso no chat.

LinkedIn, X e Salesflare têm seu próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que encontrou em todas as fontes consultadas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 novas tarefas". Ela mostra apenas o resultado dessa verificação. As tarefas que já estavam na sua lista continuam como estavam. Quando uma nova tarefa fica esperando pelo momento certo, como o resumo da manhã, a linha informa até quando: "1 tarefa adiada até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação com o ícone da fonte. Você verá quem escreveu, o assunto ou as primeiras palavras, além da tarefa criada ou do motivo para não criar uma, como "Você só estava em cópia, uma pessoa da equipe vai responder" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação encontrou apenas um motivo vago. Toque em uma conversa para ler a mensagem e o que foi dito ao redor dela.

As 10 primeiras aparecem na lista. Toque abaixo delas para ver o restante. Um número ao lado de um nome, como (3), indica quantas mensagens novas esse chat tem. Uma notificação do Android sobre uma mensagem que já está na lista aparece só uma vez. A linha fica visível por 12 horas após a verificação.

A contagem inclui apenas os e-mails recebidos por você. Suas respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os e-mails da própria The Machine, como o resumo da manhã ou um aviso de correção, nunca são lidos nem aparecem na lista. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Quando uma tarefa está vinculada a uma conversa da [Caixa de entrada](inbox.md), adiá-la também adia a conversa. Marcar a última tarefa aberta como concluída também conclui a conversa. Reabrir ou deixar de adiar a tarefa faz a conversa voltar.

**Pedir mudanças** indica o que precisa mudar: como fazer a tarefa ou, quando um rascunho estiver pronto, o que mudar nele. Se você deixar o texto pela metade, ele estará lá quando voltar. **Cancelar** apaga o texto.

Um rascunho preparado pode mostrar **Outra abordagem** abaixo dele. Abra essa opção para ler o segundo rascunho ou mantenha o primeiro. Veja [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, essa opção fica junto dos outros botões quando cabe em uma linha. No celular, aparece à vista em uma tarefa pronta sem rascunho ou em uma tarefa que faz uma pergunta. Caso contrário, fica no topo de **…**. A tarefa sai da lista imediatamente e a mensagem mostra **Desfazer**. Arraste a mensagem para longe com o dedo ou com o mouse para fechá-la antes. A mudança continua valendo.

Você resolveu por outro caminho, como responder no Gmail ou no Slack ou participar de uma reunião? Durante um dia depois de **Marcar como feito**, sua Machine vincula à tarefa o que você fez em outro lugar: seu e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas da qual você participou, nas contas da área de Trabalho ou Pessoal da tarefa. Isso não aparece na tarefa. Faz parte da sua [exportação de dados](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa informação.

Para resolver a tarefa de outro jeito, diga como no **Chat**. A resposta da sua Machine menciona apenas o que mudou, como o adiamento e até quando. Se ela não puder mudar algo, como a data de vencimento, vai avisar.

Em **…**:

- **Passar…**: encaminhe a tarefa para alguém da equipe, para o [Claude Code ou Codex](hand-to-agent.md) ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta periodicamente](recurring.md).
- **Não precisa**: a tarefa é removida. Se quiser, escolha um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir isso no chat dela, por exemplo: "Renomeie para…". O título fica como você escolheu.

**Reabrir** traz de volta uma tarefa encerrada. Ela também pode voltar sozinha quando algo novo acontece, como uma nova mensagem da outra pessoa, mas não quando você responde. Quando volta, mostra quando isso aconteceu e aparece como nova na lista. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar se transforma em uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta, seja qual for o país. Contas pagas automaticamente, como por débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior mostra que a conta foi paga, como uma confirmação do remetente, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só importa até um horário definido, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** com o status "Não é mais necessário". **Desfazer** traz a tarefa de volta por um dia.

Antes que uma mensagem ou tarefa encaminhada para outra pessoa apareça como pronta, sua Machine verifica as conversas recentes que você teve com as pessoas envolvidas, inclusive os chats em grupo, e aguarda o Slack ler as mensagens. Quando uma mensagem posterior mostra que a tarefa já foi resolvida, como quando alguém foi consultado e confirmou, ela é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois da criação do rascunho, **Enviar** fica bloqueado: "Não enviado: nova mensagem na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Pressione **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa transferida para outro local ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda importa acompanha os novos planos. Se não houver mais nada a fazer, ela vai para **Feito / descartado** como "Não precisa". O chat mostra "Atualizado:" e explica o motivo. **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica rápida mostra as principais ações: **Pedir mudanças** e **Não precisa**. Ela também explica que nada é enviado até você pressionar **Enviar**. A dica desaparece de vez quando você usa o botão correspondente ou toca em ×.

No seu primeiro dia, uma mensagem no topo de Tarefas dá as boas-vindas e informa quem está esperando há mais tempo pela sua resposta. Essa resposta é preparada primeiro para estar pronta quando você chegar.

Cada tarefa começa com um título. A linha abaixo informa de quem se trata, a organização quando o assunto for sobre ela (não apenas porque alguém trabalha lá), o projeto, se é de Trabalho ou Pessoal e quando chegou. Toque em um nome para abrir a página da pessoa no Graph.

O nome e a organização mostram a foto ou o logotipo, se houver no Graph. Caso contrário, mostram as iniciais. Se o logotipo não ficar legível em tamanho pequeno, como um logo branco sobre fundo transparente ou uma marca muito larga, também aparecem as iniciais.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail. Nada desde então." Ela aparece quando a última conversa com a pessoa já faz tempo ou ainda não teve resposta. Também informa quais canais não estão conectados, como o WhatsApp. Sua Machine diz o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, **Conectar** ao lado dele abre essa conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título e mostra abaixo como terminou, como "Concluído: Sam assinou na terça-feira".

Uma linha discreta acima do rascunho indica a mensagem de origem e mostra o logo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada. Um chat abre como conversa, com uma caixa para digitar uma resposta. Um e-mail abre como uma conversa com **Responder** abaixo. O rascunho mostra o logo do serviço para onde vai, assim você vê de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho usa informações que alguém enviou em outro lugar, como a sugestão de uma pessoa da equipe no Slack, uma linha explica isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. A linha desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores à que originou a tarefa e as respostas posteriores. No WhatsApp, Telegram e Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa aparecem marcadas como "Esta tarefa" e ficam visíveis no chat e na conversa de e-mail. **Mostrar mensagens anteriores** ou rolar para cima mostra mensagens mais antigas. Um e-mail mostra o restante da conversa recolhido acima e abaixo dele. **Voltar para a tarefa**, identificado por uma seta para trás no menu **⋮**, fecha a conversa e mostra a tarefa.

Em uma conversa de e-mail ou WhatsApp, use o clipe, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na sua Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a conversa na mesma mensagem. Use o botão Voltar do navegador para retornar à tarefa.

Em um e-mail de texto simples, as mensagens anteriores citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque nessa opção para vê-las. Links e endereços aparecem como links, nunca como texto puro `<mailto:…>`.

Leia e percorra o e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber como ver títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem abre da mesma forma na pesquisa, no Graph, nas respostas do Ask ou na última verificação. Ela aparece marcada como "Esta mensagem" ou "Novas mensagens".

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, abre no app Gmail, se você tiver instalado.

**Detalhes** de um e-mail mostram apenas o que não aparece no cabeçalho, como endereços completos em Cc, Bcc ou outro endereço para resposta. Se não houver mais informações, essa seção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou abrir no app correspondente à mensagem fica disponível no menu **⋮**.

**Detalhes** mostram o nome, o projeto e a área da tarefa (toque em um item para mudar), sua última observação e o resultado de um agente de programação. Toque no título para abrir o chat. Uma tarefa concluída fica resumida. A mensagem que a originou aparece em **Detalhes**.

Uma tarefa com status "Aguardando" traz um link para sua última mensagem para a outra pessoa, aquela cuja resposta você está esperando: "E-mail para Pat · ter".

## Criar uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** nem **Pessoal**, a tarefa vai para a área correspondente, de acordo com quem e com o que ela se relaciona. Sua Machine também encontra o e-mail ao qual ela dá follow-up, mesmo que seja antigo.

Feche a janela antes de adicionar a tarefa para manter o texto e as opções escolhidas na próxima vez. Os arquivos não ficam salvos. **Descartar** na mensagem remove tudo.

- **Prazo**: digite um dia ou horário, como "amanhã", "sexta que vem", "3 de nov", "14h" ou "daqui a 2 horas". Você também pode escrever no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta periodicamente. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule as pessoas ou empresas relacionadas à tarefa, até 5.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa. Pode ser um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que a The Machine tenha. Pesquise por texto ou remetente. Cada resultado mostra de onde veio, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado tira uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam com a tarefa e sua Machine os lê enquanto trabalha nela. Só os arquivos já bastam: sua Machine preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como imagem pequena. Toque nela para vê-la em tamanho real.
