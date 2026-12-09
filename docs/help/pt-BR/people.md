---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: página, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f5ae2d1e6843f557
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros envios não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém. Os campos, as etiquetas e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome da própria loja) conta como parte da organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

Ela começa com a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversa diária · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem com a data. Passe o cursor sobre ela para ver a data exata. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, junto com a origem (Contatos do Google, Google Agenda, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa é para você, se é um contato de Trabalho ou Pessoal, e se faz parte da sua Família ou do Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês por lá.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que são da mesma pessoa, como no caso de um e-mail de trabalho com o endereço pessoal da pessoa em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou no chat, e a empresa ou o sobrenome da pessoa confere.

Se a página mostrar **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** no fim da página.

## Resumo

Algumas linhas curtas no alto da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Em geral, uma vez por dia. Se algo relacionado à pessoa mudar, como um novo prazo ou um pedido retirado, o resumo é atualizado em poucas horas.

Uma linha vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada linha tem um link para a origem: mensagens do mesmo dia aparecem juntas, com uma data e a quantidade de mensagens, e podem ser abertas de uma só vez.

Use **Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

A preparação para reuniões usa esse resumo, mas só as linhas do lado correspondente à tarefa, Trabalho ou Pessoal. O resumo fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

Toda página de pessoa ou organização tem uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no alto mostram uma fonte de cada vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no alto, em **Em breve**, da mais próxima para a mais distante. **Mostrar todos os próximos** mostra as demais. A reunião indica quem participou, com cada pessoa listada uma vez. Reuniões com notas ou uma transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são particulares: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da linha do tempo, adiciona o que colegas compartilharam. Cada item indica quem o compartilhou. **Meus** mostra apenas o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que permite resposta abre como o próprio chat, pela linha do tempo, pela busca ou pela Caixa de entrada, com o campo para digitar na parte de baixo. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros. Um e-mail que permite resposta abre na conversa, com **Responder** e **Responder a todos** abaixo da mensagem mais recente. A resposta vai para a mesma conversa, com **Para** e **Assunto** preenchidos.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abri-la da mesma forma.

Um chat tem a aparência de um app de mensagens. No alto, aparecem a foto ou as iniciais da pessoa, com o ícone do app, o nome dela e o app logo abaixo. A conversa ocupa a tela, com a mensagem mais recente no fim. Role para cima para ver mensagens mais antigas. Digite no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para começar uma nova linha. No celular, Enter começa uma nova linha, e o teclado só aparece quando você toca no campo.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar no alto à esquerda ou use o botão Voltar do celular para retornar à lista de onde você saiu.

Uma resposta por e-mail tem a aparência de um app de e-mail. O assunto aparece no alto e a conversa vem primeiro, para você poder ler. Pressione **Responder**, **Responder a todos** ou **Encaminhar** abaixo dela para escrever. Use a seta ao lado de **Para** para adicionar Cc e Cco. Remova alguém pelo × ou digite um endereço para adicionar a pessoa. Sua assinatura aparece abaixo do texto, e o e-mail que você está respondendo fica citado abaixo dela, como nos apps de e-mail. Pressione **•••** para vê-lo.

Para enviar um arquivo, pressione o clipe de papel: no campo do WhatsApp ou na barra de ferramentas de um e-mail. No celular, a câmera ao lado tira uma foto. Cada arquivo aparece acima do campo, com um × para removê-lo. No WhatsApp, você pode enviar um arquivo por mensagem, e o texto que digitar fica abaixo dele. No e-mail, você pode anexar até cinco arquivos.

Pressione **Encaminhar** abaixo da conversa de e-mail para enviar a outra pessoa. O e-mail é enviado como uma nova mensagem, fora da conversa, com o e-mail original e os anexos abaixo do seu texto. Remova um anexo pelo ×.

Pressione o brilho (**Criar rascunho para mim**) para criar um rascunho que você pode alterar. Nada é enviado até você pressionar o botão de envio. O menu **⋮** no alto à direita tem **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não permite resposta também tem **Abrir no**.

Se você fechar a janela sem enviar, o texto fica salvo para a próxima vez. Ele aparece em Atividade, como qualquer mensagem enviada. Se não puder ser enviado, fica aguardando em uma tarefa para você enviá-lo por lá.

**Responder** só aparece onde The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas pelo tipo indicado na página delas. A escolha que você faz (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, além de familiares ou amigos para você (como uma esposa ou um pai), são classificados como Pessoal, qualquer que seja o endereço usado para escrever. Sua equipe nunca tem acesso aos contatos pessoais.

## Adicionar alguém

Use **Nova pessoa** no alto de Pessoas ou **+** na barra superior do celular. Informe um nome e, se tiver, o e-mail e a organização. Se já houver alguém parecido no seu Graph, essa pessoa aparece primeiro no formulário para você abrir o cadastro existente. **Adicionar** abre a nova página.

Alguém que você adiciona continua na lista mesmo sem mensagens. A primeira mensagem associa a pessoa.

## Editar alguém

**Editar**, no alto da página da pessoa, permite alterar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e os e-mails, o que ela é para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para anotar o que você quiser lembrar. As notas continuam após mesclagens. **Salvar** mantém as alterações. **Cancelar** descarta as mudanças.

Suas alterações são mantidas mesmo quando os dados da pessoa são consultados novamente e também após **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor encontrado na consulta. Se o nome ficar vazio, o nome das mensagens da pessoa será restaurado.

Para alterar a foto, clique nela: **Enviar uma imagem**, escolha uma foto encontrada para a pessoa ou **Remover foto**. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas talvez sejam a mesma, a página pergunta se são a mesma pessoa, e a parte de cima de Pessoas mostra quantos possíveis duplicados há. **Revisar** abre os cadastros em **Mesma pessoa?**. **Mesclar** junta os cadastros, com todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém as pessoas separadas. Sua resposta aparece no par por um momento, depois ele sai da lista. A lista desaparece quando não houver mais nada para perguntar.

Alguém com um endereço que apenas se parece com um endereço conhecido, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca basta para associar pessoas de domínios diferentes, porque qualquer pessoa pode digitar o mesmo nome. Dois endereços em domínios diferentes só são sugeridos quando há outro vínculo, como pessoas em comum ou um projeto pequeno. Para associar nomes com apenas o primeiro nome em comum ("Sam" e "Sam Lee"), é preciso que a empresa, o número de telefone ou o perfil do LinkedIn também sejam iguais.

Alguém que usa seu nome em um endereço que não é seu nunca é sugerido. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando só o primeiro nome coincide em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se também tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando só o primeiro nome coincide com o de alguém em uma reunião marcada por um chat, ou quando o endereço pertence a alguém que você já conhecia e só a pessoa no chat diz que é dela, você precisa confirmar. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente: eles aparecem como uma dúvida para você resolver.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. **Desfazer** logo depois separa todos novamente.

Para associar duas pessoas por conta própria, abra uma delas e selecione **⋯**, **Mesma pessoa que…** e escolha a outra. A página da pessoa mesclada mostra o motivo em **Mesclada a partir de**, com **Desfazer** para separar os cadastros novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e selecione **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e tudo que sua Machine sabe sobre ela: o cadastro, os endereços, os dados encontrados, as mensagens apenas entre vocês e as notas sobre ela.

As tarefas que envolvem a pessoa continuam, mas o nome é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Se outro endereço for conhecido, os novos rascunhos nunca serão enviados para o endereço devolvido. Se for o único endereço, uma mensagem de aviso aparece na tela de envio, mas você ainda pode enviar.

Um e-mail conta como devolvido quando o servidor de e-mail informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço de empresa têm o cargo, a foto, o LinkedIn e a cidade consultados como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a pesquisa na web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre alguém, a página também mostra o texto de apresentação da pessoa, desde quando ela está no cargo atual e os dois cargos anteriores. A preparação também usa essas informações, mas só inclui o texto de apresentação se a pessoa não tiver uma biografia própria.

Suas conexões ganham mais informações com o que já foi consultado: cargo, telefone e fuso horário do Slack; biografia e localização do X; título e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare, quando o próprio Salesflare a mantém. Passe o cursor sobre a linha abaixo do nome para ver de onde veio a informação.

O Outlook adiciona as fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são adicionadas pela sincronização do WhatsApp e pela conexão com seus chats do Telegram: até 50 por dia em cada serviço, somente para pessoas que já estão no seu Graph. Nada é enviado a elas. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tenha uma foto quando você salva a importação ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho acompanha o registro compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, assim como fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus endereços e números, inclusive os aliases, são sempre seus e nunca representam alguém no seu Graph. Se você pesquisar por si ou adicionar alguém com um dos seus endereços, **Sobre você** será aberto. Uma importação também ignora a sua própria linha.

A seção Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, selecione **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa é para você

As funções que sua Machine identifica nas suas mensagens aparecem na página da pessoa, em **Para você**, apenas com as palavras que indicam a função, como um cargo. Não basta alguém dizer que é seu contador ou cliente: é preciso haver algo do seu lado também, como mensagens suas ou reuniões com essa pessoa. Nada fica esperando sua confirmação. Se estiver errado, corrija com **Editar** na página da pessoa ou com **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas edições.

## O que a Machine sabe sobre alguém

Os fatos sobre alguém ficam na página da pessoa, em **Conhecido sobre**. Aprendizado mantém os fatos gerais. **Adicionar** inclui outro fato com as suas palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre** a pessoa transforma o fato em uma informação geral, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, que fica recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine mudou ou aprendeu sobre eles: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Quando uma linha está errada, use **⋯** para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para devolver um projeto ao lugar onde estava. São exibidas três linhas. **Mostrar mais** exibe as restantes.

Alguém que sua Machine atualizou hoje aparece com um ponto pequeno na lista Pessoas, e **4 pessoas atualizadas hoje** no alto da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, inicia uma tarefa sobre ela.
