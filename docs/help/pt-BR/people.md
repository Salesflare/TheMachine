---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: perfil, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 11427303b56ad46a
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, a partir das suas mensagens e reuniões. Newsletters, recibos e outros e-mails enviados em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada uma tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) conta como parte da organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Perfil de alguém

No início, aparecem a foto, o nome, o cargo, a organização e a cidade da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todo dia · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias". Contatos mais antigos aparecem com a data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, junto com a origem (Contatos do Google, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal da pessoa em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou no chat e o nome da empresa ou o sobrenome corresponde.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte inferior da página.

## Resumo

Algumas frases curtas no início do perfil: o que foi decidido, pedido, planejado ou prometido, com o nome de todas as pessoas envolvidas. The Machine reescreve o resumo quando há novidades, apenas para as pessoas com quem você realmente mantém contato, e verifica cada frase antes. Geralmente, isso acontece uma vez por dia. Quando algo relacionado a essa pessoa muda, como um novo prazo ou um pedido retirado, pode acontecer em poucas horas.

Uma frase vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada frase tem um link para a origem: mensagens do mesmo dia aparecem juntas com uma única data e a quantidade de mensagens. Clique para abrir.

Use **Editar** para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

A preparação para reuniões usa esse resumo, mas só as frases relacionadas à parte daquele to-do (Trabalho ou Pessoal). Ele fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

O perfil de cada pessoa e organização tem uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no início, em **Em breve**, da mais próxima para a mais distante. **Mostrar todos os próximos** mostra as demais. A reunião mostra quem participou, cada pessoa uma única vez. Se houver notas ou transcrição, aparece **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em um perfil, **Equipe**, acima da Linha do tempo, adiciona o que as pessoas da equipe compartilharam, com a indicação de quem enviou cada item. **Meus** mostra só o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que aceita respostas abre como o próprio chat, a partir da linha do tempo, da Busca, da Caixa de entrada ou de um to-do, com o campo de texto na parte inferior. A resposta é enviada para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita respostas abre como uma conversa, com a mensagem mais recente aberta e as opções **Responder**, **Responder a todos** e **Encaminhar** abaixo. A resposta é enviada na mesma conversa, com os campos **Para** e **Assunto** preenchidos.

A conversa de e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no início da tela. As mensagens mais antigas ficam recolhidas em uma linha. Toque em uma delas para abrir. As mensagens não lidas ficam abertas. Conversas longas mostram a primeira e a última mensagem. Clique em **mais mensagens** para ver as outras. Toque em **para …**, abaixo de quem enviou, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou em um espaço vazio no cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também encontra essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle pressionado fica destacado por um instante.

Na Caixa de entrada, em telas largas, as Informações da conversa aparecem ao lado da conversa. No celular, abrem em uma tela separada. Role para baixo para ver as seções seguintes.

As Informações da conversa mostram com quem você está conversando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Novo to-do**. Abaixo, aparecem os to-dos dela (**Mostrar concluídos** para ver os finalizados), fotos, arquivos, links, pessoas e organizações com seus domínios.

