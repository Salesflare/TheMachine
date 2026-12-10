---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: perfil, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f1dbdf63ed6cd41e
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada uma tem seus próprios filtros: consulte [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) conta como pertencente à organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Perfil de alguém

O perfil começa com a foto, o nome, o cargo, a organização e o local da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam diariamente · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Para contatos mais antigos, aparece uma data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, junto com a fonte (Google Contacts, Google Calendar, Facebook, suas notas ou você): consulte [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** de que ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e a **Linha do tempo** dela.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal da pessoa em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou e a empresa ou o sobrenome dessa pessoa corresponde.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte inferior da página.

## Resumo

Algumas linhas curtas no topo do perfil de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com todas as pessoas mencionadas. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e confere cada linha antes. Geralmente, isso acontece uma vez por dia; quando algo relacionado à pessoa muda, como um novo prazo ou um pedido retirado, acontece em poucas horas.

Uma linha vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada linha leva à fonte: mensagens do mesmo dia aparecem agrupadas sob uma data, com a quantidade de mensagens, e são abertas juntas.

Use **Editar** para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o texto para ela.

As preparações para reuniões usam esse resumo, mas apenas as linhas do tipo de tarefa correspondente, Trabalho ou Pessoal. O resumo fica na sua Machine. Sua equipe não pode vê-lo.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** exibe as outras. A reunião mostra quem participou, com cada pessoa listada uma única vez. As reuniões com notas ou transcrição indicam **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas. O Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da Linha do tempo, mostra o que os colegas compartilharam, com o nome de quem compartilhou cada item. **Meus** mostra apenas os seus itens.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que permite resposta abre como o próprio chat, seja pela linha do tempo, pela Busca, pela Caixa de entrada ou por uma tarefa, com o campo de texto na parte inferior. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que permite resposta abre na conversa, com a mensagem mais recente aberta e as opções **Responder**, **Responder a todos** e **Encaminhar** logo abaixo. A resposta vai para a mesma conversa, com os campos **Para** e **Assunto** preenchidos.

Uma conversa por e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no topo da tela. As mensagens antigas ficam recolhidas em uma linha. Toque em uma delas para abri-la. As mensagens não lidas permanecem abertas. Em conversas longas, a primeira e a última mensagem ficam visíveis. Clique em **mais mensagens** para ver as outras. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no topo de um chat ou e-mail, como no WhatsApp, para abrir **Informações da conversa**: com quem você está conversando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo aparecem as tarefas da conversa (use **Mostrar concluídas** para ver as finalizadas), as fotos, os arquivos e os links enviados nas mensagens, as pessoas envolvidas e todas as organizações que o Graph associa a elas, com seus domínios.

Cada item abre a própria página. Voltar leva às Informações da conversa no ponto em que você parou e, depois, à conversa. O nome de um remetente em uma conversa por e-mail também abre o perfil. Pessoas que o Graph ainda não conhece aparecem sem link.

Em um grupo, canal ou e-mail enviado para várias pessoas, o grupo aparece no topo com o próprio nome (um canal do Slack aparece como #nome), e não com o nome ou a foto de quem escreveu por último. Um grupo do Telegram mostra a própria foto. Nas informações, aparecem primeiro, em ordem da mais recente para a mais antiga, todas as pessoas que escreveram no grupo. Depois, aparecem os outros membros do WhatsApp, Telegram ou Slack, por nome. Cada mensagem mostra a foto do remetente ou as iniciais.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abrir a conversa da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Uma conversa que não permite resposta por aqui também abre, para leitura, com uma linha na parte inferior explicando o motivo. Por exemplo, sua própria publicação em um canal do Slack, já que as respostas por aqui são enviadas para uma pessoa.

Um chat tem a aparência de um app de mensagens. No topo, aparecem a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o nome do app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte inferior. Role para cima para ver as mensagens antigas. Digite no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para começar uma nova linha. No celular, Enter começa uma nova linha, e o teclado só aparece quando você toca no campo.

Os chats permanecem na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando chegar uma nova, selecione **Novas mensagens** para ir até o final.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão de voltar do celular para retornar à lista no ponto em que você parou.

Uma resposta por e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor já fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Se você tiver mais de um endereço, escolha **De**. A seta ao lado de **Para** mostra os campos Cco e Assunto. Toque em um nome para ver o endereço ou no × ao lado dele para removê-lo. Sua assinatura e o e-mail citado ficam abaixo do texto, atrás de **•••**.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os nomes aparecem em uma única linha. Clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar. Ele também tem **Editar assunto** e **Abrir em janela separada**, que abre a resposta em uma janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular, ou depois de **Abrir em janela separada**, a seta para voltar leva à conversa e salva o que você escreveu como rascunho no fim dela. Para descartar, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou no topo de uma resposta por e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai do caminho enquanto você digita. É possível enviar arquivos pelo WhatsApp e por e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo. O WhatsApp aceita um arquivo por mensagem, e o texto que você digitar vai abaixo dele. Um e-mail aceita até cinco arquivos.

Pressione **Encaminhar**, abaixo de uma conversa por e-mail, para enviar o e-mail a outra pessoa. Ele será enviado como um novo e-mail, não na conversa, com o e-mail e os anexos abaixo do seu texto. Remova um anexo pelo × ao lado dele.

Pressione o ícone de brilho (**Criar rascunho para mim**) para gerar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮**, no canto superior direito, tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não permite resposta também tem **Informações da conversa** e **Abrir no** nesse menu.

Se você fechar a janela sem enviar, seu texto fica salvo para a próxima vez. Ele aparece em Atividade como qualquer mensagem que você envia. Se não puder ser enviado, ele fica em uma tarefa para você enviar por lá.

**Responder** só aparece quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo definido no perfil. A opção escolhida por você (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, assim como familiares ou amigos para você (uma esposa, um pai), são classificados como Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca tem acesso aos contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo de Pessoas ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se já houver alguém parecido no seu Graph, essa pessoa aparece primeiro no formulário, para que você possa abrir o perfil existente. **Adicionar** abre o novo perfil.

A pessoa que você adicionar continuará na lista, mesmo sem mensagens. A primeira mensagem dela será associada ao perfil.

## Editar alguém

**Editar**, no topo do perfil, permite alterar o nome, o cargo, a organização, o local, o LinkedIn, os telefones e os e-mails da pessoa, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para registrar o que você quiser lembrar. As notas são mantidas ao mesclar perfis. **Salvar** guarda as alterações; **Cancelar** mantém tudo como estava.

Suas alterações são mantidas mesmo quando os dados da pessoa são consultados novamente, e também após **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, o nome usado nas mensagens da pessoa volta a aparecer.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma das fotos encontradas para a pessoa ou escolha **Remover foto**. Antes de salvar, corte a imagem: arraste para reposicioná-la no círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom até a foto caber inteira. As fotos grandes do celular são reduzidas e ajustadas para ficarem na posição correta. **Salvar** atualiza a foto em todos os lugares. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, o perfil pergunta se são a mesma pessoa, e o topo de Pessoas mostra quantas possíveis duplicatas existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** combina os dois perfis e reúne todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados permanentemente. Sua resposta aparece por um momento na dupla, que depois sai da lista. A lista desaparece quando não houver mais nada para perguntar.

Alguém com um endereço que apenas se parece com um endereço que você conhece, como acme-corp.example e acmecorp.example, nunca será sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome, por si só, nunca basta para associar duas pessoas em domínios diferentes, pois qualquer pessoa pode digitar um nome. Dois endereços em domínios diferentes só são sugeridos quando há outra ligação entre eles, como as mesmas pessoas ou um projeto pequeno. Para nomes que compartilham apenas o primeiro nome ("Sam" e "Sam Lee"), é preciso haver mais uma correspondência: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que use seu nome em um endereço que não é seu nunca será sugerido como a mesma pessoa. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome corresponde em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas como iguais se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Se apenas o primeiro nome corresponder a alguém de uma reunião marcada por um chat, ou se o endereço pertencer a alguém que você já conhecia e apenas a pessoa no chat disser que é dela, você será consultado. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e uma conversa pessoal com apenas um nome em comum também não são associados automaticamente. Eles aparecem como uma pergunta.

**Mesclar todos** combina todas as duplas da lista de uma vez, exceto as que você marcou como **Não é a mesma**. **Desfazer**, logo em seguida, separa todas as duplas novamente.

Para juntar duas pessoas manualmente, abra um dos perfis e escolha **⋯**, **Mesma pessoa que…** e o outro perfil. O perfil de uma pessoa mesclada mostra o motivo em **Associado a partir de**, com **Desfazer** para separá-las novamente.

## Excluir alguém permanentemente

No perfil da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, escolha **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas que envolvem a pessoa são mantidas, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou o endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Se houver outro endereço conhecido, novos rascunhos nunca serão enviados para o endereço devolvido. Se esse for o único endereço, a tela de envio mostra um aviso, mas você ainda pode enviar.

Um e-mail é considerado devolvido quando o servidor de e-mail diz que o endereço não existe ou após três falhas temporárias ao longo de uma semana. O aviso desaparece quando a pessoa escreve usando esse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço de e-mail corporativo recebem um cargo, uma foto, dados do LinkedIn e uma cidade, consultados da mesma forma que os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a busca na web (consulte [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre a pessoa, o perfil também mostra o texto sobre ela, desde quando ocupa o cargo atual e os dois cargos anteriores. As preparações também usam essas informações, mas só incluem o texto sobre a pessoa quando ela não tem uma biografia própria.

As informações sobre seus contatos são complementadas com dados que eles já compartilharam: cargo, telefone e fuso horário do Slack; biografia e local do X; título e foto do LinkedIn; cargos do Google Contacts e do Salesflare; e foto de um contato do Salesflare, quando o serviço mantém uma foto. Passe o cursor sobre a linha abaixo do nome para ver a fonte.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são obtidas pela sincronização do WhatsApp e pela conexão com os chats do Telegram: até 50 por dia de cada serviço, somente para pessoas que já estão no seu Graph. Nada é enviado a elas. Uma importação de aniversários do Facebook adiciona a foto de perfil de alguém que não tenha foto quando você salva a importação ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho acompanha o registro compartilhado da pessoa. Fotos do Google Contacts, WhatsApp, Telegram ou Facebook, assim como fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, inclusive aliases, são sempre seus, nunca de alguém no seu Graph. Se você procurar por si mesmo ou adicionar alguém usando um dos seus endereços, **Sobre você** será aberto. Uma importação ignora a sua própria linha.

A página Sobre você mostra seus endereços e a fonte de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Consulte [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem no perfil da pessoa em **Para você**, com apenas as palavras que indicam a função, como um cargo. Alguém dizer que é seu contador ou cliente não basta. Também é preciso haver algo do seu lado, como mensagens ou reuniões suas com essa pessoa. Não é preciso esperar que ela confirme. Se algo estiver errado, **Editar** no perfil corrige a informação. Você também pode usar **⋯** na linha correspondente em **Mudanças recentes**. Sua Machine aprende com as edições.

## O que sabe sobre alguém

Os fatos sobre uma pessoa ficam no perfil dela, em **Informações conhecidas**. O Aprendizado mantém as informações gerais. **Adicionar** permite incluir outra informação com suas próprias palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre** essa pessoa transforma o fato novamente em uma informação geral, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, mostra o que sua Machine alterou ou aprendeu: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança no projeto. Cada linha mostra a data e a fonte. Toque na fonte para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** essa pessoa ou **Desfazer** para devolver um projeto ao estado anterior. Três linhas aparecem de início. **Mostrar mais** exibe as outras.

Uma pessoa cujo perfil sua Machine atualizou hoje aparece com um ponto na lista de Pessoas, e **4 pessoas atualizadas hoje** no topo da lista mostra quem são. Consulte [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, inicia uma tarefa sobre essa pessoa, organização ou projeto.
