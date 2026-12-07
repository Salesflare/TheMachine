---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato, começando pelas mais próximas: páginas, resumos e linhas do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2056ed69c6a019dd
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros envios não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) conta como parte da organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de uma pessoa

A página começa com a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias"; contatos mais antigos aparecem com a data. Passe o cursor sobre ela para ver a data exata. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, com a indicação de onde veio (Contatos do Google, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa é para você, se é um contato de Trabalho ou Pessoal, e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e a **Linha do tempo** dela.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou e o sobrenome ou a empresa corresponde.

Se a página mostrar **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte inferior da página.

## Resumo

Algumas linhas curtas no alto da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todos. The Machine reescreve o resumo quando há algo novo, apenas para pessoas com quem você realmente mantém contato, e confere cada linha antes. Geralmente, uma vez por dia; em algumas horas, quando algo relacionado à pessoa muda, como um novo prazo ou um pedido retirado.

Uma linha vaga fica de fora. Se não houver nada específico a dizer, não há resumo. Cada linha tem um link para a origem: mensagens do mesmo dia compartilham uma data, com a quantidade de mensagens, e abrem juntas.

Use **Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o texto para ela.

A preparação para reuniões usa esse resumo, mas apenas as linhas da categoria daquela tarefa (Trabalho ou Pessoal). Ele fica na sua Machine; sua equipe nunca vê.

## Linha do tempo

As páginas de pessoas e organizações têm uma linha do tempo, em ordem da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e atualizações de projetos. Os filtros no alto mostram uma fonte de cada vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no alto, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** exibe as demais. A reunião mostra quem participou, cada pessoa uma vez. As reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**; clique para ler.

Suas linhas do tempo são privadas: o Graph da equipe mostra apenas o que as regras de compartilhamento permitem. Na página, **Equipe**, acima da linha do tempo, mostra o que seus colegas compartilharam, com a indicação de quem compartilhou cada item. **Meus** mostra apenas os seus itens.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo indicado na página delas. Sua escolha (**Editar**) prevalece. Caso contrário, pessoas da sua Família e Amigos, e familiares ou amigos para você (uma esposa, um pai), são consideradas Pessoais, independentemente do endereço de onde escrevem. Sua equipe nunca recebe contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa** no alto da seção Pessoas ou **+** na barra superior do celular. Informe um nome e, se souber, um e-mail e uma organização. Se alguém parecido já estiver no seu Graph, o formulário mostra essa pessoa primeiro, para você abrir o cadastro existente. **Adicionar** abre a nova página.

A pessoa que você adiciona permanece, mesmo que ainda não haja mensagens. A primeira mensagem associa a pessoa a elas.

## Editar alguém

**Editar**, no alto da página, permite alterar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e e-mails, o que a pessoa é para você e se é de Trabalho ou Pessoal. O campo **Notas** serve para registrar o que você quiser lembrar; as notas são mantidas ao mesclar pessoas. **Salvar** salva as alterações; **Cancelar** mantém tudo como estava.

Suas edições são mantidas mesmo quando os dados da pessoa são consultados novamente e também ao usar **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, o nome das mensagens da pessoa volta a aparecer.

Para mudar a foto, clique nela e use **Enviar uma imagem**, escolha uma das fotos encontradas para essa pessoa ou selecione **Remover foto**. A foto fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se elas são a mesma pessoa, e no alto da seção Pessoas aparece a quantidade de possíveis duplicatas. **Revisar** abre os cadastros em **Mesma pessoa?**. **Mesclar** junta os cadastros e todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém as pessoas separadas permanentemente. Sua resposta aparece no par por um momento, depois ele sai da lista. A lista desaparece quando não houver mais nada para perguntar.

