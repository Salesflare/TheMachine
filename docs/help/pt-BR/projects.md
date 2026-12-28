---
title: Projetos
area: graph
summary: O que está acontecendo, encontrado nas suas mensagens ou adicionado por você, em quadros com etapas, como negócios em um CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: 896b0887ab069929
---
Sua Machine dá nome aos projetos com base no assunto das suas mensagens. Mensagens que parecem fazer parte de um projeto aparecem como “provavelmente faz parte”. Renomear um projeto com o nome de outro na página dele une os dois; **Editar** avisa que esse nome já está em uso. Ou gerencie os projetos manualmente, como negócios em um CRM.

## Adicionar um projeto

**Novo projeto** no topo de um quadro, **+ Adicionar** abaixo de uma etapa, **Novo projeto** no topo da lista, **+** na barra superior do celular ou na página de uma pessoa ou organização.

Dê um nome, escolha um quadro e uma etapa (ou **+ Novo quadro**: dê um nome, confira as etapas sugeridas pela The Machine, remova alguma ou adicione as suas. Ao salvar, o projeto fica na primeira etapa), uma organização (pesquise no seu Graph ou **Adicionar** uma nova), um valor, uma data prevista para fechar, pessoas e notas. Os projetos que já estão no seu Graph e têm um nome parecido aparecem primeiro.

## Editar, ganhar ou perder um projeto

- **Editar** na página do projeto ou **Editar** no menu **⋯** do quadro (ou pressione E) permite alterar tudo isso. **Salvar** fica disponível quando algo muda. Se o projeto não estiver em nenhum quadro, a página mostra **Colocar em um quadro**. Se ainda não houver quadros, um novo será criado.
- **Ganho** ou **Perdido**, com o motivo, para um negócio: um projeto com valor ou data prevista para fechar, ou que esteja em um quadro que tenha um. Ganho move o projeto para a última etapa do quadro; Perdido, para Parado ou recusado. Os outros projetos terminam com **Feito**. **Reabrir** desfaz a ação.
- **Arquivar** remove o projeto do quadro e das listas. Uma nova mensagem sobre ele faz com que volte.
- **Excluir** remove o projeto definitivamente. As mensagens e as pessoas continuam lá.

## Descrição

Uma ou duas frases abaixo do nome do projeto, explicando do que se trata e em que ponto está. Sua Machine escreve a descrição com base nas mensagens, tarefas, promessas, fatos e etapa do projeto, e atualiza o texto quando algo muda, como uma nova mensagem, a mudança de etapa ou uma vitória ou derrota. Se ainda não houver nada específico para dizer, a descrição não aparece.

Altere a descrição em **Descrição**, na opção **Editar** do projeto. Depois disso, ela fica por sua conta: aparece “Editada por você” e sua Machine não mexe mais nela. **Manter atualizada**, abaixo da descrição ou em **Editar**, devolve esse controle à sua Machine. Se salvar a descrição vazia, ela não aparece.

Em um projeto de trabalho compartilhado, sua equipe só vê a descrição se tudo o que serviu de base para ela também tiver sido compartilhado. As alterações feitas por você continuam visíveis só para você.

## Mover um projeto

Arraste o projeto para qualquer coluna de outra etapa, mesmo que ela esteja bem abaixo em uma lista longa. Perto da borda de um quadro que rola para os lados, o quadro acompanha a rolagem. No celular ou usando o teclado, abra **⋯** e escolha **Mover para**. A etapa escolhida por você permanece até uma mensagem mais recente mover o projeto.

**Etapas**, no topo de um quadro, mostra apenas as etapas que você escolher para aquele quadro. **Limpar** mostra todas novamente.

“4 sem resposta há mais de 10 dias” abaixo de uma etapa: toque para mostrar apenas esses projetos no quadro e na lista. Toque novamente para mostrar todos.

Cada cartão mostra o próximo passo, o motivo da mudança e a data. No canto, mostra há quanto tempo foi seu último contato, como “3d” ou “hoje”. Um nome que começa como vários outros, como “Venda: Acme”, com Acme como organização, aparece como “Acme”.

Quando uma chamada para esse projeto é marcada, a data dela substitui o próximo passo anterior. Depois da chamada, sua Machine confere as notas e as mensagens mais recentes para encontrar o próximo passo. O passo anterior fica oculto enquanto isso. Se você mover um projeto, a etapa escolhida permanece, mas a verificação ainda pode atualizar o próximo passo.

A contagem de dias sem resposta começa na última mensagem que você enviou sobre o projeto. Uma resposta mais recente zera a contagem.

## Dividir um projeto

Quando um projeto reúne mais de um assunto, **Dividir…** no menu **⋯** pede à sua Machine que crie de dois a quatro projetos, cada um com um nome, uma descrição do assunto e uma indicação de quais conversas, tarefas e pessoas ficam em cada um. Nada muda ainda: renomeie os projetos, mova itens para outras partes, deixe-os no projeto ou remova-os e, depois, confirme.

