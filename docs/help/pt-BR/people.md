---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato, começando pelas mais próximas: perfil, resumo e linha do tempo. Saiba também como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 15ac704c14c643a9
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, mas cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome da própria loja) conta como a organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Perfil de alguém

O perfil começa com a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Para contatos mais antigos, aparece uma data. Passe o cursor sobre ela para ver a data exata. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, com a fonte da informação (Google Contacts, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre o perfil da pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo** dela.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa agenda uma ligação pelo link que você enviou ali, e a empresa ou o sobrenome corresponde.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** no fim da página.

## Resumo

Algumas linhas curtas no início do perfil de uma pessoa, sobre o que foi decidido, perguntado, planejado ou prometido, com o nome de todos os envolvidos. The Machine reescreve o resumo quando há novidades, só para pessoas com quem você realmente mantém contato, e confere cada linha antes. Geralmente, isso acontece uma vez por dia. Quando algo relacionado à pessoa muda, como um novo prazo ou um pedido retirado, o resumo é atualizado em poucas horas.

Informações vagas ficam de fora. Se não houver nada específico para dizer, o resumo não aparece. Cada linha leva à fonte. Mensagens do mesmo dia aparecem juntas, com uma data e a quantidade de mensagens, e são abertas em conjunto.

Use **Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** restaura o resumo feito por ela.

A preparação para reuniões usa esse resumo, mas só as linhas do contexto daquela tarefa, Trabalho ou Pessoal. Ele fica na sua Machine; sua equipe não vê.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros na parte de cima mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no início, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** exibe as outras. Cada reunião mostra quem participou, com cada pessoa listada uma só vez. As reuniões com notas ou transcrição têm a indicação **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são privadas. O Graph da equipe mostra apenas o que as regras de compartilhamento permitem. Na página, **Equipe**, acima da linha do tempo, mostra o que colegas compartilharam, com a indicação de quem enviou cada item. **Meus** mostra apenas os seus itens.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que aceita respostas abre como o próprio chat, pela linha do tempo, pela Busca, pela Caixa de entrada ou por uma tarefa, com o campo de texto na parte de baixo. A resposta é enviada ao mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita respostas abre na conversa, com a mensagem aberta mais recente em primeiro lugar. **Responder**, **Responder a todos** e **Encaminhar** aparecem abaixo. A resposta vai para essa conversa, com os campos **Para** e **Assunto** preenchidos.

Uma conversa por e-mail mostra o assunto em destaque na parte de cima e cada mensagem em um cartão, com a mais recente no início da tela. Mensagens mais antigas ficam recolhidas em uma linha. Toque em uma para abri-la. As mensagens não lidas continuam abertas. Em conversas longas, a primeira e a última mensagem aparecem. Clique em **mais mensagens** para ver as outras. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou no espaço vazio no cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também pode encontrar essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle tocado fica destacado por um instante.

Na Caixa de entrada, em uma tela grande, as informações da conversa aparecem ao lado dela. No celular, abrem em uma tela própria. Role para baixo para ver as seções seguintes.

As informações da conversa mostram com quem você está conversando, o número ou endereço e o canal, além de **Perfil** e **Nova tarefa**. Abaixo, aparecem as tarefas da conversa (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Os itens com um perfil no Graph abrem a página correspondente. Volte para retornar à conversa e às informações que você abriu.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o próprio nome no início (um canal do Slack aparece como #nome). Grupos do WhatsApp e do Telegram mostram a própria foto quando disponível. As informações da conversa listam primeiro as pessoas que escreveram, começando pelas mais recentes, e depois os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter, para abrir a conversa da mesma forma. Em uma tela grande, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, uma mensagem no fim da conversa explica o motivo.

Em um [canal do Slack ou mensagem direta em grupo](slack.md#what-it-can-send), escreva no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Depois que você pressiona **Enviar**, a mensagem aparece no fim.

As mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Outros apps não mostram essas marcas.

Na Caixa de entrada lado a lado, a conversa de e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** permanece visível à direita e não aparece no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Se a fonte tiver um nome de exibição ou o Graph tiver um nome conhecido, ele aparece como nome.

Clique no nome ou na foto de quem enviou uma mensagem de chat, em um nome no cabeçalho de um e-mail ou em **Informações da conversa**, ou em uma @menção reconhecida por The Machine. Se houver um perfil, ele abre no Graph. Volte para continuar de onde parou.

Se não houver um perfil, o nome abre um menu com o endereço ou número, quando disponível. **Mensagem** abre uma conversa individual existente da mesma conta, mesmo que ela não apareça na lista atual da Caixa de entrada. **Nova tarefa** cria uma tarefa com o nome da pessoa. Pressione Enter ou Espaço sobre o nome para selecionar a primeira ação. Pressione Esc para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece na hora com a indicação Carregando… e **Tentar de novo** se não for possível acessá-la.

Um chat tem a aparência de um app de mensagens. Na parte de cima, aparecem a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes no fim. Role para cima para ver as mais antigas. Escreva no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para começar uma nova linha. No celular, Enter adiciona uma nova linha, e o teclado só aparece quando você toca no campo.

Os chats continuam na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando chegar uma nova, selecione **Novas mensagens** para ir ao fim.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar no canto superior esquerdo ou use o botão Voltar do celular para retornar à lista de onde você saiu.

Uma resposta por e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se você tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa ainda acima e sua foto ao lado. Os nomes aparecem em uma linha. Clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar, e inclui **Editar assunto** e **Abrir em janela separada**, que abre a resposta na janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o texto como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular ou depois de usar **Abrir em janela separada**, a seta para voltar leva à conversa e mantém o texto como rascunho no fim dela. Para descartá-lo, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe de papel: dentro do campo do WhatsApp ou na parte de cima de uma resposta por e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai da tela enquanto você digita. Os arquivos são enviados pelo WhatsApp e por e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo. No WhatsApp, é possível enviar um arquivo por mensagem, e o texto que você escrever vai abaixo dele. Um e-mail pode ter até cinco arquivos.

Pressione **Encaminhar** abaixo da conversa de e-mail para enviar uma mensagem a outra pessoa. Ela será enviada como um novo e-mail, fora da conversa, com o e-mail e os anexos abaixo do seu texto. Remova um anexo pelo ×.

Pressione o brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar enviar. O menu **⋮** no canto superior direito tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita resposta também tem **Informações da conversa** e **Abrir no** nesse menu.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um i circulado. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver lá. A mesma mensagem abre na Caixa de entrada. O botão Voltar do navegador leva de volta à página de onde você abriu a conversa.

Depois que você pressiona enviar, a conversa permanece aberta e sua mensagem aparece na hora, no fim. Escolha **Cancelar** ao lado de **Aguardando envio** para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para reenviar. Quando você abrir a conversa mais tarde, a resposta enviada continuará lá, mesmo que o próprio app ainda não tenha sincronizado.

Se você fechar a janela sem enviar, o texto ficará salvo para a próxima vez. Ele aparece na Atividade como qualquer mensagem que você envia. Se não for possível programar o **Enviar mais tarde** ou configurar um encaminhamento, ele fica em uma tarefa para você enviar de lá.

**Responder** aparece apenas quando The Machine pode enviar uma resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo definido no perfil. A escolha que você fizer (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, além de familiares ou amigos para você (como uma esposa ou um pai), são classificados como Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca vê os contatos pessoais.

## Adicionar alguém

Use **Nova pessoa** no início da página Pessoas ou **+** na barra superior do celular. Informe o nome e, se tiver, o e-mail e a organização. Se já houver alguém parecido no seu Graph, o formulário mostra essa pessoa primeiro para você abrir o perfil existente. **Adicionar** abre o novo perfil.

A pessoa que você adiciona permanece na lista mesmo sem mensagens. Quando ela enviar a primeira mensagem, as informações serão associadas.

## Editar alguém

**Editar**, no início do perfil, permite alterar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e e-mails, o que a pessoa representa para você e se ela é um contato de Trabalho ou Pessoal. O campo **Notas** serve para anotar algo que você queira lembrar. As notas permanecem após mesclar perfis. **Salvar** guarda as alterações. **Cancelar** mantém tudo como estava.

Suas edições são mantidas mesmo quando os dados da pessoa são consultados novamente e depois de usar **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor encontrado. Se apagar o nome, volta a aparecer o nome das mensagens da pessoa.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, uma foto encontrada para a pessoa ou **Remover foto**. Antes de salvar, recorte a imagem: arraste para movê-la dentro do círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom até a foto inteira caber. Fotos grandes do celular são reduzidas para você e ficam na posição correta. **Salvar** atualiza a foto em todos os lugares na hora. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, o perfil pergunta se elas são a mesma pessoa e, no início da página Pessoas, aparece a quantidade de possíveis duplicatas. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** junta os perfis e todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados. Sua resposta aparece no par por um instante e, depois, ele sai da lista. A lista desaparece quando não houver mais dúvidas.

Uma pessoa com um endereço que apenas se parece com outro que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerida como a mesma pessoa. Só você pode atribuir uma função a ela.

Um nome sozinho nunca basta para associar pessoas em domínios diferentes, já que qualquer pessoa pode usar o mesmo nome. Endereços em domínios diferentes só são sugeridos quando algo mais os associa, como as mesmas pessoas ou um projeto pequeno. Para um primeiro nome sozinho ("Sam" e "Sam Lee"), é preciso também ter a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Uma pessoa que usa seu nome, mas um endereço que não é seu, nunca é sugerida. Adicione seus outros endereços em Configurações, em [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome corresponde em domínios diferentes, como "Sam" e "Sam Lee", os perfis só são sugeridos se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando apenas o primeiro nome corresponde a uma reunião marcada por um chat, ou o endereço é de alguém que você já conhecia e só a pessoa no chat diz que ele é dela, The Machine pergunta a você. The Machine nunca abre um link para verificar.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente. Eles aparecem como uma dúvida.

**Mesclar todos** junta todos os pares da lista de uma só vez, exceto os que você marcou como **Não é a mesma**. Use **Desfazer** logo em seguida para separar todos novamente.

Para juntar duas pessoas por conta própria, abra um dos perfis, depois **⋯**, **Mesma pessoa que…** e escolha o outro. O perfil mesclado lista o motivo em **Mesclado de**, com a opção **Desfazer** para separá-los novamente.

## Excluir alguém permanentemente

No perfil da pessoa, abra o menu ⋯, escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas relacionadas a essa pessoa permanecem, mas o nome dela é removido. Ela não será adicionada de novo, nem por uma importação nem por uma tarefa de aniversário do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Novos rascunhos não são enviados para esse endereço se outro for conhecido. Se for o único endereço, a tela de envio mostra um aviso, mas você ainda pode enviar.

Um e-mail conta como devolvido quando o servidor informa que o endereço não existe ou após três falhas temporárias ao longo de uma semana. O aviso desaparece quando a pessoa escreve usando esse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço corporativo têm o cargo, a foto, o LinkedIn e a cidade consultados da mesma forma que os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome e o domínio da empresa. Para encontrar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na Web antes de uma primeira reunião](calendar.md#ready-for-your-meetings).

Essa configuração também desativa a leitura do site antes de uma primeira reunião e a pesquisa na Web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações, o perfil também mostra o texto Sobre, há quanto tempo a pessoa está na função atual e as duas funções anteriores. As preparações também usam essas informações, mas só mostram o texto Sobre quando a pessoa não tem uma biografia própria.

Suas conexões recebem informações que já foram consultadas: cargo, telefone e fuso horário do Slack; biografia e localização do X; título e foto do LinkedIn; cargos do Google Contacts e do Salesflare; e foto do contato do Salesflare, quando o serviço tem uma foto própria. Passe o cursor sobre a linha abaixo do nome para ver a fonte.

O Outlook adiciona as fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos de perfil do WhatsApp e do Telegram são obtidas pela sincronização do WhatsApp e pela conexão com os chats do Telegram: até 50 consultas por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Os grupos do WhatsApp compartilham esse limite diário. Ao salvar uma importação de aniversários do Facebook, a foto de perfil de quem ainda não tem uma é adicionada ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho acompanha o perfil compartilhado de uma pessoa. Fotos do Google Contacts, WhatsApp, Telegram ou Facebook, além das fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, inclusive os aliases, são sempre seus, nunca de alguém no seu Graph. Se você buscar por si ou adicionar alguém com um dos seus endereços, **Sobre você** será aberto. Uma importação também ignora sua própria linha.

Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem no perfil, em **Para você**, com apenas as palavras que indicam a função, como um cargo. Alguém dizer que é seu contador ou cliente não basta. Também é preciso haver informações do seu lado, como suas próprias mensagens ou reuniões com a pessoa. Você não precisa confirmar nada. Se estiver errado, use **Editar** no perfil ou **⋯** na linha correspondente em **Mudanças recentes**. The Machine aprende com suas edições.

## O que se sabe sobre alguém

Os fatos sobre uma pessoa aparecem no perfil, em **Conhecido sobre**. O Aprendizado mantém os fatos gerais. Use **Adicionar** para incluir outro fato com suas próprias palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre** a pessoa transforma o fato em uma informação geral novamente, em **Aprendizado**, na seção **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhidas logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu sobre ela: uma função, o local de trabalho, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a fonte. Toque na fonte para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para restaurar o estado anterior de um projeto. Três linhas aparecem de início. Use **Mostrar mais** para ver as outras.

Uma pessoa atualizada hoje pela sua Machine tem um pequeno ponto na lista Pessoas. No início da lista, **4 pessoas atualizadas hoje** mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa** no menu **⋯** de uma pessoa, organização ou projeto cria uma tarefa sobre ela.
