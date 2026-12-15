---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para você aprovar. Veja o que significa cada parte de uma tarefa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: c0eb7f4797d44259
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

Uma conversa de chat que você já respondeu, uma conversa de suporte que sua equipe está cuidando ou uma proposta que ninguém pediu geralmente não aparece na sua lista.

## Onde ficam as tarefas

A página **Tarefas** agrupa as tarefas:

- **Feito agora**: no topo, mostra uma última etapa que você confirmou, como um formulário ou problema, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e seu celular também recebe um aviso.
- **Para você**: tudo que está esperando por você, começando pelo que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a ação), **Precisa de você** (primeiro, você precisa decidir ou responder; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que é), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo de reunião ou do resumo diário, uma indicação de que é só para ler, sem nenhuma ação a fazer (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas que não têm novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [vão ser enviadas mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário em que foram concluídas, como "Concluída há 5 minutos". Tarefas que parecem já estar concluídas aparecem marcadas como **Parece feito**.

Às vezes, uma tarefa preparada tem uma observação curta sobre uma decisão da sua Machine, como o motivo de ela ter escolhido outro horário. Toque na observação para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm observações. Ela usa fontes da própria área da tarefa e não inclui fontes mantidas em privado.

Depois que você envia, uma observação curta informa para onde a tarefa foi, como "Enviada. Movida para Feito." ou "Enviada. Movida para Mais tarde até seg.". Uma resposta que apenas promete fazer o trabalho, como "Vou enviar até terça", mantém a tarefa aberta: "Enviada. Mantida aberta." **Abrir** leva você até ela. A pesquisa encontra tarefas pelo título ou pelo destinatário, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, os follow-ups de um quadro e, por fim, o restante. Em cada grupo, as mais recentes aparecem primeiro. Uma tarefa mantém sua posição enquanto sua Machine a prepara e quando ela é concluída. Só o marcador muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã aparece primeiro, e o restante fica em ordem da mais recente para a mais antiga. A barra lateral mantém a mesma ordem.

Depois do que vence em breve, aparecem as tarefas mais importantes. As que estão perdendo o sentido ficam por último. Sua Machine avalia isso com base no que já sabe: o quanto a tarefa importa, uma promessa que você fez, um prazo nesta semana, seu grau de proximidade com as pessoas e se esperar pode piorar a situação ou tornar a tarefa menos relevante. Não há nada para configurar nem custo extra de IA.

Com os [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes de outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um indício de que o trabalho foi concluído. Enquanto a tarefa continuar aberta, **Reabrir** coloca a tarefa de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que algo foi concluído, a tarefa é fechada automaticamente depois de um dia, e você pode usar **Desfazer**. Caso contrário, ela aguarda você tocar em **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi concluído antes da primeira notificação programada, a tarefa é fechada com **Desfazer**, e a notificação é cancelada.

Uma tarefa que só precisa de uma resposta é fechada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou no Slack. Só um emoji ou uma resposta dizendo que há um arquivo anexado quando não há nenhum não é suficiente para fechar a tarefa.

Quando uma mensagem vem de um endereço que só parece pertencer a alguém que você conhece, como sam@acme-corp.example em vez de sam@acmecorp.example, a tarefa deixa isso claro: "Esta pessoa não é Sam Lee." Ela mostra a pessoa pelo endereço dela, nunca pelo nome que usou. Sua Machine verifica a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda aguarda outra pessoa, como uma revisão ou resposta, mostra **Aguardando:** e a etapa pendente. Ela fica recolhida em **Aguardando outras pessoas**, acima de Volta mais tarde, até uma nova mensagem fazê-la voltar. O mesmo acontece depois que você envia uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio dia do prazo quando ele ainda é hoje, ou na manhã seguinte quando o prazo já passou. Ela informa quem ainda precisa responder.

Quando uma tarefa depende de um resultado entregue por outra pessoa, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não fecha a tarefa. Ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado e, então, fecha automaticamente com o resultado e **Desfazer**. Se nada chegar até a hora de cobrar, a tarefa volta com **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, diga isso no chat.

Antes de fechar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só fecha quando os dados correspondem e informa o que verificou. Se algo for diferente, se a outra pessoa não esperar sua aprovação ou se a sua parte da troca ainda estiver pendente, a tarefa volta e explica o motivo.

Quando a resposta já está em outra tarefa, como uma resposta a uma mensagem enviada, a tarefa que estava aguardando é fechada e aponta para a outra, com **Desfazer**, para que uma resposta corresponda a uma só tarefa.

Quando o resultado vai aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai listar você, sua Machine acessa a página na hora de cobrar a outra pessoa. Se o resultado aparecer na página e não aparecia quando a tarefa começou a aguardar, ela também é verificada antes de a tarefa ser fechada. Sua Machine apenas lê a página, como qualquer visitante faria, e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver chegado, sua Machine acessa a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as mais recentes apareçam primeiro quando você voltar depois de alguns dias. Não há novidades quando não chega nenhuma mensagem nova e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só olhar a tarefa não conta.

Tarefas urgentes, que vencem em breve ou que têm um envio em andamento continuam em Para você. O mesmo vale para tarefas importantes, que podem piorar se você esperar, que envolvem uma promessa sua ou que ajudam um objetivo, a menos que estejam perdendo o sentido. **Descartar tudo** marca todas as tarefas de Mais antigos como desnecessárias depois de uma confirmação, assim como **Não precisa** faz com uma tarefa de cada vez, com **Desfazer**. Se surgir algo novo em uma tarefa, ela volta para Para você.

Uma tarefa que ninguém tocou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** fecha a tarefa, com **Desfazer**. **Manter** mantém a tarefa, e ela não pergunta de novo. Se não houver resposta por mais uma semana, ela fica recolhida em Volta mais tarde, e deixa de ser contabilizada no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem tarefas abertas pode receber uma tarefa com uma próxima etapa específica, no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e a lista fica vazia. Enquanto verifica, ela acorda e avisa. Se uma verificação falhou ou está atrasada, a linha informa isso e mostra **Verificar agora**.

**Todos**, **Trabalho** e **Pessoal**, no topo da barra lateral, mostram todas as tarefas ou só as de um tipo. Seu celular e computador mostram a mesma seleção. Com Trabalho ou Pessoal selecionado, **Mostrar todas** volta para todas as tarefas. Um alerta sobre a própria Machine, como uma parte que fica reiniciando, não é de Trabalho nem Pessoal e aparece somente em Todos.

A linha no topo da lista também permite mudar diretamente para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o resumo mais recente da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque para ler o resumo novamente, com **Copiar** para colar onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica disponível em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, a linha mostra **Hoje até agora**: o que foi concluído hoje e o que ainda está aberto, tanto em Trabalho quanto em Pessoal, ou só na área selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite mudar o projeto ou removê-lo. Veja [Tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para a outra área. O que ela pode ler e enviar também muda. **Desfazer**, na mensagem, move a tarefa de volta.

Quando uma tarefa precisa da outra área para continuar e todas as mensagens de origem estão nela, a tarefa é movida automaticamente e continua. Caso contrário, ela mostra **Mover para Trabalho**, e nada é movido até você tocar nessa opção. Uma tarefa que você adicionou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine encontra a área certa. Até lá, ela não aparece em Trabalho nem em Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de origem. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você identificou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa, e uma tarefa sobre a sua vida pessoal, como uma mensagem da família para seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega por uma conta pessoal, como um cliente no WhatsApp, um pedido na sua caixa de e-mail pessoal ou uma [promessa](promises.md) relacionada ao trabalho, é de Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área sempre fica onde você a colocou. Trabalho ou Pessoal define onde ela aparece e com quem é compartilhada, mas nunca para onde ela responde. A resposta sempre vai para onde está a conversa, mesmo depois de uma mudança, a menos que você escolha outro jeito.

Mesmo sendo Pessoal, a tarefa responde pelo endereço de trabalho em que o e-mail chegou. Ela nunca aparece em um Fleet de Trabalho nem no Graph da equipe.

Quando há duas ou mais tarefas aguardando, **Percorrer**, no cabeçalho de Para você, mostra uma de cada vez, na ordem da lista, com o rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar** e **Pular**.

**Feito** marca a tarefa como concluída e segue para a próxima, com Desfazer. No computador, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como concluída, `S` adia, `→` pula e Esc encerra. O botão mostra quanto tempo as tarefas levam no seu ritmo, como "2 min". Nada é enviado até você aprovar.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. A tarefa mostra **Reescrevendo…** e suas palavras. Pressione Enter para seguir enquanto o texto é reescrito. Quando o novo rascunho estiver pronto, ele volta ao fim da sequência, marcado como **Novo rascunho**.

Se aparecer uma edição sugerida abaixo da caixa, toque nela para pedir essa mudança imediatamente.

Uma tarefa que faz uma pergunta também aparece na sequência: **Responder** permite responder. Tarefas que ainda estão sendo preparadas entram assim que ficarem prontas. No fim, a sequência contabiliza o que foi enviado ou fechado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, dia e noite. Novas mensagens do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica as mensagens recebidas quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está esperando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas. As mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Verificações, em Conexões, aparece "Pausadas durante a noite, serão atualizadas às 06:30". Se você clicar, digitar ou rolar o app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre faz uma verificação imediata.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas abertas, toque na linha da sua Machine para ver **Detalhes**, que abre Verificações em Conexões. Se houver tarefas abertas, toque em **Verificado às 10:03**, no topo: a tela mostra o que a última verificação leu e o que aconteceu, com **Verificar agora**. Esse espaço também informa quando uma verificação está em andamento, falhou ou está atrasada. Você também pode perguntar no chat.

LinkedIn, X e Salesflare têm seu próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que foi encontrado em todas as fontes consultadas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". A linha se refere somente àquela verificação. As tarefas que já estavam na sua lista continuam como estão. Quando uma tarefa nova aguarda um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa aguardando até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone do serviço de origem: quem escreveu, o assunto ou as primeiras palavras e a nova tarefa ou o motivo de não ter sido necessário fazer nada, como "Você estava em cc, alguém da equipe está respondendo" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação só encontrou um motivo vago. Toque em uma para ler a mensagem e o que foi dito antes e depois dela.

As 10 primeiras aparecem na tela. Toque abaixo delas para ver o restante. Um número depois de um nome, como (3), indica quantas mensagens novas aquele chat tem. Uma notificação do Android sobre uma mensagem que já aparece na lista é exibida uma só vez. A linha fica visível por 12 horas depois da verificação.

A contagem inclui somente os e-mails enviados para você. Suas respostas são lidas para dar contexto e registrar promessas, mas não contam como e-mails novos. Os e-mails que a própria Machine envia para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem aparecem na lista. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra para onde vai uma mensagem de chat. Se for um grupo, isso aparece primeiro, com o nome e o número de pessoas, como "Grupo do WhatsApp · Equipe · 5 pessoas". Em uma conversa do Slack em um canal, o canal aparece em **Onde**. Em um chat privado, aparece a pessoa.

Quando uma tarefa está vinculada a uma conversa da [Caixa de entrada](inbox.md), adiá-la também adia a conversa. Marcar como concluída a última tarefa aberta também conclui a conversa. Reabrir ou deixar de adiar a tarefa faz a conversa voltar.

**Pedir mudanças** permite explicar o que mudar: como fazer a tarefa ou, quando um rascunho estiver pronto, o que mudar nele. Se você deixar o texto pela metade, ele estará lá quando voltar. **Cancelar** descarta o texto.

Um rascunho preparado pode mostrar **Outra abordagem** abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Veja em [Fazer](do-it.md) como usar o segundo rascunho ou pedir uma edição.

**Marcar como feito** significa que a tarefa foi resolvida. No computador, essa opção aparece junto com os outros botões quando cabe em uma linha. No celular, fica visível em uma tarefa pronta sem rascunho ou que faz uma pergunta. Nos outros casos, fica no topo de **…**. A tarefa sai da lista imediatamente, com **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste-a para fora com o mouse para fechá-la antes. A mudança é mantida.

Você resolveu a tarefa em outro lugar, como respondendo no Gmail ou Slack ou participando de uma reunião? Durante um dia depois de **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seu e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas de que você participou, nas contas de Trabalho ou Pessoal correspondentes. Isso não aparece na tarefa. Faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa associação.

Para concluir de outro jeito, diga isso no **Chat** da tarefa. A resposta informa somente o que mudou, como o adiamento e até quando. Se algo não puder ser mudado, como a data de vencimento, ela avisa.

Em **…**:

- **Passar…**: atribua a tarefa a alguém da equipe, ao [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta periodicamente](recurring.md).
- **Não precisa**: a tarefa desaparece. Opcionalmente, escolha um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir isso no chat, por exemplo: "Renomeie para…". O título escolhido é mantido.

**Reabrir** traz de volta uma tarefa fechada. Ela também volta automaticamente quando algo novo acontece, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece na lista como nova. O chat continua de onde parou, mesmo depois de várias semanas.

Uma conta que você precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como um débito automático ou um cartão cadastrado, não viram tarefas. Quando um e-mail posterior confirma o pagamento, como uma mensagem de quem enviou a conta confirmando que recebeu, a tarefa fecha automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só fazia sentido até um horário específico, como uma confirmação antes de uma reunião, fecha automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não precisa mais". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou repasse para outra pessoa aparecer como pronto, sua Machine verifica seus chats recentes com as pessoas envolvidas, inclusive conversas em grupo, e aguarda o Slack ler as mensagens. Se uma mensagem posterior mostrar que a tarefa já foi concluída, por exemplo, porque a pessoa recebeu o pedido e confirmou, a tarefa fecha automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** pausa o envio: "Não enviado: há uma mensagem nova na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Toque em **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda o plano, como uma festa que mudou de local ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda é necessária acompanha o novo plano. Se não houver mais nada a fazer, ela vai para **Feito / descartado** como "Não precisa", o chat mostra "Atualizado:" e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas suas primeiras tarefas, uma dica curta mostra as ações principais: **Pedir mudanças** e **Não precisa**, além de informar que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez quando você usa o botão ou toca em ×.

No seu primeiro dia, uma mensagem de boas-vindas aparece no topo de Tarefas e informa quem está esperando há mais tempo pela sua resposta. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem se trata, a organização quando o assunto é uma organização (não só porque alguém trabalha nela), o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

Se o Graph tiver uma foto ou um logotipo, o nome e a organização mostram essa imagem. Caso contrário, aparecem as iniciais. Se o logotipo não ficar legível em tamanho pequeno, como um logotipo branco em fundo transparente ou uma marca muito larga, também aparecem as iniciais.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail; nada desde então". Ela aparece quando a última conversa com a pessoa é antiga ou não foi respondida, e indica canais que não estão conectados, como o WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, toque em Conectar ao lado dele para abrir essa conexão.

O título informa o que precisa ser feito e só muda quando isso também muda. Uma tarefa concluída mantém o título e mostra abaixo como foi concluída, como "Concluída: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta identifica a mensagem de origem e mostra o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada. Um chat abre como uma conversa que você pode responder diretamente, com a caixa para digitar. Um e-mail abre na conversa, com **Responder** abaixo. O rascunho mostra o logotipo do destino para você ver de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho se baseia na opinião de alguém em outro lugar, como a sugestão de uma pessoa da equipe no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Uma conversa (Slack, WhatsApp, Telegram, Intercom…) aparece inteira, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens ficam à direita, como no app.

As mensagens relacionadas à tarefa aparecem marcadas como "Esta tarefa" e ficam abertas, em um chat ou em uma conversa de e-mail. **Mostrar mensagens anteriores**, ou rolar para cima, mostra mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo dele. **Voltar para a tarefa**, no menu **⋮** e marcado com uma seta para trás, fecha a conversa e mostra a tarefa.

Em uma conversa de e-mail ou WhatsApp, use o clipe, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a conversa na mesma mensagem. Use o botão Voltar do navegador para voltar à tarefa.

Em um e-mail de texto simples, as mensagens anteriores citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Você pode ler e percorrer um e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem abre da mesma forma na pesquisa, no Graph, nas respostas do Ask ou na última verificação, marcada como "Esta mensagem" (ou "Mensagens novas").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, o e-mail abre no app Gmail se você o tiver instalado.

**Detalhes** de um e-mail mostra apenas informações que não aparecem no cabeçalho, como os endereços completos de Cc, Bcc ou um endereço diferente para respostas. Se não houver nada a acrescentar, essa seção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes de a conversa começar. **Abrir no Slack** ou o app da própria mensagem fica no menu **⋮**.

**Detalhes** mostram o nome, o projeto e a área da tarefa (toque em um deles para alterar), sua última observação e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída continua compacta. A mensagem de origem fica em **Detalhes**.

Uma tarefa de "Aguardando" traz um link para sua última mensagem para a outra pessoa, aquela pela qual você está esperando: "E-mail para Pat · ter".

## Criar uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, em **+** no celular ou com `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, ela vai para a área certa com base em quem e no que ela trata. A tarefa também encontra o e-mail ao qual ela dá follow-up, mesmo que seja antigo.

Feche a tarefa antes de adicionar outra para que o texto e as escolhas continuem lá na próxima vez. Os arquivos não são mantidos. **Descartar** na mensagem os remove.

- **Prazo**: digite um dia ou horário, como "amanhã", "sexta que vem", "3 nov", "14h" ou "daqui a 2 horas", inclusive no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta periodicamente. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule as pessoas ou empresas relacionadas à tarefa, até 5.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa, como um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem disponível na The Machine. Pesquise por texto ou remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado tira uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche os dados da tarefa a partir de um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho real.
