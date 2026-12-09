---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: página, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 8e72a089933355cf
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails enviados em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) é associada à organização, não a uma pessoa, mesmo depois que você escreve para ela.

## Página de uma pessoa

A página começa com a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias"; contatos mais antigos aparecem com a data. Passe o cursor sobre a data para ver o dia exato. Logo abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, com a indicação de onde veio (Contatos do Google, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre o perfil da pessoa no Slack ou a conversa mais recente de vocês por lá.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de uma pessoa são associados automaticamente quando fica claro que pertencem à mesma pessoa, por exemplo, quando um e-mail de trabalho está em cópia junto com o endereço pessoal dela. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou e o nome da empresa ou o sobrenome corresponde.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte de baixo da página.

## Resumo

Algumas frases curtas no topo da página de uma pessoa: o que foi decidido, perguntado, planejado ou prometido, com o nome de todos os envolvidos. The Machine reescreve o resumo quando há novidades, só para pessoas com quem você realmente mantém contato, e verifica cada frase antes. Normalmente, isso acontece uma vez por dia. Se algo relacionado à pessoa mudar, como um novo prazo ou a retirada de um pedido, o resumo é atualizado em algumas horas.

Frases vagas ficam de fora. Se não houver nada específico para dizer, não há resumo. Cada frase tem um link para a fonte: mensagens do mesmo dia ficam juntas sob uma data, com a quantidade de mensagens, e podem ser abertas em conjunto.

Use **Editar** para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** faz o resumo voltar a ser escrito por ela.

As preparações para reuniões usam o resumo, mas só as frases relacionadas à categoria daquela tarefa (Trabalho ou Pessoal). O resumo fica na sua Machine; sua equipe não tem acesso a ele.

## Linha do tempo

As páginas de pessoas e organizações têm uma linha do tempo, em ordem da mais recente para a mais antiga, com e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e movimentações de projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** mostra as demais. Uma reunião mostra quem participou, cada pessoa uma só vez. Reuniões com notas ou transcrição têm a indicação **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Na página de alguém, **Equipe**, acima da linha do tempo, mostra o que colegas compartilharam. Cada item indica quem o compartilhou. **Meus** mostra apenas os seus itens.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que aceita respostas abre como o próprio chat, seja pela linha do tempo, pela busca ou pela caixa de entrada, com o campo de texto embaixo. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços. Um e-mail que aceita respostas abre na conversa, com **Responder**, **Responder a todos** e **Encaminhar** abaixo da mensagem mais recente. A resposta vai para a mesma conversa, com os campos **Para** e **Assunto** preenchidos.

Conversas longas por e-mail abrem com a mensagem mais recente no topo e mostram a primeira e a última mensagem. Clique em **mensagens anteriores**, entre elas, para ver o restante.

Toque em qualquer parte do topo de um chat ou e-mail, como no WhatsApp, para abrir **Informações da conversa**. Primeiro aparecem as tarefas da conversa, seguidas das pessoas, organizações e projetos. Cada item abre sua própria página. Volte para retornar à conversa. O nome de quem enviou um e-mail também abre a página da pessoa. Pessoas que o Graph ainda não reconhece aparecem sem link.

Em grupos, canais ou e-mails enviados para várias pessoas, o topo mostra o grupo, não a foto de um dos participantes. As informações do grupo mostram todas as pessoas que já escreveram nele. Cada mensagem mostra a foto de quem a enviou ou as iniciais dessa pessoa.

Na caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abrir a conversa da mesma forma. Em telas largas, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas.

Um chat aparece como em um app de mensagens. No topo ficam a foto ou as iniciais da pessoa com o ícone do app, o nome dela e, logo abaixo, o app. A conversa ocupa a tela, com as mensagens mais recentes embaixo. Role para cima para ver as mais antigas. Digite no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha, e o teclado só aparece quando você toca no campo.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão de voltar do celular para retornar à lista, no mesmo lugar em que você estava.

