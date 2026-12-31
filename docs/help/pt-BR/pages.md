---
title: Páginas
area: graph
summary: Páginas privadas que você cria do seu jeito, com pessoas que conhece, seus quadros e tarefas, números de serviços conectados, tabelas feitas com suas mensagens e suas próprias palavras.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_making.py, machine/knowledge/page_query.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/knowledge/page_kept.py, machine/knowledge/page_work.py, machine/knowledge/page_fill.py, machine/knowledge/page_answer.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: ebe4e5387f5293db
---
**Páginas** é um experimento. Quando está ativado na sua Machine, aparece na barra lateral. As páginas são privadas.

## Criar uma página

Escolha **Nova página**. No campo na parte de baixo, diga o que ela deve mostrar, em qualquer idioma, como "nossa visibilidade em IA em comparação com duas concorrentes" ou "uma tabela dos orçamentos para o jardim". Ou comece a escrever. Você também pode pedir uma página no chat de uma tarefa.

Sua Machine cria a melhor página possível com base nisso, e você pode corrigi-la. "Nossas duas maiores concorrentes" é pesquisado nos números. Se ela fizer uma pergunta, responda no mesmo campo.

A página começa pelo que sua Machine mantém: seus quadros, projetos, pessoas, organizações, aniversários, promessas, documentos compartilhados, tarefas, objetivos, rotinas e calendário. Ela só pesquisa nas suas mensagens o que não mantém.

Pergunte sobre pessoas ou organizações, e ela conta ou lista todas que você conhece: "meus contatos do LinkedIn por cargo", "empresas por setor", "com quem não falo há três meses". Ela pode filtrar por cargo, organização, país, setor, marcador, app, último contato ou ano em que vocês se conectaram.

Peça uma única resposta, e ela aparece em destaque no topo, com as linhas que a embasam logo abaixo: "quantos aniversários de pessoas que conheço", "em que semana tive mais reuniões", "quando é meu próximo voo", "quanto estamos atrás da nossa maior concorrente". Sua Machine calcula a resposta com base nessas linhas, sem nunca adivinhar.

Contas e outras coisas que ela encontra nas suas mensagens são listadas, cada uma com a mensagem correspondente, mas não são somadas nem contadas: uma que passar despercebida deixaria o total errado. Quando não dá para chegar a uma resposta, a página avisa.

Diga o nome de um projeto, uma etapa ou uma pessoa, e só esse item aparece, com o total de itens.

Toque em uma contagem para ver quem está nela. Quem ela não conhece também entra na contagem, para que os números batam. A lista mostra as primeiras 30 pessoas e o total, com **Mostrar todas**.

Diga "quem está avançando pelo pipeline de testes" e ela encontra o quadro correspondente, mesmo que o nome use outras palavras. A página mostra:

- quantos projetos estão em cada etapa e há quanto tempo estão nela, em média
- quem mudou de etapa, de qual para qual e quando
- quem não mudou durante todo o período
- quem chegou à última etapa, com o valor, ou quantos dias isso levou em um quadro sem valores

Se houver mais quadros, escolha outro ao lado do período, e a página inteira passa a tratar dele. Um nome que a página escolheu muda junto; um nome que você deu a ela permanece. Toque no nome de um projeto para abri-lo.

O que ela já sabe aparece na página na hora. O que precisa buscar nas suas mensagens, notas e reuniões leva mais tempo: geralmente cerca de dez segundos, às vezes alguns minutos. A página mostra o nome e os blocos logo de início, e cada bloco é preenchido assim que fica pronto. Acima do campo, você vê o que ela está fazendo, com **Parar**.

Você pode sair da página, fechar o app ou continuar editando enquanto isso. Se escrever outra coisa no campo, ela também leva isso em conta. Na lista, a página aparece como **Sendo criada**, e você recebe uma notificação quando estiver pronta, se não estiver olhando para ela. Só uma página é criada por vez.

Ela pesquisa com as palavras que você usou, com outras palavras para a mesma coisa e nos outros idiomas em que as pessoas escrevem para você. Peça algo como mensagens de aniversário, e ela também conta quantas chegaram por cada app e para quem você ainda não respondeu: ela verifica se você respondeu na mesma conversa.

Antes de a página avisar que não encontrou algo, sua Machine verifica mais uma vez o que mantém. Se houver a possibilidade de existir mais informações, a página avisa. **Procurar de novo** faz uma busca mais ampla, que leva mais tempo.

Abaixo de cada tabela, aparece quantas mensagens foram lidas e de quando até quando. Se a criação parar antes de preencher tudo, o que ela encontrou é mantido, e **Continuar** conclui o restante. Quando você atinge o limite do seu plano de IA, ela espera e continua sozinha depois. Mudanças que não exigem pesquisa continuam funcionando.

O campo só altera a página. Para pedir conselhos ou algo para fazer, como "envie isto por e-mail toda segunda-feira", ela oferece **Abrir no chat**: uma nova tarefa com sua frase preenchida, que não é enviada até você adicioná-la.

## Páginas criadas pela sua IA principal

Isso está sendo testado primeiro em algumas Machines. Nelas, sua IA principal busca, passo a passo, o que uma página nova precisa: conta, soma e compara seus próprios dados e lê mensagens quando necessário. Ela pode responder a uma pergunta com várias partes, como “tudo sobre Oak Joinery, com as tarefas em aberto e os últimos e-mails”.

