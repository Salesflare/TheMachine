---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: páginas, resumos e linhas do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: c11e0c4a3308126f
---
Todas as pessoas com quem você mantém contato, das mais próximas às menos próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Campos, tags e importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) é associada à organização, não a uma pessoa, mesmo depois que você escreve para ela.

Alguém aparece na lista assim que o nome é identificado. Um chat cujo remetente ainda não tem nome fica na **Caixa de entrada** e aparece em **Pessoas** quando o nome chega. O nome do próprio serviço (LinkedIn, Slack) nunca é usado como nome da pessoa.

## Página de alguém

O link no topo leva de volta ao lugar de onde você abriu a página: **Caixa de entrada**, **Tarefas** ou **Calendário**, ou **Pessoas**, se você veio da lista de Pessoas. O link funciona da mesma forma no computador e no celular.

A página começa com a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversa diária · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem como uma data; passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, com a indicação da origem (contatos do Google, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o tipo de contato, profissional ou pessoal, e sua Família ou Fleet, com **Ver no Fleet**.
- **Network** (em **Com você**): se nenhuma Machine for encontrada, **Convidar para a The Machine** permite criar um convite. No celular, o botão de convite fica abaixo do status.
- **Documentos**: os arquivos do Google Docs e do Word que a pessoa possui ou editou por último, dos mais recentes aos mais antigos. Veja [Documentos](docs.md#on-people-and-projects).
- **Também em**: os outros lugares onde vocês conversam. **Slack** abre o perfil da pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como concluído** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço dela em cópia. Isso também acontece quando alguém com quem você conversa marca uma chamada pelo link que você enviou e a empresa ou o sobrenome corresponde.

Se aparecer a mensagem **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se ela continuar aparecendo, abra **Ajuda** e depois **Relatar um bug**.

## Resumo

Algumas linhas curtas no topo da página de alguém: o que foi decidido, pedido, planejado ou prometido, com os nomes de todos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Normalmente, isso acontece uma vez por dia; se algo mudar, como um novo prazo ou um pedido retirado, o resumo é atualizado em algumas horas.

Linhas vagas são omitidas. Se não houver nada específico para dizer, não há resumo. Cada linha leva ao conteúdo de origem: mensagens do mesmo dia compartilham uma data e mostram a quantidade de mensagens. Toque na data para abri-las.

**Editar** o resumo para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o texto para ela.

Os preparativos para reuniões usam o resumo, mas apenas as linhas da categoria daquela tarefa (Trabalho ou Pessoal). O resumo fica na sua Machine e não é compartilhado com sua equipe.

## Linha do tempo

Toda página de pessoa e organização tem uma linha do tempo, da atividade mais recente à mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e movimentações de projetos. Os filtros no topo mostram uma origem por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** exibe as demais. Uma reunião mostra quem participou, cada pessoa uma única vez. Reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Na página, **Equipe**, acima da linha do tempo, adiciona o que as outras pessoas da equipe compartilharam. Cada item indica quem compartilhou. **Meus** mostra apenas o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que permite resposta abre como o próprio chat, pela linha do tempo, pela Busca, pela Caixa de entrada ou por uma tarefa, com o campo de texto na parte inferior. Uma resposta no chat vai para a mesma conversa no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que permite resposta abre na conversa, com a mensagem mais recente aberta. As opções **Responder**, **Responder a todos** e **Encaminhar** aparecem abaixo dela. A resposta vai para a mesma conversa, com os campos **Para** e **Assunto** preenchidos.

Uma conversa por e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no topo da tela. As mensagens mais antigas ficam recolhidas em uma linha: toque em uma para abri-la. As mensagens não lidas ficam abertas. Em conversas longas, a primeira e a última mensagem aparecem. Clique em **mais mensagens** para ver as outras. Toque em **para …**, abaixo de um remetente, para ver De, Para, Cc e a data. Anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou no espaço vazio no cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também pode encontrar essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle tocado fica destacado por um instante.

Na Caixa de entrada em uma tela larga, as informações da conversa abrem ao lado dela. No celular, abrem em uma tela própria. Role para baixo para ver as seções seguintes.

As informações da conversa mostram com quem você está conversando, o número ou endereço da pessoa, o canal, **Perfil** e **Nova tarefa**. Abaixo aparecem as tarefas relacionadas (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Os itens com um perfil no Graph abrem a página correspondente. Voltar leva à conversa e às informações que você abriu.

Um grupo, canal ou e-mail enviado a várias pessoas mostra o próprio nome no topo (um canal do Slack aparece como #nome). Grupos do WhatsApp e do Telegram mostram a própria foto, quando disponível. As informações da conversa listam primeiro as pessoas que escreveram, das mais recentes às mais antigas, e depois os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter, para abri-la da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre as conversas. Se não for possível responder, uma mensagem na parte inferior explica o motivo.

Em um [canal do Slack ou mensagem direta em grupo](slack.md#what-it-can-send), digite no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Sua mensagem aparece na parte inferior depois que você pressiona **Enviar**.

As mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Outros apps não mostram essas marcas.

Na Caixa de entrada com painéis lado a lado, a conversa por e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** permanece visível à direita e não aparece no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da origem ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto do remetente acima de uma mensagem de chat, em um nome no cabeçalho do e-mail ou em **Informações da conversa**, ou em uma menção com @ que The Machine reconheça. Se houver um perfil, ele abre no Graph. Volte para continuar lendo de onde parou.

Se não houver um perfil, o nome abre um menu com o endereço ou número da pessoa, quando disponível. **Mensagem** abre uma conversa individual existente na mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** inicia uma tarefa com o nome da pessoa. Pressionar Enter ou Espaço com o nome selecionado leva à primeira ação. Pressione Esc para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e **Tentar de novo** caso não seja possível acessá-la.

Um chat tem a aparência de um app de mensagens. No topo ficam a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o nome do app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte inferior. Role para cima para ver as mais antigas. Digite no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha e o teclado só abre quando você toca no campo.

Os chats ficam na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando uma nova chegar, selecione **Novas mensagens** para ir até o fim.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista no ponto em que parou.

Uma resposta por e-mail se parece com a do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Se você tiver mais de um endereço, escolha **De**. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, ficam abaixo do texto.

No computador, a resposta abre como um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os nomes aparecem em uma linha: clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar, e oferece **Editar assunto** e **Abrir em janela separada**, que abre a resposta na janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular, ou depois de **Abrir em janela separada**, a seta para voltar leva à conversa e mantém o que você escreveu como rascunho no fim dela. Para descartá-lo, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou do Intercom, ou no topo de uma resposta por e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai do caminho enquanto você digita. Os arquivos podem ser enviados pelo WhatsApp, Intercom e e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo.

O WhatsApp permite um arquivo por mensagem, e o texto que você escrever aparece abaixo dele. Um e-mail ou uma resposta do Intercom pode ter até cinco arquivos e precisa incluir algum texto.

Pressione **Encaminhar** abaixo de uma conversa por e-mail para enviá-la a outra pessoa. Ela será enviada como um novo e-mail, fora da conversa, com o e-mail original e seus anexos abaixo do texto. Remova um anexo pelo × correspondente.

Pressione o ícone de brilho (**Criar rascunho para mim**) para gerar um rascunho que você pode editar. Nada é enviado até você pressionar Enviar. O menu **⋮** no canto superior direito tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não permite resposta também tem **Informações da conversa** e **Abrir no** nesse menu.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada**, se a conversa estiver lá. Ele abre a mesma mensagem. O botão Voltar do navegador leva à página de onde a conversa foi aberta.

Se você abrir o perfil de alguém pela conversa, Voltar leva à mesma conversa e mantém sua posição de leitura.

O botão mostra **Enviando…** assim que você o pressiona. A conversa continua aberta e sua mensagem aparece na parte inferior. Escolha **Cancelar**, ao lado de **Aguardando envio**, para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para reenviar. A resposta enviada continua na conversa mesmo antes de o próprio app sincronizá-la.

Quando você abre a conversa por uma [tarefa](cards.md), a resposta enviada conta para essa tarefa. Um lembrete muda o status para **Aguardando outras pessoas**. Quando sua Machine precisa ler o que aconteceu com a resposta, a tarefa mostra que ela foi enviada e que está verificando o que falta.

Se você fechar a janela sem enviar, o texto fica salvo para a próxima vez. Se não for possível salvar uma resposta depois que você trocar de conversa, uma mensagem avisará que ela não foi enviada. Abra a conversa original para encontrar o rascunho.

Uma resposta enviada aparece em Atividade como qualquer mensagem que você envia. Se **Enviar mais tarde** ou um encaminhamento tiver sido salvo, mas não puder ser colocado na fila de envio, ele fica em uma tarefa para você enviar por lá.

**Responder** aparece apenas onde The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por outras pessoas da equipe não têm essa opção.

## Trabalho e pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o tipo indicado na página delas. A sua escolha (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, além de familiares ou amigos seus (uma esposa, um pai), são classificados como Pessoais, independentemente do endereço usado para escrever. Sua equipe nunca recebe contatos pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo de Pessoas ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se já houver alguém parecido no seu Graph, essa pessoa aparece primeiro no formulário para você abrir o perfil existente. **Adicionar** abre a nova página.

Alguém que você adicionar continuará na lista, mesmo sem mensagens. A primeira mensagem será associada à pessoa.

## Editar alguém

**Editar**, no topo da página, permite alterar o nome, o cargo, a organização, a localização, o perfil do LinkedIn, os telefones e e-mails, o tipo de relação que vocês têm e se o contato é profissional ou pessoal. O campo **Notas** serve para você guardar o que quiser lembrar. As notas são mantidas durante as mesclagens. **Salvar** guarda as alterações. **Cancelar** descarta as alterações.

No computador, se o nome for longo demais para o cabeçalho de edição, ele termina com reticências. Passe o cursor sobre ele ou confira o campo **Nome** para ver o nome completo.

Os campos de edição usam toda a largura do conteúdo da página. As linhas de telefone e e-mail deixam espaço para o botão de remoção.

Em **Contato**, o link do LinkedIn mostra o identificador público da pessoa, quando disponível. Caso contrário, aparece **Perfil do LinkedIn**. Os dois abrem o perfil salvo.

Suas alterações são mantidas, inclusive quando os dados da pessoa são consultados novamente e durante **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, o nome das mensagens volta a aparecer.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, uma foto encontrada para a pessoa ou **Remover foto**. Antes de salvar, corte a imagem: arraste para movê-la dentro do círculo e ajuste o zoom pelo controle deslizante, pela roda do mouse ou com dois dedos, diminuindo até a imagem inteira caber. Fotos grandes do celular são reduzidas automaticamente e ajustadas para ficarem na posição correta. **Salvar** atualiza a foto em todos os lugares de uma vez. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se são a mesma pessoa e, no topo de Pessoas, aparece a quantidade de possíveis duplicatas. **Revisar** abre a lista em **Mesma pessoa?**. **Mesclar** reúne os perfis e mantém todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados. Sua resposta aparece no par por um instante e, depois, ele sai da lista. A lista desaparece quando não houver mais nada para revisar.

Alguém com um endereço que apenas se parece com um endereço conhecido, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca basta para associar endereços de domínios diferentes, porque qualquer pessoa pode digitar um nome. Dois endereços de domínios diferentes só são sugeridos quando algo mais os conecta, como as mesmas pessoas ou um projeto pequeno. Para associar alguém apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso haver mais informações: a mesma empresa, o mesmo telefone ou o mesmo perfil do LinkedIn.

Alguém que usa seu nome em um endereço que não é seu nunca é sugerido como você. Adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando o único dado em comum é o primeiro nome em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo telefone ou perfil do LinkedIn.

Se apenas o primeiro nome corresponder a uma reunião criada a partir de um chat, ou se o endereço pertencer a alguém que você já conhecia e somente a pessoa no chat disser que o endereço é dela, você será consultado. The Machine nunca abre um link para confirmar.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente. Eles aparecem como uma pergunta para você.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. **Desfazer** logo em seguida separa todos novamente.

Para associar duas pessoas por conta própria, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e a outra pessoa. A página do perfil mesclado indica o motivo em **Associado de**, com **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Depois, escolha **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas que envolvem essa pessoa permanecem, mas o nome é removido. Ela não será adicionada novamente, nem por uma importação nem por uma tarefa de aniversários do Facebook com o nome ou o endereço dela. Não é possível desfazer essa ação.

## E-mails devolvidos

Quando um e-mail enviado a alguém é devolvido, o endereço aparece como **Devolvido**, com a data. Se a pessoa tiver outro endereço, ele aparece primeiro. Novos rascunhos não são enviados para o endereço devolvido quando outro endereço é conhecido. Se esse for o único endereço, uma mensagem de aviso aparecerá antes do envio, mas você ainda poderá enviar.

Um e-mail é considerado devolvido quando o servidor de e-mail informa que o endereço não existe ou após três falhas temporárias ao longo de uma semana. O status é removido quando a pessoa escreve novamente usando esse endereço ou quando um e-mail enviado para ele é entregue.

Se um filtro ocultar um relatório de entrega, o e-mail ainda será considerado devolvido. O relatório não aparece na Caixa de entrada e não cria uma tarefa nem envia uma notificação.

Se você tiver escrito para a mesma pessoa em dois endereços pela mesma caixa de e-mail e um deles for devolvido, um follow-up usará o endereço válido e a conversa correspondente.
Mesmo que Pessoas não associe esses endereços, [ao reenviar, pode aparecer qual endereço usar](follow-ups.md).

## Cargo e foto

Pessoas com um endereço da empresa têm cargo, foto, perfil do LinkedIn e cidade consultados da mesma forma que os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta usa apenas o nome e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o próprio endereço. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na Web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a busca na Web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações, a página da pessoa também mostra a descrição, há quanto tempo ela está no cargo atual e os dois cargos anteriores. Os preparativos para reuniões também usam essas informações. A descrição só é usada quando a pessoa não tem uma biografia própria.

Suas conexões podem incluir mais informações que já foram consultadas: cargo, telefone e fuso horário do Slack; biografia e localização do X; título e foto do LinkedIn; cargos dos contatos do Google; cargos do Salesflare; e a foto de um contato do Salesflare, quando o próprio Salesflare a mantém. Passe o cursor sobre a linha abaixo do nome para ver a origem das informações.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos de perfil do WhatsApp e do Telegram são adicionadas pela sincronização do WhatsApp e pela conexão com os chats do Telegram: até 50 consultas por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Os grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto de perfil de alguém que ainda não tem uma, quando você a salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma pequena cópia da foto profissional acompanha o perfil compartilhado da pessoa. Fotos dos contatos do Google, WhatsApp, Telegram ou Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, inclusive aliases, são sempre seus e nunca correspondem a alguém no seu Graph. Se você procurar por si ou adicionar alguém com um dos seus endereços, **Sobre você** será aberto. Uma importação ignora sua própria linha.

**Sobre você** lista seus endereços e indica a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que você representa para alguém

As relações que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, com apenas as palavras que indicam a relação, como um cargo. Alguém dizer que é seu contador ou cliente não basta: também são necessárias informações do seu lado, como mensagens suas ou reuniões com essa pessoa. Você não precisa confirmar nada. Se algo estiver errado, **Editar** na página da pessoa corrige a informação. Você também pode usar **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas alterações.

## O que ela sabe sobre alguém

As informações sobre a pessoa ficam na página dela, em **Informações conhecidas**. O Aprendizado guarda as informações gerais. **Adicionar** permite incluir mais uma informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre essa pessoa** transforma a informação em um fato geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhidas logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu: uma relação, onde alguém trabalha, como duas pessoas se relacionam, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se algo estiver errado, use **⋯** na linha para corrigir na hora: **Editar**, **Remover**, **Não é sobre essa pessoa** ou **Desfazer**, para devolver um projeto ao lugar anterior. Três linhas aparecem de início. **Mostrar mais** exibe as demais.

Uma pessoa cujas informações sua Machine atualizou hoje aparece com um ponto na lista de Pessoas, e o aviso **4 pessoas atualizadas hoje** no topo da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, inicia uma tarefa sobre ela. Em um projeto, **Cuidar disso** transforma o projeto inteiro em um objetivo para sua Machine trabalhar (veja [Objetivos](dashboard.md)).
