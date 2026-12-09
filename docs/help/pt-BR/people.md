---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: página, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: da1345c41d6b01a7
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros envios não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome da própria loja) conta para a organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

Ela começa com a foto, o nome, o cargo, a organização e o local da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todo dia · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Para contatos mais antigos, aparece uma data. Passe o cursor sobre ela para ver a data exata. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, junto da origem (Contatos do Google, Google Agenda, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa é para você, contato de Trabalho ou Pessoal, e sua Família ou Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela participa, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feita** e **Descartar**) e a **Linha do tempo** dela.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou, e a empresa ou o sobrenome da pessoa corresponde.

Se uma página mostrar **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** no fim da página.

## Resumo

Algumas frases curtas no topo da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com os nomes de todos os envolvidos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e confere cada frase antes. Geralmente, uma vez por dia; em algumas horas quando algo muda entre vocês, como um novo prazo ou um pedido retirado.

Uma frase vaga fica de fora. Se não houver nada específico a dizer, não há resumo. Cada frase leva à origem: mensagens do mesmo dia aparecem juntas, com uma data e a quantidade, e podem ser abertas em conjunto.

Use **Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve a escrita para The Machine.

As preparações para reuniões usam esse resumo, mas só as frases do lado daquela tarefa (Trabalho ou Pessoal). Ele fica na sua Machine; sua equipe nunca o vê.

## Linha do tempo

Toda página de pessoa ou organização tem uma, em ordem da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, da mais próxima para a mais distante. **Mostrar todos os próximos** mostra as demais. Uma reunião mostra quem participou, cada pessoa uma vez. Quando há notas ou transcrição, aparece **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe** acima da Linha do tempo adiciona o que colegas compartilharam, com a origem indicada em cada item. **Meus** mostra apenas os seus.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat abre na mensagem mais recente. Role para cima para ver as anteriores. **Responder**, na parte de baixo, abre uma janela de resposta ali mesmo. A resposta a um e-mail fica na conversa, com **Para** e **Assunto** preenchidos. A resposta a um chat vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros. Em uma mensagem sua, aparece **Fazer follow-up**.

A resposta a um chat funciona como em um app de chat: a pessoa ou o grupo aparece no topo, a conversa ocupa a janela, com as mensagens mais recentes embaixo, e você pode rolar para cima para ver as anteriores. Digite no campo na parte de baixo. Pressione Enter ou o botão de enviar para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha.

No celular, a mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para voltar à lista, no ponto em que você parou.

A resposta a um e-mail funciona como em um app de e-mail. O assunto aparece no topo, seguido da conversa para você ler. Pressione **Responder** ou **Responder a todos**, abaixo da conversa, para escrever. Use a seta ao lado de **Para** para adicionar Cc e Cco. Remova alguém pelo × ao lado do nome ou digite um endereço para adicionar alguém. Sua assinatura aparece abaixo do texto, e o e-mail respondido fica citado em seguida, como nos apps de e-mail. Pressione **•••** para ver a citação.

Pressione o brilho (**Criar rascunho para mim**) para gerar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de enviar. Para **Enviar mais tarde**, pressione a seta ao lado de enviar. Se fechar a janela sem enviar, seu texto fica salvo para a próxima vez. Ele aparece em Atividade, como qualquer mensagem que você envia. Se não puder ser enviado, fica em uma tarefa para você enviar por lá.

**Responder** só aparece onde The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas pelo Tipo indicado na página delas. A opção escolhida por você (**Editar**) tem prioridade. Caso contrário, pessoas da sua Família e seus Amigos, além de familiares ou amigos para você (como esposa ou pai), são classificados como Pessoal, não importa de qual endereço escrevam. Sua equipe nunca tem acesso aos contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo de Pessoas ou **+** na barra superior do celular. Informe um nome e, se souber, um e-mail e uma organização. Se já houver alguém parecido no seu Graph, o formulário mostra essa pessoa primeiro, para você abrir a página existente. **Adicionar** abre a nova página.

Alguém que você adiciona permanece na lista, mesmo sem mensagens. A primeira mensagem dessa pessoa é associada a ela.

## Editar alguém

**Editar**, no topo da página, permite mudar o nome, o cargo, a organização, o local, o LinkedIn, os telefones e e-mails, o que a pessoa é para você e se o contato é de Trabalho ou Pessoal. O campo **Notas** serve para você guardar o que quiser lembrar. As notas são mantidas ao mesclar pessoas. **Salvar** salva as alterações; **Cancelar** mantém tudo como estava.

