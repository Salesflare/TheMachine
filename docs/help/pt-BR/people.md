---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: página, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 4cfd598a41c54a87
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, nome de uma loja) conta como pertencente à organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

Use **‹ Caixa de entrada** para voltar à conversa pela qual você abriu a página. Caso contrário, **‹ Pessoas** leva à lista de Pessoas. O mesmo link aparece no computador e no celular.

A página começa com a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias"; contatos mais antigos aparecem como uma data. Passe o cursor sobre a data para ver o dia exato. Abaixo disso:

- **Contato**: telefones e e-mails da pessoa. Toque em um para ligar ou escrever, ou **Copiar**. A **Aniversário** também aparece aqui, com a origem da informação (Google Contatos, Google Agenda, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Network** (em **Com você**): se nenhuma Machine for encontrada, **Convidar para a The Machine** permite criar um convite. No celular, o botão de convite fica abaixo do status.
- **Documentos**: os arquivos do Google Docs e do Word que a pessoa possui ou editou mais recentemente, do mais novo para o mais antigo. Veja [Documentos](docs.md#on-people-and-projects).
- **Também em**: outros lugares onde você conversa com a pessoa. **Slack** abre o perfil dela no Slack ou a conversa mais recente de vocês por lá.
- **Pessoas** e **Projetos** dos quais ela participa, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal da pessoa em cópia. Isso também pode acontecer quando alguém com quem você conversa agenda uma ligação pelo link que você enviou e a empresa ou o sobrenome corresponde.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte de baixo da página.

## Resumo

Algumas frases curtas no início da página de uma pessoa, sobre o que foi decidido, pedido, planejado ou prometido, com o nome de todos os envolvidos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada frase antes. Em geral, isso acontece uma vez por dia; quando algo muda, como um novo prazo ou um pedido retirado, pode acontecer em algumas horas.

Uma frase vaga fica de fora. Se não houver nada específico para dizer, não haverá resumo. Cada frase leva à sua origem: mensagens do mesmo dia aparecem agrupadas sob uma data, com a quantidade, e abrem juntas.

Use **Editar** para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

A preparação para reuniões usa esse resumo, apenas as frases relacionadas ao lado daquela tarefa (Trabalho ou Pessoal). Ele fica na sua Machine; sua equipe nunca o vê.

## Linha do tempo

Toda página de pessoa ou organização tem uma linha do tempo, da atividade mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens anteriores.

As próximas reuniões aparecem no topo, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** mostra as demais. A reunião indica quem participou, cada pessoa apenas uma vez. Quando há notas ou uma transcrição, aparece **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são particulares: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da linha do tempo, adiciona o que colegas compartilharam, indicando a origem de cada item; **Meus** mostra apenas o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que aceita respostas abre como o próprio chat, pela linha do tempo, pela Busca, pela Caixa de entrada ou por uma tarefa, com o campo de texto na parte de baixo. A resposta é enviada ao mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita respostas abre como uma conversa, com a mensagem mais recente aberta e as opções **Responder**, **Responder a todos** e **Encaminhar** abaixo dela. A resposta vai para a mesma conversa, com **Para** e **Assunto** preenchidos.

A conversa de e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no alto da tela. As mensagens mais antigas ficam recolhidas em uma linha: toque em uma para abri-la. As mensagens não lidas permanecem abertas. Em uma conversa longa, a primeira e a última mensagem aparecem; clique em **mais mensagens** para ver as demais. Toque em **para …** abaixo do remetente para ver De, Para, Cc e a data. Os anexos aparecem em cartões para abrir ou baixar.

Toque no nome, na foto ou em um espaço vazio no cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também encontra essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle pressionado fica brevemente destacado.

Na Caixa de entrada em uma tela larga, as informações da conversa aparecem ao lado dela. No celular, elas abrem em uma tela separada. Role para baixo para ver as seções seguintes.

As informações da conversa mostram com quem você está conversando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo aparecem as tarefas (**Mostrar concluídas** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Entradas com um perfil no Graph abrem a própria página. Voltar leva à conversa e a qualquer informação que você tenha aberto.

Um grupo, canal ou e-mail enviado a várias pessoas mostra o próprio nome no topo (um canal do Slack aparece como #name). Grupos do WhatsApp e Telegram mostram a própria foto quando disponível. As informações da conversa listam primeiro as pessoas que escreveram, começando pelas mais recentes, seguidas dos outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter nela, para abri-la da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, uma mensagem na parte de baixo explica o motivo.

Em um [canal do Slack ou DM em grupo](slack.md#what-it-can-send), digite no campo para publicar na conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. A mensagem aparece na parte de baixo depois que você pressiona **Enviar**.

As mensagens do WhatsApp mostram [marcas de seleção ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Outros apps não mostram essas marcas.

Na Caixa de entrada lado a lado, a conversa de e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** permanece visível à direita, então você não a verá no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome disponível vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto de quem enviou uma mensagem de chat, em um nome no cabeçalho de e-mail ou em **Informações da conversa**, ou em uma @menção que The Machine reconheça. Se houver um perfil, ele abre no Graph. Volte para continuar lendo de onde parou.

Se não houver perfil, o nome abre um menu com o endereço ou número da pessoa, quando disponível. **Mensagem** abre uma conversa individual existente da mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** cria uma tarefa com o nome da pessoa. Pressione Enter ou Espaço no nome para selecionar a primeira ação. Pressione Escape para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e a opção **Tentar de novo** se não for possível acessá-la.

Um chat se parece com um app de mensagens. No topo aparecem a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o app logo abaixo. A conversa ocupa a tela, com a mensagem mais recente na parte de baixo. Role para cima para ver mensagens anteriores. Digite no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para começar uma nova linha. No celular, Enter começa uma nova linha, e o teclado só aparece quando você toca no campo.

Os chats permanecem na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando uma nova chegar, selecione **Novas mensagens** para ir para o fim.

No celular, uma mensagem abre em uma tela própria. Toque na seta de voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista no ponto em que você parou.

Uma resposta de e-mail se parece com a do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever, com o cursor no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** quando tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os nomes aparecem em uma linha: clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar, e inclui **Editar assunto** e **Abrir em janela separada**, que abre a resposta sobre a janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o texto como rascunho; o ícone da lixeira o descarta, com a opção **Desfazer** disponível por alguns segundos.

No celular, ou depois de escolher **Abrir em janela separada**, a seta de voltar leva à conversa e mantém o texto como rascunho no final dela. Para descartá-lo, escolha **Descartar rascunho** em ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou no topo de uma resposta de e-mail. No celular, a câmera ao lado tira uma foto; em um chat, ela sai da tela enquanto você digita. É possível enviar arquivos pelo WhatsApp e por e-mail; os outros chats aceitam apenas texto. Cada arquivo aparece acima do campo, com um × para removê-lo. O WhatsApp aceita um arquivo por mensagem, e o texto que você digitar fica abaixo dele. Um e-mail aceita até cinco arquivos.

Pressione **Encaminhar** abaixo de uma conversa de e-mail para enviá-la a outra pessoa. Ela será enviada como um novo e-mail, não na conversa original, com o e-mail e os anexos abaixo do seu texto. Remova um anexo pelo ×.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar enviar. O menu **⋮** no canto superior direito tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita resposta também tem **Informações da conversa** e **Abrir no** nesse menu.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver lá. A mesma mensagem será aberta na Caixa de entrada. O botão Voltar do navegador leva à página de onde você abriu a conversa.

Se você abrir o perfil de alguém pela conversa, Voltar leva à mesma conversa e mantém sua posição de leitura.

Depois que você pressiona enviar, a conversa continua aberta e sua mensagem aparece imediatamente na parte de baixo. Escolha **Cancelar** ao lado de **Aguardando envio** para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparecerá **Não enviado**: pressione **Tentar novamente**. Uma resposta enviada permanece na conversa quando você a abre mais tarde, mesmo antes de o app sincronizá-la.

Se fechar a janela sem enviar, o texto fica salvo para a próxima vez. Ele aparece em Atividade como qualquer mensagem enviada. Se não for possível configurar **Enviar mais tarde** ou um encaminhamento, o envio fica aguardando em uma tarefa para você enviá-lo por lá.

**Responder** aparece apenas onde The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam pessoas conforme o tipo indicado na página delas. A opção escolhida por você (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, além de pessoas da sua família ou do seu círculo de amizades (como esposa ou pai), ficam em Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca vê os contatos pessoais.

## Adicionar alguém

Use **Nova pessoa**, no topo de Pessoas, ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se já houver alguém parecido no Graph, o formulário mostra essa pessoa primeiro para você abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adiciona permanece na lista mesmo sem mensagens. A primeira mensagem que ela enviar será associada ao perfil.

## Editar alguém

**Editar**, no topo da página, permite alterar nome, cargo, organização, localização, LinkedIn, telefones e e-mails, o que a pessoa representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você registrar o que quiser lembrar; as notas permanecem após mesclar perfis. **Salvar** mantém as alterações; **Cancelar** as descarta.

No computador, um nome longo no cabeçalho de edição termina em reticências se não couber. Passe o cursor sobre ele ou confira o campo **Nome** para ver o nome completo.

Os campos de edição usam toda a largura do conteúdo da página. As linhas de telefone e e-mail deixam espaço para o botão de remoção.

Em **Contato**, o link do LinkedIn mostra o nome de usuário público da pessoa, quando disponível. Caso contrário, aparece **Perfil do LinkedIn**. Os dois abrem o perfil salvo.

Suas alterações permanecem mesmo quando os dados da pessoa são consultados novamente, e também após **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, o nome das mensagens da pessoa será restaurado.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, uma foto encontrada para a pessoa ou **Remover foto**. Antes de salvar, ajuste o corte: arraste a imagem para posicioná-la no círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom até a imagem inteira caber. Fotos grandes do celular são reduzidas automaticamente e corrigidas para ficarem na posição certa. **Salvar** atualiza a foto em todos os lugares na hora. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas talvez sejam a mesma, a página pergunta se são a mesma pessoa, e o topo de Pessoas indica quantas possíveis duplicatas existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** une os perfis e reúne todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados permanentemente. Sua resposta aparece por um momento no par, que depois sai da lista. A lista desaparece quando não houver mais nada para perguntar.

Alguém com um endereço que apenas se parece com um que você conhece, como acme-corp.example e acmecorp.example, nunca será sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca basta para associar pessoas de domínios diferentes, pois qualquer pessoa pode digitar esse nome. Dois endereços de domínios diferentes só serão sugeridos quando houver outro vínculo, como as mesmas pessoas em comum ou um projeto pequeno. Para associar apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso haver mais informações: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que use seu nome em um endereço que não seja seu nunca será sugerido. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome for igual em domínios diferentes, como "Sam" e "Sam Lee", a associação só será sugerida se o número de telefone ou o perfil do LinkedIn também for igual.

Se o primeiro nome for igual e a pessoa tiver agendado uma reunião por um chat, ou se o endereço pertencer a alguém que você já conhecia e apenas a pessoa no chat disser que é dela, você será consultado. The Machine nunca abre um link para verificar.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e uma conversa pessoal que só têm um nome em comum não são associados automaticamente: aparecem como uma pergunta.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. Use **Desfazer** logo depois para separá-los novamente.

Para mesclar duas pessoas manualmente, abra uma delas e depois escolha **⋯**, **Mesma pessoa que…** e a outra pessoa. A página do perfil mesclado mostra o motivo em **Associada a partir de**, com **Desfazer** para separá-las novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o perfil, os endereços, os detalhes consultados, as mensagens que só vocês trocaram e as notas sobre ela.

As tarefas que envolvem essa pessoa permanecem, mas sem o nome dela. Ela não será adicionada novamente, nem por importação nem por uma tarefa de aniversário do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mails devolvidos

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Se outro endereço for conhecido, novos rascunhos nunca serão enviados para o endereço devolvido. Se esse for o único endereço, a tela de envio avisa você, mas ainda será possível enviar.

Um e-mail conta como devolvido quando o servidor de e-mail informa que o endereço não existe ou após três falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve novamente usando esse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço corporativo têm cargo, foto, perfil do LinkedIn e cidade consultados como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta usa apenas o nome da pessoa e o domínio da empresa. Para encontrar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na Web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta a sites antes da primeira reunião e a busca na Web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações, a página também mostra o texto de apresentação da pessoa, há quanto tempo ela ocupa o cargo atual e os dois cargos anteriores. A preparação também usa essas informações, mas só mostra o texto de apresentação quando a pessoa não tem uma biografia própria.

Suas conexões ganham mais informações com o que já foi consultado: cargo, telefone e fuso horário do Slack; biografia e localização do X; título profissional e foto do LinkedIn; cargos do Google Contatos e Salesflare; e a foto de um contato do Salesflare quando o próprio serviço a mantém. Passe o cursor sobre a linha abaixo do nome para ver a origem da informação.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos de perfil do WhatsApp e do Telegram vêm da sincronização do WhatsApp e da conexão com seus chats do Telegram: até 50 consultas por dia em cada serviço, apenas para pessoas que já estejam no seu Graph. Os grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto de perfil de alguém sem foto quando você a salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

Em um [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho acompanha o perfil compartilhado de uma pessoa. Fotos do Google Contatos, WhatsApp, Telegram ou Facebook, assim como fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, inclusive aliases, são sempre seus, nunca de alguém no seu Graph. Ao pesquisar por você mesmo ou adicionar uma pessoa usando um dos seus endereços, **Sobre você** será aberto, e a importação ignorará sua própria linha.

Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, junto apenas das palavras que indicam a função, como um cargo. Alguém dizer que é seu contador ou cliente não basta: também é preciso haver indícios do seu lado, como suas mensagens ou reuniões com essa pessoa. Você não precisa confirmar nada. Se algo estiver errado, use **Editar** na página da pessoa ou **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas alterações.

## O que a Machine sabe sobre alguém

As informações sobre a pessoa ficam na página dela, em **Informações conhecidas**; Aprendizado guarda as informações gerais. Use **Adicionar** para incluir outra informação com suas próprias palavras. Cada item tem um menu:

- **Editar** altera o item ali mesmo.
- **Não é sobre** essa pessoa transforma a informação em um fato geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, mostra o que sua Machine alterou ou aprendeu: uma função, onde alguém trabalha, como duas pessoas se relacionam, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Quando uma informação estiver errada, use **⋯** na linha para corrigi-la: **Editar**, **Remover**, **Não é sobre** essa pessoa ou **Desfazer** para devolver um projeto ao lugar anterior. São mostradas três linhas; **Mostrar mais** exibe as demais.

Uma pessoa que sua Machine atualizou hoje aparece com um pequeno ponto na lista de Pessoas, e **4 pessoas atualizadas hoje** aparece no topo da lista, com os nomes. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
