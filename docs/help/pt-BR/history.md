---
title: Histórico
area: connections
summary: Um ano de e-mails antigos, reuniões, chats e páginas do Notion, por padrão, ou tudo, para pesquisar, ler e conhecer as pessoas. Nunca vira tarefa.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 178f1cc22d06b1fe
---
## O que fica salvo

Sua Machine importa cerca de um ano de e-mails antigos, reuniões, páginas do [Notion](notion.md) e mensagens do WhatsApp, Slack e Teams, ou mais, se você escolher essa opção (veja Quanto tempo para trás, abaixo). A busca encontra esses itens, inclusive por significado, as conversas mostram as mensagens, e o [Calendário](calendar.md) mostra as reuniões passadas.

Cada conexão em **Conexões** informa até quando ela volta, por exemplo, **Histórico: até** novembro de 2025.

## O que isso acrescenta ao seu Graph

Seu [Graph](graph.md) leva isso em conta: o quanto você é próximo das pessoas, quando falou com elas pela última vez, quem conhece quem e as próprias pessoas e organizações. A linha do tempo de uma pessoa ou organização também mostra essas informações, para que o último contato esteja sempre lá. As respostas do Fleet sobre "quem conhece alguém" usam essas informações das contas de trabalho, seguindo as mesmas [regras de compartilhamento](sharing-rules.md) dos novos e-mails.

Ele leva em conta cerca dos últimos 13 meses. O histórico mais antigo fica disponível para pesquisar e ler.

## O que nunca faz

O histórico, por si só, nunca cria uma tarefa nem uma promessa, nunca conta como novidade, nunca inicia uma verificação e nunca é adicionado a um projeto. O histórico pessoal continua pessoal, assim como os e-mails pessoais.

E-mails com mais de um mês que só aparecem agora também contam como histórico, por exemplo, mensagens antigas que você arquiva ou move para outra pasta. Tarefas criadas com base nesses e-mails antes disso, que você não alterou, são encerradas uma vez como Não precisa, com a opção **Desfazer** por um dia.

Além da busca por significado, seu modelo de IA lê esse conteúdo nestes casos:

