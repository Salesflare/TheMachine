---
title: Histórico
area: connections
summary: Por padrão, um ano de e-mails, reuniões, chats e páginas do Notion mais antigas, ou tudo, para pesquisar, ler e conhecer as pessoas. Nunca vira uma tarefa.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: c246491e3006d55d
---
## O que ela mantém

Sua Machine importa cerca de um ano de e-mails, reuniões, páginas do [Notion](notion.md) e mensagens do WhatsApp, Slack e Teams, ou mais se você escolher essa opção (veja “Até quando”, abaixo). A busca encontra esses itens, inclusive por significado, as conversas mostram o contexto e o [Calendário](calendar.md) mostra reuniões passadas.

Cada conexão em **Conexões** indica até quando ela volta, como **Histórico: até** novembro de 2025.

## O que isso acrescenta ao seu Graph

Seu [Graph](graph.md) usa esses dados para mostrar sua proximidade com as pessoas, quando você falou com elas pela última vez, quem conhece quem e as próprias pessoas e organizações. A linha do tempo de uma pessoa ou organização também mostra esses dados, então o último contato está sempre disponível. As respostas do seu Fleet sobre quem conhece alguém usam os dados das contas de trabalho, seguindo as mesmas [regras de compartilhamento](sharing-rules.md) dos e-mails novos.

Os dados cobrem cerca de 13 meses. O histórico mais antigo fica disponível para pesquisar e ler.

## O que ela nunca faz

O histórico, por si só, nunca cria uma tarefa ou promessa, nunca conta como novidade, nunca inicia uma verificação e nunca é adicionado a um projeto. O histórico pessoal continua pessoal, como os e-mails pessoais.

E-mails com mais de um mês que só aparecem agora também contam como histórico, por exemplo, mensagens antigas que você arquiva ou move para outra pasta. Tarefas criadas com esses e-mails antes disso e que você não revisou são encerradas uma vez como **Não precisa**, com a opção de **Desfazer** por um dia.

Além da busca por significado, seu modelo de IA lê o histórico nestes casos:

