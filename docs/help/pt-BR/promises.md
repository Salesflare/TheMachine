---
title: Promessas
area: cards
summary: O que você prometeu fazer e o que prometeram a você. Acompanhadas automaticamente.
covers: promises
code: dashboard.html, assistant.py, machine/todos/refunds.py
order: 6
translated: 3985ea228eb4bb4d
---
Acompanhe o que você prometeu e o que prometeram a você. Sua Machine identifica promessas nas suas mensagens automaticamente.

## Onde encontrar

Na página Tarefas, em **Promessas**:

- O que você disse que faria e para quem: **Você prometeu**.
- O que outras pessoas disseram que fariam: **Prometido a você**.

Cada promessa tem um menu **⋯**:

- **Fazer**, nas suas promessas: ela vira uma tarefa na hora, e sua Machine a prepara. **Lembrar**, nas promessas de outras pessoas: sua Machine cria um follow-up curto no lugar onde a promessa foi feita, enquanto você continua na lista. Uma nota curta avisa que ele está a caminho, com a opção **Abrir tarefa**, e a promessa mostra “uma tarefa agora”. Nada é enviado até você enviar. Se a promessa já for uma tarefa, ela abre essa tarefa.
- **Marcar como feito**: a promessa foi cumprida.
- **Não vai acontecer**: a promessa não será cumprida, então sua Machine para de acompanhá-la, sem criar uma tarefa.

Uma promessa em aberto também vira uma tarefa automaticamente perto da data: as suas na manhã anterior, para você ter um dia para fazê-las; as de outras pessoas na manhã seguinte, se ainda estiverem em aberto. Ela também aparece no dia correspondente no [Calendário](calendar.md). Se já virou uma tarefa, a promessa leva até ela. **Marcar como feito** ou **Não vai acontecer** também fecha essa tarefa. Quando sua Machine identifica que ela foi concluída, as duas são fechadas, com uma observação informando isso.

Uma resposta que só promete fazer o trabalho, como “Vou enviar os arquivos até terça-feira”, não conclui a tarefa. Ela continua em aberto com essa data, e a promessa leva até ela. A revisão do envio informa isso antes de você enviar. Se você editar a mensagem primeiro, a promessa e a data antigas são removidas no momento do envio. Depois, sua Machine verifica o texto enviado e restaura as promessas e datas que ainda estiverem nele.

Prometeram algo em troca, como um mês grátis quando enviarem os comentários? Isso vira uma tarefa só: ela fica aguardando a parte da outra pessoa e informa que a sua vem depois. Quando a parte dela chegar, é a sua vez.

Se a promessa já tiver sido cumprida, como uma resposta que você enviou ou uma reunião em que o assunto foi resolvido, ela é fechada automaticamente, sem criar uma tarefa.

Quando alguém responde a uma promessa que fez, ela continua em aberto até a resposta mostrar que foi cumprida. Um “Claro” ou o cumprimento de apenas parte da promessa não é suficiente. Se um lembrete estiver prestes a ser enviado, ele será cancelado, e a tarefa continuará em aberto com a observação “A pessoa escreveu novamente”. Uma resposta automática de ausência não muda nada.

Se a pessoa der uma nova data, como “melhor na semana que vem”, a mesma promessa e a tarefa correspondente são adiadas, sem criar outra tarefa. A página da promessa mostra a nova data e a mensagem mais recente.

Uma promessa sem data recebe um dia de follow-up: três dias depois de você fazê-la ou uma semana depois de outra pessoa fazê-la. Se ainda estiver em aberto, vira uma tarefa.

As promessas do Slack mostram o nome da pessoa.

Uma promessa por e-mail de alguém para quem você nunca escreveu também é registrada, com a indicação **remetente não verificado**: é só a palavra da pessoa. A tarefa começa com “Não verificado: você nunca escreveu para essa pessoa antes.”

## Reembolsos

Quando uma loja, companhia aérea, locador ou seguradora promete devolver seu dinheiro, como um reembolso por um pedido cancelado ou uma solicitação aprovada, sua Machine registra o valor, quem vai pagar e a data prevista para o dinheiro chegar. A promessa aparece em **Prometido a você**. Isso só acontece quando a mensagem deixa os três pontos claros.

Se o dinheiro chegar primeiro, como em um e-mail informando que o “reembolso foi processado”, em um aviso do serviço de pagamento ou em uma notificação do app do banco no celular, a promessa é fechada automaticamente, sem criar uma tarefa.

O dinheiro não chegou até essa data? Uma tarefa discreta é criada: “Cobrar o reembolso de €42 de …”, com um e-mail curto para a pessoa, mencionando o número do pedido ou do protocolo. Nada é enviado até você enviar. Se for de uma reserva em uma das suas [Viagens](calendar.md#your-next-trip-above-your-to-dos), ela pode mencionar a viagem. Se o dinheiro chegar mesmo assim, a tarefa é fechada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

O [resumo semanal](weekly-recap.md) conta as promessas cumpridas e as que continuam em aberto. No seu próprio computador, `assistant promises` lista essas promessas em um terminal.
