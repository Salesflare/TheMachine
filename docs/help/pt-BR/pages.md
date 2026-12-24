---
title: Páginas
area: graph
summary: Páginas privadas que você cria do seu jeito, com os dados dos serviços conectados, tabelas das suas mensagens e suas próprias palavras.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, page_figures.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: 67af98d20f3097e8
---
**Páginas** é um experimento. Quando o recurso está ativado na sua Machine, ele aparece na barra lateral. As páginas são privadas.

## Criar uma página

Escolha **Nova página**. No campo na parte de baixo, diga o que ela deve mostrar, em qualquer idioma, como "nossa visibilidade em IA em comparação com dois concorrentes" ou "uma tabela dos orçamentos de jardinagem". Ou comece a escrever. Você também pode pedir uma página no chat de uma tarefa.

Sua Machine cria a melhor página possível com base no que você escreveu, e você pode ajustá-la. "Nossos dois maiores concorrentes" é pesquisado nos dados. Se ela fizer uma pergunta, responda no mesmo campo.

O campo só altera a página. Para pedir uma recomendação ou algo a fazer, como "envie isto por e-mail toda segunda-feira", ela oferece **Abrir no chat**: uma nova tarefa com sua frase preenchida, que não vai a lugar nenhum até você adicioná-la.

## Fazer alterações

Diga o que quer mudar no mesmo campo: "últimos 90 dias", "coloque a tabela primeiro", "remova as fontes". Ou faça as alterações manualmente:

- **Período**: escolha abaixo do nome da página. Um gráfico pode ter um período próprio, no menu ⋯.
- **Comparar**: adicione até três concorrentes a um gráfico. Toque em × para remover um.
- **⋯** em um bloco: arraste-o para movê-lo ou toque nele para mover, renomear ou remover, ou para mostrar um gráfico como tabela.
- **Suas próprias palavras**: digite abaixo do último bloco. Linhas que começam com um hífen viram uma lista. **Adicionar as tarefas em aberto às tarefas**, no menu ⋯ da lista, transforma essas linhas em tarefas.
- **Tabelas**: toque em uma célula de uma tabela criada com suas mensagens para corrigi-la. Sua versão será mantida.
- **Ordem**: diga "ordenar por data". Os itens mais recentes aparecem primeiro, ou os mais próximos quando ainda estão todos por vir. Diga "mais antigos primeiro" para inverter a ordem.

Você pode **Desfazer** cada alteração. Se algo demorar demais ou falhar, nada muda e sua frase continua no campo, para você tentar de novo.

## De onde vêm os dados

Os dados vêm dos serviços que você conectou, como Rankshift, Trakkr, Stripe ou Salesforce, e são consultados sempre que você abre a página. As tabelas são criadas com base nas suas mensagens e reuniões, encontradas pelo texto e pelo significado, e consultadas novamente quando essas mensagens mudam.

Toque na linha abaixo do nome da página para ver as fontes e quando foram atualizadas. Seu histórico do navegador nunca é usado.

Enquanto um objetivo executa [experimentos](experiments.md), uma página também pode mostrar as perguntas feitas pelo seu serviço de visibilidade em IA, começando pelas que menos mencionam você.

Se uma página precisar de um serviço que você ainda não conectou, ela vai dizer qual é. Conecte-o ali e a página será preenchida automaticamente assim que a primeira consulta terminar.
