---
title: Projetos
area: graph
summary: O que está acontecendo, encontrado nas suas mensagens ou adicionado por você, em quadros com etapas como negócios em um CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: c7aba56e6076f28e
---
Sua Machine dá nome aos projetos com base no assunto das suas mensagens. Mensagens que parecem fazer parte de um projeto aparecem como "provavelmente faz parte". Se você mudar o nome de um projeto para o nome de outro na página dele, os dois se juntam. Se o nome já estiver sendo usado, **Editar** avisa. Ou organize os projetos manualmente, como negócios em um CRM.

## Adicionar um projeto

**Novo projeto** no topo de um quadro, **+ Adicionar** abaixo de uma etapa, **Novo projeto** no topo da lista, **+** na barra superior do celular ou na página de uma pessoa ou organização.

Dê um nome ao projeto e escolha um quadro e uma etapa (ou **+ Novo quadro**: dê um nome, confira as etapas sugeridas pela The Machine, remova uma ou adicione as suas. Ao salvar, o projeto vai para a primeira etapa), uma organização (pesquise no seu Graph ou **Adicionar** uma nova), um valor, uma data prevista de fechamento, pessoas e anotações. Os projetos que já estão no seu Graph com um nome parecido aparecem primeiro.

## Editar, ganhar ou perder um projeto

- **Editar** na página de um projeto ou **Editar** no menu **⋯** do quadro (ou pressione E) permite mudar tudo isso. **Salvar** fica disponível quando você faz alguma alteração. Se um projeto não estiver em nenhum quadro, a página dele mostra **Colocar em um quadro**. Se ainda não houver quadros, um novo será criado.
- **Ganho** ou **Perdido**, com o motivo, para um negócio: um projeto com valor ou data prevista de fechamento, ou em um quadro que tenha um. Ganho leva o projeto para a última etapa do quadro; Perdido, para Parado ou recusado. Os outros projetos terminam com **Feito**. **Reabrir** desfaz a ação.
- **Arquivar** tira o projeto do quadro e das listas. Uma nova mensagem sobre ele faz com que volte.
- **Excluir** remove o projeto de vez. As mensagens e as pessoas continuam lá.

## Descrição

Uma ou duas frases abaixo do nome do projeto para explicar o que é e em que ponto está. Sua Machine escreve a descrição com base nas mensagens, tarefas, promessas, fatos e etapa do projeto, e a atualiza quando algo muda, como uma nova mensagem, uma mudança de etapa ou quando o projeto é ganho ou perdido. Se ainda não houver nada específico para dizer, nenhuma descrição aparece.

Você pode mudar a descrição em **Descrição**, dentro de **Editar** no projeto. Depois disso, ela fica sob seu controle: aparece a indicação "Editado por você" e sua Machine não mexe mais nela. Use **Manter atualizada**, abaixo da descrição ou em **Editar**, para deixar o controle com sua Machine novamente. Se salvar sem preencher a descrição, nenhuma descrição aparece.

Em um projeto de Trabalho compartilhado, sua equipe só vê a descrição quando tudo em que ela se baseia também foi compartilhado com a equipe. As alterações que você fizer ficam só com você.

## Mover um projeto

Arraste o projeto para qualquer lugar da coluna de outra etapa, mesmo que ela seja longa e você precise rolar bastante. Perto da borda de um quadro que rola na horizontal, o quadro também rola. No celular ou usando o teclado, abra **⋯** e escolha **Mover para**. A mudança que você fizer continua valendo até uma mensagem mais recente mover o projeto.

**Etapas**, no topo do quadro, mostra apenas as etapas que você escolher para aquele quadro. **Limpar** mostra todas novamente.

Abaixo de uma etapa, "4 sem resposta há mais de 10 dias": toque para mostrar apenas esses projetos no quadro e na lista. Toque novamente para mostrar todos.

Cada cartão mostra a próxima etapa, o motivo da mudança e a data. No canto, mostra há quanto tempo foi seu último contato, como "3d" ou "hoje". Se o nome começar igual ao de muitos outros, como "Venda: Acme", com Acme como organização, ele aparece como "Acme".

Quando uma ligação para o projeto é agendada, a data dela substitui a próxima etapa anterior. Depois da ligação, sua Machine confere as anotações e as mensagens mais recentes para encontrar a próxima etapa. A etapa anterior fica oculta enquanto isso. Se você mover o projeto, a etapa que escolheu continua valendo, mas uma verificação ainda pode atualizar a próxima etapa.

A contagem de dias sem resposta começa na mensagem mais recente que você enviou sobre o projeto. Uma resposta mais recente zera a contagem.

## Dividir um projeto

Quando um projeto reúne mais de um assunto, **Dividir…** no menu **⋯** pede à sua Machine que crie de dois a quatro projetos, cada um com um nome, uma descrição e a indicação de quais conversas, tarefas e pessoas devem ficar em cada um. Nada muda ainda: renomeie os projetos, mova itens entre eles, deixe-os no projeto original ou remova-os. Depois, confirme.

