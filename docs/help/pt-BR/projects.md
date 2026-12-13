---
title: Projetos
area: graph
summary: O que está acontecendo, encontrado nas suas mensagens ou adicionado manualmente, em quadros com etapas, como negócios em um CRM.
code: graph.py, crm.py, dashboard.html
order: 4
translated: 8a8e10b9688ac34c
---
Sua Machine dá nome aos projetos com base no assunto das suas mensagens. Mensagens que parecem fazer parte de um projeto aparecem como "provavelmente faz parte dele". Renomear um projeto com o nome de outro projeto na página dele junta os dois. **Editar** informa que esse nome já está sendo usado. Você também pode criar projetos manualmente, como negócios em um CRM.

## Adicionar um projeto

**Novo projeto** no topo de um quadro, **+ Adicionar** abaixo de uma etapa, **Novo projeto** no topo da lista, **+** na barra superior do celular ou na página de uma pessoa ou organização.

Dê um nome ao projeto e escolha um quadro e uma etapa (ou **+ Novo quadro**: dê um nome, confira as etapas sugeridas pela The Machine, remova uma ou adicione outras. Ao salvar, o projeto vai para a primeira etapa), uma organização (pesquise no seu Graph ou **Adicionar** uma nova), um valor, uma data prevista para fechar, pessoas e notas. Os projetos que já estão no seu Graph e têm um nome parecido aparecem primeiro.

## Editar, ganhar ou perder um projeto

- **Editar** na página do projeto ou **Editar** no menu **⋯** do quadro (ou pressione E) permite alterar tudo isso. **Salvar** fica disponível quando algo muda. Na página de um projeto que não está em nenhum quadro, aparece **Colocar em um quadro**. Se ainda não houver quadros, um novo será criado.
- **Ganho** ou **Perdido**, com o motivo, para um negócio: um projeto com valor ou data prevista para fechar, ou em um quadro que tenha um. Ganho leva o projeto para a última etapa do quadro; Perdido, para Estagnado ou recusado. Os outros projetos terminam com **Feito**. **Reabrir** desfaz a ação.
- **Arquivar** remove o projeto do quadro e das listas. Uma nova mensagem sobre ele faz com que volte.
- **Excluir** remove o projeto permanentemente. As mensagens e pessoas associadas continuam lá.

## Descrição

Uma ou duas frases abaixo do nome do projeto explicam o que ele é e em que situação está. Sua Machine escreve a descrição com base nas mensagens, tarefas, promessas, fatos e etapa do projeto, e atualiza quando algo muda, como a chegada de uma mensagem, a mudança de etapa ou o ganho ou a perda. Se ainda não houver nada específico para dizer, nenhuma descrição será exibida.

Altere a descrição em **Descrição**, dentro de **Editar** no projeto. Depois disso, ela fica por sua conta: aparece como "Editada por você" e sua Machine não mexe nela. **Manter atualizada**, abaixo da descrição ou em **Editar**, devolve o controle para ela. Se salvar sem preencher a descrição, nenhuma será exibida.

Em um projeto compartilhado do Work, sua equipe só vê a descrição quando também recebeu tudo o que serviu de base para ela. As edições feitas por você continuam visíveis só para você.

## Mover um projeto

Arraste o projeto para qualquer coluna de outra etapa, mesmo que ela fique bem abaixo em uma lista longa. Perto da borda de um quadro que rola para os lados, o quadro também rola. No celular ou usando o teclado, abra **⋯** e escolha **Mover para**. A mudança que você fizer permanece até uma mensagem mais recente mover o projeto.

**Etapas**, no topo de um quadro, permite escolher quais etapas aparecem, separadamente em cada quadro. **Limpar** mostra todas de novo.

"4 sem resposta há mais de 10 dias" abaixo de uma etapa: toque para mostrar só esses projetos no quadro e na lista. Toque de novo para mostrar todos.

Cada cartão mostra a próxima etapa, o motivo da mudança e a data. No canto, mostra há quanto tempo foi seu último contato, como "3d" ou "hoje". Um nome que começa como muitos outros, como "Venda: Acme", com Acme como organização, aparece como "Acme".

## Dividir um projeto

Quando um projeto inclui mais de uma coisa, **Dividir…** no menu **⋯** pede à sua Machine que crie de dois a quatro projetos. Cada um terá um nome, uma descrição breve e a indicação de quais conversas, tarefas e pessoas pertencem a ele. Nada muda ainda: renomeie os projetos, mova itens entre eles, deixe um item no projeto original ou remova-o. Depois, confirme.

