---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: páginas, resumos e linhas do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1ee1b98bceea2f0b
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails enviados em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) é associada à organização, não a uma pessoa, mesmo depois que você escreve para ela.

## Página de uma pessoa

No início da página, aparecem a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora", "há 3 horas", "ontem" ou "há 3 dias". Para contatos mais antigos, aparece uma data. Passe o cursor sobre ela para ver a data exata. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, com a fonte da informação (Google Contacts, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que são da mesma pessoa, como um e-mail de trabalho com o endereço pessoal da pessoa em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou naquela conversa, e o sobrenome ou a empresa dessa pessoa correspondem.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte de baixo da página.

## Resumo

Algumas linhas curtas no início da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todos. The Machine reescreve o resumo quando há novidades, somente para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Geralmente, isso acontece uma vez por dia. Se algo mudar, como um novo prazo ou um pedido retirado, o resumo é atualizado em algumas horas.

Uma linha vaga fica de fora. Se não houver nada específico para dizer, não haverá resumo. Cada linha tem um link para a fonte: mensagens do mesmo dia aparecem juntas, com uma única data e a quantidade de mensagens, e podem ser abertas juntas.

**Editar** o resumo para deixá-lo do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

As preparações de reuniões usam esse resumo, mas apenas as linhas do contexto da tarefa correspondente, Trabalho ou Pessoal. O resumo fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma linha do tempo, da atividade mais recente à mais antiga: e-mails, reuniões e seus resumos do Zoom, conversas no Intercom (com **Abrir no Intercom**), chats no WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros na parte de cima mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no início, em **Em breve**, da mais próxima à mais distante. **Mostrar todos os próximos** mostra o restante. Uma reunião mostra quem participou, cada pessoa uma única vez. Se houver notas ou uma transcrição, aparece **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são particulares: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Na página, **Equipe**, acima da linha do tempo, adiciona o que seus colegas compartilharam, com a indicação de quem compartilhou cada item. **Meus** mostra apenas o que é seu.

### Responder pela linha do tempo

Clique em uma mensagem para lê-la. Um chat que você pode responder abre como o próprio chat, seja pela linha do tempo, pela Busca, pela Caixa de entrada ou por uma tarefa. O campo para digitar fica na parte de baixo. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que você pode responder abre como uma conversa, com a mensagem mais recente aberta. As opções **Responder**, **Responder a todos** e **Encaminhar** ficam abaixo dela. A resposta vai para a mesma conversa, com os campos **Para** e **Assunto** preenchidos.

Uma conversa por e-mail mostra o assunto em destaque na parte de cima e cada mensagem em um cartão, com a mais recente no início da tela. As mensagens mais antigas ficam recolhidas em uma linha. Toque em uma delas para abri-la. As mensagens não lidas ficam abertas. Conversas longas mostram as primeiras e as últimas mensagens. Clique em **mais mensagens** para ver as outras. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou no espaço vazio no cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também encontra essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle pressionado fica destacado por alguns instantes.

Na Caixa de entrada em uma tela grande, as Informações da conversa abrem ao lado da conversa. No celular, abrem em uma tela separada. Role para baixo para ver as seções seguintes.

