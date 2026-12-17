---
title: Projetos
area: graph
summary: O que está acontecendo, encontrado nas suas mensagens ou adicionado manualmente, em quadros com etapas, como negócios em um CRM.
code: graph.py, crm.py, dashboard.html
order: 4
translated: c75d7347b2b70ced
---
Sua Machine dá nomes aos projetos com base no assunto das suas mensagens. Mensagens que parecem fazer parte de um projeto aparecem como "provavelmente faz parte dele". Renomear um projeto para usar o nome de outro na página dele junta os dois. **Editar** avisa que esse nome já está em uso. Ou organize os projetos manualmente, como negócios em um CRM.

## Adicionar um projeto

**Novo projeto** na parte de cima de um quadro, **+ Adicionar** abaixo de uma etapa, **Novo projeto** na parte de cima da lista, **+** na barra superior do celular ou na página de uma pessoa ou organização.

Dê um nome ao projeto e escolha um quadro e uma etapa. Ou selecione **+ Novo quadro**: dê um nome ao quadro, confira as etapas sugeridas pela The Machine, remova alguma ou adicione outras. Ao salvar, o projeto vai para a primeira etapa. Você também pode escolher uma organização (pesquise no Graph ou selecione **Adicionar** para criar uma), um valor, uma data prevista para fechar, pessoas e notas. Projetos que já estão no Graph e têm nomes parecidos aparecem primeiro.

## Editar, ganhar ou perder um projeto

- **Editar** na página do projeto ou no menu **⋯** dele no quadro (ou pressione E) permite alterar tudo isso. **Salvar** fica disponível quando algo muda. Na página de um projeto que não está em nenhum quadro, aparece **Colocar em um quadro**. Se ainda não houver quadros, você pode criar um.
- Para um negócio, selecione **Ganho** ou **Perdido** e informe o motivo. Isso se aplica a projetos com valor ou data prevista para fechar, ou que estejam em um quadro que tenha essas informações. Um projeto ganho vai para a última etapa do quadro; um perdido, para a etapa Parado ou Recusado. Os outros projetos são concluídos com **Feito**. **Reabrir** desfaz essa ação.
- **Arquivar** remove o projeto do quadro e das listas. Uma nova mensagem sobre ele traz o projeto de volta.
- **Excluir** remove o projeto permanentemente. As mensagens e as pessoas continuam lá.

## Descrição

Uma ou duas frases abaixo do nome do projeto para explicar o que ele é e em que ponto está. Sua Machine escreve a descrição com base nas mensagens, tarefas, promessas, informações e etapa do projeto. Ela é atualizada quando algo muda, como a chegada de uma mensagem, a mudança de etapa ou o fechamento de um negócio como ganho ou perdido. Se ainda não houver nada específico a dizer, nenhuma descrição aparece.

Altere a descrição em **Descrição**, na opção **Editar** do projeto. Depois disso, ela fica por sua conta: aparece "Editada por você" e sua Machine não a altera. Selecione **Manter atualizada**, abaixo da descrição ou em **Editar**, para deixar que sua Machine volte a cuidar dela. Se salvar a descrição vazia, nenhuma descrição aparece.

Em um projeto compartilhado do Work, sua equipe só vê a descrição quando tudo o que serviu de base para ela também foi compartilhado com a equipe. A edição que você fizer continua visível apenas para você.

## Mover um projeto

Arraste o projeto para qualquer coluna de etapa, mesmo que ela esteja bem abaixo em um quadro longo. Perto da borda de um quadro que rola na horizontal, o quadro acompanha a rolagem. No celular ou usando o teclado, abra **⋯** e selecione **Mover para**. A etapa escolhida continua valendo até uma mensagem mais recente mover o projeto.

**Etapas**, na parte de cima de um quadro, permite escolher quais etapas aparecem em cada quadro. Selecione **Limpar** para mostrar todas novamente.

Abaixo de uma etapa, "4 sem resposta há mais de 10 dias": toque para mostrar só esses projetos no quadro e na lista. Toque de novo para mostrar todos.

Cada cartão mostra a próxima etapa, o motivo da mudança e a data. No canto, mostra há quanto tempo foi seu último contato, por exemplo, "3d" ou "hoje". Se o nome começar com algo que aparece em vários projetos, como "Venda: Acme", quando Acme é a organização, o cartão mostra apenas "Acme".

Quando uma ligação para esse projeto é agendada, a data dela substitui a próxima etapa anterior. Depois da ligação, sua Machine confere as notas e as mensagens mais recentes para identificar a próxima etapa. A etapa antiga fica oculta enquanto isso. Se você mover o projeto manualmente, ele permanece na etapa escolhida, mas a próxima etapa ainda pode ser atualizada pela conferência.

A contagem de mensagens sem resposta começa na mensagem mais recente que você enviou sobre o projeto. Uma resposta mais recente zera a contagem.

## Dividir um projeto

