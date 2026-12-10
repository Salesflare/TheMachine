---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: a página, o resumo e a linha do tempo de cada uma, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 04e7f82c1b2878d1
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome da loja) conta como a organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

No início, aparecem a foto, o nome, o cargo, a organização e o local da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias"; os contatos mais antigos aparecem com a data. Passe o cursor sobre ela para ver a data exata. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, junto com a origem da informação (Contatos do Google, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa representa para você, se é um contato de Trabalho ou Pessoal, e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre o perfil da pessoa no Slack ou a conversa mais recente de vocês por lá.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo** dela.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal da pessoa em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou e o sobrenome ou a empresa corresponde.

Se a página mostrar **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte inferior da página.

## Resumo

Algumas linhas curtas no início da página de uma pessoa: o que foi decidido, perguntado, planejado ou prometido, com o nome de todos os envolvidos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Geralmente, uma vez por dia; em poucas horas quando algo muda, como um novo prazo ou um pedido retirado.

Uma linha vaga fica de fora. Se não houver nada específico para dizer, não haverá resumo. Cada linha leva à origem da informação: mensagens do mesmo dia ficam agrupadas em uma data com o número de mensagens e podem ser abertas juntas.

Use **Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostrará uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o texto para ela.

As preparações para reuniões usam esse resumo, mas apenas as linhas relacionadas ao lado daquela tarefa (Trabalho ou Pessoal). Ele fica na sua Machine; sua equipe nunca o vê.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e seus resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no alto mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** mostra as demais. Em cada reunião, aparece quem participou, uma vez por pessoa. Reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Na página, **Equipe**, acima da Linha do tempo, mostra o que as outras pessoas da equipe compartilharam, com o nome de quem compartilhou cada item. **Meus** mostra apenas os seus.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que permite resposta abre como o próprio chat, a partir da linha do tempo, da Busca, da Caixa de entrada ou de uma tarefa, com o campo de texto na parte inferior. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que permite resposta abre na conversa, com a mensagem mais recente aberta e as opções **Responder**, **Responder a todos** e **Encaminhar** abaixo dela. A resposta vai para a mesma conversa, com os campos **Para** e **Assunto** preenchidos.

Em uma conversa por e-mail, o assunto aparece em destaque no topo, e cada mensagem aparece em um cartão, com a mais recente no alto da tela. As mensagens mais antigas ficam recolhidas em uma linha. Toque em uma delas para abri-la. As mensagens não lidas continuam abertas. Em conversas longas, aparecem a primeira e a última mensagem. Clique em **mais mensagens** para ver as demais. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no topo de um chat ou e-mail, como no WhatsApp, para abrir **Informações da conversa**: com quem você está conversando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo, aparecem as tarefas da conversa (use **Mostrar concluídas** para ver as finalizadas), as fotos, os arquivos e os links compartilhados nas mensagens, as pessoas e todas as organizações que o Graph associa a elas, com seus domínios.

Cada item abre sua própria página. Voltar leva às Informações da conversa, no ponto em que você parou, e depois à conversa. O nome de um remetente em uma conversa por e-mail também abre a página da pessoa. Pessoas que o Graph ainda não conhece aparecem sem link.

