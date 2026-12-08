---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: páginas, resumos e linhas do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f40f59208092ad35
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, a partir das suas mensagens e reuniões. Newsletters, recibos e outros e-mails enviados em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome da loja) conta para a organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

Ela começa com a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias"; contatos mais antigos aparecem com a data. Passe o cursor sobre a data para ver o dia exato. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, junto com a origem da informação (Contatos do Google, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa representa para você, se é um contato de Trabalho ou Pessoal, e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: os outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- As **Pessoas** e os **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal da pessoa em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou, e a empresa ou o sobrenome da pessoa coincide.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte de baixo da página.

## Resumo

Algumas linhas curtas no início da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com os nomes de todos os envolvidos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha primeiro. Em geral, uma vez por dia; em poucas horas quando algo relacionado à pessoa muda, como um novo prazo ou a retirada de um pedido.

Uma linha vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada linha leva à origem da informação: mensagens do mesmo dia aparecem juntas, com uma única data e a quantidade de mensagens, e podem ser abertas em conjunto.

**Editar** o resumo para deixá-lo do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

A preparação para reuniões usa o resumo, apenas as linhas relacionadas ao contexto daquela tarefa (Trabalho ou Pessoal). Ele fica na sua Machine; sua equipe nunca o vê.

## Linha do tempo

As páginas de pessoas e organizações têm uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e seus resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e movimentações de projetos. Os filtros na parte de cima mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no início, em **Em breve**, da mais próxima para a mais distante; **Mostrar todos os próximos** mostra as demais. Uma reunião mostra quem participou, com cada pessoa listada uma só vez. Reuniões com notas ou transcrição indicam **Notas** ou **Transcrição**; clique para ler.

Suas linhas do tempo são particulares: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Na página, **Equipe**, acima da linha do tempo, adiciona o que os colegas compartilharam, com a indicação de quem enviou cada item; **Meus** mostra apenas os seus itens.

### Responder pela linha do tempo

Clique em uma mensagem para lê-la. **Responder**, na parte de baixo, adiciona uma tarefa para respondê-la, com a mensagem anexada, assim como **Nova tarefa**. A resposta é redigida ali, na conta e no app em que a mensagem chegou, e só é enviada quando você clica em **Enviar** na tarefa. Nas mensagens que você enviou, aparece **Fazer follow-up**.

