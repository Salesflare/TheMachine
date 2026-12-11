---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: páginas, resumos e linhas do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1ca010870b5fd7a7
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, a partir das suas mensagens e reuniões. Newsletters, recibos e outros envios não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) é considerada da organização, não uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

A página começa com a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversa todo dia · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem com a data. Passe o cursor sobre ela para ver a data exata. Logo abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, junto com a origem da informação (Contatos do Google, Google Agenda, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e sua **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que se trata da mesma pessoa, por exemplo, um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou e o sobrenome ou a empresa corresponde.

Se aparecer a mensagem **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte inferior da página.

## Resumo

Algumas linhas curtas no início da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Em geral, uma vez por dia. Quando algo relacionado à pessoa muda, como um novo prazo ou um pedido retirado, o resumo é atualizado em algumas horas.

Uma linha vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada linha leva ao conteúdo de origem: mensagens do mesmo dia compartilham uma data com a quantidade de mensagens, e abrem juntas.

Use **Editar** para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

As preparações para reuniões usam esse resumo, mas só as linhas do lado daquela tarefa, Trabalho ou Pessoal. Ele fica na sua Machine. Sua equipe nunca vê o resumo.

## Linha do tempo

Toda página de pessoa ou organização tem uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros na parte de cima mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no alto, em **Em breve**, da mais próxima para a mais distante. **Mostrar todos os próximos** mostra as demais. Uma reunião mostra quem participou, com cada pessoa listada uma vez. Reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da linha do tempo, mostra o que as outras pessoas da equipe compartilharam, com a indicação de quem enviou cada item. **Meus** mostra apenas os seus itens.

### Responder pela linha do tempo

Clique em uma mensagem para lê-la. Um chat que aceita respostas abre como o próprio chat, a partir da linha do tempo, da Busca, da Caixa de entrada ou de uma tarefa, com o campo de texto na parte inferior. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros apps.

Um e-mail que aceita respostas abre como uma conversa, com a mensagem mais recente aberta e as opções **Responder**, **Responder a todos** e **Encaminhar** abaixo. A resposta vai para essa conversa, com os campos **Para** e **Assunto** preenchidos.

Em uma conversa por e-mail, o assunto aparece em destaque na parte de cima e cada mensagem aparece em um cartão, com a mais recente no topo da tela. Mensagens mais antigas ficam recolhidas em uma linha. Toque em uma para abri-la. Mensagens não lidas ficam abertas. Em conversas longas, a primeira e a última mensagem aparecem. Clique em **mais mensagens** para ver as outras. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou no espaço vazio no cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também encontra essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, só o controle tocado fica destacado por um instante.

Na Caixa de entrada em uma tela larga, as informações da conversa aparecem ao lado dela. No celular, abrem em uma tela própria. Role para baixo para ver as seções seguintes.

As informações da conversa mostram com quem você está conversando, o número ou endereço da pessoa, o canal, **Perfil** e **Nova tarefa**. Abaixo, aparecem as tarefas da conversa (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Cada item abre sua própria página. Voltar leva à conversa e a qualquer informação que você tenha aberto. O nome de um remetente em uma conversa por e-mail também abre a página da pessoa. Pessoas que o Graph ainda não conhece aparecem sem link.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o próprio nome no topo (um canal do Slack aparece como #nome). Grupos do WhatsApp e do Telegram mostram a própria foto, quando disponível. As informações da conversa listam primeiro as pessoas que escreveram, da mais recente para a mais antiga, e depois os outros membros listados pelo serviço, em ordem alfabética. A foto ou as iniciais de quem enviou aparecem em cada mensagem.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abrir a conversa da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre as conversas. Se não for possível responder, uma mensagem na parte inferior explica o motivo.

Em um [canal do Slack ou DM em grupo](slack.md#what-it-can-send), digite no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Depois que você pressiona **Enviar**, a mensagem aparece na parte inferior.

As mensagens enviadas pelo WhatsApp mostram [marcas de seleção de entrega e leitura](whatsapp.md#what-it-reads) ao lado do horário. Outros apps não mostram essas marcas.

Na Caixa de entrada lado a lado, a conversa por e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** fica visível à direita e não aparece no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece na hora com a mensagem Carregando… e a opção **Tentar de novo** se não for possível acessá-la.

Um chat aparece como em um app de mensagens. No topo ficam a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte inferior. Role para cima para ver as mais antigas. Digite no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha, e o teclado só aparece quando você toca no campo.

Os chats ficam na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando chegar uma nova, selecione **Novas mensagens** para ir até o fim.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista no ponto em que você parou.

Uma resposta por e-mail aparece como no Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor já fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** quando tiver mais de um endereço. A seta ao lado de **Para** mostra os campos Cco e assunto. Toque em um nome para ver o endereço ou no × ao lado dele para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do seu texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa ainda acima e sua foto ao lado. Os nomes aparecem em uma linha. Clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar, e tem as opções **Editar assunto** e **Abrir em janela separada**, que abre a resposta em uma janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular, ou depois de **Abrir em janela separada**, a seta para voltar retorna à conversa e mantém o que você escreveu como rascunho no fim dela. Para descartá-lo, escolha **Descartar rascunho** em ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou na parte superior de uma resposta por e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai do caminho enquanto você digita. Os arquivos são enviados pelo WhatsApp e por e-mail. Os outros chats só enviam texto. Cada arquivo aparece acima do campo, com um × para removê-lo. O WhatsApp aceita um arquivo por mensagem, e o texto que você digitar aparece abaixo dele. Um e-mail aceita até cinco arquivos.

Pressione **Encaminhar** abaixo da conversa por e-mail para enviar a outra pessoa. A mensagem vai como um novo e-mail, fora da conversa, com o e-mail original e os anexos abaixo do seu texto. Remova um anexo tocando no ×.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar Enviar. O menu **⋮** no canto superior direito tem as opções **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita respostas também tem as opções **Informações da conversa** e **Abrir no**.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver lá. A mesma mensagem abre na Caixa de entrada. O botão Voltar do navegador retorna à página de onde você abriu a conversa.

Depois que você pressiona Enviar, a conversa continua aberta e sua mensagem aparece imediatamente na parte inferior, com o status "Enviando…" até ser enviada. Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para reenviar. A mensagem continua na conversa quando você a abre mais tarde, antes mesmo de o próprio app sincronizá-la.

Se você fechar a janela sem enviar, seu texto será mantido para a próxima vez. Ele aparece em Atividade como qualquer mensagem que você envia. Se não for possível programar **Enviar mais tarde** ou configurar um encaminhamento, a mensagem fica em uma tarefa para você enviar por lá.

**Responder** aparece apenas quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por outras pessoas da equipe não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas pelo tipo definido na página delas. A opção que você escolhe (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, assim como familiares ou amigos seus (uma esposa, um pai), são considerados Pessoais, independentemente do endereço de onde escrevem. Sua equipe nunca vê contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo de Pessoas ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se alguém parecido já estiver no seu Graph, o formulário mostra essa pessoa primeiro para que você possa abrir o cadastro existente. **Adicionar** abre a nova página.

A pessoa que você adiciona continua no Graph mesmo sem mensagens. A primeira mensagem associa as informações a ela.

## Editar alguém

**Editar**, no topo da página da pessoa, permite alterar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e e-mails, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para anotar o que você quiser lembrar. As notas são mantidas durante mesclagens. **Salvar** mantém as alterações. **Cancelar** desfaz as alterações.

Suas alterações são mantidas, inclusive quando os dados da pessoa são pesquisados de novo e depois de usar **Mesclar** e **Desfazer**. Esvazie um campo para voltar a usar o valor pesquisado. Se você apagar o nome, o nome das mensagens será restaurado.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma das fotos encontradas para a pessoa ou escolha **Remover foto**. Antes de salvar, recorte a imagem: arraste-a para posicioná-la no círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom até a imagem inteira caber. Fotos grandes do celular são reduzidas automaticamente e ficam na posição certa. **Salvar** atualiza a foto em todos os lugares de uma vez. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas talvez sejam a mesma, a página delas pergunta se são a mesma pessoa, e o topo de Pessoas mostra quantos possíveis duplicados há. **Revisar** abre os cadastros em **Mesma pessoa?**. **Mesclar** junta os dois, com todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os cadastros separados permanentemente. Sua resposta aparece no par por um instante, e depois ele sai da lista. A lista desaparece quando não há mais nada para confirmar.

Alguém com um endereço que só se parece com um que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca é suficiente para associar pessoas de domínios diferentes, porque qualquer pessoa pode digitar o mesmo nome. Dois endereços de domínios diferentes só são sugeridos quando há outra ligação entre eles, como as mesmas pessoas ou um projeto pequeno. Um primeiro nome sozinho ("Sam" e "Sam Lee") exige mais informações: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que use seu nome em um endereço que não é seu nunca é sugerido. Adicione seus outros endereços em Configurações, em [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome é igual em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando só o primeiro nome coincide com o de alguém de uma reunião marcada por um chat, ou quando o endereço é de alguém que você já conhecia e apenas a pessoa no chat diz que ele é dela, você precisa confirmar. The Machine nunca abre um link para verificar.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente. Eles aparecem como uma pergunta.

**Mesclar todos** mescla todos os pares da lista de uma só vez, exceto os que você marcou como **Não é a mesma**. Use **Desfazer** logo em seguida para separá-los novamente.

Para associar duas pessoas por conta própria, abra uma delas, depois escolha **⋯**, **Mesma pessoa que…** e selecione a outra. A página de uma pessoa mesclada mostra o motivo em **Mesclado de**, com a opção **Desfazer** para separá-las novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, escolha **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o cadastro, os endereços, os dados pesquisados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas que envolvem essa pessoa continuam, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook que tenha o nome ou o endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Novos rascunhos nunca são enviados para esse endereço quando outro endereço é conhecido. Se for o único endereço, uma mensagem de aviso aparece na tela de envio, mas você ainda pode enviar.

Um e-mail é considerado devolvido quando o servidor de e-mail informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O status é removido quando a pessoa escreve usando esse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço da empresa recebem um cargo, uma foto, o LinkedIn e a cidade, pesquisados como os [dados da organização](organization-data.md). Em uma Machine hospedada, a pesquisa usa apenas o nome e o domínio da empresa da pessoa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o próprio endereço. Desative a busca em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na Web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta a sites antes da primeira reunião e a pesquisa na Web (veja [Prepare-se para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a pesquisa encontra informações sobre alguém, a página também mostra o texto de apresentação, desde quando a pessoa está no cargo atual e os dois cargos anteriores. As preparações também usam essas informações. O texto de apresentação só é usado quando a pessoa não tem uma biografia própria.

Suas Conexões ganham mais informações a partir do que já leram: cargo, telefone e fuso horário do Slack; biografia e localização do X; título e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare, quando o próprio Salesflare a mantém. Passe o cursor sobre a linha abaixo do nome para ver a origem da informação.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos de perfil do WhatsApp e do Telegram vêm da sincronização do WhatsApp e da conexão com os chats do Telegram: até 50 buscas por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tenha foto quando você salva a tarefa ([Rotinas](routines.md)). As fotos ficam na sua Machine.

Em um [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma pequena cópia de uma foto de trabalho acompanha o registro compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, além das fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre seus, nunca de alguém no seu Graph. Ao procurar por você ou adicionar uma pessoa com um dos seus endereços, **Sobre você** é aberto. Uma importação também ignora sua própria linha.

Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a alguém da equipe ou a um amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa em **Para você**, apenas com as palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não é suficiente. Também são necessárias informações suas, como suas próprias mensagens ou reuniões com essa pessoa. Não é preciso esperar que você confirme. Se estiver errado, use **Editar** na página da pessoa ou **⋯** na linha correspondente em **Mudanças recentes**. A assistente aprende com suas alterações.

## O que ela sabe sobre alguém

Os fatos sobre a pessoa aparecem na página dela, em **Informações conhecidas**. Aprendizado mantém os fatos gerais. Use **Adicionar** para incluir outro fato com suas próprias palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre** a pessoa transforma o fato novamente em uma informação geral, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhida logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança no projeto. Cada linha tem a data e a origem. Toque na origem para ler a mensagem.

Quando uma linha estiver errada, use **⋯** para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para devolver um projeto ao lugar onde estava. Três linhas aparecem de início. **Mostrar mais** exibe as demais.

Uma pessoa que sua Machine atualizou hoje tem um pequeno ponto na lista Pessoas. No topo da lista, **4 pessoas atualizadas hoje** mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
