---
title: Projetos
area: graph
summary: O que está acontecendo, encontrado nas suas mensagens ou adicionado manualmente, em quadros com etapas, como negócios em um CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: 15f12f6a021257ba
---
Sua Machine dá nome aos projetos com base no assunto das suas mensagens. Mensagens que parecem fazer parte de um projeto aparecem como "provavelmente faz parte". Renomear um projeto com o nome de outro na página dele une os dois. Já **Editar** avisa que esse nome já está sendo usado. Ou organize os projetos manualmente, como negócios em um CRM.

## Adicionar um projeto

**Novo projeto** na parte de cima de um quadro, **+ Adicionar** abaixo de uma etapa, **Novo projeto** na parte de cima da lista, **+** na barra superior do celular ou na página de uma pessoa ou organização.

Dê um nome ao projeto e escolha um quadro e uma etapa (ou **+ Novo quadro**: dê um nome, confira as etapas sugeridas pela The Machine, remova alguma ou adicione as suas. Ao salvar, o projeto vai para a primeira etapa), uma organização (pesquise no seu Graph ou **Adicionar** uma nova), um valor, uma data prevista para fechar, pessoas e observações. Projetos que já estão no seu Graph e têm um nome parecido aparecem primeiro.

## Editar, ganhar ou perder um projeto

- **Editar** na página de um projeto ou **Editar** no menu **⋯** dele no quadro (ou pressione E) permite alterar tudo isso. **Salvar** fica disponível quando algo muda. Um projeto que não está em nenhum quadro tem a opção **Colocar em um quadro** na página. Se você ainda não tiver quadros, um novo será criado.
- **Ganho** ou **Perdido**, com o motivo, para um negócio: um projeto com valor ou data prevista para fechar, ou em um quadro que tenha algum. Ganho leva o projeto à última etapa do quadro; Perdido leva a Travado ou Recusado. Os outros projetos terminam com **Feito**. **Reabrir** desfaz a ação.
- **Arquivar** remove o projeto do quadro e das listas. Uma nova mensagem sobre ele faz com que volte.
- **Excluir** remove o projeto definitivamente. As mensagens e as pessoas continuam lá.

## Descrição

Uma ou duas frases abaixo do nome do projeto: o que é e em que pé está. Sua Machine escreve a descrição com base nas mensagens, tarefas, promessas, fatos e etapa do projeto, e a atualiza quando algo muda, como a chegada de uma mensagem, a mudança de etapa ou uma vitória ou derrota. Se ainda não houver nada específico para dizer, a descrição não aparece.

Altere a descrição em **Descrição**, dentro de **Editar** no projeto. Depois disso, ela é sua: aparece como "Editada por você", e sua Machine não mexe mais nela. **Manter atualizada**, abaixo da descrição ou em **Editar**, devolve o controle para ela. Se você salvar a descrição em branco, ela não aparece.

Em um projeto de Trabalho compartilhado, sua equipe só vê a descrição quando também recebeu tudo o que serviu de base para ela. A edição que você fizer fica só com você.

## Mover um projeto

Arraste o projeto para qualquer outra coluna de etapa, mesmo que ela esteja bem mais abaixo. Perto da borda de um quadro que rola para os lados, o quadro também rola. No celular ou usando o teclado, abra **⋯** e escolha **Mover para**. A etapa escolhida por você permanece até uma mensagem mais recente mover o projeto.

**Etapas**, na parte de cima de um quadro, mostra apenas as etapas que você escolher, para cada quadro. **Limpar** mostra todas novamente.

"4 sem resposta há mais de 10 dias" abaixo de uma etapa: toque para mostrar apenas esses projetos no quadro e na lista. Toque de novo para mostrar todos.

Cada cartão mostra a próxima etapa, o motivo da mudança e a data. No canto, mostra há quanto tempo foi seu último contato, como "3d" ou "hoje". Um nome que começa como muitos outros, como "Venda: Acme", com Acme como organização, aparece como "Acme".

Quando há uma ligação marcada para esse projeto, a data dela substitui a próxima etapa anterior. Depois da ligação, sua Machine confere as anotações e as mensagens mais recentes para identificar a próxima etapa. A etapa anterior fica oculta enquanto isso. Se você mover o projeto, a etapa escolhida por você permanece, mas a verificação ainda pode atualizar a próxima etapa.

A contagem de mensagens sem resposta começa na mensagem mais recente que você enviou sobre o projeto. Uma resposta mais recente zera a contagem.

## Dividir um projeto

Quando um projeto reúne mais de um assunto, **Dividir…** no menu **⋯** pede à sua Machine que crie de dois a quatro projetos. Cada um terá um nome, uma breve descrição e a indicação de quais conversas, tarefas e pessoas pertencem a ele. Nada muda ainda: renomeie os projetos, mova itens para outras partes, deixe-os no projeto ou remova-os. Depois, confirme.

