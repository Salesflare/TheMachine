---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: perfil, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f8da60a83ad4a3ee
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Campos, tags e importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome da loja) conta para a organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Perfil de alguém

No início, aparecem a foto, o nome, o cargo, a organização e o local da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem com a data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, junto da fonte (Google Contacts, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares em que vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e conversas de alguém são vinculados automaticamente quando fica claro que se trata da mesma pessoa, como no caso de um e-mail de trabalho com o próprio endereço da pessoa em cópia. Isso também acontece quando alguém com quem você conversa agenda uma ligação pelo link que você enviou e a empresa ou o sobrenome corresponde.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte de baixo da página.

## Resumo

Algumas frases curtas no início do perfil: o que foi decidido, pedido, planejado ou prometido, com o nome de todas as pessoas envolvidas. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada frase antes. Normalmente, isso acontece uma vez por dia. Se algo mudar, como um novo prazo ou um pedido retirado, o resumo é atualizado em algumas horas.

Uma frase vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada frase leva à fonte: mensagens do mesmo dia ficam agrupadas em uma data, com o total de mensagens, e são abertas juntas.

Use **Editar** para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** retoma o resumo.

Os preparativos para reuniões usam esse resumo, mas só as frases relacionadas à categoria daquela tarefa (Trabalho ou Pessoal). O resumo fica na sua Machine. Sua equipe nunca tem acesso a ele.

## Linha do tempo

O perfil de cada pessoa e organização tem uma linha do tempo, da atividade mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), conversas do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** exibe as outras. Uma reunião mostra quem participou, cada pessoa apenas uma vez. As reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que as regras de compartilhamento permitem. No perfil, **Equipe**, acima da linha do tempo, mostra o que os colegas compartilharam, com a indicação de quem compartilhou cada item. **Meus** mostra apenas o que é seu.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que aceita respostas abre como o próprio chat, seja pela linha do tempo, pela Busca, pela Caixa de entrada ou por uma tarefa. O campo de texto fica na parte de baixo. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita respostas abre na conversa, com a mensagem aberta mais recente no topo. As opções **Responder**, **Responder a todos** e **Encaminhar** aparecem abaixo. A resposta vai para essa conversa, com os campos **Para** e **Assunto** preenchidos.

A conversa de e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no alto da tela. As mensagens antigas ficam recolhidas em uma linha. Toque em uma delas para abrir. As mensagens não lidas continuam abertas. Em conversas longas, a primeira e a última mensagem ficam visíveis. Clique em **mais mensagens** para ver as outras. Toque em **para …**, abaixo de quem enviou, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou no espaço vazio do cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também pode encontrar essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle pressionado fica brevemente realçado.

Na Caixa de entrada em uma tela larga, as informações da conversa aparecem ao lado dela. No celular, abrem em uma tela separada. Role para baixo para ver as seções seguintes.

