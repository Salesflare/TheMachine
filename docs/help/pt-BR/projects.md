---
title: Projetos
area: graph
summary: O que está acontecendo, encontrado nas suas mensagens ou adicionado manualmente, em quadros com etapas como as de um CRM.
code: graph.py, crm.py, dashboard.html
order: 4
translated: c9ab2b2aeaccae70
---
Sua Machine dá nome aos projetos com base no assunto das suas mensagens. As mensagens que parecem fazer parte de um projeto aparecem como “provavelmente faz parte”. Se você renomear um projeto para usar o nome de outro na página dele, os dois serão unidos. Já **Editar** avisa que o nome está em uso. Você também pode criar projetos manualmente, como negócios em um CRM.

## Adicionar um projeto

**Novo projeto** na parte de cima de um quadro, **+ Adicionar** abaixo de uma etapa, **Novo projeto** no início da lista, **+** na barra superior do celular ou na página de uma pessoa ou organização.

Dê um nome ao projeto e escolha um quadro e uma etapa (ou **+ Novo quadro**: dê um nome, confira as etapas sugeridas pela The Machine, remova uma ou adicione as suas. Ao salvar, o projeto vai para a primeira etapa), uma organização (pesquise no seu Graph ou **Adicionar** uma nova), um valor, uma data prevista para fechar, pessoas e observações. Os projetos que já estão no seu Graph e têm nomes parecidos aparecem primeiro.

## Editar, ganhar ou perder um projeto

- **Editar** na página de um projeto, ou **Editar** no menu **⋯** do quadro (ou pressione E), permite alterar tudo isso. **Salvar** fica disponível quando algo muda. Se o projeto não estiver em nenhum quadro, a página mostra **Colocar em um quadro**. Se ainda não houver quadros, um novo será criado.
- **Ganho** ou **Perdido**, com o motivo, para um negócio: um projeto com valor ou data prevista para fechar, ou em um quadro que tenha um deles. O projeto ganho vai para a última etapa do quadro; o perdido vai para Parado ou Recusado. Os outros projetos terminam com **Feito**. **Reabrir** desfaz essa ação.
- **Arquivar** tira o projeto do quadro e das listas. Uma nova mensagem sobre ele faz com que volte.
- **Excluir** remove o projeto de vez. As mensagens e as pessoas continuam lá.

## Descrição

Uma ou duas frases abaixo do nome do projeto para explicar do que se trata e em que pé está. Sua Machine escreve a descrição com base nas mensagens, tarefas, promessas, fatos e etapa do projeto, e atualiza o texto quando algo muda, como uma nova mensagem, uma mudança de etapa ou um resultado ganho ou perdido. Se ainda não houver nada específico a dizer, a descrição não aparece.

Altere a descrição em **Descrição**, na opção **Editar** do projeto. Depois, ela fica por sua conta: aparece “Editada por você” e sua Machine não mexe mais nela. **Manter atualizada**, abaixo da descrição ou em **Editar**, devolve essa tarefa à sua assistente. Se você salvar a descrição vazia, ela não aparece.

Em um projeto compartilhado do Work, sua equipe só vê a descrição quando tudo o que serviu de base para ela também foi compartilhado. Uma descrição que você editou continua visível só para você.

## Mover um projeto

Arraste o projeto para qualquer outra coluna de etapa, mesmo que ela esteja bem abaixo na tela. Perto da borda de um quadro que rola para os lados, o quadro também rola. No celular ou usando o teclado, escolha **⋯** e **Mover para**. A mudança permanece até uma mensagem mais recente mover o projeto.

**Etapas**, na parte de cima de um quadro, mostra apenas as etapas que você escolher, para cada quadro. **Limpar** mostra todas novamente.

“4 sem resposta há mais de 10 dias” abaixo de uma etapa: toque para mostrar apenas esses projetos no quadro e na lista. Toque novamente para mostrar todos.

Cada cartão mostra a próxima etapa, o motivo da mudança e a data. No canto, mostra há quanto tempo foi seu último contato, como “3d” ou “hoje”. Um nome que começa como muitos outros, como “Venda: Acme”, com Acme como organização, aparece como “Acme”.

## Dividir um projeto

Quando um projeto reúne mais de uma coisa, **Dividir…** no menu **⋯** pede à sua Machine de dois a quatro novos projetos, cada um com nome, uma frase sobre o assunto e a indicação das conversas, tarefas e pessoas que vão para cada um. Nada muda ainda: renomeie os projetos, mova itens para outra parte, deixe-os no projeto ou tire-os de lá e, depois, confirme.

