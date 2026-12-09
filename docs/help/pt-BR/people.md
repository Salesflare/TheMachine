---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: páginas, resumos e linhas do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: b01faf8b8c158399
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, a partir das suas mensagens e reuniões. Newsletters, recibos e outros e-mails não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. **Mostrar como pessoa** adiciona alguém à lista. Os campos, as etiquetas e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, nome de uma loja) é associada à organização, não a uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

No começo da página aparecem a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem com a data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, junto com a origem da informação (Contatos do Google, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa representa para você, se é um contato de Trabalho ou Pessoal, e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre o perfil da pessoa no Slack ou a conversa mais recente de vocês por lá.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal da pessoa em cópia. Isso também acontece quando alguém com quem você conversa agenda uma ligação pelo link que você enviou e o sobrenome ou a empresa da pessoa coincide.

Se a página mostrar **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte de baixo da página.

## Resumo

Algumas frases curtas no início da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada frase antes. Em geral, uma vez por dia. Quando algo relacionado à pessoa muda, como um novo prazo ou um pedido retirado, o resumo é atualizado em algumas horas.

Uma frase vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada frase leva à sua origem: mensagens do mesmo dia compartilham uma data com a quantidade de mensagens, e abrem juntas.

Use **Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para The Machine.

A preparação para reuniões usa esse resumo, mas apenas as frases relacionadas ao lado daquela tarefa (Trabalho ou Pessoal). O resumo fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

Toda página de pessoa e organização tem uma, da mais recente para a mais antiga: e-mails, reuniões e seus resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma fonte de cada vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, da mais próxima para a mais distante. **Mostrar todos os próximos** exibe as demais. Uma reunião mostra quem participou, cada pessoa uma vez. As reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da Linha do tempo, adiciona o que seus colegas compartilharam, com a indicação de quem compartilhou cada item. **Meus** mostra apenas os seus itens.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que permite resposta abre como o próprio chat, pela linha do tempo, pela Busca ou pela Caixa de entrada, com o campo de texto na parte de baixo. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros apps. Um e-mail que permite resposta abre na conversa, com **Responder** e **Responder a todos** abaixo da mensagem mais recente. A resposta é enviada nessa conversa, com os campos **Para** e **Assunto** preenchidos.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abri-la da mesma forma.

Um chat aparece como em um app de mensagens. No topo ficam a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o app logo abaixo. A conversa ocupa a tela, com a mensagem mais recente na parte de baixo. Role para cima para ver mensagens mais antigas. Digite no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para começar uma nova linha. No celular, Enter adiciona uma nova linha, e o teclado só abre quando você toca no campo.

No celular, a mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão de voltar do celular para retornar à lista de onde você veio.

Uma resposta por e-mail aparece como em um app de e-mail. O assunto fica no topo e a conversa aparece primeiro, para você poder lê-la. Pressione **Responder** ou **Responder a todos** abaixo da conversa para escrever. Use a seta ao lado de **Para** para adicionar Cc e Bcc. Remova alguém pelo × ao lado do nome ou digite um endereço para adicionar a pessoa. Sua assinatura aparece abaixo do texto, e o e-mail respondido fica citado abaixo, como nos apps de e-mail. Pressione **•••** para vê-lo.

Pressione o brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮**, no canto superior direito, tem as opções **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não permite resposta também tem a opção **Abrir no**.

Se você fechar a janela sem enviar, o texto fica salvo para a próxima vez. Ele aparece em Atividade, como qualquer mensagem que você envia. Se não for possível enviar, ele fica aguardando em uma tarefa para você enviar por ali.

**Responder** só aparece quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas pelos colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo indicado na página delas. A opção que você escolher (**Editar**) tem prioridade. Caso contrário, pessoas da sua Família e seus Amigos, além de pessoas cuja relação com você é de família ou amizade (como esposa ou pai), são classificadas como Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca vê contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo de Pessoas ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se já houver alguém parecido no seu Graph, o formulário mostra essa pessoa primeiro, para você abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adicionar fica na sua lista, mesmo que ainda não tenha mensagens. A primeira mensagem associa os dados a ela.

## Editar alguém

**Editar**, no topo da página da pessoa, permite alterar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e os e-mails, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você registrar o que quiser lembrar. As notas são mantidas ao mesclar pessoas. **Salvar** guarda as alterações; **Cancelar** descarta as alterações.

Suas alterações são mantidas mesmo quando os dados da pessoa são consultados novamente e continuam após **Mesclar** e **Desfazer**. Apague um campo para voltar a usar o valor encontrado na consulta. Se apagar o nome, o nome usado nas mensagens da pessoa volta a aparecer.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma foto encontrada para a pessoa ou **Remover foto**. A foto fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se elas são a mesma pessoa, e o topo de Pessoas mostra quantos possíveis contatos duplicados existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** junta os dados, incluindo todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados permanentemente. Sua resposta aparece no par por um instante, e depois ele sai da lista. A lista desaparece quando não houver mais nada para confirmar.

Um contato com um endereço que apenas se parece com um que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a esse contato.

Um nome sozinho nunca basta para associar alguém entre domínios diferentes, já que qualquer pessoa pode digitar um nome. Dois endereços em domínios diferentes só são sugeridos quando existe outro vínculo, como as mesmas pessoas ou um projeto pequeno. Para nomes que compartilham apenas o primeiro nome ("Sam" e "Sam Lee"), é preciso haver também a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que usa seu nome em um endereço que não é seu nunca é sugerido como sendo você. Em vez disso, adicione seus outros endereços em **Configurações**, em [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome coincide entre domínios diferentes, como "Sam" e "Sam Lee", os perfis só são sugeridos se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando apenas o primeiro nome coincide com o de alguém em uma reunião marcada por um chat, ou quando o endereço pertence a alguém que você já conhecia e só a pessoa no chat diz que é dela, The Machine pede a sua confirmação. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal com apenas um nome em comum não são associados automaticamente. Eles aparecem como uma pergunta para você.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. Use **Desfazer** logo em seguida para separar todos de novo.

Para juntar duas pessoas manualmente, abra uma delas, depois **⋯**, **Mesma pessoa que…** e escolha a outra. A página do perfil mesclado mostra o motivo em **Mesclado de**, com **Desfazer** para separar as pessoas de novo.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯, escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens que só vocês trocaram e as notas sobre ela.

As tarefas relacionadas à pessoa continuam, mas o nome dela é removido. Ela não será adicionada de novo, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Rascunhos novos nunca são enviados para esse endereço se outro endereço for conhecido. Se for o único, a tela de envio avisa você, mas ainda é possível enviar.

Um e-mail é considerado devolvido quando o servidor de e-mail informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O aviso desaparece quando a pessoa escreve novamente usando esse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço de e-mail corporativo têm cargo, foto, LinkedIn e cidade consultados como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para encontrar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative isso em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a busca na web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra dados da pessoa, a página também mostra a descrição dela, há quanto tempo está na função atual e as duas funções anteriores. As preparações também usam essas informações, mas só mostram a descrição quando a pessoa não tem uma própria.

Suas conexões ficam mais completas com informações que já foram consultadas: cargo, telefone e fuso horário do Slack; descrição e localização do X; título e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare quando o próprio Salesflare a mantém. Passe o cursor sobre a linha abaixo do nome para ver de onde veio a informação.

O Outlook adiciona fotos dos colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são obtidas pela sincronização do WhatsApp e pela conexão com seus chats do Telegram: até 50 por dia em cada app, apenas de pessoas que já estão no seu Graph. Nada é enviado a elas. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tem foto quando você salva a importação ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma pequena cópia da foto de trabalho é incluída no perfil compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre seus, nunca de alguém no seu Graph. Ao buscar por você ou adicionar alguém usando um dos seus endereços, a página **Sobre você** é aberta, e uma importação ignora sua própria linha.

Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa representa para você

As funções que sua Machine identifica nas suas mensagens aparecem na página da pessoa, em **Para você**, apenas com as palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta. Também é preciso haver informações do seu lado, como suas próprias mensagens ou reuniões com essa pessoa. Nada fica aguardando sua confirmação. Se algo estiver errado, **Editar** na página da pessoa corrige a informação, ou use **⋯** na linha correspondente em **Mudanças recentes**. The Machine aprende com suas alterações.

## O que se sabe sobre alguém

As informações sobre a pessoa ficam na página dela, em **O que se sabe sobre**, e as informações gerais ficam em Aprendizado. Use **Adicionar** para incluir mais uma informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre essa pessoa** transforma a informação em um dado geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** apaga a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhidas logo acima da linha do tempo de uma pessoa, organização ou projeto, mostram o que sua Machine alterou ou aprendeu sobre eles: uma função, o local de trabalho de alguém, a relação entre duas pessoas, um fato ou uma mudança em um projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Quando uma informação estiver errada, use **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre essa pessoa** ou **Desfazer** para recolocar um projeto onde estava. Três linhas aparecem inicialmente. **Mostrar mais** exibe as demais.

Uma pessoa cujas informações sua Machine atualizou hoje aparece com um pequeno ponto na lista de Pessoas, e **4 pessoas atualizadas hoje** no topo da lista mostra os nomes. Veja [O Graph](graph.md).

## Tarefa sobre alguém

**Nova tarefa** no menu **⋯** de uma pessoa, organização ou projeto inicia uma tarefa sobre ela.
