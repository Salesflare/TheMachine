---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: página, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f8fedb30a059c70b
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, a partir das suas mensagens e reuniões. Newsletters, recibos e outros e-mails não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, nome da própria loja) conta como parte da organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

Ela começa com a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversem todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias", e os contatos mais antigos aparecem com a data. Passe o cursor sobre ela para ver a data exata. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, junto com a origem da informação (Contatos do Google, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal, e se faz parte da sua Família ou do Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo** dela.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho copiado para o próprio endereço em CC. Isso também acontece quando alguém com quem você conversa marca uma chamada pelo link que você enviou e o sobrenome ou a empresa dessa pessoa corresponde.

Se a página mostrar **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte de baixo da página.

## Resumo

Algumas linhas curtas no início da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Normalmente, uma vez por dia. Quando algo muda, como um novo prazo ou um pedido retirado, o resumo é atualizado em algumas horas.

Uma linha vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada linha leva à origem da informação: mensagens do mesmo dia compartilham uma data com a quantidade de mensagens e abrem juntas.

Use **Editar** para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o texto para ela.

Os preparativos para reuniões usam esse resumo, mas só as linhas do tipo daquela tarefa (Trabalho ou Pessoal). O resumo fica na sua Machine, sua equipe nunca vê.

## Linha do tempo

Cada página de pessoa e organização tem uma linha do tempo, começando pelos itens mais recentes: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e movimentações de projetos. Os filtros na parte de cima mostram uma origem por vez. **Mostrar mais** carrega itens mais antigos.

As reuniões futuras aparecem no início, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** mostra as demais. Uma reunião mostra quem participou, cada pessoa uma vez. Reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são particulares: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da Linha do tempo, adiciona o que colegas compartilharam, com a indicação de quem compartilhou cada item. **Meus** mostra apenas o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que aceita resposta abre como o próprio chat, pela linha do tempo, pela Busca ou pela Caixa de entrada, com o campo de texto na parte de baixo. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros. Um e-mail que aceita resposta abre na conversa, com **Responder**, **Responder a todos** e **Encaminhar** abaixo da mensagem mais recente. A resposta vai para a mesma conversa, com **Para** e **Assunto** preenchidos.

Uma conversa longa por e-mail abre com a mensagem mais recente no início e mostra a primeira e a última mensagem. Clique em **mensagens anteriores**, entre elas, para ver o restante.

Clique na foto ou no nome de alguém em um chat para abrir essa pessoa no Graph. Clique na linha abaixo do nome ou abaixo do assunto de um e-mail para ver **Informações da conversa**: pessoas, organizações, projetos e tarefas relacionados. Cada item abre sua própria página, e Voltar leva de volta à conversa. O nome de quem enviou um e-mail também abre a página dessa pessoa. Quem ainda não está no Graph aparece sem link.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abri-la da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas.

Um chat aparece como em um app de mensagens. Na parte de cima ficam a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o app abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte de baixo. Role para cima para ver as mensagens antigas. Digite no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para começar uma nova linha. No celular, Enter começa uma nova linha, e o teclado só aparece quando você toca no campo.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista no mesmo ponto.

Uma resposta por e-mail aparece como em um app de e-mail. O assunto fica na parte de cima e a conversa vem primeiro, para você poder ler. Pressione **Responder**, **Responder a todos** ou **Encaminhar** abaixo dela para escrever. Use a seta ao lado de **Para** para adicionar Cc e Bcc. Remova alguém pelo × ao lado do nome ou digite um endereço para adicionar alguém. Sua assinatura aparece abaixo do texto, e o e-mail respondido aparece citado abaixo dela, como nos apps de e-mail. Pressione **•••** para vê-lo.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou na barra de ferramentas do e-mail. No celular, a câmera ao lado tira uma foto e dá lugar ao campo enquanto você digita. Cada arquivo aparece acima do campo, com um × para removê-lo. No WhatsApp, você pode enviar um arquivo por mensagem, e o texto que você digitar aparece abaixo dele. Em um e-mail, você pode enviar até cinco arquivos.

Pressione **Encaminhar** abaixo da conversa de e-mail para enviar a outra pessoa. O e-mail é enviado como uma nova mensagem, fora da conversa, com o e-mail e os anexos abaixo do seu texto. Remova um anexo pelo × ao lado dele.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮** no canto superior direito tem a opção **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita resposta também tem a opção **Abrir no**.

Se você fechar a janela sem enviar, seu texto ficará salvo para a próxima vez. Ele aparece em Atividade como qualquer mensagem enviada. Se não puder ser enviado, ele fica em uma tarefa para você enviar por lá.