As Informações da conversa mostram com quem é a conversa, o número ou endereço dessa pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo aparecem as tarefas da conversa (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Cada item abre sua própria página. Voltar leva às Informações da conversa, no ponto em que você estava, e depois à conversa. O nome do remetente em uma conversa por e-mail também abre a página da pessoa. Pessoas que o Graph ainda não conhece aparecem sem link.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o próprio nome no início (um canal do Slack aparece como #nome). Os grupos do WhatsApp e do Telegram mostram a própria foto, quando disponível. As Informações da conversa listam primeiro, da mais recente à mais antiga, as pessoas que escreveram e, em seguida, os outros membros listados pelo serviço, em ordem alfabética. A foto ou as iniciais de quem enviou aparecem em cada mensagem.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abrir a conversa da mesma forma. Em uma tela grande, a lista continua à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre as conversas. Uma conversa que não pode ser respondida daqui também abre para leitura, com uma explicação na parte de baixo. Por exemplo, uma publicação sua em um canal do Slack, já que as respostas daqui vão para uma pessoa.

Se o único nome vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e as **Informações da conversa** mostram o endereço completo. Um nome exibido pela fonte ou um nome conhecido no Graph continua aparecendo como nome.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece de imediato junto com Carregando… e **Tentar de novo** se não for possível acessá-la.

Um chat tem a aparência de um app de mensagens. Na parte de cima ficam a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o nome do app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte de baixo. Role para cima para ver mensagens antigas. Digite no campo na parte de baixo. Pressione Enter ou o botão redondo de enviar para enviar a mensagem, ou Shift+Enter para começar uma nova linha. No celular, Enter cria uma nova linha, e o teclado só aparece quando você toca no campo.

Os chats continuam na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando chegar uma nova, selecione **Novas mensagens** para ir ao final.

No celular, uma mensagem abre em uma tela separada. Toque na seta para voltar, no canto superior esquerdo, ou use o botão de voltar do celular para retornar à lista no ponto em que você estava.

Uma resposta por e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor já fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se você tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, ficam abaixo do seu texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa ainda acima e sua foto ao lado. Os nomes aparecem em uma linha. Clique nela para editar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar. Ele também inclui **Editar assunto** e **Abrir em janela separada**, que abre a resposta na janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular, ou depois de **Abrir em janela separada**, a seta para voltar retorna à conversa e mantém o que você escreveu como rascunho no final. Para descartá-lo, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe de papel: dentro do campo do WhatsApp ou na parte de cima de uma resposta por e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai do caminho enquanto você digita. Os arquivos podem ser enviados pelo WhatsApp e por e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima da caixa, com um × para removê-lo. O WhatsApp permite um arquivo por mensagem, e o texto que você digitar vai abaixo dele. Um e-mail aceita até cinco arquivos.

Pressione **Encaminhar** abaixo de uma conversa por e-mail para enviá-la a outra pessoa. Ela será enviada como um novo e-mail, não na conversa original, com o e-mail e os anexos abaixo do seu texto. Remova um anexo pelo ×.

Pressione o ícone de brilho (**Criar rascunho para mim**) para gerar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮** no canto superior direito tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que você não pode responder também tem **Informações da conversa** e **Abrir no**.

Depois que você pressiona enviar, a conversa continua aberta e sua mensagem aparece imediatamente na parte de baixo, com "Enviando…" até ser enviada. Se não for enviada, aparece **Não enviado**. Pressione **Tentar novamente** para enviá-la de novo. Quando você abrir a conversa mais tarde, a mensagem continuará lá, mesmo antes da sincronização do próprio app.

Se você fechar a janela sem enviar, seu texto fica salvo para a próxima vez. Ele aparece em Atividade como qualquer mensagem enviada. Se não for possível programar **Enviar mais tarde** ou configurar um encaminhamento, a mensagem fica em uma tarefa para você enviar por ali.

**Responder** só aparece quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o tipo definido na página delas. A opção que você escolher (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, além de familiares ou amigos seus (como esposa ou pai), são considerados Pessoais, independentemente do endereço usado para escrever. Sua equipe nunca vê seus contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa** no início de Pessoas ou **+** na barra superior do celular. Informe um nome e, se souber, um e-mail e uma organização. Se já houver alguém parecido no seu Graph, essa pessoa aparece primeiro no formulário para você abrir a página existente. **Adicionar** cria a página.

A pessoa que você adiciona continua na lista mesmo sem mensagens. A primeira mensagem será associada a ela.

## Editar alguém

**Editar**, no início da página, permite mudar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e e-mails, o que a pessoa representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você guardar informações. As notas são mantidas ao mesclar pessoas. **Salvar** aplica as mudanças. **Cancelar** mantém tudo como estava.

Suas edições são mantidas mesmo quando os dados da pessoa são consultados de novo, e também ao usar **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, será usado novamente o nome das mensagens da pessoa.

Para mudar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma imagem encontrada para a pessoa ou **Remover foto**. Antes de salvar, recorte a imagem: arraste para posicioná-la no círculo e ajuste o zoom pelo controle deslizante, pela roda do mouse ou com um gesto de pinça, até a imagem inteira caber. Fotos grandes do celular são reduzidas automaticamente e ficam na posição correta. **Salvar** atualiza a foto em todos os lugares na hora. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas talvez sejam a mesma, a página delas pergunta se são a mesma pessoa, e o início da lista de Pessoas mostra quantas possíveis duplicatas existem. **Revisar** abre as páginas em **Mesma pessoa?**. **Mesclar** une as duas, incluindo todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém as pessoas separadas. Sua escolha aparece no par por alguns instantes, depois ele sai da lista. A lista desaparece quando não há mais pares para revisar.

Alguém com um endereço que apenas se parece com o de uma pessoa conhecida, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome, por si só, nunca basta para associar pessoas de domínios diferentes, já que qualquer um pode usar o mesmo nome. Dois endereços de domínios diferentes só são sugeridos quando há outra ligação, como as mesmas pessoas em comum ou um projeto pequeno. Para associar apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso que a empresa, o telefone ou o perfil do LinkedIn também sejam os mesmos.

Alguém que usa seu nome em um endereço que não é seu nunca é sugerido. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome corresponde em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Se apenas o primeiro nome corresponder a uma reunião marcada por um chat, ou se o endereço pertencer a alguém que você já conhecia e somente a pessoa no chat disser que é dela, você será consultado. The Machine nunca abre um link para descobrir isso.

Um endereço compartilhado, como info@ ou o de uma lista de distribuição, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente. Eles aparecem como uma sugestão para você revisar.

**Mesclar todos** une todos os pares da lista de uma só vez, exceto os marcados como **Não é a mesma**. **Desfazer** logo depois separa todos de novo.

Para unir duas pessoas por conta própria, abra a página de uma delas, depois escolha **⋯**, **Mesma pessoa que…** e selecione a outra. A página de uma pessoa associada mostra o motivo em **Associada a partir de**, com a opção **Desfazer** para separá-las novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, pressione **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o cadastro, os endereços, os dados consultados, as mensagens trocadas somente entre vocês e as notas sobre ela.

As tarefas relacionadas à pessoa são mantidas, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço dessa pessoa vem primeiro. Se houver outro endereço conhecido, novos rascunhos nunca serão enviados para o endereço devolvido. Se esse for o único endereço, a tela de envio avisa você, mas ainda será possível enviar.

Um e-mail conta como devolvido quando o servidor de e-mail informa que o endereço não existe ou após três falhas temporárias ao longo de uma semana. O aviso desaparece quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço corporativo têm cargo, foto, perfil do LinkedIn e cidade consultados como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta usa apenas o nome e o domínio da empresa. Para encontrar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, em Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na Web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a busca na Web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre alguém, a página dessa pessoa também mostra o texto Sobre, desde quando ela ocupa o cargo atual e os dois cargos anteriores. As preparações também usam essas informações, mas só mostram o texto Sobre quando a pessoa não tem uma biografia própria.

Suas conexões ganham mais informações com o que já foi consultado: cargo, telefone e fuso horário do Slack; biografia e localização do X; título e foto do LinkedIn; cargos do Google Contacts e do Salesflare; e a foto de um contato do Salesflare, quando o próprio serviço a mantém. Passe o cursor sobre a linha abaixo do nome para ver de onde vieram as informações.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos de perfil do WhatsApp e do Telegram vêm da sincronização do WhatsApp e da conexão com seus chats do Telegram: são feitas até 50 consultas por dia em cada serviço, somente para pessoas que já estão no seu Graph. Os grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto de perfil de alguém sem foto quando você salva a pessoa ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho é incluída no registro compartilhado da pessoa. Fotos do Google Contacts, WhatsApp, Telegram ou Facebook, além de fotos que você mudou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, inclusive aliases, são sempre seus, nunca de alguém no seu Graph. Se você procurar por si mesmo ou adicionar uma pessoa com um dos seus endereços, **Sobre você** será aberto. Uma importação ignora sua própria linha.

Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seus dados de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, somente com as palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta. Também é preciso que haja indícios do seu lado, como mensagens suas ou reuniões com essa pessoa. Não é necessário esperar que você confirme. Algo está errado? **Editar** na página da pessoa corrige a informação. Você também pode usar **⋯** na linha correspondente em **Mudanças recentes**. The Machine aprende com suas edições.

## O que ela sabe sobre alguém

Os fatos sobre uma pessoa ficam na página dela, em **Informações conhecidas**. Aprendizado mantém os fatos gerais. **Adicionar** salva mais um fato com suas próprias palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre** a pessoa transforma o fato em uma informação geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine mudou ou aprendeu sobre eles: uma função, onde alguém trabalha, como duas pessoas se relacionam, um fato ou uma mudança no projeto. Cada linha mostra a data e a fonte. Toque na fonte para ler a mensagem.

Se algo estiver errado, use **⋯** na linha para corrigir ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para restaurar o estado anterior de um projeto. Três linhas aparecem de início. **Mostrar mais** exibe as outras.

Uma pessoa atualizada pela sua Machine hoje aparece com um ponto na lista de Pessoas, e **4 pessoas atualizadas hoje** no início da lista mostra os nomes. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
