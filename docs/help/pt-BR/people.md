---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato, da página e do resumo à linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 396d8f1f0ae73f3f
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, a partir das suas mensagens e reuniões. Newsletters, recibos e outros envios não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) é associada à organização, não a uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

A página começa com a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias"; contatos mais antigos aparecem com a data. Passe o cursor sobre a data para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, junto com a origem da informação (Google Contacts, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como no caso de um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou e a empresa ou o sobrenome da pessoa corresponde.

Se a página mostrar **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte inferior da página.

## Resumo

Algumas linhas curtas no topo da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todos os envolvidos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes de exibi-la. Geralmente, isso acontece uma vez por dia. Se algo relacionado à pessoa mudar, como um novo prazo ou um pedido retirado, o resumo é atualizado em algumas horas.

Uma informação vaga não aparece. Se não houver nada específico para dizer, não há resumo. Cada linha leva à origem da informação: mensagens do mesmo dia aparecem agrupadas em uma data, com a quantidade de mensagens, e abrem juntas.

Use **Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** faz com que ela volte a cuidar do resumo.

As preparações para reuniões usam esse resumo, mas só as linhas relacionadas ao tipo de tarefa, Trabalho ou Pessoal. O resumo fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma origem por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, da mais próxima para a mais distante. **Mostrar todos os próximos** exibe as demais. A reunião mostra quem participou, com cada pessoa listada uma só vez. As reuniões com anotações ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que as regras de compartilhamento permitem. Em uma página, **Equipe**, acima da Linha do tempo, adiciona o que colegas compartilharam. Cada item mostra quem compartilhou. **Meus** mostra apenas os seus itens.

### Responder pela linha do tempo

Clique em uma mensagem para lê-la. Um chat que aceita respostas abre como uma conversa, pela linha do tempo, pela Busca, pela Caixa de entrada ou por uma tarefa, com o campo de texto na parte inferior. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita respostas abre na conversa, com a mensagem mais recente aberta e as opções **Responder**, **Responder a todos** e **Encaminhar** abaixo. A resposta vai para a mesma conversa, com **Para** e **Assunto** preenchidos.

A conversa de e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no alto da tela. As mensagens mais antigas ficam recolhidas em uma linha. Toque em uma delas para abri-la. As mensagens não lidas ficam abertas. Em uma conversa longa, a primeira e a última mensagem aparecem. Clique em **mensagens anteriores** para ver as demais. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no topo de um chat ou e-mail, como no WhatsApp, para abrir **Informações da conversa**: com quem você está falando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo, aparecem as tarefas relacionadas (**Mostrar concluídas** para ver as que já foram concluídas), fotos, arquivos e links das mensagens, as pessoas e todas as organizações que o Graph associa a elas, com seus domínios.

Cada item abre sua própria página. Voltar leva às Informações da conversa no ponto em que você parou e, depois, à conversa. O nome de um remetente em uma conversa de e-mail também abre a página da pessoa. Pessoas que o Graph ainda não conhece aparecem sem link.

