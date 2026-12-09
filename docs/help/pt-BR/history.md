---
title: Histórico
area: connections
summary: Por padrão, um ano de e-mails, reuniões, chats e páginas do Notion antigas, ou todo o histórico, para pesquisar, ler e conhecer as pessoas. Nunca cria uma tarefa.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 87395620bfa90c43
---
## O que ele mantém

Sua Machine importa cerca de um ano de e-mails, reuniões, páginas do [Notion](notion.md) e mensagens do WhatsApp, Slack e Teams, ou mais, se você escolher essa opção (consulte Como voltar mais no tempo, abaixo). A busca encontra esse conteúdo, inclusive por significado, as conversas mostram essas mensagens e o [Calendário](calendar.md) mostra reuniões passadas.

Cada conexão em **Conexões** informa até quando ela volta, por exemplo, **Histórico: desde** novembro de 2025.

## O que ele adiciona ao seu Graph

Seu [Graph](graph.md) leva isso em conta: o quanto você é próximo das pessoas, quando conversou com elas pela última vez, quem conhece quem e as próprias pessoas e organizações. A linha do tempo de uma pessoa ou organização também mostra esse histórico, para que o último contato esteja sempre lá. As respostas do Fleet sobre “quem conhece alguém” usam esse histórico das contas de trabalho, seguindo as mesmas [regras de compartilhamento](sharing-rules.md) dos e-mails novos.

Ele leva em conta cerca dos últimos 13 meses. O histórico mais antigo fica disponível para pesquisar e ler.

## O que ele nunca faz

Ele nunca cria uma tarefa ou uma promessa, nunca conta como conteúdo novo, nunca inicia uma verificação e nunca adiciona nada a um projeto. O histórico pessoal continua pessoal, assim como os e-mails pessoais.

Além da busca por significado, seu modelo de IA só lê esse conteúdo em quatro situações:

- quando uma busca encontra algo, por exemplo, para responder a uma pergunta sua ou trabalhar em uma tarefa
- e-mails com detalhes de reservas, para [viagens e eventos](calendar.md#trips-and-events)
- uma [preparação para suas reuniões](calendar.md#ready-for-your-meetings): anotações de reuniões anteriores e algumas mensagens antigas das pessoas com quem você vai se reunir
- uma vez por caixa de e-mail, os e-mails que você mesma escreveu, para aprender como trabalha (consulte Anotações dos seus e-mails antigos, abaixo)

## Quando ele é executado

A importação começa depois da primeira análise das suas mensagens. Para cada conexão, ela só começa depois que a primeira semana termina, inclusive para conexões adicionadas mais tarde. Ela é executada devagar em segundo plano e pausa enquanto uma verificação ou sincronização está em andamento, quando um serviço pede para reduzir o ritmo ou quando falta espaço na sua Machine. As mensagens novas sempre vêm primeiro.

Depois que o histórico de uma caixa de e-mail é importado, sua Machine lê mais uma vez os e-mails que mantém para encontrar detalhes de reservas e ingressos. Assim, reservas antigas também aparecem em [viagens e eventos](calendar.md#trips-and-events). A leitura acontece no mesmo ritmo lento e pausa pelos mesmos motivos.

Ela usa o acesso que cada conexão já tem. Não é preciso aprovar nada de novo.

## Anotações dos seus e-mails antigos

Depois que o histórico e os e-mails novos de uma caixa de e-mail são importados, sua Machine lê uma vez os e-mails que você mesma escreveu e guarda informações sobre como trabalha: seus valores e termos, como gosta que as coisas sejam feitas e do que cuida. Elas aparecem em **Aprendizado**, em **O que aprendi**, cada uma com o dia em que você escreveu e suas próprias palavras. Você pode **Editar** ou **Remover** qualquer uma delas. Uma anotação removida não volta.

- Só contam as suas próprias palavras. O que outra pessoa pediu não mostra como você trabalha.
- Algo que você disse a um cliente fica só no Graph desse cliente, a menos que o que você escreveu mostre que é assim que trabalha com todos ou que tenha dito isso apenas aos seus colegas. Várias pessoas de um mesmo cliente continuam sendo um só cliente. Um acordo para um cliente continua sendo só dele, mesmo quando você o contou a um colega.
- Se um e-mail seu mais recente mudar alguma coisa, vale o mais recente.
- Cada caixa de e-mail recebe sua própria análise, em qualquer idioma em que você escreva.
- Uma regra escrita duas vezes, com outras palavras ou por dois ângulos, ou em partes, como uma meta e seu objetivo, é guardada uma só vez.
- Se uma anotação só dissesse “ele” ou “ela”, ela identifica quem é com base na sua mensagem ou deixa essa informação de fora.
- Trabalho ou Pessoal é definido pelo motivo. Uma noite reservada para o seu coral é Pessoal, mesmo que você tenha contado isso a um cliente. Uma anotação Pessoal não aparece no trabalho.
- Nunca cria uma tarefa, uma promessa ou uma resposta. O que já passou, passou.

A análise é executada em segundo plano depois da primeira análise, respeita os limites do seu plano como os outros trabalhos em segundo plano e usa no máximo 8 pequenas etapas por caixa de e-mail. `history_notes: false` no arquivo de configurações desativa esse recurso.

## Como voltar mais no tempo

Cerca de um ano. Para mudar o período de uma conexão, abra o cartão dela em **Conexões**, toque em **Detalhes** e escolha **Histórico**: **Desativado**, **1 ano**, **2 anos** ou **Todos**. Se aumentar o período, a importação continua de onde parou; se reduzir, o conteúdo já importado é mantido. No seu próprio computador, `history_days` no arquivo de configurações define o período para todas as conexões (0 desativa o recurso, ou use `"all"`). O Telegram e outras fontes não importam histórico antigo.

**Todos** importa tudo o que a fonte tiver, no mesmo ritmo lento, depois das mensagens novas e depois que o primeiro ou o segundo ano de cada outra conexão for importado. Uma caixa de e-mail com 100.000 e-mails leva cerca de um dia e meio e ocupa de 0,3 a 1,5 GB em disco.

As mensagens do LinkedIn e do X voltam 90 dias e são lidas bem devagar: algumas leituras pequenas por hora, só durante o dia, e nenhuma por um dia se o site dificultar o acesso, para manter sua conta segura (`social_history_days`, 0 desativa esse recurso).
