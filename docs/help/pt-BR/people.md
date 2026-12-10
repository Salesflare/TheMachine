---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: páginas, resumos e linhas do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 73bc8ee4eb32d589
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, a partir das suas mensagens e reuniões. Newsletters, recibos e outros e-mails em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) conta para a organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

A página começa com a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias"; contatos mais antigos aparecem como uma data. Passe o cursor sobre ela para ver a data exata. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, com a indicação de onde veio (Google Contacts, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: os outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês por lá.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e conversas de alguém são associados automaticamente quando fica claro que se trata da mesma pessoa, como um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou e o sobrenome ou a empresa dessa pessoa corresponde.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, toque em **Algo errado?** na parte inferior da página.

## Resumo

Algumas linhas curtas no topo da página de uma pessoa, com o que foi decidido, pedido, planejado ou prometido, e os nomes de todos os envolvidos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Geralmente, uma vez por dia. Quando algo relacionado à pessoa muda, como um novo prazo ou um pedido retirado, o resumo é atualizado em algumas horas.

Uma linha vaga fica de fora. Se não houver nada específico para dizer, não haverá resumo. Cada linha tem um link para a origem: mensagens do mesmo dia aparecem agrupadas em uma data com a quantidade de mensagens e são abertas juntas.

**Editar** permite escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

A preparação para reuniões usa esse resumo, mas apenas as linhas relacionadas ao tipo da tarefa, Trabalho ou Pessoal. Ele fica na sua Machine; sua equipe nunca tem acesso.

## Linha do tempo

Toda página de pessoa e organização tem uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros na parte de cima mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, da mais próxima para a mais distante. **Mostrar todos os próximos** exibe as demais. A reunião mostra quem participou, cada pessoa uma única vez. Se houver notas ou uma transcrição, aparece **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que as regras de compartilhamento permitem. Em uma página, **Equipe**, acima da linha do tempo, adiciona o que os colegas compartilharam, com a indicação de quem compartilhou cada item. **Meus** mostra apenas os seus itens.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que aceita resposta abre como conversa, pela linha do tempo, pela Busca ou pela Caixa de entrada, com o campo de texto na parte inferior. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros apps. Um e-mail que aceita resposta abre na conversa, com **Responder**, **Responder a todos** e **Encaminhar** abaixo da mensagem mais recente. A resposta vai para a mesma conversa, com os campos **Para** e **Assunto** preenchidos.

Uma conversa longa por e-mail abre com a mensagem mais recente no topo e mostra a primeira e a última mensagem. Clique em **mensagens anteriores**, entre elas, para ver o restante.

Toque na parte superior de um chat ou e-mail, como no WhatsApp, para abrir **Informações da conversa**: com quem você está falando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo aparecem as tarefas (toque em **Mostrar concluídas** para ver as que já foram feitas), as fotos, os arquivos e os links compartilhados nas mensagens, as pessoas e todas as organizações associadas a elas no Graph, com os respectivos domínios.

Cada pessoa abre a própria página. Voltar leva às Informações da conversa, no ponto em que você parou, e depois à conversa. O nome de alguém em uma conversa por e-mail também abre a página dessa pessoa. Pessoas que o Graph ainda não conhece aparecem sem link.

Em grupos, canais e e-mails enviados para várias pessoas, o topo mostra o grupo, não a foto de um dos participantes. Um grupo do Telegram mostra a própria foto. As informações listam todas as pessoas que escreveram no grupo, da mais recente para a mais antiga, seguidas pelos demais integrantes do WhatsApp, Telegram ou Slack, em ordem alfabética. Cada mensagem mostra a foto de quem enviou ou as iniciais da pessoa.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abrir a conversa da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas.

Um chat tem a aparência de um app de mensagens. No topo ficam a foto ou as iniciais da pessoa, o ícone do app, o nome dela e o nome do app logo abaixo. A conversa ocupa a tela, com a mensagem mais recente na parte inferior. Role para cima para ver as mensagens anteriores. Digite no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para começar uma nova linha. No celular, Enter começa uma nova linha, e o teclado só aparece quando você toca no campo.