Uma resposta por e-mail aparece como em um app de e-mail. O assunto fica no topo e a conversa aparece primeiro, para você ler. Pressione **Responder**, **Responder a todos** ou **Encaminhar**, logo abaixo, para escrever. Use a seta ao lado de **Para** para adicionar Cc e Cco. Remova alguém tocando no × ao lado do nome ou digite um endereço para adicionar a pessoa. Sua assinatura aparece abaixo do texto, e o e-mail respondido fica citado embaixo, como nos apps de e-mail. Pressione **•••** para ver a citação.

Para enviar um arquivo, pressione o clipe: no campo do WhatsApp ou na barra de ferramentas do e-mail. No celular, a câmera ao lado tira uma foto; em um chat, ela sai da tela enquanto você digita. Os arquivos podem ser enviados pelo WhatsApp e por e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo. No WhatsApp, só é possível enviar um arquivo por mensagem, e o texto que você digitar fica abaixo dele. No e-mail, você pode anexar até cinco arquivos.

Pressione **Encaminhar**, abaixo da conversa de e-mail, para enviar a outra pessoa. O e-mail vai como uma nova mensagem, não na conversa original, com o e-mail e os anexos abaixo do seu texto. Remova um anexo usando o × ao lado dele.

Pressione o brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮**, no canto superior direito, tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Mensagens que não aceitam resposta também têm **Informações da conversa** e **Abrir no** nesse menu.

Se você fechar a janela sem enviar, seu texto ficará salvo para a próxima vez. Ele aparece em Atividade como qualquer mensagem enviada. Se não for possível enviar, ele fica em uma tarefa para você enviar por lá.

