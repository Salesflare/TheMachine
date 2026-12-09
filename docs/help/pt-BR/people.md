---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato, começando pelas mais próximas: perfil, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1844115a2493243c
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, a partir das suas mensagens e reuniões. Newsletters, recibos e outros e-mails não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: confira [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, nome de uma loja) fica associada à organização, não a uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

A página começa com a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem com a data. Passe o cursor sobre ela para ver a data exata. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, junto com a fonte da informação (Google contacts, Google Calendar, Facebook, suas notas ou você): confira [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal, e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: os outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo** dela.

Os endereços e chats de uma pessoa são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho copiado para o endereço pessoal dela. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou nessa conversa e o sobrenome ou a empresa da pessoa corresponde.

Se a página mostrar **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte inferior da página.

## Resumo

Algumas linhas curtas no início da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todas as pessoas envolvidas. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Em geral, uma vez por dia. Quando algo muda, como um novo prazo ou um pedido retirado, o resumo é atualizado em algumas horas.

Linhas vagas ficam de fora. Se não houver nada específico para dizer, não há resumo. Cada linha leva à fonte. Mensagens do mesmo dia aparecem agrupadas em uma data, com a quantidade de mensagens, e abrem juntas.

**Editar** o resumo para deixá-lo do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve a escrita para ela.

Os preparativos para reuniões usam esse resumo, apenas as linhas relacionadas ao contexto daquela tarefa (Trabalho ou Pessoal). Ele fica na sua Machine. Sua equipe nunca tem acesso a ele.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e movimentações de projetos. Os filtros na parte de cima mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no início, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** exibe as outras reuniões. Cada reunião mostra quem participou, com cada pessoa listada uma vez. Reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas. O Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Na página de alguém, **Equipe**, acima da linha do tempo, mostra o que as outras pessoas da equipe compartilharam, com o nome de quem compartilhou cada item. **Meus** mostra apenas o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que você pode responder abre como conversa, pela linha do tempo, pela busca ou pela caixa de entrada, com o campo de texto na parte inferior. A resposta vai para a mesma conversa no LinkedIn, WhatsApp, Slack e outros apps. Um e-mail que você pode responder abre como uma conversa, com **Responder**, **Responder a todos** e **Encaminhar** abaixo da mensagem mais recente. A resposta vai para essa conversa, com os campos **Para** e **Assunto** preenchidos.

Uma conversa longa de e-mail abre com a mensagem mais recente no início e mostra a primeira e a última mensagem. Clique em **mensagens anteriores**, entre elas, para ver o restante.

Clique na foto ou no nome em um chat para abrir a pessoa no Graph. Clique na linha abaixo do nome ou no assunto de um e-mail para ver **Informações da conversa**: pessoas, organizações, projetos e tarefas relacionados. Cada item abre sua própria página. Volte para retornar à conversa. O nome de quem enviou um e-mail também abre a página dessa pessoa. Pessoas que o Graph ainda não conhece aparecem sem link.

Na caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abrir a conversa da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas.

Um chat tem a aparência de um app de mensagens. Na parte de cima estão a foto ou as iniciais da pessoa, o ícone do app, o nome dela e o app. A conversa ocupa a tela, com a mensagem mais recente na parte inferior. Role para cima para ver as mensagens anteriores. Digite no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar. Use Shift+Enter para pular uma linha. No celular, Enter pula uma linha e o teclado só abre quando você toca no campo.

No celular, a mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão de voltar do celular para retornar à lista onde você estava.

Uma resposta por e-mail tem a aparência de um app de e-mail. O assunto aparece na parte de cima e a conversa vem primeiro para você ler. Toque em **Responder**, **Responder a todos** ou **Encaminhar**, abaixo da conversa, para escrever. Use a seta ao lado de **Para** para adicionar Cc e Cco. Remova alguém tocando no × ao lado do nome ou digite um endereço para adicionar alguém. Sua assinatura aparece abaixo do texto e o e-mail respondido é citado em seguida, como nos apps de e-mail. Pressione **•••** para ver a mensagem citada.

Para enviar um arquivo, pressione o clipe de papel: dentro do campo do WhatsApp ou na barra de ferramentas do e-mail. No celular, a câmera ao lado tira uma foto. Cada arquivo aparece acima do campo, com um × para removê-lo. No WhatsApp, você pode enviar um arquivo por mensagem, e o texto que você digitar aparece abaixo dele. Em um e-mail, você pode anexar até cinco arquivos.

Pressione **Encaminhar** abaixo da conversa de e-mail para enviar a outra pessoa. A mensagem será enviada como um novo e-mail, fora da conversa, com o e-mail e os anexos abaixo do seu texto. Remova um anexo usando o × ao lado dele.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮** no canto superior direito tem as opções **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não pode ser respondida também tem a opção **Abrir no**.

Se você fechar a janela sem enviar, o texto será salvo para a próxima vez. Ele aparece em Atividade, como qualquer mensagem que você envia. Se não puder ser enviado, ficará em uma tarefa para você enviar depois.

**Responder** só aparece quando The Machine pode enviar uma resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam pessoas de acordo com o Tipo definido na página delas. A opção que você escolheu (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, além das pessoas que são da sua família ou suas amigas (como esposa ou pai), ficam em Pessoal, independentemente do endereço de onde escrevem. Sua equipe nunca vê contatos pessoais.

## Adicionar alguém

Use **Nova pessoa** na parte superior de Pessoas ou **+** na barra superior do celular. Informe o nome e, se souber, o e-mail e a organização. Se já houver alguém parecido no seu Graph, essa pessoa aparece primeiro no formulário para que você possa abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adiciona continua no Graph mesmo sem mensagens. A primeira mensagem associa as informações a ela.

## Editar alguém

**Editar**, na parte superior da página, permite alterar nome, cargo, organização, localização, LinkedIn, telefones e e-mails, o que a pessoa representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você guardar informações. As notas continuam lá mesmo depois de mesclar pessoas. **Salvar** guarda as alterações. **Cancelar** descarta as alterações.

Suas alterações são mantidas mesmo quando os dados da pessoa são consultados novamente, e também ao usar **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, o nome usado nas mensagens da pessoa volta a aparecer.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma foto encontrada para essa pessoa ou use **Remover foto**. A foto fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página delas pergunta se são a mesma pessoa, e o início da página Pessoas mostra quantas possíveis duplicatas existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** combina os perfis e mantém todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados. Sua resposta aparece no par por um instante, e depois ele sai da lista. A lista desaparece quando não há mais nada para perguntar.

Um endereço que só parece com um que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerido como sendo da mesma pessoa. Só você pode atribuir uma função a esse contato.

Um nome sozinho nunca basta para associar pessoas de domínios diferentes, pois qualquer pessoa pode usar o mesmo nome. Dois endereços em domínios diferentes só são sugeridos quando há outra ligação entre eles, como as mesmas pessoas ou um projeto pequeno. Para associar apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso que a empresa, o número de telefone ou o perfil do LinkedIn também seja o mesmo.

Uma pessoa que usa seu nome, mas tem um endereço que não é seu, nunca é sugerida como sendo você. Em vez disso, adicione seus outros endereços em **Configurações**, em [Seus endereços](settings.md#your-addresses).

Quando o único dado em comum é o primeiro nome, mas os domínios são diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando só o primeiro nome corresponde ao de uma pessoa em uma reunião marcada pelo chat, ou quando o endereço pertence a alguém que você já conhecia e só a pessoa no chat diz que é dela, o sistema pergunta se são a mesma pessoa. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e alguém com quem você conversa pessoalmente, mas que só tem um nome em comum, não são associados automaticamente. Eles aparecem como uma pergunta.

**Mesclar todos** combina todos os pares da lista de uma vez, exceto aqueles que você marcou como **Não é a mesma**. Se você usar **Desfazer** logo em seguida, todos serão separados novamente.

Para associar duas pessoas por conta própria, abra uma delas, toque em **⋯**, escolha **Mesma pessoa que…** e selecione a outra. A página da pessoa associada mostra os motivos em **Associado a partir de**, com **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, toque em **Excluir**. Isso remove a pessoa e tudo o que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas que envolvem essa pessoa continuam, mas sem o nome dela. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou o endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Novos rascunhos nunca são enviados para esse endereço quando outro é conhecido. Se for o único endereço, a janela de envio avisa você, mas ainda permite enviar.

O e-mail conta como devolvido quando o servidor informa que o endereço não existe ou depois de três falhas temporárias ao longo de uma semana. A indicação desaparece quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado para ele chega ao destino.

## Cargo e foto

Pessoas com um endereço corporativo têm o cargo, a foto, o LinkedIn e a cidade consultados, como nos [dados de organizações](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para encontrar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na Web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a leitura de sites antes da primeira reunião e a busca na Web (confira [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre alguém, a página também mostra o texto de apresentação, desde quando a pessoa está no cargo atual e os dois cargos anteriores. Os preparativos também usam essas informações, mas só incluem o texto de apresentação quando a pessoa não tem uma biografia própria.

Suas conexões ficam mais completas com as informações que já estão disponíveis: cargo, telefone e fuso horário do Slack; biografia e localização do X; título profissional e foto do LinkedIn; cargos do Google contacts e do Salesflare; e foto de um contato do Salesflare, quando o próprio Salesflare a mantém. Passe o cursor sobre a linha abaixo do nome para ver de onde vieram as informações.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são adicionadas pela sincronização do WhatsApp e pela conexão com os chats do Telegram: até 50 por dia em cada app, apenas para pessoas que já estão no seu Graph. Nada é enviado para elas. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que não tem foto quando você salva a informação ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma pequena cópia da foto de trabalho é incluída no registro compartilhado da pessoa. Fotos do Google contacts, WhatsApp, Telegram ou Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus endereços e números, incluindo aliases, são sempre seus e nunca pertencem a alguém no seu Graph. Se você pesquisar por si mesmo ou adicionar alguém usando um dos seus endereços, **Sobre você** será aberto. Uma importação também ignora sua própria linha.

Sobre você lista seus endereços e mostra de onde vieram. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Confira [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções identificadas pela sua Machine nas mensagens aparecem na página da pessoa, em **Para você**, com apenas as palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta. Também são necessárias informações do seu lado, como suas próprias mensagens ou reuniões com essa pessoa. Você não precisa confirmar nada. Se algo estiver errado, use **Editar** na página da pessoa ou **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas alterações.

## O que ela sabe sobre alguém

As informações sobre uma pessoa ficam na página dela, em **Informações conhecidas**. O aprendizado mantém as informações gerais. **Adicionar** inclui mais uma informação com as suas palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre** essa pessoa transforma a informação em geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a fonte. Toque na fonte para ler a mensagem.

Se algo estiver errado, use **⋯** na linha para corrigir: **Editar**, **Remover**, **Não é sobre** essa pessoa ou **Desfazer** para devolver um projeto ao lugar anterior. Três linhas são exibidas. **Mostrar mais** mostra o restante.

A lista Pessoas mostra um pequeno ponto ao lado de quem sua Machine atualizou hoje, e **4 pessoas atualizadas hoje** no início da lista identifica essas pessoas. Confira [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
