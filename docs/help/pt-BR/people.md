---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: perfil, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1f1cc930c8d88e4f
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, a partir das suas mensagens e reuniões. Newsletters, recibos e outros e-mails enviados em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. **Mostrar como pessoa** adiciona alguém à lista. Os campos, as etiquetas e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) fica associada à organização, não a uma pessoa, mesmo depois que você escreve para ela.

## Perfil de alguém

No início, aparecem a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversa diária · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem como uma data. Passe o cursor sobre a data para ver o dia exato. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, junto com a origem da informação (Google Contacts, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre o perfil da pessoa no Slack ou a conversa mais recente de vocês por lá.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho que aparece com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa agenda uma ligação pelo link que você enviou no chat, e a empresa ou o sobrenome da pessoa corresponde.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** no fim da página.

## Resumo

Algumas frases curtas no topo do perfil: o que foi decidido, pedido, planejado ou prometido, com o nome de todos os envolvidos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada frase antes. Em geral, uma vez por dia. Se algo mudar entre vocês, como um novo prazo ou um pedido cancelado, o resumo pode ser atualizado em poucas horas.

Informações vagas ficam de fora. Se não houver nada específico para dizer, não há resumo. Cada frase leva à origem da informação: mensagens do mesmo dia aparecem juntas, com uma data e a quantidade de mensagens, e podem ser abertas.

Use **Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

A preparação para reuniões usa o resumo, mas só as frases relacionadas à parte daquela tarefa (Trabalho ou Pessoal). O resumo fica na sua Machine. Sua equipe não tem acesso a ele.

## Linha do tempo

Cada perfil de pessoa ou organização tem uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e movimentações de projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** exibe as demais. A reunião mostra quem participou, com cada pessoa listada uma vez. Se houver notas ou uma transcrição, aparece **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são privadas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em um perfil, **Equipe**, acima da linha do tempo, mostra o que os colegas compartilharam, com o nome de quem compartilhou cada item. **Meus** mostra apenas o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que permite resposta abre como o próprio chat, seja pela linha do tempo, pela busca, pela Caixa de entrada ou por uma tarefa. O campo para digitar fica na parte de baixo. A resposta é enviada para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que permite resposta abre na conversa, com a mensagem mais recente aberta. As opções **Responder**, **Responder a todos** e **Encaminhar** aparecem abaixo. A resposta vai para a mesma conversa, com os campos **Para** e **Assunto** preenchidos.

A conversa por e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no alto da tela. As mensagens antigas ficam recolhidas em uma linha. Toque em uma para abrir. As mensagens não lidas permanecem abertas. Em conversas longas, a primeira e a última mensagem ficam visíveis. Clique em **mais mensagens** para ver o restante. Toque em **para …** abaixo de um remetente para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou em um espaço vazio no cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também pode encontrar essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle pressionado fica destacado por um instante.

Na Caixa de entrada, em uma tela grande, as informações da conversa aparecem ao lado dela. No celular, elas abrem em uma tela separada. Role para baixo para ver as seções seguintes.

As informações da conversa mostram com quem você está falando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo, aparecem as tarefas relacionadas (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Cada item abre o próprio perfil. Voltar leva às informações da conversa, no ponto em que você estava, e depois à conversa. Também é possível abrir o perfil de alguém pelo nome dessa pessoa em uma conversa por e-mail. Pessoas que o Graph ainda não conhece aparecem sem link.

Em grupos, canais ou e-mails enviados para várias pessoas, o nome do grupo aparece no topo (um canal do Slack aparece como #nome). Grupos do WhatsApp e do Telegram mostram a própria foto, se houver. Nas informações da conversa, as pessoas que escreveram aparecem primeiro, da mais recente para a mais antiga. Depois, aparecem os outros integrantes listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abrir a conversa da mesma forma. Em uma tela grande, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, uma mensagem na parte de baixo explica o motivo.

Em um [canal do Slack ou mensagem direta em grupo](slack.md#what-it-can-send), digite no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Depois que você pressionar **Enviar**, sua mensagem aparecerá no fim da conversa.

Se o único nome vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com "Carregando…". Se não for possível acessar a conversa, aparece **Tentar de novo**.

Um chat tem a aparência de um app de mensagens. No topo aparecem a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o nome do app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes no fim. Role para cima para ver as mensagens anteriores. Digite no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar. Use Shift+Enter para pular uma linha. No celular, Enter pula uma linha, e o teclado só aparece quando você toca no campo.

Os chats permanecem na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando chegar uma nova, selecione **Novas mensagens** para ir até o fim.

No celular, uma mensagem abre em uma tela separada. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista no ponto em que você estava.

A resposta por e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor já fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × ao lado dele para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os nomes aparecem em uma linha. Clique nela para alterar os campos Para, Cc e Cco.

O menu no início permite alternar entre Responder, Responder a todos e Encaminhar. Ele também tem as opções **Editar assunto** e **Abrir em janela separada**, que abre a resposta em uma janela que ocupa toda a tela.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, e você pode usar **Desfazer** por alguns segundos.

No celular, ou depois de escolher **Abrir em janela separada**, a seta para voltar leva à conversa e salva o que você escreveu como rascunho no fim dela. Para descartá-lo, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou no topo de uma resposta por e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela dá lugar ao campo de texto enquanto você escreve. Os arquivos são enviados pelo WhatsApp e por e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo. O WhatsApp permite um arquivo por mensagem, e o texto digitado vai abaixo dele. Um e-mail aceita até cinco arquivos.

Pressione **Encaminhar** abaixo da conversa por e-mail para enviar a mensagem a outra pessoa. Ela vai como um novo e-mail, fora da conversa, com o e-mail original e seus anexos abaixo do texto. Para remover um anexo, use o × ao lado dele.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar Enviar. O menu **⋮**, no canto superior direito, tem as opções **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Em uma mensagem que não permite resposta, o menu também tem **Informações da conversa** e **Abrir no**.

Depois que você pressiona Enviar, a conversa continua aberta e sua mensagem aparece imediatamente no canto inferior direito, com o status "Enviando…" até ser enviada. Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para enviar mais uma vez. A mensagem continua na conversa quando você a abre depois, antes mesmo de o app sincronizá-la.

Se você fechar a janela sem enviar, seu texto fica salvo para a próxima vez. Ele aparece em Atividade, como qualquer mensagem enviada por você. Se não for possível configurar **Enviar mais tarde** ou um encaminhamento, a mensagem fica em uma tarefa para você enviar por lá.

**Responder** só aparece quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo indicado no perfil delas. A opção escolhida por você (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, assim como familiares e amigos para você (sua esposa, seu pai), são classificados como Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca tem acesso aos contatos pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo da seção Pessoas ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se já houver alguém parecido no seu Graph, essa pessoa aparece primeiro no formulário para você abrir o perfil existente. **Adicionar** abre o novo perfil.

A pessoa que você adicionar continua na lista mesmo sem mensagens. A primeira mensagem será associada a ela.

## Editar alguém

**Editar**, no topo do perfil, permite alterar o nome, o cargo, a organização, a cidade, o LinkedIn, os telefones e e-mails, o que a pessoa representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você registrar algo de que queira se lembrar. As notas são mantidas quando os perfis são mesclados. **Salvar** guarda as alterações. **Cancelar** mantém tudo como estava.

Suas alterações são mantidas quando os detalhes da pessoa são consultados novamente, e também ao usar **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, o nome das mensagens da pessoa será restaurado.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, uma foto encontrada para a pessoa ou **Remover foto**. Antes de salvar, ajuste o recorte: arraste a imagem para reposicioná-la dentro do círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para afastá-la até a foto caber inteira. Fotos grandes tiradas no celular são reduzidas automaticamente e ajustadas para ficarem na posição correta. **Salvar** atualiza a foto em todos os lugares imediatamente. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, o perfil pergunta se são a mesma pessoa, e no topo da seção Pessoas aparece o número de possíveis duplicatas. **Revisar** mostra os perfis em **Mesma pessoa?**. **Mesclar** combina tudo: mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados. Sua resposta aparece por um instante no par, que depois sai da lista. A lista desaparece quando não há mais pares para revisar.

Uma pessoa com um endereço que apenas se parece com outro que você conhece, como acme-corp.example e acmecorp.example, nunca será sugerida como a mesma pessoa. Só você pode atribuir uma função a ela.

Um nome sozinho nunca basta para associar pessoas de domínios diferentes, já que qualquer pessoa pode usar o mesmo nome. Dois endereços em domínios diferentes só são sugeridos quando algo mais os relaciona, como pessoas em comum ou um projeto pequeno. Para associar alguém apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso haver mais informações: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que usa seu nome em um endereço que não é seu nunca será sugerido para mesclagem. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando duas pessoas em domínios diferentes têm apenas o primeiro nome em comum, como "Sam" e "Sam Lee", elas só são sugeridas se tiverem o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Se apenas o primeiro nome corresponder ao de alguém em uma reunião marcada por um chat, ou se o endereço pertencer a alguém que você já conhecia e apenas a pessoa no chat disser que é dela, você terá que confirmar. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum também não são associados automaticamente. Eles aparecem para você confirmar.

**Mesclar todos** combina todos os pares da lista de uma só vez, exceto os que você marcou como **Não é a mesma**. Use **Desfazer** logo depois para separar todos novamente.

Para mesclar duas pessoas manualmente, abra o perfil de uma delas. Em seguida, escolha **⋯**, **Mesma pessoa que…** e selecione a outra. O perfil da pessoa mesclada mostra o motivo em **Mesclado de**, com **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

No perfil da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, escolha **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o perfil, os endereços, os detalhes consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas relacionadas a essa pessoa continuam, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém volta, o endereço aparece como **Devolvido**, com a data, e outro endereço dessa pessoa fica em primeiro lugar. Se houver outro endereço conhecido, novos rascunhos não serão enviados para o endereço devolvido. Se for o único endereço, a tela de envio avisa, mas você ainda pode enviar.

Um e-mail conta como devolvido quando o servidor de e-mail informa que o endereço não existe ou após três falhas temporárias ao longo de uma semana. O aviso desaparece quando a pessoa escreve de novo usando esse endereço ou quando um e-mail enviado para ele chega ao destino.

## Cargo e foto

Pessoas com um endereço de uma empresa têm o cargo, a foto, o perfil do LinkedIn e a cidade consultados da mesma forma que os [detalhes da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a busca na web (veja [Preparação para reuniões](calendar.md#ready-for-your-meetings)).

Quando há informações disponíveis, o perfil da pessoa também mostra a descrição dela, há quanto tempo está no cargo atual e os dois cargos anteriores. As preparações para reuniões também usam essas informações. A descrição só é usada se a pessoa não tiver uma biografia própria.

As informações dos seus contatos ficam mais completas com dados que já foram consultados: cargo, telefone e fuso horário do Slack; biografia e cidade do X; título e foto do LinkedIn; cargos do Google Contacts e do Salesflare; e a foto de um contato do Salesflare, se o próprio Salesflare tiver uma. Passe o cursor sobre a linha abaixo do nome para ver a origem.

O Outlook adiciona as fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos de perfil do WhatsApp e do Telegram são obtidas pela sincronização do WhatsApp e pela conexão com seus chats do Telegram: até 50 consultas por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto de perfil de alguém que ainda não tem foto quando você a salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho é incluída no perfil compartilhado da pessoa. Fotos do Google Contacts, WhatsApp, Telegram ou Facebook, assim como fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus endereços e números, inclusive os nomes alternativos, sempre são seus e nunca pertencem a alguém do seu Graph. Se você buscar a si mesmo ou adicionar uma pessoa usando um dos seus endereços, **Sobre você** será aberto, e uma importação ignorará sua própria linha.

Em Sobre você, seus endereços aparecem com a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seus dados de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem no perfil da pessoa, em **Para você**, com apenas as palavras que indicam a função, como um cargo. A pessoa dizer que é sua contadora ou cliente não basta. Também são necessárias informações do seu lado, como suas próprias mensagens ou reuniões com ela. Você não precisa confirmar a informação. Se estiver errada, use **Editar** no perfil da pessoa ou **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas alterações.

## O que sua Machine sabe sobre alguém

As informações sobre alguém ficam no perfil dessa pessoa, em **Conhecido sobre**. O Aprendizado mantém as informações gerais. Use **Adicionar** para incluir outra informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre** transforma a informação em um fato geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, mostra o que sua Machine alterou ou aprendeu sobre ele: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la: **Editar**, **Remover**, **Não é sobre** ou **Desfazer** para devolver um projeto ao lugar anterior. São exibidas três linhas. **Mostrar mais** exibe as demais.

Uma pessoa atualizada pela sua Machine hoje aparece com um pequeno ponto na lista de Pessoas. No topo da lista, **4 pessoas atualizadas hoje** mostra os nomes. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre essa pessoa, organização ou projeto.