No celular, cada mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista no ponto em que você parou.

Uma resposta por e-mail tem a aparência de um app de e-mail. O assunto fica no topo e a conversa aparece primeiro, para você poder ler. Pressione **Responder**, **Responder a todos** ou **Encaminhar**, abaixo da conversa, para escrever. Use a seta ao lado de **Para** para adicionar Cc e Cco. Remova alguém pelo × ao lado do nome ou digite um endereço para adicionar outra pessoa. Sua assinatura aparece abaixo do texto, e o e-mail respondido fica citado logo depois, como nos apps de e-mail. Pressione **•••** para ver a citação.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou na barra de ferramentas do e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai de cena enquanto você digita. Os arquivos podem ser enviados pelo WhatsApp e por e-mail; os outros chats enviam apenas texto. Cada arquivo aparece acima do campo, com um × para removê-lo. No WhatsApp, só é possível enviar um arquivo por mensagem, e o texto que você digitar vai abaixo dele. No e-mail, é possível anexar até cinco arquivos.

Pressione **Encaminhar** abaixo da conversa por e-mail para enviar a mensagem a outra pessoa. Ela vai como um novo e-mail, não como parte da conversa, com o e-mail original e os anexos abaixo do seu texto. Remova um anexo pelo × ao lado dele.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮** no canto superior direito tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita resposta também tem **Informações da conversa** e **Abrir no** nesse menu.

Se você fechar a janela sem enviar, seu texto fica salvo para a próxima vez. Ele aparece em Atividade, como qualquer mensagem que você envia. Se não for possível enviar, ele fica em uma tarefa para você enviar por lá.