Os novos projetos ficam no mesmo quadro e na mesma etapa, e são compartilhados com as mesmas pessoas que o original, nunca com mais pessoas. A página passa a mostrar em quais projetos ele foi dividido, com a opção **Desfazer**, que restaura tudo.

## Um projeto por trabalho

Um projeto é um trabalho com as mesmas pessoas ou um único objetivo, como um negócio com seu parceiro e cliente, ou uma festa. Mensagens parecidas enviadas para várias pessoas diferentes, como convites, propostas ou candidaturas, não formam um único projeto. Cada pessoa que responder terá seu próprio projeto, e mensagens sem resposta ficam fora dos projetos.

Sua Machine não associa uma nova conversa a um projeto que já reúne vários contatos separados que não têm ninguém em comum. E quando uma verificação identifica um novo projeto para um e-mail ou uma conversa do Slack que já está em um projeto no quadro, a conversa fica no projeto existente: uma conversa, um cartão. Suas escolhas sempre prevalecem.

Quando um projeto já reúne muitos contatos separados, a página avisa, por exemplo: "Reúne 40 contatos diferentes, 35 nunca responderam." **Dividir…** sugere criar um projeto para cada contato que respondeu, adicionando-o ao projeto que essa pessoa já tiver. As mensagens sem resposta são removidas do projeto. Nada é excluído, e **Desfazer** restaura tudo. **Manter como um só** mantém o projeto como está.

## Tarefas de um projeto

Uma tarefa pode pertencer a um projeto. Sua Machine escolhe o projeto quando a conversa ou as pessoas envolvidas estão em um único projeto aberto. O nome do projeto aparece abaixo do título da tarefa. **Projeto**, em **Detalhes** da tarefa, ou **Colocar em um projeto** no menu de comandos (Ctrl K) permite mudar o projeto ou removê-lo. Sua escolha permanece.

