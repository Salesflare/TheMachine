---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para sua aprovação. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 3e651ce2a1df592a
---
Sua Machine lê tudo o que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

Uma conversa de chat que você já respondeu, uma conversa com o suporte que sua equipe está resolvendo ou uma proposta que ninguém pediu geralmente não aparece na sua lista.

## Onde ficam as tarefas

A página **Tarefas** organiza suas tarefas:

- **Feito agora**: no topo, aparece uma última etapa que você confirmou, como o envio de um formulário ou a resolução de um problema enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo o que está esperando por você, com o que vence até amanhã primeiro. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (ela precisa da sua decisão ou resposta antes; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo para uma reunião ou do resumo diário, uma linha informando que é só para ler, sem nenhuma ação (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas, sem novidades há uma semana (mais abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (mais abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [serão enviadas mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (mais abaixo).
- **Promessas**: o que você prometeu e o que prometeram a você. Consulte [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente à mais antiga, com o horário de conclusão, como "Feito há 5 minutos". As tarefas que parecem já estar concluídas são marcadas como **Parece feito**.

Às vezes, uma tarefa preparada tem uma nota curta sobre uma decisão da sua Machine, como o motivo de ela ter escolhido outro horário. Toque na nota para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm notas. Ela usa fontes da área da própria tarefa e não inclui fontes mantidas em sigilo.

Depois que você envia algo, uma nota curta informa para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Uma resposta que só promete fazer o trabalho, como "Vou enviar até terça-feira", mantém a tarefa aberta: "Enviado. Mantido em aberto." **Abrir** leva você até ela. A pesquisa encontra uma tarefa pelo título ou pela pessoa para quem foi enviada, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas da sua Fleet, os follow-ups de um quadro e, por fim, o restante. Dentro de cada grupo, a mais recente vem primeiro. Uma tarefa mantém sua posição enquanto sua Machine a prepara e quando é concluída: só o status muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã aparece primeiro, e o restante vem da tarefa mais recente à mais antiga. A barra lateral mantém a mesma ordem.

Depois do que vence em breve, aparecem as tarefas mais importantes. As que estão perdendo a relevância ficam no fim. Sua Machine avalia isso com base no que já sabe: a importância, uma promessa que você fez, um prazo nesta semana, sua proximidade com as pessoas e se a espera piora a situação ou torna a tarefa menos relevante. Não é preciso configurar nada e não há custo extra de IA.

Com os [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes de outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um sinal de que o trabalho foi concluído. Enquanto a tarefa ainda estiver aberta, **Reabrir** coloca ela de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que algo foi concluído, a tarefa é fechada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, ela aguarda você usar **Marcar como feito**.

Se uma mensagem indicar que o trabalho foi concluído antes da primeira notificação programada, a tarefa será fechada com a opção **Desfazer** e a notificação será cancelada.

Uma tarefa que só precisa de uma resposta é fechada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou Slack. Só um emoji ou uma resposta dizendo que há um arquivo anexado quando não há nenhum não fecha a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example em vez de sam@acmecorp.example, a tarefa informa isso claramente: "Esta pessoa não é Sam Lee." Ela identifica a pessoa pelo próprio endereço, nunca pelo nome que usou. Sua Machine confirma se a mensagem é legítima com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda está aguardando outra pessoa, como uma revisão ou resposta, mostra **Aguardando:** e a etapa pendente. Ela fica em **Aguardando outras pessoas**, recolhida acima de Volta mais tarde, até uma nova mensagem reativá-la.

O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, na hora do prazo quando ele é mais tarde no mesmo dia ou na manhã seguinte quando o prazo já passou. Ela informa quem ainda precisa responder, e o botão passa a ser **Escreva uma mensagem de lembrete**: um rascunho curto para você revisar e enviar. O resumo anterior fica em **Detalhes**.

Quando a tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra **Concluído quando**. Enviar a sua parte não fecha a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem confirmar o resultado. Depois, fecha automaticamente com o resultado e a opção **Desfazer**. Se ninguém enviar o resultado até a hora de cobrar, a tarefa volta com **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, fale com sua Machine no chat.

Antes de fechar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só fecha quando tudo corresponde e informa o que verificou. Se algo for diferente, se não pedirem sua aprovação ou se a sua parte de uma troca ainda estiver pendente, a tarefa volta e explica o motivo.

Quando a resposta já está em outra tarefa, como uma resposta que você estava aguardando, a tarefa que estava esperando é fechada e aponta para a outra, com a opção **Desfazer**. Assim, uma resposta gera uma só tarefa.

Quando o resultado aparece em uma página pública da web mencionada nas mensagens, como um artigo que vai listar você, sua Machine acessa a página na hora de cobrar a outra pessoa. Se o resultado estiver lá e não estava quando a tarefa começou a aguardar, ela faz a mesma verificação antes de fechar a tarefa. Sua Machine só lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado não estiver na página e o prazo ainda não tiver chegado, sua Machine acessa a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as mais recentes apareçam primeiro depois de alguns dias fora. Não há novidades quando não chega nenhuma mensagem nova e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só olhar a tarefa não conta.

Tarefas urgentes, que vencem em breve ou têm um envio em andamento continuam em Para você. O mesmo vale para as importantes, as que pioram com a espera, as que você prometeu fazer e as que ajudam um objetivo, a menos que estejam perdendo a relevância. **Descartar tudo** marca todas as tarefas de Mais antigos como não necessárias, após uma confirmação. Você também pode usar **Não precisa** para fazer isso em uma tarefa de cada vez. Em ambos os casos, há a opção **Desfazer**. Uma novidade em uma tarefa a leva de volta para Para você.

Uma tarefa sem atividade por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** fecha a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa e ela não pergunta de novo. Se não houver resposta por mais uma semana, a tarefa fica recolhida em Volta mais tarde, e ela deixa de ser contada no ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma nova mensagem faz com que ela volte.

Uma vez por semana, um projeto parado, sem tarefas abertas, pode receber uma tarefa com uma próxima etapa específica. São no máximo três por semana. Consulte [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e a lista fica vazia. Enquanto verifica, ela acorda e avisa. Se uma verificação falhar ou atrasar, a linha informa isso e mostra **Verificar agora**.

**Todos**, **Trabalho** e **Pessoal**, no topo da barra lateral, mostram todas as tarefas ou só um tipo. Seu celular e computador mostram a mesma opção. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta a exibir tudo. Um alerta sobre a própria Machine, como uma parte que continua reiniciando, não é de Trabalho nem Pessoal e aparece somente em Todos.

A linha no topo da lista também permite alternar direto para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do seu último resumo da manhã ou do fim do dia e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo de novo, com **Copiar** para colar em qualquer lugar. Depois que você abrir o resumo ou tocar no **×**, ele fica disponível em todos os seus dispositivos até o próximo resumo.

Quando mais de três itens extras aparecem ali, como o resumo, as etapas de configuração, uma conquista, uma oferta ou Feito agora, eles ficam reunidos em uma linha com seus nomes, começando pelo que mais precisa de você. Toque em um nome para abrir aquele item ou em **Todos** com o número ao lado para abrir todos, inclusive os que não couberam na linha. Três itens ou menos aparecem normalmente. Um limite de uso, **Precisa de você** e outros avisos nunca ficam recolhidos.

Sem um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que ainda está aberto, em Trabalho e Pessoal, ou apenas na opção que você selecionou.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite mudar o projeto ou remover a tarefa dele. Consulte [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para a outra área. O que ela pode ler e enviar também muda junto. **Desfazer**, na notificação, move a tarefa de volta.

Quando uma tarefa precisa da sua outra área para continuar e todas as mensagens de origem estão nela, ela se move automaticamente para essa área e continua. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar no botão. Uma tarefa que você criou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine encontra a área certa. Até lá, ela não pertence a Trabalho nem Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de origem. Quando precisa ler outras mensagens da sua outra área, ela pede sua permissão com **Usar este e-mail para esta tarefa**. Uma caixa de entrada de trabalho que você marcou como Pessoal conta como Pessoal. Os e-mails de outra empresa sua ficam nas tarefas dessa empresa, e uma tarefa sobre a sua vida pessoal, como uma mensagem da família enviada para o seu endereço de trabalho, é Pessoal desde o início.

O trabalho que chega a uma conta pessoal, como uma mensagem de cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) de trabalho, é de Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área sempre fica onde você a colocou. Trabalho ou Pessoal define onde ela aparece e com quem é compartilhada, nunca para onde vai a resposta: a resposta sempre é enviada na conversa de origem, mesmo depois de mover a tarefa, a menos que você escolha outro caminho.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho em que o e-mail chegou e nunca aparece em uma Fleet de Trabalho nem no Graph da equipe.

Quando houver duas ou mais tarefas aguardando, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista, mostrando cada rascunho completo, com as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar** e **Pular**.

Feito marca a tarefa como concluída e passa para a próxima, com a opção Desfazer. No computador, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como concluída, `S` adia, `→` pula e Esc encerra. O botão informa quanto tempo as tarefas levam no seu ritmo, como "2 min". Nada é enviado até você aprovar.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você digitou, e Esc volta para a tarefa. Ela passa a mostrar **Reescrevendo…** com as suas palavras, e Enter avança enquanto o rascunho é reescrito. Quando o novo rascunho fica pronto, ele volta no fim da sequência, marcado como **Novo rascunho**.

Se houver uma sugestão de edição abaixo da caixa, toque nela para pedir essa mudança na hora.

Uma tarefa que faz uma pergunta também aparece na sequência: **Responder** permite enviar sua resposta. Tarefas que ainda estão sendo preparadas entram assim que ficam prontas. No final, a sequência contabiliza o que foi enviado ou fechado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, de dia e de noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica o que chegou quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está aguardando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas: as mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30. Assim, suas tarefas ficam prontas antes do resumo da manhã. Em Conexões, a seção de verificações mostra "Pausadas durante a noite, serão retomadas às 06:30". Se você clicar, digitar ou rolar no app, escrever no chat ou tocar em uma tarefa à noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre verifica na hora.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas abertas, toque na linha da sua Machine para ver o status e **Detalhes**, que abre a seção Verificações em Conexões. Se houver tarefas abertas, toque em **Verificado às 10:03** no topo para ver o que foi lido na última verificação e o que aconteceu depois, com a opção **Verificar agora**. Esse espaço também informa quando uma verificação está em andamento, falhou ou atrasou. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem seu próprio ritmo.

## Última verificação

Depois de uma verificação que leu novas mensagens, uma linha acima das tarefas mostra o que foi encontrado em todas as fontes lidas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". Ela informa apenas sobre aquela verificação: as tarefas que já estavam na lista continuam como estavam. Quando uma tarefa nova aguarda um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa aguardará até amanhã, às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras e a tarefa criada ou o motivo de não precisar de nenhuma, como "Só em cópia, outra pessoa da equipe está respondendo" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação deu apenas uma explicação vaga. Toque em uma delas para ler a mensagem e o que foi dito em volta.

As 10 primeiras aparecem na lista. Toque abaixo delas para ver o restante. Um número depois de um nome, como (3), indica quantas mensagens novas aquele chat tem. Uma notificação do Android sobre uma mensagem que já está na lista aparece só uma vez. A linha fica visível por 12 horas após a verificação.

Só são contabilizados os e-mails enviados para você. Suas respostas são lidas para dar contexto e identificar promessas, mas não contam como e-mails novos. Os e-mails que The Machine envia para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de avaliação ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Consulte [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra para onde vai uma mensagem de chat. Se for um grupo, isso aparece primeiro, com o nome e o número de pessoas, como "Grupo do WhatsApp · Equipe · 5 pessoas". Em uma conversa de Slack em um canal, o canal aparece abaixo de **Onde**. Em um chat privado, aparece a pessoa.

Quando uma tarefa está vinculada a uma conversa da [Caixa de entrada](inbox.md), adiá-la também adia a conversa. Marcar como feita a última tarefa aberta também marca a conversa como feita. Reabrir ou deixar de adiar a tarefa faz a conversa voltar.

**Pedir mudanças** informa o que mudar: como fazer ou, quando o rascunho estiver pronto, o que mudar nele. Se você começar a digitar e sair antes de terminar, o texto estará lá quando voltar. **Cancelar** descarta o texto.

Depois de **Salvar alterações**, a tarefa continua onde está e mantém o rascunho atual visível, esmaecido e aberto como você deixou. O que você pediu aparece em **Fazendo sua alteração…**, no lugar em que você digitou. **Enviar** volta com o novo rascunho, que substitui o anterior. Se a alteração não der certo, o rascunho anterior permanece, com uma justificativa curta.

Um rascunho preparado pode oferecer **Outra abordagem** logo abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Consulte [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, essa opção aparece com os outros botões quando todos cabem em uma linha. No celular, ela fica visível em uma tarefa pronta sem rascunho ou que faz uma pergunta. Nos outros casos, fica no topo do menu **…**. A tarefa sai da lista na hora, com a opção **Desfazer** na notificação. Deslize a notificação para o lado ou arraste-a para fora com o mouse para fechá-la antes. A alteração permanece.

Você resolveu a tarefa em outro lugar, como respondendo no Gmail ou Slack ou participando de uma reunião? Por um dia depois de **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seus próprios e-mails ou mensagens de chat enviados para as pessoas envolvidas ou uma reunião com elas de que você participou, nas contas da área Trabalho ou Pessoal da tarefa. Isso não aparece na tarefa. Faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove o registro.

Para concluir a tarefa de outro jeito, explique no **Chat** dela. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não foi possível mudar algo, como a data de vencimento, ela avisa.

No menu **…**:

- **Passar…**: atribua a tarefa a alguém da equipe, a [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta seguindo uma frequência](recurring.md).
- **Não é relevante**: a tarefa desaparece. Você também pode escolher o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir no chat dela, por exemplo: "Renomeie para…". O título fica como você escolher.

**Reabrir** traz de volta uma tarefa fechada. Ela também volta automaticamente quando algo novo acontece, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa informa quando voltou e aparece como nova na lista. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como por débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior informa que a conta foi paga, por exemplo, quando o remetente confirma que recebeu o pagamento, a tarefa é fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só era relevante até um horário definido, como uma confirmação antes de uma reunião, é fechada automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não é mais necessário". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou transferência para alguém aparecer como pronta, sua Machine verifica os chats recentes com as pessoas envolvidas, incluindo conversas em grupo, e aguarda o Slack terminar de lê-los. Se uma mensagem posterior mostrar que o assunto já foi resolvido, por exemplo, se alguém foi consultado e respondeu que sim, a tarefa é fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho foi criado, **Enviar** é bloqueado: "Não enviado: há uma nova mensagem na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Pressione **Enviar** de novo para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa que mudou de local ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que continua relevante acompanha os novos planos. Uma tarefa que não precisa mais de nenhuma ação vai para **Feito / descartado** como "Não precisa". O chat informa "Atualizado:" e explica o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**, além de informar que nada é enviado até você tocar em **Enviar**. A dica desaparece para sempre quando você usa o botão ou toca em ×.

No seu primeiro dia, uma mensagem no topo de Tarefas dá as boas-vindas e informa quem está esperando há mais tempo pela sua resposta. Essa resposta é preparada primeiro para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem se trata, a organização quando ela for relevante (e não apenas porque alguém trabalha lá), o projeto, se é de Trabalho ou Pessoal e quando chegou. Toque em um nome para abrir a página da pessoa no Graph.

O nome e a organização mostram a foto ou o logotipo quando o Graph tem um, e as iniciais quando não tem. Um logotipo que não fica legível pequeno, como letras brancas em fundo transparente ou uma marca horizontal, também aparece com a inicial.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail; nada desde então." Ela aparece quando a última conversa com a pessoa já faz tempo ou ficou sem resposta, e indica canais que não estão conectados, como WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, **Conectar** ao lado dele abre essa conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título, com a forma como foi resolvida logo abaixo, como "Feito: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta identifica a mensagem de origem, com o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder como se estivesse no próprio chat, com o campo de texto, ou um e-mail que aparece na conversa, com **Responder** logo abaixo. O rascunho mostra o logotipo do destino para você saber de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho leva em conta uma mensagem de outra pessoa em outro lugar, como uma sugestão de alguém da equipe no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) mostra uma conversa em ordem, da mensagem mais antiga à mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa são marcadas como "Esta tarefa" e aparecem abertas no chat e na conversa de e-mail. **Mostrar mensagens anteriores** ou rolar para cima carrega mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo da mensagem. **Voltar para a tarefa**, no menu **⋮**, ao lado de uma seta para trás, fecha a conversa e mostra a tarefa.

Em uma conversa por e-mail ou WhatsApp, use o clipe de papel, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Consulte [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na sua Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a mensagem correspondente. Use o botão Voltar do navegador para voltar à tarefa.

Em um e-mail de texto simples, as mensagens anteriores citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e role pelo e-mail enquanto as imagens ainda estão carregando.

Consulte [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos de conversas longos, nomes de remetentes e tabelas largas.

Uma mensagem abre da mesma forma na pesquisa, no Graph, nas respostas do Ask ou na última verificação, marcada como "Esta mensagem" (ou "Novas mensagens").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, ele abre no app Gmail, se você tiver o app.

**Detalhes** de um e-mail mostram apenas o que não aparece no cabeçalho, como os endereços completos em Cc, Bcc ou um endereço diferente para respostas. Se não houver mais nada, a seção fica vazia.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou abrir no app da própria mensagem fica no menu **⋮**.

**Detalhes** mostram o nome, o projeto e a área da tarefa (toque em um deles para mudar), sua última nota e o resultado de um agente de programação. Toque no título para abrir o chat. Uma tarefa concluída aparece resumida. A mensagem de origem fica em **Detalhes**.

Uma tarefa "Aguardando" inclui um link para sua última mensagem enviada e a mensagem que você está esperando: "E-mail para Pat · ter.".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, em **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não selecionar **Trabalho** ou **Pessoal**, ela vai para a área certa de acordo com as pessoas e o assunto. Ela também encontra o e-mail relacionado ao follow-up, mesmo que seja antigo.

Se você fechar o formulário antes de adicionar a tarefa, o texto e as opções ficam salvos para a próxima vez. Os arquivos não ficam salvos. **Descartar** na mensagem remove o texto e as opções.

- **Vence**: digite um dia ou horário, como "amanhã", "próx. sex.", "3 nov.", "14h" ou "daqui a 2 horas". Você também pode escrever no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta seguindo uma frequência. Consulte [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa: um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que The Machine tenha. Pesquise por texto ou remetente. Cada resultado mostra de onde veio, quem enviou e quando.
- **Arquivos**: toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado tira uma foto. Você pode adicionar até 5 arquivos, como no chat (consulte [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho real.
