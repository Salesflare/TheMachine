---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: perfil, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 6302a1ab5a791381
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails enviados em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, nome de uma loja) conta como sendo da organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

A página começa com a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam diariamente · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem como uma data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. A data de **Aniversário** também aparece aqui, junto da origem (Google Contacts, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa agenda uma ligação pelo link que você enviou no chat e o sobrenome ou a empresa corresponde.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte inferior da página.

## Resumo

Algumas linhas no início da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com os nomes de todos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Isso costuma acontecer uma vez por dia ou, em poucas horas, quando algo muda entre vocês, como um novo prazo ou um pedido retirado.

Linhas vagas são deixadas de fora. Se não houver nada específico para dizer, não há resumo. Cada linha leva à sua origem: mensagens do mesmo dia compartilham uma data com a quantidade de mensagens e podem ser abertas juntas.

Use **Editar** para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** restaura o resumo da assistente.

A preparação para reuniões usa o resumo, mas só as linhas da categoria daquela tarefa (Trabalho ou Pessoal). Ele fica na sua Machine e sua equipe nunca o vê.

## Linha do tempo

Toda página de pessoa ou organização tem uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas no Intercom (com **Abrir no Intercom**), conversas no WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma origem por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no início, em **Em breve**, da mais próxima para a mais distante. **Mostrar todos os próximos** mostra as demais. A reunião mostra quem participou, cada pessoa uma única vez. As reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Na página, **Equipe** acima da linha do tempo adiciona o que as outras pessoas da equipe compartilharam. Cada item indica quem compartilhou. **Meus** mostra apenas o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que aceita respostas abre como a própria conversa, seja pela linha do tempo, pela busca, pela Caixa de entrada ou por uma tarefa. O campo para digitar fica na parte inferior. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita respostas abre como uma conversa, com a mensagem mais recente aberta e as opções **Responder**, **Responder a todos** e **Encaminhar** abaixo. A resposta vai para essa conversa, com os campos **Para** e **Assunto** preenchidos.

A conversa de e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no início da tela. As mensagens mais antigas ficam recolhidas em uma linha. Toque em uma delas para abri-la. As mensagens não lidas permanecem abertas. Em conversas longas, a primeira e a última mensagem aparecem. Clique em **mais mensagens** para ver as demais. Toque em **para …**, abaixo de quem enviou, para ver De, Para, Cc e a data. Os anexos aparecem como cartões que você pode abrir ou baixar.

Toque no nome, na foto ou no espaço vazio do cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também pode encontrá-las em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle que você pressiona fica brevemente realçado.

Na Caixa de entrada em uma tela larga, as informações da conversa abrem ao lado dela. No celular, elas abrem em uma tela própria. Role para baixo para ver as seções seguintes.

As informações da conversa mostram com quem você está conversando, o número ou endereço e o canal, além de **Perfil** e **Nova tarefa**. Abaixo aparecem as tarefas da conversa (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Os itens com um perfil no Graph abrem a página correspondente. Voltar leva você de volta à conversa e a qualquer informação que tenha aberto.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o próprio nome no topo (um canal do Slack aparece como #nome). Grupos do WhatsApp e do Telegram mostram a própria foto, se disponível. As informações da conversa listam primeiro as pessoas que escreveram, das mais recentes para as mais antigas, e depois os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abri-la da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, uma linha na parte inferior explica o motivo.

Em um [canal do Slack ou mensagem direta em grupo](slack.md#what-it-can-send), digite no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Depois que você pressiona **Enviar**, sua mensagem aparece na parte inferior.

As mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Outros apps não mostram essas marcas.

Na Caixa de entrada lado a lado, a conversa de e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** permanece visível à direita e não aparece no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome disponível vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da origem ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto de quem enviou uma mensagem de chat, em um nome no cabeçalho do e-mail ou em **Informações da conversa**, ou em uma menção com @ que The Machine reconheça. Se houver um perfil, ele abre no Graph. Volte para continuar lendo de onde parou.

Se não houver um perfil, o nome abre um menu com o endereço ou número da pessoa, quando disponível. **Mensagem** abre uma conversa individual existente da mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** cria uma tarefa com o nome da pessoa. Pressione Enter ou Espaço no nome para ir para a primeira ação. Pressione Esc para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece de imediato, junto de Carregando… e **Tentar de novo** se não for possível acessá-la.

Um chat se parece com um app de mensagens. No topo aparecem a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte inferior. Role para cima para ver as mais antigas. Digite no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para começar uma nova linha. No celular, Enter adiciona uma nova linha, e o teclado só abre quando você toca no campo.

Os chats permanecem na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando uma nova chegar, selecione **Novas mensagens** para ir até o final.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista onde estava.

Uma resposta de e-mail se parece com a do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever, com o cursor no texto. O ícone antes dos nomes alterna entre as três opções. Selecione **De** quando tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × ao lado dele para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa ainda acima e sua foto ao lado. Os nomes aparecem em uma única linha. Clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar. Ele também tem **Editar assunto** e **Abrir em janela separada**, que abre a resposta em uma janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular, ou depois de usar **Abrir em janela separada**, a seta para voltar leva à conversa e salva o que você escreveu como rascunho no final dela. Para descartá-lo, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou no topo de uma resposta de e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai de cena enquanto você digita. O envio de arquivos funciona pelo WhatsApp e pelo e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo. O WhatsApp permite enviar um arquivo por mensagem. O texto que você digitar aparece abaixo dele. No e-mail, você pode anexar até cinco arquivos.

Pressione **Encaminhar**, abaixo da conversa de e-mail, para enviar a mensagem a outra pessoa. Ela será enviada como um novo e-mail, fora da conversa, com o e-mail e os anexos abaixo do seu texto. Remova um anexo pelo × ao lado dele.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode alterar. Nada é enviado até você pressionar enviar. O menu **⋮**, no canto superior direito, tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita respostas também mostra **Informações da conversa** e **Abrir no** nesse menu.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também tem **Abrir na Caixa de entrada** se a conversa estiver lá. A mesma mensagem abre na Caixa de entrada. O botão Voltar do navegador leva à página de onde você abriu a conversa.

Depois que você pressiona enviar, a conversa permanece aberta e sua mensagem aparece imediatamente no canto inferior direito, com o status "Enviando…" até ser enviada. Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para enviar outra vez. A mensagem permanece na conversa quando você a abrir mais tarde, antes mesmo de o próprio app sincronizá-la.

Se fechar a janela sem enviar, seu texto ficará salvo para a próxima vez. Ele aparece em Atividade como qualquer mensagem enviada. Se não for possível programar o **Enviar mais tarde** ou um encaminhamento, ele ficará em uma tarefa para você enviar de lá.

**Responder** só aparece nos lugares de onde The Machine pode enviar uma resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com a categoria delas, definida na página de cada uma. A categoria escolhida por você (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, assim como as pessoas que são sua família ou suas amigas (uma esposa, um pai), ficam como Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca vê contatos pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo de Pessoas ou **+** na barra superior do celular. Informe o nome e, se souber, o e-mail e a organização. Se já houver alguém parecido no seu Graph, o formulário mostra essa pessoa primeiro para você poder abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adicionar continuará na lista mesmo sem mensagens. A primeira mensagem será associada a ela.

## Editar alguém

**Editar**, no topo da página, permite alterar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e os e-mails da pessoa, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para anotar o que você quiser lembrar. As notas permanecem mesmo depois de mesclar perfis. **Salvar** guarda as alterações. **Cancelar** mantém tudo como estava.

Suas alterações permanecem mesmo quando os dados da pessoa são consultados novamente e também depois de **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para usar novamente o valor consultado. Se apagar o nome, o nome das mensagens da pessoa volta a aparecer.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma das imagens encontradas para a pessoa ou use **Remover foto**. Antes de salvar, recorte a imagem: arraste para movê-la dentro do círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom até a imagem inteira caber. Fotos grandes do celular são reduzidas automaticamente e giradas para a posição correta. **Salvar** atualiza a foto em todos os lugares de uma vez. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se são a mesma pessoa, e o topo de Pessoas mostra quantas possíveis duplicatas existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** junta os perfis e todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados de forma permanente. Sua escolha aparece no par por um instante, e depois ele sai da lista. A lista desaparece quando não há mais nada para confirmar.

Uma pessoa com um endereço que só se parece com outro que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerida como a mesma pessoa. Só você pode atribuir uma função a ela.

Um nome, sozinho, nunca basta para associar perfis de domínios diferentes, porque qualquer pessoa pode digitar um nome. Dois endereços de domínios diferentes só são sugeridos quando há outro vínculo, como pessoas em comum ou um projeto pequeno. Para nomes que só compartilham o primeiro nome ("Sam" e "Sam Lee"), é preciso haver mais informações: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Uma pessoa que use seu nome em um endereço que não seja seu nunca é sugerida. Adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando duas pessoas de domínios diferentes só têm o primeiro nome em comum, como "Sam" e "Sam Lee", elas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Se apenas o primeiro nome coincidir com o de alguém de uma reunião agendada pelo chat, ou se o endereço pertencer a alguém que você já conhecia e apenas a pessoa no chat disser que é dela, você será consultado. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e uma conversa pessoal que só tenham um nome em comum não são associados automaticamente: eles aparecem como uma pergunta.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. **Desfazer** logo depois separa todos novamente.

Para associar duas pessoas por conta própria, abra uma delas e depois escolha **⋯**, **Mesma pessoa que…** e selecione a outra. A página da pessoa mesclada mostra o motivo em **Associada a partir de**, com **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, selecione **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens que só vocês trocaram e as notas sobre ela.

As tarefas relacionadas a ela permanecem, mas o nome é removido. Ela não será adicionada novamente, nem por uma importação nem por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Se um endereço alternativo for conhecido, novos rascunhos nunca serão enviados para o endereço devolvido. Se esse for o único endereço, a tela de envio avisa você, mas ainda será possível enviar.

Um e-mail conta como devolvido quando o servidor informa que o endereço não existe ou depois de três falhas temporárias ao longo de uma semana. O aviso desaparece quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço corporativo recebem um cargo, uma foto, o LinkedIn e a cidade, pesquisados como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta usa apenas o nome da pessoa e o domínio da empresa. Para obter uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a leitura de sites antes da primeira reunião e a busca na web (veja [Pronto para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre a pessoa, a página também mostra a descrição, desde quando ela ocupa o cargo atual e os dois cargos anteriores. As preparações também usam essas informações, mas só incluem a descrição se a pessoa não tiver uma biografia própria.

Suas Conexões ficam mais completas com informações que os serviços já têm: cargo, telefone e fuso horário do Slack; biografia e localização do X; título e foto do LinkedIn; cargos dos Google Contacts e do Salesflare; e a foto de um contato do Salesflare, se o próprio serviço tiver uma. Passe o cursor sobre a linha abaixo do nome da pessoa para ver de onde veio a informação.

O Outlook adiciona as fotos dos colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos de perfil do WhatsApp e do Telegram vêm da sincronização do WhatsApp e da conexão com os chats do Telegram: até 50 consultas por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto de perfil de alguém que ainda não tem foto quando você salva a pessoa ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho acompanha o perfil compartilhado da pessoa. Fotos do Google Contacts, WhatsApp, Telegram ou Facebook, assim como fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre identificados como seus, nunca como alguém no seu Graph. Se você pesquisar por si ou adicionar alguém com um dos seus endereços, **Sobre você** será aberto. As importações ignoram sua própria linha.

Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu próprio contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa representa para você

As funções que sua Machine identifica nas suas mensagens aparecem na página da pessoa, em **Para você**, com apenas as palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta: isso também precisa aparecer do seu lado, por exemplo, nas suas mensagens ou reuniões com a pessoa. Não é preciso esperar sua confirmação. Se algo estiver errado, use **Editar** na página da pessoa ou **⋯** na linha correspondente em **Mudanças recentes**. A assistente aprende com as suas alterações.

## O que sabe sobre alguém

As informações sobre a pessoa ficam na página dela, em **O que é conhecido**. Em Aprendizado, ficam as informações gerais. Use **Adicionar** para incluir outra informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre** a pessoa transforma a informação em algo geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhida logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu: uma função, onde alguém trabalha, como duas pessoas se relacionam, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Quando uma linha estiver errada, use **⋯** para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para devolver um projeto ao lugar anterior. São mostradas três linhas. **Mostrar mais** exibe as demais.

Uma pessoa que sua Machine atualizou hoje tem um pequeno ponto na lista Pessoas. No topo da lista, **4 pessoas atualizadas hoje** mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
