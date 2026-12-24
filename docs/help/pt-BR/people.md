---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: perfil, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: ff089df6609de7a5
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails enviados em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros. Consulte [O Graph](graph.md).

Pesquise um nome ou descreva quem você está procurando, como *advogados em Londres*. Consulte [Pesquisa](graph.md#search).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) é associada à organização, não a uma pessoa, mesmo depois que você escreve para ela.

Alguém aparece na lista quando o nome é identificado. Um chat cujo remetente ainda não tem nome fica na Caixa de entrada e entra em Pessoas quando o nome aparece. O nome de um serviço (LinkedIn, Slack) nunca é usado como nome da pessoa.

## Perfil de alguém

O link na parte de cima leva de volta ao lugar de onde você abriu o perfil: **Caixa de entrada**, **Tarefas** ou **Calendário**, ou **Pessoas** se você veio da lista Pessoas. O funcionamento é igual no computador e no celular.

O perfil começa com a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem como uma data. Passe o cursor sobre ela para ver a data exata. Abaixo ficam:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, com a origem (Google Contacts, Google Calendar, Facebook, suas notas ou você). Consulte [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Network** (em **Com você**): se nenhuma Machine for encontrada, **Convidar para a The Machine** permite criar um convite. No celular, o botão de convite fica abaixo do status.
- **Documentos**: arquivos e links que vocês enviaram um ao outro, além de documentos e notas da pessoa ou sobre ela, dos mais recentes aos mais antigos. Consulte [Documentos](docs.md#on-people-and-projects).
- **Também em**: outros lugares onde vocês conversam. **Slack** abre o perfil no Slack ou a conversa mais recente de vocês por lá.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal da pessoa em cópia. Isso também acontece quando alguém com quem você conversa marca uma chamada pelo link que você enviou, e a empresa ou o sobrenome dessa pessoa corresponde.

Se aparecer a mensagem **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se ela continuar aparecendo, abra **Ajuda** e depois **Relatar um bug**.

## Resumo

Algumas frases curtas no início do perfil: o que foi decidido, pedido, planejado ou prometido, com os nomes de todas as pessoas envolvidas. A The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e confere cada frase antes. Isso costuma acontecer uma vez por dia, ou em algumas horas quando algo muda, como um novo prazo ou um pedido retirado.

Uma frase vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada frase leva à sua origem: mensagens do mesmo dia compartilham uma data com a quantidade de mensagens e podem ser abertas juntas.

Use **Editar** para escrever do seu jeito. Quando há novidades, a The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

Os preparativos para reuniões usam esse resumo, mas só as frases do lado correspondente à tarefa, Trabalho ou Pessoal. Ele fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

O perfil de cada pessoa e organização tem uma linha do tempo, da atividade mais recente à mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros na parte de cima mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no alto, em **Em breve**, da mais próxima à mais distante. **Mostrar todos os próximos** exibe as demais. A reunião mostra quem participou, com cada pessoa listada uma vez. Uma reunião com notas ou transcrição mostra **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que as regras de compartilhamento permitem. No perfil, **Equipe**, acima da linha do tempo, adiciona o que colegas compartilharam, com a origem indicada em cada item. **Meus** mostra apenas o que é seu.

### Responder pela linha do tempo

Clique em uma mensagem para lê-la. Um chat que aceita respostas abre como o próprio chat, pela linha do tempo, pela Pesquisa, pela Caixa de entrada ou por uma tarefa, com o campo de texto na parte de baixo. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita resposta abre na conversa, com a mensagem mais recente aberta e as opções **Responder**, **Responder a todos** e **Encaminhar** abaixo dela. A resposta vai para essa conversa, com os campos **Para** e **Assunto** preenchidos.

Uma conversa por e-mail mostra o assunto em destaque na parte de cima e cada mensagem em um cartão, com a mais recente no topo da tela. As mensagens mais antigas ficam recolhidas em uma linha. Toque em uma delas para abri-la. As mensagens não lidas continuam abertas. Uma conversa longa mostra as primeiras e as últimas mensagens. Clique em **mais mensagens** para ver o restante. Toque em **para …** abaixo do remetente para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou no espaço vazio do cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também pode encontrar essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle pressionado fica realçado por um instante.

Na Caixa de entrada em uma tela larga, as Informações da conversa abrem ao lado da conversa. No celular, abrem em uma tela própria. Role para baixo para ver as seções seguintes.

As Informações da conversa mostram com quem você está conversando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo ficam as tarefas dessa conversa (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Entradas com um perfil no Graph abrem a própria página. Voltar leva de volta à conversa e a qualquer informação que você abriu.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o próprio nome na parte de cima (um canal do Slack aparece como #nome). Grupos do WhatsApp e do Telegram mostram a foto do grupo, se disponível. As Informações da conversa listam primeiro, das mais recentes às mais antigas, as pessoas que enviaram mensagens. Depois, mostram os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abrir a conversa do mesmo jeito. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para passar de uma conversa a outra. Se não for possível responder, uma mensagem na parte de baixo explica o motivo.

Em um [canal do Slack ou DM em grupo](slack.md#what-it-can-send), digite no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. A mensagem aparece na parte de baixo depois que você pressiona **Enviar**.

As mensagens do WhatsApp mostram [marcas de verificação ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Outros apps não mostram essas marcas.

Na Caixa de entrada lado a lado, a conversa por e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** fica sempre visível à direita, então você não vai encontrá-la no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome disponível vier da parte do endereço de e-mail anterior ao @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto do remetente acima de uma mensagem de chat, em um nome no cabeçalho do e-mail ou em **Informações da conversa**, ou em uma menção com @ que a The Machine reconheça. Se houver um perfil, ele abre no Graph. Volte para continuar lendo de onde parou.

Se não houver perfil, o nome abre um menu que mostra o endereço ou número, se disponível. **Mensagem** abre uma conversa individual existente da mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** inicia uma tarefa com o nome da pessoa. Pressionar Enter ou Espaço sobre o nome seleciona a primeira ação. Pressione Escape para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e a opção **Tentar de novo** caso ela não possa ser acessada.

Um chat tem a aparência de um app de mensagens. Na parte de cima ficam a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte de baixo. Role para cima para ver as mais antigas. Digite no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para começar uma nova linha. No celular, Enter cria uma nova linha, e o teclado só abre quando você toca no campo.

Os chats ficam na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando uma nova chegar, selecione **Novas mensagens** para ir até o fim.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista no ponto em que parou.

Uma resposta por e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor já fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se você tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa ainda acima e sua foto ao lado. Os nomes aparecem em uma linha. Clique nela para editar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar. Ele também inclui **Editar assunto** e **Abrir em janela separada**, que abre a resposta em uma janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular ou depois de **Abrir em janela separada**, o assunto e as primeiras palavras do e-mail respondido ficam acima do texto. Toque neles para ler o e-mail inteiro. A seta para voltar leva à conversa e salva o que você escreveu como rascunho no fim dela. Para descartá-lo, escolha **Descartar rascunho** em ⋮.

Para enviar um arquivo, pressione o clipe de papel: dentro do campo do WhatsApp ou do Intercom, ou na parte de cima de uma resposta por e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai do caminho enquanto você digita. Os arquivos podem ser enviados pelo WhatsApp, Intercom e e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo.

O WhatsApp permite um arquivo por mensagem, e o texto digitado fica abaixo dele. Um e-mail ou uma resposta pelo Intercom aceita até cinco arquivos e exige algum texto.

Pressione **Encaminhar** abaixo da conversa por e-mail para enviar a outra pessoa. O e-mail é enviado como uma nova mensagem, fora da conversa, com o e-mail original e seus anexos abaixo do texto. Remova um anexo com o × ao lado dele.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮** no canto superior direito tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita resposta também tem **Informações da conversa** e **Abrir no** nesse menu.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um ícone de i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver lá. A opção abre a mesma mensagem. O botão Voltar do navegador leva à página de onde você abriu a conversa.

Se você abrir o perfil de alguém pela conversa, Voltar leva à mesma conversa e mantém sua posição de leitura.

O botão mostra **Enviando…** assim que você o pressiona. A conversa continua aberta e sua mensagem aparece na parte de baixo. Escolha **Cancelar** ao lado de **Aguardando envio** para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para tentar outra vez. Uma resposta enviada continua na conversa mesmo antes de o próprio app sincronizá-la.

Quando você abre a conversa por uma [tarefa](cards.md), a resposta enviada conta para essa tarefa. Um lembrete muda o status para **Aguardando outras pessoas**. Quando sua Machine precisa ler o que aconteceu depois da resposta, a tarefa mostra que a resposta foi enviada e que está verificando o que falta.

Se você fechar a janela sem enviar, o texto fica salvo para a próxima vez. Se não for possível salvar a resposta depois que você mudar de conversa, uma notificação avisa que ela não foi enviada. Abra a conversa original para encontrar o rascunho.

Uma resposta enviada aparece em Atividade como qualquer mensagem que você enviar. Se **Enviar mais tarde** ou um encaminhamento tiver sido salvo, mas não puder entrar na fila de envio, ele fica em uma tarefa para você enviar de lá.

**Responder** só aparece quando a The Machine pode enviar uma resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As guias **Trabalho** e **Pessoal** mostram as pessoas de acordo com o Tipo indicado no perfil. A opção escolhida por você (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, além de familiares ou amigos para você (como esposa ou pai), são considerados Pessoais, não importa de qual endereço escrevam. Sua equipe nunca vê contatos Pessoais.

## Adicionar alguém

**Nova pessoa** no alto de Pessoas ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se alguém parecido já estiver no Graph, o formulário mostra essa pessoa primeiro para que você possa abrir o perfil existente. **Adicionar** abre o novo perfil.

A pessoa que você adicionar permanece na lista, mesmo sem mensagens. A primeira mensagem que ela enviar será associada a ela.

## Editar alguém

**Editar**, no alto do perfil, permite alterar nome, cargo, organização, localização, LinkedIn, telefones e e-mails, o que a pessoa representa para você e se ela é um contato de Trabalho ou Pessoal. O campo **Notas** serve para registrar o que você quiser lembrar. As notas continuam lá depois de mesclar perfis. **Salvar** guarda as alterações. **Cancelar** descarta as alterações.

No computador, um nome longo no cabeçalho de edição termina com reticências se não couber. Passe o cursor sobre ele ou veja o campo **Nome** para ler o nome completo.

Os campos de edição ocupam toda a largura do conteúdo da página. As linhas de telefone e e-mail deixam espaço para um botão de remoção.

Em **Contato**, o link do LinkedIn mostra o identificador público da pessoa, se disponível. Caso contrário, aparece como **Perfil do LinkedIn**. Nos dois casos, o link abre o perfil salvo.

Suas alterações são mantidas, inclusive quando os dados da pessoa são pesquisados de novo e após **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor pesquisado. Se apagar o nome, o nome das mensagens da pessoa aparece novamente.

Para mudar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma foto encontrada para a pessoa ou escolha **Remover foto**. Antes de salvar, ajuste o recorte: arraste a imagem para posicioná-la no círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para diminuir o zoom até a foto inteira caber. Fotos grandes do celular são reduzidas automaticamente e ficam na posição correta. **Salvar** atualiza a foto em todos os lugares na mesma hora. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, o perfil pergunta se são a mesma pessoa, e a parte de cima da lista Pessoas informa quantas possíveis duplicatas existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** junta os perfis, com todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados permanentemente. Sua escolha aparece no par por um instante, e depois ele sai da lista. A lista desaparece quando não houver mais nada para perguntar.

Uma pessoa com um endereço que só parece com um endereço conhecido, como acme-corp.example e acmecorp.example, nunca é sugerida como a mesma pessoa. Só você pode atribuir uma função a ela.

Um nome sozinho nunca basta para associar duas pessoas de domínios diferentes, porque qualquer pessoa pode usar o mesmo nome. Dois endereços de domínios diferentes só são sugeridos quando algo mais os conecta, como as mesmas pessoas ou um projeto pequeno. Para associar apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso que a empresa, o telefone ou o perfil do LinkedIn também sejam os mesmos.

Uma pessoa que usa seu nome em um endereço que não é seu nunca é sugerida. Em vez disso, adicione seus outros endereços em Configurações, em [Seus endereços](settings.md#your-addresses).

Quando só o primeiro nome coincide em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se também tiverem o mesmo telefone ou perfil do LinkedIn.

Se apenas o primeiro nome coincidir com o de alguém em uma reunião marcada por um chat, ou se o endereço for de alguém que você já conhece e somente a pessoa no chat disser que é dela, você será consultado. A The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal com apenas um nome em comum não são associados automaticamente. Eles aparecem como uma pergunta.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. **Desfazer** logo em seguida separa todos novamente.

Para associar duas pessoas por conta própria, abra um dos perfis e escolha **⋯**, **Mesma pessoa que…** e depois a outra pessoa. O perfil resultante mostra o motivo em **Associada a partir de**, com **Desfazer** para separar as pessoas novamente.

## Excluir alguém permanentemente

No perfil, abra o menu ⋯, escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o perfil, os endereços, os dados pesquisados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas que envolvem essa pessoa continuam, mas o nome dela é removido. Ela não será adicionada de novo, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou o endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido** com a data, e outro endereço da pessoa passa a ser usado primeiro. Se outro endereço for conhecido, novos rascunhos nunca serão enviados para o endereço devolvido. Se for o único endereço, a tela de envio avisa, mas você ainda pode enviar.

Um e-mail é considerado devolvido quando o servidor informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O status é removido quando a pessoa escreve novamente usando esse endereço ou quando um e-mail enviado para ele é entregue.

Se um filtro ocultar um aviso de entrega, o e-mail ainda será considerado devolvido. O aviso não aparece na Caixa de entrada, não cria uma tarefa nem envia uma notificação.

Se você tiver escrito para a mesma pessoa por dois endereços na mesma caixa de e-mail e um deles for devolvido, um follow-up usará o endereço que funciona e a conversa correspondente.
Mesmo que Pessoas não associe esses endereços, [o reenvio pode indicar qual endereço usar](follow-ups.md).

## Cargo e foto

Pessoas com um endereço de e-mail corporativo recebem um cargo, uma foto, informações do LinkedIn e a cidade, pesquisados como os [dados da organização](organization-data.md). Em uma Machine hospedada, a pesquisa usa apenas o nome e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, em Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na Web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a leitura de sites antes da primeira reunião e a pesquisa na Web. Consulte [Preparativos para suas reuniões](calendar.md#ready-for-your-meetings).

Quando a pesquisa encontra informações sobre alguém, o perfil também mostra a seção Sobre, há quanto tempo a pessoa está no cargo atual e os dois cargos anteriores. Os preparativos também leem essas informações, mas só usam a seção Sobre quando a pessoa não tem uma biografia própria.

Suas conexões recebem mais informações do que já foi lido: cargo, telefone e fuso horário do Slack; biografia e localização do X; título e foto do LinkedIn; cargos do Google Contacts e do Salesflare; e a foto de um contato do Salesflare, quando ela é mantida pelo próprio serviço. Passe o cursor sobre a linha abaixo do nome para ver a origem.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos de perfil do WhatsApp e do Telegram são obtidas pela sincronização do WhatsApp e pela conexão com os chats do Telegram: até 50 pesquisas por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Os grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que não tenha uma quando você a salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto profissional acompanha o registro compartilhado da pessoa. Fotos do Google Contacts, WhatsApp, Telegram ou Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, inclusive aliases, sempre são seus e nunca representam alguém no Graph. Se você pesquisar por si mesmo ou adicionar alguém usando um dos seus endereços, **Sobre você** será aberto. Uma importação também ignora sua própria linha.

Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, em Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Consulte [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas suas mensagens aparecem no perfil, em **Para você**, apenas com as palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta. Também é preciso haver indícios do seu lado, como suas próprias mensagens ou reuniões com essa pessoa. Você não precisa confirmar nada. Se estiver errado, use **Editar** no perfil ou **⋯** na linha correspondente em **Mudanças recentes**. A The Machine aprende com suas alterações.

A Pesquisa e o chat também encontram pessoas por essa informação. Por exemplo, pergunte: “o que meu contador pediu?”. Se ninguém tiver essa função, a Pesquisa pergunta quem é essa pessoa e sua escolha fica salva aqui. Consulte [Fazer uma pergunta](keyboard.md#ask-a-question).

## O que sabe sobre alguém

Os fatos sobre alguém ficam no perfil, em **Conhecido sobre**. Em Aprendizado ficam os fatos gerais. Use **Adicionar** para incluir outro fato com suas próprias palavras. Cada fato tem um menu:

- **Editar** altera o fato na hora.
- **Não é sobre** essa pessoa transforma o fato em um fato geral de novo, em **Aprendizado**, **Fatos**.
- **Remover** apaga o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine mudou ou aprendeu sobre eles: uma função, onde alguém trabalha, como duas pessoas se relacionam, um fato ou uma mudança no projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma linha estiver errada, use **⋯** para corrigi-la na hora: **Editar**, **Remover**, **Não é sobre** essa pessoa ou **Desfazer** para devolver um projeto ao lugar onde estava. São exibidas três linhas. **Mostrar mais** exibe as demais.

Alguém que sua Machine atualizou hoje aparece com um ponto na lista Pessoas, e o aviso **4 pessoas atualizadas hoje** no alto da lista mostra quem são. Consulte [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, inicia uma tarefa sobre ela. Em um projeto, **Cuidar disso** transforma o projeto inteiro em um objetivo que sua Machine vai tentar alcançar. Consulte [Objetivos](dashboard.md).
