---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: perfil, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 39bca55947d5458d
---
Todas as pessoas com quem você mantém contato, das mais próximas às demais, a partir das suas mensagens e reuniões. Newsletters, recibos e outros envios em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Pesquise um nome ou descreva quem você está procurando, como *advogados em Londres*: veja [Pesquisa](graph.md#search).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) conta para a organização, não como uma pessoa, mesmo depois que você escreve para ela.

Alguém aparece na lista quando o nome é identificado. Um chat cujo remetente ainda não tem nome fica na **Caixa de entrada** e entra em Pessoas quando o nome aparece; o nome de um serviço (LinkedIn, Slack) nunca é usado como nome da pessoa.

## Página de alguém

O link no topo leva de volta ao lugar de onde você abriu a página: **Caixa de entrada**, **Tarefas** ou **Calendário**, ou **Pessoas** se você veio da lista de pessoas. Ele funciona da mesma forma no computador e no celular.

A página começa com a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias", e o contato mais antigo aparece como uma data. Passe o cursor sobre ela para ver a data exata. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, junto de onde a informação veio (Google Contacts, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa é para você, se é um contato de Trabalho ou Pessoal, e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Network** (em **Com você**): se nenhuma Machine for encontrada, **Convidar para a The Machine** permite criar um convite. No celular, o botão de convite fica abaixo do status.
- **Documentos**: os arquivos do Google Docs e Word que a pessoa possui ou editou por último, dos mais recentes aos mais antigos. Veja [Documentos](docs.md#on-people-and-projects).
- **Também em**: outros lugares onde você conversa com essa pessoa. **Slack** abre o perfil no Slack ou a conversa mais recente de vocês no Slack.
- As **Pessoas** e os **Projetos** dos quais ela faz parte, o que está **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o próprio endereço dela em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou, e a empresa ou o sobrenome corresponde.

Se a página mostrar **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, abra **Ajuda** e depois **Relatar um bug**.

## Resumo

Algumas frases curtas no topo da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com todos os nomes. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada frase primeiro. Em geral, uma vez por dia; em algumas horas, quando algo muda, como um novo prazo ou um pedido retirado.

Frases vagas ficam de fora. Se não houver nada específico para dizer, não há resumo. Cada frase leva ao conteúdo de origem: as mensagens de um mesmo dia compartilham uma data com a quantidade de mensagens e podem ser abertas juntas.

**Editar** o resumo para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

A preparação para reuniões usa esse resumo, mas só as frases relacionadas ao tipo da tarefa, Trabalho ou Pessoal. O resumo fica na sua Machine; sua equipe nunca o vê.

## Linha do tempo

Cada página de pessoa e organização tem uma linha do tempo, da atividade mais recente à mais antiga: e-mails, reuniões e seus resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** mostra as demais. Uma reunião mostra quem participou, com cada pessoa listada uma vez. Reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são pessoais: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da Linha do tempo, adiciona o que seus colegas compartilharam. Cada item informa quem o compartilhou. **Meus** mostra apenas o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que aceita respostas abre como o próprio chat, seja pela linha do tempo, pela Pesquisa, pela Caixa de entrada ou por uma tarefa. O campo para escrever fica na parte de baixo. A resposta é enviada ao mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita respostas abre como uma conversa, com a mensagem mais recente aberta. As opções **Responder**, **Responder a todos** e **Encaminhar** ficam abaixo. A resposta vai para essa conversa, com **Para** e **Assunto** preenchidos.

Uma conversa por e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no alto da tela. Mensagens antigas ficam recolhidas em uma linha. Toque em uma para abrir. As mensagens não lidas permanecem abertas. Em uma conversa longa, aparecem a primeira e a última mensagem. Clique em **mais mensagens** para ver as outras. Toque em **para …**, abaixo de um remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou no espaço vazio do cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também encontra essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle pressionado fica destacado por um instante.

Na Caixa de entrada em uma tela larga, as Informações da conversa aparecem ao lado da conversa. No celular, abrem em uma tela separada. Role para baixo para ver as seções seguintes.

As Informações da conversa mostram com quem você está conversando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo ficam as tarefas da conversa (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Os itens com um perfil no Graph abrem a página da pessoa. Voltar leva à conversa e a qualquer informação que você tenha aberto.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o próprio nome no topo. Um canal do Slack aparece como #nome. Os grupos do WhatsApp e do Telegram mostram a própria foto, quando disponível. As Informações da conversa listam primeiro as pessoas que escreveram, das mais recentes às mais antigas, e depois os demais membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abrir a conversa da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, uma mensagem no rodapé explica o motivo.

Em um [canal do Slack ou mensagem direta em grupo](slack.md#what-it-can-send), escreva no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Sua mensagem aparece na parte de baixo depois que você pressiona **Enviar**.

As mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Outros apps não mostram essas marcas.

Na Caixa de entrada lado a lado, a conversa por e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** permanecem visíveis à direita, então você não as verá no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome disponível vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e as **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto de quem enviou uma mensagem de chat, em um nome no cabeçalho de um e-mail ou nas **Informações da conversa**, ou em uma menção com @ que The Machine reconheça. Se houver um perfil, ele abre no Graph. Volte para continuar lendo de onde parou.

Se não houver perfil, o nome abre um menu com o endereço ou número da pessoa, quando disponível. **Mensagem** abre uma conversa individual já existente da mesma conta, mesmo que ela não apareça na lista atual da Caixa de entrada. **Nova tarefa** cria uma tarefa com o nome da pessoa. Pressionar Enter ou Espaço no nome seleciona a primeira ação. Pressione Escape para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e **Tentar de novo** caso ela não possa ser acessada.

Um chat tem a aparência de um app de mensagens. No topo ficam a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o nome do app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte de baixo. Role para cima para ver as anteriores. Escreva no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha, e o teclado só abre quando você toca no campo.

Os chats permanecem na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando uma nova chegar, selecione **Novas mensagens** para ir até o fim.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista de onde você saiu.

Uma resposta por e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever, com o cursor no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** quando tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, ficam abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os nomes aparecem em uma linha. Clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar, e inclui **Editar assunto** e **Abrir em janela separada**, que abre a resposta em toda a janela.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, e você pode usar **Desfazer** por alguns segundos.

No celular, ou depois de **Abrir em janela separada**, a seta para voltar retorna à conversa e salva o que você escreveu como rascunho no final dela. Para descartá-lo, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou do Intercom, ou no topo de uma resposta por e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai do caminho enquanto você escreve. O envio de arquivos está disponível pelo WhatsApp, Intercom e e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece sobre o campo, com um × para removê-lo.

O WhatsApp aceita um arquivo por mensagem, e o texto que você escrever aparece abaixo dele. Um e-mail ou uma resposta do Intercom aceita até cinco arquivos e exige algum texto.

Pressione **Encaminhar** abaixo da conversa por e-mail para enviar a outra pessoa. O e-mail é enviado como uma nova mensagem, não na conversa original, com o e-mail e seus anexos abaixo do seu texto. Remova um anexo pelo ×.

Pressione o ícone de brilho (**Criar rascunho para mim**) para gerar um rascunho que você pode alterar. Nada é enviado até você pressionar Enviar. O menu **⋮** no canto superior direito inclui **Informações da conversa**, **Abrir em** o app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita resposta também tem **Informações da conversa** e **Abrir em** nesse menu.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver nela. A opção abre a mesma mensagem na Caixa de entrada. O botão Voltar do navegador retorna à página de onde você abriu a conversa.

Se você abrir o perfil de alguém pela conversa, Voltar retorna à mesma conversa e mantém a posição de leitura.

O botão mostra **Enviando…** assim que você o pressiona. A conversa permanece aberta e sua mensagem aparece na parte de baixo. Escolha **Cancelar**, ao lado de **Aguardando envio**, para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para tentar de novo. A resposta enviada permanece na conversa mesmo antes de o próprio app sincronizá-la.

Quando você abre a conversa por uma [tarefa](cards.md), a resposta enviada conta para essa tarefa. Um lembrete muda o status para **Aguardando outras pessoas**. Quando sua Machine precisa ler o que aconteceu com a resposta, a tarefa informa que ela foi enviada e que está verificando o que falta.

Se você fechar a janela sem enviar, o texto fica salvo para a próxima vez. Se não for possível salvar uma resposta depois que você trocar de conversa, uma notificação informa que ela não foi enviada. Abra a conversa original para encontrar o rascunho.

Uma resposta enviada aparece em Atividade como qualquer mensagem que você envia. Se um envio de **Enviar mais tarde** ou um encaminhamento foi salvo, mas não pôde ser colocado na fila, ele fica em uma tarefa para você enviar de lá.

**Responder** só aparece quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas pelo Tipo definido na página de cada uma. Sua escolha (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, e as pessoas que consideram você da família ou amigo (uma esposa, um pai), são classificadas como Pessoal, não importa de qual endereço escrevam. Sua equipe nunca recebe contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa**, no topo de Pessoas, ou **+** na barra superior do celular. Informe o nome e, se souber, o e-mail e a organização. Se alguém parecido já estiver no Graph, o formulário mostra essa pessoa primeiro para você poder abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adiciona permanece na lista, mesmo que ainda não tenha mensagens. A primeira mensagem é associada a ela.

## Editar alguém

**Editar**, no topo da página, permite alterar o nome, cargo, organização, localização, perfil do LinkedIn, telefones e e-mails da pessoa, o que ela é para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você registrar o que quiser lembrar. As notas são mantidas ao mesclar pessoas. **Salvar** guarda as alterações; **Cancelar** descarta as mudanças.

No computador, se um nome comprido não couber no cabeçalho de edição, ele termina em reticências. Passe o cursor sobre o nome ou confira o campo **Nome** para vê-lo por inteiro.

Os campos de edição usam toda a largura do conteúdo da página. As linhas de telefone e e-mail deixam espaço para o botão de remoção.

Em **Contato**, o link do LinkedIn mostra o nome de usuário público, quando disponível. Caso contrário, aparece como **Perfil do LinkedIn**. Os dois abrem o perfil salvo.

Suas alterações são mantidas mesmo quando os dados da pessoa são consultados novamente, e também após **Mesclar** e **Desfazer**. Apague um campo para voltar a usar o valor consultado. Se apagar o nome, o nome das mensagens será restaurado.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, uma foto encontrada para a pessoa ou **Remover foto**. Antes de salvar, recorte a imagem: arraste para movê-la dentro do círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom até a foto inteira caber. Fotos grandes do celular são reduzidas automaticamente e ficam na posição correta. **Salvar** atualiza a foto em todos os lugares de uma vez. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas talvez sejam a mesma, a página pergunta se são a mesma pessoa, e o topo de Pessoas mostra quantos possíveis duplicados existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** reúne tudo, incluindo mensagens, notas, funções e projetos. **Não é a mesma** mantém as pessoas separadas permanentemente. Sua escolha aparece por alguns instantes no par, que depois sai da lista. A lista desaparece quando não houver mais nada para revisar.

Alguém com um endereço que apenas se parece com um que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome, por si só, nunca basta para associar pessoas de domínios diferentes, pois qualquer um pode digitar um nome. Dois endereços em domínios diferentes só são sugeridos quando algo mais os associa, como as mesmas pessoas ou um projeto pequeno. Um primeiro nome sozinho ("Sam" e "Sam Lee") exige mais informações: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que use seu nome em um endereço que não é seu nunca é sugerido. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando só o primeiro nome corresponde em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Se apenas o primeiro nome corresponder em uma reunião criada a partir de um chat, ou se o endereço for de alguém que você já conhecia e apenas a pessoa no chat disser que ele é dela, você será consultado. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente: aparecem como uma pergunta para você.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. **Desfazer**, logo em seguida, separa todos novamente.

Para associar duas pessoas manualmente, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e a outra pessoa. A página da pessoa mesclada lista os motivos em **Associada a partir de**, com **Desfazer** para separá-las novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o perfil, endereços, dados consultados, mensagens que só vocês trocaram e notas sobre ela.

As tarefas que envolvem a pessoa permanecem, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa é usado primeiro. Novos rascunhos não são enviados para esse endereço se outro for conhecido. Se for o único endereço, a tela de envio avisa você, mas ainda é possível enviar.

Um e-mail conta como devolvido quando o servidor informa que o endereço não existe ou após três falhas temporárias ao longo de uma semana. O status é removido quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado para ele é entregue.

Se um filtro ocultar um aviso de entrega, o e-mail devolvido ainda será contabilizado. O aviso não aparece na Caixa de entrada, não cria uma tarefa nem envia uma notificação.

Se você escreveu para a mesma pessoa usando dois endereços na mesma caixa de entrada e um deles foi devolvido, um follow-up usa o endereço que funciona e a conversa de e-mail correspondente.
Mesmo que Pessoas não associe esses endereços, [uma resposta reenviada pode indicar qual endereço usar](follow-ups.md).

## Cargo e foto

Pessoas com um endereço de e-mail da empresa têm cargo, foto, perfil do LinkedIn e cidade consultados, assim como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na Web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a leitura do site antes da primeira reunião e a pesquisa na Web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre a pessoa, a página também mostra o texto Sobre, desde quando ela ocupa o cargo atual e os dois cargos anteriores. A preparação também usa essas informações. O texto Sobre só é usado quando a pessoa não tem uma biografia própria.

Suas conexões são enriquecidas com informações que já foram consultadas: cargo, telefone e fuso horário do Slack; biografia e localização do X; título e foto do LinkedIn; cargos do Google Contacts e Salesflare; e a foto de um contato do Salesflare, quando o próprio Salesflare a mantém. Passe o cursor sobre a linha abaixo do nome para ver de onde veio a informação.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram vêm da sincronização do WhatsApp e da conexão com seus chats do Telegram: até 50 consultas por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Os grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto de perfil de alguém que não tenha foto quando você a salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho acompanha o perfil compartilhado da pessoa. Fotos do Google Contacts, WhatsApp, Telegram ou Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, inclusive os aliases, são sempre seus e nunca pertencem a alguém no seu Graph. Se você pesquisar por si ou adicionar alguém usando um dos seus endereços, **Sobre você** será aberto. Uma importação ignora sua própria linha.

Sobre você lista seus endereços e informa de onde cada um veio. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa é para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, junto apenas das palavras que indicam a função, como um cargo. Não basta alguém dizer que é seu contador ou cliente: também são necessárias informações do seu lado, como suas próprias mensagens ou reuniões com essa pessoa. Nada fica aguardando sua confirmação. Se algo estiver errado, **Editar** na página corrige a informação, ou você pode escolher **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com as suas edições.

## O que ela sabe sobre alguém

As informações sobre uma pessoa ficam na página dela, em **Informações conhecidas**. Aprendizado mantém as informações gerais. **Adicionar** salva mais uma informação nas suas próprias palavras. Cada fato tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre essa pessoa** transforma a informação em algo geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** apaga a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu sobre ela: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a fonte. Toque na fonte para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la: **Editar**, **Remover**, **Não é sobre essa pessoa** ou **Desfazer** para restaurar um projeto à posição anterior. São exibidas três linhas. **Mostrar mais** mostra as demais.

Se sua Machine atualizou alguém hoje, um pequeno ponto aparece ao lado dessa pessoa na lista de Pessoas, e **4 pessoas atualizadas hoje** aparece no topo da lista com os nomes. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela. Em um projeto, **Cuidar disso** transforma o projeto inteiro em um objetivo para sua Machine trabalhar (veja [Objetivos](dashboard.md)).
