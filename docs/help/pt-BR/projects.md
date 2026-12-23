---
title: Projetos
area: graph
summary: O que está acontecendo, encontrado nas suas mensagens ou adicionado manualmente, em quadros com etapas como as de negócios em um CRM.
code: machine/graph/core.py, crm.py, dashboard.html
order: 4
translated: 7f7b295697e98605
---
Sua Machine dá nome aos projetos com base no assunto das suas mensagens. Mensagens que parecem fazer parte de um projeto aparecem como “provavelmente faz parte dele”. Se você renomear um projeto com o nome de outro projeto na página dele, os dois se juntam. Já **Editar** informa que esse nome já está em uso. Ou gerencie os projetos manualmente, como negócios em um CRM.

## Adicionar um projeto

**Novo projeto** na parte de cima de um quadro, **+ Adicionar** em uma etapa, **Novo projeto** no topo da lista, **+** na barra superior do celular ou na página de uma pessoa ou organização.

Dê um nome ao projeto e escolha um quadro e uma etapa. Você também pode selecionar **+ Novo quadro**: dê um nome, confira as etapas sugeridas pela The Machine, remova ou adicione etapas e, ao salvar, o projeto será colocado na primeira etapa. Depois, escolha uma organização (pesquise no seu Graph ou **Adicionar** uma nova), um valor, uma data prevista para fechar, pessoas e observações. Os projetos do seu Graph com nomes parecidos aparecem primeiro.

## Editar, ganhar ou perder um projeto

- **Editar** na página do projeto ou em **Editar**, no menu **⋯** do quadro (ou pressione E), permite alterar tudo isso. **Salvar** fica disponível quando algo muda. Se o projeto não estiver em nenhum quadro, a página mostra **Colocar em um quadro**. Se ainda não houver quadros, um novo será criado.
- Para um negócio, marque como **Ganho** ou **Perdido** e informe o motivo. Isso vale para projetos com valor ou data prevista para fechar, ou que estejam em um quadro que tenha essas informações. Um projeto ganho vai para a última etapa do quadro; um perdido vai para Parado ou recusado. Os demais projetos são finalizados com **Feito**. **Reabrir** desfaz essa ação.
- **Arquivar** remove o projeto do quadro e das listas. Uma nova mensagem sobre ele faz com que volte.
- **Excluir** remove o projeto de vez. As mensagens e as pessoas continuam lá.

## Descrição

Uma ou duas frases sob o nome do projeto, explicando o que ele é e em que ponto está. Sua Machine cria a descrição com base nas mensagens, tarefas, promessas, fatos e etapa do projeto, e a atualiza quando algo muda, como uma nova mensagem, a mudança de etapa ou um resultado ganho ou perdido. Se ainda não houver nada específico para dizer, nenhuma descrição será exibida.

Altere a descrição em **Descrição**, na opção **Editar** do projeto. Depois disso, ela fica sob seu controle: aparece “Editada por você”, e sua Machine não mexe mais nela. Use **Manter atualizada**, abaixo da descrição ou em **Editar**, para devolvê-la à sua Machine. Se salvar a descrição vazia, nenhuma descrição será exibida.

Em um projeto de trabalho compartilhado, sua equipe só vê a descrição se também tiver recebido tudo o que serviu de base para ela. O que você editar fica só com você.

## Mover um projeto

Arraste o projeto para qualquer etapa, até mesmo para uma coluna bem mais abaixo em um quadro longo. Perto da borda de um quadro que rola na horizontal, o quadro também rola. No celular ou com o teclado, use **⋯** e **Mover para**. A etapa escolhida fica até uma mensagem mais recente mover o projeto.

**Etapas**, no topo do quadro, mostra apenas as etapas que você escolher, em cada quadro. **Limpar** mostra todas de novo.

“4 sem resposta há mais de 10 dias” sob uma etapa: toque para mostrar só esses projetos, no quadro e na lista. Toque novamente para mostrar todos.

Cada cartão mostra a próxima etapa, o motivo da mudança e a data. No canto, indica há quanto tempo foi seu último contato, como “3d” ou “hoje”. Um nome que começa como muitos outros, como “Venda: Acme”, quando Acme é a organização, aparece como “Acme”.

Quando uma ligação para esse projeto é agendada, a data dela substitui a próxima etapa anterior. Depois da ligação, sua Machine confere as anotações e as mensagens mais recentes para encontrar a próxima etapa. A etapa antiga fica oculta enquanto isso. Se você mover um projeto, a etapa escolhida por você permanece, mas a próxima etapa ainda pode ser atualizada após uma verificação.

A contagem de mensagens sem resposta começa na mensagem mais recente que você enviou sobre o projeto. Uma resposta mais recente zera a contagem.

## Dividir um projeto

