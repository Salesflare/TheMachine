---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: página, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2421849026b1dece
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros. Veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, nome de uma loja) conta como pertencente à organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

A página começa com a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam diariamente · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem como uma data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, junto com a fonte (Contatos do Google, Google Calendar, Facebook, suas notas ou você). Veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa representa para você, se é um contato de Trabalho ou Pessoal, e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo** dela.

Os endereços e chats de alguém são associados automaticamente quando fica claro que se trata da mesma pessoa, como quando um e-mail de trabalho é copiado para o endereço pessoal dela. Isso também acontece quando alguém com quem você conversa agenda uma ligação pelo link que você enviou e o sobrenome ou a empresa corresponde.

Se aparecer a mensagem **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se ela continuar aparecendo, use **Algo errado?** na parte inferior da página.

## Resumo

Algumas linhas curtas no topo da página da pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todos os envolvidos. The Machine reescreve o resumo quando há novidades, apenas para as pessoas com quem você realmente mantém contato, e verifica cada linha antes. Normalmente, isso acontece uma vez por dia. Quando algo muda entre vocês, como um novo prazo ou um pedido cancelado, o resumo é atualizado em algumas horas.

Uma informação vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada linha tem um link para a fonte: mensagens do mesmo dia ficam agrupadas em uma data com a quantidade de mensagens e abrem juntas.

**Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** restaura o texto da The Machine.

Os preparativos para reuniões usam o resumo, mas apenas as linhas relacionadas à tarefa (Trabalho ou Pessoal). Ele fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma linha do tempo, da mais recente à mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros na parte de cima mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, da mais próxima à mais distante. **Mostrar todos os próximos** exibe as demais. A reunião mostra quem participou, cada pessoa uma única vez. As reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas. O Graph da equipe mostra apenas o que as regras de compartilhamento permitem. Na página, **Equipe**, acima da linha do tempo, mostra o que seus colegas compartilharam, com o nome de quem compartilhou em cada item. **Meus** mostra apenas o que é seu.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que aceita respostas abre como o próprio chat, pela linha do tempo, pela Busca, pela Caixa de entrada ou por uma tarefa, com o campo de texto na parte inferior. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita respostas abre como conversa, com a mensagem mais recente aberta e as opções **Responder**, **Responder a todos** e **Encaminhar** abaixo dela. A resposta vai para essa conversa, com **Para** e **Assunto** preenchidos.

Uma conversa de e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no alto da tela. As mensagens antigas ficam recolhidas em uma linha. Toque em uma para abri-la. As mensagens não lidas permanecem abertas. Conversas longas mostram a primeira e a última mensagem. Clique em **mensagens anteriores** para ver as outras. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem como cartões para abrir ou baixar.

Toque no topo de um chat ou e-mail, como no WhatsApp, para abrir **Informações da conversa**: com quem você está conversando, o número ou endereço da pessoa, o canal, **Perfil** e **Nova tarefa**. Abaixo aparecem as tarefas relacionadas (**Mostrar concluídas** para ver as finalizadas), as fotos, os arquivos e os links enviados nas mensagens, as pessoas e todas as organizações que o Graph associa a elas, com seus domínios.