- o que aparece em uma busca, como na resposta a uma pergunta sua ou em uma tarefa que está sendo feita
- e-mails com detalhes de reservas, para [viagens e eventos](calendar.md#trips-and-events)
- um [resumo para a reunião](calendar.md#ready-for-your-meetings): notas de reuniões anteriores e algumas mensagens antigas com as pessoas que você vai encontrar
- as mensagens que você mesma escreveu, para aprender como trabalha, incluindo decisões duradouras, motivos, alternativas e suposições que você apresentou
- se você adicionar **O que mudou?** em [Rotinas](routines.md), e-mails antigos e mensagens de chat que correspondam a novas mensagens do mesmo tipo, Trabalho ou Pessoal

## Quando é executado

O processo começa depois da primeira análise das suas mensagens. Para cada conexão, só começa quando a primeira semana de dados estiver disponível. Isso também vale para uma conexão que você adicionar mais tarde. Ele é executado lentamente em segundo plano e pausa enquanto uma verificação ou sincronização está em andamento, quando um serviço pede para reduzir o ritmo ou quando falta espaço na sua Machine. As mensagens novas sempre têm prioridade.

Quando o histórico de uma caixa de entrada estiver disponível, sua Machine lê mais uma vez os e-mails que mantém para encontrar detalhes de reservas e ingressos. Assim, reservas antigas também aparecem em [viagens e eventos](calendar.md#trips-and-events). O processo é igualmente lento e pausa pelos mesmos motivos.

Ele usa o acesso que cada conexão já tem. Você não precisa aprovar nada de novo.

## Notas das mensagens que você escreveu

Quando o histórico e as novas mensagens de uma caixa de entrada do Gmail estiverem disponíveis, sua Machine lê uma vez os e-mails que você mesma escreveu e guarda informações sobre como trabalha: seus preços e condições, como prefere que as coisas sejam feitas e do que você cuida.

A leitura também de mensagens do Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e outros e-mails, além do que você escreve conforme chega, cerca de uma vez por dia, está em fase de testes: `history_notes_channels` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) ativa esse recurso.

As informações aparecem em **Aprendizado**, em **O que aprendi**, cada uma com o local e a data em que você escreveu e as suas próprias palavras. Você pode **Editar** ou **Remover** qualquer uma delas. Uma informação removida nunca volta, mesmo que você diga a mesma coisa de novo.

- Só contam as suas próprias palavras. O que outra pessoa pediu não mostra como você trabalha, nem uma reação, citação ou mensagem encaminhada.
- Só ficam as informações duradouras: "Nunca atendo ligações antes das 10" fica salvo, mas "mande amanhã" não.
- O que você disse a um cliente fica associado a ele. Só vale para todos o que você disse apenas aos seus próprios colegas.
- O que você disser sobre si mesma, seu produto ou sua Casa fica registrado como seu, em O que aprendi, nunca associado à pessoa com quem você falou. A página dessa pessoa só lista o que diz respeito a ela, como o preço ou o pedido dela, mencionado pelo nome.
- Ele lê o que sua Machine já tem. Não busca nada no Slack, WhatsApp ou em qualquer outro serviço.
- Algo que você disse a um cliente fica associado a ele, na página dele no Graph. Só vale para todos quando você disse isso apenas aos seus próprios colegas, por e-mail ou mensagem direta. Conversas em grupo e canais do Slack nunca criam uma regra para todos. Várias pessoas no mesmo cliente ainda são um único cliente. Um negócio de um cliente continua associado a ele, mesmo que você tenha falado dele com um colega. Nas outras conversas em grupo, só fica salvo o que diz respeito a uma pessoa, como quem faz uma tarefa.
- Quando uma mensagem sua mais recente muda algo, a mais recente prevalece, e o que ela substitui sai de O que aprendi, com a opção **Desfazer** em **Alterações**. Uma mensagem antiga que chega depois nunca substitui algo mais recente.
- Cada conexão é analisada separadamente, em qualquer idioma que você escreva.
- Uma regra que você escreveu duas vezes, com outras palavras ou de dois pontos de vista, ou em partes, como um objetivo e sua meta, fica registrada uma vez só.
- Uma nota que só diria "ele" ou "ela" identifica a pessoa com base na sua mensagem ou é deixada de fora.
- O conteúdo é classificado como Trabalho ou Pessoal de acordo com o motivo: reservar uma noite para o ensaio do seu coral é Pessoal, mesmo que você tenha contado isso a um cliente. Uma nota Pessoal não aparece no trabalho.
- Nunca é uma tarefa, uma promessa ou uma resposta. O que já acabou continua no passado.

O processo é executado em segundo plano depois da primeira análise, espera enquanto uma verificação ou tarefa está sendo preparada, respeita os limites do seu plano como outros processos em segundo plano e usa no máximo 8 pequenas etapas por rodada. `history_notes: false` no arquivo de configurações desativa o recurso.

## Quanto tempo para trás

Cerca de um ano. Para alterar o período de uma conexão, abra o cartão dela em **Conexões**, depois **Detalhes**, e escolha **Histórico**: **Desativado**, **1 ano**, **2 anos** ou **Todos**. Se você escolher um período maior, o processo continua de onde parou; se escolher um período menor, os dados que já chegaram são mantidos. No seu próprio computador, `history_days` no arquivo de configurações define o período para todas as conexões (0 desativa o recurso, ou `"all"`). O Telegram e outras fontes não importam históricos antigos.

**Todos** busca o máximo de histórico disponível na fonte, no mesmo ritmo lento, depois das mensagens novas e do primeiro ano ou dois de cada outra conexão. Uma caixa de entrada com 100.000 e-mails leva cerca de um dia e meio e ocupa de 0,3 a 1,5 GB em disco.

As mensagens do LinkedIn e do X voltam 90 dias e são lidas bem devagar: algumas leituras pequenas por hora, apenas durante o dia. Se o site reagir, não há leituras por um dia, para manter sua conta segura (`social_history_days`, 0 desativa o recurso).
