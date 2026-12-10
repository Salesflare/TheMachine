---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: página, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2622d9fafc928b59
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros envios não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome da própria loja) conta como uma organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

A página começa com a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias"; contatos mais antigos aparecem como uma data. Passe o cursor sobre ela para ver a data exata. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, junto da fonte (Google Contacts, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês por lá.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e sua **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, por exemplo, um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa agenda uma ligação pelo link que você enviou e a empresa ou o sobrenome corresponde.

Se a página mostrar **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte inferior da página.

## Resumo

Algumas linhas curtas no início da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todos os envolvidos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Em geral, uma vez por dia. Quando algo muda, como um novo prazo ou um pedido retirado, o resumo é atualizado em poucas horas.

Uma linha vaga fica de fora. Se não houver nada específico a dizer, não há resumo. Cada linha tem um link para a origem: mensagens do mesmo dia compartilham uma data com a quantidade de mensagens e podem ser abertas juntas.

**Editar** para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve a tarefa para ela.

A preparação para reuniões usa esse resumo, mas apenas as linhas relacionadas à área da tarefa, Trabalho ou Pessoal. Ele fica na sua Machine; sua equipe nunca o vê.

## Linha do tempo

Toda página de pessoa e organização tem uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no alto mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no início, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** mostra as demais. Cada reunião mostra quem participou, com cada pessoa listada uma vez. As que têm anotações ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que as regras de compartilhamento permitem. Em uma página, **Equipe**, acima da linha do tempo, adiciona o que os colegas compartilharam. Cada item mostra quem o compartilhou. **Meus** mostra apenas os seus.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que aceita resposta abre como o próprio chat, pela linha do tempo, pela Busca ou pela Caixa de entrada, com o campo para digitar na parte inferior. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços. Um e-mail que aceita resposta abre como uma conversa, com **Responder**, **Responder a todos** e **Encaminhar** abaixo da mensagem mais recente. A resposta vai para a mesma conversa, com **Para** e **Assunto** preenchidos.

Uma conversa longa por e-mail abre com a mensagem mais recente no alto e mostra a primeira e a última mensagem. Clique em **mensagens anteriores**, entre elas, para ver o restante.

Toque no topo de um chat ou e-mail, como no WhatsApp, para abrir **Informações da conversa**: com quem é a conversa, o número ou endereço da pessoa, o canal, **Perfil** e **Nova tarefa**. Abaixo ficam as tarefas da conversa (**Mostrar tarefas concluídas** para ver as finalizadas), fotos, arquivos e links enviados nas mensagens, as pessoas e todas as organizações que o Graph associa a elas, com seus domínios.