Os novos projetos ficam no mesmo quadro e na mesma etapa e são compartilhados com as mesmas pessoas do projeto original, nunca com mais gente. A página informa em quais projetos ele foi dividido, com a opção **Desfazer**, que coloca tudo de volta.

## Um projeto para cada trabalho

Um projeto representa um trabalho com as mesmas pessoas ou um objetivo, como um negócio com seus parceiros e clientes, ou uma festa. Mensagens do mesmo tipo enviadas a várias pessoas diferentes, como convites, propostas ou candidaturas, não formam um único projeto. Cada pessoa que responder terá o próprio projeto, e mensagens sem resposta não entram em projetos.

Sua Machine não adiciona uma nova conversa a um projeto que já reúne vários contatos separados, sem ninguém em comum. E, quando uma verificação identifica um novo projeto para um e-mail ou uma conversa do Slack que já está em um projeto no quadro, a conversa continua nesse projeto: uma conversa, um cartão. As escolhas que você fizer sempre prevalecem.

Quando dois projetos em um quadro parecem ser o mesmo, escolha **Mesclar** ou **Manter os dois**. A mesclagem reúne as mensagens, pessoas, tarefas e movimentações. Ela mantém a etapa escolhida por você, se houver, e a próxima etapa mais recente. **Desfazer** restaura os dois projetos.

Quando um projeto já reúne muitos contatos diferentes, a página avisa, por exemplo: "Reúne 40 contatos diferentes, 35 nunca responderam." **Dividir…** nessa página sugere criar um projeto para cada contato que respondeu, adicionando-o ao projeto que já existir para essa pessoa, e remover as mensagens sem resposta. Nada é excluído, e **Desfazer** restaura tudo. **Manter como um só** mantém o projeto como está.

## Tarefas de um projeto

Uma tarefa pode pertencer a um projeto. Sua Machine escolhe o projeto quando a conversa ou as pessoas envolvidas fazem parte de um único projeto aberto. O nome do projeto aparece abaixo do título da tarefa. **Projeto**, em **Detalhes** da tarefa, ou **Colocar em um projeto** no menu de comandos (Ctrl K) permite alterar o projeto ou removê-lo. Sua escolha permanece.