Quando um projeto reúne mais de um assunto, **Dividir…** no menu **⋯** pede à sua Machine que crie de dois a quatro projetos. Cada um terá um nome, uma descrição do que é e a indicação de quais conversas, tarefas e pessoas devem ficar nele. Nada muda ainda: renomeie os projetos, mova itens entre eles, deixe algum item no projeto original ou remova-o. Depois, confirme.

Os novos projetos ficam no mesmo quadro e na mesma etapa e são compartilhados com as mesmas pessoas do projeto original, nunca com mais pessoas. A página passa a indicar em quais projetos ele foi dividido e mostra **Desfazer**, que restaura tudo.

## Um projeto por trabalho

Um projeto corresponde a um trabalho com as mesmas pessoas ou com um único objetivo, como um negócio com o parceiro e o cliente, ou uma festa. Mensagens do mesmo tipo enviadas a várias pessoas diferentes, como convites, propostas ou candidaturas, não formam um único projeto. Cada pessoa que responder ganha seu próprio projeto, e mensagens sem resposta não entram em projetos.

Sua Machine não associa uma nova conversa a um projeto que já reúne vários contatos diferentes que não têm ninguém em comum. E, quando uma conferência identifica um novo projeto para uma conversa por e-mail ou no Slack que já está em um projeto no quadro, a conversa continua nesse projeto: uma conversa, um cartão. Suas escolhas sempre prevalecem.

Quando dois projetos em um quadro parecem iguais, escolha **Mesclar** ou **Manter os dois**. A mesclagem reúne as mensagens, pessoas, tarefas e mudanças dos dois projetos. Ela mantém a etapa que você escolheu, se houver, e a próxima etapa mais recente. **Desfazer** restaura os dois projetos.

Quando um projeto já reúne muitos contatos diferentes, a página avisa, por exemplo: "Reúne 40 contatos diferentes, 35 nunca responderam." **Dividir…** nessa página sugere criar um projeto para cada contato que respondeu, adicionando-o ao projeto que essa pessoa já tiver. As mensagens sem resposta são removidas do projeto. Nada é excluído, e **Desfazer** restaura tudo. **Manter como um só** mantém o projeto como está.

## Tarefas de um projeto

Uma tarefa pode pertencer a um projeto. Sua Machine associa a tarefa a um projeto quando a conversa ou as pessoas a que ela se refere estão em um único projeto aberto. O nome do projeto aparece abaixo do título da tarefa. **Projeto**, em **Detalhes** da tarefa, ou **Colocar em um projeto** no menu de comandos (Ctrl K), permite alterar o projeto ou remover a associação. Sua escolha permanece.

