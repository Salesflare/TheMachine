---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: a página, o resumo e a linha do tempo de cada uma, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: eb342b5dd8aba342
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros envios não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente ou o nome de uma loja) é associada à organização, não a uma pessoa, mesmo depois que você escreve para ela.

Alguém aparece na lista quando o nome é identificado. Um chat cujo remetente ainda não tem nome fica na Caixa de entrada e entra em Pessoas quando o nome chega. O nome do próprio serviço (LinkedIn, Slack) nunca é usado como nome da pessoa.

## Página de alguém

Use **‹ Caixa de entrada** para voltar à conversa de onde você abriu a página. Caso contrário, **‹ Pessoas** leva à lista de pessoas. O mesmo link aparece no computador e no celular.

A página começa com a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversa diária · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Para contatos mais antigos, aparece a data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, junto com a origem da informação (contatos do Google, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal, e a Família ou Fleet à qual pertence, com **Ver no Fleet**.
- **Network** (em **Com você**): se nenhuma Machine for encontrada, **Convidar para a The Machine** permite criar um convite. No celular, o botão de convite fica abaixo do status.
- **Documentos**: arquivos do Google Docs e Word de que a pessoa é proprietária ou que editou por último, do mais recente para o mais antigo. Veja [Documentos](docs.md#on-people-and-projects).
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que são da mesma pessoa, como um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou, e a empresa ou o sobrenome dessa pessoa corresponde.

Se aparecer a mensagem **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, abra **Ajuda** e depois **Relatar um bug**.

## Resumo

Algumas frases curtas no início da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com os nomes de todas as pessoas envolvidas. The Machine atualiza o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada frase antes. Geralmente, uma vez por dia. Se algo mudar, como um novo prazo ou um pedido retirado, o resumo é atualizado em poucas horas.

Uma frase vaga fica de fora. Se não houver nada específico para dizer, não haverá resumo. Cada frase leva à fonte. Mensagens do mesmo dia compartilham uma data com a quantidade de mensagens, e podem ser abertas juntas.

Use **Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** substitui seu texto pelo dela.

As preparações para reuniões usam o resumo, mas só as frases relacionadas ao lado daquela tarefa (Trabalho ou Pessoal). O resumo fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

Toda página de pessoa e organização tem uma linha do tempo, da atividade mais recente para a mais antiga: e-mails, reuniões e seus resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, da mais próxima para a mais distante. **Mostrar todos os próximos** mostra as demais. A reunião mostra quem participou, cada pessoa uma única vez. Reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas. O Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da linha do tempo, adiciona o que os colegas compartilharam, indicando quem compartilhou cada item. **Meus** mostra apenas o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para lê-la. Um chat com opção de resposta abre como o próprio chat, seja pela linha do tempo, pela Busca, pela Caixa de entrada ou por uma tarefa. A caixa para digitar fica na parte de baixo. A resposta é enviada para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail com opção de resposta abre na conversa, com a mensagem mais recente aberta. As opções **Responder**, **Responder a todos** e **Encaminhar** aparecem abaixo. A resposta vai para a mesma conversa, com **Para** e **Assunto** preenchidos.

O assunto do e-mail aparece em destaque no topo, e cada mensagem é exibida em um cartão, com a mais recente no alto da tela. As mensagens mais antigas ficam recolhidas em uma linha. Toque em uma delas para abrir. Mensagens não lidas ficam abertas. Em conversas longas, a primeira e a última mensagem aparecem. Clique em **mais mensagens** para ver as outras. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou em um espaço vazio do cabeçalho do chat ou do e-mail para abrir **Informações da conversa**. Você também encontra essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle pressionado recebe um breve destaque.

Na Caixa de entrada, em uma tela grande, as informações da conversa abrem ao lado dela. No celular, abrem em uma tela própria. Role para baixo para ver as seções seguintes.

As informações da conversa mostram com quem você está conversando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo aparecem as tarefas da conversa (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Os itens com um perfil no Graph abrem a página correspondente. Voltar leva à conversa e às informações que você abriu.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o próprio nome no topo (um canal do Slack aparece como #nome). Grupos do WhatsApp e Telegram mostram a própria foto, se disponível. As informações da conversa listam primeiro as pessoas que escreveram, da mais recente para a mais antiga, depois os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abri-la da mesma forma. Em uma tela grande, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, uma mensagem na parte de baixo explica o motivo.

Em um [canal do Slack ou DM em grupo](slack.md#what-it-can-send), digite na caixa para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Sua mensagem aparece na parte de baixo depois que você pressiona **Enviar**.

As mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Outros apps não mostram essas marcas.

Na Caixa de entrada lado a lado, a conversa de e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** continua visível à direita, então você não vai encontrá-la no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome disponível vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto do remetente acima de uma mensagem de chat, em um nome no cabeçalho do e-mail ou em **Informações da conversa**, ou em uma menção com @ que The Machine reconheça. Se houver um perfil, ele abre no Graph. Volte para continuar lendo de onde parou.

Se não houver um perfil, o nome abre um menu com o endereço ou número da pessoa, quando disponível. **Mensagem** abre uma conversa individual existente da mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** cria uma tarefa com o nome da pessoa. Pressionar Enter ou Espaço no nome seleciona a primeira ação. Pressione Escape para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e **Tentar de novo** se ela não puder ser acessada.

Um chat tem a aparência de um app de mensagens. No topo, aparecem a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte de baixo. Role para cima para ver as mais antigas. Digite no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha, e o teclado só abre quando você toca no campo.

Os chats permanecem na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando uma nova chegar, selecione **Novas mensagens** para ir para o fim.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista de onde você saiu.

Uma resposta de e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Se tiver mais de um endereço, escolha **De**. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, ficam abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os nomes aparecem em uma linha. Clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar, e inclui **Editar assunto** e **Abrir em janela separada**, que abre a resposta na janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o texto como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular, ou depois de **Abrir em janela separada**, a seta para voltar leva à conversa e mantém o texto como rascunho no fim dela. Para descartá-lo, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou do Intercom, ou no topo de uma resposta de e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai do caminho enquanto você digita. É possível enviar arquivos pelo WhatsApp, Intercom e e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece sobre a caixa, com um × para removê-lo.

O WhatsApp aceita um arquivo por mensagem, e o texto que você digitar fica abaixo dele. Um e-mail ou uma resposta do Intercom aceita até cinco arquivos e precisa ter algum texto.

Pressione **Encaminhar** abaixo da conversa de e-mail para enviar a outra pessoa. O e-mail é enviado como uma nova mensagem, fora da conversa, com o e-mail e os anexos abaixo do seu texto. Remova um anexo com o ×.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar Enviar. O menu **⋮**, no canto superior direito, inclui **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem sem opção de resposta também tem **Informações da conversa** e **Abrir no** nesse menu.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um ícone de i circulado. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver lá. A mesma mensagem abre na Caixa de entrada. O botão Voltar do navegador leva à página de onde você abriu a conversa.

Se você abrir o perfil de alguém pela conversa, Voltar leva à mesma conversa e mantém sua posição de leitura.

O botão mostra **Enviando…** assim que você o pressiona. A conversa continua aberta e sua mensagem aparece na parte de baixo. Escolha **Cancelar**, ao lado de **Aguardando envio**, para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para tentar de novo. A resposta enviada continua na conversa mesmo antes de o próprio app sincronizá-la.

Quando você abre a conversa por uma [tarefa](cards.md), a resposta enviada conta para essa tarefa. Um lembrete muda o status para **Aguardando outras pessoas**. Quando sua Machine precisa ler o que aconteceu com a resposta, a tarefa mostra que ela foi enviada e que está verificando o que falta.

Se você fechar a janela sem enviar, o texto fica salvo para a próxima vez. Se não for possível salvar uma resposta depois que você trocar de conversa, uma mensagem avisa que ela não foi enviada. Abra a conversa original para encontrar o rascunho.

Uma resposta enviada aparece em Atividade como qualquer mensagem que você enviar. Se uma mensagem com **Enviar mais tarde** ou um encaminhamento tiver sido salvo, mas não puder ser colocado na fila, ele fica em uma tarefa para você enviar por lá.

**Responder** aparece apenas quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As guias **Trabalho** e **Pessoal** listam as pessoas pelo tipo definido na página de cada uma. A opção escolhida por você (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, e as pessoas que são sua família ou amigas (como uma esposa ou um pai), são classificadas como Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca tem acesso aos contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa**, no topo de Pessoas, ou **+** na barra superior do celular. Informe um nome e, se souber, um e-mail e uma organização. Se alguém parecido já estiver no seu Graph, o formulário mostra essa pessoa primeiro para que você possa abrir o perfil existente. **Adicionar** abre a nova página.

Alguém que você adiciona continua na lista, mesmo sem mensagens. A primeira mensagem é associada à pessoa.

## Editar alguém

**Editar**, no topo da página da pessoa, permite alterar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e os e-mails, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você guardar informações. As notas são mantidas ao mesclar perfis. **Salvar** aplica as alterações. **Cancelar** descarta as mudanças.

No computador, um nome longo no cabeçalho de edição termina com reticências se não couber. Passe o cursor sobre ele ou confira o campo **Nome** para ver o nome completo.

Os campos de edição ocupam toda a largura do conteúdo da página. As linhas de telefone e e-mail deixam espaço para o botão de remoção.

Em **Contato**, o link do LinkedIn mostra o perfil público da pessoa, se disponível. Caso contrário, aparece **Perfil do LinkedIn**. Os dois abrem o perfil salvo.

Suas alterações são mantidas, inclusive quando os dados da pessoa são consultados novamente e ao usar **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para usar novamente o valor encontrado na consulta. Se apagar o nome, o nome das mensagens volta a aparecer.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, uma foto encontrada para a pessoa ou **Remover foto**. Antes de salvar, recorte a imagem: arraste para movê-la dentro do círculo e ajuste o zoom com o controle deslizante, a roda do mouse ou o gesto de pinça, afastando até a imagem inteira caber. Fotos grandes do celular são reduzidas automaticamente e ficam na posição certa. **Salvar** atualiza a foto em todos os lugares. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas talvez sejam a mesma, a página pergunta se são a mesma pessoa, e o topo de Pessoas mostra quantos possíveis duplicados existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** junta os dois, incluindo todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados permanentemente. Sua resposta aparece no par por alguns instantes, e depois ele sai da lista. A lista desaparece quando não houver mais nada para perguntar.

Alguém com um endereço que apenas parece com um endereço conhecido, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Além disso, só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca basta para associar duas pessoas de domínios diferentes, porque qualquer pessoa pode digitar esse nome. Dois endereços de domínios diferentes só são sugeridos quando há outra ligação entre eles, como as mesmas pessoas ou um projeto pequeno. Um primeiro nome sozinho ("Sam" e "Sam Lee") precisa de mais informações: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que usa seu nome, mas tem um endereço que não é seu, nunca é sugerido. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome coincide em domínios diferentes, como "Sam" e "Sam Lee", os perfis só são sugeridos se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando só o primeiro nome coincide com o de alguém de uma reunião marcada por um chat, ou o endereço é de alguém que você já conhecia e apenas a pessoa no chat diz que é dela, The Machine pergunta. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e uma conversa pessoal com apenas um nome em comum não são associados automaticamente. Eles aparecem como uma pergunta.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. Use **Desfazer** logo depois para separar todos de novo.

Para associar duas pessoas por conta própria, abra uma delas, depois escolha **⋯**, **Mesma pessoa que…** e selecione a outra. A página da pessoa mesclada mostra o motivo em **Associada a partir de**, com **Desfazer** para separá-las.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas que envolvem essa pessoa continuam, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação nem por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado a alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Novos rascunhos não são enviados para esse endereço se outro for conhecido. Se for o único endereço, a tela de envio avisa você, mas ainda é possível enviar.

Um e-mail conta como devolvido quando o servidor de e-mail informa que o endereço não existe ou após 3 falhas temporárias em uma semana. O status é removido quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado para ele é entregue.

Se um filtro ocultar um relatório de entrega, a devolução ainda será registrada. O relatório não aparece na Caixa de entrada e não cria uma tarefa nem envia uma notificação.

Se você já escreveu para a mesma pessoa usando dois endereços da mesma caixa de correio e um deles for devolvido, um follow-up usará o endereço que funciona e a conversa de e-mail correspondente.
Mesmo que Pessoas não associe os endereços, [um reenvio pode mostrar qual endereço usar](follow-ups.md).

## Cargo e foto

Pessoas com um endereço da empresa têm cargo, foto, LinkedIn e cidade consultados da mesma forma que os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta usa apenas o nome e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o próprio endereço. Desative essa opção em **Configurações**, na seção Segurança, em **Buscar contatos de trabalho**.

Isso também desativa a [busca na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a busca na web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando encontra alguém, a consulta também mostra na página o texto sobre a pessoa, desde quando ela está no cargo atual e os dois cargos anteriores. As preparações também usam essas informações. O texto sobre a pessoa só é usado quando ela não tem uma biografia própria.

Suas conexões ficam mais completas com informações que elas já leram: cargo, telefone e fuso horário do Slack; biografia e localização do X; título e foto do LinkedIn; cargos dos contatos do Google e do Salesflare; e foto de um contato do Salesflare, quando o próprio Salesflare tem uma. Passe o cursor sobre a linha abaixo do nome para ver a origem da informação.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e Telegram das pessoas vêm da sincronização do WhatsApp e da conexão com os chats do Telegram. Cada serviço permite até 50 consultas por dia, apenas para pessoas que já estejam no seu Graph. Os grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tenha uma quando você a salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

Em um [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho acompanha o perfil compartilhado da pessoa. Fotos dos contatos do Google, WhatsApp, Telegram ou Facebook, além das fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, inclusive aliases, são sempre seus, nunca de alguém no seu Graph. Se você pesquisar por si mesmo ou adicionar uma pessoa usando um dos seus endereços, a página **Sobre você** será aberta. Uma importação ignora a linha com seus dados.

A página Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, apenas com as palavras que indicam a função, como um cargo. Alguém dizer que é seu contador ou cliente não basta. Também é preciso haver informações do seu lado, como suas mensagens ou reuniões com essa pessoa. Você não precisa confirmar nada. Se algo estiver errado, use **Editar** na página da pessoa ou **⋯** na linha correspondente em **Mudanças recentes**. Sua Machine aprende com as edições.

## O que ela sabe sobre alguém

As informações sobre a pessoa ficam na página dela, em **Sobre a pessoa**. Aprendizado guarda as informações gerais. Use **Adicionar** para salvar mais uma informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre** essa pessoa transforma a informação em um fato geral, em **Aprendizado**, **Fatos**.
- **Remover** apaga a informação de todos os lugares.

## Mudanças recentes

A seção **Mudanças recentes**, recolhida logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança no projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se algo estiver errado, use **⋯** na linha para corrigir ali mesmo: **Editar**, **Remover**, **Não é sobre** essa pessoa ou **Desfazer** para devolver um projeto ao lugar anterior. São exibidas três linhas. **Mostrar mais** mostra as demais.

Uma pessoa cuja informação sua Machine atualizou hoje aparece com um pequeno ponto na lista de Pessoas, e **4 pessoas atualizadas hoje** no topo da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela. Em um projeto, **Cuidar disso** transforma o projeto inteiro em um objetivo para sua Machine trabalhar até alcançar (veja [Objetivos](dashboard.md)).