Um grupo, canal ou e-mail enviado a várias pessoas mostra o próprio nome no topo (um canal do Slack aparece como #nome). Grupos do WhatsApp e do Telegram mostram a própria foto, quando disponível. Em Informações da conversa, aparecem primeiro as pessoas que escreveram, da mais recente para a mais antiga, e depois os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abrir a conversa da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Uma conversa que não permite resposta por aqui também abre para leitura, com uma linha na parte inferior explicando o motivo. Por exemplo, uma publicação sua em um canal do Slack, já que as respostas enviadas por aqui vão para uma pessoa.

Se o único nome vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com "Carregando…" e a opção **Tentar de novo** caso não seja possível acessá-la.

Um chat tem a aparência de um app de mensagens. No topo, aparecem a foto ou as iniciais da pessoa, o ícone do app, o nome dela e o nome do app abaixo. A conversa ocupa a tela, com a mensagem mais recente na parte inferior. Role para cima para ver mensagens mais antigas. Digite no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para começar uma nova linha. No celular, Enter cria uma nova linha, e o teclado só abre quando você toca no campo.

Os chats continuam na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando chegar uma nova, selecione **Novas mensagens** para ir até o final.

No celular, cada mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o comando Voltar do celular para voltar à lista no ponto em que parou.

Uma resposta por e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever, com o cursor no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se você tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os destinatários aparecem em uma linha. Clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar e tem as opções **Editar assunto** e **Abrir em janela separada**, que abre a resposta na janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular, ou depois de usar **Abrir em janela separada**, a seta para voltar leva à conversa e salva o que você escreveu como rascunho no final dela. Para descartá-lo, escolha **Descartar rascunho** em ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou no topo de uma resposta por e-mail. No celular, toque na câmera ao lado para tirar uma foto. Em um chat, o campo de envio de arquivo é recolhido enquanto você digita. É possível enviar arquivos pelo WhatsApp e por e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo. O WhatsApp aceita um arquivo por mensagem, e o texto que você digitar vai abaixo dele. Um e-mail aceita até cinco arquivos.

Pressione **Encaminhar**, abaixo da conversa por e-mail, para enviar o e-mail a outra pessoa. Ele será enviado como um novo e-mail, não na conversa original, com o e-mail e os anexos abaixo do seu texto. Remova um anexo usando o ×.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮**, no canto superior direito, inclui **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não permite resposta também tem **Informações da conversa** e **Abrir no** nesse menu.

Depois que você pressiona o botão de envio, a conversa continua aberta e sua mensagem aparece imediatamente na parte inferior, com o status "Enviando…" até ser enviada. Se não for enviada, aparece **Não enviado**. Pressione **Tentar novamente** para enviá-la de novo. A mensagem continua na conversa quando você a abrir mais tarde, antes mesmo de o app sincronizá-la.

Se você fechar a janela sem enviar, seu texto ficará salvo para a próxima vez. Ele aparece em Atividade, como qualquer mensagem enviada por você. Se não for possível configurar **Enviar mais tarde** ou o encaminhamento, o envio fica aguardando em uma tarefa, para você concluir por lá.

**Responder** só aparece quando The Machine pode enviar uma resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** mostram as pessoas de acordo com o Tipo definido na página de cada uma. Sua própria escolha (**Editar**) tem prioridade. Caso contrário, seus familiares e amigos, e quem é da sua família ou seu amigo (como sua esposa ou seu pai), são classificados como Pessoal, independentemente do endereço de onde escrevem. Sua equipe nunca tem acesso aos contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo de Pessoas ou **+** na barra superior do celular. Adicione um nome e, se tiver, um e-mail e uma organização. Se já houver alguém parecido no seu Graph, essa pessoa aparecerá primeiro no formulário, para você abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adicionar continuará na lista, mesmo que ainda não tenha mensagens. A primeira mensagem será associada a ela.

## Editar alguém

Use **Editar**, no topo da página, para alterar o nome, o cargo, a organização, o local, o LinkedIn, os telefones e os e-mails da pessoa, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você anotar o que quiser lembrar. As notas são mantidas ao mesclar pessoas. **Salvar** aplica as alterações; **Cancelar** mantém tudo como estava.

Suas edições são mantidas, mesmo quando os dados da pessoa são consultados novamente, e também ao usar **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor encontrado. Se apagar o nome, o nome das mensagens da pessoa aparecerá novamente.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma foto encontrada para a pessoa ou use **Remover foto**. Antes de salvar, recorte a imagem: arraste para movê-la dentro do círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom até a imagem inteira caber. Fotos grandes do celular são reduzidas para você e aparecem na posição correta. **Salvar** atualiza a foto em todos os lugares de uma vez. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se são a mesma pessoa, e o topo de Pessoas mostra quantos possíveis duplicados há. **Revisar** mostra os perfis em **Mesma pessoa?**. **Mesclar** junta tudo: mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados permanentemente. Sua resposta aparece no par por um momento, depois ele sai da lista. A lista desaparece quando não houver mais nada para revisar.

Alguém com um endereço que só se parece com um que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca basta para associar alguém em domínios diferentes, já que qualquer pessoa pode usar o mesmo nome. Dois endereços em domínios diferentes só são sugeridos como correspondência quando há outro vínculo, como pessoas em comum ou um projeto pequeno. Para um primeiro nome isolado ("Sam" e "Sam Lee"), é preciso mais: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que usa seu nome em um endereço que não é seu nunca é sugerido como correspondência. Adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando só há correspondência entre o primeiro nome em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas como correspondência se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando só há correspondência entre um primeiro nome e uma reunião marcada por um chat, ou quando o endereço pertence a alguém que você já conhecia e só a pessoa no chat diz que é dela, você será perguntado. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e uma conversa pessoal que só têm um nome em comum não são associados automaticamente. Eles aparecem como uma pergunta.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto aqueles marcados como **Não é a mesma**. Use **Desfazer** logo depois para separá-los novamente.

Para associar duas pessoas por conta própria, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e selecione a outra. A página da pessoa mesclada mostra o motivo em **Associada a partir de**, com a opção **Desfazer** para separá-las novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…** e depois **Excluir**. A pessoa e tudo que sua Machine sabe sobre ela serão removidos: o registro, os endereços, os dados encontrados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas que envolvem essa pessoa continuam, mas sem o nome dela. Ela não será adicionada novamente, nem por uma importação nem por uma tarefa de aniversários do Facebook que tenha o nome ou o endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data. Se a pessoa tiver outro endereço, ele aparece primeiro. Novos rascunhos nunca são enviados para o endereço devolvido quando há outro endereço conhecido. Se esse for o único endereço, a tela de envio mostra um aviso, mas você ainda pode enviar.

Um e-mail é considerado devolvido quando o servidor de e-mail informa que o endereço não existe ou depois de três falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve novamente usando esse endereço ou quando um e-mail enviado para ele chega ao destino.

## Cargo e foto

Pessoas com um endereço de e-mail corporativo têm cargo, foto, perfil do LinkedIn e cidade consultados como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta usa apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative a consulta em **Configurações**, na seção Segurança, usando **Buscar contatos de trabalho**.

Isso também desativa a [busca na web antes de uma primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes de uma primeira reunião e a busca na web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando os dados são encontrados, a página da pessoa também mostra a descrição, há quanto tempo ela está no cargo atual e os dois cargos anteriores. As preparações também usam esses dados. A descrição só é usada quando a pessoa não tem uma biografia própria.

Suas Conexões ficam mais completas com dados que já foram consultados: cargo, telefone e fuso horário do Slack; biografia e local do X; título e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e foto de um contato do Salesflare, se o próprio serviço tiver uma. Passe o cursor sobre a linha abaixo do nome para ver a origem da informação.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram vêm da sincronização do WhatsApp e da conexão com seus chats do Telegram: até 50 consultas por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto de perfil de alguém sem foto quando você salva a pessoa ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho acompanha o registro compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, assim como fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre seus, nunca de alguém no seu Graph. Se você pesquisar por si ou adicionar alguém usando um dos seus endereços, **Sobre você** será aberto. Uma importação ignora sua própria linha.

Sobre você mostra seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, com apenas as palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta: também são necessárias informações do seu lado, como suas próprias mensagens ou reuniões com essa pessoa. Você não precisa confirmar nada. Se estiver errado, use **Editar** na página da pessoa ou **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas edições.

## O que se sabe sobre alguém

As informações sobre a pessoa ficam na página dela, em **Informações conhecidas**. Aprendizado guarda as informações gerais. Use **Adicionar** para incluir outra informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre** a pessoa transforma a informação em algo geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, mostra o que sua Machine alterou ou aprendeu sobre eles: uma função, onde alguém trabalha, a relação entre duas pessoas, uma informação ou a mudança de um projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para devolver um projeto ao lugar onde estava. São exibidas três linhas. **Mostrar mais** mostra as demais.

Uma pessoa atualizada hoje pela sua Machine aparece com um ponto pequeno na lista de Pessoas, e **4 pessoas atualizadas hoje** aparece no topo da lista com os nomes. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
