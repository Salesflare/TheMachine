---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: a página delas, o resumo e a linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: machine/graph/core.py, machine/people/crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2780d2176bc1fe20
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails automáticos não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Pesquise um nome ou descreva quem está procurando, como *advogados em Londres*: veja [Pesquisa](graph.md#search).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) conta para a organização, não como uma pessoa, mesmo depois que você escreve para ela.

Alguém aparece na lista quando seu nome é identificado. Um chat cujo remetente ainda não tem nome fica na Caixa de entrada e aparece em Pessoas quando o nome é identificado. O nome do próprio serviço (LinkedIn, Slack) nunca é usado como o da pessoa.

## Página de alguém

O link no topo leva de volta ao lugar onde você abriu a página: **Caixa de entrada**, **Tarefas** ou **Calendário**, ou **Pessoas** se você veio da lista de Pessoas. Funciona da mesma forma no computador e no celular.

A página começa com a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversa diária · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias", e o contato mais antigo aparece como uma data. Passe o cursor sobre ela para ver a data exata. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, com a origem da informação (Contatos do Google, Google Agenda, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa representa para você, se é um contato de Trabalho ou Pessoal, e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Network** (em **Com você**): se nenhuma Machine for encontrada, **Convidar para a The Machine** permite criar um convite. No celular, o botão de convite fica abaixo do status.
- **Documentos**: os arquivos do Google Docs e do Word que a pessoa possui ou editou por último, do mais recente para o mais antigo. Veja [Documentos](docs.md#on-people-and-projects).
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feita** e **Descartar**) e a **Linha do tempo** dela.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa marca uma chamada pelo link que você enviou e a empresa ou o sobrenome corresponde.

Se a página mostrar **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, abra **Ajuda** e depois **Relatar um bug**.

## Resumo

Algumas linhas curtas no topo da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com os nomes de todos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e confere cada linha antes. Geralmente, uma vez por dia. Se algo relacionado à pessoa mudar, como um novo prazo ou um pedido retirado, o resumo é atualizado em poucas horas.

Uma linha vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada linha leva à origem da informação: mensagens do mesmo dia aparecem juntas, com uma data e a quantidade de mensagens, e podem ser abertas juntas.

**Editar** para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

A preparação para reuniões usa esse resumo, mas só as linhas do contexto daquela tarefa, de Trabalho ou Pessoal. O resumo fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e seus resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** mostra as demais. Uma reunião mostra quem participou, com cada pessoa listada uma vez. Se houver notas ou transcrição, aparece **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são privadas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da Linha do tempo, adiciona o que colegas compartilharam, com a indicação de quem compartilhou cada item. **Meus** mostra apenas o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para lê-la. Um chat que aceita resposta abre como o próprio chat, seja pela linha do tempo, pela Pesquisa, pela Caixa de entrada ou por uma tarefa, com o campo de texto embaixo. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita resposta abre na conversa, com a mensagem mais recente aberta e **Responder**, **Responder a todos** e **Encaminhar** abaixo. A resposta vai para a mesma conversa, com os campos **Para** e **Assunto** preenchidos.

A conversa por e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no alto da tela. As mensagens mais antigas ficam recolhidas em uma linha. Toque em uma delas para abrir. As mensagens não lidas ficam abertas. Uma conversa longa mostra as primeiras e as últimas mensagens. Clique em **mais mensagens** para ver as demais. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou em um espaço vazio no cabeçalho do chat ou do e-mail para abrir **Informações da conversa**. Você também pode encontrá-las em **Mais opções** (⋮). Em telas sensíveis ao toque, somente o controle pressionado fica realçado por um instante.

Na Caixa de entrada em uma tela larga, as Informações da conversa aparecem ao lado da conversa. No celular, abrem em uma tela separada. Role para baixo para ver as seções seguintes.

As Informações da conversa mostram com quem você está conversando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo ficam as tarefas da conversa (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Os itens com um perfil no Graph abrem a própria página. Voltar leva de volta à conversa e a qualquer informação que você tenha aberto.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o próprio nome no topo (um canal do Slack aparece como #nome). Grupos do WhatsApp e Telegram mostram a própria foto, quando disponível. As Informações da conversa listam as pessoas identificadas nas mensagens, da mais recente para a mais antiga, e depois os outros membros listados pelo serviço, por nome. Cada mensagem mostra a foto ou as iniciais de quem enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abri-la da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. As setas para cima e para baixo alternam entre conversas. Se não for possível responder, uma mensagem na parte de baixo explica o motivo.

Em um [canal do Slack ou DM em grupo](slack.md#what-it-can-send), digite no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Sua mensagem aparece na parte de baixo depois que você pressiona **Enviar**.

As mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Os outros apps não mostram essas marcas.

Na Caixa de entrada lado a lado, a conversa por e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** ficam visíveis à direita e, por isso, não aparecem no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e as **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto de quem enviou uma mensagem de chat, em um nome no cabeçalho do e-mail ou nas **Informações da conversa**, ou em uma menção com @ que The Machine reconheça. Se houver um perfil, ele abre no Graph. Volte para continuar lendo de onde parou.

Se não houver um perfil, o nome abre um menu com o endereço ou número da pessoa, quando disponível. **Mensagem** abre uma conversa individual existente da mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** cria uma tarefa com o nome da pessoa. Pressionar Enter ou Espaço no nome seleciona a primeira ação. Pressione Escape para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e **Tentar de novo** caso não seja possível acessá-la.

Um chat tem a aparência de um app de mensagens. No topo ficam a foto ou as iniciais da pessoa, o ícone do app, o nome dela e o nome do app logo abaixo. A conversa ocupa a tela, com a mensagem mais recente na parte de baixo. Role para cima para ver mensagens mais antigas. Digite no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha, e o teclado só abre quando você toca no campo.

Os chats permanecem na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando chegar uma nova, selecione **Novas mensagens** para ir até o fim.

No celular, uma mensagem abre em uma tela separada. Toque na seta para voltar, no canto superior esquerdo, ou use o botão de voltar do celular para retornar à lista, no ponto em que você parou.

Uma resposta por e-mail se parece com a do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever, com o cursor no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa ainda acima e sua foto ao lado. Os destinatários aparecem em uma linha. Clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar, e inclui **Editar assunto** e **Abrir em janela separada**, que abre a resposta em uma janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular, ou depois de **Abrir em janela separada**, a seta para voltar leva à conversa e salva o que você escreveu como rascunho no fim dela. Para descartá-lo, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe de papel: dentro do campo do WhatsApp ou do Intercom, ou no topo de uma resposta por e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai do caminho enquanto você digita. É possível enviar arquivos pelo WhatsApp, Intercom e e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo.

O WhatsApp aceita um arquivo por mensagem, e o texto digitado aparece abaixo dele. Um e-mail ou uma resposta pelo Intercom aceita até cinco arquivos e precisa ter algum texto.

Pressione **Encaminhar** abaixo de uma conversa por e-mail para enviá-la a outra pessoa. Ela será enviada como um novo e-mail, não como parte da conversa, com o e-mail e os anexos abaixo do seu texto. Remova um anexo pelo ×.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar enviar. O menu **⋮** no canto superior direito inclui **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita resposta também tem **Informações da conversa** e **Abrir no** nesse menu.

Na Caixa de entrada e na janela de conversa, **Informações da conversa** aparecem com um i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver na sua Caixa de entrada. A mesma mensagem será aberta lá. O botão Voltar do navegador leva à página de onde você abriu a conversa.

Se você abrir o perfil de alguém pela conversa, Voltar leva à mesma conversa e mantém sua posição de leitura.

O botão mostra **Enviando…** assim que você o pressiona. A conversa continua aberta e sua mensagem aparece na parte de baixo. Escolha **Cancelar**, ao lado de **Aguardando envio**, para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para tentar de novo. Uma resposta enviada continua na conversa mesmo antes de o próprio app sincronizá-la.

Quando você abre a conversa por uma [tarefa](cards.md), a resposta enviada conta para essa tarefa. Um lembrete faz com que ela volte para **Aguardando outras pessoas**. Quando sua Machine precisa ler o que aconteceu com a resposta, a tarefa mostra que ela foi enviada e que a Machine está verificando o que falta.

Se você fechar a janela sem enviar, o texto ficará salvo para a próxima vez. Se não for possível salvar uma resposta depois que você trocar de conversa, uma mensagem avisará que ela não foi enviada. Abra a conversa original para encontrar o rascunho.

Uma resposta enviada aparece em Atividade como qualquer mensagem que você enviar. Se **Enviar mais tarde** ou um encaminhamento tiver sido salvo, mas não puder ser agendado para envio, ele ficará em uma tarefa para você enviar de lá.

**Responder** só aparece onde The Machine pode enviar uma resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo indicado na página delas. A opção escolhida por você (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, assim como familiares ou amigos seus (uma esposa, um pai), são classificados como Pessoais, independentemente do endereço usado para escrever. Sua equipe nunca vê contatos Pessoais.

## Adicionar alguém

**Nova pessoa**, no topo de Pessoas, ou **+** na barra superior do celular. Informe um nome e, se souber, um e-mail e uma organização. Se já houver alguém parecido no Graph, essa pessoa aparecerá primeiro no formulário, para você poder abrir o perfil existente. **Adicionar** abre a nova página.

Alguém que você adiciona continua na lista mesmo sem mensagens. A primeira mensagem recebida é associada à pessoa.

## Editar alguém

**Editar**, no topo da página da pessoa, permite alterar o nome, o cargo, a organização, a localização, o perfil do LinkedIn, os telefones e e-mails, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você registrar o que quiser lembrar. As notas permanecem depois de mesclar perfis. **Salvar** guarda as alterações. **Cancelar** descarta as alterações.

No computador, se um nome longo não couber no cabeçalho de edição, ele termina com reticências. Passe o cursor sobre ele ou confira o campo **Nome** para ver o nome completo.

Os campos de edição ocupam toda a largura do conteúdo da página. As linhas de telefone e e-mail deixam espaço para o botão de remoção.

Em **Contato**, o link do LinkedIn mostra o nome de usuário público da pessoa, quando disponível. Caso contrário, aparece como **Perfil do LinkedIn**. Os dois abrem o perfil salvo.

Suas alterações são mantidas, inclusive quando os dados da pessoa são consultados novamente, e também depois de **Mesclar** e **Desfazer**. Apague um campo para voltar a usar o valor consultado. Se apagar o nome, o nome das mensagens será restaurado.

Para mudar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma das fotos encontradas para a pessoa ou **Remover foto**. Antes de salvar, ajuste o corte: arraste a imagem para movê-la dentro do círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ampliar ou reduzir até a foto inteira caber. Fotos grandes do celular são reduzidas para você e orientadas corretamente. **Salvar** atualiza a foto em todos os lugares de uma só vez. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página delas pergunta se são a mesma pessoa, e o topo de Pessoas informa quantos possíveis duplicados existem. **Revisar** mostra os perfis em **Mesma pessoa?**. **Mesclar** junta os perfis e todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados. Sua resposta aparece no par por um instante, e depois ele sai da lista. A lista desaparece quando não há mais nada para revisar.

Alguém com um endereço que apenas se parece com o de uma pessoa conhecida, como acme-corp.example e acmecorp.example, nunca será sugerido como a mesma pessoa. Além disso, só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca é suficiente para associar pessoas em domínios diferentes, porque qualquer um pode digitar um nome. Dois endereços de domínios diferentes só são sugeridos quando há outro vínculo entre eles, como as mesmas pessoas em comum ou um projeto pequeno. Para associar apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso mais: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que usa seu nome em um endereço que não é seu nunca será sugerido. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome corresponde em domínios diferentes, como "Sam" e "Sam Lee", os perfis só são sugeridos se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Se apenas o primeiro nome corresponder a uma reunião marcada por um chat, ou se o endereço pertencer a alguém que você já conhecia e somente a pessoa no chat disser que é dela, você será consultado. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente. Eles aparecem como uma pergunta.

**Mesclar todos** mescla todos os pares da lista de uma só vez, exceto os que você marcou como **Não é a mesma**. **Desfazer** logo depois separa todos novamente.

Para associar duas pessoas por conta própria, abra uma delas, depois **⋯**, **Mesma pessoa que…** e escolha a outra. A página da pessoa mesclada mostra o motivo em **Associado de**, com **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e tudo o que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas relacionadas à pessoa permanecem, mas o nome dela é removido. Ela não será adicionada novamente, nem mesmo por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou o endereço dela. Essa ação não pode ser desfeita.

## E-mail devolvido

Quando um e-mail enviado a alguém volta, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Novos rascunhos nunca são enviados para esse endereço se houver outro conhecido. Se for o único endereço, a tela de envio avisa você, mas ainda é possível enviar.

Um e-mail é considerado devolvido quando o servidor de e-mail informa que o endereço não existe ou depois de 3 falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado para ele é entregue.

Se um filtro ocultar um relatório de entrega, o aviso de devolução ainda será registrado. O relatório não aparece na Caixa de entrada nem cria uma tarefa ou envia uma notificação.

Se você escreveu para a mesma pessoa em dois endereços da mesma caixa de e-mail e um deles devolver a mensagem, um follow-up usará o endereço válido e a conversa de e-mail correspondente. Mesmo que Pessoas não associe esses endereços, [um reenvio pode indicar qual endereço usar](follow-ups.md).

## Cargo e foto

Pessoas com um endereço de uma empresa recebem um cargo, uma foto, um perfil do LinkedIn e uma cidade, consultados da mesma forma que os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta usa apenas o nome da pessoa e o domínio da empresa. Para obter uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o próprio endereço. Desative a consulta em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na Web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a pesquisa na Web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre a pessoa, a página também mostra o texto de apresentação, desde quando ela ocupa o cargo atual e os dois cargos anteriores. A preparação também usa essas informações, mas só mostra o texto de apresentação quando a pessoa não tem uma biografia própria.

Suas conexões recebem mais informações com o que já consultaram: cargo, telefone e fuso horário do Slack; biografia e localização do X; título profissional e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare, quando o próprio serviço a mantém. Passe o cursor sobre a linha abaixo do nome para ver a origem da informação.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram das pessoas são obtidas pela sincronização do WhatsApp e pela conexão com os chats do Telegram: até 50 consultas por dia em cada serviço, apenas para pessoas que já estão no Graph. Os grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tem foto quando você a salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena de uma foto profissional acompanha o registro compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, e fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus endereços e números, inclusive aliases, são sempre seus, nunca de alguém no Graph. Se você pesquisar por si mesmo ou adicionar alguém usando um dos seus endereços, **Sobre você** será aberto. Uma importação ignora sua própria linha.

Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, com apenas as palavras que indicam a função, como um cargo. Não basta alguém dizer que é seu contador ou cliente. É preciso haver informações do seu lado também, como suas próprias mensagens ou reuniões com a pessoa. The Machine não espera sua confirmação. Se estiver errado, **Editar** na página da pessoa corrige a informação. Você também pode usar **⋯** na linha correspondente em **Mudanças recentes**. The Machine aprende com suas alterações.

## O que sabe sobre alguém

As informações sobre a pessoa ficam na página dela, em **Conhecido sobre**. Aprendizado mantém as informações gerais. **Adicionar** salva mais uma informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre** a pessoa transforma a informação novamente em algo geral, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu sobre ela: uma função, onde alguém trabalha, como duas pessoas se relacionam, um fato ou uma mudança no projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para colocar um projeto de volta onde estava. São exibidas três linhas. **Mostrar mais** exibe as demais.

Alguém que sua Machine atualizou hoje aparece com um pequeno ponto na lista de Pessoas, e **4 pessoas atualizadas hoje**, no topo da lista, mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela. Em um projeto, **Cuidar disso** transfere o projeto inteiro como um objetivo para sua Machine trabalhar (veja [Objetivos](dashboard.md)).