- nos resultados da busca, por exemplo, para responder a uma pergunta sua ou trabalhar em uma tarefa
- em e-mails com detalhes de reservas, para [viagens e eventos](calendar.md#trips-and-events)
- em um [resumo para reuniões](calendar.md#ready-for-your-meetings): anotações de reuniões anteriores e algumas mensagens antigas com as pessoas que você vai encontrar
- nas mensagens que você escreveu, para aprender como você trabalha, incluindo decisões duradouras, os motivos, as alternativas e as suposições que você mencionou
- se você adicionar **O que mudou?** em [Rotinas](routines.md), em e-mails antigos que correspondam a e-mails novos na mesma caixa de entrada

## Quando isso acontece

A leitura começa depois da primeira análise das suas mensagens. Para cada conexão, ela só começa depois que a primeira semana é concluída, inclusive para conexões adicionadas mais tarde. A leitura acontece lentamente em segundo plano e é pausada enquanto uma verificação ou sincronização está em andamento, quando um serviço pede para reduzir o ritmo ou quando falta espaço na sua Machine. As mensagens novas sempre têm prioridade.

Depois que o histórico de uma caixa de entrada é importado, sua Machine lê os e-mails mantidos mais uma vez para encontrar detalhes de reservas e ingressos. Assim, reservas antigas também aparecem em [viagens e eventos](calendar.md#trips-and-events). A leitura acontece no mesmo ritmo lento e é pausada pelos mesmos motivos.

Ela usa o acesso que cada conexão já tem. Você não precisa aprovar mais nada.

## Anotações feitas com suas próprias mensagens

Depois que o histórico e as mensagens novas de uma caixa do Gmail são importados, sua Machine lê uma vez os e-mails que você escreveu e registra como você trabalha: seus preços e condições, como prefere que as coisas sejam feitas e do que você cuida.

A leitura de mensagens do Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e outros e-mails, além do que você escreve conforme chega, mais ou menos uma vez por dia, está em fase de testes: `history_notes_channels` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) ativa esse recurso.

As anotações aparecem em **Aprendizado**, em **O que aprendi**, cada uma com o local e a data em que você escreveu e suas próprias palavras. Use **Editar** ou **Remover** em qualquer anotação. Uma anotação removida não volta, mesmo que você diga a mesma coisa de novo.

- Só contam as suas próprias palavras. O que outra pessoa perguntou não define como você trabalha, assim como uma reação, uma citação ou uma mensagem encaminhada.
- Só fica o que é duradouro: “Nunca atendo ligações antes das 10” fica salvo, mas “mande amanhã” não.
- O que você contou a um cliente fica associado a esse cliente. Só o que você contou aos seus próprios colegas, e a mais ninguém, vale para todos.
- O que você diz sobre si, seu produto ou sua Casa fica registrado como seu, em “O que aprendi”, nunca na página da pessoa a quem você disse isso. A página dessa pessoa só lista informações sobre ela, como seu preço ou pedido, quando você a menciona pelo nome.
- A leitura usa o que sua Machine já tem. Ela não pede nada ao Slack, WhatsApp ou qualquer outro serviço.
- Algo que você contou a um cliente fica na página do Graph desse cliente. Só vale para todos quando você contou apenas aos seus próprios colegas, por e-mail ou mensagem direta. Conversas em grupo e canais do Slack nunca criam uma regra para todos. Várias pessoas de um mesmo cliente ainda contam como um único cliente. Um acordo para um cliente continua associado a ele mesmo que você o tenha contado a um colega. Em outras conversas em grupo, só fica salvo o que diz respeito a uma pessoa, como quem faz uma tarefa.
- Quando uma mensagem sua mais recente altera algo, a mais recente prevalece e o que ela substitui sai de “O que aprendi”, com a opção **Desfazer** em **Alterações**. Uma mensagem antiga que chega depois nunca substitui algo mais recente.
- Cada conexão é analisada separadamente, em qualquer idioma que você escreva.
- Uma regra escrita duas vezes, com outras palavras ou de dois ângulos, ou em partes (um objetivo e sua meta), só é registrada uma vez.
- Se uma anotação só disser “ele” ou “ela”, a pessoa é identificada com base na sua mensagem. Caso contrário, a anotação é descartada.
- A classificação como Trabalho ou Pessoal depende do motivo: reservar uma noite para o ensaio do seu coral é algo Pessoal, mesmo que você tenha contado a um cliente. Uma anotação Pessoal não aparece no trabalho.
- Nunca cria uma tarefa, promessa ou resposta. O que já passou fica no passado.

A leitura acontece em segundo plano depois da primeira análise. Ela espera enquanto uma verificação ou uma tarefa está sendo preparada, respeita os limites do seu plano, como outras tarefas em segundo plano, e usa no máximo 8 etapas pequenas por rodada. `history_notes: false` no arquivo de configurações desativa esse recurso.

## Até quando

Cerca de um ano. Para alterar esse período em uma conexão, abra o cartão dela em **Conexões**, depois **Detalhes**, e escolha **Histórico**: **Desativado**, **1 ano**, **2 anos** ou **Todos**. Se escolher um período maior, a leitura continua de onde parou. Se escolher um período menor, o que já foi importado continua disponível. No seu próprio computador, `history_days` no arquivo de configurações define o período para todas as conexões (0 desativa o recurso, ou `"all"`). O Telegram e outras fontes não importam histórico antigo.

**Todos** importa tudo que a fonte tiver, no mesmo ritmo lento, depois das mensagens novas e depois que o histórico do primeiro ou segundo ano de cada uma das outras conexões for importado. Uma caixa com 100,000 e-mails leva cerca de um dia e meio e ocupa de 0.3 a 1.5 GB no disco.

As mensagens do LinkedIn e do X voltam 90 dias e são lidas bem devagar: algumas leituras pequenas por hora, só durante o dia. Se o site bloquear o acesso, não há leituras por um dia, para manter sua conta segura (`social_history_days`, 0 desativa o recurso).
