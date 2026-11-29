---
title: Histórico
area: connections
summary: Por padrão, um ano de e-mails, reuniões e mensagens antigas do WhatsApp, Slack e Teams, ou tudo, para você pesquisar, ler e conhecer melhor as pessoas. Nunca vira tarefa.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 5629d9da33b3629c
---
## O que é mantido

Sua Machine importa cerca de um ano de e-mails, reuniões e mensagens antigas do WhatsApp, Slack e Teams, ou mais, se você escolher (veja Até quando, abaixo). A busca encontra esse conteúdo, inclusive por significado, as conversas mostram as mensagens e o [Calendário](calendar.md) mostra reuniões passadas.

Em **Conexões**, cada conexão informa até quando os dados vão, como **Histórico: até** novembro de 2025.

## O que isso acrescenta ao seu Graph

Seu [Graph](graph.md) leva esses dados em conta: o quanto você é próximo das pessoas, quando conversou com elas pela última vez, quem conhece quem e as próprias pessoas e organizações. A linha do tempo de uma pessoa ou organização também mostra esses dados, então o último contato está sempre lá. As respostas do seu Fleet à pergunta “quem conhece alguém” usam os dados das contas de trabalho, seguindo as mesmas [regras de compartilhamento](sharing-rules.md) que valem para novos e-mails.

São considerados cerca de 13 meses recentes. O histórico mais antigo fica disponível para pesquisa e leitura.

## O que isso nunca faz

Nunca cria uma tarefa nem uma promessa, nunca conta como novidade, nunca inicia uma verificação e nunca é adicionado a um projeto. O histórico pessoal continua pessoal, assim como os e-mails pessoais.

Além da busca por significado, seu modelo de IA só lê esse conteúdo em quatro situações:

- quando a busca encontra algo, por exemplo, para responder a uma pergunta sua ou realizar uma tarefa
- e-mails com detalhes de reservas, para [viagens e eventos](calendar.md#trips-and-events)
- um [resumo de reunião](calendar.md#ready-for-your-meetings): anotações de reuniões anteriores e algumas mensagens antigas das pessoas que você vai encontrar
- uma vez por caixa de e-mail, os e-mails que você mesma escreveu, para aprender como você trabalha (veja Anotações dos seus e-mails antigos, abaixo)

## Quando isso acontece

O processo começa depois da primeira análise das suas mensagens. Para cada conexão, começa quando a primeira semana de dados é importada. Isso também vale para conexões adicionadas depois. O processo acontece devagar em segundo plano e pausa enquanto uma verificação ou sincronização está em andamento, quando um serviço pede para diminuir o ritmo ou quando falta espaço na sua Machine. As mensagens novas sempre têm prioridade.

Quando o histórico de uma caixa de e-mail é importado, sua Machine lê mais uma vez os e-mails que mantém para encontrar detalhes de reservas e passagens. Assim, reservas antigas também aparecem em [viagens e eventos](calendar.md#trips-and-events). O processo acontece no mesmo ritmo lento e pausa pelos mesmos motivos.

O processo usa o acesso que cada conexão já tem. Você não precisa aprovar nada de novo.

## Anotações dos seus e-mails antigos

Depois de importar o histórico e os e-mails novos de uma caixa de e-mail, sua Machine lê uma vez os e-mails que você mesma escreveu e registra como você trabalha: seus preços e condições, como prefere que as coisas sejam feitas e do que você cuida. As anotações aparecem em **Aprendizado**, em **O que aprendi**, cada uma com o dia em que você a escreveu e as suas próprias palavras. Você pode **Editar** ou **Remover** qualquer anotação. Uma anotação removida não volta.

- Só contam as suas próprias palavras. O que outra pessoa pediu não define como você trabalha.
- Algo que você disse a um cliente fica associado a ele, na página do Graph dele, a menos que o que você escreveu mostre que é assim que você trabalha com todos ou que tenha contado isso apenas aos seus colegas. Várias pessoas da mesma empresa continuam sendo um só cliente. Um acordo de um cliente continua associado a ele mesmo quando você contou a um colega.
- Quando um e-mail seu mais recente muda alguma coisa, vale o mais recente.
- Cada caixa de e-mail é analisada separadamente, em qualquer idioma em que você escreva.
- Uma regra escrita duas vezes, com outras palavras ou de duas perspectivas, ou em partes (um objetivo e sua meta), é registrada uma só vez.
- Se uma anotação só disser “ele” ou “ela”, o nome da pessoa é identificado pela sua mensagem ou a anotação é deixada de fora.
- O que define se algo é de Trabalho ou Pessoal é o motivo. Uma noite reservada para o seu coral é Pessoal, mesmo que você tenha contado isso a um cliente. Uma anotação Pessoal não aparece no trabalho.
- Nunca é uma tarefa, uma promessa ou uma resposta. O que já passou fica no passado.

O processo acontece em segundo plano depois da primeira análise e respeita os limites do seu plano, como os outros trabalhos em segundo plano. São usadas no máximo 8 pequenas etapas por caixa de e-mail. `history_notes: false` no arquivo de configurações desativa esse recurso.

## Até quando

Cerca de um ano. Para mudar esse período em uma conexão, abra o cartão dela em **Conexões**, toque em **Detalhes** e escolha **Histórico**: **Desativado**, **1 ano**, **2 anos** ou **Todos**. Para buscar um período maior, o processo continua de onde parou. Para um período menor, os dados já importados são mantidos. No seu próprio computador, `history_days` no arquivo de configurações define o período para todas as conexões (0 desativa o recurso, ou `"all"`). O Telegram e outras fontes não importam histórico antigo.

**Todos** busca até onde a fonte tiver dados, no mesmo ritmo lento, depois das mensagens novas e do primeiro ou segundo ano de cada uma das outras conexões. Uma caixa de e-mail com 100.000 e-mails leva cerca de um dia e meio e ocupa de 0,3 a 1,5 GB em disco.

As mensagens do LinkedIn e do X vão até 90 dias atrás e são lidas muito lentamente: algumas leituras pequenas por hora, só durante o dia. Se o site bloquear o acesso, não há leituras por um dia, para manter sua conta segura (`social_history_days`, 0 desativa esse recurso).
