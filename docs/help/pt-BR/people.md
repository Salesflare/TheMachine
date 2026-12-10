---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você tem contato: páginas, resumos e linhas do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: e85f06a458922f53
---
Todas as pessoas com quem você tem contato, começando pelas mais próximas, nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) conta para a organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

Ela começa com a foto, o nome, o cargo, a organização e o local da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversa todo dia · último contato ontem · próxima reunião terça-feira, 27 de outubro"). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem como uma data. Passe o cursor sobre a data para ver o dia exato. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, com a indicação de onde veio (Contatos do Google, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre o perfil da pessoa no Slack ou a conversa mais recente de vocês por lá.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho que tem o endereço pessoal em cópia. Isso também acontece quando alguém com quem você conversa marca uma chamada pelo link que você enviou no chat e o sobrenome ou a empresa coincide.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, toque em **Algo errado?** no fim da página.

## Resumo

Algumas linhas curtas no alto da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com os nomes de todos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Normalmente, uma vez por dia. Se algo relacionado à pessoa mudar, como um novo prazo ou um pedido retirado, o resumo é atualizado em algumas horas.

Uma linha vaga fica de fora. Se não houver nada específico a dizer, não há resumo. Cada linha leva à origem: mensagens do mesmo dia aparecem agrupadas em uma data, com a quantidade de mensagens, e podem ser abertas juntas.

**Editar** para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

A preparação para reuniões usa esse resumo, mas só as linhas do contexto daquela tarefa (Trabalho ou Pessoal). O resumo fica na sua Machine. Sua equipe nunca vê.

## Linha do tempo

As páginas de pessoas e organizações têm uma linha do tempo, da atividade mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no alto mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no alto, em **Em breve**, da mais próxima para a mais distante. **Mostrar todos os próximos** mostra as demais. Cada reunião mostra quem participou, com cada pessoa listada uma vez. As reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são privadas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Na página, **Equipe**, acima da Linha do tempo, adiciona o que as pessoas da equipe compartilharam. Cada item mostra quem compartilhou. **Meus** mostra apenas o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat com opção de resposta abre como o próprio chat, a partir da linha do tempo, da Busca ou da Caixa de entrada, com o campo de texto na parte de baixo. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços. Um e-mail com opção de resposta abre na conversa, com a mensagem mais recente aberta. **Responder**, **Responder a todos** e **Encaminhar** aparecem abaixo dela. A resposta vai para a mesma conversa, com **Para** e **Assunto** preenchidos.

Uma conversa de e-mail mostra o assunto em destaque no alto e cada mensagem em um cartão, com a mais recente no alto da tela. As mensagens mais antigas ficam recolhidas em uma linha. Toque em uma delas para abrir. As mensagens não lidas continuam abertas. Em conversas longas, a primeira e a última mensagem ficam visíveis. Clique em **mensagens anteriores** para ver as demais. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no alto de um chat ou e-mail, como no WhatsApp, para abrir **Informações da conversa**: com quem você está conversando, o número ou endereço da pessoa, o canal, **Perfil** e **Nova tarefa**. Abaixo, aparecem as tarefas da conversa (**Mostrar concluídas** para ver as finalizadas), as fotos, os arquivos e os links enviados, as pessoas e todas as organizações associadas a elas no Graph, com os respectivos domínios.

Cada item abre a própria página. Voltar leva às Informações da conversa no ponto em que você parou e, depois, à conversa. O nome de quem enviou um e-mail também abre a página da pessoa. Pessoas que o Graph ainda não conhece aparecem sem link.