Cada item abre sua própria página. Voltar leva de volta a **Informações da conversa**, no ponto em que você parou, e depois à conversa. O nome de quem enviou uma mensagem em uma conversa por e-mail também abre a página da pessoa. Pessoas que o Graph ainda não conhece aparecem sem link.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o grupo no alto, com o próprio nome (um canal do Slack aparece como #nome), não o nome ou a foto de quem escreveu por último. Um grupo do Telegram mostra a própria foto nesse lugar. As informações mostram primeiro, por ordem da mensagem mais recente, todas as pessoas que já escreveram no grupo. Depois vêm os outros membros do WhatsApp, Telegram ou Slack, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abri-la da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre as conversas.

Um chat tem a aparência de um app de mensagens. No alto ficam a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o nome do app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte inferior. Role para cima para ver as mais antigas. Digite no campo de texto na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para começar uma nova linha. No celular, Enter começa uma nova linha, e o teclado só abre quando você toca no campo.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar no canto superior esquerdo ou use o botão Voltar do celular para retornar à lista no ponto em que parou.

Uma resposta por e-mail tem a aparência de um app de e-mail. O assunto fica no alto e a conversa aparece primeiro, para você poder ler. Pressione **Responder**, **Responder a todos** ou **Encaminhar** abaixo da conversa para escrever. Use a seta ao lado de **Para** para adicionar Cc e Cco. Remova alguém tocando no × ao lado do nome ou digite um endereço para adicionar a pessoa. Sua assinatura aparece abaixo do texto, e o e-mail respondido aparece citado logo abaixo, como nos apps de e-mail. Pressione **•••** para ver a mensagem citada.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou na barra de ferramentas do e-mail. No celular, toque na câmera ao lado para tirar uma foto. Em um chat, ela sai da tela enquanto você digita. Os arquivos podem ser enviados pelo WhatsApp e por e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima da caixa de texto, com um × para removê-lo. O WhatsApp aceita um arquivo por mensagem, e o texto que você digitar vai abaixo dele. Um e-mail aceita até cinco arquivos.

Pressione **Encaminhar** abaixo da conversa por e-mail para enviar a outra pessoa. A mensagem vai como um novo e-mail, não como parte da conversa, com o e-mail e os anexos abaixo do seu texto. Remova um anexo tocando no × ao lado dele.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮** no canto superior direito tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Para uma mensagem que não aceita resposta, o menu também tem **Informações da conversa** e **Abrir no**.

Se você fechar a janela sem enviar, o texto fica salvo para a próxima vez. Ele aparece em Atividade como qualquer mensagem que você envia. Se não puder ser enviado, fica em uma tarefa para você enviar por lá.

**Responder** aparece apenas quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas pelos colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** mostram as pessoas de acordo com o Tipo definido na página de cada uma. A escolha que você fez (**Editar**) tem prioridade. Caso contrário, sua família e seus amigos, assim como familiares ou amigos seus (uma esposa, um pai), ficam em Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca tem acesso aos contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa**, no alto de Pessoas, ou **+** na barra superior do celular. Informe o nome e, se tiver, o e-mail e a organização. Se alguém parecido já estiver no seu Graph, essa pessoa aparece primeiro no formulário, para você abrir a página existente. **Adicionar** abre a nova página.

A pessoa que você adicionar continua na lista mesmo sem mensagens. A primeira mensagem será associada a ela.

## Editar alguém

**Editar**, no alto da página, permite mudar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e e-mails, o que essa pessoa representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você registrar o que quiser lembrar. As notas continuam lá mesmo depois de uma mesclagem. **Salvar** guarda as alterações; **Cancelar** descarta as alterações.

Suas edições são mantidas quando os dados da pessoa são consultados novamente, e também depois de **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, ele volta a ser o nome usado nas mensagens da pessoa.

Para mudar a foto, clique nela e escolha **Enviar uma imagem**, uma foto encontrada para a pessoa ou **Remover foto**. A foto fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se elas são a mesma pessoa, e o topo da lista Pessoas mostra quantos possíveis duplicados existem. **Revisar** abre as pessoas em **Mesma pessoa?**. **Mesclar** une as duas, incluindo todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém as pessoas separadas permanentemente. Sua resposta aparece por um instante no par, que depois sai da lista. A lista desaparece quando não houver mais nada para revisar.

Uma pessoa com um endereço que apenas se parece com um endereço conhecido, como acme-corp.example e acmecorp.example, nunca aparece como possível correspondência. Só você pode atribuir uma função a ela.

Um nome sozinho nunca basta para associar pessoas de domínios diferentes, já que qualquer um pode digitar um nome. Dois endereços de domínios diferentes só aparecem como possíveis correspondências quando há outro elemento em comum, como as mesmas pessoas ou um projeto pequeno. Para associar alguém pelo primeiro nome ("Sam" e "Sam Lee"), é preciso mais: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que usa seu nome em um endereço que não é seu nunca aparece como possível correspondência. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando só o primeiro nome coincide em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só aparecem como possíveis correspondências se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando só o primeiro nome coincide em uma reunião criada a partir de um chat, ou quando o endereço é de alguém que você já conhecia e apenas a pessoa no chat diz que é dela, você precisa confirmar. The Machine nunca abre um link para verificar.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente. Eles aparecem como uma possível correspondência.

**Mesclar todos** mescla de uma só vez todos os pares da lista, exceto os que você marcou como **Não é a mesma**. **Desfazer**, logo em seguida, separa todos os pares novamente.

Para associar duas pessoas por conta própria, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e a outra pessoa. A página da pessoa mesclada mostra o motivo em **Associada a partir de**, com **Desfazer** para separá-las novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, pressione **Excluir**. Isso remove a pessoa e tudo que sua Machine sabe sobre ela: o registro, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas que envolvem essa pessoa continuam, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado a alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Os novos rascunhos nunca são enviados para esse endereço se houver outro conhecido. Se for o único endereço, uma mensagem de aviso aparece na tela de envio, mas ainda é possível enviar.

Um e-mail conta como devolvido quando o servidor informa que o endereço não existe ou após três falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço de empresa têm cargo, foto, LinkedIn e cidade consultados como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta usa apenas o nome da pessoa e o domínio da empresa. Para encontrar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a busca na web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando encontra informações sobre alguém, a página também mostra o texto Sobre, desde quando a pessoa ocupa o cargo atual e os dois cargos anteriores. As preparações também usam essas informações, mas só mostram o texto Sobre se a pessoa não tiver uma biografia própria.

Suas conexões ficam mais completas com informações que já foram consultadas: cargo, telefone e fuso horário do Slack; biografia e localização do X; título e foto do LinkedIn; cargos do Google Contacts e Salesflare; e a foto de um contato do Salesflare, quando o serviço tem uma. Passe o cursor sobre a linha abaixo do nome para ver de onde veio a informação.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são obtidas pela sincronização do WhatsApp e pela conexão com seus chats do Telegram: até 50 por dia em cada serviço, apenas de pessoas que já estão no seu Graph. Nada é enviado a elas. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tem foto quando você a salva ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho é incluída no registro compartilhado da pessoa. Fotos do Google Contacts, WhatsApp, Telegram ou Facebook, assim como fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus endereços e números, inclusive aliases, sempre são seus e nunca pertencem a alguém no seu Graph. Se você pesquisar por si ou adicionar alguém com um dos seus endereços, **Sobre você** será aberto. Uma importação também ignora sua própria linha.

Sobre você mostra seus endereços e de onde veio cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, apenas com as palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta: isso também precisa aparecer do seu lado, por exemplo, nas suas próprias mensagens ou reuniões com essa pessoa. Você não precisa confirmar nada. Algo está errado? **Editar** na página da pessoa corrige a informação. Você também pode usar **⋯** na linha correspondente em **Mudanças recentes**. A assistente aprende com suas edições.

## O que a assistente sabe sobre alguém

As informações sobre a pessoa ficam na página dela, em **Informações conhecidas**. O Aprendizado guarda as informações gerais. **Adicionar** inclui mais uma informação, com as suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre** essa pessoa transforma a informação em um fato geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, mostra o que sua Machine alterou ou aprendeu: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a fonte. Toque na fonte para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** essa pessoa ou **Desfazer** para colocar um projeto de volta onde estava. Três linhas aparecem. **Mostrar mais** exibe as demais.

Uma pessoa cujas informações foram atualizadas hoje pela sua Machine tem um pequeno ponto na lista Pessoas, e **4 pessoas atualizadas hoje** aparece no topo da lista com os nomes. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
