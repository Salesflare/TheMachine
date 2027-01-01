---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você tem contato: páginas, resumos e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/people/departures.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2e73fb79d8a2d995
---
Todas as pessoas com quem você tem contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails enviados em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Pesquise um nome ou descreva quem você está procurando, como *advogados em Londres*: veja [Pesquisa](graph.md#search).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome da própria loja) fica associada à organização, não a uma pessoa, mesmo depois que você escreve para ela.

Alguém aparece na lista assim que o nome é identificado. Um chat cujo remetente ainda não tem nome fica na Caixa de entrada e aparece em Pessoas quando o nome chega. O nome usado pelo próprio serviço (LinkedIn, Slack) nunca é usado como nome da pessoa.

## Página de alguém

O link no topo leva de volta ao lugar de onde você abriu a página: **Caixa de entrada**, **Tarefas** ou **Calendário**, ou **Pessoas**, se você veio da lista Pessoas. É igual no computador e no celular.

A página começa com a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem com a data. Passe o cursor sobre a data para ver o dia exato. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. Se houver mais de três números de telefone, **Mostrar todas** exibe os demais. O **Aniversário** também aparece aqui, junto com a origem (Contatos do Google, Google Agenda, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal, e se faz parte da sua família ou Fleet, com **Ver no Fleet**.
- **Network** (em **Com você**): se nenhuma Machine for encontrada, **Convidar para a The Machine** permite preparar um convite. No celular, o botão de convite fica abaixo do status.
- **Documentos**: arquivos e links que vocês enviaram um ao outro, além de documentos e notas da pessoa ou sobre ela, dos mais recentes aos mais antigos. Veja [Documentos](docs.md#on-people-and-projects).
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Não vai acontecer**, e tarefas abertas da pessoa ou sobre ela; uma tarefa adiada mostra quando volta) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o próprio endereço em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou e o sobrenome ou a empresa corresponde.

Se aparecer a mensagem **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, abra **Ajuda** e depois **Relatar um bug**.

## Resumo

Algumas linhas curtas no topo da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todos os envolvidos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Normalmente, isso acontece uma vez por dia; quando algo muda, como um novo prazo ou a retirada de um pedido, o resumo é atualizado em algumas horas.

Uma linha vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada linha leva à fonte. Mensagens de um mesmo dia compartilham uma data, que mostra a quantidade de mensagens e pode ser aberta.

Use **Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

Os preparativos para reuniões usam o resumo, mas só as linhas relacionadas à área daquela tarefa (Trabalho ou Pessoal). Ele fica na sua Machine. Sua equipe nunca vê o resumo.

## Linha do tempo

Toda página de pessoa ou organização tem uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** mostra as outras. Uma reunião mostra quem participou, cada pessoa uma só vez. Se tiver notas ou uma transcrição, aparece **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que as regras de compartilhamento permitem. Em uma página, **Equipe**, acima da linha do tempo, inclui o que os colegas compartilharam. Cada item indica quem compartilhou. **Meus** mostra apenas o que é seu.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que aceita respostas abre como o próprio chat, pela linha do tempo, pela Pesquisa, pela Caixa de entrada ou por uma tarefa, com o campo de texto na parte inferior. Uma resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita respostas abre como uma conversa, com a mensagem mais recente aberta. As opções **Responder**, **Responder a todos** e **Encaminhar** ficam abaixo. A resposta vai para a mesma conversa, com os campos **Para** e **Assunto** preenchidos.

Uma conversa por e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no topo da tela. As mensagens antigas ficam recolhidas em uma linha. Toque em uma para abri-la. As mensagens não lidas ficam abertas. Em conversas longas, a primeira e a última mensagem são exibidas. Clique em **mais mensagens** para ver as outras. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou em um espaço vazio no cabeçalho do chat ou e-mail para abrir **Informações da conversa**. Você também encontra essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, só o controle que você pressionar fica destacado por alguns instantes.

Na Caixa de entrada, em uma tela larga, as informações da conversa aparecem ao lado dela. No celular, abrem em uma tela separada. Role para baixo para ver as seções seguintes.

As informações da conversa mostram com quem você está falando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo, ficam as tarefas (com **Mostrar feitas** para as concluídas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Entradas com um perfil no Graph abrem a própria página. Voltar leva à conversa e às informações que você abriu.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o próprio nome no topo (um canal do Slack aparece como #nome). Grupos do WhatsApp e Telegram mostram a própria foto, se houver. As informações da conversa listam primeiro as pessoas que escreveram, começando pelas mais recentes, e depois os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abri-la do mesmo jeito. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, uma linha na parte inferior explica o motivo.

Em um [canal do Slack ou uma mensagem direta em grupo](slack.md#what-it-can-send), digite na caixa para enviar uma mensagem na conversa ou escolha **Responder na thread** em uma mensagem. Uma resposta a uma mensagem na thread começa nela. Feche a resposta na thread com **×** para voltar à conversa. Depois que você pressionar **Enviar**, sua mensagem aparecerá no fim da conversa ou na thread.

As mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Outros apps não mostram essas marcas.

Na Caixa de entrada com painéis lado a lado, a conversa por e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** continua visível à direita, então ela não aparece no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome vier do trecho do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto de quem enviou uma mensagem de chat, em um nome no cabeçalho do e-mail ou em **Informações da conversa**, ou em uma menção com @ que The Machine reconheça. Se houver um perfil, ele será aberto no Graph. Volte para continuar lendo de onde parou.

Se não houver um perfil, o nome abre um menu com o endereço ou número da pessoa, se houver. **Mensagem** abre uma conversa individual existente na mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** cria uma tarefa com o nome da pessoa. Pressione Enter ou Espaço sobre o nome para selecionar a primeira ação. Pressione Escape para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e, se não for possível acessá-la, com **Tentar de novo**.

Um chat se parece com um app de mensagens. No topo, aparecem a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte inferior. Role para cima para ver as mensagens antigas. Digite no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para inserir uma nova linha. No celular, Enter insere uma nova linha, e o teclado só abre quando você toca no campo.

Os chats ficam na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando chegar uma nova, selecione **Novas mensagens** para ir até o fim.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista de onde saiu.

Uma resposta por e-mail se parece com a do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor já fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se você tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do texto.

Todos os destinatários do e-mail são mantidos, seja qual for a quantidade. Um e-mail pode ser enviado para até 500 pessoas. Se houver mais destinatários, The Machine avisa quando você envia, e o e-mail não é enviado.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa ainda acima e sua foto ao lado. Os nomes aparecem em uma linha. Clique nela para mudar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar e inclui **Editar assunto** e **Abrir em janela separada**, que abre a resposta na janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular ou depois de **Abrir em janela separada**, o assunto e as primeiras palavras do e-mail respondido aparecem acima do texto. Toque neles para ler o e-mail inteiro. A seta para voltar retorna à conversa e mantém o texto como rascunho no final. Para descartá-lo, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe de papel: dentro do campo do WhatsApp ou Intercom, ou no topo da resposta por e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai do caminho enquanto você digita. Os arquivos são enviados pelo WhatsApp, Intercom e e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo.

O WhatsApp aceita um arquivo por mensagem, e o texto que você digitar aparece abaixo dele. Uma resposta por e-mail ou Intercom aceita até cinco arquivos e precisa ter algum texto.

Pressione **Encaminhar** abaixo da conversa por e-mail para enviá-la a outra pessoa. Ela será enviada como um novo e-mail, fora da conversa, com o e-mail e seus anexos abaixo do texto. Remova um anexo com o ×.

Pressione o brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Ele substitui o texto que você digitou. **Desfazer** recupera o texto anterior. Nada é enviado até você pressionar enviar. O menu **⋮**, no canto superior direito, tem **Informações da conversa**, **Abrir em** para abrir no app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita resposta também tem **Informações da conversa** e **Abrir em** nesse menu.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver nela. A mesma mensagem será aberta. O botão Voltar do navegador retorna à página de onde a conversa veio.

Se você abrir o perfil de alguém pela conversa, Voltar retorna à mesma conversa e mantém sua posição de leitura.

O botão mostra **Enviando…** assim que você o pressiona. A conversa continua aberta e sua mensagem aparece na parte inferior. Escolha **Cancelar**, ao lado de **Aguardando envio**, para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para tentar de novo. A resposta enviada continua na conversa mesmo antes de o próprio app sincronizá-la.

Quando você abre a conversa a partir de uma [tarefa](cards.md), a resposta enviada conta para essa tarefa. Um lembrete devolve a tarefa para **Aguardando outras pessoas**. Quando sua Machine precisa ler o que a resposta fez, a tarefa mostra que a resposta foi enviada e que ela está verificando o que falta.

Se você fechar a janela sem enviar, seu texto ficará salvo para a próxima vez, em um e-mail com as pessoas, o assunto e o campo **De** que você alterou. Se não for possível salvar uma resposta depois que você trocar de conversa, um aviso informa que ela não foi enviada. Abra a conversa original para encontrar o rascunho novamente.

Uma resposta enviada aparece em Atividade como qualquer mensagem sua. Se **Enviar mais tarde** ou um encaminhamento foi salvo, mas não pôde entrar na fila de envio, ele fica em uma tarefa para que você possa enviá-lo por lá.

**Responder** aparece apenas onde The Machine pode enviar uma resposta. Reuniões, notificações e mensagens compartilhadas pelos colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo indicado na página de cada uma. A opção que você escolhe (**Editar**) tem prioridade. Caso contrário, familiares e amigos, e as pessoas que são da sua família ou amigas (como esposa ou pai), ficam como contatos Pessoais, seja qual for o endereço usado para escrever. Sua equipe nunca vê os contatos Pessoais.

## Adicionar alguém

**Nova pessoa**, no topo de Pessoas, ou **+**, na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se já houver alguém parecido no Graph, essa pessoa aparece primeiro no formulário para você abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adicionar continua na lista, mesmo que ainda não tenha mensagens. A primeira mensagem será associada a ela.

## Editar alguém

**Editar**, no topo da página, permite mudar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e os e-mails da pessoa, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você anotar o que quiser lembrar. As notas são mantidas ao mesclar pessoas. **Salvar** guarda as alterações. **Cancelar** descarta as alterações.

No computador, se o nome for longo demais para caber no cabeçalho de edição, ele termina com reticências. Passe o cursor sobre ele ou confira o campo **Nome** para ver o nome completo.

Os campos de edição ocupam toda a largura do conteúdo da página. **Editar** lista todos os números de telefone da página, cada um com a indicação de sua origem. Remover um número remove apenas aquele; adicionar um não altera os demais.

Em **Contato**, o link do LinkedIn mostra o identificador público da pessoa, se houver. Caso contrário, aparece **Perfil do LinkedIn**. Ambos abrem o perfil salvo.

Suas alterações continuam salvas, mesmo quando os dados são consultados de novo e depois de usar **Mesclar** e **Desfazer**. Apague um campo para usar novamente o valor consultado. Se você puder pressionar um dado para ver sua fonte, um valor encontrado que você apagar continuará oculto. Se apagar o nome, o nome das mensagens voltará a aparecer.

Para mudar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma imagem encontrada para a pessoa ou escolha **Remover foto**. Antes de salvar, corte a imagem: arraste para reposicioná-la no círculo e ajuste o zoom com o controle deslizante, a roda do mouse ou um gesto de pinça. Diminua o zoom até a imagem inteira caber. Fotos grandes do celular são reduzidas automaticamente e ficam na posição correta. **Salvar** atualiza a foto em todos os lugares na hora. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se elas são a mesma pessoa, e no topo de Pessoas aparece a quantidade de possíveis duplicatas. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** combina os perfis e mantém todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados. Sua resposta aparece no par por alguns instantes, e depois ele sai da lista. A lista desaparece quando não houver mais nada para perguntar.

Alguém com um endereço parecido com um que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome, por si só, nunca basta para associar pessoas de domínios diferentes, pois qualquer um pode digitar o mesmo nome. Dois endereços em domínios diferentes só são sugeridos quando algo mais os relaciona, como pessoas em comum ou um projeto pequeno. Para associar nomes que só têm o primeiro nome em comum ("Sam" e "Sam Lee"), é preciso mais: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que usa seu nome em um endereço que não é seu nunca é sugerido como você. Adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando dois nomes em domínios diferentes têm apenas o primeiro nome em comum, como "Sam" e "Sam Lee", eles só são sugeridos se também tiverem o mesmo número de telefone ou perfil do LinkedIn.

Se apenas o primeiro nome coincidir com o de alguém em uma reunião marcada por um chat, ou se o endereço pertencer a alguém que você já conhecia e só a pessoa no chat disser que é dela, você será consultado. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou o de uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente. Eles aparecem como uma pergunta.

**Mesclar todos** combina todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. Use **Desfazer** logo depois para separá-los novamente.

Para mesclar duas pessoas, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e a outra pessoa. Na página da pessoa mesclada, **Mesclada de** mostra os perfis de origem. Use **Desfazer** para separá-los novamente. Cada perfil recupera os números, as notas e os detalhes que você escreveu nele antes.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯, escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e tudo o que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens trocadas somente entre vocês e as notas sobre ela.

As tarefas que envolvem essa pessoa continuam, mas sem o nome dela. Ela não será adicionada de novo, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Essa ação não pode ser desfeita.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Novos rascunhos nunca são enviados para esse endereço quando outro é conhecido. Se for o único endereço, a tela de envio avisa, mas você ainda pode enviar.

Um e-mail conta como devolvido quando o servidor de e-mail diz que o endereço não existe ou depois de três falhas temporárias em uma semana. O aviso é removido quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado para ele é entregue.

Se um filtro ocultar um aviso de entrega, o e-mail ainda conta como devolvido. O aviso não aparece na Caixa de entrada, não cria uma tarefa nem envia uma notificação.

Se você escreveu para a mesma pessoa em dois endereços da mesma caixa de e-mail e um deles foi devolvido, um follow-up usa o endereço que funciona e a conversa por e-mail correspondente. Mesmo que Pessoas não associe os endereços, [uma tentativa de reenvio pode indicar qual endereço usar](follow-ups.md).

## Saiu de uma organização

Esse recurso está em fase de testes, então talvez você ainda não o veja. Quando a resposta automática de alguém informa que a pessoa não trabalha mais na organização, a página mostra isso abaixo do nome: **Saiu da Oak Ltd, último dia em 12 de dez.** Pressione a mensagem para ver a fonte e ler a resposta, ou para indicar **Não está certo**. Se a resposta indicar outra pessoa para você contatar, o nome dela aparece como link ao lado.

Um e-mail que você está prestes a enviar para esse endereço mostra a mesma mensagem: na tarefa, acima do e-mail na tela de envio e em uma resposta, se a pessoa saiu da organização depois que recebeu a mensagem. Você ainda pode enviar o e-mail. Um novo rascunho será enviado para o endereço mais recente da pessoa depois que ela escrever por ele. Uma conversa que você já tem mantém o endereço original.

Férias e licenças não contam e nunca criam uma tarefa. A mensagem desaparece quando a pessoa escreve novamente por esse endereço.

## Cargo e foto

Pessoas com um endereço de empresa podem ter o cargo, a foto, o LinkedIn e a cidade consultados, como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta usa apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o próprio endereço. Desative a opção em **Configurações**, em Segurança: **Buscar contatos de trabalho**.

Essa opção também desativa a consulta ao site e a pesquisa na web antes de uma primeira reunião (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre a pessoa, a página também mostra a descrição, há quanto tempo ela está no cargo atual e os dois cargos anteriores. Os preparativos também usam essas informações, mas só mostram a descrição quando a pessoa não tem uma biografia própria.

Suas conexões podem trazer mais informações que já foram lidas: cargo, telefone e fuso horário do Slack; biografia e localização do X; título e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e foto do contato do Salesflare, se o serviço tiver uma. Passe o cursor sobre a linha abaixo do nome para ver a fonte.

## Como você sabe disso?

Toque em um detalhe na página da pessoa: nome, cargo, local, aniversário ou endereço. Para telefone, e-mail ou link, toque na palavra que aparece antes. No computador, uma linha abaixo indica que o item pode ser pressionado. Uma linha mostra de onde veio, quem mais informa esse dado e qual era o valor anterior.

**Todas as fontes** lista cada valor uma vez e mostra quem o informa. **Ler** abre a mensagem em que o valor foi encontrado. Quando duas fontes discordam e não há como resolver a diferença, ambas aparecem com suas fontes. Pressione o valor correto.

**Não está certo** remove um valor permanentemente, mesmo que outra fonte o repita. Ainda pode aparecer um valor novo, mas não um cargo, uma organização ou uma localização anterior. Pressione **Editar** e depois **Todas as fontes** para ver esses dados. **Desfazer** ou digitar o valor em **Editar** faz com que ele volte. Isso também funciona na página de uma organização.

A assinatura nos e-mails da própria pessoa preenche o cargo, os telefones, o site, o LinkedIn e o endereço. The Machine lê até 250 assinaturas por mês, começando pelas pessoas mais próximas. A assinatura mais recente é usada, e o que você digitou prevalece. Informações que os colegas têm em comum, como o endereço e o telefone principal do escritório, aparecem na página da organização.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos de perfil do WhatsApp e Telegram vêm da sincronização do WhatsApp e da conexão com seus chats do Telegram: até 50 consultas por dia em cada serviço, apenas para pessoas que já estejam no Graph. Grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto de perfil de alguém que ainda não tem uma quando você a salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena de uma foto de trabalho acompanha o perfil compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre seus e nunca pertencem a alguém no Graph. Se você pesquisar por si ou adicionar alguém usando um dos seus endereços, **Sobre você** será aberto. Uma importação ignora sua própria linha.

Sobre você lista seus endereços e informa a origem de cada um. Altere-os em **Configurações**, em Conta. Para enviar seus dados de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, apenas com as palavras que indicam a função, como um cargo. Alguém dizer que é seu contador ou cliente não basta. Também é necessário algo seu, como mensagens ou reuniões com essa pessoa. Não é preciso confirmar nada. Se estiver errado, use **Editar** na página ou **⋯** na linha em **Mudanças recentes**. The Machine aprende com suas alterações.

A pesquisa e o chat também encontram pessoas por essa informação. Pergunte, por exemplo: “o que meu contador pediu?”. Se ninguém tiver essa função, a Pesquisa pergunta quem é, e a pessoa que você escolher fica registrada aqui. Veja [Fazer uma pergunta](keyboard.md#ask-a-question).

## O que se sabe sobre alguém

As informações sobre a pessoa ficam na página dela, em **Informações conhecidas**. O aprendizado guarda as informações gerais. **Adicionar** salva mais uma informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera o texto ali mesmo.
- **Não é sobre essa pessoa** transforma a informação novamente em uma informação geral, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

O que você corrigir continuará corrigido. Abaixo de cada informação aparece a fonte. Pressione **Das suas notas** para alterá-la.

Esse recurso está em fase de testes, então talvez você ainda não o veja. Saúde e alimentação aparecem primeiro. As instruções para escrever para a pessoa ficam em um grupo separado, **Quando você escrever para**. Quando duas informações não podem ser verdadeiras ao mesmo tempo, a segunda aparece abaixo da primeira. Pressione **Manter o primeiro**, **Usar este** ou **Os dois estão certos**.

O número de uma conta bancária fica em **Contato**, em **Banco**. Só os últimos dígitos aparecem, e **Copiar** copia o número completo. Para remover um número incorreto, escolha **⋯** e **Remover**.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou descobriu sobre ela: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança no projeto. Cada linha mostra a data e a fonte. Toque na fonte para ler a mensagem.

Se uma linha estiver errada, use **⋯** para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre essa pessoa** ou **Desfazer** para devolver um projeto ao lugar anterior. Três linhas aparecem de início. **Mostrar mais** exibe as outras.

Uma pessoa atualizada hoje pela sua Machine tem um pequeno ponto na lista Pessoas, e **4 pessoas atualizadas hoje** aparece no topo da lista com os nomes. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela. Em um projeto, **Cuidar disso** transforma o projeto inteiro em um objetivo que sua Machine vai buscar (veja [Objetivos](dashboard.md)).