A página do projeto lista as tarefas em **Tarefas**, com as abertas primeiro. O quadro mostra quantas estão abertas. Em **Documentos**, aparecem os documentos aos quais as mensagens do projeto têm links ou que têm o nome do projeto ([Documentos](docs.md#on-people-and-projects)). Vincular uma tarefa a um projeto compartilhado não compartilha mais nada: sua equipe continua vendo apenas o que veio de mensagens compartilhadas.

Uma vez por semana, sua Machine procura projetos que ficaram parados: sem novidades há 10 dias ou mais, sem tarefas abertas e sem promessas. Para no máximo três projetos, ela cria uma tarefa com uma próxima etapa específica, como "Enviar o formulário de pedido assinado para Sam", vinculada à mensagem que deu origem à tarefa. Se não encontrar uma etapa clara, não cria nenhuma. Se você descartar uma sugestão, esse projeto não será sugerido novamente por quatro semanas.

Quando a etapa é algo que pediram por escrito, como um plano ou respostas, a tarefa fica **Preparada**. Nada é enviado até você aprovar. Qualquer outra coisa, como uma escolha ou algo para fazer pessoalmente, fica por sua conta.

## Organização de um projeto

Cada projeto pode ter uma organização vinculada. A organização aparece na página, na lista e no quadro, com um link.

Se ninguém escolher uma organização, sua Machine define uma com base nas pessoas e nas mensagens do projeto, sem incluir seus colegas. Isso só acontece quando uma organização claramente representa o outro lado. E-mails pessoais, como Gmail, nunca contam, e projetos com várias empresas ficam sem organização. O formulário do projeto mostra "Com base nas pessoas".

Sua Machine também espera até você escrever para alguém dessa organização ou se encontrar com essa pessoa. Assim, uma mensagem de alguém desconhecido nunca faz com que a organização dessa pessoa seja atribuída a um projeto.

Uma verificação depois compara a organização com o assunto do projeto. Se ela só for o lugar onde uma das pessoas trabalha, como o empregador de um amigo em um show, a organização é removida.

A escolha feita em **Editar** sempre permanece, mesmo se você remover a organização. **Mesma organização que…** transfere os projetos de uma organização para outra, e **Separar** faz o caminho inverso.

## Quadros

Projetos do mesmo tipo organizados por etapas, como um pipeline de avaliação. No menu **⋯** de um quadro: **Editar quadro** (nome, etapas e projetos que pertencem a ele), **Abrir neste quadro** e **Novo quadro**.

As verificações continuam adicionando projetos que se encaixam e colocando-os em uma etapa. Quando não têm certeza, o quadro mostra "2 projetos podem fazer parte deste quadro": **Adicionar** ou **Deixar de fora**. Marque alguns ou use **Selecionar tudo** para decidir de uma vez. Se mudar de ideia, use **Desfazer** logo em seguida. Ao adicionar um projeto que reúne vários contatos, ele se transforma em um projeto para cada contato.

Um quadro novo, ou um quadro sugerido que você salvar, analisa todo o seu histórico uma vez. Ele cria um projeto para cada organização que se encaixa e coloca cada projeto em uma etapa. Enquanto isso, o cabeçalho mostra "Analisando seu histórico…". Depois, informa quantos projetos foram adicionados e quantos estão esperando por você. Em um quadro só seu, o que for encontrado fica só com você.

**Follow-ups…** no menu **⋯** de um quadro faz o follow-up automaticamente quando alguém não responde. Veja [Follow-ups](follow-ups.md).

## Concluído quando

**Concluído quando**, em **Editar** em qualquer projeto, esteja ou não em um quadro, explica em palavras simples o que significa concluir o projeto e qual é a comprovação: **Uma página no ar** (a The Machine abre o link da mensagem e confere se ele direciona para você) ou **A mensagem da pessoa**. As verificações sugerem uma opção para anúncios de parceiros.

Uma verificação só move um projeto para a última etapa quando encontra essa comprovação, vinculada à página do projeto. Se o projeto não estiver em um quadro, ele será marcado como concluído. Você pode usar **Desfazer** no menu **⋯** do projeto, em Alterações recentes.

Se você alterar **Concluído quando** depois, um projeto concluído será reaberto caso a comprovação não corresponda mais. A tarefa dele acompanha a nova condição. Você ainda pode marcar o projeto manualmente como **Feito** ou **Ganho**. A página também mostra o que está impedindo o andamento, como falta de resposta há mais de 10 dias ou uma promessa atrasada, e cria uma tarefa para isso se ainda não houver uma. A verificação acontece em todos os dias úteis, mesmo sem mensagens novas. Nada é enviado sem você.

## Pipeline

**Pipeline**, na parte de cima de um quadro, soma o valor dos projetos abertos em cada etapa e mostra o que deve ser concluído por mês, com base nas datas previstas para fechar. Projetos ganhos, perdidos ou travados não são considerados abertos. O valor ganho no mês aparece separadamente.

Os valores são em euros, a menos que sua Machine esteja configurada para outra moeda. Com **Proprietário** no filtro, a soma inclui apenas seus projetos.

## Quadro de uma pessoa da equipe

Em **Equipe**, os quadros compartilhados por colegas aparecem ao lado dos seus. Primeiro vêm os quadros com mais projetos seus. O cabeçalho informa de quem é o quadro e com quem ele é compartilhado: com toda a equipe ("Quadro de Ada, compartilhado com a equipe") ou apenas com as pessoas escolhidas por ela ("Ada compartilhou este quadro com você").

Cada projeto mostra o que aconteceu por último e a data: a linha mais recente compartilhada com a equipe ou, se tiver acontecido depois, a última movimentação. Em um quadro com projetos de mais de uma pessoa da equipe, a linha termina com o nome de quem é o projeto ("por Ada").

O quadro de uma pessoa da equipe pode ter menos projetos do que ela vê: um projeto que ela manteve privado ou que tem uma conversa pessoal nunca sai da Machine dela. Alguém que seja pessoal para essa pessoa não aparece nos projetos compartilhados. No seu próprio quadro, o cabeçalho mostra "Compartilhado com a equipe" e quantos projetos continuam só com você. Esses projetos têm um cadeado.

**Meus**, **Comigo** e **Todos** definem o que aparece em um quadro compartilhado e na lista de projetos da equipe. **Meus** mostra os projetos dos quais você participa: uma conversa sua, um projeto seu ou uma tarefa sua sobre ele. **Comigo** mostra o que depende de você: uma tarefa aberta sobre o projeto ou uma conversa cuja mensagem mais recente foi enviada para você.

Cada projeto aparece como no quadro de quem é responsável por ele, na mesma ordem: organização, tempo desde a linha compartilhada mais recente, próxima etapa e "Sem resposta há N dias". Uma próxima etapa ou um motivo que venha de uma mensagem que continua só com essa pessoa não aparece. As outras etapas ficam recolhidas em **Mostrar mais N**. Nada disso muda o que é compartilhado.

Em qualquer quadro, o nome de um projeto igual ao nome do quadro não aparece junto com o nome do quadro ("Anúncios: Acme" aparece como "Acme" em Anúncios).