**Responder** só aparece nos lugares em que The Machine pode enviar uma resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** mostram as pessoas de acordo com o Tipo definido na página delas. A opção que você escolhe (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, e familiares ou amigos para você (como sua esposa ou seu pai), são considerados Pessoais, não importa de qual endereço escrevam. Sua equipe nunca tem acesso aos contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa**, na parte de cima de Pessoas, ou **+** na barra superior do celular. Informe o nome e, se souber, o e-mail e a organização. Se alguém parecido já estiver no seu Graph, o formulário mostra essa pessoa primeiro para você abrir a página existente. **Adicionar** abre a nova página.

A pessoa que você adiciona continua na lista mesmo sem mensagens. A primeira mensagem dela será associada à página.

## Editar alguém

**Editar**, na parte de cima da página, permite alterar o nome, o cargo, a organização, a cidade, o LinkedIn, os telefones e e-mails, o que a pessoa representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você registrar o que quiser lembrar. As notas continuam lá depois de mesclar pessoas. **Salvar** guarda as alterações; **Cancelar** mantém tudo como estava.

Suas alterações são mantidas mesmo quando os dados da pessoa são consultados novamente e depois de **Mesclar** e **Desfazer**. Apague um campo para voltar a usar o valor consultado. Se apagar o nome, o nome das mensagens voltará a aparecer.

Para mudar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma foto encontrada para a pessoa ou use **Remover foto**. A foto fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se são a mesma pessoa, e no início da lista Pessoas aparece a quantidade de possíveis duplicatas. **Revisar** abre a lista em **Mesma pessoa?**. **Mesclar** junta as pessoas e todas as mensagens, notas, funções e projetos delas. **Não é a mesma** mantém as pessoas separadas. Sua resposta aparece no par por um momento, e depois ele sai da lista. A lista desaparece quando não há mais nada para confirmar.

Alguém com um endereço que só parece com o de uma pessoa conhecida, como acme-corp.example e acmecorp.example, nunca será sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca basta para associar pessoas de domínios diferentes, porque qualquer pessoa pode digitar o mesmo nome. Dois endereços de domínios diferentes só são sugeridos quando há outro vínculo, como pessoas em comum ou um projeto pequeno. Um primeiro nome sozinho ("Sam" e "Sam Lee") exige mais informações: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que usa seu nome em um endereço que não é seu nunca será sugerido. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando só o primeiro nome corresponde entre domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando só o primeiro nome corresponde a uma reunião marcada por um chat, ou o endereço pertence a alguém que você já conhecia e somente a pessoa no chat diz que é dela, The Machine pergunta a você. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente. Eles aparecem como uma pergunta.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto aqueles que você marcou como **Não é a mesma**. **Desfazer** logo em seguida separa todos de novo.

Para juntar duas pessoas por conta própria, abra uma delas, depois **⋯**, **Mesma pessoa que…** e escolha a outra. A página da pessoa mesclada mostra o motivo em **Associado de**, com a opção **Desfazer** para separá-las de novo.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e tudo que sua Machine sabe sobre ela: o registro, os endereços, os dados consultados, as mensagens trocadas somente entre vocês e as notas sobre ela.

As tarefas relacionadas a essa pessoa continuam, mas o nome é removido. Ela não será adicionada de novo, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou o endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Novos rascunhos nunca são enviados para esse endereço quando outro endereço é conhecido. Se for o único endereço, a tela de envio avisa você, mas ainda é possível enviar.

Um e-mail é considerado devolvido quando o servidor informa que o endereço não existe ou depois de três falhas temporárias ao longo de uma semana. A indicação desaparece quando a pessoa escreve usando esse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço corporativo recebem um cargo, uma foto, o perfil do LinkedIn e a cidade, consultados como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta usa somente o nome da pessoa e o domínio da empresa. Para encontrar uma foto, o Gravatar recebe um hash do endereço corporativo, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na Web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a busca na Web (veja [Para revisar suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre a pessoa, a página também mostra o texto sobre ela, desde quando ocupa o cargo atual e os dois cargos anteriores. Os preparativos também usam essas informações, mas só usam o texto sobre a pessoa quando ela não tem uma biografia própria.

Suas Conexões ganham mais informações a partir do que já consultaram: cargo, telefone e fuso horário do Slack; biografia e cidade do X; título profissional e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare, quando ele mantém uma. Passe o cursor sobre a linha abaixo do nome para ver a origem das informações.

O Outlook adiciona fotos dos colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram vêm da sincronização do WhatsApp e da conexão com seus chats do Telegram: até 50 por dia em cada app, apenas para pessoas que já estão no seu Graph. Nada é enviado a elas. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que não tem foto quando você a salva ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena de uma foto corporativa acompanha o registro compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, e fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, inclusive aliases, são sempre seus, nunca de alguém no seu Graph. Se você procurar por si ou adicionar alguém com um dos seus endereços, **Sobre você** será aberto. Uma importação ignora sua própria linha.

Sobre você mostra seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, somente com as palavras que indicam a função, como um cargo. Alguém dizer que é seu contador ou cliente não basta. Também é preciso haver informações do seu lado, como mensagens suas ou reuniões com essa pessoa. Não é preciso esperar que The Machine pergunte. Se estiver errado, use **Editar** na página da pessoa ou **⋯** na linha correspondente em **Mudanças recentes**. The Machine aprende com suas alterações.

## O que ela sabe sobre alguém

As informações sobre uma pessoa ficam na página dela, em **Informações conhecidas**. Aprendizado mantém as informações gerais. Use **Adicionar** para incluir mais uma informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre** essa pessoa transforma a informação em um fato geral de novo, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, mostra o que sua Machine alterou ou aprendeu sobre eles: uma função, onde alguém trabalha, como duas pessoas se relacionam, um fato ou uma mudança em um projeto. Cada linha tem a data e a origem. Toque na origem para ler a mensagem.

Quando uma linha está errada, use **⋯** para corrigir ali mesmo: **Editar**, **Remover**, **Não é sobre** essa pessoa ou **Desfazer** para colocar um projeto de volta onde estava. Três linhas aparecem inicialmente; **Mostrar mais** exibe o restante.

Uma pessoa atualizada hoje pela sua Machine aparece com um ponto na lista Pessoas, e **4 pessoas atualizadas hoje** no início da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
