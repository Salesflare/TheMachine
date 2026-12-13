---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber seu ok. Veja o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 6be41160097731b5
---
Sua Machine lê tudo o que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

## Onde ficam as tarefas

A página **Tarefas** agrupa tudo:

- **Feito agora**: no topo, aparece uma última etapa que você confirmou, como um formulário ou uma solicitação, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e você também recebe um aviso no celular.
- **Para você**: tudo o que está esperando por você, primeiro o que vence até amanhã. Cada tarefa indica **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (ela precisa primeiro de uma decisão ou resposta sua; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de um resumo de reunião ou do resumo diário, uma linha informa que é só para ler, sem nenhuma ação (**Feito** tira a tarefa da lista).
- **Mais antigos**: tarefas recolhidas que não têm novidades há uma semana (mais abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas cuja próxima etapa depende de outra pessoa (mais abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [serão enviadas mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (mais abaixo).
- **Promessas**: o que você prometeu e o que outras pessoas prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, da mais recente para a mais antiga, com o horário de conclusão, como "Feito há 5 minutos". Tarefas que parecem já estar concluídas aparecem como **Parece feito**.

Depois que você envia, uma nota curta informa para onde a tarefa foi, como "Enviado. Movido para Feito." ou "Enviado. Movido para Mais tarde até seg.". Uma resposta que só promete fazer o trabalho, como "Vou enviar até terça", mantém a tarefa aberta: "Enviado. Mantido em aberto." **Abrir** leva você até ela. A pesquisa encontra tarefas pelo título ou por quem recebeu a mensagem, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas da sua Fleet, em seguida os follow-ups de um quadro e, por fim, o restante. Dentro de cada grupo, da mais recente para a mais antiga. A tarefa continua no mesmo lugar enquanto sua Machine a prepara e quando ela é concluída: só o indicador muda. Nos outros grupos abertos, as tarefas atrasadas ou que vencem até amanhã aparecem primeiro, seguidas das mais recentes. A barra lateral mantém a mesma ordem.

Logo depois do que vence em breve vêm as tarefas mais importantes; as que estão perdendo o sentido ficam por último. Sua Machine avalia isso com base no que já sabe: o quanto cada coisa importa, uma promessa sua, um prazo nesta semana, sua proximidade com as pessoas e se a espera piora a situação ou torna a tarefa menos relevante. Não há nada para configurar nem custo extra de IA.

Com [objetivos](dashboard.md) ativados, uma tarefa que ajuda a avançar um dos seus objetivos aparece antes das outras que não vencem em breve, com **Ajuda:** e o objetivo logo abaixo.

**Parece feito** significa que sua Machine encontrou um sinal de que o trabalho foi concluído. Enquanto a tarefa continuar aberta, **Reabrir** coloca ela de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem confirma que o trabalho foi concluído, a tarefa é fechada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, ela aguarda você tocar em **Marcar como feito**.

Se uma mensagem mostrar que o trabalho foi concluído antes do primeiro aviso programado, a tarefa será fechada com a opção **Desfazer**, e o aviso será cancelado.

Uma tarefa que você já resolveu, por exemplo respondendo no Gmail ou no Slack, também é fechada automaticamente. Uma resposta que diz que há um arquivo anexado, mas não tem nenhum, não fecha a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example no lugar de sam@acmecorp.example, a tarefa diz isso claramente: "Esta pessoa não é Sam Lee." Ela mostra o endereço verdadeiro da pessoa, nunca o nome usado por quem escreveu. Sua Machine confirma a mensagem com a pessoa no endereço que você já tem, nunca com quem escreveu.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou uma resposta, indica a etapa em **Aguardando:**. Ela fica recolhida em **Aguardando outras pessoas**, acima de Volta mais tarde, até uma nova mensagem trazê-la de volta. O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio dia do prazo quando ele ainda é hoje ou na manhã seguinte quando o prazo já passou, e informa de quem ainda está aguardando uma resposta.

Quando uma tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra esse resultado em **Concluído quando**. Enviar a sua parte não fecha a tarefa: ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado. Então, ela é fechada automaticamente, com o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar, ela volta com **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, diga isso no chat.

Antes de fechar a tarefa, sua Machine compara o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só fecha quando tudo corresponde e informa o que verificou. Se algo estiver diferente, se a outra pessoa não tiver esperado sua aprovação ou se a sua parte da troca ainda estiver em aberto, a tarefa volta e explica o motivo.

Quando a resposta da outra pessoa já estiver em outra tarefa, como uma resposta a uma mensagem enviada, a tarefa que estava aguardando é fechada e aponta para a outra, com a opção **Desfazer**, para que uma resposta gere apenas uma tarefa.

Quando o resultado for aparecer em uma página pública da internet mencionada nas mensagens, como um artigo que vai listar você, sua Machine acessa essa página na hora de cobrar a outra pessoa. Se o resultado estiver lá e não estava quando a tarefa começou a aguardar, ela também verifica a página antes de fechar a tarefa. Sua Machine apenas acessa a página, como qualquer visitante, e nunca envia nada.

Se o resultado não estiver na página e o prazo ainda não tiver chegado, sua Machine acessa a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com "Verificado" ou "Não foi possível abrir" e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas novas apareçam primeiro depois de alguns dias fora. Sem novidades significa que não chegou nenhuma mensagem nova e que você não fez nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Só abrir a tarefa não conta.

Tarefas urgentes, que vencem em breve ou com um envio a caminho continuam em Para você. O mesmo vale para tarefas importantes, que pioram com a espera, que envolvem uma promessa sua ou que ajudam um objetivo, a menos que estejam perdendo o sentido. **Descartar tudo** marca todas as tarefas de Mais antigos como desnecessárias depois de uma confirmação, assim como **Não precisa** faz uma por vez, com a opção **Desfazer**. Qualquer novidade em uma delas a traz de volta para Para você.

Uma tarefa que ninguém tocou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** fecha a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa, e ela não pergunta de novo. Se não houver resposta por mais uma semana, ela fica recolhida em Volta mais tarde, e deixa de ser contada no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz ela voltar.

Uma vez por semana, um projeto que ficou parado e não tem nenhuma tarefa em aberto pode ganhar uma tarefa com uma próxima etapa específica, no máximo três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e mostra uma lista vazia. Durante uma verificação, ela desperta e avisa. Se uma verificação falhou ou está atrasada, a linha informa isso e mostra **Verificar agora** abaixo.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou só um tipo. Seu celular e computador mostram a mesma seleção. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta para a lista completa. Um alerta sobre a própria Machine, como uma peça que fica reiniciando, não é de Trabalho nem Pessoal e aparece apenas em Todos.

A linha no topo da lista também leva direto à outra opção: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o resumo mais recente da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 em aberto. Toque nela para ler o resumo novamente, com a opção **Copiar** para colar onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica em todos os seus dispositivos até o próximo resumo.

Se não houver um resumo recente, a linha mostra **Hoje até agora**: o que foi concluído hoje e o que ainda está em aberto, para Trabalho e Pessoal ou apenas para a opção selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto** em **Detalhes** permite mudar o projeto ou remover a tarefa dele. Veja [Tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área** em **Detalhes** move uma tarefa para a outra área. O que ela pode ler e de onde pode enviar mensagens também muda. **Desfazer** na nota move a tarefa de volta.

Quando uma tarefa precisa estar na sua outra área para continuar, e todas as mensagens de origem estão lá, ela é movida automaticamente e continua. Caso contrário, aparece **Mover para Trabalho**, e nada muda até você tocar nessa opção. Uma tarefa que você criou sem escolher Trabalho ou Pessoal é movida automaticamente quando sua Machine encontra a área certa. Até lá, ela não aparece em Trabalho nem em Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens de onde veio. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você marcou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas dessa empresa, e uma tarefa sobre a sua vida pessoal, como uma mensagem da família para o seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega a uma conta pessoal, como uma mensagem de cliente no WhatsApp, um pedido na sua caixa de entrada pessoal ou uma [promessa](promises.md) de trabalho, é de Trabalho desde o início.

Uma tarefa que você moveu ou colocou em uma área permanece onde você a colocou. Trabalho ou Pessoal define onde a tarefa aparece e com quem é compartilhada, nunca para onde ela responde: a resposta sempre vai para onde está a conversa, mesmo depois de uma mudança, a menos que você escolha outra opção.

Uma tarefa Pessoal desse tipo ainda responde pelo endereço de trabalho que recebeu o e-mail, e nunca aparece em uma Fleet de Trabalho ou no Graph da equipe.

Quando há duas ou mais tarefas aguardando, **Percorrer** no cabeçalho de Para você passa por elas uma de cada vez, na ordem da lista, mostrando cada rascunho completo e as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Feito**, **Adiar** e **Pular**.

Feito marca a tarefa como concluída e passa para a próxima, com a opção Desfazer. No computador, Enter envia o que está na tela, `C` pede mudanças, `D` marca a tarefa como concluída, `S` adia, `→` pula e Esc interrompe. O cabeçalho informa quanto tempo isso leva no seu ritmo, como "cerca de 2 min".

**Pedir mudanças** abre um campo no lugar dos botões. Ctrl+Enter (⌘Enter no Mac) envia o que você escreveu, e Esc volta para a tarefa. Ela mostra **Reescrevendo…** com as suas palavras, e Enter passa para a próxima enquanto o rascunho é reescrito. Quando o novo rascunho estiver pronto, ele volta no fim da sequência, marcado como **Novo rascunho**.

Uma tarefa que faz uma pergunta também aparece na sequência: **Responder** envia a sua resposta. Tarefas que ainda estão sendo preparadas entram na sequência assim que ficam prontas. No fim, a sequência contabiliza o que foi enviado ou fechado e o que ainda está sendo preparado.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, de dia e de noite. Mensagens novas do WhatsApp, Telegram e Signal chegam em cerca de 15 segundos. Ela verifica as mensagens recebidas quando há 40 mensagens aguardando ou quando a mensagem mais antiga de uma pessoa está aguardando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, dentro de uma hora.

À noite, entre 00:00 e 06:30, as verificações são pausadas: as mensagens novas continuam sendo lidas e armazenadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, Verificações mostra "Pausadas durante a noite, atualiza às 06:30". Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações voltam ao normal até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação na hora.

**Verificar agora** lê todas as fontes imediatamente. Se não houver tarefas em aberto, toque na linha da sua Machine para ver a opção, com **Detalhes**, que abre Verificações em Conexões. Se houver tarefas em aberto, a opção fica no topo da tela no computador. Uma linha curta aparece ali apenas enquanto uma verificação está em andamento ou quando uma falhou ou está atrasada. Você também pode perguntar no chat.

LinkedIn, X e Salesflare seguem seu próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que foi encontrado em todas as fontes verificadas, como "Verificadas 13 mensagens às 16:11 · nenhuma tarefa nova" ou "· 2 novas tarefas". A linha se refere apenas àquela verificação: as tarefas que já estavam na sua lista continuam aguardando normalmente. Quando uma tarefa nova fica aguardando um momento melhor, como o resumo da manhã, a linha informa até quando: "1 tarefa adiada até amanhã, às 08:30".

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras e a tarefa nova ou o motivo de não ter sido necessária, como "Você estava em cópia, um colega está respondendo" ou "A reunião já está marcada para quinta-feira". Uma conversa não mostra o motivo quando a verificação apresentou apenas um motivo vago. Toque em uma delas para ler a mensagem e o que foi dito ao redor.

As 10 primeiras aparecem de início. Toque abaixo delas para ver o restante. Um número depois de um nome, como (3), indica quantas mensagens novas aquele chat tem. Uma notificação do Android sobre uma mensagem que já aparece na lista é mostrada apenas uma vez. A linha fica visível por 12 horas após a verificação.

A contagem inclui apenas e-mails enviados para você. Suas respostas são lidas para entender o contexto e as promessas, mas não contam como e-mails novos. Os próprios e-mails da The Machine para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem listados. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

Quando uma tarefa está vinculada a uma conversa da [Caixa de entrada](inbox.md), adiá-la também adia a conversa. Marcar como concluída a última tarefa em aberto também marca a conversa como concluída. Reabrir ou tirar a tarefa do adiamento traz a conversa de volta.

**Pedir mudanças** permite dizer o que mudar: como fazer a tarefa ou, quando o rascunho estiver pronto, o que mudar nele. Se você deixar a mensagem pela metade, ela estará lá quando voltar; **Cancelar** apaga o texto.

**Marcar como feito** significa que a tarefa foi resolvida. No computador, ela fica junto dos outros botões quando todos cabem em uma linha. No celular, fica visível em uma tarefa pronta sem rascunho ou que faz uma pergunta. Nos outros casos, fica no topo de **…**. A tarefa sai da lista na hora, com a opção **Desfazer** na mensagem. Deslize a mensagem para o lado ou arraste-a para fora com o mouse para fechá-la mais rápido. A alteração permanece.

Você resolveu em outro lugar, como respondendo no Gmail ou no Slack, ou participando de uma reunião? Durante um dia após **Marcar como feito**, sua Machine vincula à tarefa o que você fez em outro lugar: seu próprio e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas de que você participou, nas contas da área Trabalho ou Pessoal da tarefa. Essa informação não aparece na tarefa. Ela faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa informação.

Para concluir a tarefa de outra forma, diga como no **Chat**. A resposta menciona apenas o que mudou, como um adiamento e até quando. Se não for possível mudar alguma coisa, como um prazo, sua Machine avisa.

Em **…**:

- **Passar…**: passe a tarefa para um colega, para [Claude Code ou Codex](hand-to-agent.md) ou [peça a alguém para revisar](ask-to-review.md).
- **Repetir…**: a tarefa [volta com uma frequência definida](recurring.md).
- **Não precisa**: a tarefa desaparece. Você pode escolher um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome** em **Detalhes** para renomear a tarefa. Você também pode pedir no chat, por exemplo: "Renomeie para…". O título que você escolher será mantido.

**Reabrir** traz de volta uma tarefa fechada. Ela também volta automaticamente quando algo novo acontece, como uma mensagem nova da outra pessoa, mas não quando você responde. A tarefa mostra quando voltou e aparece entre as mais recentes. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você precisa pagar por conta própria, de qualquer país, vira uma tarefa com o valor, a data de vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior confirma o pagamento, como uma confirmação de recebimento do remetente, a tarefa é fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só importa até determinado horário, como uma confirmação antes de uma reunião, é fechada automaticamente depois desse horário. Ela vai para **Feito / descartado** como "Não precisa mais". **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou um repasse para alguém aparecer como pronto, sua Machine verifica os chats recentes com as pessoas envolvidas, inclusive chats em grupo, e espera o Slack ler as mensagens. Quando uma mensagem posterior mostra que a tarefa já foi concluída, por exemplo, quando alguém foi consultado e aceitou, ela é fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se outra pessoa escreveu na mesma conversa depois que o rascunho foi criado, **Enviar** fica bloqueado: "Não enviado: nova mensagem na conversa". A tarefa mostra essa mensagem com as opções **Ler** e **Refazer para esta mensagem**. Toque em **Enviar** novamente para enviar o rascunho como está.

Quando uma mensagem mais recente muda os planos, como uma festa transferida para outro lugar ou uma reserva cancelada, a The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda importa acompanha os novos planos. Uma tarefa sem nada a fazer vai para **Feito / descartado** como "Não precisa", o chat explica o motivo depois de "Atualizado:" e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica curta mostra as principais opções: **Pedir mudanças** e **Não precisa**, e informa que nada é enviado até você tocar em **Enviar**. A dica desaparece de vez quando você usa o botão correspondente ou toca em ×.

No primeiro dia, o topo de Tarefas dá as boas-vindas e informa quem está esperando há mais tempo por uma resposta sua. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem se trata, a organização quando o assunto envolve uma (nunca apenas porque alguém trabalha nela), o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

Os nomes de pessoas e organizações mostram a foto ou o logotipo quando o Graph tem um. Caso contrário, mostram as iniciais. Um logotipo que não ficaria legível em tamanho pequeno, como texto branco em fundo transparente ou uma marca muito larga, também mostra as iniciais.

Às vezes, uma linha discreta informa o que não se sabe, como "Último contato há 12 dias por e-mail; nada desde então." Ela aparece quando o último contato com a pessoa é antigo ou não teve resposta, e indica canais que não estão conectados, como o WhatsApp. Sua Machine diz o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, **Conectar** ao lado dele abre essa conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título e mostra abaixo como terminou, como "Concluída: Sam assinou na terça-feira".

Acima do rascunho, uma linha discreta identifica a mensagem de origem, com o logotipo do serviço. Toque nela para abrir a conversa na mesma janela da Caixa de entrada: um chat que você pode responder diretamente, com o campo de texto, ou um e-mail aberto como conversa, com **Responder** abaixo. O rascunho mostra o logotipo do destino para você identificar rapidamente se é uma resposta no Slack ou um e-mail.

Quando o rascunho se baseia na contribuição de alguém em outro lugar, como uma sugestão de um colega no Slack, uma linha informa isso, como "Com base na mensagem de Sam em #ops". Toque nela para ler a mensagem. Ela desaparece quando uma atualização substitui o rascunho.

Um chat (Slack, WhatsApp, Telegram, Intercom…) mostra uma conversa completa, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app.

As mensagens relacionadas à tarefa aparecem marcadas como "Esta tarefa" e são abertas na visualização, em um chat e em uma conversa de e-mail. **Mostrar mensagens anteriores** ou rolar para cima mostra mensagens mais antigas. Em um e-mail, o restante da conversa aparece recolhido acima e abaixo da mensagem. **Voltar para a tarefa**, identificado por uma seta para trás no menu **⋮**, fecha a conversa e mostra a tarefa.

Em uma conversa de e-mail ou do WhatsApp, use o clipe de papel, cole uma captura de tela na resposta ou arraste arquivos para a conversa. Veja [Caixa de entrada](inbox.md#open-and-reply).

Se a conversa estiver na Caixa de entrada, **Abrir na Caixa de entrada** no menu **⋮** abre a conversa na mesma mensagem. Use o botão Voltar do navegador para retornar à tarefa.

Em um e-mail de texto simples, as mensagens antigas citadas ficam recolhidas atrás de **•••**, como no Gmail. Toque ali para vê-las. Links e endereços aparecem como links, nunca como texto bruto `<mailto:…>`.

Leia e role o e-mail enquanto as imagens ainda estão carregando.

Veja [Caixa de entrada](inbox.md#open-and-reply) para saber mais sobre títulos longos de conversas, nomes de remetentes e tabelas largas.

Uma mensagem é aberta da mesma forma na pesquisa, no Graph, nas respostas do Ask ou na última verificação, marcada como "Esta mensagem" (ou "Novas mensagens").

**Abrir no Gmail**, no menu **⋮** no canto superior direito, abre o e-mail na conta do Gmail que o recebeu. No Android, ele abre no app Gmail, se você tiver o app instalado.

Em **Detalhes**, um e-mail mostra apenas o que não aparece no cabeçalho, como endereços completos em Cc, Cco ou um endereço diferente para respostas. Se não houver nada a acrescentar, não aparecem detalhes.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes do início da conversa. **Abrir no Slack** ou o app da própria mensagem fica no menu **⋮**.

**Detalhes** mostram o nome, o projeto e a área da tarefa (toque em um deles para mudar), sua última nota e o resultado de um agente de programação. O título abre o chat. Uma tarefa concluída fica resumida; a mensagem de origem aparece em **Detalhes**.

Uma tarefa "Aguardando" tem um link para sua última mensagem enviada à pessoa, aquela que você está aguardando: "E-mail para Pat · ter".

## Crie uma tarefa

**Nova tarefa** (abaixo de **Pesquisar** no computador, **+** no celular ou `N`) cria uma tarefa para qualquer coisa. Criar uma tarefa não envia nada. Se você não escolher **Trabalho** ou **Pessoal**, ela vai para a área certa, de acordo com quem ou com o que se refere. Ela também encontra o e-mail relacionado, mesmo que seja antigo.

Se você fechar a tarefa antes de adicioná-la, o texto e as escolhas ficam salvos para a próxima vez; os arquivos, não. **Descartar** na mensagem apaga o conteúdo.

- **Prazo**: digite um dia ou horário, como "amanhã", "sex que vem", "3 nov", "14h" ou "daqui a 2 horas", também no seu idioma. O ícone de calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta com uma frequência definida. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule até 5 pessoas ou empresas relacionadas à tarefa.
- Ícone de mensagem: anexe a mensagem relacionada, como um e-mail, uma mensagem do Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que sua Machine tenha. Pesquise por texto ou remetente. Cada resultado mostra de onde veio, quem enviou e quando.
- **Arquivos**: toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado do clipe tira uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam na tarefa, e a The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: ela preenche a tarefa usando um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho original.
