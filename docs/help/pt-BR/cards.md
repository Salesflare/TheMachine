---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para você aprovar. Entenda o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: aee5e2085e3da453
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que ele envolva várias mensagens.

Uma conversa que você já respondeu, um atendimento que sua equipe está resolvendo ou uma proposta que ninguém pediu geralmente não entra na sua lista.

## Onde ficam as tarefas

A página **Tarefas** agrupa as tarefas:

- **Feito agora**: no topo, uma última etapa que você confirmou, como o envio de um formulário ou a resolução de um problema, foi concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo que está esperando por você, começando pelo que vence até amanhã. Cada tarefa mostra **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (ela depende primeiro de uma decisão ou resposta sua; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo para uma reunião ou do resumo diário, uma linha que indica que é só para ler, sem nada a fazer (**Feito** remove a tarefa).
- **Mais antigos**: tarefas recolhidas, sem novidades há uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [chegam mais tarde](send-later.md) e tarefas sem resposta a **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, começando pelas mais recentes, com o horário em que foram concluídas, como "Concluída há 5 minutos". Tarefas que parecem já estar concluídas têm a marca **Parece feito**.

Às vezes, uma tarefa preparada tem uma observação curta sobre uma escolha que sua Machine fez, como o motivo de ter escolhido outro horário. Toque na observação para ler a mensagem anterior ou ver o que sua Machine aprendeu. Etapas comuns não têm observações. Ela usa fontes da própria área da tarefa e não inclui fontes mantidas em sigilo.

Depois que você envia, uma observação curta informa para onde a tarefa foi, como "Enviada. Movida para Feito." ou "Enviada. Movida para Volta mais tarde até seg.". Uma resposta que só promete o trabalho, como "Vou enviar até terça", mantém a tarefa aberta: "Enviada. Mantida aberta." **Abrir** leva você até ela. A pesquisa encontra tarefas pelo título ou pela pessoa para quem foram enviadas, inclusive em Volta mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas da sua Fleet, os follow-ups dos quadros e, por fim, o restante. Em cada grupo, as tarefas mais recentes aparecem primeiro. A tarefa mantém sua posição enquanto sua Machine a prepara e quando é concluída: só a marca muda. Nos outros grupos abertos, as tarefas atrasadas ou que vencem até amanhã aparecem primeiro, e as demais vêm da mais recente para a mais antiga. A barra lateral mantém a mesma ordem.

Depois do que vence em breve, aparecem as tarefas mais importantes. As que estão perdendo o sentido ficam por último. Sua Machine avalia isso com base no que já sabe: a importância, uma promessa que você fez, um prazo nesta semana, a proximidade entre você e as outras pessoas e se esperar piora a situação ou torna a tarefa menos relevante. Você não precisa configurar nada, e não há custo extra de IA.

Com os [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um indício de que o trabalho foi concluído. Enquanto a tarefa estiver aberta, **Reabrir** coloca ela de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que a tarefa foi concluída, ela é encerrada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, ela espera você tocar em **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi concluído antes da primeira notificação agendada, a tarefa será encerrada com a opção **Desfazer**, e a notificação será cancelada.

Uma tarefa que só precisa de uma resposta é encerrada automaticamente quando sua Machine lê a resposta que você enviou, por exemplo, no Gmail ou no Slack. Um emoji sozinho ou uma resposta dizendo que um arquivo está anexado quando não está não encerra a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example no lugar de sam@acmecorp.example, a tarefa deixa isso claro: "Esta pessoa não é Sam Lee." Ela mostra a pessoa pelo endereço verdadeiro, nunca pelo nome que ela usou. Sua Machine verifica a mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda espera por outra pessoa, como uma revisão ou uma resposta, mostra a etapa depois de **Aguardando:**. Ela fica recolhida em **Aguardando outras pessoas**, acima de Volta mais tarde, até uma nova mensagem trazer a tarefa de volta.

O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio dia do prazo se ele for mais tarde, ou na manhã seguinte se o prazo já tiver passado. Ela informa quem ainda precisa responder, e o botão é **Escreva uma mensagem de lembrete**: um rascunho curto para você revisar e enviar. O resumo anterior fica em **Detalhes**.

Abra a conversa pela linha da fonte da tarefa para escrever seu próprio lembrete. Depois do envio, a tarefa volta para **Aguardando outras pessoas** até a próxima verificação. Se a resposta era sua responsabilidade, a tarefa pode passar para **Feito** quando a resposta resolver a questão. Uma resposta que só promete o trabalho mantém a tarefa aberta.

Quando a tarefa depende de um resultado entregue por outra pessoa, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar sua parte não encerra a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Depois, é encerrada automaticamente com o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, a tarefa volta com **Escreva uma mensagem de lembrete**. Para mudar o que conta como concluído, diga isso no chat.

Antes de encerrar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra a tarefa quando tudo corresponde e informa o que verificou. Se algo estiver diferente, se não tiverem esperado sua aprovação ou se a sua parte de uma troca ainda estiver pendente, a tarefa volta e explica o motivo.

Quando a resposta já aparece em outra tarefa, como uma resposta para a pessoa, a tarefa que estava aguardando é encerrada e indica a outra, com a opção **Desfazer**, para que uma resposta gere uma única tarefa.

Quando o resultado aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai incluir seu nome, sua Machine lê a página na hora de cobrar a pessoa. Se o resultado estiver lá e não estava quando a tarefa começou a aguardar, ela também verifica a página antes de encerrar a tarefa. Sua Machine só lê a página, como qualquer visitante, e nunca envia nada.

Se o resultado não aparecer na página e o prazo ainda não tiver chegado, sua Machine lê a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas novas apareçam primeiro quando você voltar depois de alguns dias. Não há novidades quando não chega uma mensagem nova e você não faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só abrir a tarefa não conta.

As tarefas urgentes, as que vencem em breve e as que estão prestes a ser enviadas continuam em Para você. O mesmo vale para as importantes, as que pioram se você esperar, as que você prometeu e as que ajudam em um objetivo, a menos que estejam perdendo o sentido. **Descartar tudo** marca todas as tarefas de Mais antigos como não necessárias após uma confirmação, assim como **Não precisa** faz com uma tarefa por vez, com a opção **Desfazer**. Se algo novo acontecer em uma tarefa, ela volta para Para você.

Uma tarefa que ninguém abriu por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa, e ela não pergunta de novo. Se não houver resposta por mais uma semana, ela é recolhida em Volta mais tarde, e deixa de ser contabilizada no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz ela voltar.

Uma vez por semana, um projeto que ficou parado e não tem nada em aberto pode gerar uma tarefa com uma próxima etapa específica, no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e a lista fica vazia. Enquanto verifica, ela desperta e avisa. Se uma verificação falhar ou atrasar, a linha informa isso e mostra **Verificar agora**.

**Todos**, **Trabalho** e **Pessoal**, no topo da barra lateral, mostram todas as tarefas ou só as de um tipo. Seu celular e computador mostram a mesma opção. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta para a lista completa. Um alerta sobre a própria Machine, como uma peça que fica reiniciando, não é de Trabalho nem Pessoal e aparece somente em Todos.

A linha no topo da lista também permite alternar diretamente para a outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o nome do seu resumo mais recente da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 abertas. Toque na linha para ler o resumo de novo, com **Copiar** para colar onde quiser. Depois que você abre o resumo ou toca no **×**, ele aparece em todos os seus dispositivos até o próximo resumo.

Quando mais de três itens extras aparecem juntos ali, como o resumo, as etapas de configuração, uma conquista, uma oferta ou Feito agora, eles são agrupados em uma linha com seus nomes, começando pelo que mais precisa de você. Toque em um nome para abrir o item ou em **Todos** com o número deles para abrir todos, inclusive os que não couberam na linha. Três itens ou menos aparecem normalmente. Um limite de uso, **Precisa de você** e outros avisos nunca são agrupados.

Sem um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que ainda está aberto, para Trabalho e Pessoal ou só para a opção selecionada nos filtros.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto**, em **Detalhes**, permite mudar o projeto ou remover a tarefa dele. Veja [as tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área**, em **Detalhes**, move uma tarefa para sua outra área. O que ela pode ler e enviar também muda com ela. **Desfazer**, na mensagem, move a tarefa de volta.

Quando uma tarefa precisa estar na sua outra área para continuar e todas as mensagens de origem estão nessa área, ela é movida para lá e continua automaticamente. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar no botão. Uma tarefa que você adicionou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine descobre a área certa. Até lá, ela não aparece como Trabalho nem Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de onde veio. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de entrada de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa. Uma tarefa sobre sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega a uma conta pessoal, como uma mensagem de um cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) relacionada ao trabalho, é de Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área sempre fica onde você deixou. Trabalho ou Pessoal define onde ela aparece e com quem é compartilhada, nunca de onde ela responde: a resposta sempre vai para onde está a conversa, mesmo depois de uma mudança, a menos que você escolha outra opção.

Uma tarefa Pessoal assim ainda responde pelo endereço de trabalho que recebeu o e-mail, e nunca aparece em uma Fleet de Trabalho ou no Graph da equipe.

Com duas ou mais tarefas aguardando, **Percorrer**, no cabeçalho de Para você, passa por elas uma de cada vez, na ordem da lista, mostrando cada rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar**, **Não precisa** e **Pular**. No celular, Adiar e Não precisa ficam em **⋯**.

Feito e Não precisa encerram a tarefa e passam para a próxima, com a opção Desfazer. No computador, `O` inicia o processo, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como concluída, `S` adia, `N` marca como não necessária, `→` pula, `←` volta para uma tarefa pulada, `Z` desfaz a ação e Esc encerra. Cada botão mostra o atalho correspondente. O botão informa quanto tempo as tarefas levam no seu ritmo, como "2 min". Nada é enviado sem sua aprovação.

**Pedir mudanças** abre uma caixa no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. Ela mostra **Reescrevendo…** com suas palavras, e Enter avança enquanto o texto é reescrito. Quando o novo rascunho fica pronto, ele volta no fim da sequência, marcado como **Novo rascunho**.

Se houver uma sugestão de edição abaixo da caixa, toque nela para pedir essa mudança na hora.

Uma tarefa que faz uma pergunta para você também aparece na sequência: **Responder** envia sua resposta. Tarefas que ainda estão sendo preparadas entram assim que ficam prontas. No fim, a sequência contabiliza o que foi enviado ou encerrado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, de dia e de noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica as mensagens quando há 40 esperando ou quando a mensagem mais antiga de uma pessoa está esperando há 15 minutos. Newsletters, notificações e comprovantes entram na próxima verificação, em até uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas: as mensagens novas ainda são lidas e guardadas, e todas são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, as verificações mostram "Pausadas durante a noite. Atualização às 06:30". Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa à noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre faz a verificação na hora.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas abertas, toque na linha da sua Machine para ver **Detalhes**, que abre a seção Verificações em Conexões. Se houver tarefas abertas, toque em **Verificado às 10:03**, no topo: a tela mostra o que a última verificação leu e o que aconteceu, com a opção **Verificar agora**. Esse espaço também informa quando uma verificação está em andamento, falhou ou atrasou. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que foi encontrado em cada fonte lida, como "13 mensagens verificadas às 16:11 · nenhuma tarefa nova" ou "· 2 tarefas novas". Ela se refere somente a essa verificação: as tarefas que já estavam na lista continuam como estão. Quando uma tarefa nova espera por um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa adiada até amanhã às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras e a tarefa nova ou o motivo de não ter sido necessária, como "Só em cópia, uma pessoa da equipe está respondendo" ou "Reunião marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação deu apenas uma explicação vaga. Toque em uma conversa para ler a mensagem e o que foi dito ao redor dela.

As primeiras 10 aparecem na tela. Toque abaixo delas para ver as demais. Um número depois de um nome, como (3), indica quantas mensagens novas esse chat tem. Uma notificação do Android sobre uma mensagem que já aparece na lista só aparece uma vez. A linha fica visível por 12 horas após a verificação.

Ela contabiliza somente as mensagens enviadas para você. Suas respostas são lidas para dar contexto e registrar promessas, mas não contam como e-mails novos. Os próprios e-mails da The Machine para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem exibidos. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Em **Revisar e enviar**, a linha **Para** mostra para onde vai uma mensagem de chat. Se for um grupo, isso aparece primeiro, com o nome e o número de pessoas, como "Grupo do WhatsApp · Equipe · 5 pessoas". Em um canal do Slack, a conversa mostra o canal abaixo de **Onde**. Em um chat privado, mostra a pessoa.

Quando uma tarefa está vinculada a uma conversa de e-mail na [Caixa de entrada](inbox.md), marcar como concluída a última tarefa em aberto também marca a conversa como concluída. Reabrir a tarefa faz a conversa voltar. Um chat continua na Caixa de entrada até você marcar o próprio chat como concluído. Adiar uma tarefa nunca adia a conversa.

**Pedir mudanças** informa o que deve ser alterado: como fazer ou, quando um rascunho estiver pronto, o que mudar nele. Se você começar a escrever e sair antes de terminar, o texto estará lá quando voltar. **Cancelar** descarta o texto.

Depois de **Salvar alterações**, a tarefa continua onde está e mantém o rascunho atual visível, esmaecido e aberto como você deixou. A caixa se fecha, e o que você pediu aparece abaixo de **Fazendo sua alteração…**. **Enviar** volta a aparecer com o novo rascunho, que substitui o anterior. Se a mudança falhar, o rascunho anterior continua, com uma explicação curta.

Um rascunho preparado pode mostrar a opção **Outra abordagem** logo abaixo. Abra para ler o segundo rascunho ou mantenha o primeiro. Veja [Fazer](do-it.md) para saber como usar o segundo rascunho ou pedir uma edição.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, aparece junto dos outros botões quando eles cabem em uma linha. No celular, fica visível em uma tarefa pronta sem rascunho ou que faz uma pergunta. Caso contrário, fica no topo do menu **…**. A tarefa sai da lista imediatamente, com a opção **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste-a para fora com o mouse para encerrá-la mais rápido. A alteração permanece.

Fez isso em outro lugar, como responder no Gmail ou no Slack, ou participar de uma reunião? Por um dia depois de **Marcar como feito**, sua Machine vincula à tarefa o que você fez em outro lugar: seu e-mail ou mensagem de chat para as pessoas envolvidas ou uma reunião da qual você participou com elas, nas contas das áreas Trabalho ou Pessoal. Isso não aparece na tarefa. Faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove o vínculo.

Para concluir de outra maneira, diga isso no **Chat** da tarefa. A resposta informa só o que mudou, como o adiamento e até quando. Se não for possível mudar algo, como uma data de vencimento, ela avisa.

No menu **…**:

- **Passar…**: atribua a tarefa a uma pessoa da equipe, ao [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta regularmente](recurring.md).
- **Não precisa**: a tarefa desaparece. Se quiser, escolha o motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome**, em **Detalhes**, para renomear a tarefa. Você também pode pedir isso no chat, como "Renomeie para …". O título é mantido.

**Reabrir** traz de volta uma tarefa encerrada. Ela também volta automaticamente quando algo novo acontece, como uma mensagem nova da outra pessoa, mas não quando você responde. A tarefa informa quando voltou e aparece como nova na lista. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você precisa pagar por conta própria, em qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento indicados na conta. Contas pagas automaticamente, como por débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior confirma que o pagamento foi recebido, a tarefa é encerrada automaticamente. **Desfazer** traz ela de volta por um dia.

Uma tarefa que só faz sentido até determinado horário, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não é mais necessária". **Desfazer** traz ela de volta por um dia.

Antes que uma mensagem ou uma tarefa passada para outra pessoa apareça como pronta, sua Machine verifica as conversas recentes com as pessoas envolvidas, inclusive conversas em grupo, e espera o Slack ler as mensagens. Se uma mensagem posterior mostrar que a tarefa já foi concluída, como quando pediram algo e a pessoa aceitou, ela é encerrada automaticamente. **Desfazer** traz ela de volta por um dia.

Se outra pessoa escrever na mesma conversa depois que o rascunho for criado, **Enviar** pausa o envio: "Não enviado: há uma mensagem nova na conversa". A tarefa mostra essa mensagem com **Ler** e **Refazer para esta mensagem**. Toque em **Enviar** de novo para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa transferida para outro local ou uma reserva cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda é necessária acompanha os novos planos. Uma tarefa sem nada para fazer vai para **Feito / descartado** como "Não precisa". No chat, aparece "Atualizado:" e o motivo. **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica rápida mostra as principais ações: **Pedir mudanças** e **Não precisa**, e lembra que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez quando você usa o botão correspondente ou toca em ×.

No seu primeiro dia, uma mensagem de boas-vindas aparece no topo de Tarefas e identifica quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem se trata, a organização quando for relevante (não só porque a pessoa trabalha lá), o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

Se o Graph tiver uma foto ou um logotipo, ele aparece ao lado do nome ou da organização. Caso contrário, aparecem as iniciais. Logotipos que não ficam legíveis nesse tamanho, como os brancos em um fundo transparente ou os logotipos horizontais com o nome completo, também são substituídos pela inicial.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato por e-mail há 12 dias. Nada desde então." Ela aparece quando o último contato é antigo ou não teve resposta, e identifica canais que não estão conectados, como o WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando ela menciona um canal que não está conectado, **Conectar**, ao lado do nome, abre as opções dessa conexão.

O título diz o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título e mostra abaixo como terminou, como "Concluída: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta indica a mensagem de origem e mostra o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder diretamente, com a caixa de texto, ou um e-mail como conversa, com **Responder** logo abaixo. O rascunho mostra o logotipo do destino, para você ver de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho usa informações que alguém enviou em outro lugar, como a sugestão de uma pessoa da equipe no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Essa informação desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) aparece como uma conversa, da mais antiga para a mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens da tarefa são marcadas como "Esta tarefa" e aparecem abertas, em um chat e em uma conversa de e-mail. **Mostrar mensagens anteriores** ou rolar a tela para cima mostra as mensagens mais antigas. Em um e-mail, o restante da conversa fica recolhido acima e abaixo da mensagem. **Voltar para a tarefa**, identificado por uma seta de voltar no menu **⋮**, fecha a conversa e mostra a tarefa.

Em uma conversa de e-mail ou do WhatsApp, use o clipe, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na sua Caixa de entrada, **Abrir na Caixa de entrada**, no menu **⋮**, abre a mensagem correspondente. Use o botão Voltar do navegador para voltar à tarefa.

Em um e-mail de texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque nesse botão para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e role a tela de um e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem também pode ser aberta da mesma forma pela pesquisa, pelo Graph, pelas respostas do Ask ou pela última verificação. Ela aparece marcada como "Esta mensagem" (ou "Mensagens novas").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail que o recebeu. No Android, o e-mail abre no app Gmail, se estiver instalado.

**Detalhes** de um e-mail mostram somente o que não aparece no cabeçalho, como os endereços completos em Cc, Bcc ou um endereço diferente para respostas. Se não houver mais nada a mostrar, essa seção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou o app da própria mensagem aparece no menu **⋮**.

**Detalhes** mostra o nome, o projeto e a área da tarefa (toque em um deles para mudar), sua última observação e o resultado de um agente de programação. Toque no título para abrir o chat. Uma tarefa concluída fica resumida; a mensagem de origem aparece em **Detalhes**.

Uma tarefa marcada como "Aguardando" inclui um link para sua última mensagem à pessoa e para aquela cuja resposta você está esperando: "E-mail para Pat · ter.".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer assunto. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, ela vai para a área certa, de acordo com as pessoas envolvidas e o assunto. Ela também encontra o e-mail relacionado ao follow-up, mesmo que seja antigo.

Se você fechar a tarefa antes de adicioná-la, o texto e as opções serão mantidos para a próxima vez. Os arquivos, não. Toque em **Descartar** na mensagem para removê-los.

- **Prazo**: digite um dia ou horário, como "amanhã", "próxima sex.", "3 nov.", "14h" ou "daqui a 2 horas". Você também pode escrever no seu idioma. O ícone do calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta regularmente. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule as pessoas ou empresas relacionadas à tarefa, até 5.
- Ícone de mensagem: anexe a mensagem relacionada, como um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que The Machine tenha. Pesquise pelo texto ou pelo remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado do clipe tira uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam na tarefa, e The Machine os lê quando trabalha nela. Você pode adicionar só arquivos: ela preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho original.