Os novos projetos ficam no mesmo quadro e na mesma etapa, e são compartilhados com as mesmas pessoas que o projeto original, nunca com mais pessoas. A página mostra em quais projetos ele foi dividido, com a opção **Desfazer**, que restaura tudo.

## Um projeto para cada trabalho

Um projeto é um trabalho que envolve as mesmas pessoas ou tem um único objetivo, como um negócio com o parceiro e o cliente, ou uma festa. Mensagens do mesmo tipo enviadas a várias pessoas diferentes, como convites, propostas ou candidaturas, não formam um único projeto: cada pessoa que responder ganha um projeto próprio, e as mensagens sem resposta não entram em projetos.

Sua Machine não adiciona uma nova conversa a um projeto que já reúne vários contatos diferentes que não têm ninguém em comum. E, quando uma verificação encontra um novo projeto para uma conversa por e-mail ou Slack que já está em um projeto de um quadro, a conversa continua no mesmo projeto: uma conversa, um cartão. Suas escolhas sempre prevalecem.

Quando dois projetos em um quadro parecem ser iguais, escolha **Mesclar** ou **Manter os dois**. A mesclagem reúne as mensagens, pessoas, tarefas e mudanças dos dois projetos. Ela mantém a etapa que você escolheu, se houver, e a próxima etapa mais recente. **Desfazer** restaura os dois projetos.

Quando um projeto já reúne vários contatos diferentes, a página avisa, por exemplo: "Reúne 40 contatos diferentes, 35 nunca responderam." **Dividir…** sugere criar um projeto para cada contato que respondeu, adicionando-o ao projeto próprio, se já tiver um, e removendo as mensagens sem resposta. Nada é excluído, e **Desfazer** restaura tudo. **Manter como um só** deixa o projeto como está.

## Tarefas de um projeto

Uma tarefa pode pertencer a um único projeto. Sua Machine escolhe o projeto quando a conversa ou as pessoas envolvidas estão em um único projeto aberto. O nome do projeto aparece abaixo do título da tarefa. **Projeto**, em **Detalhes** da tarefa, ou **Colocar em um projeto** no menu de comandos (Ctrl K) permite mudar ou remover o projeto. Sua escolha continua valendo.

