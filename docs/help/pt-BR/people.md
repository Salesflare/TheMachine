---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: a página, o resumo e a linha do tempo de cada uma, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 9a7c78db11d04632
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, a partir das suas mensagens e reuniões. Newsletters, recibos e outros e-mails enviados em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Campos, tags e importações funcionam da mesma forma nas três listas, e cada uma tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) conta como parte da organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

A página começa com a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem como uma data. Passe o cursor sobre a data para ver o dia exato. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, com a indicação de onde veio (Google Contacts, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- As **Pessoas** e os **Projetos** dos quais ela faz parte, o que está **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo** dela.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, por exemplo, um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou e a empresa ou o sobrenome dessa pessoa corresponde.

Se a página mostrar **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, toque em **Algo errado?** no fim da página.

## Resumo

Algumas linhas curtas no alto da página de uma pessoa mostram o que foi decidido, pedido, planejado ou prometido, com o nome de todas as pessoas envolvidas. The Machine reescreve o resumo quando há novidades, somente para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Em geral, uma vez por dia. Se algo mudar, como um novo prazo ou um pedido cancelado, o resumo é atualizado em algumas horas.

Uma linha vaga não aparece. Se não houver nada específico para dizer, não há resumo. Cada linha leva à origem: mensagens do mesmo dia compartilham uma data com a contagem e podem ser abertas juntas.

**Editar** o resumo para escrever do seu jeito. Quando houver novidades, The Machine mostrará uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para The Machine.

Os preparativos para reuniões usam o resumo, mas somente as linhas da categoria daquela tarefa (Trabalho ou Pessoal). O resumo fica na sua Machine. Sua equipe nunca tem acesso a ele.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma linha do tempo, começando pelos itens mais recentes: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no alto mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no alto, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** exibe as outras. Cada reunião mostra quem participou, com cada pessoa listada uma só vez. As reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da linha do tempo, adiciona o que seus colegas compartilharam, com a indicação de quem compartilhou cada item. **Meus** mostra apenas o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat ao qual você pode responder abre como o próprio chat, pela linha do tempo, pela Busca, pela Caixa de entrada ou por uma tarefa, com o campo de texto no fim da tela. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail ao qual você pode responder abre como uma conversa, com a mensagem mais recente aberta. As opções **Responder**, **Responder a todos** e **Encaminhar** aparecem abaixo. A resposta vai para essa conversa, com os campos **Para** e **Assunto** preenchidos.

A conversa de e-mail mostra o assunto em destaque no alto e cada mensagem em um cartão, com a mais recente no alto da tela. As mensagens mais antigas ficam recolhidas em uma linha. Toque em uma para abri-la. As mensagens não lidas permanecem abertas. Em conversas longas, a primeira e a última mensagem ficam visíveis. Clique em **mais mensagens** para ver as outras. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no alto de um chat ou e-mail, como no WhatsApp, para ver **Informações da conversa**: com quem você está falando, o número ou endereço dessa pessoa, o canal, **Perfil** e **Nova tarefa**. Abaixo, aparecem as tarefas da conversa (toque em **Mostrar concluídas** para ver as finalizadas), as fotos, os arquivos e os links enviados nas mensagens, as pessoas e todas as organizações que o Graph associou a elas, com seus domínios.

Cada item abre sua própria página. Voltar leva às **Informações da conversa**, no ponto em que você parou, e depois à conversa. Clique no nome de um remetente em uma conversa de e-mail para abrir a página dele também. Pessoas que o Graph ainda não conhece aparecem sem link.

Um grupo, canal ou e-mail enviado a várias pessoas mostra o grupo no alto, com o nome dele (um canal do Slack aparece como #nome), não com o nome ou a foto de quem escreveu por último. Um grupo do Telegram mostra a própria foto. As informações do grupo listam primeiro, começando pelas mais recentes, todas as pessoas que escreveram nele e, depois, os outros membros do WhatsApp, Telegram ou Slack, em ordem alfabética. Cada mensagem mostra a foto do remetente ou as iniciais.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abrir a conversa da mesma forma. Em telas largas, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Uma conversa que não permite resposta também abre, para você ler, com uma linha no fim explicando o motivo. Por exemplo, uma publicação sua em um canal do Slack, já que as respostas enviadas por aqui vão para uma pessoa.

Se o único nome disponível vier da parte de um endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece na hora, junto de Carregando… e de **Tentar de novo** se não for possível conectar.

Um chat aparece como em um app de mensagens. No alto, ficam a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o nome do app logo abaixo. A conversa ocupa a tela, com a mensagem mais recente no fim. Role para cima para ver mensagens mais antigas. Digite no campo no fim da tela. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha, e o teclado só abre quando você toca no campo.

Os chats permanecem na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando uma nova chegar, selecione **Novas mensagens** para ir até o fim.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar no alto à esquerda ou use o botão Voltar do celular para retornar à lista no ponto em que você parou.

Uma resposta por e-mail se parece com a do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor já fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × ao lado dele para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do seu texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os nomes aparecem em uma linha. Clique nela para alterar os campos Para, Cc e Cco.

O menu no começo alterna entre Responder, Responder a todos e Encaminhar. Ele também inclui **Editar assunto** e **Abrir em janela separada**, que abre a resposta na janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, e você pode **Desfazer** por alguns segundos.

No celular, ou depois de **Abrir em janela separada**, a seta para voltar retorna à conversa e mantém o que você escreveu como rascunho no fim dela. Para descartar o rascunho, escolha **Descartar rascunho** em ⋮.

Para enviar um arquivo, pressione o clipe de papel: dentro do campo do WhatsApp ou no alto de uma resposta por e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai de cena enquanto você digita. É possível enviar arquivos pelo WhatsApp e por e-mail. Nos outros chats, você só pode enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo. O WhatsApp permite um arquivo por mensagem, e o texto que você digita fica abaixo dele. Um e-mail permite até cinco arquivos.

Pressione **Encaminhar** abaixo da conversa de e-mail para enviar a mensagem a outra pessoa. Ela vai como um novo e-mail, fora da conversa, com o e-mail e os anexos abaixo do seu texto. Remova um anexo pelo × ao lado dele.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮** no alto à direita inclui **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não permite resposta também tem as opções **Informações da conversa** e **Abrir no**.

Depois que você pressiona enviar, a conversa permanece aberta e sua mensagem aparece imediatamente no canto inferior direito, com o status "Enviando…" até ser enviada. Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para enviar a mensagem de novo. Ela permanece na conversa quando você voltar a abri-la, antes mesmo de o app sincronizá-la.

Se você fechar a janela sem enviar, o texto fica salvo para a próxima vez. Ele aparece em Atividade, como qualquer mensagem que você envia. Se não for possível programar o **Enviar mais tarde** ou configurar um encaminhamento, a mensagem fica em uma tarefa para você enviar por lá.

**Responder** só aparece onde The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo indicado na página de cada uma. A categoria que você escolher (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, e familiares ou amigos seus (como uma esposa ou um pai), são classificados como Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca tem acesso aos contatos Pessoais.

## Adicionar alguém

Toque em **Nova pessoa**, no alto da seção Pessoas, ou em **+** na barra superior do celular. Informe o nome e, se souber, o e-mail e a organização. Se alguém parecido já estiver no seu Graph, o formulário mostrará essa pessoa primeiro para você abrir o cadastro existente. **Adicionar** abre a nova página.

A pessoa que você adiciona continua no Graph mesmo sem mensagens. A primeira mensagem associa a mensagem a ela.

## Editar alguém

**Editar**, no alto da página, permite alterar o nome, o cargo, a organização, a cidade, o LinkedIn, os telefones e os e-mails da pessoa, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para guardar o que você quiser lembrar. As notas são mantidas quando você mescla contatos. **Salvar** mantém as alterações. **Cancelar** mantém tudo como estava.

Suas alterações são mantidas, mesmo quando os dados da pessoa são consultados novamente, e também depois de **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor encontrado na consulta. Se apagar o nome, o nome usado nas mensagens da pessoa volta a aparecer.

Para mudar a foto, clique nela e escolha **Enviar uma imagem**, uma foto encontrada para a pessoa ou **Remover foto**. Antes de salvar, recorte a imagem: arraste para movê-la dentro do círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom até a foto inteira caber. Fotos grandes tiradas no celular são reduzidas automaticamente e giradas para o lado certo. **Salvar** atualiza a foto em todos os lugares na hora. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se são a mesma pessoa, e o alto da seção Pessoas mostra quantos possíveis duplicados há. **Revisar** mostra as pessoas em **Mesma pessoa?**. **Mesclar** associa os dados das duas pessoas, incluindo todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os cadastros separados permanentemente. Sua resposta aparece no par por um momento, depois o par sai da lista. A lista desaparece quando não houver mais casos para analisar.

Nunca é sugerido que alguém com um endereço parecido com o de uma pessoa conhecida, como acme-corp.example e acmecorp.example, seja a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca é suficiente para associar duas pessoas de domínios diferentes, porque qualquer pessoa pode usar o mesmo nome. Dois endereços em domínios diferentes só são sugeridos quando há outro vínculo entre eles, como as mesmas pessoas ou um projeto pequeno. Para associar alguém com base apenas no primeiro nome ("Sam" e "Sam Lee"), é preciso que a empresa, o número de telefone ou o perfil do LinkedIn também sejam os mesmos.

Nunca é sugerido associar a você alguém que use seu nome em um endereço que não seja seu. Em vez disso, adicione seus outros endereços em **Configurações**, em [Seus endereços](settings.md#your-addresses).

Quando só o primeiro nome coincide em domínios diferentes, como "Sam" e "Sam Lee", a associação só é sugerida quando o número de telefone ou o perfil do LinkedIn também é o mesmo.

Quando só o primeiro nome coincide com o de alguém em uma reunião criada a partir de um chat, ou quando o endereço é de alguém que você já conhecia e somente a pessoa no chat diz que é dela, você será consultado. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou o endereço de uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente. Eles são apresentados como um caso para você analisar.

**Mesclar todos** associa de uma vez todos os pares da lista, exceto os que você marcou como **Não é a mesma**. **Desfazer**, logo depois, desfaz todas as associações.

Para associar duas pessoas por conta própria, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e a outra pessoa. A página de alguém que foi associado a outra pessoa mostra o motivo em **Associado de**, com a opção **Desfazer** para separá-las.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, escolha **Excluir**. Isso remove a pessoa e tudo que sua Machine sabe sobre ela: o cadastro, os endereços, os dados consultados, as mensagens trocadas somente entre vocês e as notas sobre ela.

As tarefas que envolvem essa pessoa continuam, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook que inclua o nome ou o endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado a alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Novos rascunhos não usam o endereço devolvido se houver outro conhecido. Se esse for o único endereço, a tela de envio avisa você, mas ainda é possível enviar.

Um e-mail é considerado devolvido quando o servidor de e-mail informa que o endereço não existe ou depois de 3 falhas temporárias em uma semana. O aviso desaparece quando a pessoa escreve usando esse endereço novamente ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço de e-mail da empresa têm cargo, foto, LinkedIn e cidade consultados da mesma forma que os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para consultar a foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança, em **Buscar contatos de trabalho**.

Isso também desativa a [busca na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a leitura do site antes da primeira reunião e a busca na web (veja [Pronta para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre alguém, a página também mostra o texto de apresentação, desde quando a pessoa ocupa o cargo atual e os dois cargos anteriores. Os preparativos também usam essas informações. O texto de apresentação só é usado quando a pessoa não tem uma biografia própria.

Suas conexões também incluem informações que já estavam disponíveis: cargo, telefone e fuso horário do Slack; biografia e cidade do X; título profissional e foto do LinkedIn; cargos do Google Contacts e Salesflare; e a foto de um contato do Salesflare, se o próprio serviço tiver uma. Passe o cursor sobre a linha abaixo do nome para ver de onde a informação veio.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são importadas pela sincronização do WhatsApp e pela conexão com seus chats do Telegram: até 50 por dia em cada serviço, somente de pessoas que já estão no seu Graph. Nada é enviado a essas pessoas. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tem foto quando você salva a importação ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto profissional é incluída no cadastro compartilhado da pessoa. Fotos do Google Contacts, WhatsApp, Telegram ou Facebook, assim como as fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre seus e nunca são considerados outra pessoa no Graph. Se você pesquisar por si ou adicionar alguém usando um dos seus endereços, **Sobre você** será aberto, e uma importação ignorará sua própria linha.

**Sobre você** mostra seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, junto apenas das palavras que indicam a função, como um cargo. Alguém dizer que é seu contador ou cliente não basta. Também são necessárias informações do seu lado, como suas próprias mensagens ou reuniões com essa pessoa. Você não precisa confirmar nada. Se estiver errado, **Editar** na página da pessoa corrige a informação, ou você pode escolher **⋯** na linha correspondente em **Mudanças recentes**. The Machine aprende com suas alterações.

## O que sua Machine sabe sobre alguém

Os fatos sobre uma pessoa aparecem na página dela, em **Sobre a pessoa**. Em Aprendizado ficam os fatos gerais. **Adicionar** inclui outro fato com suas próprias palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre essa pessoa** transforma o fato em um fato geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, que fica recolhida logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine mudou ou aprendeu sobre eles: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma linha estiver errada, use **⋯** para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre essa pessoa** ou **Desfazer** para restaurar o projeto ao lugar onde estava. Três linhas ficam visíveis. **Mostrar mais** exibe as outras.

Uma pessoa que sua Machine atualizou hoje tem um ponto ao lado do nome na lista Pessoas, e **4 pessoas atualizadas hoje** aparece no alto da lista com os nomes. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
