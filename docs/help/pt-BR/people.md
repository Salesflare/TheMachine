---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: páginas, resumos e linhas do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: machine/graph/core.py, crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2e92da05bf24038f
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros envios não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Pesquise um nome ou descreva quem está procurando, como *advogados em Londres*: veja [Pesquisa](graph.md#search).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) conta para a organização, não como uma pessoa, mesmo depois que você escreve para ela.

Alguém aparece na lista assim que o nome é identificado. Uma conversa cujo remetente ainda não tem nome fica na Caixa de entrada e aparece em Pessoas quando o nome chega. O nome de um serviço (LinkedIn, Slack) nunca é usado como o nome da pessoa.

## Página de uma pessoa

O link no topo volta para onde você abriu a página: **Caixa de entrada**, **Tarefas** ou **Calendário**, ou **Pessoas**, se você veio da lista de Pessoas. Ele funciona da mesma forma no computador e no celular.

A página começa com a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam diariamente · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem com a data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, com a indicação de onde veio (Contatos do Google, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal, e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Network** (em **Com você**): se nenhuma Machine for encontrada, **Convidar para a The Machine** permite preparar um convite. No celular, o botão de convite fica abaixo do status.
- **Documentos**: os arquivos do Google Docs e Word que a pessoa possui ou editou por último, do mais recente ao mais antigo. Veja [Documentos](docs.md#on-people-and-projects).
- **Também em**: os outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês por lá.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e as conversas de uma pessoa são associados automaticamente quando fica claro que são da mesma pessoa, como um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa agenda uma ligação pelo link que você enviou e o nome da empresa ou o sobrenome corresponde.

Se a página mostrar **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, abra **Ajuda** e depois **Relatar um bug**.

## Resumo

Algumas frases curtas no topo da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todos. A The Machine reescreve o resumo quando há novidades, somente para pessoas com quem você realmente mantém contato, e verifica cada frase antes. Isso acontece normalmente uma vez por dia, ou em algumas horas quando algo muda, como um novo prazo ou um pedido retirado.

Frases vagas não aparecem. Se não houver nada específico para dizer, não há resumo. Cada frase leva à fonte: mensagens do mesmo dia aparecem agrupadas sob uma data, com a quantidade de mensagens, e podem ser abertas juntas.

Use **Editar** para escrever do seu jeito. Quando há novidades, a The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve a escrita para ela.

A preparação para reuniões usa o resumo, mas só as frases relacionadas ao lado dessa tarefa, Trabalho ou Pessoal. Ele fica na sua Machine; sua equipe nunca o vê.

## Linha do tempo

Cada página de pessoa e organização tem uma linha do tempo, da atividade mais recente à mais antiga: e-mails, reuniões e seus resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), conversas do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e atualizações de projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** exibe as outras. Cada reunião mostra quem participou, com cada pessoa listada uma só vez. Reuniões com notas ou transcrição indicam **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são privadas: o Graph da equipe mostra apenas o que as regras de compartilhamento permitem. Em uma página, **Equipe**, acima da linha do tempo, adiciona o que colegas compartilharam, com a indicação de quem compartilhou cada item. **Meus** mostra somente o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Uma conversa à qual você pode responder abre como a própria conversa, pela linha do tempo, pela Pesquisa, pela Caixa de entrada ou por uma tarefa, com o campo de texto na parte inferior. Uma resposta no chat vai para a mesma conversa no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que você pode responder abre na conversa, com a mensagem mais recente aberta. As opções **Responder**, **Responder a todos** e **Encaminhar** aparecem abaixo. A resposta vai para a mesma conversa, com os campos **Para** e **Assunto** preenchidos.

A conversa de e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no topo da tela. Mensagens mais antigas ficam recolhidas em uma linha. Toque em uma delas para abrir. Mensagens não lidas permanecem abertas. Em conversas longas, a primeira e a última mensagem ficam visíveis. Clique em **mais mensagens** para ver as outras. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou no espaço vazio no cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também pode encontrar essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, só o controle que você pressiona fica brevemente destacado.

Na Caixa de entrada em uma tela grande, as Informações da conversa aparecem ao lado da conversa. No celular, abrem em uma tela própria. Role para baixo para ver as seções seguintes.

As Informações da conversa mostram com quem você está conversando, o número ou endereço da pessoa, o canal, **Perfil** e **Nova tarefa**. Abaixo, ficam as tarefas da conversa (**Mostrar tarefas concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Os itens com um perfil no Graph abrem a própria página. Voltar leva você de volta à conversa e a qualquer informação que tenha aberto.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o próprio nome no topo (um canal do Slack aparece como #nome). Grupos do WhatsApp e Telegram mostram a foto do grupo, quando disponível. As Informações da conversa listam as pessoas que escreveram, começando pelas mais recentes, e depois os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abri-la da mesma forma. Em uma tela grande, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, o motivo aparece na parte inferior.

Em um [canal do Slack ou mensagem direta em grupo](slack.md#what-it-can-send), digite no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Sua mensagem aparece na parte inferior depois que você pressiona **Enviar**.

Suas mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Outros aplicativos não mostram essas marcas.

Na Caixa de entrada lado a lado, a conversa de e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço suficiente para três colunas, **Informações da conversa** permanece visível à direita e não aparece no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome vier do trecho do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e as **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto de quem enviou uma mensagem no chat, em um nome no cabeçalho do e-mail ou nas **Informações da conversa**, ou em uma menção com @ que a The Machine reconhece. Se houver um perfil, ele abre no Graph. Volte para continuar lendo de onde parou.

Se não houver um perfil, o nome abre um menu com o endereço ou número da pessoa, quando disponível. **Mensagem** abre uma conversa individual já existente na mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** cria uma tarefa com o nome da pessoa. Pressionar Enter ou Espaço no nome seleciona a primeira ação. Pressione Escape para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com a mensagem Carregando… e a opção **Tentar de novo** caso não seja possível acessá-la.

Um chat tem a aparência de um aplicativo de mensagens. No topo, aparecem a foto ou as iniciais da pessoa com o ícone do aplicativo, o nome dela e, abaixo, o aplicativo. A conversa ocupa a tela, com a mensagem mais recente na parte inferior. Role para cima para ver mensagens anteriores. Digite no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para criar uma nova linha. No celular, Enter cria uma nova linha, e o teclado só abre quando você toca no campo.

Os chats permanecem na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando chegar uma nova, selecione **Novas mensagens** para ir até o final.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar no canto superior esquerdo ou use o botão Voltar do celular para retornar à lista, no ponto em que você parou.

A resposta de um e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor já fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Selecione **De** quando tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, ficam abaixo do texto.

No computador, a resposta abre como um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os nomes aparecem em uma linha. Clique nela para editar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar, e oferece **Editar assunto** e **Abrir em janela separada**, que abre a resposta em uma janela ocupando toda a tela.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o texto como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** por alguns segundos.

No celular ou depois de **Abrir em janela separada**, a seta para voltar leva à conversa e salva o texto como rascunho no final dela. Para descartá-lo, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe de papel: dentro do campo do WhatsApp ou do Intercom, ou no topo de uma resposta de e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela fica oculta enquanto você digita. É possível enviar arquivos pelo WhatsApp, Intercom e e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo.

O WhatsApp aceita um arquivo por mensagem, e o texto que você digitar aparece abaixo dele. Um e-mail ou uma resposta do Intercom aceita até cinco arquivos e exige algum texto.

Pressione **Encaminhar** abaixo da conversa de e-mail para enviar a mensagem a outra pessoa. Ela será enviada como um novo e-mail, não na conversa original, com o e-mail e os anexos abaixo do seu texto. Remova um anexo pelo × correspondente.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar Enviar. O menu **⋮** no canto superior direito oferece **Informações da conversa**, **Abrir em** o aplicativo (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem à qual você não pode responder também oferece **Informações da conversa** e **Abrir em** nesse menu.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um ícone de i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver na sua Caixa de entrada. A mesma mensagem será aberta lá. O botão Voltar do navegador leva à página de onde você abriu a conversa.

Se você abrir o perfil de alguém pela conversa, Voltar leva à mesma conversa e mantém sua posição de leitura.

O botão mostra **Enviando…** assim que você o pressiona. A conversa permanece aberta e sua mensagem aparece na parte inferior. Escolha **Cancelar**, ao lado de **Aguardando envio**, para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para tentar outra vez. Uma resposta enviada permanece na conversa mesmo antes de o aplicativo sincronizá-la.

Quando você abre a conversa por uma [tarefa](cards.md), a resposta enviada conta para essa tarefa. Um lembrete a devolve para **Aguardando outras pessoas**. Quando sua Machine precisa ler o resultado da resposta, a tarefa informa que ela foi enviada e que está verificando o que falta.

Se fechar a janela sem enviar, o texto fica salvo para a próxima vez. Se não for possível salvar uma resposta depois que você trocar de conversa, aparecerá um aviso de que ela não foi enviada. Abra a conversa original para encontrar o rascunho.

Uma resposta enviada aparece em Atividade como qualquer mensagem que você envia. Se **Enviar mais tarde** ou um encaminhamento foi salvo, mas não pôde ser agendado, ele fica em uma tarefa para você enviar de lá.

**Responder** só aparece quando a The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As guias **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo definido na página delas. A opção escolhida por você (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, e as pessoas que são da família ou amigas para você (uma esposa, um pai), são contatos Pessoais, independentemente do endereço usado para escrever. Sua equipe nunca tem acesso a contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo de Pessoas ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se já houver alguém parecido no Graph, essa pessoa aparece primeiro no formulário para que você possa abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adicionar continua na lista mesmo sem mensagens. A primeira mensagem será associada a ela.

## Editar alguém

**Editar**, no topo da página da pessoa, permite alterar nome, cargo, organização, cidade, LinkedIn, telefones e e-mails, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para guardar o que você quiser lembrar. As notas são mantidas ao mesclar pessoas. **Salvar** aplica as alterações; **Cancelar** mantém tudo como estava.

No computador, se um nome comprido não couber no cabeçalho de edição, ele termina com reticências. Passe o cursor sobre ele ou confira o campo **Nome** para ver o nome completo.

Os campos de edição usam toda a largura do conteúdo da página. As linhas de telefone e e-mail deixam espaço para o botão de remoção.

Em **Contato**, o link do LinkedIn mostra o perfil público da pessoa, quando disponível. Caso contrário, aparece **Perfil do LinkedIn**. Nos dois casos, o link abre o perfil salvo.

Suas alterações são mantidas, inclusive quando os dados da pessoa são consultados novamente, e também depois de **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor encontrado. Se apagar o nome, o nome das mensagens voltará a aparecer.

Para trocar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma foto encontrada para a pessoa ou **Remover foto**. Antes de salvar, recorte a imagem: arraste para reposicioná-la no círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom até a foto inteira caber. Fotos grandes do celular são reduzidas para você e ficam na orientação certa. **Salvar** mostra a nova foto em todos os lugares imediatamente. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página delas pergunta se são a mesma pessoa, e o topo de Pessoas mostra quantos possíveis perfis duplicados existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** junta tudo: mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados definitivamente. Sua resposta aparece por um momento no par, que depois sai da lista. A lista desaparece quando não há mais casos para revisar.

Alguém com um endereço que apenas se parece com um que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome, sozinho, nunca basta para associar pessoas de domínios diferentes, já que qualquer pessoa pode digitar um nome. Dois endereços de domínios diferentes só são sugeridos quando há outro vínculo entre eles, como pessoas em comum ou um projeto pequeno. Para um primeiro nome sozinho ("Sam" e "Sam Lee"), é preciso haver também a mesma empresa, o mesmo telefone ou o mesmo perfil do LinkedIn.

Nunca é sugerido associar alguém que usa seu nome em um endereço que não é seu. Em vez disso, adicione seus outros endereços em Configurações, em [Seus endereços](settings.md#your-addresses).

Quando só o primeiro nome corresponde entre domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo telefone ou perfil do LinkedIn.

Se apenas o primeiro nome corresponder a uma reunião criada a partir de um chat, ou se o endereço pertencer a alguém que você já conhecia e somente a pessoa no chat disser que o endereço é dela, você será perguntado. A The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e uma conversa pessoal que só têm um nome em comum não são associados automaticamente. Eles aparecem como uma opção para revisar.

**Mesclar todos** mescla de uma vez todos os pares da lista, exceto aqueles que você marcou como **Não é a mesma**. Use **Desfazer** logo em seguida para separar todos novamente.

Para associar duas pessoas manualmente, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e depois a outra. A página da pessoa mesclada mostra, em **Associada a partir de**, o motivo da associação, com a opção **Desfazer** para separá-las novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯, escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e tudo que sua Machine sabe sobre ela: o perfil, os endereços, os dados encontrados, as mensagens trocadas somente entre vocês e as notas sobre ela.

As tarefas relacionadas a essa pessoa são mantidas, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação nem por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mails devolvidos

Quando um e-mail enviado a alguém volta, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Se outro endereço for conhecido, novos rascunhos não serão enviados para o endereço devolvido. Se for o único endereço, a tela de envio avisa, mas você ainda pode enviar.

Um e-mail conta como devolvido quando o servidor de e-mail informa que o endereço não existe ou depois de 3 falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve de novo usando esse endereço ou quando um e-mail enviado para ele é entregue.

Se um filtro ocultar um aviso de entrega, o e-mail ainda conta como devolvido. O aviso não aparece na Caixa de entrada, não cria uma tarefa nem envia uma notificação.

Se você escreveu para a mesma pessoa usando dois endereços da mesma caixa de entrada e um deles devolveu o e-mail, um follow-up usa o endereço que funciona e a conversa de e-mail correspondente.
Mesmo que Pessoas não associe esses endereços, [ao reenviar, você pode ver qual endereço usar](follow-ups.md).

## Cargo e foto

Pessoas com um endereço corporativo recebem um cargo, uma foto, um perfil do LinkedIn e uma cidade, encontrados da mesma forma que [os dados de organizações](organization-data.md). Em uma Machine hospedada, a consulta usa apenas o nome da pessoa e o domínio da empresa. Para encontrar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também interrompe a [pesquisa na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também interrompe a consulta a sites antes da primeira reunião e a pesquisa na web. Veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings).

Quando a consulta encontra informações, a página da pessoa também mostra o texto sobre ela, desde quando ocupa o cargo atual e os dois cargos anteriores. A preparação também usa essas informações, mas só inclui o texto sobre ela quando a pessoa não tem uma biografia própria.

Suas conexões ganham mais informações com o que elas já leram: cargo, telefone e fuso horário do Slack; biografia e cidade do X; título e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare, quando o próprio Salesflare a mantém. Passe o cursor sobre a linha abaixo do nome para ver de onde veio a informação.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos de pessoas no WhatsApp e no Telegram são obtidas pela sincronização do WhatsApp e pela conexão com as conversas do Telegram: até 50 consultas por dia em cada serviço, somente para pessoas que já estão no seu Graph. Grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tem foto quando você a salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho é incluída no perfil compartilhado da pessoa. Fotos dos Contatos do Google, do WhatsApp, Telegram ou Facebook, assim como fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus endereços e números, inclusive aliases, são sempre seus, nunca de alguém no seu Graph. Se você pesquisar por si mesmo ou adicionar uma pessoa com um dos seus endereços, **Sobre você** será aberto. Uma importação também ignora sua própria linha.

Sobre você lista seus endereços e de onde veio cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seus dados de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa representa para você

As funções que sua Machine identifica nas suas mensagens aparecem na página da pessoa, em **Para você**, acompanhadas apenas das palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta: também são necessárias informações do seu lado, como suas próprias mensagens ou reuniões com essa pessoa. Não é preciso esperar que você confirme. Se algo estiver errado, **Editar** na página da pessoa corrige ou use **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas alterações.

## O que se sabe sobre alguém

Os fatos sobre a pessoa ficam na página dela, em **Conhecido sobre**, e a seção Aprendizado mantém os fatos gerais. **Adicionar** salva mais um fato com as suas palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre** a pessoa transforma o fato em uma informação geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhidas logo acima da linha do tempo de uma pessoa, organização ou projeto, mostram o que sua Machine alterou ou descobriu: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança de etapa do projeto. Cada linha tem a data e a fonte. Toque na fonte para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para devolver um projeto à etapa anterior. Três linhas aparecem de início. **Mostrar mais** exibe as outras.

Uma pessoa atualizada pela sua Machine hoje tem um pequeno ponto na lista de Pessoas, e a mensagem **4 pessoas atualizadas hoje** no topo da lista mostra os nomes. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre essa pessoa, organização ou projeto. Em um projeto, **Cuidar disso** transforma o projeto inteiro em um objetivo para sua Machine alcançar (veja [Objetivos](dashboard.md)).