Alguém com um endereço que apenas se parece com um endereço conhecido, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca basta para associar pessoas de domínios diferentes, porque qualquer pessoa pode usar o mesmo nome. Dois endereços de domínios diferentes só são sugeridos quando há outro vínculo, como as mesmas pessoas ou um projeto pequeno. Para associar apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso haver mais: a mesma empresa, o mesmo telefone ou o mesmo perfil do LinkedIn.

Alguém que use seu nome em um endereço que não é seu nunca é sugerido como a mesma pessoa. Adicione seus outros endereços em **Configurações**, em [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome corresponde em domínios diferentes, como "Sam" e "Sam Lee", a sugestão só aparece se o número de telefone ou o perfil do LinkedIn também forem iguais.

Quando apenas o primeiro nome corresponde a uma reunião criada a partir de um chat, ou quando o endereço pertence a alguém que você já conhecia e só a pessoa no chat diz que é dela, você precisa confirmar. The Machine nunca abre um link para verificar.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente: aparecem como uma pergunta.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. Use **Desfazer** logo depois para separá-los novamente.

Para associar duas pessoas por conta própria, abra uma delas e selecione **⋯**, **Mesma pessoa que…** e a outra pessoa. A página da pessoa mesclada mostra o motivo em **Mesclada a partir de**, com a opção **Desfazer** para separá-las novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e selecione **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e tudo que sua Machine sabe sobre ela: o cadastro, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas que envolvem essa pessoa permanecem, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação nem por uma tarefa de aniversário do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Novos rascunhos nunca são enviados para esse endereço quando há outro conhecido. Se for o único endereço, a tela de envio avisa você, mas ainda permite enviar.

Um e-mail é considerado devolvido quando o servidor de e-mail informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve novamente usando esse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço da empresa têm cargo, foto, LinkedIn e cidade consultados da mesma forma que os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na Web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a pesquisa na Web (veja [Para revisar suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações, a página da pessoa também mostra o texto sobre ela, desde quando está no cargo atual e os dois cargos anteriores. A preparação também consulta essas informações, mas só usa o texto sobre a pessoa quando ela não tem uma biografia própria.

Suas conexões ficam mais completas com informações que já foram consultadas: cargo, telefone e fuso horário do Slack; biografia e localização do X; título e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare, se o próprio Salesflare tiver uma. Passe o cursor sobre a linha abaixo do nome para ver de onde veio a informação.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são adicionadas pela sincronização do WhatsApp e pela conexão com seus chats do Telegram: até 50 por dia em cada serviço, apenas de pessoas que já estão no seu Graph. Nada é enviado para elas. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que não tenha foto quando você salva a importação ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho acompanha o registro compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, além das fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre seus, nunca de alguém no seu Graph. Ao pesquisar por você ou adicionar alguém com um dos seus endereços, a página **Sobre você** é aberta, e a importação ignora seu próprio registro.

A página Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seus dados de contato a um colega ou amigo, selecione **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa é para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, com apenas as palavras que indicam a função, como um cargo. Alguém dizer que é seu contador ou cliente não basta: também é preciso haver informações do seu lado, como suas mensagens ou reuniões com essa pessoa. Não é preciso esperar que você confirme. Algo está errado? Use **Editar** na página da pessoa ou **⋯** na linha em **Mudanças recentes** para corrigir. Sua Machine aprende com suas edições.

## O que sua Machine sabe sobre alguém

Os fatos sobre uma pessoa ficam na página dela, em **Conhecido sobre**; **Aprendizado** mantém os fatos gerais. Use **Adicionar** para incluir outro fato com suas próprias palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre** essa pessoa transforma o fato em um fato geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu sobre ela: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma linha estiver errada, use **⋯** para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** essa pessoa ou **Desfazer** para voltar um projeto ao estado anterior. São exibidas três linhas; **Mostrar mais** revela as demais.

Uma pessoa cujas informações sua Machine atualizou hoje aparece com um pequeno ponto na lista Pessoas, e a mensagem **4 pessoas atualizadas hoje** no alto da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, inicia uma tarefa sobre ela.
