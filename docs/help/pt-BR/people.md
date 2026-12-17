---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: a página, o resumo e a linha do tempo de cada uma, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: cb95b832ecb1b1a3
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails enviados em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) conta para a organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

Use **‹ Caixa de entrada** para voltar à conversa de onde você abriu a página. Caso contrário, **‹ Pessoas** leva à lista de Pessoas. O mesmo link aparece no computador e no celular.

No início da página aparecem a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam diariamente · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias"; contatos mais antigos aparecem com a data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, junto com a fonte (Contatos do Google, Google Agenda, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Network** (em **Com você**): se nenhuma Machine for encontrada, **Convidar para a The Machine** permite criar um convite. No celular, o botão de convite aparece abaixo do status.
- **Documentos**: os arquivos do Google Docs e do Word de que a pessoa é proprietária ou que editou por último, começando pelos mais recentes. Veja [Documentos](docs.md#on-people-and-projects).
- **Também em**: os outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- As **Pessoas** e os **Projetos** dos quais ela faz parte, o que está **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo** dela.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho copiado para o próprio endereço. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou no chat e a empresa ou o sobrenome corresponde.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte de baixo da página.

## Resumo

Algumas linhas curtas no início da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Geralmente, uma vez por dia; em algumas horas, quando algo muda, como um novo prazo ou um pedido retirado.

Linhas vagas ficam de fora; se não houver nada específico para dizer, não há resumo. Cada linha leva à fonte: as mensagens de um mesmo dia aparecem juntas, com uma data e a quantidade de mensagens, e podem ser abertas de uma vez.

**Editar** o resumo para deixá-lo do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

A preparação para reuniões usa o resumo, mas apenas as linhas relacionadas ao tipo daquela tarefa (Trabalho ou Pessoal). O resumo fica na sua Machine; sua equipe não pode vê-lo.

## Linha do tempo

Toda página de pessoa e organização tem uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e movimentações de projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no início, em **Em breve**, começando pela mais próxima; **Mostrar todos os próximos** mostra as demais. Uma reunião mostra quem participou, com cada pessoa listada uma vez. Quando há notas ou uma transcrição, aparece **Notas** ou **Transcrição**; clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da linha do tempo, adiciona o que colegas compartilharam, com a indicação de quem compartilhou cada item; **Meus** mostra apenas os seus.

### Responder pela linha do tempo

Clique em uma mensagem para lê-la. Um chat que aceita respostas abre como o próprio chat, seja pela linha do tempo, pela busca, pela Caixa de entrada ou por uma tarefa, com o campo de texto na parte de baixo. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita respostas abre como uma conversa, com a mensagem mais recente aberta e as opções **Responder**, **Responder a todos** e **Encaminhar** abaixo. A resposta vai para essa conversa, com **Para** e **Assunto** preenchidos.

Uma conversa de e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no início da tela. As mensagens mais antigas ficam recolhidas em uma linha: toque em uma para abri-la. Mensagens não lidas continuam abertas. Em conversas longas, as primeiras e as últimas mensagens aparecem; clique em **mais mensagens** para ver as demais. Toque em **para …**, abaixo de quem enviou, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou no espaço vazio no cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também encontra essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle pressionado fica destacado por um instante.

Na Caixa de entrada em uma tela ampla, as informações da conversa aparecem ao lado dela. No celular, abrem em uma tela separada. Role para baixo para ver as seções seguintes.

As informações da conversa mostram com quem você está conversando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo ficam as tarefas da conversa (**Mostrar concluídos** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Os itens com um perfil no Graph abrem a página correspondente. Voltar leva à conversa e a qualquer informação que você tenha aberto.

Um grupo, canal ou e-mail para várias pessoas mostra o próprio nome no topo (um canal do Slack aparece como #nome). Grupos do WhatsApp e do Telegram mostram a própria foto, quando disponível. As informações da conversa listam primeiro, da mais recente para a mais antiga, as pessoas que já escreveram. Em seguida, aparecem os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abri-la da mesma forma. Em uma tela ampla, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para mudar de conversa. Se não for possível responder, uma linha na parte de baixo explica o motivo.

Em um [canal do Slack ou DM em grupo](slack.md#what-it-can-send), digite no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Depois de pressionar **Enviar**, sua mensagem aparece na parte de baixo.

Suas mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Outros apps não mostram essas marcas.

Na Caixa de entrada lado a lado, a conversa de e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** permanece visível à direita, então você não vai encontrá-la no menu **⋮**. Uma conversa aberta em uma janela separada ainda tem **Informações da conversa** no menu.

Se o único nome vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço inteiro. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto de quem enviou uma mensagem de chat, em um nome no cabeçalho de um e-mail ou em **Informações da conversa**, ou em uma menção com @ que The Machine reconheça. Se houver um perfil, ele abre no Graph. Volte para continuar lendo de onde parou.

Se não houver um perfil, o nome abre um menu com o endereço ou número da pessoa, quando disponível. **Mensagem** abre uma conversa individual existente da mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** inicia uma tarefa com o nome da pessoa. Pressionar Enter ou Espaço no nome seleciona a primeira ação. Pressione Escape para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e, se não for possível acessá-la, a opção **Tentar de novo**.

Um chat aparece como em um app de mensagens. No topo ficam a foto ou as iniciais da pessoa, com o ícone do app, o nome dela e o app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte de baixo; role para cima para ver as anteriores. Digite no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha, e o teclado só aparece quando você toca no campo.

Os chats continuam na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando chegar uma nova, selecione **Novas mensagens** para ir para o final.

No celular, uma mensagem abre em uma tela separada. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista no ponto em que parou.

Uma resposta de e-mail é parecida com a do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever, com o cursor no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se você tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, ficam abaixo do seu texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os nomes aparecem em uma linha: clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar, e tem as opções **Editar assunto** e **Abrir em janela separada**, que abre a resposta na janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho; o ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular, ou depois de **Abrir em janela separada**, a seta para voltar leva à conversa e salva o que você escreveu como rascunho no final dela. Para descartá-lo, escolha **Descartar rascunho** em ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou do Intercom, ou no topo de uma resposta de e-mail. No celular, a câmera ao lado tira uma foto; em um chat, ela sai da frente enquanto você digita. Os arquivos podem ser enviados pelo WhatsApp, Intercom e e-mail; os outros chats aceitam apenas texto. Cada arquivo aparece acima do campo, com um × para removê-lo.

O WhatsApp aceita um arquivo por mensagem, e o texto que você digitar aparece abaixo dele. Um e-mail ou uma resposta do Intercom aceita até cinco arquivos e precisa ter algum texto.

Pressione **Encaminhar** abaixo de uma conversa de e-mail para enviá-la a outra pessoa. O e-mail será enviado como uma nova mensagem, não na conversa original, com o e-mail e os anexos abaixo do seu texto. Remova um anexo pelo ×.

Pressione o ícone de brilho (**Criar rascunho para mim**) para gerar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮** no canto superior direito tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Em uma mensagem que não aceita resposta, o menu também tem **Informações da conversa** e **Abrir no**.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver lá. A mesma mensagem será aberta. O botão Voltar do navegador leva à página de onde você abriu a conversa.

Se você abrir o perfil de alguém pela conversa, Voltar leva à mesma conversa e mantém sua posição de leitura.

O botão mostra **Enviando…** assim que você o pressiona. A conversa continua aberta e sua mensagem aparece na parte de baixo. Escolha **Cancelar** ao lado de **Aguardando envio** para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparece **Não enviado**: pressione **Tentar novamente** para tentar de novo. A resposta enviada continua na conversa mesmo antes de o próprio app sincronizá-la.

Quando você abre a conversa por uma [tarefa](cards.md), a resposta enviada conta para essa tarefa. Um lembrete devolve a tarefa para **Aguardando outras pessoas**. Uma resposta que você devia pode concluir a tarefa se resolver o que faltava.

Se você fechar a janela sem enviar, o texto fica salvo para a próxima vez. Se não for possível salvar a resposta depois que você mudar de conversa, uma notificação informa que ela não foi enviada. Abra a conversa original para encontrar o rascunho.

Uma resposta enviada aparece em Atividade como qualquer mensagem que você enviar. Se um envio com **Enviar mais tarde** ou um encaminhamento for salvo, mas não puder entrar na fila, ele fica em uma tarefa para você enviar por lá.

**Responder** aparece apenas quando The Machine pode enviar uma resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o tipo definido na página delas. Sua escolha (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, além de familiares ou amigos seus (uma esposa, um pai), são classificados como Pessoal, seja qual for o endereço de onde escrevem. Sua equipe nunca recebe contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa**, no topo de Pessoas, ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se alguém parecido já estiver no Graph, o formulário mostra essa pessoa primeiro para que você possa abrir o perfil existente. **Adicionar** abre a página da nova pessoa.

A pessoa que você adiciona permanece na lista, mesmo sem nenhuma mensagem. A primeira mensagem associa a pessoa.

## Editar alguém

**Editar**, no topo da página, permite alterar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e os e-mails da pessoa, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você anotar o que quiser lembrar; as notas permanecem depois de mesclar pessoas. **Salvar** mantém as alterações; **Cancelar** descarta tudo.

No computador, se um nome longo não couber no cabeçalho de edição, ele termina com reticências. Passe o cursor sobre o nome ou confira o campo **Nome** para vê-lo inteiro.

Os campos de edição usam toda a largura do conteúdo da página. As linhas de telefone e e-mail deixam espaço para o botão de remoção.

Em **Contato**, o link do LinkedIn mostra o identificador público da pessoa, quando disponível. Caso contrário, aparece **Perfil do LinkedIn**. Os dois abrem o perfil salvo.

Suas alterações permanecem mesmo quando os dados da pessoa são pesquisados novamente, e também depois de **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor pesquisado. Se você apagar o nome, volta a aparecer o nome usado nas mensagens.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, uma foto encontrada para a pessoa ou **Remover foto**. Antes de salvar, recorte a imagem: arraste para posicioná-la no círculo e ajuste o zoom com o controle deslizante, a roda do mouse ou o gesto de pinça, diminuindo até a imagem inteira caber. Fotos grandes do celular são reduzidas para você e ficam na posição correta. **Salvar** atualiza a foto em todos os lugares de uma vez. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se elas são a mesma pessoa, e o topo de Pessoas mostra quantas possíveis duplicatas há. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** junta as duas pessoas, com todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados permanentemente. Sua resposta aparece no par por um instante, depois ele sai da lista. A lista desaparece quando não há mais nada para revisar.

Uma pessoa com um endereço que só parece com um endereço conhecido, como acme-corp.example e acmecorp.example, nunca é sugerida como a mesma pessoa. Só você pode atribuir uma função a ela.

Um nome sozinho nunca basta para associar pessoas de domínios diferentes, porque qualquer pessoa pode usar o mesmo nome: dois endereços de domínios diferentes só são sugeridos quando há outro vínculo, como pessoas em comum ou um projeto pequeno. Para associar apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso haver mais informações: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Uma pessoa que usa seu nome em um endereço que não é seu nunca é sugerida como você. Adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome é igual em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Se apenas o primeiro nome corresponder a uma reunião criada a partir de um chat, ou se o endereço pertencer a alguém que você já conhecia e apenas a pessoa no chat disser que ele é seu, você será consultado. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que têm apenas um nome em comum não são associados automaticamente: aparecem para você revisar.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. **Desfazer** logo depois separa todos novamente.

Para associar duas pessoas por conta própria, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e a outra pessoa. A página da pessoa mesclada mostra o motivo em **Mesclada de**, com **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…** e, depois, **Excluir**. Isso remove a pessoa e tudo o que sua Machine sabe sobre ela: o perfil, os endereços, os dados pesquisados, as mensagens só entre vocês e as notas sobre ela.

As tarefas relacionadas à pessoa permanecem, mas sem o nome dela. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa passa a aparecer primeiro. Se outro endereço for conhecido, novos rascunhos nunca serão enviados para o endereço devolvido. Se for o único endereço, a tela de envio mostra um aviso, mas você ainda pode enviar.

Um e-mail conta como devolvido quando o servidor informa que o endereço não existe ou depois de 3 falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço de uma empresa recebem um cargo, uma foto, informações do LinkedIn e a cidade, pesquisados da mesma forma que os [dados de organizações](organization-data.md). Em uma Machine hospedada, a pesquisa recebe apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a leitura de sites antes da primeira reunião e a pesquisa na web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando encontra dados sobre alguém, a página também mostra o texto de apresentação, desde quando a pessoa está na função atual e as duas funções anteriores. A preparação para reuniões também usa essas informações, mas só usa o texto de apresentação se a pessoa não tiver uma biografia própria.

Suas conexões ficam mais completas com o que já foi lido: um cargo, telefone e fuso horário do Slack; uma biografia e localização do X; um título e uma foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare, se o serviço tiver uma. Passe o cursor sobre a linha abaixo do nome para ver a fonte.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram vêm da sincronização do WhatsApp e da conexão com os chats do Telegram: até 50 pesquisas por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Os grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto de perfil de alguém que ainda não tem foto quando você a salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho acompanha o perfil compartilhado da pessoa. Fotos dos Contatos do Google, do WhatsApp, do Telegram ou do Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre seus, nunca de alguém no seu Graph. Ao pesquisar por você ou adicionar alguém com um dos seus endereços, **Sobre você** é aberto, e uma importação ignora sua própria linha.

Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, apenas com as palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta: também são necessárias informações do seu lado, como mensagens suas ou reuniões com essa pessoa. Você não precisa confirmar nada. Se algo estiver errado, **Editar** na página da pessoa corrige a informação, ou use **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas alterações.

## O que se sabe sobre alguém

As informações sobre a pessoa ficam na página dela, em **Informações conhecidas**; Aprendizado guarda as informações gerais. **Adicionar** inclui mais uma informação com as suas palavras. Cada informação tem um menu:

- **Editar** permite alterá-la no próprio lugar.
- **Não é sobre essa pessoa** transforma a informação em algo geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhida logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu sobre ela: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a fonte; toque na fonte para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre essa pessoa** ou **Desfazer** para devolver um projeto ao lugar anterior. Três linhas aparecem de início; **Mostrar mais** revela as demais.

Uma pessoa cuja informação sua Machine atualizou hoje aparece com um ponto na lista de Pessoas, e **4 pessoas atualizadas hoje** no topo da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, inicia uma tarefa sobre ela.