A página do projeto lista as tarefas em **Tarefas**, primeiro as que ainda estão abertas. O quadro mostra quantas estão abertas. **Documentos** mostra os documentos vinculados nas mensagens do projeto ou que têm o nome dele ([Documentos](docs.md#on-people-and-projects)). Vincular uma tarefa a um projeto compartilhado não compartilha mais nada: sua equipe continua vendo apenas o que veio de mensagens compartilhadas.

Uma vez por semana, sua Machine procura projetos que ficaram sem novidades: nada novo há 10 dias ou mais, nenhuma tarefa aberta e nenhuma promessa. Para no máximo três projetos, ela adiciona uma tarefa com uma próxima etapa específica, como "Enviar a Sam o formulário de pedido assinado", com um link para a mensagem usada como referência. Se não encontrar uma etapa clara, não adiciona nenhuma. Se você descartar uma sugestão, esse projeto não será sugerido de novo por quatro semanas.

Quando a próxima etapa é algo que pediram por escrito, como um plano ou respostas, ela aparece como **Preparada**. Nada é enviado até você aprovar. Qualquer outra coisa, como uma decisão ou algo que você faça pessoalmente, continua por sua conta.

## Organização de um projeto

Cada projeto pode estar vinculado a uma organização. A página, a lista e o quadro mostram a organização com um link.

Se ninguém escolher uma organização, sua Machine define uma com base nas pessoas do projeto e nas mensagens, sem incluir seus colegas. Ela só faz isso quando uma organização é claramente a outra parte. Um e-mail pessoal, como Gmail, nunca conta, e projetos com várias empresas ficam sem organização. O formulário do projeto mostra então "Com base nas pessoas".

Ela também espera até você escrever para alguém dessa organização ou se encontrar com essa pessoa, para que uma mensagem de um desconhecido nunca associe a organização dele a um projeto.

Uma verificação compara a organização com o assunto do projeto. Se ela só estiver relacionada ao local de trabalho de alguém no projeto, como o empregador de um amigo que vai a um show, será removida.

A organização que você escolher em **Editar** sempre permanece, mesmo que você a remova. **Mesma organização que…** reúne os projetos de uma organização, e **Separar** desfaz essa ação.

## Quadros

Projetos do mesmo tipo organizados por etapas, como um pipeline de avaliação. No menu **⋯** de um quadro: **Editar quadro** (nome, etapas e projetos incluídos), **Abrir neste quadro** e **Novo quadro**.

As verificações continuam adicionando projetos que se encaixam e colocando-os em uma etapa. Quando não têm certeza, o quadro mostra "2 projetos podem pertencer a este quadro": **Adicionar** ou **Deixar de fora**. Marque alguns ou escolha **Selecionar tudo** para fazer isso de uma vez. Se mudar de ideia, escolha **Desfazer** logo em seguida. Quando um projeto reúne vários contatos, ele vira um projeto por contato ao ser adicionado.

Um quadro novo, ou um quadro sugerido que você salva, analisa todo o seu histórico uma vez. Ele cria um projeto para cada organização que se encaixa e coloca cada um em uma etapa. Enquanto isso, o cabeçalho mostra "Analisando seu histórico…". Quando terminar, mostra quantos projetos foram adicionados e quantos aguardam sua ação. Um quadro só para você mantém os projetos encontrados visíveis apenas para você.

**Follow-ups…** no menu **⋯** de um quadro faz follow-up automaticamente quando alguém não responde. Consulte [Follow-ups](follow-ups.md).

## Concluído quando

**Concluído quando**, em **Editar** de qualquer projeto, dentro ou fora de um quadro, descreve em palavras simples o que significa terminar e qual evidência comprova isso: **Uma página no ar** (a The Machine abre o link da mensagem da outra pessoa e confere se ele leva até você) ou **A mensagem da pessoa**. As verificações sugerem uma opção para anúncios de parceiros.

Uma verificação só move um projeto para a última etapa quando encontra a evidência indicada, vinculada à página do projeto. Um projeto que não está em nenhum quadro é marcado como concluído. Para desfazer, use **Desfazer** no menu **⋯**, em Alterações recentes.

Se você mudar **Concluído quando** depois, um projeto concluído será reaberto quando a evidência deixar de corresponder. A tarefa dele acompanha a nova condição. Você ainda pode usar **Feito** ou **Ganho** manualmente. A página também mostra o que está impedindo o andamento, como nenhuma resposta há mais de 10 dias ou uma promessa atrasada, e adiciona uma tarefa para resolver o problema se ainda não houver uma. A verificação acontece todos os dias úteis, mesmo quando não chegam mensagens novas. Nada é enviado sem você.

## Pipeline

**Pipeline**, no topo de um quadro, soma o valor dos projetos abertos em cada etapa e mostra o que deve ser fechado a cada mês, com base nas datas previstas para fechar. Projetos ganhos, perdidos e estagnados não são considerados abertos. O valor dos projetos ganhos neste mês aparece separadamente.

Os valores são em euros, a menos que sua Machine esteja configurada para outra moeda. Com **Proprietário** em Filtro, são contados apenas os seus projetos.

## Quadro de uma pessoa da equipe

Em **Equipe**, os quadros compartilhados por colegas aparecem ao lado dos seus, começando pelos que têm mais projetos seus. O cabeçalho mostra de quem é o quadro e com quem é compartilhado: com toda a equipe ("Quadro de Ada, compartilhado com a equipe") ou só com as pessoas escolhidas ("Ada compartilhou este quadro com você").

Cada projeto mostra o que aconteceu por último e a data: a linha mais recente compartilhada com a equipe ou a última mudança de etapa, se tiver acontecido depois. Em um quadro com projetos de mais de uma pessoa da equipe, a linha termina com o nome de quem é o projeto ("por Ada").

O quadro de uma pessoa da equipe pode mostrar menos projetos do que ela vê: um projeto que ela manteve privado ou que inclui uma conversa pessoal nunca sai da Machine dela. Alguém que ela marcou como Pessoal não aparece nos projetos compartilhados. No seu quadro, o cabeçalho mostra "Compartilhado com a equipe" e quantos projetos continuam visíveis só para você. Esses projetos têm um cadeado.

**Meus**, **Comigo** e **Todos** definem o que aparece em um quadro compartilhado e na lista de projetos da equipe. Meus mostra os projetos dos quais você faz parte: uma conversa do projeto, um projeto de sua responsabilidade ou uma tarefa sua sobre ele. Comigo mostra o que depende de você: uma tarefa aberta sobre o projeto ou uma conversa cuja mensagem mais recente foi enviada para você.

Cada projeto aparece como no quadro de quem é responsável por ele, na mesma ordem: organização, tempo desde a linha compartilhada mais recente, próxima etapa e "Sem resposta há N dias". Uma próxima etapa ou um motivo vindo de uma mensagem que continua privada não aparece. O restante de uma etapa fica agrupado em **Mostrar mais N**. Nada disso muda o que é compartilhado.

Em qualquer quadro, um projeto com o mesmo nome do quadro aparece sem esse nome ("Anúncios: Acme" aparece como "Acme" em Anúncios).
