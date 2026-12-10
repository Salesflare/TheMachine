---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: páginas, resumos e linhas do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f78ab9daf196f6fe
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros envios não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: confira [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, nome de uma loja) é associada à organização, não a uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

A página começa com a foto, o nome, o cargo, a organização e o local da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversa diária · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem como uma data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, com a origem da informação (Contatos do Google, Google Calendar, Facebook, suas notas ou você): confira [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do Fleet, com a opção **Ver no Fleet**.
- **Também em**: outros lugares onde você conversa com a pessoa. **Slack** abre o perfil dela no Slack ou a conversa mais recente de vocês por lá.
- As **Pessoas** e os **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo** dela.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, por exemplo, um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa agenda uma ligação pelo link que você enviou no chat e a empresa ou o sobrenome da pessoa corresponde.

Se a página mostrar **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, toque em **Algo errado?** na parte de baixo da página.

## Resumo

Algumas frases curtas no topo da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todos os envolvidos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada frase antes de exibi-la. Geralmente, isso acontece uma vez por dia. Quando algo relacionado à pessoa muda, como um novo prazo ou um pedido retirado, o resumo é atualizado em algumas horas.

Frases vagas ficam de fora. Se não houver nada específico para dizer, não haverá resumo. Cada frase leva à sua origem: mensagens do mesmo dia aparecem juntas com uma única data e a quantidade de mensagens, e podem ser abertas em conjunto.

Toque em **Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

Os preparativos para reuniões usam esse resumo, mas apenas as frases do lado da tarefa correspondente, Trabalho ou Pessoal. O resumo fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma, com os itens mais recentes primeiro: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e movimentações de projetos. Os filtros na parte de cima mostram uma fonte de cada vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** exibe as demais. Uma reunião mostra quem participou, cada pessoa uma só vez. Se houver notas ou transcrição, aparece **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da Linha do tempo, adiciona o que os colegas compartilharam, com a indicação de quem compartilhou cada item. **Meus** mostra apenas o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que permite resposta abre como o próprio chat, pela linha do tempo, pela Busca ou pela Caixa de entrada, com o campo de texto na parte de baixo. Uma resposta a um chat vai para a mesma conversa no LinkedIn, WhatsApp, Slack e outros serviços. Um e-mail que permite resposta abre na conversa, com **Responder**, **Responder a todos** e **Encaminhar** abaixo da mensagem mais recente. A resposta vai para a mesma conversa, com os campos **Para** e **Assunto** preenchidos.

Uma conversa longa por e-mail abre com a mensagem mais recente no topo e mostra a primeira e a última mensagem. Clique em **mensagens anteriores**, entre elas, para ver o restante.

Toque no topo de um chat ou e-mail, como no WhatsApp, para abrir **Informações da conversa**: com quem você está falando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo ficam as tarefas da conversa (**Mostrar tarefas concluídas** para ver as finalizadas), as fotos, os arquivos e os links enviados nas mensagens, as pessoas e todas as organizações que o Graph associa a elas, com seus domínios.

Cada item abre sua própria página, e o botão Voltar leva de volta à conversa. O nome do remetente em uma conversa por e-mail também abre a página dele. Pessoas que o Graph ainda não reconhece aparecem sem link.

Um grupo, canal ou e-mail enviado a várias pessoas mostra o grupo no topo, não a foto de um dos integrantes. As informações mostram todos que já escreveram no grupo. Cada mensagem exibe a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abrir a conversa da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas.

Um chat aparece como em um app de mensagens. No topo, ficam a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o nome do app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte de baixo. Role para cima para ver as mais antigas. Digite no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para começar uma nova linha. No celular, Enter começa uma nova linha, e o teclado só abre quando você toca no campo.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar no canto superior esquerdo ou use o botão Voltar do celular para retornar à lista de onde você saiu.

Uma resposta por e-mail aparece como em um app de e-mail. O assunto fica no topo, e a conversa vem primeiro para você poder ler. Toque em **Responder**, **Responder a todos** ou **Encaminhar**, abaixo da conversa, para escrever. Use a seta ao lado de **Para** para adicionar Cc e Cco. Remova alguém tocando no × ao lado do nome ou digite um endereço para adicionar alguém. Sua assinatura fica abaixo do texto, e o e-mail respondido aparece citado logo abaixo, como nos apps de e-mail. Toque em **•••** para ver a citação.

Para enviar um arquivo, toque no clipe: dentro do campo do WhatsApp ou na barra de ferramentas do e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai do caminho enquanto você digita. É possível enviar arquivos pelo WhatsApp e por e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima da caixa, com um × para removê-lo. O WhatsApp permite um arquivo por mensagem, e o texto que você digitar fica abaixo dele. Um e-mail permite até cinco arquivos.

Toque em **Encaminhar**, abaixo da conversa por e-mail, para enviá-la a outra pessoa. Ela será enviada como um novo e-mail, fora da conversa original, com o e-mail e os arquivos anexados abaixo do seu texto. Remova um arquivo anexado tocando no × ao lado dele.

Toque no ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você tocar no botão de envio. O menu **⋮** no canto superior direito tem as opções **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não permite resposta também tem as opções **Informações da conversa** e **Abrir no**.

Se você fechar a janela sem enviar, seu texto será salvo para a próxima vez. Ele aparece em Atividade, como qualquer mensagem enviada. Se não for possível enviar, o texto fica em uma tarefa para você enviar por lá.

**Responder** só aparece quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo definido na página delas. A opção que você escolhe (**Editar**) tem prioridade. Caso contrário, as pessoas da sua Família e seus Amigos, e quem considera você da família ou amigo (como esposa ou pai), são contatos Pessoais, independentemente do endereço usado para escrever. Sua equipe nunca tem acesso aos contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo da seção Pessoas ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se já houver alguém parecido no Graph, o formulário mostra essa pessoa primeiro para você abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adiciona fica salva, mesmo sem nenhuma mensagem. A primeira mensagem associa as informações a ela.

## Editar alguém

A opção **Editar**, no topo da página, permite alterar o nome, o cargo, a organização, o local, o LinkedIn, os telefones e os e-mails da pessoa, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você anotar o que quiser lembrar. As notas são mantidas quando você mescla pessoas. **Salvar** aplica as alterações. **Cancelar** descarta as alterações.

Suas edições são mantidas mesmo quando os dados da pessoa são consultados novamente, e também ao usar **Mesclar** e **Desfazer**. Esvazie um campo para voltar a usar o valor encontrado na consulta. Se apagar o nome, o nome usado nas mensagens da pessoa será restaurado.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma das imagens encontradas para a pessoa ou escolha **Remover foto**. A foto fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas talvez sejam a mesma, a página delas pergunta se são a mesma pessoa, e o topo da seção Pessoas mostra quantas possíveis duplicatas existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** combina as informações, incluindo todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados permanentemente. Sua resposta aparece por um instante no par, que depois sai da lista. A lista desaparece quando não há mais nada para revisar.

Alguém com um endereço que só parece com um endereço conhecido, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome, por si só, nunca basta para associar pessoas de domínios diferentes, já que qualquer pessoa pode digitar um nome. Dois endereços em domínios diferentes só são sugeridos quando há outro vínculo, como as mesmas pessoas ou um projeto pequeno. Para associar apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso haver mais informações: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Uma pessoa que usa seu nome em um endereço que não é seu nunca é sugerida como você. Em vez disso, adicione seus outros endereços em **Configurações**, na seção [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome coincide em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando apenas o primeiro nome coincide com o de uma reunião criada a partir de um chat, ou quando o endereço pertence a alguém que você já conhecia e só a pessoa no chat diz que é dela, você precisa confirmar. The Machine nunca abre um link para descobrir isso.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e alguém com quem você conversa pessoalmente que só tem um nome em comum também não são associados automaticamente: eles aparecem como uma pergunta.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. **Desfazer** logo depois separa todos novamente.

Para associar duas pessoas manualmente, abra uma delas, toque em **⋯**, depois em **Mesma pessoa que…** e escolha a outra. A página da pessoa mesclada explica a origem da associação em **Mesclada de**, com a opção **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯, escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o perfil, os endereços, os dados encontrados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas relacionadas à pessoa são mantidas, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço dessa pessoa aparece como **Devolvido**, com a data. Se ela tiver outro endereço, ele aparece primeiro. Novos rascunhos nunca são enviados para o endereço devolvido quando outro endereço é conhecido. Se esse for o único endereço, a tela de envio avisa você, mas ainda é possível enviar.

Um e-mail conta como devolvido quando o servidor de e-mail informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O aviso desaparece quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço da empresa podem ter cargo, foto, perfil do LinkedIn e cidade encontrados da mesma forma que os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na Web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a busca na Web (confira [Preparativos para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre a pessoa, a página também mostra o texto de apresentação, há quanto tempo ela está no cargo atual e os dois cargos anteriores. Os preparativos também usam essas informações. O texto de apresentação só é usado quando a pessoa não tem uma biografia própria.

Suas conexões ficam mais completas com informações que já foram consultadas em outros lugares: cargo, telefone e fuso horário do Slack; biografia e local do X; título e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e foto de um contato do Salesflare, se o próprio Salesflare tiver uma. Passe o cursor sobre a linha abaixo do nome para ver a origem da informação.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são sincronizadas pelas conexões do WhatsApp e dos chats do Telegram: até 50 por dia de cada serviço, apenas para pessoas que já estão no Graph. Nada é enviado a elas. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que não tenha foto quando você salva a importação ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto profissional acompanha o registro compartilhado da pessoa. Fotos dos Contatos do Google, do WhatsApp, do Telegram ou do Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre seus, nunca de alguém no Graph. Ao buscar por você ou adicionar alguém com um dos seus endereços, a página **Sobre você** é aberta, e uma importação ignora sua própria linha.

A página Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Confira [Compartilhar um contato](share-contact.md).

## O que você representa para alguém

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, com apenas as palavras que indicam a função, como um cargo. Alguém dizer que é seu contador ou cliente não basta: também é preciso haver informações do seu lado, como mensagens ou reuniões suas com essa pessoa. Você não precisa confirmar nada. Se estiver errado, **Editar** na página da pessoa corrige a informação, ou use **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas edições.

## O que ela sabe sobre alguém

Os fatos sobre alguém ficam na página da pessoa, em **Informações conhecidas**. Em Aprendizado ficam os fatos gerais. **Adicionar** salva mais uma informação com as suas palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre essa pessoa** transforma o fato em uma informação geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhida logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu sobre ela: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma movimentação de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre essa pessoa** ou **Desfazer** para devolver um projeto ao lugar onde estava. São exibidas três linhas. **Mostrar mais** exibe as demais.

Uma pessoa atualizada pela sua Machine hoje aparece com um pequeno ponto na lista de Pessoas, e **4 pessoas atualizadas hoje** no topo da lista mostra quem são. Confira [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, inicia uma tarefa sobre ela.
