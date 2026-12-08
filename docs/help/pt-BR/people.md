---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: a página, o resumo e a linha do tempo de cada uma, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: a9643c6e67018300
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, a partir das suas mensagens e reuniões. Newsletters, recibos e outras mensagens em massa não adicionam ninguém até você responder. Elas ficam em Remetentes ocultos, abaixo da lista. **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: confira [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) conta como parte da organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

No início da página, aparecem a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre o contato entre vocês ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem com a data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, com a origem da informação (Google contacts, Google Calendar, Facebook, suas notas ou você): confira [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre o perfil da pessoa no Slack ou a conversa mais recente de vocês por lá.
- As **Pessoas** e os **Projetos** dos quais ela faz parte, o **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como no caso de um e-mail de trabalho com o endereço pessoal da pessoa em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou e o sobrenome ou a empresa da pessoa correspondem.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, toque em **Algo errado?** na parte de baixo da página.

## Resumo

Algumas linhas curtas no início da página de alguém: o que foi decidido, pedido, planejado ou prometido, com os nomes de todos os envolvidos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e confere cada linha antes. Isso costuma acontecer uma vez por dia, ou em algumas horas quando algo muda, como um novo prazo ou um pedido retirado.

Uma linha vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada linha leva à fonte: mensagens do mesmo dia aparecem juntas, com uma única data e a quantidade de mensagens, e podem ser abertas em conjunto.

**Editar** o resumo para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para The Machine.

A preparação para reuniões usa esse resumo, mas só as linhas relacionadas à área da tarefa, Trabalho ou Pessoal. Ele fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

Toda página de pessoa e organização tem uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e seus resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros na parte de cima mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** exibe o restante. Em uma reunião, cada pessoa aparece uma vez. Se houver notas ou uma transcrição, aparece **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são privadas: o Graph da equipe mostra apenas o que as regras de compartilhamento permitem. Na página, a opção **Equipe**, acima da Linha do tempo, mostra o que colegas compartilharam, com o nome de quem compartilhou cada item. **Meus** mostra apenas o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para lê-la. **Responder**, na parte de baixo, abre uma janela de resposta ali mesmo. A resposta a um e-mail fica na mesma conversa, com **Para** e **Assunto** preenchidos. A resposta a um chat vai para a mesma conversa no LinkedIn, WhatsApp, Slack e outros serviços. Em uma mensagem sua, aparece **Fazer follow-up**. A conversa aparece acima do campo de texto, com a mensagem mais recente no fim. Role para cima para ver as mensagens anteriores.

Escreva sua resposta no campo ou toque em **Criar rascunho para mim** para criar um rascunho que você pode editar. Nada é enviado até você tocar em **Enviar agora** ou **Enviar mais tarde**. A mensagem aparece em Atividade, como qualquer outra que você enviar. Se não puder ser enviada, ela fica em uma tarefa para você enviar por lá.

**Responder** aparece apenas onde The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** mostram as pessoas de acordo com o Tipo indicado na página de cada uma. A opção que você escolheu (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, assim como familiares ou amigos seus (uma esposa, um pai), ficam como Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca vê os contatos pessoais.

## Adicionar alguém

Toque em **Nova pessoa**, no topo de Pessoas, ou em **+** na barra superior do celular. Informe um nome e, se souber, o e-mail e a organização. Se alguém parecido já estiver no seu Graph, essa pessoa aparece primeiro no formulário para você abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adicionar fica na lista mesmo que ainda não tenha mensagens. A primeira mensagem é associada a ela.

## Editar alguém

**Editar**, no topo da página, permite mudar o nome, o cargo, a organização, a cidade, o LinkedIn, os telefones e os e-mails da pessoa, o que ela representa para você e se é Trabalho ou Pessoal. O campo **Notas** serve para você registrar o que quiser lembrar. As notas são mantidas ao mesclar pessoas. **Salvar** guarda as alterações; **Cancelar** descarta as alterações.

Suas edições são mantidas quando os dados da pessoa são consultados novamente e também ao usar **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, ele volta a ser o nome usado nas mensagens da pessoa.

Para mudar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma foto encontrada para a pessoa ou toque em **Remover foto**. A foto fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se elas são a mesma pessoa, e o topo da lista de Pessoas mostra quantos possíveis duplicados há. **Revisar** abre as pessoas em **Mesma pessoa?**. **Mesclar** reúne as informações, mensagens, notas, funções e projetos das duas. **Não é a mesma** mantém os perfis separados. Sua resposta aparece no par por um instante; depois, ele sai da lista. A lista desaparece quando não há mais nada para confirmar.

Alguém com um endereço que só parece com um que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca basta para associar pessoas em domínios diferentes, pois qualquer pessoa pode digitá-lo. Dois endereços em domínios diferentes só são sugeridos quando há outra ligação entre eles, como pessoas em comum ou um projeto pequeno. Para associar alguém apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso haver mais informações: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que use seu nome em um endereço que não é seu nunca é sugerido. Em vez disso, adicione seus outros endereços em **Configurações**, em [Seus endereços](settings.md#your-addresses).

Quando só o primeiro nome coincide em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Se apenas o primeiro nome coincidir com o de alguém em uma reunião marcada a partir de um chat, ou se o endereço for de alguém que você já conhecia e apenas a pessoa no chat disser que é dela, The Machine pergunta. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e alguém com quem você conversa pessoalmente não são associados automaticamente só por terem um nome em comum. Eles aparecem como uma pergunta.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. Toque em **Desfazer** logo depois para separar todos novamente.

Para associar duas pessoas por conta própria, abra uma delas, toque em **⋯**, em **Mesma pessoa que…** e escolha a outra. A página da pessoa mesclada mostra o motivo em **Associada a partir de**, com **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, toque em **Excluir**. Isso remove a pessoa e tudo que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens apenas entre vocês e as notas sobre ela.

As tarefas que envolvem a pessoa continuam, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversário do Facebook com o nome ou o endereço dela. Essa ação não pode ser desfeita.

## E-mail devolvido

Quando um e-mail para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa passa para o primeiro lugar. Se houver outro endereço conhecido, novos rascunhos nunca serão enviados para o endereço devolvido. Se for o único endereço, a tela de envio avisa você, mas ainda é possível enviar.

Um e-mail conta como devolvido quando o servidor informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O aviso desaparece quando a pessoa escreve usando esse endereço novamente ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço de trabalho recebem cargo, foto, LinkedIn e cidade por meio de uma consulta, como a de [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes de uma primeira reunião e a busca na web (confira [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações, a página da pessoa também mostra a descrição, desde quando ela está no cargo atual e os dois cargos anteriores. A preparação também usa essas informações. A descrição só é usada quando a pessoa não tem uma biografia própria.

Suas conexões também recebem informações de fontes que já consultam: cargo, telefone e fuso horário do Slack; biografia e cidade do X; título e foto do LinkedIn; cargos do Google contacts e do Salesflare; e a foto de um contato do Salesflare, quando o próprio Salesflare a mantém. Passe o cursor sobre a linha abaixo do nome para ver a origem das informações.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são adicionadas por meio da sincronização do WhatsApp e da conexão com seus chats do Telegram: até 50 por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Nada é enviado a elas. Uma importação de aniversários do Facebook adiciona a foto de perfil de alguém que ainda não tem foto quando você salva a importação ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho acompanha o registro compartilhado da pessoa. Fotos do Google contacts, WhatsApp, Telegram ou Facebook, assim como fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus endereços e números, incluindo apelidos, são sempre seus e nunca pertencem a alguém no seu Graph. Se você pesquisar por si ou adicionar alguém usando um dos seus endereços, **Sobre você** será aberto. Uma importação ignora sua própria linha.

A página Sobre você lista seus endereços e a origem de cada um. Para alterá-los, acesse **Configurações**, na seção Conta. Para enviar seus dados de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Confira [Compartilhar um contato](share-contact.md).

## O que a pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, apenas com as palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta. Também é preciso haver informações do seu lado, como suas próprias mensagens ou reuniões com essa pessoa. Você não precisa confirmar nada. Se estiver errado, use **Editar** na página ou **⋯** na linha em **Mudanças recentes** para corrigir. The Machine aprende com suas edições.

## O que se sabe sobre alguém

As informações sobre alguém ficam na página da pessoa, em **Informações conhecidas**. As informações gerais ficam em Aprendizado. Toque em **Adicionar** para incluir uma informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre essa pessoa** transforma a informação em algo geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine mudou ou aprendeu: uma função, o local de trabalho de alguém, a relação entre duas pessoas, uma informação ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma linha estiver errada, use **⋯** para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre essa pessoa** ou **Desfazer** para devolver um projeto ao lugar anterior. Três linhas são exibidas. **Mostrar mais** exibe o restante.

Quando sua Machine atualiza alguém, um pequeno ponto aparece ao lado da pessoa na lista, e **4 pessoas atualizadas hoje** aparece no topo da lista. Confira [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
