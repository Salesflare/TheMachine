---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: páginas, resumos e linhas do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 13c24539ed718f05
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails enviados em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) conta como parte da organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

Use **‹ Caixa de entrada** para voltar à conversa de onde você abriu a página. Caso contrário, **‹ Pessoas** leva à lista de Pessoas. O mesmo link aparece no computador e no celular.

No início da página aparecem a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem com a data. Passe o cursor sobre ela para ver a data exata. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, junto com a origem da informação (Contatos do Google, Google Agenda, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal, e sua Família ou Fleet, com **Ver no Fleet**.
- **Network** (em **Com você**): se nenhuma Machine for encontrada, **Convidar para a The Machine** permite criar um convite. No celular, o botão de convite fica abaixo do status.
- **Documentos**: os arquivos do Google Docs e Word de que a pessoa é proprietária ou que editou por último, começando pelos mais recentes. Veja [Documentos](docs.md#on-people-and-projects).
- **Também em**: outros lugares onde você conversa com essa pessoa. **Slack** abre o perfil dela no Slack ou a conversa mais recente entre vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço da pessoa em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou no chat, e a empresa ou o sobrenome corresponde.

Se a página mostrar **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte inferior da página.

## Resumo

Algumas frases curtas no alto da página de uma pessoa: o que foi decidido, solicitado, planejado ou prometido, com o nome de todos os envolvidos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada frase antes de mostrá-la. Em geral, isso acontece uma vez por dia. Se algo mudar, como um novo prazo ou um pedido retirado, o resumo é atualizado em algumas horas.

Frases vagas ficam de fora. Se não houver nada específico para dizer, não há resumo. Cada frase tem um link para a origem: mensagens do mesmo dia compartilham uma data que mostra a quantidade de mensagens e abre todas elas.

Use **Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

A preparação para reuniões usa esse resumo, mas apenas as frases relacionadas ao lado daquela tarefa, Trabalho ou Pessoal. O resumo fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros na parte superior mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no alto, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** exibe as demais. Cada reunião mostra quem participou, com cada pessoa listada uma vez. Reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são privadas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da linha do tempo, adiciona o que seus colegas compartilharam. Cada item indica quem o compartilhou. **Meus** mostra apenas o que é seu.

### Responder pela linha do tempo

Clique em uma mensagem para lê-la. Um chat que aceita respostas abre como o próprio chat, seja pela linha do tempo, pela Busca, pela Caixa de entrada ou por uma tarefa. O campo para escrever fica na parte inferior. A resposta é enviada ao mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita respostas abre como uma conversa, com a mensagem mais recente aberta e as opções **Responder**, **Responder a todos** e **Encaminhar** logo abaixo. A resposta vai na mesma conversa, com os campos **Para** e **Assunto** preenchidos.

O assunto do e-mail aparece em destaque na parte superior da conversa, e cada mensagem aparece em um cartão, com a mais recente no alto da tela. Mensagens mais antigas ficam recolhidas em uma linha. Toque em uma delas para abri-la. As mensagens não lidas ficam abertas. Em conversas longas, a primeira e a última mensagem são exibidas. Clique em **mais mensagens** para ver as outras. Toque em **para …**, abaixo do remetente, para ver os campos De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou no espaço vazio do cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também pode encontrar essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle que você pressiona fica realçado por um instante.

Na Caixa de entrada em uma tela larga, as informações da conversa aparecem ao lado dela. No celular, abrem em uma tela separada. Role para baixo para ver as seções seguintes.

As informações da conversa mostram com quem você está falando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo ficam as tarefas da conversa (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

As entradas com um perfil no Graph abrem a página correspondente. Voltar leva à conversa e a qualquer informação que você tenha aberto.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o próprio nome no alto (um canal do Slack aparece como #nome). Grupos do WhatsApp e Telegram mostram a própria foto quando disponível. As informações da conversa listam primeiro as pessoas que escreveram, começando pela mais recente, e depois os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter, para abrir a conversa da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, uma mensagem na parte inferior explica o motivo.

Em um [canal do Slack ou DM em grupo](slack.md#what-it-can-send), escreva no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Sua mensagem aparece no final depois que você pressiona **Enviar**.

As mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Os outros apps não mostram essas marcas.

Na Caixa de entrada com painéis lado a lado, a conversa de e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** fica visível à direita, então você não a verá no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto de quem enviou uma mensagem de chat, em um nome no cabeçalho de e-mail ou em **Informações da conversa**, ou em uma @menção que The Machine reconheça. Se houver um perfil, ele abre no Graph. Volte para continuar lendo de onde parou.

Se não houver perfil, o nome abre um menu que mostra o endereço ou número da pessoa, quando disponível. **Mensagem** abre uma conversa individual existente da mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** cria uma tarefa com o nome da pessoa. Pressionar Enter ou Espaço no nome seleciona a primeira ação. Pressione Escape para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e **Tentar de novo** caso não seja possível acessá-la.

Um chat tem a aparência de um app de mensagens. No alto aparecem a foto ou as iniciais da pessoa com o ícone do app, o nome dela e, abaixo, o app. A conversa ocupa a tela, com a mensagem mais recente no final. Role para cima para ver mensagens mais antigas. Escreva no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha, e o teclado só abre quando você toca no campo.

Os chats ficam na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando chegar uma nova, selecione **Novas mensagens** para ir ao final.

No celular, uma mensagem abre em uma tela separada. Toque na seta para voltar, no alto à esquerda, ou use o botão Voltar do celular para retornar à lista no ponto em que parou.

Uma resposta de e-mail se parece com a do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** quando tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × ao lado dele para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa ainda acima e sua foto ao lado. Os destinatários aparecem em uma linha. Clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar. Ele também tem as opções **Editar assunto** e **Abrir em janela separada**, que abre a resposta em uma janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular, ou depois de **Abrir em janela separada**, a seta para voltar leva à conversa e mantém o que você escreveu como rascunho no final. Para descartá-lo, escolha **Descartar rascunho** em ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou Intercom, ou no alto de uma resposta de e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai do caminho enquanto você escreve. Os arquivos podem ser enviados pelo WhatsApp, Intercom e e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo.

O WhatsApp aceita um arquivo por mensagem, e o texto que você escrever aparece abaixo dele. Um e-mail ou uma resposta do Intercom aceita até cinco arquivos e precisa incluir algum texto.

Pressione **Encaminhar** abaixo da conversa de e-mail para enviar a mensagem a outra pessoa. Ela será enviada como um novo e-mail, não dentro da conversa, com o e-mail e seus anexos abaixo do seu texto. Remova um anexo pelo × ao lado dele.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar enviar. O menu **⋮** no alto à direita tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita resposta também tem **Informações da conversa** e **Abrir no** nesse menu.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um ícone de i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** quando a conversa está lá. A opção abre a mesma mensagem. O botão Voltar do navegador leva à página de onde você abriu a conversa.

Se você abrir o perfil de alguém pela conversa, Voltar leva à mesma conversa e mantém o ponto em que você estava lendo.

Depois que você pressiona enviar, a conversa continua aberta e sua mensagem aparece imediatamente no canto inferior direito. Escolha **Cancelar**, ao lado de **Aguardando envio**, para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para tentar de novo. Uma resposta enviada continua na conversa quando você a abrir mais tarde, mesmo antes de o próprio app sincronizá-la.

Quando você abre a conversa por uma [tarefa](cards.md), a resposta enviada conta para essa tarefa. Um lembrete muda o status para **Aguardando outras pessoas**. Uma resposta que você devia pode concluir a tarefa se resolver o que precisava ser feito.

Se você fechar a janela sem enviar, seu texto fica salvo para a próxima vez. Ele aparece em Atividade como qualquer mensagem que você enviar. Se não for possível configurar **Enviar mais tarde** ou um encaminhamento, ele fica em uma tarefa para você enviar de lá.

**Responder** aparece apenas quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o tipo indicado na página delas. A opção que você escolher (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, assim como familiares ou amigos para você (uma esposa, um pai), são Pessoais, independentemente do endereço usado para escrever. Sua equipe nunca recebe contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa**, no alto da seção Pessoas, ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se já houver alguém parecido no Graph, essa pessoa aparece primeiro no formulário, para que você possa abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adicionar permanece na lista, mesmo que ainda não haja mensagens. A primeira mensagem associa a pessoa às conversas.

## Editar alguém

**Editar**, no alto da página da pessoa, permite alterar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e os e-mails, o que essa pessoa representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você guardar informações. As notas permanecem após mesclagens. **Salvar** guarda as alterações; **Cancelar** mantém tudo como estava.

No computador, se um nome longo não couber no cabeçalho de edição, ele termina com reticências. Passe o cursor sobre o nome ou veja o campo **Nome** para ler tudo.

Os campos de edição usam toda a largura do conteúdo da página. As linhas de telefone e e-mail deixam espaço para o botão de remoção.

Em **Contato**, o link do LinkedIn mostra o perfil público da pessoa, quando disponível. Caso contrário, aparece **Perfil do LinkedIn**. Ambos abrem o perfil salvo.

Suas edições são mantidas, inclusive quando os dados da pessoa são consultados novamente, e também após **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, o nome das mensagens da pessoa volta a aparecer.

Para mudar a foto, clique nela e escolha **Enviar uma imagem**, uma foto encontrada para a pessoa ou **Remover foto**. Antes de salvar, corte a imagem: arraste-a para posicioná-la no círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom até a foto inteira caber. Fotos grandes do celular são reduzidas automaticamente e giradas para a posição correta. **Salvar** atualiza a foto em todos os lugares de uma vez. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se elas são a mesma pessoa, e o alto da seção Pessoas mostra quantos possíveis duplicados existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** une tudo, incluindo mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados permanentemente. Sua resposta aparece no par por um instante, depois o par sai da lista. A lista desaparece quando não há mais nada para revisar.

Alguém com um endereço que apenas se parece com um endereço conhecido, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca basta para associar pessoas de domínios diferentes, pois qualquer pessoa pode digitá-lo. Dois endereços de domínios diferentes só são sugeridos quando há outra ligação, como pessoas em comum ou um projeto pequeno. Para nomes que compartilham apenas o primeiro nome ("Sam" e "Sam Lee"), é preciso haver mais informações: a mesma empresa, o mesmo telefone ou o mesmo perfil do LinkedIn.

Alguém que use seu nome em um endereço que não é seu nunca é sugerido. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando só o primeiro nome corresponde em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo telefone ou perfil do LinkedIn.

Quando só o primeiro nome corresponde em uma reunião marcada por um chat, ou quando o endereço pertence a alguém que você já conhecia e apenas a pessoa no chat diz que é dela, você será consultado. The Machine nunca abre um link para verificar.

Um endereço compartilhado, como info@ ou o endereço de uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal com apenas um nome em comum não são associados automaticamente. Eles são apresentados para você decidir.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. **Desfazer** logo depois separa todos novamente.

Para associar duas pessoas por conta própria, abra uma delas, selecione **⋯**, **Mesma pessoa que…** e escolha a outra. A página da pessoa mesclada mostra o motivo em **Associado a partir de**, com **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Em seguida, selecione **Excluir**. A pessoa e tudo o que sua Machine sabe sobre ela serão removidos: o perfil, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas relacionadas à pessoa permanecem, mas o nome é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail para alguém é devolvido, o endereço mostra **Devolvido** e a data. Outro endereço da pessoa aparece primeiro. Se outro endereço for conhecido, novos rascunhos nunca serão enviados para o endereço devolvido. Se esse for o único endereço, a tela de envio avisa você, mas ainda permite enviar.

Um e-mail conta como devolvido quando o servidor informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O aviso desaparece quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço de e-mail corporativo podem ter o cargo, a foto, o perfil do LinkedIn e a cidade consultados, como acontece com os [dados de organizações](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta de sites antes da primeira reunião e a pesquisa na web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando os dados da pessoa são encontrados, a página também mostra o texto Sobre, desde quando ela ocupa o cargo atual e os dois cargos anteriores. As preparações também usam essas informações, mas o texto Sobre só aparece quando a pessoa não tem uma biografia própria.

Suas conexões ficam mais completas com informações que já foram consultadas: cargo, telefone e fuso horário do Slack; biografia e localização do X; título e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e foto de um contato do Salesflare, se o próprio serviço tiver uma. Passe o cursor sobre a linha abaixo do nome para ver de onde veio a informação.

O Outlook adiciona fotos dos colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram vêm da sincronização do WhatsApp e da conexão dos seus chats do Telegram: até 50 consultas por dia em cada serviço, apenas para pessoas que já estão no Graph. Os grupos do WhatsApp compartilham esse limite diário. A importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tem foto quando você a salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho acompanha o perfil compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, sempre são seus, nunca de alguém no Graph. Se você pesquisar por si mesmo ou adicionar alguém com um dos seus endereços, a seção **Sobre você** será aberta. Uma importação também ignora sua própria linha.

A seção Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, com apenas as palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta. Também são necessárias informações do seu lado, como suas mensagens ou reuniões com essa pessoa. Nada fica aguardando sua confirmação. Se algo estiver errado, use **Editar** na página da pessoa ou **⋯** na linha correspondente em **Mudanças recentes**. A assistente aprende com as suas edições.

## O que ela sabe sobre alguém

Os fatos sobre uma pessoa ficam na página dela, em **Informações conhecidas**. Aprendizado guarda os fatos gerais. Use **Adicionar** para incluir outro fato com suas próprias palavras. Cada fato tem um menu:

- **Editar** altera o fato ali mesmo.
- **Não é sobre** a pessoa transforma o fato em uma informação geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui o fato de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhidas logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine mudou ou aprendeu sobre ela: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma linha estiver errada, use **⋯** para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para devolver um projeto ao lugar em que estava. São exibidas três linhas. **Mostrar mais** exibe as outras.

Uma pessoa atualizada hoje pela sua Machine aparece com um pequeno ponto na lista Pessoas, e **4 pessoas atualizadas hoje**, no alto da lista, mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
