---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: a página, o resumo e a linha do tempo de cada uma, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 20085557735d22bc
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada uma tem seus próprios filtros: consulte [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) é associada à organização, não a uma pessoa, mesmo depois que você escreve para ela.

Alguém aparece na lista assim que o nome é identificado. Um chat cujo remetente ainda não tem nome fica na Caixa de entrada e aparece em Pessoas quando o nome chega. O nome de um serviço (LinkedIn, Slack) nunca é usado como o da pessoa.

## Página de uma pessoa

Use **‹ Caixa de entrada** para voltar à conversa de onde você abriu a página. Caso contrário, **‹ Pessoas** leva à lista de Pessoas. O mesmo link aparece no computador e no celular.

No início aparecem a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias"; contatos mais antigos aparecem como uma data. Passe o cursor sobre ela para ver a data exata. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, com a origem da informação (Contatos do Google, Google Agenda, Facebook, suas notas ou você): consulte [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Network** (em **Com você**): se nenhuma Machine for encontrada, **Convidar para a The Machine** permite criar um convite. No celular, o botão de convite fica abaixo do status.
- **Documentos**: arquivos do Google Docs e do Word que a pessoa possui ou editou por último, do mais recente ao mais antigo. Consulte [Documentos](docs.md#on-people-and-projects).
- **Também em**: outros lugares onde vocês conversam. **Slack** abre o perfil no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de uma pessoa são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço dela em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou e o sobrenome ou a empresa da pessoa corresponde.

Se aparecer a mensagem **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se ela continuar aparecendo, abra **Ajuda** e depois **Relatar um bug**.

## Resumo

Algumas linhas curtas no início da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com os nomes de todos. The Machine reescreve o resumo quando há algo novo, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha primeiro. Em geral, isso acontece uma vez por dia. Se algo relacionado à pessoa mudar, como um novo prazo ou um pedido retirado, o resumo é atualizado em algumas horas.

Uma linha vaga fica de fora. Se não houver nada específico a dizer, não há resumo. Cada linha leva à fonte: mensagens do mesmo dia compartilham uma data com a quantidade de mensagens e são abertas juntas.

**Editar** o resumo para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** substitui o seu texto.

A preparação para reuniões usa esse resumo, mas só as linhas do contexto daquela tarefa (Trabalho ou Pessoal). Ele fica na sua Machine, sua equipe não o vê.

## Linha do tempo

As páginas de pessoas e organizações têm uma linha do tempo, da mais recente à mais antiga: e-mails, reuniões e seus resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no alto mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no alto, em **Em breve**, da mais próxima em diante. **Mostrar todos os próximos** mostra as demais. A reunião mostra quem participou, com cada pessoa listada uma vez. As reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são privadas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Na página, **Equipe**, acima da linha do tempo, adiciona o que os colegas compartilharam, com a indicação de quem enviou cada item. **Meus** mostra apenas os seus.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que permite resposta abre como o próprio chat, seja pela linha do tempo, pela Busca, pela Caixa de entrada ou por uma tarefa. O campo para digitar fica na parte de baixo. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que permite resposta abre como uma conversa, com a mensagem aberta mais recente no início e as opções **Responder**, **Responder a todos** e **Encaminhar** abaixo. A resposta vai para essa conversa, com os campos **Para** e **Assunto** preenchidos.

A conversa de e-mail mostra o assunto em destaque no alto e cada mensagem em um cartão, com a mais recente no início da tela. As mensagens antigas ficam recolhidas em uma linha. Toque em uma para abri-la. As mensagens não lidas continuam abertas. Conversas longas mostram a primeira e a última mensagem. Clique em **mais mensagens** para ver as demais. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que podem ser abertos ou baixados.

Toque no nome, na foto ou no espaço vazio do cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também pode encontrar essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle pressionado fica destacado por um instante.

Na Caixa de entrada, em uma tela larga, as informações da conversa abrem ao lado dela. No celular, abrem em uma tela separada. Role para baixo para ver as seções seguintes.

As informações da conversa mostram com quem você está conversando, o número ou endereço e o canal, além de **Perfil** e **Nova tarefa**. Abaixo aparecem as tarefas (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Os itens com um perfil no Graph abrem a própria página. Voltar leva à conversa e a qualquer informação que você tenha aberto.

Um grupo, canal ou e-mail enviado a várias pessoas mostra o próprio nome no alto (um canal do Slack aparece como #nome). Grupos do WhatsApp e Telegram mostram a própria foto, quando disponível. As informações da conversa listam primeiro as pessoas que escreveram, da mais recente à mais antiga, e depois os outros participantes listados pelo serviço, por nome. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abri-la da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, uma linha na parte de baixo explica o motivo.

Em um [canal do Slack ou DM em grupo](slack.md#what-it-can-send), digite no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Sua mensagem aparece na parte de baixo depois que você pressiona **Enviar**.

As mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Outros apps não mostram essas marcas.

Na Caixa de entrada lado a lado, a conversa de e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** fica visível à direita e não aparece no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto de quem enviou uma mensagem de chat, em um nome no cabeçalho do e-mail ou em **Informações da conversa**, ou em uma menção com @ que The Machine reconheça. Se houver um perfil, ele abre no Graph. Volte para continuar lendo de onde parou.

Se não houver perfil, o nome abre um menu com o endereço ou o número, quando disponível. **Mensagem** abre uma conversa individual existente pela mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** cria uma tarefa com o nome da pessoa. Pressione Enter ou Espaço sobre o nome para selecionar a primeira ação. Pressione Escape para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e **Tentar de novo** caso não seja possível acessá-la.

Um chat tem a aparência de um app de mensagens. No alto aparecem a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o app logo abaixo. A conversa ocupa a tela, com a mensagem mais recente na parte de baixo. Role para cima para ver mensagens antigas. Digite no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha, e o teclado só aparece quando você toca no campo.

Os chats ficam na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando chegar uma nova, selecione **Novas mensagens** para ir ao final.

No celular, uma mensagem abre em uma tela própria. Toque na seta de voltar no alto à esquerda ou use o botão Voltar do celular para retornar à lista onde você parou.

A resposta de e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se você tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × ao lado dele para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do seu texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os nomes aparecem em uma linha. Clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar, e inclui **Editar assunto** e **Abrir em janela separada**, que abre a resposta em uma janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular ou depois de usar **Abrir em janela separada**, a seta de voltar leva à conversa e mantém o que você escreveu como rascunho no final dela. Para descartá-lo, escolha **Descartar rascunho** em ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou Intercom, ou no alto da resposta de e-mail. No celular, toque na câmera ao lado para tirar uma foto. Em um chat, ela sai da tela enquanto você digita. É possível enviar arquivos pelo WhatsApp, Intercom e e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo.

O WhatsApp permite um arquivo por mensagem, e o texto que você digitar aparece abaixo dele. Um e-mail ou uma resposta do Intercom permite até cinco arquivos e exige algum texto.

Pressione **Encaminhar** abaixo da conversa de e-mail para enviá-la a outra pessoa. Ela vai como um novo e-mail, não na conversa original, com o e-mail e seus anexos abaixo do seu texto. Remova um anexo com o × ao lado dele.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar enviar. O menu **⋮** no alto à direita tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não permite resposta também tem **Informações da conversa** e **Abrir no** nesse menu.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** é indicada por um i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver lá. A mesma mensagem será aberta. O botão Voltar do navegador leva à página de onde você abriu a conversa.

Se você abrir o perfil de alguém pela conversa, Voltar leva à mesma conversa e mantém sua posição de leitura.

O botão mostra **Enviando…** assim que você o pressiona. A conversa continua aberta e sua mensagem aparece na parte de baixo. Escolha **Cancelar**, ao lado de **Aguardando envio**, para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para tentar de novo. A resposta enviada continua na conversa mesmo antes de o próprio app sincronizá-la.

Quando você abre a conversa por uma [tarefa](cards.md), a resposta enviada conta para essa tarefa. Um lembrete a coloca novamente em **Aguardando outras pessoas**. Quando sua Machine precisa ler o que aconteceu com a resposta, a tarefa mostra que ela foi enviada e que está verificando o que falta.

Se você fechar a janela sem enviar, seu texto ficará salvo para a próxima vez. Se não for possível salvar a resposta depois que você trocar de conversa, uma notificação avisará que ela não foi enviada. Abra a conversa original para encontrar o rascunho.

Uma resposta enviada aparece em Atividade como qualquer mensagem que você envia. Se **Enviar mais tarde** ou um encaminhamento for salvo, mas não puder entrar na fila de envio, ele fica em uma tarefa para você enviar de lá.

**Responder** aparece apenas quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas pelos colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o tipo indicado na página delas. A sua escolha (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, e pessoas que são familiares ou amigas para você (uma esposa, um pai), são consideradas Pessoais, qualquer que seja o endereço de onde escrevam. Sua equipe nunca vê os contatos Pessoais.

## Adicionar alguém

**Nova pessoa**, no alto de Pessoas, ou **+** na barra superior do celular. Informe o nome e, se tiver, o e-mail e a organização. Se alguém parecido já estiver no seu Graph, o formulário mostra essa pessoa primeiro para você abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adicionar continuará na lista, mesmo sem mensagens. A primeira mensagem associada a ela será adicionada à página.

## Editar alguém

**Editar**, no alto da página da pessoa, permite alterar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e os e-mails, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você anotar o que quiser lembrar. As notas são mantidas ao mesclar pessoas. **Salvar** guarda as alterações; **Cancelar** mantém tudo como estava.

No computador, se o nome for longo demais para caber no cabeçalho de edição, ele termina com reticências. Passe o cursor sobre ele ou confira o campo **Nome** para ver o nome completo.

Os campos de edição usam toda a largura do conteúdo da página. As linhas de telefone e e-mail deixam espaço para o botão de remoção.

Em **Contato**, o link do LinkedIn mostra o identificador público da pessoa, quando disponível. Caso contrário, aparece como **Perfil do LinkedIn**. Nos dois casos, o link abre o perfil salvo.

Suas alterações são mantidas, inclusive quando os dados da pessoa são consultados novamente e depois de **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para usar novamente o valor consultado. Se apagar o nome, ele volta a ser o nome das mensagens.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma das fotos encontradas para a pessoa ou escolha **Remover foto**. Antes de salvar, recorte a imagem: arraste para posicioná-la no círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom, até a foto inteira caber. Fotos grandes do celular são reduzidas para você e ficam na posição certa. **Salvar** atualiza a foto em todos os lugares de uma vez. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se são a mesma pessoa, e no alto de Pessoas aparece a quantidade de possíveis duplicatas. **Revisar** mostra os perfis em **Mesma pessoa?**. **Mesclar** une as pessoas e reúne todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém as duas separadas definitivamente. Sua resposta aparece no par por um instante, depois ele sai da lista. A lista desaparece quando não há mais nada para perguntar.

Alguém com um endereço que apenas parece com um que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca basta para associar pessoas de domínios diferentes, porque qualquer pessoa pode digitar o mesmo nome. Dois endereços de domínios diferentes só são sugeridos quando há outra ligação entre eles, como as mesmas pessoas ou um projeto pequeno. Para associar apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso que a empresa, o telefone ou o perfil do LinkedIn também seja o mesmo.

Alguém que usa seu nome em um endereço que não é seu nunca é sugerido. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando só o primeiro nome coincide entre domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando só o primeiro nome coincide com o de alguém de uma reunião criada a partir de um chat, ou quando o endereço pertence a alguém que você já conhecia e só a pessoa no chat diz que o endereço é dela, você será perguntado. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que têm apenas o nome em comum não são associados automaticamente. Eles aparecem como uma pergunta.

**Mesclar todos** mescla de uma vez todos os pares da lista, exceto os que você marcou como **Não é a mesma**. **Desfazer** permite separar todos novamente logo depois.

Para associar duas pessoas manualmente, abra uma delas, depois **⋯**, **Mesma pessoa que…** e escolha a outra. A página de uma pessoa mesclada mostra o motivo em **Mesclada de**, com a opção **Desfazer** para separá-las novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens que só vocês trocaram e as notas sobre ela.

As tarefas relacionadas à pessoa continuam, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversário do Facebook com o nome ou endereço dela. Essa ação não pode ser desfeita.

## E-mail devolvido

Quando um e-mail para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Se outro endereço for conhecido, novos rascunhos nunca serão enviados para o endereço devolvido. Se for o único endereço, a tela de envio mostra um aviso, mas você ainda pode enviar.

Um e-mail conta como devolvido quando o servidor de e-mail diz que o endereço não existe ou depois de 3 falhas temporárias ao longo de uma semana. O aviso desaparece quando a pessoa escreve novamente desse endereço ou quando um e-mail é enviado para ele com sucesso.

Se um filtro ocultar um relatório de entrega, o e-mail ainda será considerado devolvido. O relatório não aparece na Caixa de entrada e não cria uma tarefa nem envia uma notificação.

Se você escreveu para a mesma pessoa usando dois endereços pela mesma caixa de correio e um deles for devolvido, um follow-up usa o endereço que funciona e a conversa correspondente.
Mesmo que Pessoas não associe esses endereços, [um reenvio pode indicar qual endereço usar](follow-ups.md).

## Cargo e foto

Pessoas com um endereço de empresa recebem um cargo, uma foto, informações do LinkedIn e a cidade, consultados da mesma forma que os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta usa apenas o nome e o domínio da empresa. Para consultar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a pesquisa na web (consulte [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando os dados são encontrados, a página também mostra o texto sobre a pessoa, desde quando ela está no cargo atual e os dois cargos anteriores. As preparações também usam essas informações. O texto sobre a pessoa só é usado quando ela não tem uma biografia própria.

Suas Conexões ficam mais completas com informações que já consultaram: cargo, telefone e fuso horário do Slack; biografia e cidade do X; título profissional e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare, quando ele mantém uma foto própria. Passe o cursor sobre a linha abaixo do nome para ver de onde a informação veio.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos de pessoas no WhatsApp e Telegram chegam pela sincronização do WhatsApp e pela conexão com seus chats do Telegram: até 50 consultas por dia em cada serviço, apenas para pessoas que já estejam no seu Graph. Os grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que não tenha uma foto quando você a salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena de uma foto de trabalho acompanha o perfil compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, além das fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus endereços e números, inclusive aliases, são sempre seus, nunca de alguém no seu Graph. Se você pesquisar por si ou adicionar alguém com um dos seus endereços, **Sobre você** será aberto e a importação ignorará sua própria linha.

A página Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Consulte [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, com apenas as palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta: é preciso haver algo do seu lado também, como suas próprias mensagens ou reuniões com essa pessoa. Não é preciso esperar que você confirme. Se estiver errado, **Editar** na página corrige a informação. Você também pode usar **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas alterações.

## O que a Machine sabe sobre alguém

Os fatos sobre uma pessoa ficam na página dela, em **Conhecido sobre**. O Aprendizado mantém os fatos gerais. **Adicionar** permite registrar mais um com suas próprias palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre** essa pessoa transforma o fato em uma informação geral, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhida logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou a mudança de um projeto. Cada linha mostra a data e a fonte. Toque na fonte para ler a mensagem.

Se uma informação estiver errada, o menu **⋯** da linha permite corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** essa pessoa ou **Desfazer** para devolver um projeto ao lugar anterior. São exibidas três linhas. **Mostrar mais** mostra as demais.

Alguém que sua Machine atualizou hoje recebe um pequeno ponto na lista de Pessoas, e **4 pessoas atualizadas hoje** aparece no alto da lista com os nomes. Consulte [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
