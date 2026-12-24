---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: páginas, resumos e linhas do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: machine/graph/core.py, machine/people/crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: bcce58e2784dc22c
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros envios não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Pesquise um nome ou descreva quem está procurando, como *advogados em Londres*: veja [Pesquisa](graph.md#search).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, nome de uma loja) é associada à organização, não a uma pessoa, mesmo depois que você escreve para ela.

Alguém aparece na lista quando o nome chega. Um chat cujo remetente ainda não tem nome fica na **Caixa de entrada** e entra em Pessoas quando o nome chega. O nome de um serviço (LinkedIn, Slack) nunca é usado como nome da pessoa.

## Página de uma pessoa

O link no topo leva de volta ao lugar de onde você abriu a página: **Caixa de entrada**, **Tarefas** ou Calendário, ou **Pessoas** se você veio da lista de Pessoas. Ele funciona da mesma forma no computador e no celular.

A página começa com a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversaram todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem como uma data. Passe o cursor sobre ela para ver a data exata. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, junto com a origem da informação (Contatos do Google, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal, e sua Família ou Fleet, com **Ver no Fleet**.
- **Network** (em **Com você**): se nenhuma Machine for encontrada, **Convidar para a The Machine** permite criar um convite. No celular, o botão de convite fica abaixo do status.
- **Documentos**: arquivos do Google Docs e Word de que a pessoa é proprietária ou que editou por último, do mais recente ao mais antigo. Veja [Documentos](docs.md#on-people-and-projects).
- **Também em**: outros lugares em que vocês conversam. **Slack** abre o perfil no Slack ou a conversa mais recente que vocês tiveram por lá.
- **Pessoas** e **Projetos** de que ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa agenda uma ligação pelo link que você enviou e o sobrenome ou a empresa coincide.

Se a página mostrar **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, abra **Ajuda** e depois **Relatar um bug**.

## Resumo

Algumas linhas curtas no topo da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Geralmente, uma vez por dia. Quando algo relacionado à pessoa muda, como um novo prazo ou um pedido retirado, o resumo é atualizado em poucas horas.

Linhas vagas são deixadas de fora. Se não houver nada específico a dizer, o resumo não aparece. Cada linha leva à origem da informação: mensagens do mesmo dia ficam juntas, com a data e a quantidade, e abrem ao mesmo tempo.

Use **Editar** para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

Os preparativos para reuniões usam o resumo, mas só as linhas relacionadas à categoria daquela tarefa, Trabalho ou Pessoal. Ele fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma, da mais recente à mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, da mais próxima à mais distante. **Mostrar todos os próximos** exibe as outras. Uma reunião mostra quem participou, com cada pessoa listada uma vez. As reuniões com notas ou transcrição têm o rótulo **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da Linha do tempo, adiciona o que os colegas compartilharam. Cada item mostra de quem veio. **Meus** mostra apenas os seus.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que aceita respostas abre como o próprio chat, pela linha do tempo, pela Pesquisa, pela Caixa de entrada ou por uma tarefa. A caixa para digitar fica na parte de baixo. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita respostas abre como uma conversa, com a mensagem mais recente aberta e as opções **Responder**, **Responder a todos** e **Encaminhar** abaixo. A resposta vai para essa conversa, com os campos **Para** e **Assunto** preenchidos.

Uma conversa por e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no topo da tela. As mensagens mais antigas ficam recolhidas em uma linha. Toque em uma delas para abri-la. As mensagens não lidas continuam abertas. Em conversas longas, a primeira e a última mensagem ficam visíveis. Clique em **mais mensagens** para ver as outras. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões para abrir ou baixar.

Toque no nome, na foto ou no espaço vazio do cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também pode encontrar essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, somente o controle pressionado fica realçado por um instante.

Na Caixa de entrada em uma tela larga, as Informações da conversa aparecem ao lado da conversa. No celular, abrem em uma tela própria. Role para baixo para ver as outras seções.

As Informações da conversa mostram com quem você está conversando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo ficam as tarefas relacionadas (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

As entradas com um perfil no Graph abrem a página correspondente. Volte para retornar à conversa e a qualquer informação que você tenha aberto.

Um grupo, canal ou e-mail enviado a várias pessoas mostra o próprio nome no topo (um canal do Slack aparece como #nome). Grupos do WhatsApp e Telegram mostram a própria foto quando disponível. As Informações da conversa listam primeiro as pessoas que escreveram, da mais recente à mais antiga, e depois os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abrir a conversa da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, uma mensagem na parte de baixo explica o motivo.

Em um [canal do Slack ou DM em grupo](slack.md#what-it-can-send), digite na caixa para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Sua mensagem aparece no final depois que você pressiona **Enviar**.

As mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Outros apps não mostram essas marcas.

Na Caixa de entrada lado a lado, a conversa por e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, as **Informações da conversa** continuam visíveis à direita, então você não as verá no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome vier do trecho do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e as **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto de quem enviou uma mensagem de chat, em um nome no cabeçalho do e-mail ou em **Informações da conversa**, ou em uma menção com @ que The Machine reconheça. Se houver um perfil, ele será aberto no Graph. Volte para continuar lendo de onde parou.

Se não houver um perfil, o nome abre um menu com o endereço ou número da pessoa, quando disponível. **Mensagem** abre uma conversa individual existente na mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** inicia uma tarefa com o nome da pessoa. Pressione Enter ou Espaço no nome para acessar a primeira ação. Pressione Escape para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e a opção **Tentar de novo** se não for possível acessá-la.

Um chat aparece como em um app de mensagens. No topo ficam a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o nome do app logo abaixo. A conversa ocupa a tela, com a mensagem mais recente embaixo. Role para cima para ver as mais antigas. Digite no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter adiciona uma linha, e o teclado só abre quando você toca no campo.

Os chats continuam na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando uma nova chegar, selecione **Novas mensagens** para ir até o final.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista de onde saiu.

Uma resposta por e-mail funciona como no Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor fica no seu texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** quando tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × ao lado dele para removê-lo. Sua assinatura e o e-mail citado ficam abaixo do texto, atrás de **•••**.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os nomes aparecem em uma linha. Clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar. Ele também tem **Editar assunto** e **Abrir em janela separada**, que abre a resposta na janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e mantém o texto como rascunho. O ícone da lixeira descarta o rascunho, e você pode usar **Desfazer** por alguns segundos.

No celular ou depois de **Abrir em janela separada**, a seta para voltar retorna à conversa e mantém o texto como rascunho no final. Para descartá-lo, escolha **Descartar rascunho** em ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou Intercom, ou no topo de uma resposta por e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai do caminho enquanto você digita. É possível enviar arquivos pelo WhatsApp, Intercom e e-mail. Os outros chats aceitam apenas texto. Cada arquivo aparece acima da caixa, com um × para removê-lo.

O WhatsApp aceita um arquivo por mensagem, e o texto digitado aparece abaixo dele. Um e-mail ou uma resposta do Intercom aceita até cinco arquivos e exige algum texto.

Pressione **Encaminhar** abaixo da conversa por e-mail para enviar a mensagem a outra pessoa. Ela vai como um novo e-mail, não na conversa original, com a mensagem e os anexos abaixo do seu texto. Remova um anexo com o ×.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮** no canto superior direito tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita respostas também tem **Informações da conversa** e **Abrir no** nesse menu.

Na Caixa de entrada e em uma janela de conversa, as **Informações da conversa** são indicadas por um i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver nela. A mesma mensagem será aberta. O botão Voltar do navegador leva de volta à página de onde a conversa foi aberta.

Se você abrir o perfil de alguém pela conversa, Voltar retorna à mesma conversa e mantém sua posição de leitura.

O botão mostra **Enviando…** assim que você o pressiona. A conversa continua aberta, e sua mensagem aparece no final. Escolha **Cancelar** ao lado de **Aguardando envio** para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para tentar de novo. A resposta enviada continua na conversa mesmo antes de o próprio app sincronizá-la.

Quando você abre a conversa por uma [tarefa](cards.md), a resposta enviada conta para essa tarefa. Um lembrete a devolve para **Aguardando outras pessoas**. Quando sua Machine precisa ler o que a resposta mudou, a tarefa mostra que a resposta foi enviada e que ela está verificando o que falta.

Se você fechar a janela sem enviar, o texto fica salvo para a próxima vez. Se não for possível salvar uma resposta depois que você trocar de conversa, uma mensagem avisa que ela não foi enviada. Abra a conversa original para encontrar o rascunho.

Uma resposta enviada aparece em Atividade como qualquer mensagem sua. Se um **Enviar mais tarde** ou um encaminhamento for salvo, mas não puder entrar na fila de envio, ele fica em uma tarefa para você enviar de lá.

**Responder** aparece apenas onde The Machine pode enviar uma resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo definido na página delas. Sua escolha (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, e familiares ou amigos para você (uma esposa, um pai), são classificados como Pessoal, qualquer que seja o endereço usado para escrever. Sua equipe nunca vê os contatos Pessoais.

## Adicionar alguém

**Nova pessoa**, no topo de Pessoas, ou **+** na barra superior do celular. Informe um nome e, se souber, um e-mail e uma organização. Se já houver alguém parecido no seu Graph, o formulário mostra essa pessoa primeiro, para que você possa abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adiciona permanece na lista mesmo sem mensagens. A primeira mensagem dela será associada ao perfil.

## Editar alguém

**Editar**, no topo da página, permite alterar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e os e-mails da pessoa, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para registrar o que você quiser lembrar. As notas permanecem depois de mesclar perfis. **Salvar** guarda as alterações; **Cancelar** mantém tudo como estava.

No computador, se um nome comprido não couber no cabeçalho de edição, ele termina com reticências. Passe o cursor sobre ele ou confira o campo **Nome** para ver o nome completo.

Os campos de edição usam toda a largura do conteúdo da página. As linhas de telefone e e-mail deixam espaço para o botão de remoção.

Em **Contato**, o link do LinkedIn mostra o perfil público quando disponível. Caso contrário, aparece **Perfil do LinkedIn**. Os dois links abrem o perfil salvo.

Suas alterações permanecem mesmo quando os dados são consultados novamente e depois de **Mesclar** e **Desfazer**. Esvazie um campo para usar novamente o valor encontrado. Se o nome ficar vazio, o nome das mensagens voltará a aparecer.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, uma foto encontrada para a pessoa ou **Remover foto**. Antes de salvar, recorte a foto: arraste para movê-la dentro do círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para diminuir o zoom até a imagem inteira caber. Fotos grandes do celular são reduzidas para você e ficam na posição correta. **Salvar** mostra a nova foto em todos os lugares ao mesmo tempo. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página delas pergunta se são a mesma pessoa, e o topo de Pessoas mostra quantos possíveis duplicados existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** une os dois, incluindo todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados permanentemente. Sua resposta aparece no par por alguns instantes, depois ele sai da lista. A lista desaparece quando não há mais nada para perguntar.

Alguém com um endereço que apenas se parece com um endereço conhecido, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca é suficiente para associar alguém entre domínios diferentes, porque qualquer pessoa pode digitar esse nome. Dois endereços em domínios diferentes só são sugeridos quando algo mais os conecta, como as mesmas pessoas ou um projeto pequeno. Para nomes que só têm o primeiro nome em comum ("Sam" e "Sam Lee"), é preciso que a empresa, o número de telefone ou o perfil do LinkedIn também sejam iguais.

Alguém que use seu nome em um endereço que não é seu nunca será sugerido. Adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando só o primeiro nome coincide entre domínios diferentes, como "Sam" e "Sam Lee", os perfis só são sugeridos se o número de telefone ou o perfil do LinkedIn também for igual.

Quando só o primeiro nome coincide com uma reunião criada a partir de um chat, ou quando o endereço pertence a alguém que você já conhecia e só a pessoa no chat diz que é dela, você será consultado. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente. Eles aparecem como uma pergunta.

**Mesclar todos** mescla todos os pares da lista de uma só vez, exceto aqueles que você marcou como **Não é a mesma**. **Desfazer** desfaz todas as mesclagens logo depois.

Para associar duas pessoas manualmente, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e o outro perfil. A página de um perfil mesclado mostra os motivos em **Mesclado de**, com **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e tudo que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas que envolvem essa pessoa permanecem, mas sem o nome dela. Ela não será adicionada novamente, nem por uma importação nem por uma tarefa de aniversários do Facebook com o nome ou o endereço dela. Não é possível desfazer essa ação.

## E-mails devolvidos

Quando um e-mail enviado para alguém volta, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Novos rascunhos nunca são enviados para esse endereço se outro for conhecido. Se for o único endereço, a tela de envio avisa você, mas ainda será possível enviar.

Um e-mail conta como devolvido quando o servidor diz que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O aviso desaparece quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado para ele é entregue.

Se um filtro ocultar um relatório de entrega, o e-mail ainda será considerado devolvido. O relatório não aparece na Caixa de entrada e não cria uma tarefa nem envia uma notificação.

Quando você escreve para a mesma pessoa em dois endereços pela mesma caixa de e-mail e um deles é devolvido, um follow-up usa o endereço válido e a conversa de e-mail correspondente.
Mesmo que Pessoas não associe os endereços, [um reenvio pode indicar qual endereço usar](follow-ups.md).

## Cargo e foto

Pessoas com um endereço da empresa têm cargo, foto, LinkedIn e cidade consultados como os [dados de organizações](organization-data.md). Em uma Machine hospedada, a consulta usa apenas o nome e o domínio da empresa. Para encontrar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative a opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também interrompe a [pesquisa na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também impede a leitura do site antes da primeira reunião e interrompe a pesquisa na web (veja [Pronta para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre a pessoa, a página também mostra o texto sobre ela, desde quando ocupa o cargo atual e os dois cargos anteriores. Os preparativos também usam essas informações. O texto sobre a pessoa só é usado quando ela não tem uma biografia própria.

Suas conexões recebem mais informações do que já foi consultado: cargo, telefone e fuso horário do Slack; biografia e cidade do X; título e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare, quando o serviço guarda uma. Passe o cursor sobre a linha abaixo do nome para ver de onde veio a informação.

O Outlook adiciona fotos dos colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos de pessoas no WhatsApp e Telegram vêm da sincronização do WhatsApp e da conexão com seus chats do Telegram: até 50 consultas por dia para cada serviço, apenas para pessoas que já estão no seu Graph. Grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tem foto quando você salva a importação ([Rotinas](routines.md)). As fotos ficam na sua Machine.

Em um [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho acompanha o registro compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, e fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre seus, nunca de alguém no seu Graph. Ao pesquisar por você ou adicionar alguém com um dos seus endereços, **Sobre você** será aberto. Uma importação ignora a sua própria linha.

Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seus dados de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, com apenas as palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta: também é preciso haver informações do seu lado, como mensagens suas ou reuniões com essa pessoa. Você não precisa confirmar nada. Se estiver errado, use **Editar** na página da pessoa ou **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas alterações.

A Pesquisa e o chat também encontram pessoas por essa informação. Pergunte, por exemplo, “o que meu contador pediu?”. Se ninguém tiver essa função, a Pesquisa pergunta de quem você está falando, e sua escolha fica salva aqui. Veja [Fazer uma pergunta](keyboard.md#ask-a-question).

## O que sabe sobre alguém

Os fatos sobre uma pessoa ficam na página dela, em **Informações conhecidas**. O Aprendizado guarda os fatos gerais. Use **Adicionar** para salvar mais um com suas palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre** essa pessoa transforma o fato em uma informação geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Quando uma linha está errada, o menu **⋯** permite corrigir na hora: **Editar**, **Remover**, **Não é sobre** essa pessoa ou **Desfazer** para devolver um projeto ao lugar onde estava. São exibidas três linhas. **Mostrar mais** mostra as restantes.

Alguém que sua Machine atualizou hoje aparece com um ponto na lista de Pessoas, e **4 pessoas atualizadas hoje** no topo da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, inicia uma tarefa sobre essa pessoa, organização ou projeto. Em um projeto, **Cuidar disso** transfere o projeto inteiro como um objetivo que sua Machine vai tentar alcançar (veja [Objetivos](dashboard.md)).