Um grupo, canal ou e-mail enviado a várias pessoas mostra o grupo no topo, com o nome dele (um canal do Slack aparece como #nome), não com o nome ou a foto de quem escreveu por último. Um grupo do Telegram mostra a própria foto. As informações do grupo listam todas as pessoas que já escreveram nele, da mais recente para a mais antiga, e depois os demais integrantes do WhatsApp, Telegram ou Slack, por nome. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter, para abri-la da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Uma conversa que não aceita respostas por aqui também abre para leitura, com uma linha na parte inferior explicando o motivo. Por exemplo, uma publicação sua em um canal do Slack, já que as respostas enviadas daqui vão para uma só pessoa.

Um chat aparece como em um app de mensagens. No topo, você vê a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte inferior. Role para cima para ver as mensagens anteriores. Digite no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para começar uma nova linha. No celular, Enter adiciona uma nova linha, e o teclado só abre quando você toca no campo.

No celular, a mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista no ponto em que você parou.

Uma resposta de e-mail aparece como no Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor já fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se você tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do seu texto.

A seta para voltar retorna à conversa e mantém o que você escreveu como rascunho no final. Para descartá-lo, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe de papel: dentro do campo do WhatsApp ou no topo de uma resposta de e-mail. No celular, toque na câmera ao lado para tirar uma foto. Em um chat, o botão da câmera sai do caminho enquanto você digita. Os arquivos podem ser enviados pelo WhatsApp e por e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo. No WhatsApp, só é possível enviar um arquivo por mensagem, e o texto digitado aparece abaixo dele. Em um e-mail, é possível anexar até cinco arquivos.

Pressione **Encaminhar**, abaixo da conversa de e-mail, para enviar a outra pessoa. O e-mail é enviado como uma nova mensagem, não na conversa original, com o e-mail e os anexos abaixo do seu texto. Remova um anexo tocando no ×.

Pressione o ícone de brilho (**Criar rascunho para mim**) para gerar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮**, no canto superior direito, tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita respostas também tem **Informações da conversa** e **Abrir no**.

Se você fechar a janela sem enviar, o texto fica salvo para a próxima vez. Ele aparece em Atividade como qualquer mensagem que você enviar. Se não for possível enviar, o texto fica em uma tarefa para você enviar por lá.

**Responder** aparece apenas quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo indicado na página delas. A opção que você escolher (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, além de familiares ou amigos para você (uma esposa, um pai), são classificados como Pessoal, seja qual for o endereço usado para escrever. Sua equipe nunca tem acesso aos contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo de Pessoas ou **+** na barra superior do celular. Informe um nome e, se tiver, o e-mail e a organização. Se já houver alguém parecido no seu Graph, essa pessoa aparece primeiro no formulário para você abrir a página existente. **Adicionar** abre a nova página.

A pessoa que você adicionar fica na lista mesmo sem mensagens. A primeira mensagem dela será associada à página.

## Editar alguém

**Editar**, no topo da página, permite mudar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e os e-mails da pessoa, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você anotar o que quiser lembrar. As notas são mantidas ao mesclar pessoas. **Salvar** guarda as alterações; **Cancelar** mantém tudo como estava.

Suas alterações são mantidas mesmo quando os dados da pessoa são consultados novamente e depois de usar **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para usar novamente o valor encontrado na consulta. Se apagar o nome, o nome usado nas mensagens da pessoa volta a aparecer.

Para mudar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma das fotos encontradas para a pessoa ou **Remover foto**. Antes de salvar, recorte a imagem: arraste para movê-la dentro do círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom até a imagem inteira caber. Fotos grandes do celular são reduzidas e giradas para a posição correta. **Salvar** atualiza a foto em todos os lugares. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se são a mesma pessoa, e o topo de Pessoas mostra quantos possíveis duplicados existem. **Revisar** abre a lista em **Mesma pessoa?**. **Mesclar** junta as páginas, incluindo todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém as páginas separadas permanentemente. Sua resposta aparece no par por um momento, e depois ele sai da lista. A lista desaparece quando não houver mais nada para analisar.

Uma pessoa com um endereço que só se parece com outro que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerida como a mesma pessoa. Só você pode atribuir uma função a ela.

Um nome, sozinho, nunca basta para associar pessoas de domínios diferentes, já que qualquer um pode usar o mesmo nome. Dois endereços de domínios diferentes só são sugeridos quando algo mais os associa, como as mesmas pessoas ou um projeto pequeno. Para nomes que só têm o primeiro nome em comum ("Sam" e "Sam Lee"), é preciso mais: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Uma pessoa que usa seu nome em um endereço que não é seu nunca é sugerida como correspondência. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando duas pessoas de domínios diferentes só têm o primeiro nome em comum, como "Sam" e "Sam Lee", elas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Se o único dado em comum for o primeiro nome e houver uma reunião marcada a partir de um chat, ou se o endereço pertencer a alguém que você já conhecia e apenas a pessoa no chat disser que é dela, The Machine pergunta a você. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou o de uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e alguém com quem você conversa pessoalmente, tendo apenas um nome em comum, não são associados automaticamente. Eles aparecem como uma pergunta.

**Mesclar todos** mescla de uma vez todos os pares da lista, exceto os que você marcou como **Não é a mesma**. Se você usar **Desfazer** logo depois, todas as mesclagens serão desfeitas.

Para associar duas pessoas por conta própria, abra uma delas, depois escolha **⋯**, **Mesma pessoa que…** e selecione a outra. A página da pessoa mesclada mostra os motivos em **Mesclado de**, com **Desfazer** para separar as páginas novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, escolha **Excluir**. A pessoa e o que sua Machine sabe sobre ela serão removidos: o registro, os endereços, os dados encontrados em consultas, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas relacionadas a essa pessoa continuam, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversário do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado a alguém é devolvido, o endereço aparece como **Devolvido**, junto com a data, e outro endereço da pessoa aparece primeiro. Novos rascunhos não serão enviados para esse endereço se houver outro conhecido. Se for o único endereço, a tela de envio avisa você, mas ainda é possível enviar.

Um e-mail é considerado devolvido quando o servidor de e-mail informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O aviso desaparece quando a pessoa escreve novamente usando esse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço de e-mail corporativo podem ter cargo, foto, perfil do LinkedIn e cidade encontrados, como explicado em [Dados da organização](organization-data.md). Em uma Machine hospedada, a consulta usa apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na web antes de uma primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes de uma primeira reunião e a busca na web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre a pessoa, a página também mostra o texto de apresentação, há quanto tempo ela está no cargo atual e os dois cargos anteriores. As preparações também usam essas informações. O texto de apresentação só é usado quando a pessoa não tem uma biografia própria.

Suas conexões são complementadas com informações que já foram consultadas: cargo, telefone e fuso horário do Slack; biografia e localização do X; título e foto do LinkedIn; cargos do Google Contacts e Salesflare; e foto de um contato do Salesflare, se ele tiver uma. Passe o cursor sobre a linha abaixo do nome para ver a origem da informação.

O Outlook adiciona as fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são adicionadas pela sincronização do WhatsApp e pela conexão com seus chats do Telegram: até 50 por dia em cada app, apenas para pessoas que já estão no seu Graph. Nada é enviado a elas. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que não tenha uma, quando você salva a importação ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma pequena cópia da foto de trabalho acompanha o registro compartilhado da pessoa. Fotos do Google Contacts, WhatsApp, Telegram ou Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus endereços e números, incluindo seus aliases, sempre são seus e nunca pertencem a alguém no seu Graph. Se você buscar por si mesma ou adicionar alguém usando um dos seus endereços, a página **Sobre você** será aberta. Uma importação ignora sua própria linha.

A página Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar suas informações de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, com apenas as palavras que indicam a função, como um cargo. Alguém dizer que é seu contador ou cliente não basta. Também é preciso haver informações do seu lado, como suas próprias mensagens ou reuniões com essa pessoa. Você não precisa confirmar nada. Se estiver errado, use **Editar** na página da pessoa ou **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas alterações.

## O que a Machine sabe sobre alguém

As informações sobre a pessoa aparecem na página dela, em **Informações conhecidas**. O Aprendizado mantém as informações gerais. Use **Adicionar** para incluir mais uma com suas próprias palavras. Cada informação tem um menu:

- **Editar** permite alterá-la ali mesmo.
- **Não é sobre** a pessoa transforma a informação em um fato geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

A seção **Mudanças recentes**, recolhida logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine mudou ou aprendeu sobre ela: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para colocar um projeto de volta no lugar. Três linhas aparecem; **Mostrar mais** exibe as demais.

Uma pessoa cuja página sua Machine atualizou hoje aparece com um ponto na lista de Pessoas, e **4 pessoas atualizadas hoje** no topo da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre essa pessoa, organização ou projeto.