Quando um projeto reúne mais de uma coisa, **Dividir…**, no menu **⋯**, pede à sua Machine de dois a quatro projetos novos, cada um com um nome, uma frase sobre o que é e a indicação de quais conversas, tarefas e pessoas ficam em cada um. Nada muda ainda: renomeie os projetos, mova qualquer item para outra parte, deixe-o no projeto ou remova-o e, depois, confirme.

Os novos projetos ficam no mesmo quadro e na mesma etapa, e são compartilhados com as mesmas pessoas do projeto original, nunca com mais pessoas. A página informa em quais projetos ele foi dividido e mostra **Desfazer**, que restaura tudo.

## Um projeto por trabalho

Um projeto é um trabalho com as mesmas pessoas ou um único objetivo, como um negócio com o parceiro e o cliente ou um evento. Mensagens do mesmo tipo enviadas a muitas pessoas diferentes, como convites, propostas ou mensagens para candidatos, não formam um único projeto. Cada pessoa que responder terá seu próprio projeto, e mensagens sem resposta não entram em projetos.

Sua Machine não adiciona uma nova conversa a um projeto que já reúne vários contatos diferentes que não têm ninguém em comum. E, quando uma verificação identifica um novo projeto para uma conversa por e-mail ou Slack que já pertence a um projeto em um quadro, a conversa continua nele: uma conversa, um cartão. As escolhas que você fizer sempre prevalecem.

Quando dois projetos em um quadro parecem ser o mesmo, escolha **Mesclar** ou **Manter os dois**. A mesclagem reúne as mensagens, pessoas, tarefas e movimentações. Mantém a etapa que você escolheu, se houver, e a próxima etapa mais recente. **Desfazer** restaura os dois projetos.

Quando um projeto já mistura muitos contatos diferentes, a página informa, por exemplo: “Mistura 40 contatos diferentes, 35 nunca responderam”. **Dividir…** nessa página sugere um projeto para cada contato que respondeu, adicionando-o ao projeto dessa pessoa, se ela já tiver um. As mensagens sem resposta são removidas do projeto. Nada é excluído, e **Desfazer** restaura tudo. **Manter como um só** mantém o projeto como está.

## Tarefas de um projeto

Uma tarefa pode pertencer a um projeto. Sua Machine associa a tarefa quando a conversa ou as pessoas envolvidas fazem parte de um único projeto aberto, e o nome do projeto aparece sob o título da tarefa. **Projeto**, em **Detalhes** da tarefa, ou **Colocar em um projeto**, no menu de comandos (Ctrl K), permite alterar o projeto ou remover a associação. Sua escolha é mantida.