Os novos projetos ficam no mesmo quadro e na mesma etapa, e são compartilhados com as mesmas pessoas do original, nunca com mais gente. A página informa em quais projetos ele foi dividido, com a opção **Desfazer**, que restaura tudo. Os dois projetos aparecem imediatamente. Enquanto sua Machine procura outras mensagens relacionadas, o projeto mostra “ainda sendo incluído no seu Graph”. Essa mensagem desaparece sozinha.

## Um projeto por trabalho

Um projeto representa um trabalho com as mesmas pessoas ou um único objetivo, como um negócio com seu parceiro e cliente, ou uma festa. Mensagens do mesmo tipo enviadas a várias pessoas diferentes, como convites, propostas ou candidaturas, não formam um único projeto. Cada pessoa que responder ganha um projeto próprio, e as mensagens sem resposta ficam fora dos projetos.

Sua Machine mantém uma conversa nova fora de um projeto que já reúna vários contatos separados e com o qual ela não tenha ninguém em comum. Além disso, quando uma verificação sugere um novo projeto para uma conversa de e-mail ou Slack que já está em um projeto de um quadro, a conversa continua naquele projeto: uma conversa, um cartão. As escolhas que você fizer sempre prevalecem.

Quando dois projetos em um quadro parecem ser iguais, escolha **Mesclar** ou **Manter os dois**. Mesclar reúne as mensagens, pessoas, tarefas e mudanças de etapa. A mesclagem mantém a etapa escolhida por você, se houver, e o próximo passo mais recente. **Desfazer** restaura os dois projetos.

Quando um projeto já mistura vários contatos separados, a página informa isso, por exemplo: “Junta 40 contatos distintos, 35 nunca responderam”. **Dividir…** sugere criar um projeto para cada contato que respondeu, adicionando-o ao projeto que já tiver, e remover as mensagens sem resposta. Nada é excluído, e **Desfazer** restaura tudo. **Manter como um só** mantém o projeto como está.

## Tarefas de um projeto

Uma tarefa pode pertencer a um projeto. Sua Machine a associa a um projeto aberto quando a conversa dela ou as pessoas relacionadas estão em um único projeto aberto. O nome do projeto aparece abaixo do título da tarefa. **Projeto**, em **Detalhes** da tarefa, ou **Colocar em um projeto** no menu de comandos (Ctrl K), permite mudar ou remover a associação. A escolha que você fizer permanece.

