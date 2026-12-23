---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você tem contato: página, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: machine/graph/core.py, machine/people/crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 04d108ab276957d6
---
Todas as pessoas com quem você tem contato, começando pelas mais próximas, a partir das suas mensagens e reuniões. Newsletters, recibos e outros e-mails em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém. Os campos, marcadores e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Pesquise um nome ou descreva quem está procurando, como *advogados em Londres*: veja [Pesquisar](graph.md#search).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome da própria loja) conta para a organização, não como uma pessoa, mesmo depois que você escreve para ela.

Alguém aparece na lista quando o nome é identificado. Um chat cujo remetente ainda não tem nome continua na Caixa de entrada e aparece em Pessoas quando o nome chega. O nome de um serviço (LinkedIn, Slack) nunca é usado como o da pessoa.

## Página de alguém

O link no topo volta para onde você abriu a página: **Caixa de entrada**, **Tarefas** ou **Calendário**, ou **Pessoas** se você veio da lista de Pessoas. É igual no computador e no celular.

A página começa com a foto, o nome, o cargo, a organização e o local da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversa diária · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem com a data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: os telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, com a indicação de onde veio (Google Contacts, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Network** (em **Com você**): se nenhuma Machine for encontrada, **Convidar para a The Machine** permite criar um convite. No celular, o botão de convite fica abaixo do status.
- **Documentos**: arquivos do Google Docs e do Word que a pessoa possui ou editou por último, do mais recente ao mais antigo. Veja [Documentos](docs.md#on-people-and-projects).
- **Também em**: os outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou, e o sobrenome ou a empresa corresponde.

Se aparecer a mensagem **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se ela continuar aparecendo, abra **Ajuda** e depois **Relatar um bug**.

## Resumo

Algumas linhas curtas no topo da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com os nomes de todos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Normalmente, isso acontece uma vez por dia. Se algo relacionado a essa pessoa mudar, como um novo prazo ou um pedido retirado, o resumo é atualizado em algumas horas.

Uma informação vaga fica de fora. Se não houver nada específico a dizer, não há resumo. Cada linha leva ao local de onde veio: as mensagens de um mesmo dia compartilham uma data com a contagem de mensagens e abrem juntas.

Use **Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve essa tarefa para ela.

A preparação para reuniões usa esse resumo, mas apenas as linhas do lado daquela tarefa, Trabalho ou Pessoal. Ele fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma linha do tempo, da mais recente à mais antiga: e-mails, reuniões e seus resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças de projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, da mais próxima à mais distante. **Mostrar todos os próximos** exibe o restante. Uma reunião mostra quem participou, com cada pessoa listada uma só vez. Se houver notas ou uma transcrição, aparece **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são privadas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da linha do tempo, adiciona o que os colegas compartilharam. Cada item indica quem o compartilhou. **Meus** mostra apenas os seus itens.

### Responder pela linha do tempo

Clique em uma mensagem para lê-la. Um chat que aceita respostas abre como o próprio chat, pela linha do tempo, pela Busca, pela Caixa de entrada ou por uma tarefa, com o campo de texto na parte inferior. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita respostas abre como uma conversa, com a mensagem mais recente aberta e **Responder**, **Responder a todos** e **Encaminhar** abaixo. A resposta vai para essa conversa, com os campos **Para** e **Assunto** preenchidos.

Uma conversa por e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no topo da tela. As mensagens mais antigas ficam recolhidas em uma linha. Toque em uma para abri-la. As mensagens não lidas permanecem abertas. Em conversas longas, a primeira e a última mensagem aparecem. Clique em **mais mensagens** para ver o restante. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou em um espaço vazio no cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também encontra essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, só o controle que você pressiona fica destacado por alguns instantes.

Na Caixa de entrada em uma tela larga, as Informações da conversa aparecem ao lado da conversa. No celular, elas abrem em uma tela separada. Role para baixo para ver as seções seguintes.

As Informações da conversa mostram com quem é a conversa, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo, aparecem as tarefas (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Os itens com um perfil no Graph abrem a própria página. Voltar leva de volta à conversa e a qualquer informação que você abriu.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o próprio nome no topo. Um canal do Slack aparece como #nome. Os grupos do WhatsApp e do Telegram mostram a própria foto quando disponível. As Informações da conversa listam primeiro as pessoas que escreveram, da mais recente à mais antiga, e depois os outros participantes listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abri-la da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, uma mensagem na parte inferior explica o motivo.

Em um [canal do Slack ou mensagem direta em grupo](slack.md#what-it-can-send), digite no campo para publicar na conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Depois que você pressiona **Enviar**, sua mensagem aparece na parte inferior.

As mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Outros apps não mostram essas marcas.

Na Caixa de entrada com painéis lado a lado, a conversa por e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** permanece visível à direita. Por isso, você não a verá no menu **⋮**. Uma conversa aberta em uma janela separada ainda tem **Informações da conversa** no menu.

Se o único nome disponível vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto de quem enviou uma mensagem de chat, em um nome no cabeçalho do e-mail ou em **Informações da conversa**, ou em uma menção com @ que The Machine reconheça. Se houver um perfil, ele abre no Graph. Volte para continuar lendo de onde parou.

Se não houver perfil, o nome abre um menu com o endereço ou número da pessoa, quando disponível. **Mensagem** abre uma conversa individual existente da mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** inicia uma tarefa com o nome da pessoa. Pressionar Enter ou Espaço no nome seleciona a primeira ação. Pressione Esc para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e **Tentar de novo** se ela não puder ser acessada.

Um chat tem a aparência de um app de mensagens. No topo, aparecem a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte inferior. Role para cima para ver as mais antigas. Digite no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha, e o teclado só abre quando você toca no campo.

Os chats permanecem na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando uma nova chegar, selecione **Novas mensagens** para ir até o fim.

No celular, uma mensagem abre em uma tela separada. Toque na seta para voltar, no canto superior esquerdo, ou use o comando Voltar do celular para retornar à lista de onde você saiu.

Uma resposta por e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever, com o cursor no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se você tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × ao lado dele para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do seu texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os destinatários aparecem em uma linha. Clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar. Ele também inclui **Editar assunto** e **Abrir em janela separada**, que abre a resposta ocupando a janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular, ou depois de **Abrir em janela separada**, a seta para voltar retorna à conversa e salva o que você escreveu como rascunho no fim dela. Para descartá-lo, escolha **Descartar rascunho** em ⋮.

Para enviar um arquivo, pressione o clipe de papel: dentro do campo do WhatsApp ou do Intercom, ou no topo de uma resposta por e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela dá espaço para você digitar. Os arquivos podem ser enviados pelo WhatsApp, Intercom e e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo.

O WhatsApp permite um arquivo por mensagem, e o texto que você digitar aparece abaixo dele. Um e-mail ou uma resposta pelo Intercom aceita até cinco arquivos e precisa incluir algum texto.

Pressione **Encaminhar** abaixo de uma conversa por e-mail para enviá-la a outra pessoa. Ela será enviada como um novo e-mail, fora da conversa, com o e-mail e seus anexos abaixo do seu texto. Remova um anexo usando o × ao lado dele.

Pressione o ícone de brilho (**Criar rascunho para mim**) para gerar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮** no canto superior direito tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita resposta também tem **Informações da conversa** e **Abrir no** nesse menu.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver lá. A mesma mensagem será aberta. O botão Voltar do navegador leva à página de onde você abriu a conversa.

Se você abrir o perfil de alguém pela conversa, Voltar leva de volta à mesma conversa e mantém sua posição de leitura.

O botão mostra **Enviando…** assim que você o pressiona. A conversa continua aberta e sua mensagem aparece na parte inferior. Escolha **Cancelar**, ao lado de **Aguardando envio**, para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para tentar de novo. A resposta enviada permanece na conversa mesmo antes de o próprio app sincronizá-la.

Se você abrir a conversa por uma [tarefa](cards.md), a resposta enviada conta para essa tarefa. Um lembrete muda o status de volta para **Aguardando outras pessoas**. Quando sua Machine precisa ler o que aconteceu com a resposta, a tarefa mostra que ela foi enviada e que a Machine está verificando o que falta.

Se você fechar a janela sem enviar, seu texto fica salvo para a próxima vez. Se não for possível salvar uma resposta depois que você trocar de conversa, uma notificação informa que ela não foi enviada. Abra a conversa original para encontrar o rascunho novamente.

Uma resposta enviada aparece em Atividade, como qualquer mensagem que você envia. Se **Enviar mais tarde** ou um encaminhamento for salvo, mas não puder ser agendado, ele ficará em uma tarefa para você enviar de lá.

**Responder** aparece apenas quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo na página delas. A opção que você escolhe (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, assim como seus familiares ou amigos (sua esposa, seu pai), são classificados como Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca recebe contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo de Pessoas ou **+** na barra superior do celular. Informe um nome e, se souber, um e-mail e uma organização. Se alguém com esses dados já estiver no seu Graph, o formulário mostra essa pessoa primeiro, para você poder abrir o perfil existente. **Adicionar** abre a nova página.

Alguém que você adicionar permanece na lista, mesmo sem mensagens. A primeira mensagem da pessoa será associada ao perfil.

## Editar alguém

**Editar**, no topo da página, permite alterar o nome, o cargo, a organização, o local, o perfil do LinkedIn, os telefones e e-mails, o que a pessoa representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para guardar o que você quiser lembrar. As notas são mantidas quando você mescla perfis. **Salvar** mantém as alterações; **Cancelar** descarta as alterações.

No computador, se um nome longo não couber no cabeçalho de edição, ele termina com reticências. Passe o cursor sobre ele ou confira o campo **Nome** para ver o nome completo.

Os campos de edição ocupam toda a largura do conteúdo da página. As linhas de telefone e e-mail deixam espaço para o botão de remoção.

Em **Contato**, o link do LinkedIn mostra o identificador público da pessoa, quando disponível. Caso contrário, aparece **Perfil do LinkedIn**. As duas opções abrem o perfil salvo.

Suas alterações são mantidas, inclusive quando os dados são consultados novamente e ao usar **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor encontrado. Se apagar o nome, o nome das mensagens da pessoa será restaurado.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma foto encontrada para a pessoa ou escolha **Remover foto**. Antes de salvar, ajuste o recorte: arraste para mover a foto dentro do círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para diminuir até a imagem caber inteira. Fotos grandes tiradas no celular são reduzidas para você e exibidas na orientação correta. **Salvar** atualiza a foto em todos os lugares de uma vez. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página delas pergunta se são a mesma pessoa, e o topo de Pessoas mostra quantos possíveis duplicados existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** une os dois, incluindo mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados. Sua resposta aparece no par por alguns instantes, e depois ele sai da lista. A lista desaparece quando não há mais nada para conferir.

Um endereço parecido com outro que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca basta para associar pessoas de domínios diferentes, porque qualquer pessoa pode usar o mesmo nome. Dois endereços de domínios diferentes só são sugeridos quando há outro vínculo entre eles, como as mesmas pessoas ou um projeto pequeno. Para associar apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso que a empresa, o número de telefone ou o perfil do LinkedIn também seja o mesmo.

Uma pessoa que usa seu nome em um endereço que não é seu nunca é sugerida. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Se apenas o primeiro nome coincidir entre domínios diferentes, como "Sam" e "Sam Lee", a associação só será sugerida se o número de telefone ou o perfil do LinkedIn também for o mesmo.

Se apenas o primeiro nome coincidir em uma reunião criada a partir de um chat, ou se o endereço pertencer a alguém que você já conhecia e só a pessoa no chat disser que o endereço é dela, você será consultado. The Machine nunca abre um link para descobrir isso.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente. Eles aparecem como uma sugestão para você conferir.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. **Desfazer** logo depois separa todos novamente.

Para associar duas pessoas por conta própria, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e o outro perfil. A página da pessoa mesclada lista o motivo em **Associado de**, com a opção **Desfazer** para separá-las novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, escolha **Excluir**. A pessoa e tudo que sua Machine sabe sobre ela serão removidos: o perfil, os endereços, os detalhes encontrados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas relacionadas a essa pessoa permanecem, mas o nome é removido. Ela não será adicionada novamente, nem mesmo por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou o endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Novos rascunhos nunca são enviados para esse endereço se houver outro conhecido. Se for o único endereço, a tela de envio avisa você, mas ainda é possível enviar.

O e-mail conta como devolvido quando o servidor de e-mail informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve novamente usando esse endereço ou quando um e-mail enviado para ele é entregue.

Se um filtro ocultar um aviso de entrega, o endereço ainda será marcado como devolvido. O aviso não aparece na Caixa de entrada e não cria uma tarefa nem envia uma notificação.

Se você tiver escrito para a mesma pessoa usando dois endereços da mesma caixa de entrada e um deles for devolvido, um follow-up usará o endereço válido e a conversa de e-mail correspondente.
Mesmo que Pessoas não associe esses endereços, [um reenvio pode indicar qual endereço usar](follow-ups.md).

## Cargo e foto

Pessoas com um endereço de empresa recebem um cargo, uma foto, informações do LinkedIn e a cidade, consultados da mesma forma que os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta usa apenas o nome e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na Web antes de uma primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes de uma primeira reunião e a pesquisa na Web. Veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings).

Quando a consulta encontra informações sobre alguém, a página também mostra a descrição da pessoa, desde quando ela está no cargo atual e os dois cargos anteriores. As preparações também usam essas informações. A descrição só é incluída quando a pessoa não tem uma biografia própria.

Suas conexões recebem mais informações do que já está disponível: cargo, telefone e fuso horário do Slack; biografia e local do X; título profissional e foto do LinkedIn; cargos do Google Contacts e do Salesflare; e foto de um contato do Salesflare, quando o próprio Salesflare tem uma. Passe o cursor sobre a linha abaixo do nome para ver de onde a informação veio.

O Outlook adiciona as fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram vêm da sincronização do WhatsApp e da conexão dos chats do Telegram: até 50 consultas por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Os grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tem foto quando você a salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto profissional acompanha o perfil compartilhado da pessoa. Fotos do Google Contacts, WhatsApp, Telegram ou Facebook, assim como fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, inclusive aliases, são sempre você, nunca alguém do seu Graph. Se você pesquisar por si mesmo ou adicionar uma pessoa com um dos seus endereços, **Sobre você** será aberto. Uma importação ignora sua própria linha.

Sobre você lista seus endereços e indica de onde veio cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, com apenas as palavras que indicam a função, como um cargo. Alguém dizer que é seu contador ou cliente não basta. Isso também precisa aparecer no seu lado, por exemplo, nas suas próprias mensagens ou reuniões com essa pessoa. Nada fica aguardando sua confirmação. Se estiver errado, use **Editar** na página da pessoa ou **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas alterações.

A Busca e os chats também encontram pessoas por essa informação. Pergunte: “o que meu contador pediu?”. Veja [Fazer uma pergunta](keyboard.md#ask-a-question).

## O que a Machine sabe sobre alguém

Os fatos sobre uma pessoa ficam na página dela, em **Informações conhecidas**. O Aprendizado guarda os fatos gerais. Use **Adicionar** para incluir outro fato com suas próprias palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre** a pessoa transforma o fato em uma informação geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança no projeto. Cada linha mostra a data e a fonte. Toque na fonte para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para devolver um projeto ao estado anterior. Três linhas aparecem de início. **Mostrar mais** exibe as restantes.

Uma pessoa atualizada pela sua Machine hoje tem um pequeno ponto na lista de Pessoas. No topo da lista, **4 pessoas atualizadas hoje** mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, inicia uma tarefa sobre ela. Em um projeto, **Cuidar disso** transforma o projeto inteiro em um objetivo que sua Machine vai buscar (veja [Objetivos](dashboard.md)).