Quando uma tarefa já tem essa mensagem, **Abrir**, na nota, leva você até ela, sem criar outra tarefa. Reuniões, notificações e mensagens compartilhadas por colegas não têm a opção **Responder**.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo definido na página de cada uma. A opção que você escolher (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, assim como familiares ou amigos para você (sua esposa, seu pai), são classificados como Pessoal, independentemente do endereço de onde escrevem. Sua equipe nunca vê os contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa** no início de Pessoas ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se alguém parecido já estiver no seu Graph, essa pessoa aparece primeiro no formulário para você abrir a página existente. **Adicionar** abre a nova página.

A pessoa que você adiciona fica na lista mesmo que ainda não tenha mensagens. A primeira mensagem recebida é associada a ela.

## Editar alguém

**Editar**, no início da página, permite mudar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e e-mails, o que a pessoa representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para registrar o que você quiser lembrar; as notas são mantidas quando você mescla pessoas. **Salvar** guarda as alterações; **Cancelar** descarta as mudanças.

Suas edições são mantidas mesmo quando os dados da pessoa são consultados novamente, e também após **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, o nome usado nas mensagens da pessoa volta a aparecer.

Para mudar a foto, clique nela: escolha **Enviar uma imagem**, selecione uma foto encontrada para a pessoa ou **Remover foto**. A foto fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se elas são a mesma pessoa, e o início da lista Pessoas mostra quantas possíveis duplicatas há. **Revisar** abre os pares em **Mesma pessoa?**. **Mesclar** combina as duas pessoas, incluindo todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém as pessoas separadas. Sua resposta aparece no par por um instante, depois ele sai da lista. A lista desaparece quando não há mais nada para perguntar.

Alguém com um endereço que apenas se parece com um endereço conhecido, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome, por si só, nunca basta para associar pessoas de domínios diferentes, pois qualquer um pode digitar um nome. Dois endereços de domínios diferentes só são sugeridos quando há outro vínculo, como as mesmas pessoas em comum ou um projeto pequeno. Para associar alguém apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso mais: a mesma empresa, o mesmo telefone ou o mesmo perfil do LinkedIn.

Alguém que usa seu nome, mas tem um endereço que não é seu, nunca é sugerido. Adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome coincide em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando apenas o primeiro nome coincide com o de alguém em uma reunião marcada por um chat, ou quando o endereço pertence a alguém que você já conhecia e só a pessoa no chat diz que é dela, você precisa confirmar. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou o de uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente: aparecem como uma pergunta.

**Mesclar todos** combina todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. **Desfazer**, logo em seguida, separa todos de novo.

Para associar duas pessoas por conta própria, abra uma delas, toque em **⋯**, escolha **Mesma pessoa que…** e selecione a outra. A página da pessoa associada mostra o motivo em **Associada a partir de**, com **Desfazer** para separá-las de novo.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯, escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o cadastro, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas relacionadas à pessoa continuam, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Novos rascunhos nunca são enviados para esse endereço se outro endereço for conhecido. Se esse for o único endereço, a tela de envio avisa você, mas ainda é possível enviar.

Um e-mail conta como devolvido quando o servidor informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O aviso desaparece quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço corporativo têm cargo, foto, LinkedIn e cidade consultados, assim como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para obter uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na Web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a leitura de sites antes da primeira reunião e a pesquisa na Web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre alguém, a página também mostra o texto sobre essa pessoa, quando ela começou no cargo atual e os dois cargos anteriores. As preparações também usam essas informações, mas só usam o texto sobre a pessoa quando ela não tem uma biografia própria.

Suas conexões são enriquecidas com informações que já foram consultadas: cargo, telefone e fuso horário do Slack; biografia e local do X; título e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e foto de um contato do Salesflare, se o próprio Salesflare tiver uma. Passe o cursor sobre a linha abaixo do nome para ver de onde veio a informação.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são adicionadas pela sincronização do WhatsApp e pela conexão com seus chats do Telegram: até 50 por dia de cada serviço, apenas para pessoas que já estão no seu Graph. Nada é enviado para essas pessoas. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tem foto quando você salva a importação ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena de uma foto de trabalho acompanha o registro compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, além das fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre seus e nunca são associados a alguém no seu Graph. Se você pesquisar por si mesmo ou adicionar uma pessoa usando um dos seus endereços, **Sobre você** será aberto, e uma importação ignorará seu próprio registro.

Sobre você mostra seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar suas informações de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, com apenas as palavras que indicam a função, como um cargo. Não basta alguém dizer que é seu contador ou cliente: é preciso haver informações do seu lado também, como suas próprias mensagens ou reuniões com essa pessoa. Não é preciso esperar sua confirmação. Algo está errado? **Editar** na página da pessoa corrige a informação, ou você pode usar **⋯** na linha em **Mudanças recentes**. A Machine aprende com suas edições.

## O que ela sabe sobre alguém

Os fatos sobre a pessoa ficam na página dela, em **Conhecido sobre**; Aprendizado guarda os fatos gerais. **Adicionar** salva mais um fato com as suas palavras. Cada fato tem um menu:

- **Editar** permite alterá-lo ali mesmo.
- **Não é sobre** a pessoa transforma o fato em uma informação geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu sobre ela: uma função, onde a pessoa trabalha, a relação entre duas pessoas, um fato ou a movimentação de um projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para devolver um projeto ao lugar anterior. São exibidas três linhas; **Mostrar mais** mostra as demais.

Uma pessoa atualizada hoje pela sua Machine tem um ponto pequeno na lista Pessoas, e **4 pessoas atualizadas hoje** no início da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, inicia uma tarefa sobre ela.