A página de um projeto lista as tarefas em **Tarefas**, com as abertas primeiro, e o quadro mostra quantas estão abertas. Os **Documentos** são os arquivos e links nas mensagens do projeto, além de documentos e notas com o nome dele ou relacionados a ele ([Documentos](docs.md#on-people-and-projects)). Associar uma tarefa a um projeto compartilhado não compartilha mais nada: sua equipe continua vendo apenas o que veio de mensagens compartilhadas.

Uma vez por semana, sua Machine procura projetos sem novidades: nada novo há 10 dias ou mais, nenhuma tarefa aberta e nenhuma promessa. Para no máximo três projetos, ela adiciona uma tarefa com um próximo passo específico, como “Enviar o formulário de pedido assinado para Sam”, com um link para a mensagem em que se baseou. Se não encontrar um passo claro, não adiciona nenhuma tarefa. Se você descartar uma sugestão, aquele projeto não será sugerido novamente por quatro semanas.

Quando o passo é algo por escrito que pediram a você, como um plano ou respostas, a tarefa aparece como **Preparada**. Nada é enviado até você aprovar. Qualquer outra coisa, como uma decisão ou algo que você faça pessoalmente, continua por sua conta.

## Organização de um projeto

Cada projeto pode estar associado a uma organização. A página, a lista e o quadro mostram a organização com um link.

Se ninguém escolher uma organização, sua Machine define uma com base nas pessoas e nas mensagens do projeto, sem incluir seus colegas. Ela só faz isso quando uma organização é claramente a outra parte. E-mails pessoais, como Gmail, nunca contam, e projetos com várias empresas ficam sem organização. Nesse caso, o formulário do projeto mostra “Das pessoas dele”.

Ela também espera até que você tenha escrito para alguém dessa organização ou se encontrado com essa pessoa, para que um e-mail de desconhecido nunca associe a organização dele a um projeto.

Depois, uma revisão confere se a organização corresponde ao assunto do projeto. Se ela for apenas o local de trabalho de alguém envolvido, como o empregador de um amigo que vai a um show, ela será removida.

A organização escolhida em **Editar** permanece, mesmo que você a remova. **Mesma organização que…** leva junto os projetos de uma organização; **Separar** os traz de volta.

## Quadros

Projetos do mesmo tipo organizados por etapas, como um pipeline de avaliação. No menu **⋯** de um quadro: **Editar quadro** (nome, etapas e projetos incluídos), **Abrir neste quadro** e **Novo quadro**.

As verificações continuam adicionando projetos que se encaixam e colocando-os em uma etapa. Quando não têm certeza, o quadro mostra “2 projetos podem ficar aqui”: **Adicionar** ou **Deixar de fora**. Marque alguns ou escolha **Selecionar tudo** para decidir de uma vez. Se mudar de ideia, escolha **Desfazer** logo em seguida. Se um projeto reunir várias partes, ao adicioná-lo, ele se transforma em um projeto para cada uma delas.

Um quadro novo ou um quadro sugerido que você salvar analisa todo o seu histórico uma vez. Ele cria um projeto para cada organização adequada e coloca cada projeto em uma etapa. Enquanto isso, o cabeçalho mostra “Analisando seu histórico…”. Depois, informa quantos projetos foram adicionados e quantos aguardam sua decisão. Um quadro Só para você mantém os resultados visíveis apenas para você.

**Follow-ups…** no menu **⋯** de um quadro faz follow-up automaticamente quando alguém não responde. Consulte [Follow-ups](follow-ups.md).

## Concluído quando

**Concluído quando**, em **Editar** de qualquer projeto, esteja ele em um quadro ou não, descreve em palavras simples o que significa concluir o projeto e qual evidência comprova isso: **Uma página no ar** (The Machine abre o link da mensagem da outra pessoa e verifica se ele leva até você) ou **A mensagem da pessoa**. As verificações sugerem uma opção para anúncios de parceiros.

Uma verificação só move o projeto para a última etapa quando há essa evidência, com um link na página do projeto. Se o projeto não estiver em um quadro, ele é marcado como concluído, e **Desfazer** aparece no menu **⋯**, em Mudanças recentes.

Se você alterar **Concluído quando** depois, um projeto concluído será reaberto caso a evidência não corresponda mais. A tarefa dele acompanha a nova condição. Você ainda pode marcar **Feito** ou **Ganho** manualmente. A página também mostra o que está impedindo a conclusão, como uma resposta que não chegou há mais de 10 dias ou uma promessa atrasada, e adiciona uma tarefa para resolver isso quando o projeto ainda não tiver nenhuma. A verificação acontece todos os dias úteis, mesmo quando não chegam mensagens novas. Nada é enviado sem sua autorização.

## Pipeline

**Pipeline**, no topo de um quadro, soma o valor dos projetos abertos por etapa e mostra o valor previsto para fechar em cada mês, com base nas datas de fechamento. Projetos ganhos, perdidos ou parados não são considerados abertos. O valor ganho neste mês aparece separado.

Os valores são em euros, a menos que sua Machine esteja configurada para outra moeda. Com **Proprietário** em **Filtro**, a soma considera apenas os seus projetos.

## Quadro de um colega

Em **Equipe**, os quadros compartilhados pelos seus colegas aparecem ao lado dos seus, começando pelos que têm mais projetos seus. O cabeçalho informa de quem é o quadro e com quem ele foi compartilhado: com toda a equipe (“Quadro de Ada, compartilhado com a equipe”) ou apenas com os colegas escolhidos (“Ada compartilhou este quadro com você”).

Cada projeto mostra o que aconteceu por último e a data: a linha mais recente compartilhada com a equipe ou a última mudança de etapa, se tiver acontecido depois. Em um quadro com projetos de mais de um colega, a linha termina com o nome de quem é o projeto (“por Ada”).

Um quadro de um colega pode ter menos projetos do que ele vê: um projeto que ele manteve privado ou que inclui uma conversa pessoal nunca sai da Machine dele. Alguém marcado como pessoal para ele não aparece nos projetos compartilhados. No seu próprio quadro, o cabeçalho mostra “Compartilhado com a equipe” e quantos projetos continuam só com você. Esses projetos têm um cadeado.

**Meus**, **Comigo** e **Todos** definem o que aparece em um quadro compartilhado e na lista de projetos da equipe. Meus mostra o que envolve você: uma conversa do projeto, um projeto de que você é responsável ou uma tarefa sua relacionada a ele. Comigo mostra o que depende de você: uma tarefa aberta relacionada ao projeto ou uma conversa em que a mensagem mais recente foi enviada para você.

Cada projeto aparece como no quadro de quem é responsável por ele, na mesma ordem: a organização, há quanto tempo foi compartilhada a linha mais recente, o próximo passo e “Sem resposta há N dias”. Um próximo passo ou um motivo que esteja em uma mensagem mantida em privado não aparece. O restante da etapa fica recolhido em **Mostrar mais N**. Nada disso altera o que é compartilhado.

Em qualquer quadro, um projeto com o mesmo nome do quadro aparece sem o nome do quadro (“Anúncios: Acme” aparece como “Acme” em Anúncios).