Os novos projetos ficam no mesmo quadro e etapa e são compartilhados com as mesmas pessoas do projeto original, nunca com mais pessoas. A página então informa em quais projetos ele foi dividido e mostra **Desfazer**, que restaura tudo.

## Um projeto por trabalho

Um projeto reúne um trabalho com as mesmas pessoas ou um único objetivo, como um negócio com o parceiro e o cliente ou uma festa. Mensagens do mesmo tipo enviadas a várias pessoas diferentes, como convites, propostas ou contatos com candidatos, não formam um único projeto. Cada pessoa que responder ganha o próprio projeto, e as mensagens sem resposta ficam fora dos projetos.

Sua Machine não adiciona uma nova conversa a um projeto que já reúne vários contatos separados que não têm ninguém em comum. E, quando uma verificação identifica um novo projeto para uma mensagem de e-mail ou uma conversa no Slack que já está em um projeto de um quadro, a conversa continua nesse projeto: uma conversa, um cartão. Suas escolhas sempre prevalecem.

Quando um projeto já reúne vários contatos separados, a página avisa, por exemplo: “Reúne 40 contatos diferentes, 35 nunca responderam”. Nesse caso, **Dividir…** sugere criar um projeto para cada contato que respondeu, adicionando-o ao projeto dessa pessoa, se houver, e retirar as mensagens sem resposta. Nada é excluído, e **Desfazer** restaura tudo. **Manter como um só** mantém o projeto como está.

## Tarefas de um projeto

Uma tarefa pode pertencer a um projeto. Sua Machine escolhe o projeto quando a conversa ou as pessoas envolvidas estão em um único projeto aberto. O nome aparece abaixo do título da tarefa. **Projeto**, em **Detalhes** da tarefa, ou **Colocar em um projeto** no menu de comandos (Ctrl K), permite mudar o projeto ou tirar a tarefa dele. Sua escolha permanece.

A página de um projeto lista as tarefas em **Tarefas**, com as abertas primeiro, e o quadro mostra quantas estão abertas. Vincular uma tarefa a um projeto compartilhado não compartilha mais nada: sua equipe continua vendo apenas o que veio de mensagens compartilhadas.

Uma vez por semana, sua Machine procura projetos que ficaram parados: sem novidades há 10 dias ou mais, sem tarefas abertas e sem promessas. Para no máximo três projetos, ela adiciona uma tarefa com uma próxima etapa específica, como “Enviar o formulário de pedido assinado para Sam”, com um link para a mensagem que deu origem a ela. Se não encontrar uma etapa clara, não adiciona nenhuma tarefa. Se você descartar uma sugestão, aquele projeto não será sugerido novamente por quatro semanas.

Quando a etapa é algo que pediram por escrito, como um plano ou respostas, ela aparece como **Preparada**. Nada é enviado até você aprovar. Qualquer outra coisa, como uma decisão ou algo que você precisa fazer pessoalmente, fica por sua conta.

## Organização de um projeto

Cada projeto pode estar vinculado a uma organização. O nome aparece na página do projeto, na lista e no quadro, com um link.

Se ninguém escolher uma organização, sua Machine define uma com base nas pessoas do projeto e nas mensagens, sem incluir seus colegas. Ela só faz isso quando fica claro quem está do outro lado: e-mails pessoais, como Gmail, nunca contam, e projetos com várias empresas ficam sem organização. O formulário do projeto mostra “Com base nas pessoas”.

Sua Machine também espera até você ter escrito para alguém dessa organização ou se encontrado com essa pessoa. Assim, um e-mail de alguém desconhecido nunca associa a organização dessa pessoa a um projeto.

Depois, uma revisão compara a organização com o assunto do projeto. Se ela for apenas o local de trabalho de alguém do projeto, como o empregador de uma amiga em uma conversa sobre um show, será removida.

Sua escolha em **Editar** sempre permanece, inclusive quando você remove a organização. **Mesma organização que…** reúne os projetos de uma organização, e **Separar** os divide novamente.

## Quadros

Projetos do mesmo tipo, organizados por etapas, como um pipeline de vendas. No menu **⋯** de um quadro: **Editar quadro** (nome, etapas e projetos incluídos), **Abrir neste quadro** e **Novo quadro**.