A página de um projeto lista as tarefas em **Tarefas**, com as abertas primeiro, e o quadro mostra quantas estão abertas. **Documentos** reúne os arquivos e links das mensagens do projeto, além de documentos e anotações com o nome do projeto ou sobre ele ([Documentos](docs.md#on-people-and-projects)). Vincular uma tarefa a um projeto compartilhado não compartilha mais nada: sua equipe continua vendo apenas o conteúdo de mensagens compartilhadas.

Uma vez por semana, sua Machine procura projetos que ficaram parados: sem novidades há 10 dias ou mais, sem tarefas abertas e sem promessas pendentes. Para até três projetos, ela adiciona uma tarefa com uma próxima etapa específica, como "Enviar o formulário de pedido assinado para Sam", com um link para a mensagem que deu origem à tarefa. Se não encontrar uma etapa clara, não adiciona nada. Se você descartar uma sugestão, o projeto não será sugerido novamente por quatro semanas.

Se a etapa for algo que pediram para você escrever, como um plano ou respostas, a tarefa aparece como **Preparada**. Nada é enviado até você aprovar. Qualquer outra coisa, como uma escolha ou algo que você faz pessoalmente, continua por sua conta.

## Organização de um projeto

Cada projeto pode estar vinculado a uma organização. A organização aparece com um link na página do projeto, na lista e no quadro.

Se ninguém tiver escolhido uma organização, sua Machine define uma com base nas pessoas e nas mensagens do projeto, sem incluir seus colegas. Ela só faz isso quando fica claro qual organização está do outro lado. E-mails pessoais, como Gmail, nunca contam, e projetos com várias empresas ficam sem organização. O formulário do projeto mostra "Com base nas pessoas".

Sua Machine também espera você escrever para alguém dessa organização ou se encontrar com essa pessoa. Assim, um e-mail de alguém desconhecido nunca faz a organização dessa pessoa ser associada ao projeto.

Depois, uma revisão confere se a organização combina com o assunto do projeto. Se ela for apenas o local de trabalho de alguém envolvido, como o empregador de uma pessoa amiga em um show, a organização é removida.

Sua escolha em **Editar** sempre continua valendo, inclusive quando você remove a organização. **Mesma organização que…** transfere os projetos de uma organização, e **Separar** os transfere de volta.

## Quadros

Projetos do mesmo tipo organizados por etapas, como um pipeline de avaliação. No menu **⋯** de um quadro, você encontra **Editar quadro** (nome, etapas e projetos que fazem parte dele), **Abrir neste quadro** e **Novo quadro**.

As verificações continuam adicionando projetos compatíveis e colocando-os em uma etapa. Quando não têm certeza, o quadro mostra "2 projetos podem fazer parte deste quadro": **Adicionar** ou **Deixar de fora**. Marque alguns ou **Selecionar tudo** para decidir de uma vez e use **Desfazer** logo em seguida se mudar de ideia. Se um projeto reunir vários contatos, ao adicioná-lo, ele vira um projeto para cada contato.

Um quadro novo, ou um quadro sugerido que você salvar, analisa todo o seu histórico uma vez. Ele cria um projeto para cada organização compatível e coloca cada um em uma etapa. Enquanto isso, o cabeçalho mostra "Analisando seu histórico…". Quando termina, mostra quantos projetos foram adicionados e quantos aguardam sua decisão. Um quadro Só você mantém para você o que encontrar.

**Follow-ups…** no menu **⋯** de um quadro envia follow-ups automaticamente quando alguém não responde. Veja [Follow-ups](follow-ups.md).

## Concluído quando

**Concluído quando**, em **Editar** em qualquer projeto, dentro ou fora de um quadro, explica em palavras simples o que significa concluir o projeto e qual comprovação é necessária: **Uma página no ar** (The Machine abre o link da mensagem da outra pessoa e verifica se a página inclui um link para você) ou **A mensagem da pessoa**. As verificações sugerem uma opção para anúncios de parceiros.

Uma verificação só move o projeto para a última etapa quando encontra a comprovação, que fica vinculada à página do projeto. Se o projeto não estiver em um quadro, ele é marcado como concluído. Para desfazer, use **Desfazer** no menu **⋯**, em Alterações recentes.

Se você mudar **Concluído quando** depois e a comprovação de um projeto concluído deixar de corresponder, ele será reaberto. A tarefa também acompanha a nova condição. Você ainda pode usar **Feito** ou **Ganho** manualmente. A página também mostra o que está impedindo a conclusão, como falta de resposta há mais de 10 dias ou uma promessa atrasada, e adiciona uma tarefa para resolver isso, se ainda não houver uma. A verificação acontece todos os dias úteis, mesmo sem mensagens novas. Nada é enviado sem você.

## Pipeline

**Pipeline**, no topo de um quadro, soma o valor dos projetos abertos por etapa e mostra o que deve ser fechado a cada mês, com base nas datas de fechamento. Projetos ganhos, perdidos ou parados não contam como abertos. O valor dos projetos ganhos neste mês aparece separadamente.

Os valores aparecem em euros, a menos que sua Machine esteja configurada para outra moeda. Com **Proprietário** em Filtros, são contabilizados apenas os seus projetos.

## Quadro de um colega

Em **Equipe**, os quadros que seus colegas compartilham aparecem ao lado dos seus. Os que têm mais projetos em comum com você aparecem primeiro. O cabeçalho informa de quem é o quadro e com quem ele é compartilhado: com toda a equipe ("Quadro da Ada, compartilhado com a equipe") ou apenas com os colegas que a pessoa escolheu ("Ada compartilhou este quadro com você").

Cada projeto mostra o que aconteceu por último, com a data: a linha mais recente compartilhada com a equipe ou, se tiver ocorrido depois, a última mudança de etapa. Em um quadro com projetos de mais de um colega, a linha termina com o nome de quem é o projeto ("por Ada").

O quadro de um colega pode ter menos projetos do que ele vê: projetos que manteve privados ou que incluem uma conversa pessoal nunca saem da Machine dele. Pessoas marcadas como Pessoais para esse colega não aparecem nos projetos compartilhados. No seu quadro, o cabeçalho mostra "Compartilhado com a equipe" e quantos projetos ficam só com você. Esses projetos têm um cadeado.

**Meus**, **Comigo** e **Todos** definem o que aparece em um quadro compartilhado e na lista de projetos de Equipe. Meus mostra os projetos em que você está envolvido: uma conversa do projeto, um projeto de sua responsabilidade ou uma tarefa sua sobre ele. Comigo mostra o que depende de você: uma tarefa aberta sobre o projeto ou uma conversa cuja mensagem mais recente foi enviada para você.

Cada projeto aparece como no quadro da pessoa responsável, na mesma ordem: organização, tempo desde a linha compartilhada mais recente, próxima etapa e "Sem resposta há N dias". A próxima etapa ou o motivo que aparece em uma mensagem que a pessoa manteve só para ela não é mostrado. O restante da etapa fica recolhido em **Mostrar mais N**. Nada disso muda o que é compartilhado.

Em qualquer quadro, o nome de um projeto que seja igual ao do quadro não aparece no cartão. Por exemplo, "Anúncios: Acme" aparece como "Acme" no quadro Anúncios.