Em um grupo, canal ou e-mail enviado para várias pessoas, o nome do grupo aparece no alto, usando o próprio nome (um canal do Slack aparece como #nome), não o nome ou a foto de quem escreveu por último. Um grupo do Telegram mostra a própria foto. As informações listam primeiro, do mais recente para o mais antigo, todas as pessoas que já escreveram no grupo. Depois, aparecem os outros membros do WhatsApp, Telegram ou Slack, em ordem alfabética. Cada mensagem mostra a foto de quem enviou ou as iniciais.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abri-la do mesmo jeito. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para navegar entre as conversas.

Um chat aparece como em um app de mensagens. No alto ficam a foto ou as iniciais da pessoa com o ícone do app, o nome e o app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes embaixo. Role para cima para ver as mensagens anteriores. Escreva no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha, e o teclado só abre quando você toca no campo.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar, no alto à esquerda, ou use o botão Voltar do celular para retornar à lista no ponto em que você parou.

Uma resposta de e-mail aparece como no Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor já fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** quando tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do seu texto.

A seta para voltar retorna à conversa e mantém o que você escreveu como rascunho no fim dela. Para descartá-lo, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou no alto de uma resposta de e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai de cena enquanto você digita. É possível enviar arquivos pelo WhatsApp e por e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo. O WhatsApp aceita um arquivo por mensagem, e o texto que você digitar aparece abaixo dele. Um e-mail aceita até cinco arquivos.

Pressione **Encaminhar**, abaixo da conversa de e-mail, para enviar a mensagem a outra pessoa. Ela vai como um novo e-mail, não como parte da conversa, com a mensagem e os anexos abaixo do seu texto. Remova um anexo pelo ×.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮**, no alto à direita, tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem sem opção de resposta também tem **Informações da conversa** e **Abrir no** nesse menu.

Se você fechar a janela sem enviar, seu texto fica salvo para a próxima vez. Ele aparece em Atividade como qualquer mensagem que você enviar. Se não for possível enviar, o texto fica em uma tarefa para você enviar por lá.

**Responder** só aparece quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo indicado na página delas. A opção que você escolheu (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, além de familiares ou amigos para você (uma esposa, um pai), são classificados como Pessoal, independentemente do endereço de onde escrevem. Sua equipe nunca tem acesso aos contatos Pessoais.

## Adicionar alguém

**Nova pessoa** no alto de Pessoas ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se já houver alguém parecido no seu Graph, essa pessoa aparece primeiro no formulário para você abrir o perfil existente. **Adicionar** abre a nova página.

Uma pessoa que você adicionar permanece na sua lista, mesmo sem mensagens. Quando ela enviar a primeira mensagem, as informações serão associadas ao perfil.

## Editar alguém

**Editar**, no alto da página, permite alterar o nome, o cargo, a organização, o local, o LinkedIn, os telefones e os e-mails da pessoa, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para registrar o que você quiser lembrar. As notas permanecem depois de mesclar perfis. **Salvar** guarda as alterações; **Cancelar** descarta tudo.

Suas alterações permanecem mesmo quando os dados da pessoa são consultados novamente e depois de **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para usar novamente o valor consultado. Se apagar o nome, ele volta a ser o nome usado nas mensagens da pessoa.

Para mudar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma foto encontrada para a pessoa ou **Remover foto**. Antes de salvar, recorte a imagem: arraste para movê-la dentro do círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom até a foto inteira caber. Fotos grandes do celular são reduzidas automaticamente e giradas para a posição correta. **Salvar** atualiza a foto em todos os lugares. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se são a mesma pessoa e, no alto da lista Pessoas, aparece a quantidade de possíveis duplicatas. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** reúne tudo em um só perfil, incluindo mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados permanentemente. Sua resposta aparece por um instante no par, que depois sai da lista. A lista desaparece quando não há mais nada para conferir.

Uma pessoa com um endereço que só parece com um que você conhece, como acme-corp.example e acmecorp.example, nunca aparece como possível perfil da mesma pessoa. Além disso, só você pode atribuir uma função a ela.

Um nome sozinho nunca basta para associar pessoas de domínios diferentes, porque qualquer pessoa pode digitar um nome. Dois endereços de domínios diferentes só aparecem como possíveis perfis da mesma pessoa quando há outra ligação, como as mesmas pessoas ou um projeto pequeno. Para associar apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso que a empresa, o número de telefone ou o perfil do LinkedIn também seja o mesmo.

Se alguém usa seu nome em um endereço que não é seu, essa pessoa nunca aparece como possível perfil seu. Em vez disso, adicione seus outros endereços em Configurações, em [Seus endereços](settings.md#your-addresses).

Se apenas o primeiro nome coincidir entre domínios diferentes, como "Sam" e "Sam Lee", os perfis só aparecem como possíveis correspondências quando o número de telefone ou o perfil do LinkedIn também for o mesmo.

Se apenas o primeiro nome coincidir com o de alguém em uma reunião marcada pelo chat, ou se o endereço pertencer a alguém que você já conhecia e somente a pessoa no chat disser que é dela, The Machine pergunta. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou o endereço de uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal com apenas um nome em comum não são associados automaticamente. Eles aparecem como uma pergunta.

**Mesclar todos** mescla de uma vez todos os pares da lista, exceto os que você marcou como **Não é a mesma**. **Desfazer** logo em seguida separa todos novamente.

Para associar duas pessoas por conta própria, abra uma delas. Depois, escolha **⋯**, **Mesma pessoa que…** e selecione a outra. A página da pessoa mesclada mostra os motivos em **Associada a partir de**, com **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, selecione **Excluir**. Isso remove a pessoa e tudo o que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas que envolvem essa pessoa continuam, mas sem o nome dela. Ela não será adicionada novamente, nem por uma importação ou uma tarefa de aniversário do Facebook com o nome ou o endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém volta, o endereço da pessoa aparece como **Devolvido**, com a data. Outro endereço dela aparece primeiro. Rascunhos novos nunca são enviados para esse endereço se outro for conhecido. Se for o único endereço, uma mensagem de aviso aparece na tela de envio, mas você ainda pode enviar o e-mail.

Um e-mail é considerado devolvido quando o servidor de e-mail informa que o endereço não existe ou depois de três falhas temporárias ao longo de uma semana. O status é removido quando a pessoa escreve usando esse endereço novamente ou quando um e-mail enviado para ele chega ao destino.

## Cargo e foto

Pessoas com um endereço corporativo têm o cargo, a foto, o LinkedIn e a cidade consultados como em [Dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para encontrar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative esse recurso em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a busca na web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre alguém, a página também mostra a descrição, desde quando a pessoa está no cargo atual e os dois cargos anteriores. A preparação para reuniões também usa essas informações, mas só mostra a descrição quando a pessoa não tem uma própria.

Suas conexões ficam mais completas com informações que já foram consultadas: cargo, telefone e fuso horário do Slack; descrição e local do X; título e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare, se o próprio Salesflare tiver uma. Passe o cursor sobre a linha abaixo do nome para ver de onde veio a informação.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são obtidas pela sincronização do WhatsApp e pela conexão com seus chats do Telegram: até 50 por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Nada é enviado a elas. Ao salvar uma importação de aniversários do Facebook, a foto do perfil de alguém que ainda não tem foto é adicionada ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena de uma foto de trabalho acompanha o perfil compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, assim como fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre seus, nunca de alguém no seu Graph. Ao buscar por você mesmo ou adicionar uma pessoa com um dos seus endereços, **Sobre você** é aberto. Uma importação também ignora sua própria linha.

A página Sobre você lista seus endereços e indica a origem de cada um. Para alterá-los, acesse **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, com apenas as palavras que mostram a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta. Isso também precisa aparecer do seu lado, por exemplo, em mensagens suas ou em reuniões com a pessoa. Você não precisa confirmar nada. Se estiver errado, **Editar** na página corrige a informação. Também é possível escolher **⋯** na linha em **Mudanças recentes**. The Machine aprende com suas alterações.

## O que se sabe sobre alguém

Os fatos sobre alguém ficam na página da pessoa, em **O que se sabe sobre**. Os fatos gerais ficam em Aprendizado. **Adicionar** permite incluir outro fato com suas próprias palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre** a pessoa transforma o fato em uma informação geral, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhida logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu sobre ela: uma função, onde alguém trabalha, como duas pessoas se relacionam, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Quando uma linha estiver errada, use **⋯** para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para devolver um projeto ao lugar anterior. Três linhas aparecem. **Mostrar mais** exibe as demais.

Uma pessoa cujas informações foram atualizadas pela sua Machine hoje tem um ponto ao lado do nome na lista Pessoas. No alto da lista, **4 pessoas atualizadas hoje** mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
