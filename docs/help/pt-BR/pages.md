---
title: Páginas
area: graph
summary: Páginas privadas que você personaliza, com dados dos serviços conectados, tabelas feitas a partir das suas mensagens e textos escritos por você.
covers: tab:pages
code: living_pages.py, machine/knowledge/page_shape.py, page_figures.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: b911cf9fc515536a
---
**Páginas** é um experimento. Quando está ativado para sua Machine, aparece na barra lateral. As páginas são privadas.

## Criar uma página

Escolha **Nova página**. No campo na parte de baixo, diga o que ela deve mostrar, em qualquer idioma, como “nossa visibilidade em IA em comparação com dois concorrentes” ou “uma tabela dos orçamentos para o jardim”. Ou comece a escrever. Você também pode pedir uma página no chat de uma tarefa.

Sua Machine cria a melhor página que consegue com base nisso, e você pode fazer ajustes. “Nossos dois maiores concorrentes” é pesquisado nos dados. Se ela fizer uma pergunta, responda no mesmo campo.

O campo serve apenas para alterar a página. Para pedir uma recomendação ou algo a fazer, como “envie isto por e-mail toda segunda-feira”, ela oferece **Abrir no chat**: uma nova tarefa com sua frase preenchida, que não é criada até você adicioná-la.

## Alterar a página

Diga o que quer mudar no mesmo campo: “últimos 90 dias”, “coloque a tabela primeiro”, “remova as fontes”. Ou faça isso manualmente:

- **Período**: escolha abaixo do nome da página. Um gráfico pode ter seu próprio período no menu ⋯.
- **Comparar**: adicione até três concorrentes a um gráfico. Toque em × para remover um.
- **⋯** em um bloco: arraste o bloco para movê-lo ou toque nele para mover, renomear ou remover, ou para mostrar um gráfico como tabela.
- **Seus próprios textos**: escreva abaixo do último bloco. Linhas que começam com um traço viram uma lista. **Adicionar as tarefas em aberto às tarefas** no menu ⋯ da lista cria tarefas com esses itens.
- **Tabelas**: toque em uma célula de uma tabela feita com suas mensagens para corrigi-la. Sua versão é mantida.
- **Ordem**: diga “ordenar por data”. Os itens mais recentes aparecem primeiro ou, se tudo ainda estiver por acontecer, os mais próximos. Diga “mais antigos primeiro” para inverter a ordem.

Toda alteração pode ser desfeita com **Desfazer**. Se algo demorar demais ou falhar, nada muda e sua frase continua no campo para você tentar de novo.

## De onde vêm os dados

Os dados vêm dos serviços que você conectou, como Rankshift, Trakkr, Stripe ou Salesforce, e são consultados sempre que você abre a página. As tabelas são feitas com suas mensagens e reuniões, encontradas pelo texto e pelo significado, e atualizadas quando essas mensagens mudam.

Toque na linha abaixo do nome da página para ver as fontes e quando foram atualizadas. Seu histórico do navegador nunca é usado.

Enquanto um objetivo executa [experimentos](experiments.md), uma página também pode mostrar as perguntas feitas pelo seu serviço de visibilidade em IA, começando pelas que menos mencionam você.

Se uma página precisar de um serviço que você ainda não conectou, ela informa qual é. Conecte-o ali e a página será preenchida automaticamente assim que a primeira consulta terminar.