Suas alterações são mantidas mesmo quando os dados da pessoa são consultados novamente e também ao usar **Mesclar** e **Desfazer**. Apague um campo para voltar a usar o valor consultado. Se apagar o nome, o nome das mensagens da pessoa aparece de novo.

Para mudar a foto, clique nela: use **Enviar uma imagem**, escolha uma das fotos encontradas para a pessoa ou **Remover foto**. A foto fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se são a mesma pessoa, e o topo de Pessoas mostra quantos possíveis duplicados existem. **Revisar** mostra os pares em **Mesma pessoa?**. **Mesclar** junta as pessoas e todas as mensagens, notas, funções e projetos delas. **Não é a mesma** mantém as pessoas separadas. Sua resposta aparece no par por um momento, depois ele sai da lista. A lista desaparece quando não houver mais nada para confirmar.

Uma pessoa com um endereço que só se parece com o de alguém que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerida como a mesma pessoa. Só você pode atribuir uma função a ela.

Um nome, sozinho, nunca basta para associar pessoas de domínios diferentes, porque qualquer pessoa pode usar o mesmo nome. Dois endereços em domínios diferentes só são sugeridos quando algo mais os conecta, como as mesmas pessoas ou um projeto pequeno. Um primeiro nome sozinho ("Sam" e "Sam Lee") exige mais: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que use seu nome em um endereço que não é seu nunca é sugerido. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome corresponde em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando só o primeiro nome corresponde a uma reunião marcada por um chat, ou quando o endereço pertence a alguém que você já conhecia e só a pessoa no chat diz que é dela, você precisa confirmar. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente: aparecem como uma pergunta para você.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. **Desfazer** logo depois separa todos novamente.

Para juntar duas pessoas por conta própria, abra uma delas, depois **⋯**, **Mesma pessoa que…** e escolha a outra. A página da pessoa mesclada mostra o motivo em **Associada a partir de**, com **Desfazer** para separá-las novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, pressione **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o registro, os endereços, os dados consultados, as mensagens só entre vocês e as notas sobre ela.

As tarefas que envolvem essa pessoa são mantidas, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook que tenha o nome ou endereço dela. Essa ação não pode ser desfeita.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Novos rascunhos nunca são enviados para esse endereço quando outro é conhecido. Se for o único endereço, a tela de envio avisa você, mas ainda é possível enviar.

Um e-mail é considerado devolvido quando o servidor de e-mail informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve novamente usando esse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço de trabalho recebem um cargo, uma foto, um perfil do LinkedIn e uma cidade, consultados como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para encontrar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também interrompe a [busca na web antes de uma primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também interrompe a consulta ao site antes de uma primeira reunião e a busca na web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre a pessoa, a página também mostra a descrição dela, desde quando ocupa o cargo atual e os dois cargos anteriores. As preparações também usam essas informações, mas só mostram a descrição quando a pessoa não tem uma biografia própria.

Suas Conexões ganham mais informações com o que já foi consultado: cargo, telefone e fuso horário do Slack; biografia e local do X; título e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare, quando o próprio Salesflare a mantém. Passe o cursor sobre a linha abaixo do nome para ver a origem das informações.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são obtidas pela sincronização do WhatsApp e pela conexão com os chats do Telegram: até 50 por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Nada é enviado para elas. Uma importação de aniversários do Facebook adiciona a foto de perfil de alguém sem foto quando você a salva ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena de uma foto de trabalho acompanha o registro compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, além das fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre seus e nunca são de alguém no seu Graph. Ao pesquisar por você ou adicionar uma pessoa com um dos seus endereços, **Sobre você** é aberto. Uma importação também ignora sua própria linha.

Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seus dados de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa é para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, junto apenas das palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta: também é preciso haver algo do seu lado, como suas próprias mensagens ou reuniões com essa pessoa. Você não precisa confirmar nada. Algo está errado? **Editar** na página da pessoa corrige a informação, assim como **⋯** na linha correspondente em **Mudanças recentes**. The Machine aprende com suas alterações.

## O que ela sabe sobre alguém

Os fatos sobre alguém aparecem na página da pessoa, em **Conhecido sobre**, enquanto Aprendizado mantém os fatos gerais. **Adicionar** salva mais um fato, com as suas palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre** a pessoa transforma o fato novamente em um fato geral, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu sobre ela: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Quando uma informação está errada, **⋯** na linha permite corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para colocar um projeto de volta onde estava. Três linhas aparecem de início; **Mostrar mais** mostra as demais.

Uma pessoa que sua Machine atualizou hoje aparece com um ponto pequeno na lista Pessoas, e **4 pessoas atualizadas hoje** no topo da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
