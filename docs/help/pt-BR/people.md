---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: páginas, resumos e linhas do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 4345240fa1c6e114
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros envios não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada uma tem seus próprios filtros. Veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, nome de uma loja) é associada à organização, não a uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

A página começa com a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem com a data. Passe o cursor sobre a data para ver o dia exato. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. A data de **Aniversário** também aparece aqui, junto com a origem da informação (Contatos do Google, Google Calendar, Facebook, suas notas ou você). Veja [O Graph](graph.md#birthday).
- **Com você**: quem a pessoa é para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que são da mesma pessoa, como um e-mail de trabalho com o endereço pessoal da pessoa em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou e o sobrenome ou a empresa corresponde.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte de baixo da página.

## Resumo

Algumas frases curtas no topo da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com os nomes de todos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e confere cada frase antes. Geralmente, isso acontece uma vez por dia. Se algo relacionado à pessoa mudar, como um novo prazo ou um pedido retirado, o resumo é atualizado em algumas horas.

Informações vagas ficam de fora. Se não houver nada específico para dizer, não há resumo. Cada frase leva à sua origem: mensagens do mesmo dia aparecem juntas, com a data e a quantidade, e abrem ao mesmo tempo.

Use **Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

Os preparativos para reuniões usam esse resumo, mas apenas as frases relacionadas ao lado daquela tarefa, Trabalho ou Pessoal. Ele fica na sua Machine. Sua equipe não consegue vê-lo.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma linha do tempo, começando pelos itens mais recentes: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, da mais próxima para a mais distante. **Mostrar todos os próximos** mostra as demais. Uma reunião mostra quem participou, cada pessoa uma única vez. Reuniões com notas ou transcrição têm o rótulo **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas. O Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da linha do tempo, adiciona o que colegas compartilharam. Cada item indica quem compartilhou. **Meus** mostra apenas os seus itens.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** mostram as pessoas de acordo com o Tipo indicado na página delas. O tipo que você escolher (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, além de familiares ou amigos seus (como esposa ou pai), ficam em Pessoal, não importa de qual endereço escrevam. Sua equipe nunca vê seus contatos pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo de Pessoas ou **+** na barra superior do celular. Informe um nome e, se souber, o e-mail e a organização. Se alguém parecido já estiver no seu Graph, o formulário mostra essa pessoa primeiro, para você abrir a página existente. **Adicionar** abre a nova página.

A pessoa que você adiciona fica no Graph mesmo que ainda não haja mensagens. Quando ela enviar a primeira mensagem, as informações serão associadas.

## Editar alguém

**Editar**, no topo da página da pessoa, permite alterar nome, cargo, organização, cidade, LinkedIn, telefones e e-mails, quem ela é para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você registrar o que quiser lembrar. As notas continuam lá depois de uma mesclagem. **Salvar** mantém as alterações. **Cancelar** descarta as alterações.

Suas edições são mantidas quando os dados da pessoa são consultados novamente, e também ao usar **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, ele volta a ser o nome usado nas mensagens da pessoa.

Para mudar a foto, clique nela e escolha **Enviar uma imagem**, uma foto encontrada para a pessoa ou **Remover foto**. A foto fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página delas pergunta se são a mesma pessoa, e Pessoas mostra as duas em **Mesma pessoa?**. **Mesclar** junta as informações, incluindo mensagens, notas, funções e projetos. **Não é a mesma** mantém as pessoas separadas permanentemente. Sua resposta aparece no par por um instante, e depois ele sai da lista. A lista desaparece quando não há mais nada para confirmar.

Alguém com um endereço que apenas se parece com um que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca basta para associar alguém entre dois domínios, já que qualquer pessoa pode usar o mesmo nome. Dois endereços em domínios diferentes só são sugeridos quando algo mais os relaciona, como pessoas em comum ou um projeto pequeno. Para um primeiro nome sozinho ("Sam" e "Sam Lee"), é preciso haver mais informações, como a mesma empresa, o mesmo telefone ou o mesmo perfil do LinkedIn.

Alguém que usa seu nome em um endereço que não é seu nunca é sugerido como você. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome corresponde entre domínios diferentes, como "Sam" e "Sam Lee", a associação só é sugerida se o número de telefone ou o perfil do LinkedIn também for o mesmo.

Quando apenas o primeiro nome corresponde a uma reunião criada a partir de um chat, ou quando o endereço pertence a alguém que você já conhecia e somente a pessoa no chat diz que ele é seu, The Machine pergunta. Ela nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente. Eles aparecem como uma pergunta.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto aqueles que você marcou como **Não é a mesma**. Use **Desfazer** logo depois para separá-los novamente.

Para associar duas pessoas por conta própria, abra uma delas e selecione **⋯**, **Mesma pessoa que…** e a outra pessoa. A página da pessoa mesclada mostra o motivo em **Associada a partir de**, com a opção **Desfazer** para separá-las novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, selecione **Excluir**. Isso remove a pessoa e tudo o que sua Machine sabe sobre ela: o registro, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas que envolvem a pessoa continuam, mas o nome é removido. Ela não será adicionada novamente, nem por uma importação nem por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mails devolvidos

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Se houver outro endereço conhecido, novos rascunhos nunca serão enviados para o endereço devolvido. Se esse for o único endereço, a tela de envio mostrará um aviso, mas ainda será possível enviar.

Um e-mail é considerado devolvido quando o servidor de e-mail informa que o endereço não existe ou depois de 3 falhas temporárias ao longo de uma semana. O aviso desaparece quando a pessoa escreve novamente usando esse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço de trabalho recebem um cargo, uma foto, um perfil do LinkedIn e uma cidade, consultados como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative a consulta em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Essa opção também desativa a [pesquisa na Web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a pesquisa na Web. Veja [Para revisar suas reuniões](calendar.md#ready-for-your-meetings).

Quando a consulta encontra informações sobre a pessoa, a página também mostra a descrição dela, desde quando ocupa o cargo atual e os dois cargos anteriores. Os preparativos também usam essas informações. A descrição só é usada quando a pessoa não tem uma biografia própria.

Suas Conexões incluem outras informações que já foram consultadas: cargo, telefone e fuso horário do Slack; biografia e cidade do X; título profissional e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare, quando o próprio Salesflare a mantém. Passe o cursor sobre a linha abaixo do nome para ver a origem das informações.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são sincronizadas pela sua sincronização do WhatsApp e pela conexão com seus chats do Telegram: até 50 por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Nada é enviado a elas. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que não tem foto quando você salva a importação ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho é incluída no registro compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre seus, nunca de alguém no seu Graph. Ao buscar por você ou adicionar uma pessoa com um dos seus endereços, a página **Sobre você** é aberta. Uma importação também ignora sua própria linha.

A página Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar suas informações de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## Quem a pessoa é para você

As funções que sua Machine identifica nas suas mensagens aparecem na página da pessoa, em **Para você**, apenas com as palavras que indicam a função, como um cargo. Alguém dizer que é seu contador ou cliente não basta. Também é preciso haver informações do seu lado, como suas próprias mensagens ou reuniões com a pessoa. Não é preciso esperar sua confirmação. Se algo estiver errado, use **Editar** na página da pessoa ou **⋯** na linha em **Mudanças recentes**. The Machine aprende com suas edições.

## O que sua Machine sabe sobre alguém

As informações sobre a pessoa ficam na página dela, em **Informações conhecidas**. Aprendizado guarda as informações gerais. Use **Adicionar** para incluir outra informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre essa pessoa** transforma a informação em algo geral novamente, em **Aprendizado**, na seção **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, que fica recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, mostra o que sua Machine mudou ou aprendeu sobre ela: uma função, o local de trabalho, a relação entre duas pessoas, uma informação ou a mudança de um projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma linha estiver errada, use **⋯** para corrigir ali mesmo: **Editar**, **Remover**, **Não é sobre essa pessoa** ou **Desfazer** para devolver um projeto ao lugar de antes. São exibidas três linhas. **Mostrar mais** exibe as demais.

Alguém atualizado pela sua Machine hoje aparece com um ponto na lista Pessoas, e **4 pessoas atualizadas hoje** no topo da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, inicia uma tarefa sobre essa pessoa, organização ou projeto.