**Responder** só aparece quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** mostram as pessoas de acordo com o tipo indicado na página de cada uma. O que você escolher (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, assim como familiares ou amigos para você (como esposa ou pai), ficam em Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca tem acesso aos seus contatos pessoais.

## Adicionar alguém

Use **Nova pessoa**, no topo de Pessoas, ou **+** na barra superior do celular. Informe o nome e, se souber, o e-mail e a organização. Se já houver alguém parecido no seu Graph, essa pessoa aparece primeiro no formulário, para você abrir o perfil existente em vez de criar outro. **Adicionar** abre a nova página.

A pessoa que você adicionar continuará na lista mesmo que ainda não tenha mensagens. A primeira mensagem vai associá-la às conversas.

## Editar alguém

**Editar**, no topo da página, permite mudar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e os e-mails da pessoa, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você guardar o que quiser lembrar. As notas são mantidas quando você mescla pessoas. **Salvar** guarda as alterações; **Cancelar** deixa tudo como estava.

Suas alterações são mantidas mesmo quando os dados da pessoa são consultados novamente e após usar **Mesclar** ou **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor encontrado na consulta. Se apagar o nome, o nome usado nas mensagens da pessoa será restaurado.

Para mudar a foto, clique nela e escolha **Enviar uma imagem**, uma foto encontrada para a pessoa ou **Remover foto**. A foto fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página delas pergunta se são a mesma pessoa, e o topo da lista Pessoas mostra quantas possíveis duplicatas existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** junta os perfis e mantém todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados permanentemente. Sua escolha aparece por um momento no par, que depois sai da lista. A lista desaparece quando não há mais pares para revisar.

Alguém com um endereço que só parece com o de uma pessoa conhecida, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca é suficiente para associar pessoas de domínios diferentes, já que qualquer um pode digitar o mesmo nome. Dois endereços de domínios diferentes só são sugeridos quando há outra ligação, como pessoas em comum ou um projeto pequeno. Para nomes que compartilham apenas o primeiro nome ("Sam" e "Sam Lee"), é preciso mais: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que usa seu nome em um endereço que não é seu nunca é sugerido como a mesma pessoa. Em vez disso, adicione seus outros endereços em Configurações, em [Seus endereços](settings.md#your-addresses).

Quando o único dado em comum é o primeiro nome, como "Sam" e "Sam Lee", e os domínios são diferentes, as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Se o único dado em comum for o primeiro nome e uma reunião tiver sido criada a partir de um chat, ou se o endereço pertencer a alguém que você já conhecia e só a pessoa no chat disser que é dela, The Machine pergunta se é a mesma pessoa. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou o de uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente: eles aparecem como uma pergunta.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. **Desfazer** logo em seguida separa todos de novo.

Para juntar duas pessoas, abra uma delas e selecione **⋯**, **Mesma pessoa que…** e escolha a outra. A página da pessoa mesclada mostra o motivo em **Mesclada de**, com a opção **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯, escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens que só vocês trocaram e as notas sobre ela.

As tarefas relacionadas a essa pessoa continuam, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação nem por uma tarefa de aniversários do Facebook com o nome ou o endereço dela. Essa ação não pode ser desfeita.

## E-mail devolvido

Quando um e-mail para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Rascunhos novos nunca são enviados para esse endereço se outro endereço for conhecido. Se for o único endereço, a tela de envio avisa, mas você ainda pode enviar.

Um e-mail é considerado devolvido quando o servidor de e-mail informa que o endereço não existe ou após três falhas temporárias ao longo de uma semana. A indicação é removida quando a pessoa escreve novamente usando esse endereço ou quando um e-mail é enviado para ele com sucesso.

## Cargo e foto

Pessoas com um endereço da empresa têm o cargo, a foto, o LinkedIn e a cidade consultados, como em [Dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também interrompe a [busca na web antes de uma primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também interrompe a leitura do site antes de uma primeira reunião e a busca na web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações, a página da pessoa também mostra a descrição, desde quando ela ocupa o cargo atual e os dois cargos anteriores. As preparações também usam essas informações. A descrição só é usada quando a pessoa não tem uma biografia própria.

Suas conexões ficam mais completas com informações que já são lidas: cargo, telefone e fuso horário do Slack; biografia e cidade do X; título profissional e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e foto de um contato do Salesflare, se ele tiver uma foto própria. Passe o cursor sobre a linha abaixo do nome da pessoa para ver de onde veio a informação.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são adicionadas pela sincronização do WhatsApp e pela conexão com seus chats do Telegram: até 50 por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Nenhuma informação é enviada a elas. Uma importação de aniversários do Facebook adiciona a foto do perfil de quem não tem uma, quando você salva a importação ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto profissional é compartilhada junto com o registro da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, assim como fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre seus e nunca pertencem a alguém no seu Graph. Se você pesquisar por si ou adicionar uma pessoa usando um dos seus endereços, **Sobre você** será aberto. Uma importação também ignora sua própria linha.

Sobre você mostra seus endereços e de onde veio cada um. Para alterá-los, acesse **Configurações**, na seção Conta. Para enviar suas informações de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, junto apenas das palavras que mostram a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta: também é preciso que isso apareça do seu lado, por exemplo, nas suas mensagens ou reuniões com essa pessoa. Nada fica aguardando sua confirmação. Se algo estiver errado, use **Editar** na página da pessoa ou **⋯** na linha correspondente em **Mudanças recentes**. The Machine aprende com suas alterações.

## O que se sabe sobre alguém

Os fatos sobre uma pessoa aparecem na página dela, em **Informações conhecidas**. **Aprendizado** reúne os fatos gerais. Use **Adicionar** para incluir outro fato com suas próprias palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre** a pessoa transforma o fato em um fato geral novamente, em **Aprendizado**, na aba **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, mostra o que sua Machine mudou ou aprendeu sobre ela: uma função, onde alguém trabalha, como duas pessoas se relacionam, um fato ou uma mudança de projeto. Cada linha mostra a data e a fonte. Toque na fonte para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para restaurar o projeto ao estado anterior. Três linhas são exibidas. **Mostrar mais** mostra o restante.

Uma pessoa atualizada pela sua Machine hoje aparece com um ponto pequeno na lista Pessoas, e **4 pessoas atualizadas hoje** no topo da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
