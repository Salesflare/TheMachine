---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: página, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: cca8b60acbaf0325
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada uma tem seus próprios filtros: veja [O Graph](graph.md).

Pesquise um nome ou descreva quem você está procurando, como *advogados em Londres*: veja [Pesquisa](graph.md#search).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) conta para a organização, não como uma pessoa, mesmo depois que você escreve para ela.

Alguém aparece na lista assim que o nome chega. Um chat cujo remetente ainda não tem nome fica na Caixa de entrada e entra em Pessoas quando o nome chega. O nome de um serviço (LinkedIn, Slack) nunca é usado como o nome da pessoa.

## Página de alguém

O link na parte superior leva de volta ao lugar onde você abriu a página: **Caixa de entrada**, **Tarefas** ou **Calendário**, ou **Pessoas**, se você abriu a página pela lista de Pessoas. O link funciona da mesma forma no computador e no celular.

A página começa com a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem como uma data. Passe o cursor sobre ela para ver a data exata. Abaixo ficam:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, com a origem da informação (Contatos do Google, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, como contato de Trabalho ou Pessoal, e sua Família ou Fleet, com **Ver no Fleet**.
- **Network** (em **Com você**): se nenhuma Machine for encontrada, **Convidar para a The Machine** permite criar um convite. No celular, o botão de convite fica abaixo do status.
- **Documentos**: os arquivos do Google Docs e do Word que a pessoa possui ou editou por último, do mais recente ao mais antigo. Veja [Documentos](docs.md#on-people-and-projects).
- **Também em**: outros lugares onde vocês conversam. **Slack** abre o perfil da pessoa no Slack ou a conversa mais recente de vocês por lá.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o próprio endereço da pessoa em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou e o nome da empresa ou o sobrenome corresponde.

Se aparecer a mensagem **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se ela continuar aparecendo, abra **Ajuda** e depois **Relatar um bug**.

## Resumo

Algumas linhas curtas na parte superior da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com os nomes de todos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e confere cada linha antes. Isso acontece geralmente uma vez por dia, ou em algumas horas quando algo muda entre vocês, como um novo prazo ou um pedido retirado.

Uma linha vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada linha leva ao conteúdo de origem: mensagens do mesmo dia compartilham uma data e o total de mensagens, e abrem juntas.

Use **Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

A preparação para reuniões usa esse resumo, mas só as linhas do contexto daquela tarefa, Trabalho ou Pessoal. O resumo fica na sua Machine; sua equipe nunca o vê.

## Linha do tempo

Toda página de pessoa ou organização tem uma linha do tempo, da atividade mais recente à mais antiga: e-mails, reuniões e seus resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros na parte superior mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no alto, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** exibe as demais. Uma reunião mostra quem participou, cada pessoa uma única vez. Se houver notas ou transcrição, aparece **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Na página, **Equipe**, acima da linha do tempo, adiciona o que os colegas compartilharam, com o nome de quem compartilhou cada item. **Meus** mostra apenas os seus itens.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que aceita respostas abre como o próprio chat, pela linha do tempo, pela Pesquisa, pela Caixa de entrada ou por uma tarefa, com o campo de texto na parte inferior. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita respostas abre na conversa, com a mensagem mais recente aberta. Abaixo dela aparecem **Responder**, **Responder a todos** e **Encaminhar**. A resposta vai para a mesma conversa, com **Para** e **Assunto** preenchidos.

Uma conversa por e-mail mostra o assunto em destaque na parte superior e cada mensagem em um cartão, com a mais recente no alto da tela. Mensagens mais antigas ficam recolhidas em uma linha: toque em uma para abri-la. As mensagens não lidas ficam abertas. Em conversas longas, a primeira e a última mensagem aparecem. Clique em **mais mensagens** para ver as outras. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou no espaço vazio do cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também pode encontrar essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle pressionado fica realçado por alguns instantes.

Na Caixa de entrada em uma tela grande, as Informações da conversa aparecem ao lado da conversa. No celular, elas abrem em uma tela separada. Role para baixo para ver as seções seguintes.

As Informações da conversa mostram com quem é a conversa, o número ou endereço da pessoa, o canal, **Perfil** e **Nova tarefa**. Abaixo aparecem as tarefas da conversa (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Os itens com um perfil no Graph abrem a própria página. Voltar leva à conversa e às informações que você abriu.

Um grupo, canal ou e-mail para várias pessoas mostra o próprio nome na parte superior (um canal do Slack aparece como #nome). Grupos do WhatsApp e do Telegram mostram a própria foto quando disponível. As Informações da conversa listam primeiro as pessoas que escreveram, começando pela mais recente, e depois os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abri-la da mesma forma. Em uma tela grande, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, uma linha na parte inferior explica o motivo.

Em um [canal do Slack ou mensagem direta em grupo](slack.md#what-it-can-send), digite no campo para publicar na conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Sua mensagem aparece na parte inferior depois que você pressiona **Enviar**.

As mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Outros aplicativos não mostram essas marcas.

Na Caixa de entrada lado a lado, a conversa por e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** ficam visíveis à direita, então você não as verá no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto de quem enviou uma mensagem de chat, em um nome no cabeçalho do e-mail ou em **Informações da conversa**, ou em uma menção com @ que The Machine reconheça. Se houver um perfil, ele será aberto no Graph. Volte para continuar lendo de onde parou.

Se não houver perfil, o nome abre um menu que mostra o endereço ou número, quando disponível. **Mensagem** abre uma conversa individual existente da mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** cria uma tarefa com o nome da pessoa. Pressionar Enter ou Espaço no nome seleciona a primeira ação. Pressione Escape para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e **Tentar de novo** caso não seja possível acessá-la.

Um chat tem a aparência de um aplicativo de mensagens. Na parte superior ficam a foto ou as iniciais da pessoa, com o ícone do aplicativo, o nome dela e o aplicativo logo abaixo. A conversa ocupa a tela, com a mensagem mais recente na parte inferior. Role para cima para ver mensagens mais antigas. Digite no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha, e o teclado só abre quando você toca no campo.

Os chats ficam na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando chegar uma nova, selecione **Novas mensagens** para ir até o final.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar no canto superior esquerdo ou use o botão Voltar do celular para retornar à lista no ponto em que você parou.

A resposta por e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever, com o cursor no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × ao lado dele para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa ainda acima e sua foto ao lado. Os nomes aparecem em uma linha: clique nela para alterar Para, Cc e Cco.

O menu no início permite alternar entre Responder, Responder a todos e Encaminhar. Ele também tem **Editar assunto** e **Abrir em janela separada**, que abre a resposta na janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o texto como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** por alguns segundos.

No celular, ou depois de **Abrir em janela separada**, a seta para voltar leva à conversa e mantém o texto como rascunho no final. Para descartá-lo, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe de papel: dentro do campo do WhatsApp ou do Intercom, ou na parte superior de uma resposta por e-mail. No celular, a câmera ao lado tira uma foto. No chat, ela dá lugar ao campo de texto enquanto você digita. É possível enviar arquivos pelo WhatsApp, Intercom e e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo.

O WhatsApp permite um arquivo por mensagem, e o texto digitado fica abaixo dele. Uma resposta por e-mail ou Intercom aceita até cinco arquivos e precisa ter algum texto.

Pressione **Encaminhar** abaixo da conversa por e-mail para enviar a outra pessoa. A mensagem será enviada como um novo e-mail, fora da conversa, com o e-mail original e os anexos abaixo do seu texto. Remova um anexo pelo × ao lado dele.

Pressione o ícone de brilho (**Criar rascunho para mim**) para gerar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮** no canto superior direito tem **Informações da conversa**, **Abrir no** aplicativo (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita resposta também tem **Informações da conversa** e **Abrir no** nesse menu.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver na sua Caixa de entrada. A mesma mensagem abre lá. O botão Voltar do navegador leva à página de onde você abriu a conversa.

Se você abrir o perfil de alguém pela conversa, Voltar leva à mesma conversa e mantém sua posição de leitura.

O botão mostra **Enviando…** assim que você o pressiona. A conversa continua aberta e sua mensagem aparece na parte inferior. Escolha **Cancelar** ao lado de **Aguardando envio** para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para tentar de novo. A resposta enviada continua na conversa mesmo antes de o próprio aplicativo sincronizá-la.

Quando você abre a conversa por uma [tarefa](cards.md), a resposta enviada conta para essa tarefa. Um lembrete a devolve para **Aguardando outras pessoas**. Quando sua Machine precisa ler o que aconteceu após a resposta, a tarefa mostra que ela foi enviada e que está verificando o que falta.

Se você fechar a janela sem enviar, o texto ficará salvo para a próxima vez. Se não for possível salvar uma resposta depois que você trocou de conversa, um aviso informa que ela não foi enviada. Abra a conversa original para encontrar o rascunho.

Uma resposta enviada aparece em Atividade como qualquer mensagem que você envia. Se um **Enviar mais tarde** ou um encaminhamento foi salvo, mas não pôde ser colocado na fila, ele fica em uma tarefa para você enviar de lá.

**Responder** aparece apenas quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas pelos colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o tipo definido na página delas. A opção que você escolhe (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, e familiares ou amigos para você (como esposa ou pai), são classificados como Pessoal, independentemente do endereço de onde escrevem. Sua equipe nunca tem acesso aos contatos Pessoais.

## Adicionar alguém

**Nova pessoa** na parte superior de Pessoas ou **+** na barra superior do celular. Informe um nome e, se souber, um e-mail e uma organização. Se já houver alguém parecido no seu Graph, o formulário mostra essa pessoa primeiro para que você possa abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adicionar continuará na lista mesmo sem mensagens. A primeira mensagem será associada a ela.

## Editar alguém

**Editar**, na parte superior da página, permite alterar o nome, o cargo, a organização, a cidade, o LinkedIn, os telefones e os e-mails da pessoa, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para anotar o que você quiser lembrar. As notas continuam após uma mesclagem. **Salvar** guarda as alterações. **Cancelar** descarta as alterações.

No computador, se o nome for longo demais para o cabeçalho de edição, ele termina com reticências. Passe o cursor sobre ele ou confira o campo **Nome** para ver o nome completo.

Os campos de edição ocupam toda a largura do conteúdo da página. Há espaço nas linhas de telefone e e-mail para o botão de remoção.

Em **Contato**, o link do LinkedIn mostra o identificador público da pessoa quando disponível. Caso contrário, aparece **Perfil do LinkedIn**. Os dois links abrem o perfil salvo.

Suas alterações permanecem, inclusive quando os dados da pessoa são consultados novamente e após **Mesclar** e **Desfazer**. Limpe um campo para usar novamente o valor encontrado. Se o nome ficar vazio, o nome das mensagens será restaurado.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, uma foto encontrada para a pessoa ou **Remover foto**. Antes de salvar, corte a imagem: arraste para movê-la dentro do círculo e ajuste o zoom com o controle deslizante, a roda do mouse ou um gesto de pinça, até a foto inteira caber. Fotos grandes do celular são reduzidas e ajustadas automaticamente para ficarem na posição correta. **Salvar** atualiza a foto em todos os lugares na hora. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se são a mesma pessoa, e a parte superior de Pessoas mostra quantas possíveis duplicatas existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** combina os perfis, incluindo todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados. Sua resposta aparece no par por alguns instantes, depois ele sai da lista. A lista desaparece quando não há mais nada para confirmar.

Uma pessoa com um endereço que apenas parece com um que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerida como a mesma pessoa. Só você pode atribuir uma função a ela.

Um nome sozinho nunca basta para associar pessoas de dois domínios diferentes, já que qualquer pessoa pode usar o mesmo nome. Dois endereços em domínios diferentes só são sugeridos quando algo mais os associa, como pessoas em comum ou um projeto pequeno. Para nomes que têm o mesmo primeiro nome, como "Sam" e "Sam Lee", é preciso mais: a mesma empresa, o mesmo telefone ou o mesmo perfil do LinkedIn.

Uma pessoa que usa seu nome em um endereço que não é seu nunca é sugerida. Adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando só o primeiro nome corresponde em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo telefone ou perfil do LinkedIn.

Se apenas o primeiro nome corresponder a uma reunião marcada por um chat, ou se o endereço pertencer a alguém que você já conhecia e só a pessoa no chat disser que é dela, você será perguntado. The Machine nunca abre um link para conferir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só compartilham um nome também não são associados automaticamente: aparecem como uma pergunta.

**Mesclar todos** combina todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. **Desfazer** logo depois separa todos de novo.

Para associar duas pessoas por conta própria, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e a outra pessoa. A página do perfil combinado explica a origem em **Associada de**, com a opção **Desfazer** para separá-las de novo.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯, escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e tudo que sua Machine sabe sobre ela: o perfil, os endereços, os dados encontrados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas que envolvem a pessoa permanecem, mas o nome é removido. Ela não será adicionada de novo, nem por uma importação nem por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado a alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Novos rascunhos nunca são enviados para esse endereço quando outro é conhecido. Se for o único endereço, o aviso aparece na tela de envio, mas você ainda pode enviar.

Um e-mail é considerado devolvido quando o servidor de e-mail informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O status é removido quando a pessoa escreve de novo desse endereço ou quando um e-mail enviado para ele é entregue.

Se um filtro ocultar um aviso de entrega, o e-mail ainda será considerado devolvido. O aviso não aparece na Caixa de entrada nem cria uma tarefa ou envia uma notificação.

Se você escreveu para a mesma pessoa em dois endereços pela mesma caixa de e-mail e um deles foi devolvido, um follow-up usa o endereço que funciona e a conversa correspondente.
Mesmo que Pessoas não associe os endereços, [uma tentativa de reenvio pode indicar qual endereço usar](follow-ups.md).

## Cargo e foto

Quem tem um endereço de empresa recebe um cargo, uma foto, dados do LinkedIn e a cidade, consultados da mesma forma que os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta usa apenas o nome e o domínio da empresa. Para a foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a pesquisa na web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra os dados da pessoa, a página também mostra a descrição, desde quando ela ocupa o cargo atual e os dois cargos anteriores. A preparação também usa essas informações, mas só mostra a descrição quando a pessoa não tem uma biografia própria.

Suas conexões são preenchidas com mais informações que já foram consultadas: cargo, telefone e fuso horário do Slack; biografia e cidade do X; título profissional e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare, quando o próprio serviço a mantém. Passe o cursor sobre a linha abaixo do nome para ver a origem dos dados.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram aparecem pelas sincronizações do WhatsApp e pela conexão com os chats do Telegram: até 50 consultas por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tem foto quando você a salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md), em um Fleet de Trabalho, uma cópia pequena da foto profissional acompanha o perfil compartilhado da pessoa. Fotos dos Contatos do Google, do WhatsApp, do Telegram ou do Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre você, nunca outra pessoa no seu Graph. Se você pesquisar por si mesmo ou adicionar alguém usando um dos seus endereços, **Sobre você** será aberto. Uma importação também ignora sua própria linha.

Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu próprio contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, apenas com as palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta: também é preciso haver informações do seu lado, como mensagens suas ou reuniões com essa pessoa. Não é preciso esperar você confirmar. Se estiver errado, **Editar** na página da pessoa corrige, assim como **⋯** na linha correspondente de **Mudanças recentes**. A Machine aprende com suas alterações.

## O que ela sabe sobre alguém

Os fatos sobre a pessoa aparecem na página dela, em **Conhecido sobre**. Aprendizado mantém os fatos gerais. **Adicionar** permite incluir mais um fato com suas próprias palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre** a pessoa transforma o fato em uma informação geral de novo, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu: uma função, onde alguém trabalha, como duas pessoas se relacionam, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma linha estiver errada, use **⋯** para corrigir ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para devolver um projeto ao lugar de antes. Três linhas aparecem. **Mostrar mais** mostra as demais.

Uma pessoa atualizada hoje pela sua Machine tem um pequeno ponto na lista de Pessoas, e **4 pessoas atualizadas hoje** no alto da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa** no menu **⋯** de uma pessoa, organização ou projeto cria uma tarefa sobre ela. Em um projeto, **Cuidar disso** passa o projeto inteiro para sua Machine como um objetivo a ser alcançado (veja [Objetivos](dashboard.md)).
