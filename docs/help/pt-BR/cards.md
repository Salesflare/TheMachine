---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber seu ok. Entenda cada parte de uma tarefa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: c9763afd4876ec72
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

Um chat que você já respondeu, uma conversa de suporte que sua equipe está resolvendo ou uma proposta que ninguém pediu geralmente não aparece na sua lista.

## Onde as tarefas ficam

A página **Tarefas** organiza tudo assim:

- **Feito agora**: no topo, aparece uma última etapa que você confirmou, como o envio de um formulário ou a resolução de um problema enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia. Seu celular também avisa quando isso acontece.
- **Para você**: tudo que está esperando por você, começando pelo que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a ação), **Precisa de você** (antes, ela precisa de uma decisão ou resposta sua; se o trabalho não puder continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um briefing de reunião ou do resumo diário, uma linha dizendo que é só para ler, sem nenhuma ação (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas sem novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [serão enviadas mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário em que foram concluídas, como "Feito há 5 minutos". Tarefas que parecem já estar concluídas aparecem com a marca **Parece feito**.

Às vezes, uma tarefa preparada traz uma observação curta sobre uma decisão que sua Machine tomou, como o motivo de ter escolhido outro horário. Toque na observação para ler a mensagem anterior ou saber o que sua Machine aprendeu. Etapas comuns não têm observação. Ela usa fontes da área da própria tarefa e não inclui fontes mantidas em sigilo.

Depois que você envia, uma observação curta informa para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Uma resposta que apenas promete fazer o trabalho, como "Vou enviar até terça-feira", mantém a tarefa aberta: "Enviado. Mantido aberto." **Abrir** leva você até a tarefa. A pesquisa encontra tarefas pelo título ou por quem recebeu a mensagem, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas da sua Fleet, os follow-ups de um quadro e, por último, o restante. Dentro de cada grupo, as tarefas aparecem da mais recente para a mais antiga. Uma tarefa mantém a posição enquanto sua Machine a prepara e depois que ela é concluída. Só a marca muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã aparece primeiro, seguido pelo restante, da tarefa mais recente para a mais antiga. A barra lateral mantém a mesma ordem.

Logo depois do que vence em breve, aparecem as tarefas mais importantes. As que estão perdendo a relevância ficam por último. Sua Machine avalia isso com base no que já sabe: a importância, uma promessa que você fez, um prazo nesta semana, a proximidade entre você e as outras pessoas e se esperar vai piorar a situação ou torná-la menos relevante. Não há nada para configurar nem custo extra de IA.

Com os [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda a:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um sinal de que o trabalho foi concluído. Enquanto a tarefa ainda estiver aberta, **Reabrir** coloca ela de volta na lista e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que o trabalho foi concluído, a tarefa é encerrada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, ela espera você **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi concluído antes do primeiro aviso programado, a tarefa é encerrada com a opção **Desfazer** e o aviso é cancelado.

Uma tarefa que só precisa de uma resposta é encerrada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou no Slack. Um emoji sozinho ou uma resposta que diz que há um arquivo anexado quando não há nenhum não encerra a tarefa.

Quando uma mensagem vem de um endereço que parece ser de alguém que você conhece, mas não é, como sam@acme-corp.example para sam@acmecorp.example, a tarefa deixa isso claro: "Esta pessoa não é Sam Lee." Ela mostra a pessoa pelo endereço verdadeiro, nunca pelo nome que ela usou. Sua Machine verifica a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou resposta, mostra **Aguardando:** e a etapa pendente. Ela fica em **Aguardando outras pessoas**, recolhida acima de Volta mais tarde, até uma nova mensagem trazê-la de volta.

O mesmo acontece depois que você responde com uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio dia do prazo quando ele ainda está por vir, ou na manhã seguinte quando o prazo já passou. Ela informa quem ainda precisa responder, e o botão **Escreva uma mensagem de lembrete** abre um rascunho curto para você revisar e enviar. O resumo anterior fica em **Detalhes**.

Quando uma tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra isso em **Concluído quando**. Enviar a sua parte não encerra a tarefa. Ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Então, é encerrada automaticamente com o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar, ela volta com **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, diga isso no chat.

Antes de encerrar a tarefa, sua Machine confere o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra quando tudo corresponde ao combinado e informa o que verificou. Se algo estiver diferente, se não tiverem esperado seu ok ou se a sua parte de uma troca ainda estiver pendente, a tarefa volta e explica o motivo.

Quando a resposta já estiver em outra tarefa, como uma resposta que você enviou, a tarefa que estava esperando é encerrada e aponta para a outra, com a opção **Desfazer**. Assim, uma resposta gera apenas uma tarefa.

Quando o resultado for aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai listar você, sua Machine lê essa página na hora de cobrar. Se o resultado aparecer na página e ainda não aparecia quando a tarefa começou a esperar, ela faz a mesma verificação antes de encerrar. Sua Machine só lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver chegado, sua Machine lê a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas novas apareçam primeiro depois de alguns dias fora. Não há novidades quando não chega nenhuma mensagem nova e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só abrir a tarefa não conta.

Tarefas urgentes, que vencem em breve ou cujo envio está a caminho continuam em Para você. O mesmo vale para as importantes, as que pioram com a espera, as que envolvem uma promessa sua e as que ajudam um objetivo, a menos que estejam perdendo a relevância. **Descartar tudo** marca todas as tarefas de Mais antigos como desnecessárias depois de uma confirmação, assim como **Não precisa** faz com uma tarefa por vez, com a opção **Desfazer**. Uma novidade em uma tarefa faz ela voltar para Para você.

Uma tarefa que ninguém abriu por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa e ela não pergunta de novo. Se não houver resposta por mais uma semana, ela é recolhida em Volta mais tarde, e o número no ícone do app e no resumo da manhã deixa de incluí-la. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz ela voltar.

Uma vez por semana, um projeto que ficou parado e não tem nada em aberto pode gerar uma tarefa com uma próxima etapa específica, até três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa com a lista vazia. Enquanto verifica, ela desperta e avisa. Se uma verificação falhar ou atrasar, uma linha informa isso, com a opção **Verificar agora** logo abaixo.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou apenas as de um tipo. Seu celular e computador mostram a mesma opção. Com Trabalho ou Pessoal selecionado, **Mostrar todas** volta para a lista completa. Um alerta sobre a própria Machine, como uma parte que não para de reiniciar, não é de Trabalho nem Pessoal e aparece apenas em Todos.

A linha no topo da lista também permite mudar direto para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do seu último resumo da manhã ou do fim do dia e o que ele contou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque nela para ler o resumo novamente. Use **Copiar** para colar onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica disponível em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, a linha mostra **Hoje até agora**: o que foi concluído hoje e o que continua em aberto, em Trabalho e Pessoal ou apenas na área selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto** em **Detalhes** permite mudar o projeto ou removê-lo. Veja [As tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área** em **Detalhes** move uma tarefa para a outra área. As fontes que ela pode ler e de onde pode enviar mensagens também mudam. **Desfazer** na observação move a tarefa de volta.

Quando uma tarefa precisa estar na outra área para continuar e todas as mensagens de origem estão nela, ela é movida para lá automaticamente e continua. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar nessa opção. Uma tarefa que você criou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine descobre onde ela pertence. Até lá, ela não aparece como Trabalho nem Pessoal e fica privada.

Uma tarefa sempre pode ler as mensagens de onde veio. Quando precisa de outras mensagens da sua outra área, ela pede com **Usar este e-mail para esta tarefa**. Uma caixa de entrada de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas daquela empresa. Uma tarefa sobre a sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega a uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) sobre trabalho, é de Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área sempre fica onde você a colocou. Trabalho ou Pessoal define onde a tarefa aparece e com quem ela é compartilhada, nunca para onde a resposta vai. A resposta sempre vai para onde está a conversa, mesmo depois de uma mudança, a menos que você escolha outra opção.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho que recebeu o e-mail e nunca aparece em uma Fleet de Trabalho nem no Graph da equipe.

Quando houver duas ou mais tarefas esperando, **Percorrer** no cabeçalho de Para você passa por elas uma de cada vez, na ordem da lista, com cada rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar** e **Pular**.

Feito marca a tarefa como concluída e passa para a próxima, com a opção Desfazer. No computador, Enter envia o que estiver na tela, `C` pede mudanças, `D` marca a tarefa como concluída, `S` adia, `→` pula e Esc para. O botão mostra quanto tempo as tarefas levam no seu ritmo, como "2 min". Nada é enviado sem sua aprovação.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. Em seguida, a tarefa mostra **Reescrevendo…** com suas palavras, e Enter passa para a próxima enquanto o texto é reescrito. Quando o novo rascunho fica pronto, a tarefa volta no fim da sequência com a marca **Novo rascunho**.

Se houver uma edição sugerida abaixo da caixa, toque nela para pedir essa mudança na hora.

Uma tarefa que faz uma pergunta também aparece na sequência: **Responder** registra sua resposta. Tarefas que ainda estão sendo preparadas entram assim que ficam prontas. No fim, aparece a quantidade de tarefas enviadas ou encerradas e quantas ainda estão sendo preparadas.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, de dia e de noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica as mensagens recebidas quando há 40 mensagens esperando ou quando a mensagem mais antiga de alguém está esperando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, em até uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas. As mensagens novas continuam sendo lidas e guardadas, mas são verificadas todas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, as verificações mostram "Pausadas durante a noite, atualizam tudo às 06:30". Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações voltam a acontecer normalmente até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação na hora.

**Verificar agora** lê todas as fontes imediatamente. Se não houver nada em aberto, toque na linha da sua Machine para ver mais informações, incluindo **Detalhes**, que abre a seção Verificações em Conexões. Se houver tarefas em aberto, toque em **Verificado às 10:03** no topo para ver o que foi lido na última verificação e o que aconteceu, com a opção **Verificar agora**. Esse espaço também informa quando uma verificação está programada, falhou ou atrasou. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que foi encontrado em todas as fontes lidas, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". A linha se refere apenas àquela verificação. As tarefas que já estavam na sua lista continuam como estavam. Quando uma tarefa nova espera por um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa adiada até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação com o ícone do serviço de origem: quem escreveu, o assunto ou as primeiras palavras e a tarefa nova ou o motivo de não ter sido necessária, como "Você estava apenas em cópia, uma pessoa da equipe está respondendo" ou "A reunião já está marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação encontrou apenas uma razão vaga. Toque em uma para ler a mensagem e o que foi dito ao redor dela.

As primeiras 10 aparecem na tela. Toque abaixo delas para ver o restante. Um número depois de um nome, como (3), indica quantas mensagens novas há naquele chat. Uma notificação do Android sobre uma mensagem que já está na lista aparece apenas uma vez. A linha fica visível por 12 horas depois da verificação.

A contagem inclui apenas os e-mails enviados para você. Suas respostas são lidas para dar contexto e registrar promessas, mas não contam como e-mails novos. Os e-mails da The Machine enviados para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de avaliação ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra para onde vai uma mensagem de chat. Se for um grupo, isso aparece primeiro, com o nome e o tamanho do grupo, como "Grupo do WhatsApp · Equipe · 5 pessoas". Uma conversa de Slack em um canal mostra o canal em **Onde**. Um chat privado mostra a pessoa.

Quando uma tarefa está vinculada a uma conversa da [Caixa de entrada](inbox.md), adiá-la também adia a conversa. Marcar como concluída a última tarefa em aberto também marca a conversa como concluída. Reabrir ou desadiar a tarefa traz a conversa de volta.

**Pedir mudanças** informa o que você pode mudar: como fazer a tarefa ou, quando um rascunho estiver pronto, o que mudar nele. Se você deixar o texto pela metade, ele estará lá quando voltar. **Cancelar** descarta o texto.

Depois de **Salvar alterações**, a tarefa fica onde está e mantém o rascunho atual visível, esmaecido e aberto como você deixou. O pedido aparece em **Fazendo sua alteração…**, no lugar em que você escreveu. **Enviar** volta a aparecer com o novo rascunho, que substitui o anterior. Se a alteração falhar, o rascunho antigo continua disponível, com uma explicação curta.

Um rascunho preparado pode mostrar **Outra abordagem** logo abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Veja [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, essa opção aparece com os outros botões quando cabe na mesma linha. No celular, ela fica visível em uma tarefa pronta sem rascunho ou que faz uma pergunta. Nos outros casos, aparece no topo do menu **…**. A tarefa sai da lista na hora, com a opção **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste-a com o mouse para fechá-la mais rápido. A alteração continua valendo.

Você resolveu a tarefa em outro lugar, como respondendo no Gmail ou no Slack, ou participando de uma reunião? Durante um dia depois de **Marcar como feito**, sua Machine vincula o que você fez em outro lugar à tarefa: um e-mail ou uma mensagem de chat sua para as pessoas envolvidas, ou uma reunião com elas de que você participou, nas contas da área de Trabalho ou Pessoal da tarefa. Essa atividade não aparece na tarefa. Ela faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa associação.

Para concluir a tarefa de outra forma, diga isso no **Chat** dela. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não foi possível mudar algo, como a data de vencimento, ela avisa.

No menu **…**:

- **Passar…**: passe a tarefa para alguém da equipe, para [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta regularmente](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome** em **Detalhes** para renomear a tarefa. Você também pode pedir isso no chat, por exemplo: "Renomeie para…". O título fica como você escolheu.

**Reabrir** traz de volta uma tarefa encerrada. Ela também volta automaticamente quando algo novo acontece, como uma mensagem nova de outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece na lista como nova. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você precisa pagar pessoalmente, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como um débito automático ou uma cobrança em um cartão cadastrado, não viram tarefa. Quando um e-mail posterior mostra que o pagamento foi feito, como uma confirmação de recebimento enviada pela empresa, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só fazia sentido até determinado horário, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não é mais necessário". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou repasse para outra pessoa aparecer como pronto, sua Machine verifica as conversas recentes com as pessoas envolvidas, inclusive chats em grupo, e espera o Slack terminar de lê-las. Quando uma mensagem posterior mostra que a tarefa já foi concluída, como quando alguém foi consultado e respondeu que sim, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho foi criado, **Enviar** fica bloqueado: "Não enviado: há uma mensagem nova na conversa". A tarefa mostra a mensagem com as opções **Ler** e **Refazer para esta mensagem**. Pressione **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa transferida para outro lugar ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda importa acompanha os novos planos. Uma tarefa sem nada a fazer vai para **Feito / descartado** como "Não precisa". O chat dela mostra "Atualizado:" e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as ações principais: **Pedir mudanças** e **Não precisa**, além de avisar que nada é enviado até você pressionar **Enviar**. A dica desaparece de vez quando você usa o botão correspondente ou toca em ×.

No seu primeiro dia, o topo da página Tarefas dá as boas-vindas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem ou do que ela trata, a organização quando houver uma relação com ela (nunca apenas porque alguém trabalha lá), o projeto, se é de Trabalho ou Pessoal e quando chegou. Toque em um nome para abrir a página da pessoa no Graph.

Um nome e uma organização mostram a foto ou o logotipo, quando há um no Graph. Caso contrário, mostram as iniciais. Um logotipo que não ficaria legível nesse tamanho, como letras brancas em um fundo transparente ou uma marca horizontal, também mostra as iniciais.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail. Nenhum contato desde então." Ela aparece quando o último contato com a pessoa é antigo ou não teve resposta e indica canais que não estão conectados, como o WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, **Conectar** ao lado dele abre essa conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título, com o resultado logo abaixo, como "Concluído: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta mostra a mensagem de origem e o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder como conversa, com o campo de texto, ou um e-mail na forma de conversa, com **Responder** logo abaixo. O rascunho mostra o logotipo do serviço para onde vai, para você ver de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho usa uma informação que alguém passou em outro lugar, como uma sugestão de alguém da equipe no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa têm a marca "Esta tarefa" e ficam abertas na conversa de chat ou no e-mail. **Mostrar mensagens anteriores** ou rolar para cima carrega mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo. **Voltar para a tarefa**, identificada por uma seta para trás no menu **⋮**, fecha a conversa e mostra a tarefa.

Em uma conversa por e-mail ou WhatsApp, use o clipe, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a mesma mensagem por lá. Use o botão Voltar do navegador para voltar à tarefa.

Em um e-mail de texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Pressione para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e role a tela do e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos de conversas longos, nomes de remetentes e tabelas largas.

Uma mensagem também pode ser aberta da mesma forma na pesquisa, no Graph, nas respostas do Ask ou na última verificação. Ela aparece marcada como "Esta mensagem" (ou "Mensagens novas").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail que o recebeu. No Android, ele abre no app Gmail, se você tiver o app.

**Detalhes** de um e-mail mostra apenas as informações que não aparecem no cabeçalho, como os endereços completos em Cc, Bcc ou um endereço diferente para respostas. Se não houver mais nada para mostrar, essa seção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes de a conversa começar. **Abrir no Slack** ou abrir no app de origem da mensagem fica no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em uma opção para alterá-la), sua última observação e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída fica resumida. A mensagem de origem aparece em **Detalhes**.

Uma tarefa com a marca "Aguardando" leva à sua última mensagem para a pessoa, aquela cuja resposta você está esperando: "E-mail para Pat · ter".

## Criar uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, em **+** no celular ou com `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, a tarefa vai para a área adequada, de acordo com as pessoas e o assunto. Ela também encontra o e-mail ao qual o follow-up se refere, mesmo que seja antigo.

Feche a tarefa antes de adicionar e o texto e as opções escolhidas estarão lá na próxima vez. Os arquivos não ficam salvos. **Descartar** na mensagem remove o conteúdo.

- **Prazo**: digite um dia ou horário, como "amanhã", "próxima sex", "3 nov", "14h" ou "daqui a 2 horas", inclusive no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta regularmente. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada, como um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que The Machine tenha. Pesquise pelo texto ou remetente. Cada resultado mostra de onde veio, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado tira uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). × remove um arquivo.

Os arquivos ficam com a tarefa, e The Machine os lê quando trabalha nela. Só os arquivos já bastam: The Machine preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho real.