Uma página costuma levar cerca de um minuto para ficar pronta. Uma página grande pode levar até três minutos. Você vê o que ela está fazendo acima do campo, e as primeiras linhas aparecem na página depois de cerca de dez segundos. Se quiser, saia da página: você recebe uma notificação quando ela estiver pronta, se não estiver olhando para ela.

Os números são calculados com base nos seus dados, nunca digitados pela IA. Quando uma semana ou um mês é contado só em parte, ou podem faltar mensagens em uma lista, a página avisa. O que ela não encontrou aparece no final.

Diga no campo o que quer mudar, e a página será refeita com essa alteração. O que já estava nela permanece até a nova versão ficar pronta, e também permanece se a alteração não funcionar ou se você tocar em **Parar**. O que você escreveu na página permanece, e uma parte que você removeu continua fora. **Desfazer** restaura a versão anterior. Se não der certo, a página avisa e mostra **Tentar de novo**.

Quando você abre uma página que foi criada há mais de um dia, ela é refeita enquanto você vê a versão anterior. Uma página que você alterou manualmente só é refeita quando você pede.

Uma página criada anteriormente é atualizada como descrito acima, até você escolher **Refazer** no menu **⋯** na parte de cima. Ela será criada novamente com base no que você pediu. O que você escreveu permanece, e **Desfazer** restaura a versão anterior.

Funciona com um plano do ChatGPT e com GPT-6.2 Sol. Com outra IA, as páginas são criadas e alteradas como descrito acima.

## Alterar a página

Diga no mesmo campo o que quer mudar: "últimos 90 dias", "coloque a tabela primeiro", "remova as fontes". Ou faça as alterações manualmente:

- **Período**: escolha abaixo do nome da página. Um gráfico pode ter o próprio período, no menu ⋯.
- **Comparar**: adicione até três concorrentes a um gráfico. Toque em × para remover uma.
- **⋯** em um bloco: arraste o bloco para movê-lo ou toque nele para mover, renomear ou remover. Você também pode mostrar um gráfico como tabela.
- **Suas próprias palavras**: digite abaixo do último bloco. Linhas que começam com um traço viram uma lista. **Adicionar os itens em aberto a Tarefas**, no menu ⋯ da lista, cria tarefas com base nela.
- **Tabelas**: toque em uma célula de uma tabela feita com suas mensagens para corrigi-la. Sua versão é mantida.
- **Pedido**: diga "ordene por data". O mais recente aparece primeiro, ou o que está mais próximo quando tudo ainda vai acontecer. Diga "mais antigo primeiro" para inverter a ordem.

**Marcas nas respostas de IA** e **Por modelo de IA** mostram a média do período escolhido e se ela subiu ou caiu em relação ao período anterior. Se não houver dias suficientes para uma comparação justa, a célula avisa. Um serviço que fornece apenas o número mais recente por modelo de IA mostra somente esse número.

Quando nada muda, o campo explica o motivo: a página já mostra isso, a página não pode fazer isso (e o que pode fazer) ou não encontrou informações sobre o assunto.

Você pode **Desfazer** todas as alterações. Se a frase não puder ser entendida naquele momento, nada muda e ela permanece no campo para que você tente novamente.

## De onde vêm os dados

O que sua Machine mantém é contado a partir dos seus próprios dados sempre que você abre a página, sem IA. Os cargos são organizados por IA uma vez cada, sem os nomes, porque "Founder" e "Oprichter", por exemplo, são a mesma função.

As mudanças no quadro são registradas desde a primeira que foi mantida. A linha abaixo do nome da página informa desde quando. Se o período começar antes disso, não há dados para comparar, então a página mostra apenas o que foi mantido.

Os números vêm dos serviços que você conectou, como Rankshift, Trakkr, Stripe ou Salesforce, e são consultados sempre que você abre a página. Quando um serviço só repetiu os mesmos números desde então, o gráfico vai até o último dia em que eles foram diferentes e avisa.

A página abre na hora com os últimos números que tinha. Eles são atualizados no próprio lugar assim que os dados mais recentes são consultados. Se isso demorar ou não der certo, a página continua disponível e informa de quando são os números. As tabelas são criadas com base nas suas mensagens, notas e reuniões, encontradas pelas palavras usadas e pelo significado.

Cada linha vem de mensagens que sua Machine consegue encontrar de novo, e números que não aparecem nelas ficam de fora. Quando você abre uma página, uma tabela com mais de um dia é lida novamente se as mensagens tiverem mudado. Criar uma página só faz leituras: nunca envia, altera ou abre qualquer outra coisa.

Toque na linha abaixo do nome da página para ver as fontes e quando foram atualizadas. O histórico do seu navegador nunca é usado.

Enquanto um objetivo está em andamento em [experimentos](experiments.md), a página também pode mostrar as perguntas feitas pelo seu serviço de visibilidade em IA, começando pelas que menos mencionam você.

Se a página precisar de um serviço que você ainda não conectou, ela informa qual. Conecte-o ali, e a página será preenchida sozinha assim que a primeira leitura terminar.