A página de um projeto lista as tarefas em **Tarefas**, com as abertas primeiro. O quadro mostra quantas estão abertas. Em **Documentos**, aparecem os documentos vinculados nas mensagens do projeto ou que têm o nome dele ([Documentos](docs.md#on-people-and-projects)). Vincular uma tarefa a um projeto compartilhado não compartilha mais nada: sua equipe continua vendo apenas o que veio de mensagens compartilhadas.

Uma vez por semana, sua Machine procura projetos sem novidades: nada novo há 10 dias ou mais, nenhuma tarefa aberta e nenhuma promessa. Para até três projetos, ela adiciona uma tarefa com uma próxima etapa específica, como “Enviar o formulário de pedido assinado para Sam”, com um link para a mensagem usada como referência. Se não encontrar uma etapa clara, não adiciona nada. Se você descartar uma sugestão, o projeto não será sugerido novamente por quatro semanas.

Quando a etapa é algo que pediram por escrito, como um plano ou respostas, a tarefa fica **Preparada**. Nada é enviado até você aprovar. Qualquer outra coisa, como uma decisão ou algo que você faz pessoalmente, continua por sua conta.

## Organização de um projeto

Cada projeto pode ser vinculado a uma organização. O nome dela aparece na página, na lista e no quadro, com um link.

Se ninguém escolher uma organização, sua Machine define uma com base nas pessoas e nas mensagens do projeto, sem incluir seus colegas. Isso só acontece quando fica claro qual é a outra parte: e-mails pessoais, como Gmail, nunca contam, e projetos com várias empresas ficam sem organização. O formulário do projeto mostra “Com base nas pessoas”.

Ela também espera até que você tenha escrito para alguém dessa organização ou se encontrado com essa pessoa. Assim, uma mensagem de alguém desconhecido nunca associa a organização dessa pessoa a um projeto.

Depois, uma verificação compara a organização com o assunto do projeto. Se ela for apenas o local de trabalho de alguém no projeto, como o empregador de um amigo em um show, será removida.

Sua escolha em **Editar** sempre é mantida, inclusive quando você remove a organização. **Mesma organização que…** transfere os projetos de uma organização, e **Separar** os transfere de volta.

## Quadros

Projetos do mesmo tipo organizados por etapas, como um pipeline de avaliação. No menu **⋯** de um quadro: **Editar quadro** (nome, etapas e projetos incluídos), **Abrir neste quadro** e **Novo quadro**.

As verificações continuam adicionando projetos relevantes e colocando-os em uma etapa. Quando não têm certeza, o quadro mostra “2 projetos podem pertencer aqui”: escolha **Adicionar** ou **Deixar de fora**. Marque alguns ou use **Selecionar tudo** para resolver de uma vez. Se mudar de ideia, use **Desfazer** logo em seguida. Um projeto que reúne várias partes interessadas vira um projeto por parte quando você o adiciona.

Um quadro novo, ou um quadro sugerido que você salva, analisa todo o seu histórico uma vez. Ele cria um projeto para cada organização relevante e coloca cada um em uma etapa. Enquanto isso, o cabeçalho mostra “Analisando seu histórico…”. Depois, informa quantos projetos foram adicionados e quantos aguardam você. Em um quadro Só você, os resultados ficam visíveis apenas para você.

**Follow-ups…**, no menu **⋯** de um quadro, faz o follow-up automaticamente quando alguém não responde. Consulte [Follow-ups](follow-ups.md).

## Concluído quando

**Concluído quando**, em **Editar** em qualquer projeto, com ou sem quadro, descreve em palavras simples o que significa concluir o projeto e qual é a comprovação: **Uma página no ar** (a The Machine abre o link da mensagem da outra pessoa e verifica se ele leva até você) ou **A mensagem da pessoa**. As verificações sugerem uma opção para anúncios de parceiros.

Uma verificação só move um projeto para a última etapa quando há essa comprovação, vinculada na página do projeto. Se o projeto não estiver em nenhum quadro, ele será marcado como concluído. Para desfazer, use **Desfazer** no menu **⋯**, em Alterações recentes.

Se você alterar **Concluído quando** depois, um projeto concluído será reaberto caso a comprovação não corresponda mais ao novo critério. A tarefa dele acompanha o novo critério. Você também pode usar **Feito** ou **Ganho** manualmente. A página mostra ainda o que está impedindo o avanço (sem resposta há mais de 10 dias, uma promessa atrasada) e adiciona uma tarefa para resolver isso, caso ainda não haja uma. A verificação é feita em todos os dias úteis, mesmo sem novas mensagens. Nada é enviado sem sua autorização.

## Pipeline

**Pipeline**, no topo de um quadro, soma o valor dos projetos abertos em cada etapa e mostra o valor previsto para fechar em cada mês, com base nas datas previstas para fechar. Projetos ganhos, perdidos ou parados não estão abertos. O total ganho neste mês aparece separado.

Os valores são em euros, a menos que sua Machine esteja configurada para outra moeda. Com **Proprietário** em Filtro, a soma inclui apenas seus projetos.

## Quadro de uma pessoa da equipe

Em **Equipe**, os quadros compartilhados pelas pessoas da equipe aparecem ao lado dos seus. Os quadros com mais projetos seus aparecem primeiro. O cabeçalho informa de quem é o quadro e com quem ele foi compartilhado: com toda a equipe (“Quadro de Ada, compartilhado com a equipe”) ou apenas com as pessoas escolhidas (“Ada compartilhou este quadro com você”).

Cada projeto mostra o que aconteceu por último e a data: a linha mais recente compartilhada com a equipe ou, se tiver acontecido depois, a última movimentação. Em um quadro com projetos de mais de uma pessoa da equipe, a linha termina com o nome de quem é o projeto (“por Ada”).

O quadro de uma pessoa da equipe pode ter menos projetos do que ela vê. Um projeto que ela manteve privado ou que contém uma conversa pessoal nunca sai da Machine dela. Uma pessoa marcada como Pessoal para ela não aparece nos projetos compartilhados. No seu próprio quadro, o cabeçalho mostra “Compartilhado com a equipe” e quantos projetos continuam só com você. Esses projetos têm um cadeado.

**Meus**, **Comigo** e **Todos** definem o que aparece em um quadro compartilhado e na lista de projetos da equipe. **Meus** mostra os projetos em que você participa: uma conversa, um projeto do qual você é responsável ou uma tarefa sua sobre o projeto. **Comigo** mostra o que depende de você: uma tarefa aberta sobre o projeto ou uma conversa cuja mensagem mais recente foi enviada para você.

Cada projeto aparece como no quadro da pessoa responsável e na mesma ordem: a organização, há quanto tempo foi compartilhada a linha mais recente, a próxima etapa e “Sem resposta há N dias”. A próxima etapa ou o motivo que vier de uma mensagem que continua privada para essa pessoa não aparece. As demais etapas ficam recolhidas em **Mostrar mais N**. Nada disso altera o que é compartilhado.

Em qualquer quadro, um projeto com o mesmo nome do quadro aparece sem o nome do quadro (“Anúncios: Acme” aparece como “Acme” em Anúncios).