A página do projeto mostra as tarefas em **Tarefas**, com as abertas primeiro, e o quadro indica quantas estão abertas. Os **Documentos** do projeto são os documentos vinculados nas mensagens dele ou que têm o nome do projeto ([Documentos](docs.md#on-people-and-projects)). Associar uma tarefa a um projeto compartilhado não compartilha mais nada. Sua equipe continua vendo apenas o conteúdo que veio de mensagens compartilhadas.

Uma vez por semana, sua Machine procura projetos que ficaram parados: sem novidades há 10 dias ou mais, sem tarefas abertas e sem nada prometido. Para até três projetos, ela cria uma tarefa com uma próxima etapa específica, como "Enviar o formulário de pedido assinado para Sam", vinculada à mensagem que deu origem à tarefa. Se não encontrar uma etapa clara, não cria nenhuma tarefa. Se você descartar uma sugestão, o projeto não será sugerido novamente por quatro semanas.

Se a etapa for algo que pediram para você escrever, como um plano ou respostas, a tarefa aparece como **Preparada**. Nada é enviado até você aprovar. Qualquer outra coisa, como uma decisão ou algo que você faça pessoalmente, fica por sua conta.

## Organização de um projeto

Cada projeto pode ser associado a uma organização. A organização aparece na página do projeto, na lista e no quadro, com um link.

Se ninguém escolher uma organização, sua Machine identifica uma com base nas pessoas do projeto e nas mensagens, sem incluir seus colegas. Ela só faz isso quando fica claro que há uma única organização do outro lado. E-mails pessoais, como Gmail, nunca contam, e projetos que envolvem várias empresas ficam sem organização. Nesse caso, o formulário do projeto mostra "Com base nas pessoas".

Sua Machine também espera até você escrever para alguém dessa organização ou se encontrar com essa pessoa. Assim, um e-mail de alguém desconhecido nunca associa a organização dessa pessoa a um projeto.

Uma conferência também verifica se a organização combina com o assunto do projeto. Se ela for apenas o local de trabalho de alguém do projeto, como o empregador de um amigo em um show, a organização é removida.

A organização que você escolher em **Editar** sempre permanece, inclusive se você removê-la. **Mesma organização que…** reúne os projetos de uma organização, e **Separar** desfaz essa associação.

## Quadros

Projetos do mesmo tipo organizados por etapas, como um pipeline de avaliação. No menu **⋯** de um quadro: **Editar quadro** (nome, etapas e projetos que fazem parte dele), **Abrir neste quadro** e **Novo quadro**.

As conferências continuam adicionando projetos adequados e colocando-os em uma etapa. Quando não têm certeza, o quadro mostra "2 projetos podem fazer parte deste quadro": selecione **Adicionar** ou **Deixar de fora**. Marque alguns projetos ou selecione **Selecionar tudo** para decidir de uma vez. Se mudar de ideia, selecione **Desfazer** logo em seguida. Se um projeto reúne várias contrapartes, ao adicioná-lo ele se transforma em um projeto para cada contraparte.

Um quadro novo ou um quadro sugerido que você salvar analisa todo o seu histórico uma vez. Ele cria um projeto para cada organização adequada e coloca cada um em uma etapa. Enquanto a análise acontece, o cabeçalho mostra "Analisando seu histórico…". Depois, informa quantos projetos foram adicionados e quantos estão esperando por você. Em um quadro Só você, os resultados ficam visíveis apenas para você.

**Follow-ups…** no menu **⋯** de um quadro faz o acompanhamento automático quando alguém não responde. Consulte [Follow-ups](follow-ups.md).

## Concluído quando

**Concluído quando**, em **Editar** de qualquer projeto, esteja ele em um quadro ou não, indica em palavras simples o que significa concluir o projeto e qual é a comprovação: **Uma página no ar** (The Machine abre o link da mensagem dessa pessoa e verifica se a página tem um link para você) ou **A mensagem da pessoa**. As conferências sugerem uma opção para anúncios de parceiros.

Uma conferência só move um projeto para a última etapa quando encontra a comprovação indicada, vinculada à página do projeto. Se o projeto não estiver em um quadro, ele é marcado como concluído. Você pode selecionar **Desfazer** no menu **⋯** do projeto, em Alterações recentes.

Se você alterar **Concluído quando** depois, um projeto concluído será reaberto caso a comprovação não corresponda mais ao que foi definido. A tarefa do projeto acompanha a nova definição. Você ainda pode marcar um projeto como **Feito** ou **Ganho** manualmente. A página também mostra o que está impedindo a conclusão, como uma resposta que não chega há mais de 10 dias ou uma promessa atrasada, e cria uma tarefa para resolver isso quando não houver nenhuma. A conferência acontece todos os dias úteis, mesmo que não cheguem mensagens novas. Nada é enviado sem você.

## Pipeline

**Pipeline**, na parte de cima de um quadro, soma o valor dos projetos abertos em cada etapa e mostra o valor que se espera fechar por mês, com base nas datas previstas para fechar. Projetos ganhos, perdidos ou parados não são considerados abertos. O total ganho neste mês aparece separadamente.

Os valores são em euros, a menos que sua Machine esteja configurada para outra moeda. Se você filtrar por **Proprietário**, o total considera apenas os seus projetos.

## Quadro de um colega de equipe

Em **Equipe**, os quadros que seus colegas compartilham aparecem ao lado dos seus, começando pelos que têm mais projetos em comum com você. O cabeçalho informa de quem é o quadro e com quem foi compartilhado: com toda a equipe ("Quadro de Ada, compartilhado com a equipe") ou apenas com os colegas escolhidos ("Ada compartilhou este quadro com você").

Cada projeto mostra o que aconteceu por último e a data: a linha mais recente compartilhada com a equipe ou, se tiver acontecido depois, a última mudança de etapa. Em um quadro com projetos de mais de um colega, a linha termina com o nome de quem é o projeto ("por Ada").

O quadro de um colega pode ter menos projetos do que os que essa pessoa vê: um projeto mantido em particular ou com uma conversa pessoal nunca sai da Machine dela. Uma pessoa marcada como Pessoal para esse colega não aparece nos projetos compartilhados. No seu quadro, o cabeçalho mostra "Compartilhado com a equipe" e quantos projetos ficam visíveis apenas para você. Esses projetos têm um cadeado.

**Meus**, **Comigo** e **Todos** filtram o conteúdo de um quadro compartilhado e a lista de projetos da equipe. Meus mostra os projetos dos quais você participa: uma conversa, um projeto de sua responsabilidade ou uma tarefa sua sobre o projeto. Comigo mostra o que depende de você: uma tarefa aberta sobre o projeto ou uma conversa cuja mensagem mais recente foi enviada para você.

Cada projeto aparece como no quadro da pessoa responsável, na mesma ordem: a organização, há quanto tempo foi compartilhada a linha mais recente, a próxima etapa e "Sem resposta há N dias". Uma próxima etapa ou motivo baseado em uma mensagem que não foi compartilhada com você não aparece. O restante de uma etapa fica recolhido em **Mostrar mais N**. Nada disso altera o que é compartilhado.

Em qualquer quadro, um projeto com o mesmo nome do quadro aparece sem esse nome ("Anúncios: Acme" aparece como "Acme" em Anúncios).
