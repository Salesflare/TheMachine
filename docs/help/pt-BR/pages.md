---
title: Páginas
area: graph
summary: Páginas privadas que você personaliza com seus quadros, tarefas e calendário, os números dos serviços conectados, tabelas feitas a partir das suas mensagens e textos escritos por você.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/knowledge/page_work.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: c1d0540d73075552
---
**Páginas** é um experimento. Quando está ativado na sua Machine, aparece na barra lateral. As páginas são privadas.

## Criar uma página

Escolha **Nova página**. No campo na parte de baixo, diga o que ela deve mostrar, em qualquer idioma, como "nossa visibilidade em IA em comparação com dois concorrentes" ou "uma tabela dos orçamentos do jardim". Ou comece a escrever. Você também pode pedir uma página no chat de uma tarefa.

Sua Machine cria a melhor página possível com base no que você disser. Depois, você pode ajustá-la. "Nossos dois maiores concorrentes" é pesquisado nos números. Se ela fizer uma pergunta, responda no mesmo campo.

Uma página primeiro consulta o que sua Machine guarda: seus quadros, projetos, pessoas, tarefas, objetivos, rotinas e calendário. Diga "quem está avançando pelo funil de testes" e ela encontra o quadro correspondente, mesmo que o nome dele use outras palavras. A página mostra:

- quantos projetos estão em cada etapa e quanto tempo, em média, ficaram nela
- quem avançou, de qual etapa para qual e quando
- quem não avançou durante todo o período
- quem chegou à última etapa e quantos dias levou

Se houver mais quadros, escolha outro ao lado do período para que a página inteira passe a mostrar os dados dele. O nome que a página escolheu muda junto com o quadro; o nome que você escolheu permanece. O nome de um projeto abre o projeto.

O que ela já sabe aparece na página na hora. O que precisa pesquisar nas suas mensagens, notas e reuniões pode levar mais tempo, até alguns minutos. O nome e as partes da página aparecem imediatamente, e cada parte é preenchida assim que fica pronta. Acima do campo, você vê o que ela está fazendo e a opção **Parar**.

Você pode sair da página, fechar o app ou continuar fazendo alterações enquanto isso. Se escrever outra coisa no campo, ela também será considerada. Na lista, a página aparece como **Sendo criada**. Você recebe uma notificação quando ela estiver pronta, se não estiver olhando para ela. Só uma página é criada por vez.

Quando algo não pode ser encontrado, a página diz o que está faltando. Ela também avisa quando pode haver mais resultados do que os encontrados. Abaixo de cada tabela, aparece quantas mensagens foram consultadas e o período abrangido. Se a criação parar enquanto ainda houver partes para preencher, o que já foi encontrado permanece, e **Continuar** retoma o restante. Quando você atinge o limite do seu plano de IA, a criação fica em espera e continua automaticamente depois. Alterações que não precisam de pesquisa continuam funcionando.

O campo só altera a página. Para pedir uma recomendação ou algo a fazer, como "envie isto por e-mail toda segunda-feira", a página oferece **Abrir no chat**: uma nova tarefa com sua frase preenchida, que não será enviada até você adicioná-la.

## Alterar a página

Diga o que quer mudar no mesmo campo: "últimos 90 dias", "coloque a tabela primeiro", "remova as fontes". Você também pode fazer alterações manualmente:

- **Período**: escolha uma opção abaixo do nome da página. Um gráfico pode ter seu próprio período, no menu ⋯.
- **Comparar**: adicione até três concorrentes a um gráfico. Toque em × para remover um deles.
- **⋯** em um bloco: arraste-o para mudar de lugar ou toque nele para mover, renomear ou remover, ou para exibir um gráfico como tabela.
- **Seus próprios textos**: escreva abaixo do último bloco. Linhas que começam com um hífen viram uma lista. **Adicionar as tarefas em aberto às tarefas**, no menu ⋯ da lista, cria tarefas a partir dela.
- **Tabelas**: toque em uma célula de uma tabela criada com suas mensagens para corrigi-la. Sua versão é mantida.
- **Ordem**: diga "ordenar por data". Os itens mais recentes aparecem primeiro. Se tudo ainda estiver por vir, aparecem primeiro os mais próximos. Diga "mais antigos primeiro" para inverter a ordem.

**Marcas nas respostas de IA** e **Por modelo de IA** mostram a média do período escolhido e se ela subiu ou desceu em relação ao período anterior. Se não houver dias suficientes para uma comparação confiável, a célula informa isso. Um serviço que fornece apenas o número mais recente por modelo de IA mostra somente esse dado.

Quando nada muda, o campo explica o motivo: a página já mostra essa informação, não é possível fazer isso em uma página (e o que ela pode fazer) ou não foram encontrados dados sobre o assunto.

Toda alteração pode ser desfeita com **Desfazer**. Se não for possível entender sua frase naquele momento, nada muda e ela permanece no campo para você tentar de novo.

## De onde vêm os dados

Os dados que sua Machine guarda são calculados a partir das suas próprias informações toda vez que você abre a página, sem usar IA. O histórico de movimentações em um quadro é conhecido desde a primeira movimentação registrada. A linha abaixo do nome da página informa desde quando. Se o período começar antes disso, não há dados para comparar, então a página mostra apenas o que foi registrado.

Os números vêm dos serviços que você conectou, como Rankshift, Trakkr, Stripe ou Salesforce, e são consultados sempre que você abre a página. As tabelas são criadas a partir das suas mensagens, notas e reuniões, que são encontradas por palavras e pelo significado.

Cada linha vem de mensagens que sua Machine consegue encontrar novamente. Números que não aparecem nelas são deixados de fora. Quando você abre uma página, tabelas com mais de um dia são atualizadas se as mensagens usadas nelas tiverem mudado. Criar uma página só consulta informações: nunca envia, altera nem abre qualquer outra coisa.

Toque na linha abaixo do nome da página para ver as fontes e quando foram atualizadas. Seu histórico do navegador nunca é usado.

Enquanto um objetivo executa [experimentos](experiments.md), a página também pode mostrar as perguntas feitas pelo seu serviço de visibilidade em IA, começando pelas que menos mencionam você.

Se uma página precisar de um serviço que você ainda não conectou, ela informa qual é. Conecte-o ali e a página será preenchida automaticamente assim que a primeira consulta terminar.
