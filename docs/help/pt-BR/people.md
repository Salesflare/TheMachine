---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: página, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2dc71132cb41173c
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. Toque em Mostrar como pessoa para adicionar alguém. Os campos, as etiquetas e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros. Veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) é associada à organização, não a uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

A página começa com a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem como uma data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, com a indicação de onde veio (Google Contacts, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal, e sua Família ou seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre o perfil da pessoa no Slack ou a conversa mais recente de vocês por lá.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e a **Linha do tempo** dela.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou, e o sobrenome ou a empresa bate.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte de baixo da página.

## Resumo

Algumas frases curtas no início da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com os nomes de todos. The Machine atualiza o resumo quando há novidades, somente para pessoas com quem você realmente mantém contato, e confere cada frase antes. Isso costuma acontecer uma vez por dia, ou em poucas horas quando algo relacionado à pessoa muda, como um novo prazo ou um pedido retirado.

Uma frase vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada frase tem um link para a fonte: mensagens do mesmo dia compartilham uma data com a quantidade de mensagens e abrem juntas.

Use **Editar** para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para The Machine.

As preparações para reuniões usam esse resumo, mas só as frases relacionadas ao lado daquela tarefa, Trabalho ou Pessoal. Ele fica na sua Machine. Sua equipe nunca vê o resumo.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças nos projetos. Os filtros na parte de cima mostram uma fonte de cada vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no início, em **Em breve**, da mais próxima para a mais distante. **Mostrar todos os próximos** mostra as demais. Uma reunião mostra quem participou, cada pessoa uma única vez. Reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da linha do tempo, adiciona o que seus colegas compartilharam. Cada item indica de quem veio. **Meus** mostra somente os seus.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que permite resposta abre como o próprio chat, pela linha do tempo, pela Busca ou pela Caixa de entrada, com o campo de texto na parte de baixo. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros apps. Um e-mail que permite resposta abre na conversa, com **Responder**, **Responder a todos** e **Encaminhar** abaixo da mensagem mais recente. A resposta vai para a mesma conversa, com **Para** e **Assunto** preenchidos.

Uma conversa longa por e-mail abre com a mensagem mais recente no início e mostra a primeira e a última mensagem. Clique em **mensagens anteriores**, entre elas, para ver o restante.

Toque no topo de um chat ou e-mail, como no WhatsApp, para ver **Informações da conversa**: com quem é, o número ou endereço da pessoa, o canal, o **Perfil** e a opção **Nova tarefa**. Abaixo aparecem as tarefas da conversa (**Mostrar concluídas** para ver as finalizadas), as fotos, os arquivos e os links enviados, as pessoas envolvidas e todas as organizações associadas a elas no Graph, com seus domínios.

Cada item abre a própria página. Volte para retornar à conversa. O nome de alguém em uma conversa por e-mail também abre a página da pessoa. Pessoas que o Graph ainda não conhece aparecem sem link.

Em um grupo, canal ou e-mail enviado para várias pessoas, o início mostra o grupo, não a foto de um dos participantes. Um grupo do Telegram mostra a própria foto. As informações do grupo listam primeiro quem já escreveu nele, da pessoa mais recente para a mais antiga. Depois vêm os outros membros do WhatsApp, Telegram ou Slack, em ordem alfabética. Cada mensagem mostra a foto de quem enviou ou as iniciais da pessoa.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abrir a conversa da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para navegar entre as conversas.

O chat aparece como em um app de mensagens. No topo ficam a foto ou as iniciais da pessoa, o ícone do app, o nome e o app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes embaixo. Role para cima para ver as antigas. Digite no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para começar uma nova linha. No celular, Enter cria uma nova linha e o teclado só aparece quando você toca no campo.

No celular, a mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o comando de voltar do celular para retornar à lista no ponto em que estava.

A resposta por e-mail aparece como em um app de e-mail. O assunto fica no início e a conversa vem primeiro, para você poder ler. Toque em **Responder**, **Responder a todos** ou **Encaminhar**, abaixo da conversa, para escrever. Use a seta ao lado de **Para** para adicionar Cc e Cco. Remova alguém pelo × ao lado do nome ou digite um endereço para adicionar alguém. Sua assinatura aparece abaixo do texto, e o e-mail respondido fica citado em seguida, como nos apps de e-mail. Pressione **•••** para vê-lo.

Para enviar um arquivo, pressione o clipe de papel: dentro do campo do WhatsApp ou na barra de ferramentas do e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai do caminho enquanto você digita. Os arquivos são enviados pelo WhatsApp e por e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo. No WhatsApp, você pode enviar um arquivo por mensagem, e o texto digitado vai abaixo dele. Em um e-mail, é possível enviar até cinco arquivos.

Pressione **Encaminhar**, abaixo da conversa por e-mail, para enviar a outra pessoa. O e-mail é enviado como uma nova mensagem, fora da conversa, com o e-mail original e os anexos abaixo do seu texto. Remova um anexo pelo × ao lado dele.

Pressione o brilho (**Criar rascunho para mim**) para gerar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮**, no canto superior direito, tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não permite resposta também tem as opções **Informações da conversa** e **Abrir no**.

Se você fechar a janela sem enviar, seu texto fica salvo para a próxima vez. Ele aparece na Atividade como qualquer mensagem enviada. Se não for possível enviar, o texto fica em uma tarefa para você enviar por lá.

**Responder** só aparece quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** mostram as pessoas de acordo com o tipo indicado na página delas. A opção que você escolheu (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, além de familiares ou amigos seus (como esposa ou pai), são classificados como Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca tem acesso aos contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa**, no início de Pessoas, ou **+** na barra superior do celular. Informe o nome e, se souber, o e-mail e a organização. Se alguém parecido já estiver no seu Graph, o formulário mostra essa pessoa primeiro, para você poder abrir a página existente. **Adicionar** abre a nova página.

A pessoa que você adiciona continua na lista, mesmo sem mensagens. A primeira mensagem associa a pessoa à conversa.

## Editar alguém

**Editar**, no início da página, permite mudar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e e-mails, o que a pessoa representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você anotar o que quiser lembrar. As notas são mantidas ao mesclar pessoas. **Salvar** guarda as alterações. **Cancelar** descarta as alterações.

Suas alterações são mantidas mesmo quando os dados da pessoa são consultados novamente, e também depois de **Mesclar** e **Desfazer**. Apague um campo para voltar a usar o valor consultado. Se o nome ficar vazio, será restaurado o nome usado nas mensagens.

Para mudar a foto, clique nela e escolha **Enviar uma imagem**, uma foto encontrada para a pessoa ou **Remover foto**. A foto fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se são a mesma pessoa, e o início de Pessoas mostra quantas possíveis duplicatas existem. **Revisar** abre as opções em **Mesma pessoa?**. **Mesclar** junta as duas pessoas, com todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém as pessoas separadas permanentemente. Sua resposta aparece por um momento no par, que depois sai da lista. A lista desaparece quando não houver mais nada para confirmar.

Uma pessoa com um endereço que apenas se parece com outro que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerida como a mesma pessoa. Só você pode atribuir uma função a ela.

Um nome, sozinho, nunca basta para associar pessoas de dois domínios, pois qualquer um pode digitar o mesmo nome. Dois endereços de domínios diferentes só são sugeridos quando algo mais os associa, como terem as mesmas pessoas em comum ou participarem de um projeto pequeno. Para associar alguém apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso que a empresa, o telefone ou o perfil do LinkedIn também seja o mesmo.

Alguém que usa seu nome em um endereço que não é seu nunca é sugerido. Adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome coincide em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se também tiverem o mesmo telefone ou perfil do LinkedIn.

Quando só o primeiro nome coincide com o de alguém em uma reunião marcada por um chat, ou quando o endereço é de alguém que você já conhecia e só a pessoa no chat diz que é dela, The Machine pede sua confirmação. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e uma conversa pessoal que têm apenas um nome em comum não são associados automaticamente. Eles aparecem como uma opção para você confirmar.

**Mesclar todos** mescla de uma vez todos os pares da lista, exceto os que você marcou como **Não é a mesma**. **Desfazer** logo em seguida separa todos novamente.

Para associar duas pessoas manualmente, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e a outra pessoa. A página de uma pessoa mesclada mostra o motivo em **Mesclada a partir de**, com a opção **Desfazer** para separar novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, toque em **Excluir**. A ação remove a pessoa e tudo que sua Machine sabe sobre ela: o cadastro, os endereços, os dados consultados, as mensagens que só vocês dois trocaram e as notas sobre ela.

As tarefas que envolvem a pessoa continuam, mas o nome é removido. A pessoa não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém volta, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Se houver outro endereço conhecido, os novos rascunhos nunca serão enviados para o que voltou. Se esse for o único endereço, uma mensagem de aviso aparece na tela de envio, mas você ainda pode enviar.

Um e-mail conta como devolvido quando o servidor informa que o endereço não existe ou depois de 3 falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve usando esse endereço novamente ou quando um e-mail é enviado para ele com sucesso.

## Cargo e foto

Pessoas com um endereço de e-mail corporativo têm o cargo, a foto, o LinkedIn e a cidade consultados como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative a consulta em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a pesquisa na web (veja [Para revisar suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra dados sobre a pessoa, a página também mostra a descrição, desde quando ela ocupa o cargo atual e os dois cargos anteriores. As preparações também usam essas informações, mas só mostram a descrição quando a pessoa não tem uma biografia própria.

Suas conexões são preenchidas com informações que já foram consultadas: cargo, telefone e fuso horário do Slack; biografia e localização do X; título profissional e foto do LinkedIn; cargos dos contatos do Google e do Salesflare; e foto de um contato do Salesflare, se o próprio Salesflare tiver uma. Passe o cursor sobre a linha abaixo do nome para ver de onde veio a informação.

O Outlook adiciona as fotos dos colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são adicionadas pela sincronização do WhatsApp e pela conexão com seus chats do Telegram: até 50 por dia em cada app, somente para pessoas que já estão no seu Graph. Nada é enviado para essas pessoas. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tem foto quando você salva a importação ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto profissional acompanha o registro compartilhado da pessoa. Fotos dos contatos do Google, WhatsApp, Telegram ou Facebook, além das fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, inclusive os pseudônimos, são sempre seus, nunca de alguém no seu Graph. Ao buscar por você ou adicionar alguém com um dos seus endereços, a página **Sobre você** é aberta. Uma importação ignora sua própria linha.

A página Sobre você lista seus endereços e a origem de cada um. Para alterá-los, acesse **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas suas mensagens aparecem na página da pessoa, em **Para você**, com apenas as palavras que indicam a função, como um cargo. Alguém dizer que é seu contador ou cliente não basta. Também é preciso haver algo do seu lado, como suas próprias mensagens ou reuniões com essa pessoa. The Machine não espera você confirmar. Se estiver errado, use **Editar** na página da pessoa ou **⋯** na linha correspondente em **Mudanças recentes**. The Machine aprende com suas alterações.

## O que se sabe sobre alguém

As informações sobre alguém ficam na página da pessoa, em **Sobre a pessoa**. O Aprendizado guarda as informações gerais. Use **Adicionar** para incluir outra informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre essa pessoa** transforma a informação em algo geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou descobriu sobre eles: uma função, onde trabalham, a relação entre duas pessoas, uma informação ou a mudança de um projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma linha estiver errada, use **⋯** para corrigir ali mesmo: **Editar**, **Remover**, **Não é sobre essa pessoa** ou **Desfazer** para colocar um projeto de volta onde estava. Três linhas aparecem de início. **Mostrar mais** mostra o restante.

Uma pessoa que sua Machine atualizou hoje tem um pequeno ponto na lista Pessoas, e **4 pessoas atualizadas hoje** no início da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