Cada item abre sua própria página. Voltar leva às Informações da conversa no ponto em que você parou e, depois, à conversa. O nome de alguém em uma conversa de e-mail também abre a página da pessoa. Quem ainda não está no Graph aparece sem link.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o grupo no topo, com o próprio nome (um canal do Slack aparece como #nome), e não o nome ou a foto de quem escreveu por último. Um grupo do Telegram mostra a própria foto ali. As informações do grupo listam primeiro, da mais recente à mais antiga, todas as pessoas que já escreveram nele; depois, mostram os demais participantes do WhatsApp, Telegram ou Slack, em ordem alfabética. A foto de quem enviou aparece em cada mensagem, ou as iniciais da pessoa.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abri-la da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas.

Um chat tem a aparência de um app de mensagens. No topo, aparecem a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o nome do app logo abaixo. A conversa ocupa a tela, com a mensagem mais recente embaixo. Role para cima para ver as mensagens antigas. Digite no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha, e o teclado só abre quando você toca no campo.

No celular, a mensagem abre em uma tela própria. Toque na seta para voltar, no alto à esquerda, ou use o botão de voltar do celular para retornar à lista no ponto em que você parou.

A resposta a um e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor já fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do seu texto.

A seta para voltar leva à conversa e salva o que você escreveu como rascunho no final. Para descartar o rascunho, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou no topo de uma resposta de e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela se afasta enquanto você digita. Os arquivos são enviados pelo WhatsApp e por e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo. O WhatsApp aceita um arquivo por mensagem, e o texto que você digitar vai abaixo dele. Um e-mail aceita até cinco arquivos.

Pressione **Encaminhar**, abaixo da conversa de e-mail, para enviar a outra pessoa. O e-mail será enviado como uma nova mensagem, fora da conversa, com o e-mail e os anexos abaixo do seu texto. Remova um anexo tocando no ×.

Pressione o ícone de brilho (**Criar rascunho para mim**) para gerar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮**, no canto superior direito, tem as opções **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita resposta também tem as opções **Informações da conversa** e **Abrir no**.

Se você fechar a janela sem enviar, o texto ficará salvo para a próxima vez. Ele aparece em Atividade como qualquer mensagem que você enviar. Se não for possível enviar, ele fica em uma tarefa, para você enviar de lá.

**Responder** só aparece quando The Machine consegue enviar a resposta. Reuniões, notificações e mensagens compartilhadas pelos colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo definido na página delas. O que você escolhe (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, além de pessoas que são da sua família ou amigas (sua esposa, seu pai), são classificadas como Pessoal, independentemente do endereço de onde escrevem. Sua equipe nunca tem acesso aos contatos pessoais.

## Adicionar alguém

Use **Nova pessoa**, no topo de Pessoas, ou **+**, na barra superior do celular. Informe um nome e, se tiver, o e-mail e a organização. Se já houver alguém parecido no Graph, essa pessoa aparece primeiro no formulário para você abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adiciona fica na lista mesmo que ainda não tenha mensagens. A primeira mensagem passa a fazer parte do perfil dela.

## Editar alguém

**Editar**, no topo da página, permite alterar o nome, o cargo, a organização, a cidade, o LinkedIn, os telefones e e-mails, o que a pessoa representa para você e se ela é de Trabalho ou Pessoal. O campo **Notas** serve para você guardar o que quiser lembrar. As notas são mantidas ao mesclar pessoas. **Salvar** guarda as alterações. **Cancelar** mantém tudo como estava.

Suas alterações são mantidas mesmo quando os dados da pessoa são consultados novamente e também ao usar **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, o nome usado nas mensagens volta a aparecer.

Para trocar a foto, clique nela: escolha **Enviar uma imagem**, selecione uma encontrada para a pessoa ou **Remover foto**. Antes de salvar, corte a imagem: arraste para posicioná-la dentro do círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom até a imagem inteira caber. Fotos grandes do celular são reduzidas e giradas para a posição correta. **Salvar** atualiza a foto em todos os lugares de uma só vez. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se elas são a mesma pessoa, e o topo de Pessoas mostra quantas possíveis duplicatas existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** reúne as duas pessoas, com todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados definitivamente. Sua resposta aparece no par por alguns instantes e, em seguida, ele sai da lista. A lista desaparece quando não há mais nada para revisar.

Alguém com um endereço que só se parece com um endereço conhecido, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode definir uma função para essa pessoa.

Um nome, por si só, nunca basta para associar alguém em domínios diferentes, porque qualquer pessoa pode digitar um nome. Dois endereços em domínios diferentes só são sugeridos quando há outro vínculo entre eles, como as mesmas pessoas ou um projeto pequeno. Se apenas o primeiro nome corresponder ("Sam" e "Sam Lee"), é preciso haver também a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que usa seu nome em um endereço que não é seu nunca é sugerido. Adicione seus outros endereços em Configurações, em [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome corresponder em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só serão sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando apenas o primeiro nome corresponder ao de alguém em uma reunião criada a partir de um chat, ou quando o endereço pertencer a alguém que você já conhecia e apenas a pessoa no chat disser que ele é dela, você será consultado. The Machine nunca abre um link para verificar.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e alguém com quem você conversa pessoalmente, mas que só tem o nome em comum, não são associados automaticamente. Eles aparecem como uma dúvida para você revisar.

**Mesclar todos** reúne de uma só vez todos os pares da lista, exceto os que você marcou como **Não é a mesma**. **Desfazer** reverte todas as mesclagens feitas em seguida.

Para mesclar duas pessoas por conta própria, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e o perfil da outra. A página de uma pessoa mesclada mostra os motivos em **Mesclada de**, com **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e tudo o que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas relacionadas a essa pessoa continuam, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação nem por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mails devolvidos

Quando um e-mail enviado para alguém é devolvido, o endereço mostra **Devolvido** e a data. Outro endereço da pessoa aparece primeiro. Novos rascunhos nunca são enviados para esse endereço quando se conhece outro. Se for o único endereço, a tela de envio avisa, mas você ainda pode enviar.

Um e-mail conta como devolvido quando o servidor informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve desse endereço novamente ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço de e-mail corporativo recebem um cargo, uma foto, o LinkedIn e a cidade, consultados como [os dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para obter uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança, com **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a pesquisa na web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre alguém, a página também mostra o texto de apresentação, desde quando a pessoa está na função atual e as duas funções anteriores. Os preparativos também usam essas informações, mas só mostram o texto de apresentação quando a pessoa não tem uma biografia própria.

Suas Conexões trazem mais informações com base no que já foi consultado: cargo, telefone e fuso horário do Slack, biografia e cidade do X, título e foto do LinkedIn, cargos dos Contatos do Google e do Salesflare, e foto de um contato do Salesflare quando ele próprio a mantém. Passe o cursor sobre a linha abaixo do nome para ver de onde ela veio.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram vêm da sincronização do WhatsApp e da conexão com seus chats do Telegram: até 50 por dia em cada serviço, somente para pessoas que já estão no seu Graph. Nada é enviado a elas. Uma importação de aniversários do Facebook adiciona a foto do perfil de quem não tem uma foto quando você a salva ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma pequena cópia da foto de trabalho acompanha o registro compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, assim como fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre seus e nunca pertencem a alguém no seu Graph. Ao buscar por você mesmo ou adicionar alguém com um dos seus endereços, a página **Sobre você** é aberta. Uma importação também ignora sua própria linha.

A página Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seus dados de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, com apenas as palavras que mostram a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta. É preciso também haver informações do seu lado, como suas próprias mensagens ou reuniões com essa pessoa. Você não precisa confirmar. Algo está errado? **Editar** na página da pessoa corrige a informação. Você também pode usar **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com as suas alterações.

## O que ela sabe sobre alguém

As informações sobre alguém ficam na página da pessoa, em **Conhecido sobre**. Aprendizado guarda as informações gerais. **Adicionar** salva mais uma informação com as suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre** essa pessoa transforma a informação em um fato geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** essa pessoa ou **Desfazer** para restaurar a localização anterior de um projeto. São exibidas três linhas. **Mostrar mais** mostra as demais.

Uma pessoa que sua Machine atualizou hoje tem um ponto ao lado do nome na lista de Pessoas, e **4 pessoas atualizadas hoje** aparece no topo da lista com os nomes delas. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, inicia uma tarefa sobre esse item.