As verificações continuam adicionando projetos relevantes e colocando-os em uma etapa. Quando não têm certeza, o quadro mostra “2 projetos podem fazer parte deste quadro”: escolha **Adicionar** ou **Deixar de fora**. Marque alguns projetos ou **Selecionar tudo** para decidir de uma vez. Se mudar de ideia, escolha **Desfazer** logo em seguida. Quando um projeto reunir vários contatos, ao adicioná-lo, será criado um projeto para cada contato.

Um quadro novo, ou um quadro sugerido que você salva, analisa todo o seu histórico uma vez. Ele cria um projeto para cada organização relevante e coloca cada um em uma etapa. Enquanto isso, o cabeçalho mostra “Analisando seu histórico…”. Depois, informa quantos projetos foram adicionados e quantos esperam por você. Em um quadro Só você, os projetos encontrados ficam visíveis apenas para você.

**Follow-ups…** no menu **⋯** de um quadro faz o follow-up automaticamente quando alguém não responde. Consulte [Follow-ups](follow-ups.md).

## Concluído quando

**Concluído quando**, em **Editar** em qualquer projeto, esteja ele em um quadro ou não, descreve em linguagem simples o que significa concluí-lo e qual é a comprovação: **Uma página no ar** (The Machine abre o link da mensagem e verifica se a página tem um link para você) ou **A mensagem da pessoa**. As verificações sugerem uma opção para anúncios de parceiros.

Uma verificação só move um projeto para a última etapa quando encontra essa comprovação, que fica vinculada à página do projeto. Se o projeto não estiver em um quadro, ele será marcado como concluído. Você pode escolher **Desfazer** no menu **⋯**, em Alterações recentes.

Se você alterar **Concluído quando** mais tarde e a comprovação de um projeto concluído deixar de corresponder, o projeto será reaberto. A tarefa dele acompanha a nova condição. Você ainda pode escolher **Feito** ou **Ganho** manualmente. A página também mostra o que está impedindo o andamento, como uma resposta atrasada há mais de 10 dias ou uma promessa vencida, e adiciona uma tarefa para resolver isso, se ainda não houver uma. A verificação acontece em todos os dias úteis, mesmo quando não chegam mensagens novas. Nada é enviado sem você.

## Pipeline

**Pipeline**, na parte de cima de um quadro, soma o valor dos projetos abertos em cada etapa e mostra o valor previsto para fechar por mês, com base nas datas de fechamento. Projetos ganhos, perdidos ou parados não são considerados abertos. O valor ganho neste mês aparece à parte.

Os valores são em euros, a menos que sua Machine esteja configurada para outra moeda. Com **Proprietário** em **Filtro**, são contados apenas os seus projetos.

## Quadro de um colega

Em **Equipe**, os quadros que seus colegas compartilham aparecem ao lado dos seus, começando pelos que têm mais projetos seus. O cabeçalho informa de quem é o quadro e com quem ele é compartilhado: com toda a equipe (“Quadro de Ada, compartilhado com a equipe”) ou apenas com os colegas escolhidos (“Ada compartilhou este quadro com você”).

Cada projeto mostra o que aconteceu por último e a data: a linha mais recente compartilhada com a equipe ou, se tiver ocorrido depois, a última mudança de etapa. Em um quadro com projetos de mais de um colega, a linha termina com o nome de quem é o projeto (“por Ada”).

Um quadro de um colega pode ter menos projetos do que ele vê: um projeto que manteve privado ou que tenha uma conversa pessoal nunca sai da Machine dessa pessoa. Alguém que seja pessoal para ela não aparece nos projetos compartilhados. No seu próprio quadro, o cabeçalho mostra “Compartilhado com a equipe” e quantos projetos continuam visíveis só para você. Esses projetos têm um cadeado.

**Meus**, **Comigo** e **Todos** escolhem o que aparece em um quadro compartilhado e na lista de projetos da Equipe. Meus mostra os projetos dos quais você participa: uma conversa do projeto, um projeto de sua responsabilidade ou uma tarefa sua sobre ele. Comigo mostra o que depende de você: uma tarefa aberta sobre o projeto ou uma conversa cuja mensagem mais recente foi escrita para você.

Cada projeto aparece como no quadro de quem é responsável por ele e na mesma ordem: organização, tempo desde a linha compartilhada mais recente, próxima etapa e “Sem resposta há N dias”. Uma próxima etapa ou um motivo que venha de uma mensagem que continua privada não aparece. As outras etapas ficam recolhidas em **Mostrar mais N**. Nada disso muda o que é compartilhado.

Em qualquer quadro, um projeto com o mesmo nome do quadro aparece sem o nome do quadro (“Anúncios: Acme” aparece como “Acme” em Anúncios).
