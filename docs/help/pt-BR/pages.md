---
title: Páginas
area: graph
summary: Páginas privadas que você personaliza, com números dos serviços conectados, tabelas das suas mensagens e suas próprias palavras.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: a228efed028a52be
---
**Páginas** é um experimento. Quando está ativado na sua Machine, aparece na barra lateral. As páginas são privadas.

## Criar uma página

Escolha **Nova página**. No campo na parte de baixo, diga o que a página deve mostrar, em qualquer idioma, como "nossa visibilidade em IA em comparação com dois concorrentes" ou "uma tabela dos orçamentos para o jardim". Ou comece a escrever. Você também pode pedir uma página no chat de uma tarefa.

Sua Machine cria a melhor página possível com base nisso, e você pode ajustá-la a partir daí. "Nossos dois maiores concorrentes" é pesquisado nos números. Se ela fizer uma pergunta, responda no mesmo campo.

O campo só altera a página. Para pedir uma sugestão ou algo a fazer, como "envie isto por e-mail toda segunda-feira", ela oferece **Abrir no chat**: uma nova tarefa com sua frase preenchida, que não é criada até você adicioná-la.

## Fazer alterações

Diga o que quer mudar no mesmo campo: "últimos 90 dias", "coloque a tabela primeiro", "remova as fontes". Ou faça isso manualmente:

- **Período**: escolha abaixo do nome da página. Um gráfico pode ter um período próprio, no menu ⋯ dele.
- **Comparar**: adicione até três concorrentes a um gráfico. Toque em × para remover um.
- **⋯** em um bloco: arraste para movê-lo ou toque para mover, renomear ou remover o bloco, ou para mostrar um gráfico como tabela.
- **Suas próprias palavras**: digite abaixo do último bloco. As linhas que começam com um traço viram uma lista. **Adicionar as tarefas em aberto às tarefas** no menu ⋯ da lista cria tarefas a partir dela.
- **Tabelas**: toque em uma célula de uma tabela criada com suas mensagens para corrigi-la. Sua versão é mantida.
- **Ordem**: diga "ordenar por data". Os itens mais recentes aparecem primeiro, ou os que estão mais próximos quando ainda estão todos por vir. Diga "mais antigos primeiro" para inverter a ordem.

Toda alteração tem a opção **Desfazer**. Se algo demorar demais ou falhar, nada muda e sua frase continua no campo, para você tentar novamente.

## De onde vêm os dados

Os números vêm dos serviços que você conectou, como Rankshift, Trakkr, Stripe ou Salesforce, e são consultados sempre que você abre a página. As tabelas são criadas com base nas suas mensagens e reuniões, encontradas pelas palavras e pelo significado, e consultadas novamente quando essas mensagens mudam.

Toque na linha abaixo do nome da página para ver as fontes e quando foram atualizadas. Seu histórico do navegador nunca é usado.

Enquanto um objetivo executa [experimentos](experiments.md), uma página também pode mostrar as perguntas feitas pelo seu serviço de visibilidade em IA, começando pelas que menos mencionam você.

Se uma página precisar de um serviço que você ainda não conectou, ela informa qual é. Conecte-o ali, e a página será preenchida automaticamente assim que a primeira consulta terminar.
