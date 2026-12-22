---
title: Páginas
area: graph
summary: Páginas privadas que você personaliza, com dados dos serviços conectados, tabelas das suas mensagens e textos escritos por você.
covers: tab:pages
code: living_pages.py, page_shape.py, page_figures.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: 3135b079da768a7c
---
**Páginas** é um experimento. Quando está ativado na sua Machine, aparece na barra lateral. As páginas são privadas.

## Criar uma página

Escolha **Nova página**. No campo na parte inferior, diga o que ela deve mostrar, em qualquer idioma, como “nossa visibilidade em IA em comparação com dois concorrentes” ou “uma tabela dos orçamentos para o jardim”. Ou comece a escrever. Você também pode pedir uma página no chat de uma tarefa.

Sua Machine cria a melhor página possível com base nisso, e você pode ajustá-la. “Nossos dois maiores concorrentes” é pesquisado nos dados. Se ela fizer uma pergunta, responda no mesmo campo.

O campo altera apenas a página. Para pedir uma orientação ou algo a fazer, como “envie isso por e-mail toda segunda-feira”, ela oferece **Abrir no chat**: uma nova tarefa com sua frase preenchida, que não vai a lugar nenhum até você adicioná-la.

## Alterar a página

Diga o que quer mudar no mesmo campo: “últimos 90 dias”, “coloque a tabela primeiro”, “remova as fontes”. Ou faça isso manualmente:

- **Período**: escolha abaixo do nome da página. Um gráfico pode ter um período próprio, no menu ⋯.
- **Comparar**: adicione até três concorrentes a um gráfico. Toque em × para remover um.
- **⋯** em um bloco: arraste para movê-lo ou toque nele para mover, renomear ou remover, ou para mostrar um gráfico como tabela.
- **Seus próprios textos**: digite abaixo do último bloco. Linhas que começam com hífen viram uma lista. **Adicionar as tarefas em aberto às tarefas**, no menu ⋯ da lista, transforma os itens em tarefas.
- **Tabelas**: toque em uma célula de uma tabela criada com suas mensagens para corrigi-la. Sua versão é mantida.
- **Ordem**: diga “ordenar por data”. Os mais recentes aparecem primeiro ou, se tudo ainda está por vir, os mais próximos. Diga “mais antigos primeiro” para inverter a ordem.

Toda alteração tem a opção **Desfazer**. Se algo demorar demais ou falhar, nada muda e sua frase continua no campo para você tentar de novo.

## De onde vêm os dados

Os dados vêm dos serviços que você conectou, como Rankshift, Trakkr, Stripe ou Salesforce, e são consultados sempre que você abre a página. As tabelas são criadas com base nas suas mensagens e reuniões, encontradas por palavras e pelo significado, e consultadas novamente quando essas mensagens mudam.

Toque na linha abaixo do nome da página para ver as fontes e saber quão recentes são os dados. O histórico do navegador nunca é usado.

Enquanto um objetivo executa [experimentos](experiments.md), uma página também pode mostrar as perguntas feitas pelo seu serviço de visibilidade em IA, começando pelas que menos mencionam você.

Se a página precisar de um serviço que você ainda não conectou, ela informa qual é. Conecte-o ali, e a página será preenchida automaticamente assim que a primeira consulta terminar.