As informações da conversa mostram com quem você está conversando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo, aparecem as tarefas (use **Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

As entradas com um perfil no Graph abrem a própria página. Voltar leva você de volta à conversa e a qualquer informação que tenha aberto.

Um grupo, canal ou e-mail enviado a várias pessoas mostra o próprio nome no topo (um canal do Slack aparece como #nome). Grupos do WhatsApp e Telegram mostram a própria foto, quando disponível. As informações da conversa listam primeiro as pessoas que escreveram, começando pela mais recente, e depois os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abrir a conversa da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, uma mensagem na parte de baixo explica o motivo.

Em um [canal do Slack ou DM em grupo](slack.md#what-it-can-send), digite no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Sua mensagem aparece embaixo depois que você pressiona **Enviar**.

As mensagens enviadas pelo WhatsApp mostram [marcas de verificação de entrega e leitura](whatsapp.md#what-it-reads) ao lado do horário. Outros apps não mostram essas marcas.

Na Caixa de entrada lado a lado, a conversa de e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** permanece visível à direita, por isso você não vai encontrá-la no menu **⋮**. Uma conversa aberta em uma janela separada ainda tem **Informações da conversa** no menu.

Se o único nome vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto de quem enviou uma mensagem de chat, em um nome no cabeçalho do e-mail ou em **Informações da conversa**, ou em uma menção com @ que The Machine reconheça. Se houver um perfil, ele será aberto no Graph. Volte para continuar lendo de onde parou.

Se não houver um perfil, o nome abre um menu com o endereço ou número da pessoa, quando disponível. **Mensagem** abre uma conversa individual existente na mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** cria uma tarefa com o nome da pessoa. Pressionar Enter ou Espaço no nome seleciona a primeira ação. Pressione Escape para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e **Tentar de novo** se não for possível acessá-la.

Um chat tem a aparência de um app de mensagens. No topo, aparecem a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o app logo abaixo. A conversa ocupa a tela, com a mensagem mais recente embaixo. Role para cima para ver as mensagens mais antigas. Digite no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para começar uma nova linha. No celular, Enter cria uma nova linha, e o teclado só abre quando você toca no campo.

Os chats ficam na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando uma nova chegar, selecione **Novas mensagens** para ir até o fim.

No celular, a mensagem abre em uma tela separada. Toque na seta para voltar no canto superior esquerdo ou use o botão de voltar do celular para retornar à lista, no mesmo ponto em que parou.

Uma resposta por e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, ficam abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os nomes aparecem em uma linha. Clique nela para alterar os campos Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar. Ele também tem **Editar assunto** e **Abrir em janela separada**, que abre a resposta na janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, e você pode usar **Desfazer** por alguns segundos.

No celular ou depois de usar **Abrir em janela separada**, a seta para voltar leva você à conversa e mantém o que escreveu como rascunho no fim dela. Para descartá-lo, escolha **Descartar rascunho** em ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou no topo de uma resposta por e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai de cena enquanto você digita. É possível enviar arquivos pelo WhatsApp e por e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo. O WhatsApp aceita um arquivo por mensagem, e o texto que você digitar aparece abaixo dele. Um e-mail aceita até cinco arquivos.

Pressione **Encaminhar** abaixo da conversa de e-mail para enviá-la a outra pessoa. Ela será enviada como um novo e-mail, não como parte da conversa, com o e-mail e os anexos abaixo do seu texto. Remova um anexo tocando no ×.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar enviar. O menu **⋮** no canto superior direito tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Se não for possível responder a uma mensagem, o menu também mostra **Informações da conversa** e **Abrir no**.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um ícone de i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também mostra **Abrir na Caixa de entrada** se a conversa estiver lá. Essa opção abre a mesma mensagem. O botão Voltar do navegador leva à página de onde você abriu a conversa.

Depois que você pressiona enviar, a conversa continua aberta e sua mensagem aparece imediatamente no canto inferior direito, com "Enviando…" até ser enviada. Se não for possível enviar, aparece **Não enviado**. Pressione **Tentar novamente** para enviar outra vez. A mensagem permanece na conversa quando você a abre mais tarde, antes mesmo de o app sincronizá-la.

Se você fechar a janela sem enviar, o texto fica salvo para a próxima vez. Ele aparece na Atividade como qualquer mensagem enviada. Se não for possível programar o **Enviar mais tarde** ou um encaminhamento, a mensagem fica em uma tarefa para você enviar por lá.

**Responder** aparece apenas onde The Machine pode enviar uma resposta. Reuniões, notificações e mensagens compartilhadas pelos colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** mostram as pessoas conforme o Tipo indicado no perfil. O que você escolher (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, assim como pessoas cuja relação com você seja familiar ou de amizade (uma esposa, um pai), são classificadas como Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca tem acesso aos contatos pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo de Pessoas ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se já houver alguém parecido no seu Graph, o formulário mostra essa pessoa primeiro para você abrir o perfil existente. **Adicionar** abre o novo perfil.

A pessoa que você adiciona permanece no Graph, mesmo sem mensagens. A primeira mensagem é vinculada a ela.

## Editar alguém

**Editar**, no topo do perfil, permite alterar o nome, o cargo, a organização, o local, o LinkedIn, os telefones e e-mails, o que essa pessoa representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você registrar o que quiser lembrar. As notas permanecem após mesclagens. **Salvar** mantém as alterações. **Cancelar** deixa tudo como estava.

Suas alterações permanecem mesmo quando os dados da pessoa são consultados novamente, e também após **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, o nome das mensagens será restaurado.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma foto encontrada para a pessoa ou escolha **Remover foto**. Antes de salvar, recorte a imagem: arraste para movê-la dentro do círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom até a imagem inteira caber. Fotos grandes do celular são reduzidas automaticamente e corrigidas para ficarem na posição certa. **Salvar** atualiza a foto em todos os lugares na mesma hora. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, o perfil pergunta se elas são a mesma pessoa, e o topo de Pessoas mostra quantas possíveis duplicatas existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** combina os dois, incluindo todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém as pessoas separadas permanentemente. Sua resposta aparece no par por um instante, depois ele sai da lista. A lista desaparece quando não há mais nada para revisar.

Uma pessoa com um endereço que apenas se parece com um que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerida como a mesma pessoa. Só você pode atribuir uma função a ela.

Um nome, por si só, nunca basta para vincular pessoas de domínios diferentes, já que qualquer um pode digitar um nome. Dois endereços de domínios diferentes só são sugeridos quando há outro vínculo, como as mesmas pessoas ou um projeto pequeno. Para nomes que compartilham apenas o primeiro nome ("Sam" e "Sam Lee"), é preciso que a empresa, o número de telefone ou o perfil do LinkedIn também sejam iguais.

Uma pessoa que usa o seu nome em um endereço que não é seu nunca é sugerida. Adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando só o primeiro nome coincide entre domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando só o primeiro nome coincide com o de alguém em uma reunião marcada por um chat, ou o endereço pertence a alguém que você já conhecia e só a pessoa no chat diz que é dela, The Machine pergunta se deve vincular os perfis. The Machine nunca abre um link para verificar.

Um endereço compartilhado, como info@ ou o de uma lista de e-mails, nunca é vinculado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que compartilham apenas um nome também não são vinculados automaticamente. Eles aparecem como uma sugestão para você analisar.

**Mesclar todos** combina todos os pares da lista de uma só vez, exceto os que você marcou como **Não é a mesma**. Use **Desfazer** logo depois para separar todos novamente.

Para vincular duas pessoas por conta própria, abra um dos perfis, depois escolha **⋯**, **Mesma pessoa que…** e selecione o outro perfil. O perfil da pessoa mesclada mostra o motivo em **Mesclado de**, com **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

No perfil, abra o menu ⋯, escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e tudo que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens que só vocês trocaram e as notas sobre ela.

As tarefas que envolvem essa pessoa permanecem, mas o nome é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversário do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Rascunhos novos nunca são enviados para esse endereço se outro estiver disponível. Se for o único endereço, o painel de envio avisa você, mas ainda é possível enviar.

Um e-mail é considerado devolvido quando o servidor informa que o endereço não existe ou após três falhas temporárias ao longo de uma semana. O status é removido quando a pessoa escreve novamente desse endereço ou quando um e-mail é enviado para ele sem problemas.

## Cargo e foto

Para pessoas com endereço de uma empresa, são consultados o cargo, a foto, o LinkedIn e a cidade, da mesma forma que os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na web antes de uma primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes de uma primeira reunião e a pesquisa na web (veja [Preparativos para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre a pessoa, o perfil também mostra a descrição, desde quando ela está no cargo atual e os dois cargos anteriores. Os preparativos também usam essas informações. A descrição só é usada quando a pessoa não tem uma biografia própria.

Suas Conexões são completadas com informações que já foram consultadas: cargo, telefone e fuso horário do Slack; biografia e local do X; título profissional e foto do LinkedIn; cargos do Google Contacts e do Salesflare; e a foto de um contato do Salesflare, quando o próprio Salesflare tiver uma. Passe o cursor sobre a linha abaixo do nome para ver de onde a informação veio.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos de pessoas no WhatsApp e no Telegram vêm da sincronização do WhatsApp e da conexão com seus chats do Telegram: até 50 consultas por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Os grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tenha uma, quando você salva a informação ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto profissional acompanha o perfil compartilhado da pessoa. Fotos do Google Contacts, WhatsApp, Telegram ou Facebook, assim como fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus endereços e números, incluindo aliases, são sempre seus e nunca pertencem a outra pessoa no Graph. Se você pesquisar por si ou adicionar alguém com um dos seus endereços, **Sobre você** será aberto. Uma importação ignora a sua própria linha.

A seção Sobre você mostra seus endereços e a origem de cada um. Para alterá-los, acesse **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem no perfil da pessoa, em **Para você**, com apenas as palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta: também é preciso haver algo da sua parte, como mensagens ou reuniões com essa pessoa. Não é preciso esperar para confirmar. Se estiver errado, use **Editar** no perfil ou **⋯** na linha correspondente em **Mudanças recentes**. The Machine aprende com suas alterações.

## O que sabe sobre alguém

As informações sobre essa pessoa ficam no perfil, em **Informações conhecidas**. O Aprendizado mantém as informações gerais. Use **Adicionar** para incluir outra informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre** essa pessoa transforma a informação em um dado geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

A seção **Mudanças recentes**, recolhida logo acima da linha do tempo de uma pessoa, organização ou projeto, mostra o que sua Machine alterou ou descobriu: uma função, onde alguém trabalha, como duas pessoas se relacionam, um fato ou uma mudança de projeto. Cada linha mostra a data e a fonte. Toque na fonte para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** essa pessoa ou **Desfazer** para devolver um projeto ao lugar anterior. São exibidas três linhas. **Mostrar mais** mostra as outras.

Uma pessoa atualizada pela sua Machine hoje aparece com um ponto pequeno na lista Pessoas, e **4 pessoas atualizadas hoje**, no topo da lista, mostra os nomes. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
