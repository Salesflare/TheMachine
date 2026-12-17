---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para sua aprovação. Veja o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: af1e90e7d0662fb7
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, independentemente de quantas mensagens ele envolva.

Uma conversa que você já respondeu, um atendimento que sua equipe está resolvendo ou uma proposta que ninguém pediu normalmente não entra na sua lista.

## Onde ficam as tarefas

A página **Tarefas** organiza as tarefas:

- **Feito agora**: no topo, mostra uma última etapa que você confirmou, como o envio de um formulário ou a resolução de um problema enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia. Seu celular também recebe uma notificação.
- **Para você**: tudo que está esperando por você, começando pelo que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a ação), **Precisa de você** (a tarefa precisa da sua decisão ou resposta antes de continuar; quando o trabalho não pode prosseguir ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo de reunião ou do resumo diário, uma indicação de que é só para ler, sem nenhuma ação (**Feito** tira a tarefa da lista).
- **Mais antigos**: tarefas recolhidas que não têm novidades há uma semana (mais abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cuja próxima etapa depende de outra pessoa (mais abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [serão enviadas mais tarde](send-later.md) e tarefas sem resposta a **Ainda precisa?** (mais abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, começando pelas mais recentes, com o horário da conclusão, como "Feito há 5 minutos". Tarefas que parecem já ter sido concluídas aparecem como **Parece feito**.

Às vezes, uma tarefa preparada traz uma nota curta sobre uma escolha feita pela sua Machine, como o motivo de ter escolhido outro horário. Toque na nota para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm nota. Ela usa fontes da própria área da tarefa e não inclui fontes mantidas em sigilo.

Depois que você envia algo, uma nota curta informa para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Uma resposta que apenas promete realizar o trabalho, como "Envio até terça", mantém a tarefa aberta: "Enviado. Mantido em aberto." **Abrir** leva você até a tarefa. A busca encontra tarefas pelo título ou pela pessoa para quem foram enviadas, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas da sua Fleet, os follow-ups de um quadro e, por fim, o restante. Dentro de cada grupo, as tarefas mais recentes aparecem primeiro. Uma tarefa não muda de lugar enquanto sua Machine a prepara nem quando é concluída: só o indicador muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã vem primeiro, seguido do restante, começando pelas tarefas mais recentes. A barra lateral mantém a mesma ordem.

Logo depois do que vence em breve vêm as tarefas mais importantes. As que estão perdendo o sentido aparecem por último. Sua Machine avalia isso com base no que já sabe: a importância, uma promessa que você fez, um prazo nesta semana, o quanto você é próximo das pessoas e se esperar piora a situação ou torna a tarefa menos relevante. Você não precisa configurar nada, e não há custo extra de IA.

Com [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou indícios de que o trabalho foi concluído. Enquanto a tarefa continua aberta, **Reabrir** a coloca de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem indica que a tarefa foi concluída, ela é encerrada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, fica aguardando você **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi concluído antes do primeiro aviso programado, a tarefa é encerrada com a opção **Desfazer** e o aviso é cancelado.

Uma tarefa que só precisa de uma resposta é encerrada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou no Slack. Um emoji sozinho ou uma resposta dizendo que há um arquivo anexado quando não há nenhum não encerra a tarefa.

Quando uma mensagem vem de um endereço que parece ser de alguém que você conhece, mas não é, como sam@acme-corp.example no lugar de sam@acmecorp.example, a tarefa avisa isso claramente: "Esta pessoa não é Sam Lee." Ela identifica a pessoa pelo próprio endereço, nunca pelo nome que usou. Sua Machine confirma a mensagem com a pessoa do endereço que você já conhece, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou resposta, mostra a etapa em **Aguardando:**. Ela fica recolhida em **Aguardando outras pessoas**, acima de Volta mais tarde, até uma nova mensagem trazê-la de volta.

O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio prazo se ele for mais tarde naquele dia ou na manhã seguinte, se o prazo já tiver passado. Ela informa quem ainda precisa responder, e o botão é **Escreva uma mensagem de lembrete**: um rascunho curto para você revisar e enviar. O resumo anterior aparece em **Detalhes**.

Abra a conversa pela linha que indica a origem da tarefa para escrever seu próprio lembrete. Quando ele for enviado, a tarefa volta para **Aguardando outras pessoas** até a próxima verificação. Se era você quem devia responder, a tarefa pode ir para **Feito** quando a resposta resolver a questão. Uma resposta que apenas promete realizar o trabalho mantém a tarefa aberta.

Quando uma tarefa depende de um resultado que outra pessoa precisa entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem confirmar o resultado. Então, é encerrada automaticamente, com o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar, ela volta com **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, fale com ela no chat.

Antes de encerrar a tarefa, sua Machine confere o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa quando tudo corresponde e informa o que conferiu. Se algo for diferente, se a outra pessoa não esperar sua aprovação ou se a sua parte de uma troca ainda estiver em aberto, a tarefa volta e explica o motivo.

Se a resposta da outra pessoa já estiver em outra tarefa, como uma resposta a uma mensagem enviada a ela, a tarefa que estava aguardando é encerrada e aponta para a outra, com a opção **Desfazer**. Assim, uma resposta gera uma única tarefa.

Quando o resultado aparecer em uma página pública da internet mencionada nas mensagens, como um artigo que vai listar você, sua Machine acessa essa página na hora de cobrar. Se o resultado estiver lá e não estivesse quando a tarefa começou a aguardar, ela confere a página da mesma forma antes de encerrar a tarefa. Sua Machine só lê a página, como qualquer visitante faria, e nunca envia nada.

Se o resultado ainda não estiver na página e o prazo não tiver passado, sua Machine acessa a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades há uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas recentes apareçam primeiro depois de alguns dias fora. Não há novidades quando não chega uma nova mensagem sobre ela e você não faz nada, como enviar uma mensagem no chat, editar ou adiar a tarefa. Só olhar para ela não conta.

Tarefas urgentes, com vencimento próximo ou com um envio a caminho continuam em Para você. O mesmo vale para as importantes, as que pioram com a espera, as que envolvem uma promessa sua e as que ajudam um objetivo, a menos que estejam perdendo o sentido. **Descartar tudo** marca como não necessárias todas as tarefas de Mais antigos depois de uma confirmação, assim como **Não precisa** faz uma por vez, com a opção **Desfazer**. Se surgir uma novidade, a tarefa volta para Para você.

Uma tarefa que ninguém mexeu por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa e ela não pergunta novamente. Se você não responder por mais uma semana, a tarefa fica recolhida em Volta mais tarde, e deixa de contar no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar ou adiar a tarefa, ou receber uma nova mensagem faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem nenhuma tarefa aberta pode receber uma tarefa com uma próxima etapa específica, até três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e deixa a lista vazia. Enquanto faz uma verificação, ela desperta e avisa. Se uma verificação falhar ou atrasar, a linha informa isso, com a opção **Verificar agora** logo abaixo.

**Todos**, **Trabalho** e **Pessoal**, no topo da barra lateral, mostram todas as tarefas ou só as de um tipo. Seu celular e computador usam a mesma opção. Quando Trabalho ou Pessoal estiver selecionado, **Mostrar todas** volta a mostrar tudo. Um aviso sobre a própria Machine, como uma peça que fica reiniciando, não é de Trabalho nem de Pessoal e aparece somente em Todos.

A linha no topo da lista também permite mudar direto para outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o resumo mais recente da manhã ou do fim do dia e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo novamente. Use **Copiar** para colar em qualquer lugar. Depois que você abre o resumo ou toca no **×**, ele aparece em todos os seus dispositivos até o próximo resumo.

Quando mais de três itens extras aparecem juntos no topo, como o resumo, etapas de configuração, uma conquista, uma oferta ou Feito agora, eles ficam recolhidos em uma linha com seus nomes, começando pelo que mais precisa de você. Toque em um nome para abrir o item correspondente ou em **Todos** com o número de itens para abrir todos, inclusive os que não couberam na linha. Três itens ou menos aparecem normalmente. Um limite de uso, **Precisa de você** e outros avisos nunca ficam recolhidos.

Se não houver um resumo recente, a lista mostra **Hoje até agora**: o que foi concluído hoje e o que ainda está em aberto, para Trabalho e Pessoal ou só para a opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite mudar o projeto ou removê-lo. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para sua outra área. O que ela pode ler e enviar também muda com ela. A opção **Desfazer** na mensagem a leva de volta.

Quando uma tarefa precisa da sua outra área para continuar e todas as mensagens de origem estão lá, ela é movida automaticamente e continua. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar nesse botão. Uma tarefa que você adicionou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine encontra a área a que ela pertence. Até lá, ela não aparece como Trabalho nem Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de que veio. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. Mensagens para outra empresa sua vão para as tarefas dessa empresa. Uma tarefa sobre sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega a uma conta pessoal, como uma mensagem de cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) sobre trabalho, é de Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área sempre fica onde você a deixou. Trabalho ou Pessoal define onde ela aparece e com quem é compartilhada, nunca onde ela responde. A resposta sempre vai para a conversa original, mesmo depois de uma mudança de área, a menos que você escolha outro jeito.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho que recebeu o e-mail e nunca aparece em um Fleet de Trabalho ou no Graph da equipe.

Quando há duas ou mais tarefas aguardando, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista. Cada rascunho aparece completo, com as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar**, **Não precisa** e **Pular**. No celular, Adiar e Não precisa ficam em **⋯**.

Feito e Não precisa encerram a tarefa e passam para a próxima, com a opção Desfazer. No computador, `O` inicia a ação, Enter envia o que aparece na tela, `C` pede mudanças, `D` marca a tarefa como feita, `S` adia, `N` marca como não necessária, `→` pula, `←` volta para uma tarefa que você pulou, `Z` desfaz e Esc para. Cada botão mostra a tecla correspondente. O botão informa quanto tempo as tarefas levam no seu ritmo, como "2 min". Nada é enviado sem sua aprovação.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o texto, e Esc volta para a tarefa. A tarefa mostra **Reescrevendo…** junto com o que você escreveu. Pressione Enter para continuar enquanto ela é reescrita. Quando o novo rascunho estiver pronto, ele volta no fim da sequência, marcado como **Novo rascunho**.

Se houver uma sugestão de edição abaixo da caixa, toque nela para pedir essa mudança na hora.

Uma tarefa que faz uma pergunta para você também aparece na sequência: **Responder** registra sua resposta. As tarefas que ainda estão sendo preparadas entram quando ficam prontas. No fim, a sequência mostra quantas tarefas foram enviadas ou encerradas e quantas ainda estão sendo preparadas.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, de dia e de noite. Novas mensagens do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica as mensagens quando há 40 esperando ou quando a mensagem mais antiga de uma pessoa está esperando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas. As novas mensagens ainda são lidas e guardadas, mas são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, Verificações mostra "Pausado durante a noite. Atualização às 06:30". Se você clicar, digitar ou rolar no app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre faz a verificação na hora.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas abertas, toque na linha da sua Machine para ver mais, com **Detalhes**, que abre Verificações em Conexões. Se houver tarefas abertas, toque em **Verificado às 10:03**, no topo: você verá o que a última verificação leu e o resultado, com **Verificar agora**. Esse espaço também informa quando uma verificação será feita, falhou ou está atrasada. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu novas mensagens, uma linha acima das tarefas informa o que ela encontrou em cada fonte lida, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". A linha se refere somente a essa verificação. As tarefas que já estavam na sua lista continuam como estão. Quando uma nova tarefa espera por um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa aguardando até amanhã às 08:30".

Toque na linha para ver cada conversa por e-mail, chat e notificação, com o ícone da fonte. Ela mostra quem escreveu, o assunto ou as primeiras palavras, além da nova tarefa ou do motivo para não criar uma, como "Você só estava em cópia. Uma pessoa da equipe vai responder" ou "Reunião já marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação encontrou apenas um motivo vago. Toque em uma para ler a mensagem e o contexto.

As primeiras 10 aparecem na lista. Toque abaixo delas para ver o restante. Um número depois do nome, como (3), indica quantas mensagens novas há naquele chat. Uma notificação do Android sobre uma mensagem que já está na lista aparece apenas uma vez. A linha fica visível por 12 horas após a verificação.

Ela contabiliza somente e-mails enviados para você. Suas próprias respostas são lidas para entender o contexto e as promessas, mas não contam como novos e-mails. Os e-mails que a própria The Machine envia para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra para onde vai uma mensagem de chat. Se for um grupo, isso aparece primeiro, com o nome e o tamanho do grupo, como "Grupo do WhatsApp · Equipe · 5 pessoas". Em um canal do Slack, uma conversa mostra o canal em **Onde**. Um chat privado mostra a pessoa.

Quando uma tarefa está ligada a uma conversa por e-mail na [Caixa de entrada](inbox.md), marcar como feita a última tarefa em aberto também marca a conversa como feita. Reabrir a tarefa faz a conversa voltar. Um chat permanece na Caixa de entrada até você marcar o próprio chat como feito. Adiar uma tarefa nunca adia a conversa.

**Pedir mudanças** informa o que você quer mudar: como fazer a tarefa ou, quando já existe um rascunho, o que mudar nele. Se você deixar o texto pela metade, ele estará lá quando voltar. **Cancelar** descarta o texto.

Depois de **Salvar alterações**, a tarefa continua no mesmo lugar e mantém o rascunho atual visível, esmaecido e aberto como você deixou. A caixa se fecha, e o que você pediu aparece abaixo de **Fazendo sua alteração…**. **Enviar** volta a aparecer com o novo rascunho, que substitui o anterior. Se não for possível fazer a alteração, o rascunho anterior é mantido, com um breve motivo.

Um rascunho preparado pode mostrar **Outra abordagem** logo abaixo. Abra para ler um segundo rascunho ou mantenha o primeiro. Veja [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, o botão aparece junto dos outros quando todos cabem em uma linha. No celular, fica visível em uma tarefa pronta sem rascunho ou que faz uma pergunta. Caso contrário, fica no topo de **…**. A tarefa sai da lista na hora, e a mensagem mostra a opção **Desfazer**. Deslize a mensagem para o lado ou arraste-a para fora com o mouse para fechá-la antes. A alteração é mantida.

Você resolveu a tarefa em outro lugar, como respondendo no Gmail ou Slack ou participando de uma reunião? Por um dia depois de **Marcar como feito**, sua Machine associa à tarefa o que você fez em outro lugar: seu e-mail ou mensagem de chat para as pessoas envolvidas ou uma reunião com elas de que você participou, nas contas de Trabalho ou Pessoal correspondentes. Isso não aparece na tarefa. Faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa associação.

Para concluir a tarefa de outro jeito, conte no **Chat** dela. A resposta informa somente o que mudou, como o adiamento e até quando. Se não foi possível alterar algo, como a data de vencimento, sua Machine avisa.

Em **…**:

- **Passar…**: atribua a tarefa a alguém da equipe, a [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta de tempos em tempos](recurring.md).
- **Não precisa**: a tarefa é removida. Se quiser, escolha o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir isso no chat, por exemplo: "Renomeie para…". O título escolhido por você é mantido.

**Reabrir** traz de volta uma tarefa encerrada. Ela também volta automaticamente quando algo novo acontece, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece entre as novas. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você precisa pagar por conta própria, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como débitos automáticos ou cobranças em um cartão cadastrado, não viram tarefas. Quando um e-mail posterior confirma o pagamento, por exemplo, o remetente confirmando que recebeu, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só fazia sentido até determinado horário, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não é mais necessária". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou tarefa repassada aparecer como pronta, sua Machine confere as conversas recentes com as pessoas envolvidas, inclusive chats em grupo, e espera o Slack ler as mensagens. Se uma mensagem posterior mostrar que a tarefa já foi resolvida, por exemplo, porque pediram algo e a pessoa respondeu que sim, ela é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se alguém escrever na mesma conversa depois que o rascunho estiver pronto, **Enviar** pausa o envio e mostra: "Não enviado: nova mensagem na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Pressione **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa transferida para outro local ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda for necessária acompanha os novos planos. Uma tarefa sem mais nada a fazer vai para **Feito / descartado** como "Não precisa". No chat, aparece "Atualização:" com o motivo. **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais ações: **Pedir mudanças** e **Não precisa**, além de informar que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez quando você usa o botão ou toca em ×.

No seu primeiro dia, uma mensagem no topo de Tarefas dá as boas-vindas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem se trata, a organização quando ela for relevante (não apenas porque alguém trabalha lá), o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

Um nome ou uma organização mostra uma foto ou um logotipo se houver um no Graph. Caso contrário, mostra as iniciais. Se o logotipo não ficar legível em tamanho pequeno, como quando é branco em um fundo transparente ou é um nome comprido, aparece a inicial.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail. Nenhuma novidade desde então." Ela aparece quando a última conversa com a pessoa é antiga ou não teve resposta, e indica canais que não estão conectados, como o WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, **Conectar**, ao lado dele, abre essa conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título, com a forma como foi concluída logo abaixo, como "Feito: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta identifica a mensagem de origem e mostra o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada. Um chat abre como conversa, com uma caixa para digitar e responder pelo próprio chat. Um e-mail abre como conversa, com a opção **Responder** logo abaixo. O rascunho mostra o logotipo do destino para você ver se é uma resposta no Slack ou um e-mail.

Quando o rascunho incorpora a contribuição de alguém em outro lugar, como a sugestão de uma pessoa da equipe no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa, da mensagem mais antiga à mais recente: primeiro as mensagens anteriores àquela sobre a tarefa, depois as respostas. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens da tarefa aparecem marcadas como "Esta tarefa" e ficam visíveis, tanto no chat quanto na conversa por e-mail. **Mostrar mensagens anteriores** ou rolar para cima mostra mensagens mais antigas. Um e-mail mostra o restante da conversa recolhido acima e abaixo dele. **Voltar para a tarefa**, no menu **⋮** e marcado com uma seta para trás, fecha a conversa e mostra a tarefa.

Em uma conversa por e-mail ou WhatsApp, use o clipe de papel, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a conversa na mesma mensagem. Use o botão Voltar do navegador para retornar à tarefa.

Em um e-mail de texto simples, as mensagens anteriores citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Você pode ler e percorrer um e-mail enquanto as imagens ainda carregam.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem também pode ser aberta da mesma forma na busca, no Graph, nas respostas do Ask ou na última verificação. Ela aparece marcada como "Esta mensagem" ou "Novas mensagens".

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail em que ele chegou. No Android, abre no app Gmail, se estiver instalado.

**Detalhes** de um e-mail mostram somente as informações que não aparecem no cabeçalho, como os endereços completos em Cc, Bcc ou um endereço de resposta diferente. Se não houver mais informações, nada aparece.

Uma resposta em uma conversa do Slack também mostra as mensagens enviadas antes do início da conversa. **Abrir no Slack** ou abrir no app da mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em um deles para mudar), sua última observação e o resultado de um agente de programação. Toque no título para abrir o chat. Uma tarefa concluída fica compacta. A mensagem de origem aparece em **Detalhes**.

Valores exibidos em caixas de código têm um botão **Copiar**. Se a tarefa estiver recolhida, toque em **Mostrar mais** primeiro. Copiar coloca somente o valor na área de transferência, incluindo as quebras de linha.

Uma tarefa "Aguardando" inclui um link para sua última mensagem para a outra pessoa, aquela cuja resposta você está esperando: "E-mail para Pat · ter.".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, em **+** no celular ou com `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, ela vai para a área a que pertence, de acordo com as pessoas e o assunto. Ela também encontra o e-mail relacionado, mesmo que seja antigo.

Se você fechar a janela antes de adicionar a tarefa, o texto e as escolhas serão mantidos para a próxima vez. Os arquivos, não. **Descartar** na mensagem remove o conteúdo.

- **Vence**: digite um dia ou horário, como "amanhã", "sexta que vem", "3 de nov", "14h" ou "daqui a 2 horas", no seu idioma. O ícone do calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta de tempos em tempos. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule as pessoas ou empresas relacionadas à tarefa, até 5.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa, como um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que sua Machine tenha. Pesquise pelo texto ou pelo remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o formulário. No celular, use a câmera ao lado para tirar uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam na tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho real.
