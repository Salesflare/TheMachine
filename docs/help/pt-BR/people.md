---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: perfil, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 8a3b40c9b8cc4b79
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros envios não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. Use Mostrar como pessoa para adicionar alguém à lista. Campos, tags e importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) é associada à organização, não a uma pessoa, mesmo depois que você escreve para ela.

## Perfil de alguém

Use **‹ Inbox** para voltar à conversa de onde você abriu o perfil. Caso contrário, **‹ Pessoas** leva à lista de pessoas. O mesmo link aparece no computador e no celular.

No início, aparecem a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todo dia · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem como uma data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. A data de **Aniversário** também aparece aqui, junto com a origem da informação (Google Contacts, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o tipo de contato que a pessoa é para você, Trabalho ou Pessoal, e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Network** (em **Com você**): se nenhuma Machine for encontrada, **Convidar para a The Machine** permite criar um convite. No celular, o botão de convite fica abaixo do status.
- **Documentos**: os arquivos do Google Docs e do Word que a pessoa possui ou editou por último, do mais recente para o mais antigo. Veja [Documentos](docs.md#on-people-and-projects).
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como no caso de um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou e o nome da empresa ou o sobrenome corresponde.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte inferior da página.

## Resumo

Algumas linhas curtas no início do perfil de alguém: o que foi decidido, pedido, planejado ou prometido, com o nome de todas as pessoas envolvidas. The Machine reescreve o resumo quando há novidades, apenas para as pessoas com quem você realmente mantém contato, e verifica cada linha antes de mostrar. Em geral, isso acontece uma vez por dia. Quando algo relacionado à pessoa muda, como um novo prazo ou um pedido retirado, o resumo é atualizado em algumas horas.

Linhas vagas são omitidas. Se não houver nada específico para dizer, o resumo não aparece. Cada linha leva à fonte: mensagens do mesmo dia compartilham uma data com a quantidade de mensagens e podem ser abertas juntas.

Use **Editar** para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

A preparação para reuniões usa esse resumo, mas só as linhas relacionadas ao contexto daquela tarefa (Trabalho ou Pessoal). O resumo fica na sua Machine. Sua equipe não tem acesso a ele.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma fonte de cada vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, da mais próxima para a mais distante. **Mostrar todos os próximos** exibe as demais. A reunião mostra quem participou, com cada pessoa listada uma vez. Reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são privadas. O Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da linha do tempo, adiciona o que os colegas compartilharam, com a indicação de quem compartilhou cada item. **Meus** mostra apenas o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat ao qual você pode responder abre como o próprio chat, seja pela linha do tempo, pela Busca, pela Caixa de entrada ou por uma tarefa. O campo para escrever fica na parte inferior. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail ao qual você pode responder abre na conversa, com a mensagem mais recente aberta e as opções **Responder**, **Responder a todos** e **Encaminhar** abaixo dela. A resposta vai para a conversa, com os campos **Para** e **Assunto** preenchidos.

A conversa de e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no início da tela. As mensagens antigas ficam recolhidas em uma linha. Toque em uma delas para abrir. As mensagens não lidas continuam abertas. Em conversas longas, a primeira e a última mensagem ficam visíveis. Clique em **mais mensagens** para ver as demais. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões para abrir ou baixar.

Toque no nome, na foto ou em um espaço vazio no cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também encontra essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle pressionado fica destacado por alguns instantes.

Na Caixa de entrada, em uma tela grande, as informações da conversa aparecem ao lado dela. No celular, abrem em uma tela separada. Role para baixo para ver as seções seguintes.

As informações da conversa mostram com quem você está conversando, o número ou endereço da pessoa, o canal, **Perfil** e **Nova tarefa**. Abaixo, aparecem as tarefas (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Os itens com um perfil no Graph abrem a própria página. Volte para retornar à conversa e às informações que você abriu.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o próprio nome no topo (um canal do Slack aparece como #nome). Grupos do WhatsApp e Telegram mostram a própria foto, se disponível. As informações da conversa listam primeiro, da mais recente para a mais antiga, as pessoas que escreveram. Depois, mostram os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abrir a conversa da mesma forma. Em uma tela grande, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, uma mensagem na parte inferior explica o motivo.

Em um [canal do Slack ou mensagem direta em grupo](slack.md#what-it-can-send), escreva no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. A mensagem aparece na parte inferior depois que você pressiona **Enviar**.

As mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Outros apps não mostram essas marcas.

Na Caixa de entrada lado a lado, a conversa de e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** permanece visível à direita e, por isso, não aparece no menu **⋮**. Se você abrir uma conversa em uma janela separada, **Informações da conversa** continua disponível no menu.

Se o único nome disponível vier da parte do endereço de e-mail antes de @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto do remetente acima de uma mensagem de chat, em um nome no cabeçalho do e-mail ou em **Informações da conversa**, ou em uma menção com @ que The Machine reconheça. Se houver um perfil, ele abre no Graph. Volte para continuar lendo de onde parou.

Se não houver um perfil, o nome abre um menu com o endereço ou número da pessoa, se disponível. **Mensagem** abre uma conversa individual existente na mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** cria uma tarefa com o nome da pessoa. Pressione Enter ou Espaço sobre o nome para selecionar a primeira ação. Pressione Escape para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece de imediato com Carregando… e a opção **Tentar de novo** se não for possível acessá-la.

Um chat tem a aparência de um app de mensagens. No topo, aparecem a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o nome do app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte inferior. Role para cima para ver as mais antigas. Escreva no campo na parte inferior. Pressione Enter ou o botão redondo de envio para mandar a mensagem, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha e o teclado só abre quando você toca no campo.

Os chats permanecem na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando uma nova chegar, selecione **Novas mensagens** para ir até o fim.

No celular, uma mensagem abre em uma tela separada. Toque na seta de voltar no canto superior esquerdo ou use o botão de voltar do celular para retornar à lista, no ponto em que parou.

A resposta a um e-mail funciona como no Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever, com o cursor no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se você tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os nomes aparecem em uma linha. Clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar. Ele também tem **Editar assunto** e **Abrir em janela separada**, que abre a resposta em toda a janela.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, e você tem alguns segundos para usar **Desfazer**.

No celular, ou depois de usar **Abrir em janela separada**, a seta de voltar retorna à conversa e salva o que você escreveu como rascunho no fim dela. Para descartá-lo, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou Intercom, ou no topo da resposta de e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela fica oculta enquanto você escreve. É possível enviar arquivos pelo WhatsApp, Intercom e e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo.

O WhatsApp aceita um arquivo por mensagem, e o texto que você escrever fica abaixo dele. Um e-mail ou uma resposta no Intercom aceita até cinco arquivos e exige algum texto.

Pressione **Encaminhar** abaixo da conversa de e-mail para enviar a outra pessoa. A mensagem vai como um novo e-mail, não na conversa, com o e-mail original e os anexos abaixo do seu texto. Remova um anexo pelo ×.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar enviar. O menu **⋮** no canto superior direito tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Se não for possível responder a uma mensagem, o menu também terá **Informações da conversa** e **Abrir no**.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver na sua Caixa de entrada. A mesma mensagem será aberta lá. O botão Voltar do navegador leva à página de onde você abriu a conversa.

Se você abrir o perfil de alguém pela conversa, Voltar retorna à mesma conversa e mantém sua posição de leitura.

Depois que você pressiona enviar, a conversa continua aberta e sua mensagem aparece imediatamente na parte inferior. Escolha **Cancelar** ao lado de **Aguardando envio** para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparecerá **Não enviado**. Pressione **Tentar novamente** para fazer outra tentativa. A resposta enviada continua na conversa quando você a abrir mais tarde, mesmo antes de o próprio app sincronizá-la.

Se você fechar a janela sem enviar, o texto fica salvo para a próxima vez. Ele aparece em Atividade como qualquer mensagem enviada. Se não for possível programar o **Enviar mais tarde** ou preparar um encaminhamento, o item fica em uma tarefa para você enviar por lá.

**Responder** aparece apenas quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo definido no perfil delas. A opção escolhida por você (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, e as pessoas que são sua família ou amigas (como esposa ou pai), são classificadas como Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca tem acesso aos contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo da página Pessoas ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se já houver alguém parecido no Graph, o formulário mostra essa pessoa primeiro para você abrir o perfil existente. **Adicionar** abre o novo perfil.

A pessoa que você adiciona permanece na lista mesmo que ainda não haja mensagens. A primeira mensagem será associada a ela.

## Editar alguém

**Editar**, no topo do perfil, permite alterar o nome, cargo, organização, localização, perfil do LinkedIn, telefones e e-mails, o tipo de relação com você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você registrar o que quiser lembrar. As notas são mantidas quando perfis são mesclados. **Salvar** aplica as alterações. **Cancelar** descarta as mudanças.

No computador, se o nome longo no cabeçalho de edição não couber, ele termina em reticências. Passe o cursor sobre ele ou confira o campo **Nome** para ver o nome completo.

Os campos de edição ocupam toda a largura do conteúdo da página. As linhas de telefone e e-mail deixam espaço para o botão de remoção.

Em **Contato**, o link do LinkedIn mostra o nome de usuário público, quando disponível. Caso contrário, aparece como **Perfil do LinkedIn**. Os dois links abrem o perfil salvo.

Suas alterações são mantidas mesmo quando os dados da pessoa são consultados novamente e também após **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor encontrado. Se apagar o nome, o nome usado nas mensagens da pessoa volta a aparecer.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, uma foto encontrada para a pessoa ou **Remover foto**. Antes de salvar, ajuste o enquadramento: arraste para mover a foto dentro do círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para diminuir até a foto inteira caber. Fotos grandes do celular são reduzidas e ajustadas automaticamente para ficarem na posição certa. **Salvar** atualiza a foto em todos os lugares de uma vez. Ela fica na sua Machine.

## Mesclar duas pessoas

Se duas pessoas talvez sejam a mesma, o perfil pergunta se são a mesma pessoa e, no topo da página Pessoas, aparece a quantidade de possíveis duplicatas. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** reúne tudo, incluindo mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados. Sua resposta aparece por um instante nos dois perfis, que depois saem da lista. A lista desaparece quando não há mais nada para analisar.

Alguém com um endereço que só parece igual a um que você conhece, como acme-corp.example e acmecorp.example, nunca será sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome, por si só, nunca é suficiente para associar duas pessoas de domínios diferentes, já que qualquer um pode digitar um nome. Dois endereços em domínios diferentes só são sugeridos quando há outra ligação entre eles, como as mesmas pessoas ou um projeto pequeno. Para associar alguém apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso que a empresa, o número de telefone ou o perfil do LinkedIn também seja o mesmo.

Alguém que use seu nome em um endereço que não é seu nunca será sugerido como a mesma pessoa. Adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando o único dado igual em domínios diferentes é o primeiro nome, como "Sam" e "Sam Lee", os perfis só são sugeridos se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Se apenas o primeiro nome corresponder ao de uma reunião marcada por um chat, ou se o endereço pertencer a alguém que você já conhecia e apenas a pessoa no chat disser que é dela, você será consultado. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal com apenas um nome em comum não são associados automaticamente. Eles aparecem como uma possível correspondência para você analisar.

**Mesclar todos** associa todos os pares da lista de uma só vez, exceto os que você marcou como **Não é a mesma**. Use **Desfazer** logo depois para separá-los novamente.

Para associar duas pessoas por conta própria, abra um dos perfis e escolha **⋯**, **Mesma pessoa que…** e o outro perfil. O perfil combinado lista os motivos em **Associado a partir de**, com a opção **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

No perfil, abra o menu ⋯ e escolha **Excluir permanentemente…** e depois **Excluir**. A pessoa e tudo que sua Machine sabe sobre ela serão removidos: o perfil, os endereços, os dados encontrados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas que envolvem a pessoa permanecem, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa passa a aparecer primeiro. Se outro endereço for conhecido, os novos rascunhos nunca serão enviados para o endereço devolvido. Se for o único endereço, a tela de envio avisa você, mas ainda será possível enviar.

Um e-mail é considerado devolvido quando o servidor informa que o endereço não existe ou após três falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve novamente usando esse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço de trabalho recebem um cargo, uma foto, o perfil do LinkedIn e a cidade, consultados como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta usa apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o próprio endereço. Desative a busca em **Configurações**, na seção Segurança, em **Buscar contatos de trabalho**.

Isso também desativa a [busca na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a busca na web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre a pessoa, o perfil também mostra o texto sobre ela, desde quando ocupa o cargo atual e os dois cargos anteriores. As preparações também usam essas informações, mas só mostram o texto sobre a pessoa quando ela não tem uma biografia própria.

As informações dos seus contatos são complementadas com o que eles já leram: cargo, telefone e fuso horário do Slack; biografia e localização do X; título profissional e foto do LinkedIn; cargos do Google Contacts e do Salesflare; e foto do contato do Salesflare, quando o próprio serviço a disponibiliza. Passe o cursor sobre a linha abaixo do nome para ver a origem.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são obtidas pela sincronização do WhatsApp e pela conexão dos chats do Telegram: até 50 consultas por dia em cada serviço, apenas para pessoas que já estão no Graph. Grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que não tem uma foto, quando você a salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho acompanha o perfil compartilhado da pessoa. Fotos do Google Contacts, WhatsApp, Telegram ou Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre associados a você, nunca a alguém no Graph. Se você pesquisar por si mesmo ou adicionar alguém com um dos seus endereços, **Sobre você** será aberto. Uma importação ignora sua própria linha.

A página Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seus próprios dados de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa é para você

As relações identificadas por sua Machine nas mensagens aparecem no perfil, em **Para você**, com apenas as palavras que indicam a relação, como um cargo. Não basta alguém dizer que é seu contador ou cliente. É preciso haver informações do seu lado também, como mensagens suas ou reuniões com essa pessoa. Você não precisa confirmar nada. Se uma informação estiver errada, use **Editar** no perfil ou **⋯** na linha correspondente em **Mudanças recentes**. A assistente aprende com suas alterações.

## O que a assistente sabe sobre alguém

As informações sobre essa pessoa aparecem no perfil, em **Informações conhecidas**. As informações gerais ficam em Aprendizado. Use **Adicionar** para incluir outra informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre** essa pessoa transforma a informação em algo geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** apaga a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhidas logo acima da linha do tempo de uma pessoa, organização ou projeto, mostram o que sua Machine alterou ou aprendeu sobre ela: uma relação, local de trabalho, relação entre duas pessoas, informação ou mudança de um projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** essa pessoa ou **Desfazer** para colocar um projeto de volta no lugar. Três linhas aparecem de início. **Mostrar mais** exibe as demais.

Uma pessoa cujo perfil sua Machine atualizou hoje aparece com um ponto na lista Pessoas, e **4 pessoas atualizadas hoje** no topo da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