**Responder** só aparece quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o tipo indicado na página delas. A opção que você escolher (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, além de familiares e amigos para você (como esposa ou pai), são considerados Pessoais, independentemente do endereço usado para escrever. Sua equipe nunca tem acesso aos contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo da seção Pessoas ou **+** na barra superior do celular. Informe um nome e, se souber, um e-mail e uma organização. Se já houver alguém parecido no seu Graph, essa pessoa aparece primeiro no formulário para você poder abrir a página existente. **Adicionar** abre a nova página.

A pessoa que você adiciona continua na lista mesmo sem mensagens. A primeira mensagem recebida é associada a ela.

## Editar alguém

**Editar**, no topo da página da pessoa, permite alterar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e os e-mails, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para anotar o que você quiser lembrar. As notas são mantidas ao mesclar pessoas. **Salvar** guarda as alterações; **Cancelar** mantém tudo como estava.

Suas alterações são mantidas quando os dados da pessoa são consultados novamente, e também ao usar **Mesclar** e **Desfazer**. Esvazie um campo para voltar a usar o valor consultado. Se apagar o nome, o nome usado nas mensagens da pessoa volta a aparecer.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma foto encontrada para essa pessoa ou **Remover foto**. A foto fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se elas são a mesma pessoa, e o topo da seção Pessoas mostra quantos possíveis duplicados existem. **Revisar** abre as páginas em **Mesma pessoa?**. **Mesclar** une as duas, com todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém as pessoas separadas permanentemente. Sua resposta aparece no par por um instante, e depois ele sai da lista. A lista desaparece quando não há mais nada para perguntar.

Alguém com um endereço que apenas parece com o de uma pessoa conhecida, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca basta para associar pessoas de dois domínios, já que qualquer um pode digitar o mesmo nome. Dois endereços em domínios diferentes só são sugeridos quando há outro vínculo, como as mesmas pessoas ou um projeto pequeno. Para associar nomes que só compartilham o primeiro nome ("Sam" e "Sam Lee"), é preciso que também correspondam à empresa, ao telefone ou ao perfil do LinkedIn.

Alguém que use seu nome em um endereço que não é seu nunca é sugerido como você. Adicione seus outros endereços em **Configurações**, em [Seus endereços](settings.md#your-addresses).

Quando só o primeiro nome corresponde em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando só o primeiro nome corresponde a uma reunião marcada por um chat, ou quando o endereço pertence a alguém que você já conhecia e apenas a pessoa no chat diz que é dela, The Machine pergunta antes. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e alguém com quem você conversa pessoalmente, mas que só tem um nome em comum, não são associados automaticamente. Eles aparecem como uma possível associação.

**Mesclar todos** une todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. Use **Desfazer** logo depois para separar todos novamente.

Para associar duas pessoas por conta própria, abra a página de uma delas e depois escolha **⋯**, **Mesma pessoa que…** e selecione a outra. A página da pessoa associada lista os motivos em **Associada a partir de**, com **Desfazer** para separá-las novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, selecione **Excluir**. A pessoa e tudo que sua Machine sabe sobre ela serão removidos: o cadastro, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas relacionadas a essa pessoa continuam, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação nem por uma tarefa de aniversário do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço dessa pessoa fica em primeiro lugar. Se houver outro endereço conhecido, novos rascunhos nunca serão enviados para o endereço devolvido. Se for o único endereço, uma mensagem de aviso aparecerá na tela de envio, mas você ainda poderá enviar.

Um e-mail é considerado devolvido quando o servidor de e-mail informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve novamente usando esse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço de e-mail corporativo têm cargo, foto, perfil do LinkedIn e cidade consultados da mesma forma que os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na web antes de uma primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes de uma primeira reunião e a busca na web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre alguém, a página também mostra o texto de apresentação, desde quando a pessoa está no cargo atual e os dois cargos anteriores. As preparações também usam essas informações, mas só mostram o texto de apresentação quando a pessoa não tem uma biografia própria.

Suas conexões ganham mais informações com o que já foi consultado: cargo, telefone e fuso horário do Slack; biografia e localização do X; título e foto do LinkedIn; cargos do Google Contacts e do Salesflare; e a foto de um contato do Salesflare, quando o próprio Salesflare tiver uma. Passe o cursor sobre a linha abaixo do nome para ver a origem da informação.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são adicionadas pela sincronização do WhatsApp e pela conexão com seus chats do Telegram: até 50 por dia em cada app, apenas para pessoas que já estão no seu Graph. Nada é enviado a elas. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que não tenha foto quando você salva a importação ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho é incluída no registro compartilhado da pessoa. Fotos do Google Contacts, WhatsApp, Telegram ou Facebook, além das fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, inclusive seus aliases, são sempre associados a você, nunca a alguém no seu Graph. Se você buscar por si mesmo ou adicionar alguém com um dos seus endereços, **Sobre você** será aberto, e a importação ignorará seu próprio registro.

A seção Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, junto apenas das palavras que indicam a função, como um cargo. Alguém dizer que é seu contador ou cliente não basta: também é preciso haver algo do seu lado, como mensagens ou reuniões suas com essa pessoa. Você não precisa confirmar nada. Algo está errado? **Editar** na página da pessoa corrige a informação. Você também pode usar **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas alterações.

## O que ela sabe sobre alguém

Os fatos sobre uma pessoa ficam na página dela, em **Sobre a pessoa**. A seção Aprendizado mantém os fatos gerais. Use **Adicionar** para incluir outro fato com suas próprias palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre essa pessoa** transforma o fato em uma informação geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu sobre ela: uma função, o local de trabalho de alguém, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma linha estiver errada, use **⋯** para corrigir ali mesmo: **Editar**, **Remover**, **Não é sobre essa pessoa** ou **Desfazer** para devolver um projeto ao local anterior. São exibidas três linhas; **Mostrar mais** exibe as demais.

Uma pessoa atualizada pela sua Machine hoje aparece com um pequeno ponto na lista de Pessoas, e **4 pessoas atualizadas hoje** no topo da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