Cada item abre seu próprio perfil. Voltar leva às Informações da conversa, no ponto em que você parou, e depois à conversa. O nome de quem enviou uma mensagem em uma conversa de e-mail também abre o perfil dessa pessoa. Pessoas que o Graph ainda não conhece aparecem sem link.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o próprio nome no topo (um canal do Slack aparece como #nome). Grupos do WhatsApp e Telegram mostram a própria foto, se houver. As Informações da conversa listam primeiro, da mais recente para a mais antiga, as pessoas que escreveram. Depois, aparecem os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abrir a conversa da mesma forma. Em telas largas, a lista fica à esquerda e a conversa abre ao lado. As setas para cima e para baixo permitem alternar entre conversas. Se não for possível responder, uma mensagem na parte inferior explica o motivo.

Em um [canal ou grupo de mensagens diretas do Slack](slack.md#what-it-can-send), digite no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Sua mensagem aparece na parte inferior depois que você pressiona **Enviar**.

As mensagens do WhatsApp que você enviou mostram [marcas de confirmação de entrega e leitura](whatsapp.md#what-it-reads) ao lado do horário. Outros apps não mostram essas marcas.

Se o único nome vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e as **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido pelo Graph continua aparecendo como nome.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e **Tentar de novo** caso não seja possível acessá-la.

Um chat tem a aparência de um app de mensagens. No topo, aparecem a foto ou as iniciais da pessoa, o ícone do app, o nome e o app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte inferior. Role para cima para ver as mais antigas. Digite no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha, e o teclado só aparece quando você toca no campo.

Os chats ficam na mensagem mais recente enquanto as fotos carregam. Se uma mensagem chegar enquanto você estiver lendo mensagens antigas, selecione **Novas mensagens** para ir até o fim.

No celular, uma mensagem abre em uma tela separada. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista no ponto em que você parou.

Uma resposta de e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever, com o cursor no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × ao lado dele para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os destinatários aparecem em uma única linha. Clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar, e inclui **Editar assunto** e **Abrir em janela separada**, que abre a resposta em toda a janela.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular, ou depois de escolher **Abrir em janela separada**, a seta para voltar retorna à conversa e mantém o que você escreveu como rascunho no fim dela. Para descartar o rascunho, escolha **Descartar rascunho** em ⋮.

Para enviar um arquivo, pressione o clipe: dentro do campo do WhatsApp ou no topo de uma resposta de e-mail. No celular, toque na câmera ao lado para tirar uma foto. Em um chat, ela fica de lado enquanto você digita. Os arquivos são enviados pelo WhatsApp e por e-mail. Outros chats enviam apenas texto. Cada arquivo aparece acima do campo, com um × para removê-lo. O WhatsApp permite um arquivo por mensagem, e o texto que você digitar fica abaixo dele. Um e-mail aceita até cinco arquivos.

Pressione **Encaminhar** abaixo de uma conversa de e-mail para enviar a outra pessoa. O e-mail é enviado como uma nova mensagem, não na conversa, com o e-mail e os anexos abaixo do seu texto. Remova um anexo pelo × ao lado dele.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar Enviar. O menu **⋮** no canto superior direito inclui **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita respostas também tem as opções **Informações da conversa** e **Abrir no**.

Na Caixa de entrada e na janela de conversa, **Informações da conversa** aparece com um i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver na sua Caixa de entrada. A opção abre a mesma mensagem lá. O botão Voltar do navegador retorna à página de onde você abriu a conversa.

Depois que você pressiona enviar, a conversa continua aberta e sua mensagem aparece imediatamente no canto inferior direito, com "Enviando…" até ser enviada. Se não for enviada, aparece **Não enviado**. Pressione **Tentar novamente** para reenviá-la. A mensagem continua na conversa quando você a abrir mais tarde, antes mesmo de o próprio app sincronizá-la.

Se você fechar a janela sem enviar, seu texto fica salvo para a próxima vez. Ele aparece em Atividade como qualquer mensagem que você envia. Se não for possível configurar **Enviar mais tarde** ou um encaminhamento, o texto fica em um to-do para você enviar de lá.

**Responder** só aparece nos lugares em que The Machine pode enviar uma resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo indicado no perfil. A opção que você escolher (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, assim como familiares ou amigos para você (sua esposa, seu pai), são classificados como Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca recebe contatos pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo de Pessoas ou **+** na barra superior do celular. Informe o nome e, se tiver, o e-mail e a organização. Se já houver alguém parecido no seu Graph, essa pessoa aparecerá primeiro no formulário, para que você possa abrir o perfil existente. **Adicionar** abre o novo perfil.

A pessoa que você adiciona continua na lista, mesmo sem mensagens. A primeira mensagem é associada a ela.

## Editar alguém

**Editar**, no topo do perfil, permite alterar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e os e-mails da pessoa, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você anotar o que quiser lembrar. As notas continuam após a mesclagem. **Salvar** guarda as alterações. **Cancelar** mantém tudo como estava.

Suas alterações são mantidas mesmo quando os dados da pessoa são consultados novamente, e também após **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para usar novamente o valor consultado. Se apagar o nome, o nome das mensagens da pessoa volta a aparecer.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma foto encontrada para essa pessoa ou escolha **Remover foto**. Antes de salvar, recorte a imagem: arraste para movê-la no círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom até a imagem inteira caber. Fotos grandes do celular são reduzidas automaticamente e giradas para a posição correta. **Salvar** atualiza a nova foto em todos os lugares ao mesmo tempo. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, o perfil pergunta se elas são a mesma pessoa, e o topo de Pessoas mostra quantas possíveis duplicatas existem. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** une as pessoas e reúne todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados permanentemente. Sua resposta aparece no par por um instante, e depois ele sai da lista. A lista desaparece quando não há mais nada para confirmar.

Uma pessoa com um endereço que só parece com um endereço conhecido, como acme-corp.example e acmecorp.example, nunca é sugerida como a mesma pessoa. Só você pode atribuir uma função a ela.

Um nome, por si só, nunca basta para associar pessoas em domínios diferentes, porque qualquer pessoa pode digitar um nome. Dois endereços em domínios diferentes só são sugeridos quando algo mais os associa, como as mesmas pessoas ou um projeto pequeno. Um primeiro nome sozinho ("Sam" e "Sam Lee") exige mais informações: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Uma pessoa que usa seu nome em um endereço que não é seu nunca é sugerida para mesclagem. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome corresponde em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Se apenas o primeiro nome corresponder a alguém de uma reunião marcada pelo chat, ou se o endereço pertencer a alguém que você já conhecia e somente a pessoa no chat disser que é dela, The Machine pede sua confirmação. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente. Eles aparecem como uma pergunta.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto aqueles que você marcou como **Não é a mesma**. Selecione **Desfazer** logo depois para separar todos novamente.

Para associar duas pessoas por conta própria, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e a outra pessoa. O perfil de alguém que foi associado mostra o motivo em **Associado a partir de**, com a opção **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

No perfil, abra o menu ⋯ e escolha **Excluir permanentemente…**. Em seguida, escolha **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens trocadas somente entre vocês e as notas sobre ela.

Os to-dos que envolvem essa pessoa continuam, mas sem o nome dela. Ela não será adicionada novamente, nem por uma importação ou por um to-do de aniversários do Facebook com o nome ou o endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data. Outro endereço da pessoa aparece primeiro, se houver. Os novos rascunhos nunca são enviados para o endereço devolvido quando outro endereço é conhecido. Se esse for o único endereço, a tela de envio avisa, mas você ainda pode enviar.

Um e-mail conta como devolvido quando o servidor de e-mail informa que o endereço não existe ou depois de três falhas temporárias em uma semana. O aviso é removido quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço corporativo recebem um cargo, uma foto, o LinkedIn e a cidade, consultados da mesma forma que os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta a sites antes da primeira reunião e a pesquisa na web (veja [Pronto para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre alguém, o perfil também mostra a descrição da pessoa, há quanto tempo ela ocupa o cargo atual e os dois cargos anteriores. As preparações também usam esses dados, mas só mostram a descrição quando a pessoa não tem uma biografia própria.

Suas conexões ganham mais informações a partir dos dados que já leem: cargo, telefone e fuso horário do Slack; biografia e local do X; título e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare, quando o próprio serviço tem uma. Passe o cursor sobre a linha abaixo do nome para ver a origem.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos de pessoas no WhatsApp e Telegram vêm da sincronização do WhatsApp e da conexão dos seus chats do Telegram: até 50 consultas por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Grupos do WhatsApp compartilham esse limite diário. Ao importar aniversários do Facebook, a foto do perfil de alguém sem foto é adicionada quando você salva ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho acompanha o registro compartilhado de uma pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus endereços e números, inclusive aliases, são sempre seus, nunca de alguém no seu Graph. Se você buscar por si mesmo ou adicionar uma pessoa com um dos seus endereços, **Sobre você** será aberto. Uma importação ignora sua própria linha.

Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seus próprios dados de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem no perfil em **Para você**, com apenas as palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta: também são necessárias informações do seu lado, como suas próprias mensagens ou reuniões com essa pessoa. Nada fica aguardando sua confirmação. Algo está errado? **Editar** no perfil corrige a informação, assim como **⋯** na linha correspondente em **Mudanças recentes**. The Machine aprende com suas alterações.

## O que ela sabe sobre alguém

As informações sobre uma pessoa ficam no perfil, em **Sabido sobre**. Aprendizado mantém as informações gerais. **Adicionar** permite incluir mais uma informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** permite alterá-la na hora.
- **Não é sobre** essa pessoa transforma a informação novamente em algo geral, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu sobre eles: uma função, onde alguém trabalha, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Quando uma informação está errada, o menu **⋯** permite corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** essa pessoa ou **Desfazer** para restaurar a localização anterior de um projeto. Três linhas aparecem. **Mostrar mais** exibe as demais.

Uma pessoa atualizada hoje pela sua Machine aparece com um ponto pequeno na lista Pessoas, e **4 pessoas atualizadas hoje** no topo da lista mostra os nomes delas. Veja [O Graph](graph.md).

## Um to-do sobre alguém

**Novo to-do** no menu **⋯** de uma pessoa, organização ou projeto cria um to-do sobre ela.
