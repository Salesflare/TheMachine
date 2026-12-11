---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: perfil, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: ff616b87aef29d0f
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, a partir das suas mensagens e reuniões. Newsletters, recibos e outros envios não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) conta como pertencente à organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Perfil de alguém

No início, aparecem a foto, o nome, o cargo, a organização e o local da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversa todo dia · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem como uma data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: os telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, com a indicação de onde veio (Contatos do Google, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: os outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- As **Pessoas** e os **Projetos** dos quais ela faz parte, o que está **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo** dela.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como no caso de um e-mail de trabalho com o endereço pessoal da pessoa em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou ali e o sobrenome ou a empresa corresponde.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte inferior da página.

## Resumo

Algumas linhas curtas no início do perfil de uma pessoa: o que foi decidido, perguntado, planejado ou prometido, com o nome de todos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Em geral, uma vez por dia; em poucas horas, quando algo relacionado à pessoa muda, como um novo prazo ou um pedido retirado.

Uma linha vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada linha tem um link para a origem: mensagens do mesmo dia compartilham uma data com a quantidade de mensagens e podem ser abertas juntas.

**Editar** para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

As preparações para reuniões usam esse resumo, mas apenas as linhas relacionadas ao lado daquela tarefa, Trabalho ou Pessoal. O resumo fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e seus resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e movimentações de projetos. Os filtros na parte superior mostram uma fonte de cada vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no início, em **Em breve**, da mais próxima para a mais distante. **Mostrar todos os próximos** mostra as demais. Uma reunião mostra quem participou, cada pessoa uma vez. Quando há notas ou uma transcrição, aparece **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Na página, **Equipe**, acima da linha do tempo, adiciona o que as pessoas da equipe compartilharam, com a indicação de quem enviou cada item. **Meus** mostra apenas os seus itens.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que aceita respostas abre como o próprio chat, seja pela linha do tempo, pela Busca, pela Caixa de entrada ou por uma tarefa. O campo de texto fica na parte inferior. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita respostas abre como uma conversa, com a mensagem mais recente aberta e **Responder**, **Responder a todos** e **Encaminhar** abaixo dela. A resposta vai para essa conversa, com os campos **Para** e **Assunto** preenchidos.

O assunto de uma conversa por e-mail aparece em destaque na parte superior, e cada mensagem aparece em um cartão, com a mais recente no início da tela. As mensagens mais antigas ficam recolhidas em uma linha. Toque em uma para abrir. As mensagens não lidas ficam abertas. Em conversas longas, a primeira e a última mensagem aparecem. Clique em **mais mensagens** para ver as outras. Toque em **para …**, abaixo de um remetente, para ver De, Para, Cc e a data. Os anexos aparecem como cartões que você pode abrir ou baixar.

Toque no nome, na foto ou no espaço vazio do cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também pode encontrar essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle pressionado fica realçado por alguns instantes.

Na Caixa de entrada em uma tela grande, as Informações da conversa abrem ao lado da conversa. No celular, elas abrem em uma tela própria. Role para baixo para ver as seções seguintes.

As Informações da conversa mostram com quem você está conversando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo, aparecem as tarefas (**Mostrar concluídas** para as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Os itens com um perfil no Graph abrem a página correspondente. Voltar leva você de volta à conversa e às informações que abriu.

Um grupo, canal ou e-mail enviado a várias pessoas mostra o próprio nome na parte superior (um canal do Slack aparece como #nome). Grupos do WhatsApp e Telegram mostram a própria foto, quando disponível. As Informações da conversa listam primeiro, da mais recente para a mais antiga, as pessoas que enviaram mensagens. Depois, aparecem os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abrir a conversa da mesma forma. Em uma tela grande, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, uma linha na parte inferior explica o motivo.

Em um [canal do Slack ou DM em grupo](slack.md#what-it-can-send), escreva no campo para publicar na conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Depois que você pressionar **Enviar**, sua mensagem aparecerá na parte inferior.

As mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Os outros apps não mostram essas marcas.

Na Caixa de entrada lado a lado, a conversa de e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** continuam visíveis à direita e, por isso, não aparecem no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto de quem enviou uma mensagem de chat, em um nome no cabeçalho de e-mail ou em **Informações da conversa**, ou em uma @menção que The Machine reconheça. Se houver um perfil, ele abrirá no Graph. Volte para continuar lendo de onde parou.

Se não houver perfil, o nome abre um menu com o endereço ou o número da pessoa, quando disponível. **Mensagem** abre uma conversa individual existente da mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** inicia uma tarefa com o nome da pessoa. Pressionar Enter ou Espaço com o nome selecionado leva à primeira ação. Pressione Escape para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e **Tentar de novo** se não for possível acessá-la.

Um chat se parece com um app de mensagens. Na parte superior, aparecem a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o app logo abaixo. A conversa ocupa a tela, com a mensagem mais recente na parte inferior. Role para cima para ver as mensagens mais antigas. Escreva no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para começar uma nova linha. No celular, Enter inicia uma nova linha, e o teclado só abre quando você toca no campo.

Os chats ficam na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando chegar uma nova, selecione **Novas mensagens** para ir até o final.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar no canto superior esquerdo ou use o botão Voltar do celular para retornar à lista, no ponto em que você parou.

Uma resposta de e-mail funciona como no Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor já fica no texto da resposta. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, ficam abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os nomes aparecem em uma linha: clique nela para mudar os campos Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar, e inclui **Editar assunto** e **Abrir em janela separada**, que abre a resposta na janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** por alguns segundos.

No celular, ou depois de **Abrir em janela separada**, a seta para voltar leva você à conversa e mantém o que escreveu como rascunho no final dela. Para descartá-lo, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou na parte superior de uma resposta de e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai do caminho enquanto você escreve. Os arquivos são enviados pelo WhatsApp e por e-mail. Os outros chats permitem enviar apenas texto. Cada arquivo aparece acima do campo, com um × para removê-lo. O WhatsApp aceita um arquivo por mensagem, e o texto que você escrever fica abaixo dele. Um e-mail aceita até cinco arquivos.

Pressione **Encaminhar** abaixo de uma conversa de e-mail para enviá-la a outra pessoa. Ela será enviada como um novo e-mail, não na conversa original, com o e-mail e os anexos abaixo do seu texto. Remova um anexo com o × correspondente.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar enviar. O menu **⋮** no canto superior direito inclui **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita resposta também tem **Informações da conversa** e **Abrir no** nesse menu.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um ícone de i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também inclui **Abrir na Caixa de entrada** se a conversa estiver na sua Caixa de entrada. A mesma mensagem abre lá. O botão Voltar do navegador leva você de volta à página de onde veio a conversa.

Depois que você pressiona enviar, a conversa continua aberta e sua mensagem aparece imediatamente no canto inferior direito, com "Enviando…" até ser enviada. Se não for enviada, aparece **Não enviado**. Pressione **Tentar novamente** para enviá-la de novo. Quando o app sincroniza a resposta, a mesma mensagem mostra o horário de envio.

Se você fechar a janela sem enviar, seu texto fica salvo para a próxima vez. Ele aparece em Atividade, como qualquer mensagem que você enviar. Se não for possível programar **Enviar mais tarde** ou configurar um encaminhamento, o envio fica em uma tarefa para você fazer por lá.

**Responder** só aparece quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas pelo tipo definido no perfil delas. Sua escolha (**Editar**) prevalece. Caso contrário, sua Família e seus Amigos, e as pessoas para quem você é da família ou amigo (uma esposa, um pai), são classificados como Pessoal, independentemente do endereço de onde escrevem. Sua equipe nunca vê contatos Pessoais.

## Adicionar alguém

**Nova pessoa**, no início da seção Pessoas, ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se alguém parecido já estiver no seu Graph, o formulário mostrará essa pessoa primeiro para que você possa abrir o perfil existente. **Adicionar** abre o novo perfil.

A pessoa que você adiciona continua no Graph mesmo que ainda não tenha mensagens. A primeira mensagem é associada a ela.

## Editar alguém

**Editar**, no início do perfil, permite mudar o nome, cargo, organização, localização, LinkedIn, telefones e e-mails da pessoa, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você guardar o que quiser lembrar. As notas são mantidas quando os perfis são mesclados. **Salvar** aplica as alterações. **Cancelar** mantém tudo como estava.

Suas alterações são mantidas, inclusive quando os dados da pessoa são consultados novamente e após **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para usar novamente o valor consultado. Se apagar o nome, o nome das mensagens será restaurado.

Para mudar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma das fotos encontradas para a pessoa ou escolha **Remover foto**. Antes de salvar, corte a imagem: arraste para reposicioná-la no círculo e use o controle deslizante, a roda do mouse ou um gesto de pinça para ajustar o zoom até a foto inteira caber. Fotos grandes do celular são reduzidas automaticamente e ficam na orientação certa. **Salvar** atualiza a foto em todos os lugares de uma vez. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, o perfil pergunta se são a mesma pessoa, e a parte superior da seção Pessoas informa quantas possíveis duplicatas existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** combina tudo, incluindo mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados. Sua resposta aparece por alguns instantes no par, que depois sai da lista. A lista desaparece quando não houver mais pares para revisar.

Uma pessoa com um endereço que só parece com outro que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerida como a mesma pessoa. Só você pode atribuir uma função a ela.

Um nome sozinho nunca basta para associar pessoas de dois domínios, porque qualquer pessoa pode usar o mesmo nome. Dois endereços de domínios diferentes só são sugeridos quando algo mais os relaciona, como as mesmas pessoas ou um projeto pequeno. Para nomes que só têm o primeiro nome em comum ("Sam" e "Sam Lee"), é preciso mais: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Nunca é sugerida como correspondência uma pessoa que use seu nome em um endereço que não seja seu. Em vez disso, adicione seus outros endereços em Configurações, em [Seus endereços](settings.md#your-addresses).

Quando só o primeiro nome coincide em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Se só o primeiro nome coincidir com o de alguém em uma reunião criada a partir de um chat, ou se o endereço for de alguém que você já conhecia e apenas a pessoa no chat disser que é dela, você será consultado. The Machine nunca abre um link para verificar.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente. Eles aparecem como uma possível correspondência.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. **Desfazer** logo depois separa todos novamente.

Para associar duas pessoas por conta própria, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e o outro perfil. O perfil combinado lista o motivo em **Mesclado de**, com a opção **Desfazer** para separá-los novamente.

## Excluir alguém permanentemente

No perfil, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, escolha **Excluir**. Isso remove a pessoa e tudo que sua Machine sabe sobre ela: o perfil, endereços, dados consultados, mensagens trocadas apenas entre vocês e notas sobre ela.

As tarefas que envolvem essa pessoa são mantidas, mas o nome é removido. Ela não será adicionada novamente, inclusive por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Essa ação não pode ser desfeita.

## E-mail devolvido

Quando um e-mail enviado a alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa passa a ser o principal. Se houver outro endereço conhecido, novos rascunhos nunca serão enviados para o endereço devolvido. Se for o único, a tela de envio avisa, mas você ainda pode enviar.

Um e-mail conta como devolvido quando o servidor de e-mail informa que o endereço não existe ou após três falhas temporárias ao longo de uma semana. O aviso desaparece quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado a ele é entregue.

## Cargo e foto

Pessoas com um endereço de empresa têm cargo, foto, LinkedIn e cidade consultados, como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para encontrar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative a consulta em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a leitura de sites antes da primeira reunião e a busca na web (veja [Prontas para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações, o perfil também mostra a descrição da pessoa, desde quando ela ocupa o cargo atual e os dois cargos anteriores. As preparações também usam essas informações, mas só incluem a descrição quando a pessoa não tem uma biografia própria.

Suas Conexões ganham mais informações com o que já foi consultado: cargo, telefone e fuso horário do Slack; biografia e local do X; título e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare, quando ele mesmo a mantém. Passe o cursor sobre a linha abaixo do nome para ver de onde veio a informação.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos de perfil do WhatsApp e Telegram vêm da sincronização do WhatsApp e da conexão com os chats do Telegram: até 50 consultas por dia para cada serviço, somente para pessoas que já estão no seu Graph. Os grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tem foto quando você salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho acompanha o perfil compartilhado de alguém. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, inclusive os aliases, são sempre seus, nunca de alguém no seu Graph. Se você pesquisar por si ou adicionar alguém com um dos seus endereços, **Sobre você** será aberto, e uma importação ignorará sua própria linha.

A seção Sobre você lista seus endereços e informa de onde veio cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu próprio contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem no perfil, em **Para você**, apenas com as palavras que indicam a função, como um cargo. Alguém dizer que é seu contador ou cliente não basta. Também é preciso haver informações do seu lado, como suas próprias mensagens ou reuniões com essa pessoa. Nada fica aguardando sua confirmação. Se algo estiver errado, **Editar** no perfil corrige. Você também pode usar **⋯** na linha correspondente em **Mudanças recentes**. The Machine aprende com suas alterações.

## O que ela sabe sobre alguém

Os fatos sobre a pessoa ficam no perfil, em **Conhecido sobre**. A seção Aprendizado reúne os fatos gerais. **Adicionar** salva mais um fato com suas próprias palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre** a pessoa transforma o fato em uma informação geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhida logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu sobre ela: uma função, o local de trabalho, a relação entre duas pessoas, um fato ou a movimentação de um projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para devolver um projeto ao lugar anterior. Três linhas aparecem. **Mostrar mais** exibe as outras.

Uma pessoa que sua Machine atualizou hoje aparece com um pequeno ponto na lista Pessoas, e **4 pessoas atualizadas hoje**, no início da lista, mostra os nomes. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
