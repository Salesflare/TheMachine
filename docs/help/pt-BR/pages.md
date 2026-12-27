---
title: Páginas
area: graph
summary: Páginas privadas que você cria do seu jeito, com seus quadros, tarefas e calendário, os números dos serviços conectados, tabelas feitas a partir das suas mensagens e suas próprias palavras.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: 8f409055170ae96b
---
**Páginas** é um experimento. Quando está ativado na sua Machine, aparece na barra lateral. As páginas são privadas.

## Criar uma página

Escolha **Nova página**. No campo na parte de baixo, diga o que ela deve mostrar, em qualquer idioma, como "nossa visibilidade em IA em comparação com duas concorrentes" ou "uma tabela dos orçamentos do jardim". Ou comece a escrever. Você também pode pedir uma página no chat de uma tarefa.

Sua Machine cria a melhor página possível com base nisso, e você pode ajustá-la. "Nossas duas maiores concorrentes" é pesquisado nos números. Se ela fizer uma pergunta, responda no mesmo campo.

A página começa pelo que sua Machine mantém: seus quadros, projetos, pessoas, tarefas, objetivos, rotinas e calendário. Diga "quem está avançando no funil de testes" e ela encontra o quadro certo, mesmo que o nome use outras palavras. A página mostra:

- quantos projetos estão em cada etapa e há quanto tempo estão nela, em média
- quem avançou, de qual etapa para qual e quando
- quem não avançou durante todo o período
- quem chegou à última etapa e quantos dias levou

Se houver mais quadros, escolha outro ao lado do período para ver a página inteira com os dados dele. O nome que a página escolheu muda junto com o quadro; o nome que você escolheu não muda. O nome de um projeto abre o projeto.

O campo serve apenas para alterar a página. Para pedir uma recomendação ou algo para fazer, como "envie isto por e-mail toda segunda-feira", a página oferece **Abrir no chat**: uma nova tarefa com sua frase preenchida, que não vai a lugar nenhum até você adicioná-la.

## Alterar a página

Diga o que quer mudar no mesmo campo: "últimos 90 dias", "coloque a tabela primeiro", "remova as fontes". Ou faça isso manualmente:

- **Período**: escolha abaixo do nome da página. Um gráfico pode ter seu próprio período, no menu ⋯.
- **Comparar**: adicione até três concorrentes a um gráfico. Toque em × para remover uma.
- **⋯** em um bloco: arraste para mover o bloco ou toque para movê-lo, renomeá-lo ou removê-lo, ou para exibir um gráfico como tabela.
- **Suas próprias palavras**: escreva abaixo do último bloco. Linhas que começam com um hífen viram uma lista. **Adicionar as tarefas em aberto às tarefas**, no menu ⋯ da lista, transforma as linhas em tarefas.
- **Tabelas**: toque em uma célula de uma tabela feita a partir das suas mensagens para corrigi-la. Sua versão é mantida.
- **Ordem**: diga "ordenar por data". Os itens mais recentes aparecem primeiro, ou os mais próximos quando tudo ainda vai acontecer. Diga "mais antigos primeiro" para inverter a ordem.

**Marcas nas respostas de IA** e **Por modelo de IA** mostram a média do período escolhido e se o valor subiu ou caiu em relação ao período anterior. Se não houver dias suficientes para uma comparação justa, a célula informa isso. Um serviço que fornece apenas o número mais recente de cada modelo de IA mostra somente esse número.

Quando nada muda, o campo explica por quê: a página já mostra isso, não é possível fazer isso em uma página (e o que ela pode fazer) ou não encontrou informações sobre o assunto.

Você pode **Desfazer** qualquer alteração. Se algo demorar demais ou falhar, nada muda e sua frase continua no campo para você tentar de novo.

## De onde vêm os dados

Os dados que sua Machine mantém são calculados a partir dos seus próprios dados sempre que você abre a página, sem IA. As movimentações em um quadro são conhecidas desde a primeira que foi registrada. A linha abaixo do nome da página informa desde quando. Se o período começar antes disso, não há dados para comparar, então a página mostra apenas o que foi registrado.

Os números vêm dos serviços que você conectou, como Rankshift, Trakkr, Stripe ou Salesforce, e são lidos sempre que você abre a página. As tabelas são criadas a partir das suas mensagens e reuniões, encontradas pelas palavras e pelo significado, e são lidas novamente quando essas mensagens mudam.

Toque na linha abaixo do nome da página para ver as fontes e quando foram atualizadas. O histórico do navegador nunca é usado.

Enquanto um objetivo executa [experimentos](experiments.md), uma página também pode mostrar as perguntas feitas pelo seu serviço de visibilidade em IA, começando pelas que menos mencionam você.

Se uma página precisar de um serviço que você ainda não conectou, ela informa qual é. Conecte-o ali e a página será preenchida automaticamente quando a primeira leitura terminar.
