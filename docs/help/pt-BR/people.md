---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: perfil, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 3908f68c3b8eb6cb
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails enviados em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Os campos, marcadores e a importação funcionam da mesma forma nas três listas, e cada uma tem seus próprios filtros: veja [O Graph](graph.md).

Pesquise um nome ou descreva quem você está procurando, como *advogados em Londres*: veja [Pesquisa](graph.md#search).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) é associada à organização, não a uma pessoa, mesmo depois que você escreve para ela.

Alguém aparece na lista quando o nome dessa pessoa chega. Um chat cujo remetente ainda não tem nome fica na Caixa de entrada e aparece em Pessoas quando o nome chega. O nome de um serviço (LinkedIn, Slack) nunca é usado como nome da pessoa.

## Perfil de alguém

O link no topo leva de volta ao lugar de onde você abriu o perfil: **Caixa de entrada**, **Tarefas** ou **Calendário**, ou **Pessoas** se você veio da lista de Pessoas. O funcionamento é o mesmo no computador e no celular.

No início, aparecem a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem com a data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, junto com a origem da informação (Contatos do Google, Google Agenda, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o tipo de contato, Trabalho ou Pessoal, e sua Família ou seu Fleet, com **Ver no Fleet**.
- **Network** (em **Com você**): se nenhuma Machine for encontrada, **Convidar para a The Machine** permite criar um convite. No celular, o botão de convite fica abaixo do status.
- **Documentos**: arquivos do Google Docs e do Word que a pessoa possui ou editou por último, começando pelos mais recentes. Veja [Documentos](docs.md#on-people-and-projects).
- **Também em**: os outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- As **Pessoas** e os **Projetos** dos quais ela faz parte, o que está **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como concluído** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o próprio endereço dela em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou, e a empresa ou o sobrenome da pessoa corresponde.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, abra **Ajuda** e depois **Relatar um bug**.

## Resumo

Algumas linhas curtas no topo do perfil de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com os nomes de todos os envolvidos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e confere cada linha antes. Isso costuma acontecer uma vez por dia, ou em algumas horas quando algo relacionado à pessoa muda, como um novo prazo ou um pedido retirado.

Linhas vagas ficam de fora. Se não houver nada específico para dizer, não há resumo. Cada linha leva à origem da informação: mensagens do mesmo dia compartilham uma data com a quantidade de mensagens e abrem juntas.

**Editar** o resumo para deixá-lo do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** substitui o seu resumo.

Os preparativos para reuniões usam esse resumo, mas só as linhas relacionadas àquela tarefa, de Trabalho ou Pessoal. Ele fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

Cada perfil de pessoa e organização tem uma linha do tempo, começando pelos itens mais recentes: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** exibe as demais. A reunião mostra quem participou, cada pessoa uma vez. As reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são privadas: o Graph da equipe só mostra o que suas regras de compartilhamento permitem. Em um perfil, **Equipe**, acima da linha do tempo, adiciona o que as outras pessoas da equipe compartilharam. Cada item informa quem o compartilhou. **Meus** mostra apenas o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para lê-la. Um chat que aceita respostas abre como o próprio chat, seja pela linha do tempo, pela Pesquisa, pela Caixa de entrada ou por uma tarefa, com o campo de texto na parte inferior. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita respostas abre na conversa, com a mensagem mais recente aberta e as opções **Responder**, **Responder a todos** e **Encaminhar** abaixo. A resposta vai para a mesma conversa, com **Para** e **Assunto** preenchidos.

A conversa por e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no alto da tela. Mensagens antigas ficam recolhidas em uma linha. Toque em uma para abri-la. Mensagens não lidas ficam abertas. Em conversas longas, aparecem a primeira e a última mensagem. Clique em **mais mensagens** para ver as outras. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou em um espaço vazio no cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também pode encontrar essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle pressionado fica destacado por um instante.

Na Caixa de entrada, em telas largas, as Informações da conversa aparecem ao lado da conversa. No celular, abrem em uma tela própria. Role para baixo para ver as seções seguintes.

As Informações da conversa mostram com quem é a conversa, o número ou endereço da pessoa, o canal, **Perfil** e **Nova tarefa**. Abaixo, aparecem as tarefas da conversa (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Os itens com um perfil no Graph abrem a página correspondente. Voltar leva à conversa e às informações que você abriu.

Um grupo, canal ou e-mail enviado a várias pessoas mostra o próprio nome no topo (um canal do Slack aparece como #nome). Grupos do WhatsApp e Telegram mostram a própria foto, se houver. As Informações da conversa listam primeiro as pessoas que escreveram, começando pelas mais recentes, e depois os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abri-la da mesma forma. Em telas largas, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, uma linha na parte inferior explica o motivo.

Em um [canal do Slack ou mensagem direta em grupo](slack.md#what-it-can-send), digite no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Sua mensagem aparece na parte inferior depois que você pressiona **Enviar**.

As mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Outros apps não mostram essas marcas.

Na Caixa de entrada com painéis lado a lado, a conversa por e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** permanece visível à direita, por isso não aparece no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome disponível vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto de quem enviou uma mensagem de chat, em um nome no cabeçalho de um e-mail ou em **Informações da conversa**, ou em uma menção com @ reconhecida por The Machine. Se houver um perfil, ele abre no Graph. Volte para continuar lendo de onde parou.

Se não houver um perfil, o nome abre um menu com o endereço ou número da pessoa, se disponível. **Mensagem** abre uma conversa individual existente da mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** inicia uma tarefa com o nome da pessoa. Pressionar Enter ou Espaço no nome seleciona a primeira ação. Pressione Esc para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e, se não for possível conectar, **Tentar de novo**.

Um chat tem a aparência de um app de mensagens. No topo, aparecem a foto ou as iniciais da pessoa junto com o ícone do app, o nome dela e o app abaixo. A conversa ocupa a tela, com a mensagem mais recente na parte inferior. Role para cima para ver as mensagens anteriores. Digite no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha e o teclado só abre quando você toca no campo.

Os chats permanecem na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando uma nova chegar, selecione **Novas mensagens** para ir até o fim.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista no ponto em que parou.

Uma resposta por e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor já fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se você tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem. A conversa continua acima, com sua foto ao lado da resposta. Os nomes aparecem em uma única linha. Clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar, e também tem **Editar assunto** e **Abrir em janela separada**, que abre a resposta na janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, e você pode **Desfazer** por alguns segundos.

No celular, ou depois de **Abrir em janela separada**, o assunto e as primeiras palavras do e-mail respondido ficam acima do texto. Toque neles para ler o e-mail inteiro. A seta para voltar leva à conversa e mantém o que você escreveu como rascunho no fim dela. Para descartá-lo, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou Intercom, ou no topo de uma resposta por e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela desaparece enquanto você digita. É possível enviar arquivos pelo WhatsApp, Intercom e e-mail. Os outros chats aceitam apenas texto. Cada arquivo aparece acima do campo, com um × para removê-lo.

O WhatsApp aceita um arquivo por mensagem, e o texto digitado aparece abaixo dele. Um e-mail ou uma resposta do Intercom aceita até cinco arquivos e exige algum texto.

Pressione **Encaminhar** abaixo da conversa por e-mail para enviar a mensagem a outra pessoa. Ela será enviada como um novo e-mail, não na conversa, com o e-mail e os anexos abaixo do seu texto. Remova um anexo pelo ×.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar Enviar. O menu **⋮** no canto superior direito tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita respostas também tem **Informações da conversa** e **Abrir no** nesse menu.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** quando a conversa está na Caixa de entrada. A mesma mensagem abre lá. O botão Voltar do navegador leva à página de onde a conversa foi aberta.

Se você abrir o perfil de alguém pela conversa, Voltar leva à mesma conversa e mantém sua posição de leitura.

O botão mostra **Enviando…** assim que você o pressiona. A conversa continua aberta e sua mensagem aparece na parte inferior. Escolha **Cancelar** ao lado de **Aguardando envio** para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para tentar de novo. Uma resposta enviada continua na conversa mesmo antes de o próprio app sincronizá-la.

Quando você abre a conversa por uma [tarefa](cards.md), a resposta enviada conta para essa tarefa. Um lembrete a devolve para **Aguardando outras pessoas**. Quando sua Machine precisa ler o que aconteceu com a resposta, a tarefa mostra que ela foi enviada e que a verificação do que falta está em andamento.

Se você fechar a janela sem enviar, seu texto fica salvo para a próxima vez. Se não for possível salvar a resposta depois que você trocar de conversa, uma notificação informa que ela não foi enviada. Abra a conversa original para encontrar o rascunho.

Uma resposta enviada aparece em Atividade, como qualquer mensagem que você envia. Se **Enviar mais tarde** ou um encaminhamento foi salvo, mas não pôde ser colocado na fila, ele fica em uma tarefa para você enviar por lá.

**Responder** aparece apenas quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo definido no perfil. Sua escolha (**Editar**) tem prioridade. Caso contrário, pessoas da sua Família e seus Amigos, além de familiares ou amigos seus (como esposa ou pai), são classificadas como Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca tem acesso aos contatos Pessoais.

## Adicionar alguém

**Nova pessoa**, no topo de Pessoas, ou **+** na barra superior do celular. Informe o nome e, se tiver, o e-mail e a organização. Se já houver alguém parecido no Graph, o formulário mostra essa pessoa primeiro para você poder abrir o perfil existente. **Adicionar** abre o novo perfil.

A pessoa que você adicionar continuará na lista mesmo sem mensagens. A primeira mensagem será associada a ela.

## Editar alguém

**Editar**, no topo do perfil, permite alterar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e e-mails, o tipo de relação e se a pessoa é de Trabalho ou Pessoal. O campo **Notas** serve para anotar o que você quiser lembrar. As notas permanecem mesmo depois de mesclar perfis. **Salvar** mantém as alterações; **Cancelar** descarta as alterações.

No computador, se um nome longo não couber no cabeçalho de edição, ele termina com reticências. Passe o cursor sobre o nome ou confira o campo **Nome** para vê-lo por inteiro.

Os campos de edição ocupam toda a largura do conteúdo da página. As linhas de telefone e e-mail deixam espaço para o botão de remoção.

Em **Contato**, o link do LinkedIn mostra o perfil público, se disponível. Caso contrário, aparece **Perfil do LinkedIn**. Nos dois casos, o link abre o perfil salvo.

Suas alterações são mantidas, inclusive quando os dados são consultados novamente e quando você usa **Mesclar** e **Desfazer**. Apague um campo para voltar a usar o valor encontrado. Se apagar o nome, volta a aparecer o nome das mensagens.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, uma das fotos encontradas para a pessoa ou **Remover foto**. Antes de salvar, ajuste o corte: arraste a imagem para movê-la no círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para afastar o zoom até a foto inteira caber. Fotos grandes do celular são reduzidas e ajustadas automaticamente para ficarem na posição certa. **Salvar** atualiza a foto em todos os lugares de uma só vez. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, o perfil pergunta se elas são a mesma pessoa, e o topo da lista de Pessoas mostra quantos possíveis perfis duplicados há. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** combina os dois, incluindo mensagens, notas, relações e projetos. **Não é a mesma** mantém os perfis separados. Sua resposta aparece no par por um instante, e depois ele sai da lista. A lista desaparece quando não há mais nada para verificar.

Alguém com um endereço que apenas se parece com um que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma relação a essa pessoa.

Um nome, por si só, nunca basta para associar pessoas de domínios diferentes, pois qualquer um pode usar o mesmo nome. Dois endereços de domínios diferentes só são sugeridos quando há outro vínculo entre eles, como pessoas em comum ou um projeto pequeno. Para associar apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso haver a mesma empresa, o mesmo telefone ou o mesmo perfil do LinkedIn.

Alguém que use seu nome em um endereço que não seja seu nunca é sugerido. Adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando só o primeiro nome corresponde em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo telefone ou perfil do LinkedIn.

Se só o primeiro nome corresponder a alguém de uma reunião marcada por um chat, ou se o endereço pertencer a alguém que você já conhecia e só a pessoa no chat disser que é dela, você será perguntado. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e alguém com quem você conversa por motivos pessoais, mesmo que tenham apenas um nome em comum, não são associados automaticamente. Eles aparecem como uma pergunta.

**Mesclar todos** combina de uma só vez todos os pares da lista, exceto os que você marcou como **Não é a mesma**. **Desfazer** logo depois separa todos eles novamente.

Para associar duas pessoas por conta própria, abra o perfil de uma delas, depois **⋯**, **Mesma pessoa que…** e escolha a outra. O perfil de alguém associado mostra o motivo em **Associado a partir de**, com **Desfazer** para separar os perfis.

## Excluir alguém permanentemente

No perfil da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens que só vocês trocaram e as notas sobre ela.

As tarefas relacionadas à pessoa continuam, mas o nome dela é removido. Ela não será adicionada de novo, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mails devolvidos

Quando um e-mail enviado a alguém é devolvido, o endereço aparece como **Devolvido**, com a data. Se houver outro endereço, ele aparece primeiro. Novos rascunhos nunca são enviados para o endereço devolvido quando outro endereço é conhecido. Se for o único endereço, a tela de envio avisa você, mas ainda é possível enviar.

Um e-mail é considerado devolvido quando o servidor informa que o endereço não existe ou depois de três falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve usando esse endereço ou quando um e-mail enviado para ele chega ao destino.

Se um filtro ocultar um aviso de entrega, o e-mail ainda será considerado devolvido. O aviso não aparece na Caixa de entrada, não cria uma tarefa nem envia uma notificação.

Se você escreveu para a mesma pessoa em dois endereços pela mesma caixa de correio e um deles for devolvido, um follow-up usa o endereço que funciona e a conversa de e-mail correspondente.
Mesmo que Pessoas não associe os endereços, [ao reenviar, você pode ver qual endereço usar](follow-ups.md).

## Cargo e foto

Pessoas com um endereço de e-mail corporativo recebem um cargo, uma foto, dados do LinkedIn e a cidade, consultados como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta usa apenas o nome e o domínio da empresa. Para encontrar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na Web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a leitura do site antes de uma primeira reunião e a pesquisa na Web (veja [Preparativos para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações, o perfil da pessoa também mostra a descrição, quando ela começou no cargo atual e os dois cargos anteriores. Os preparativos também usam essas informações, mas só mostram a descrição quando a pessoa não tem uma biografia própria.

Suas conexões recebem mais informações do que já leram: cargo, telefone e fuso horário do Slack; biografia e localização do X; título e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare, quando o próprio Salesflare a mantém. Passe o cursor sobre a linha abaixo do nome para ver a origem.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos de perfil do WhatsApp e do Telegram chegam pela sincronização do WhatsApp e pela conexão dos seus chats do Telegram: até 50 consultas por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Os grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto de perfil de alguém sem foto quando você a salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma pequena cópia de uma foto de trabalho acompanha o perfil compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre seus e nunca correspondem a alguém no Graph. Se você pesquisar por si mesmo ou adicionar uma pessoa com um dos seus endereços, será aberto **Sobre você**. Uma importação ignora sua própria linha.

Sobre você mostra seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar suas informações de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa é para você

As relações que sua Machine identifica nas mensagens aparecem no perfil da pessoa, em **Para você**, apenas com as palavras que indicam a relação, como um cargo. Dizer que alguém é seu contador ou cliente não basta: também é preciso haver informações do seu lado, como suas mensagens ou reuniões com essa pessoa. Nada fica aguardando sua confirmação. Se algo estiver errado, **Editar** no perfil corrige a informação, ou use **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas edições.

A Pesquisa e o chat também encontram pessoas com base nessa informação. Por exemplo, pergunte: “o que meu contador pediu?”. Se ninguém ainda tiver essa relação, a Pesquisa pergunta quem é. A pessoa que você escolher fica registrada aqui. Veja [Fazer uma pergunta](keyboard.md#ask-a-question).

## O que se sabe sobre alguém

Os fatos sobre uma pessoa ficam no perfil dela, em **Conhecido sobre**. O Aprendizado mantém as informações gerais. **Adicionar** permite incluir outro fato com suas próprias palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre** transforma o fato novamente em uma informação geral, em **Aprendizado**, **Fatos**.
- **Remover** apaga o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine mudou ou aprendeu sobre ela: uma relação, onde alguém trabalha, como duas pessoas se relacionam, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma linha estiver errada, o menu **⋯** permite corrigir ali mesmo: **Editar**, **Remover**, **Não é sobre** ou **Desfazer** para devolver um projeto ao lugar anterior. Três linhas ficam visíveis. **Mostrar mais** exibe as outras.

Uma pessoa cujo perfil sua Machine atualizou hoje aparece com um ponto na lista de Pessoas, e **4 pessoas atualizadas hoje**, no topo da lista, mostra os nomes. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, inicia uma tarefa sobre ela. Em um projeto, **Cuidar disso** transforma o projeto inteiro em um objetivo que sua Machine vai tentar alcançar (veja [Objetivos](dashboard.md)).
