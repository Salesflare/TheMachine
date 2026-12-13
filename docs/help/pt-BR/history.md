---
title: Histórico
area: connections
summary: Por padrão, um ano de e-mails, reuniões, chats e páginas do Notion mais antigas, ou tudo, para pesquisar, ler e conhecer melhor as pessoas. Nunca uma tarefa.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: cfea7be482398132
---
## O que ele mantém

Sua Machine importa cerca de um ano de e-mails, reuniões, páginas do [Notion](notion.md) e mensagens do WhatsApp, Slack e Teams, ou mais, se você escolher essa opção (veja Até quando, abaixo). Você pode encontrá-los na busca, inclusive por significado. As conversas mostram essas mensagens, e o [Calendário](calendar.md) mostra reuniões passadas.

Em **Conexões**, cada conexão informa até quando vai o histórico, por exemplo, **Histórico: até novembro de 2025**.

## O que ele adiciona ao seu Graph

Seu [Graph](graph.md) leva isso em conta: o quanto você é próximo das pessoas, quando conversou com elas pela última vez, quem conhece quem e as próprias pessoas e organizações. A linha do tempo de uma pessoa ou organização também mostra essas informações, para que o último contato esteja sempre disponível. As respostas do seu Fleet sobre "quem conhece alguém" usam essas informações das contas de trabalho, seguindo as mesmas [regras de compartilhamento](sharing-rules.md) dos novos e-mails.

Ele leva em conta cerca dos últimos 13 meses. O histórico mais antigo fica disponível para pesquisa e leitura.

## O que ele nunca faz

Ele nunca cria uma tarefa ou uma promessa, nunca conta como novidade, nunca inicia uma verificação e nunca adiciona nada a um projeto. O histórico pessoal continua pessoal, como os e-mails pessoais.

Além da busca por significado, sua assistente de IA só lê esse histórico nestes quatro casos:

- o que aparece nos resultados de uma busca, como uma pergunta que você faz ou uma tarefa em andamento
- e-mails com detalhes de reservas, para [viagens e eventos](calendar.md#trips-and-events)
- um [resumo de reunião](calendar.md#ready-for-your-meetings): notas de reuniões anteriores e algumas mensagens antigas com as pessoas que você vai encontrar
- as mensagens que você mesmo escreveu, por e-mail ou em chats, para aprender como você trabalha (veja Anotações das suas próprias mensagens, abaixo)

## Quando ele funciona

Ele começa depois da primeira análise das suas mensagens. Para cada conexão, só começa quando a primeira semana de mensagens estiver disponível. Isso também vale para conexões que você adicionar depois. Ele funciona devagar em segundo plano e pausa enquanto uma verificação ou sincronização está em andamento, quando um serviço pede que ele diminua o ritmo ou quando falta espaço na sua Machine. Mensagens novas sempre têm prioridade.

Quando o histórico de uma caixa de e-mail termina de ser importado, sua Machine lê os e-mails mantidos mais uma vez para identificar detalhes de reservas e ingressos. Assim, reservas antigas também aparecem em [viagens e eventos](calendar.md#trips-and-events). Ela faz isso no mesmo ritmo lento e pelas mesmas razões que as pausas acima.

Ela usa o acesso que cada conexão já tem. Você não precisa aprovar nada novo.

## Anotações das suas próprias mensagens

Depois que o histórico e as mensagens novas de uma caixa de e-mail do Gmail estiverem disponíveis, sua Machine lê uma vez os e-mails que você mesmo escreveu e registra como você trabalha: suas tarifas e condições, como prefere que as coisas sejam feitas e do que você cuida.

A leitura de mensagens do Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e outros serviços de e-mail, além do que você escreve conforme chega, cerca de uma vez por dia, está em fase de testes: `history_notes_channels` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) ativa esse recurso.

As anotações aparecem em **Aprendizado**, em **O que aprendi**, cada uma com o lugar e a data em que você escreveu e as suas próprias palavras. Você pode **Editar** ou **Remover** qualquer anotação. Uma anotação removida não volta, mesmo que você diga a mesma coisa de novo.

- Só contam as suas próprias palavras. O que outra pessoa pediu não diz como você trabalha, assim como uma reação, uma citação ou uma mensagem encaminhada.
- Só ficam as informações que continuam valendo: "Nunca atendo ligações antes das 10" fica, mas "mande amanhã" não.
- O que você contou a um cliente fica com esse cliente. Só o que você contou apenas aos seus colegas vale para todos.
- A leitura usa o que sua Machine já tem. Ela não pede nada ao Slack, WhatsApp ou qualquer outro serviço.
- Algo que você contou a um cliente fica na página do Graph desse cliente. Só vale para todos quando você contou apenas aos seus colegas: por e-mail ou mensagem direta. Chats em grupo e canais do Slack nunca criam uma regra para todos. Várias pessoas da mesma empresa ainda contam como um único cliente. Uma negociação de um cliente continua sendo desse cliente, mesmo que você tenha contado a um colega. Em outros chats em grupo, só ficam as informações sobre uma pessoa, como quem cuida de uma tarefa.
- Se uma mensagem sua mais recente mudar alguma informação, ela prevalece, e a informação substituída sai de O que aprendi. Você pode **Desfazer** em **Alterações**. Uma mensagem antiga que chegar depois nunca substitui uma mais recente.
- Cada conexão é analisada separadamente, em qualquer idioma que você escrever.
- Uma regra escrita duas vezes, com outras palavras, de dois pontos de vista ou em partes (um objetivo e o que você quer alcançar), fica registrada uma só vez.
- Se uma anotação disser apenas "ele" ou "ela", o nome da pessoa é identificado pela sua mensagem ou a anotação é descartada.
- Trabalho ou Pessoal depende do motivo: reservar uma noite para o ensaio do seu coral é Pessoal, mesmo que você tenha contado a um cliente. Uma anotação Pessoal não aparece no trabalho.
- Nunca é uma tarefa, uma promessa ou uma resposta. O que já passou continua no passado.

Ele funciona em segundo plano depois da primeira análise, espera enquanto uma verificação ou tarefa está sendo preparada, respeita os limites do seu plano como outros processos em segundo plano e usa no máximo 8 interações curtas por rodada. `history_notes: false` no arquivo de configurações desativa esse recurso.

## Até quando

Cerca de um ano. Para mudar esse período em uma conexão, abra o cartão dela em **Conexões**, depois **Detalhes**, e escolha **Histórico**: **Desativado**, **1 ano**, **2 anos** ou **Todos**. Um período mais longo continua de onde a importação parou; um período mais curto mantém o que já foi importado. No seu próprio computador, `history_days` no arquivo de configurações define o período para todas as conexões (0 desativa o recurso ou use `"all"`). O Telegram e outras fontes não importam histórico antigo.

**Todos** vai até o começo do histórico disponível na fonte, no mesmo ritmo lento, depois das mensagens novas e do primeiro ano ou dos primeiros dois anos de todas as outras conexões. Uma caixa de e-mail com 100.000 e-mails leva cerca de um dia e meio e ocupa de 0,3 a 1,5 GB em disco.

As mensagens do LinkedIn e do X vão até 90 dias atrás e são lidas bem devagar: algumas leituras pequenas por hora, só durante o dia. Se o site restringir o acesso, a leitura pausa por um dia para manter sua conta segura (`social_history_days`, 0 desativa esse recurso).
