---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você tem contato: a página delas, o resumo e a linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1e0a27f5153e6248
---
Todas as pessoas com quem você tem contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails enviados em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada uma tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome da loja) conta como sendo da organização, não de uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

A página começa com a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma frase sobre como vocês se mantêm em contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias"; contatos mais antigos aparecem com a data. Passe o cursor sobre a data para ver o dia exato. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, com a fonte da informação (Google Contacts, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal, e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas de ambas as partes, com **Marcar como feito** e **Descartar**) e a **Linha do tempo** dela.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal da pessoa em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou e o nome da empresa ou o sobrenome dessa pessoa corresponde.

Se a página mostrar **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, toque em **Algo errado?** na parte de baixo da página.

## Resumo

Algumas frases curtas no topo da página de uma pessoa, com o que foi decidido, perguntado, planejado ou prometido e quem participou. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada frase antes. Em geral, isso acontece uma vez por dia. Se algo mudar em uma questão envolvendo essa pessoa, como um novo prazo ou a retirada de um pedido, o resumo é atualizado em poucas horas.

Uma frase vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada frase leva à fonte: mensagens do mesmo dia compartilham uma data e mostram a quantidade de mensagens. Toque na data para abri-las juntas.

Use **Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** restaura o texto de The Machine.

A preparação para reuniões usa esse resumo, mas apenas as frases relacionadas à área daquela tarefa, Trabalho ou Pessoal. O resumo fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

Cada página de pessoa e organização tem uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e movimentações de projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** exibe as demais. Uma reunião mostra quem participou, cada pessoa uma única vez. Reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Na página, **Equipe**, acima da linha do tempo, mostra o que colegas compartilharam, com o nome de quem compartilhou cada item. **Meus** mostra apenas os seus itens.

### Responder pela linha do tempo

Clique em uma mensagem para lê-la. Um chat que permite resposta abre como o próprio chat, seja pela linha do tempo, pela Busca, pela Caixa de entrada ou por uma tarefa. O campo para escrever fica na parte de baixo. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que permite resposta abre como uma conversa, com a mensagem mais recente aberta e as opções **Responder**, **Responder a todos** e **Encaminhar** abaixo. A resposta vai para essa conversa, com **Para** e **Assunto** preenchidos.

A conversa de e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no topo da tela. As mensagens mais antigas ficam recolhidas em uma linha. Toque em uma para abri-la. Mensagens não lidas permanecem abertas. Em conversas longas, a primeira e a última mensagem aparecem. Clique em **mais mensagens** para ver o restante. Toque em **para …**, abaixo de quem enviou, para ver De, Para, Cc e a data. Os anexos aparecem em cartões que você pode abrir ou baixar.

Toque no nome, na foto ou em uma área vazia do cabeçalho do chat ou e-mail para abrir **Informações da conversa**. Você também pode encontrar essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle que você pressiona fica destacado por um instante.

Na Caixa de entrada, em uma tela larga, as Informações da conversa abrem ao lado da conversa. No celular, abrem em uma tela própria. Role para baixo para ver as seções seguintes.

As Informações da conversa mostram com quem você está conversando, o número ou endereço da pessoa, o canal, o **Perfil** e **Nova tarefa**. Abaixo, aparecem as tarefas da conversa (**Mostrar concluídos** exibe as tarefas finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

Cada item abre a própria página. Voltar leva às Informações da conversa, no ponto em que você parou, e depois à conversa. O nome de quem enviou uma mensagem em uma conversa de e-mail também abre a página da pessoa. Pessoas que o Graph ainda não conhece aparecem sem link.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o próprio nome no topo. Um canal do Slack aparece como #nome. Grupos do WhatsApp e do Telegram mostram a própria foto, quando disponível. Nas Informações da conversa, as pessoas que escreveram aparecem primeiro, da mais recente para a mais antiga. Depois vêm os outros membros listados pelo serviço, em ordem alfabética. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abri-la da mesma forma. Em uma tela larga, a lista permanece à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se você não puder responder, uma mensagem na parte de baixo explica o motivo.

Em um [canal do Slack ou DM em grupo](slack.md#what-it-can-send), escreva no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Depois que você pressionar **Enviar**, a mensagem aparecerá na parte de baixo.

Se o único nome disponível vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e as **Informações da conversa** mostram o endereço completo. Um nome de exibição fornecido pela fonte ou um nome conhecido no Graph continua aparecendo como nome.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece na hora com Carregando… e a opção **Tentar de novo** caso não seja possível acessá-la.

Um chat tem a aparência de um app de mensagens. No topo, aparecem a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o nome do app logo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte de baixo. Role para cima para ver as mais antigas. Escreva no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar a mensagem, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha e o teclado só abre quando você toca no campo.

Os chats permanecem na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando uma nova chegar, selecione **Novas mensagens** para ir até o fim.

No celular, a mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista no ponto em que você parou.

Uma resposta de e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor já fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se você tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço da pessoa ou no × ao lado dele para removê-lo. Sua assinatura e o e-mail citado, ocultos atrás de **•••**, aparecem abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os nomes aparecem em uma linha. Clique nela para alterar Para, Cc e Cco.

O menu no início permite alternar entre Responder, Responder a todos e Encaminhar. Ele também tem as opções **Editar assunto** e **Abrir em janela separada**, que abre a resposta em uma janela que ocupa toda a tela.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, e você pode usar **Desfazer** por alguns segundos.

No celular, ou depois de escolher **Abrir em janela separada**, a seta para voltar leva à conversa e mantém o que você escreveu como rascunho no fim dela. Para descartar o rascunho, escolha **Descartar rascunho** em ⋮.

Para enviar um arquivo, pressione o clipe de papel: dentro do campo do WhatsApp ou no topo de uma resposta de e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai do caminho enquanto você escreve. Os arquivos podem ser enviados pelo WhatsApp e por e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo. O WhatsApp permite um arquivo por mensagem, e o texto que você escrever vai abaixo dele. Um e-mail permite até cinco arquivos.

Pressione **Encaminhar** abaixo da conversa de e-mail para enviá-la a outra pessoa. O e-mail é enviado como uma nova mensagem, fora da conversa, com o e-mail original e os anexos abaixo do seu texto. Remova um anexo tocando no × ao lado dele.

Pressione o brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar Enviar. O menu **⋮**, no canto superior direito, tem as opções **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não permite resposta também tem **Informações da conversa** e **Abrir no**.

Na Caixa de entrada e na janela de conversa, **Informações da conversa** aparece com um i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver na sua Caixa de entrada. A opção abre a mesma mensagem lá. O botão Voltar do navegador leva à página de onde você abriu a conversa.

Depois que você pressiona Enviar, a conversa permanece aberta e sua mensagem aparece na hora no canto inferior direito, com a indicação "Enviando…" até ser enviada. Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para enviar a mensagem de novo. Ela permanece na conversa quando você a abrir mais tarde, antes mesmo de o app sincronizá-la.

Se você fechar a janela sem enviar, seu texto será salvo para a próxima vez. Ele aparece em Atividade como qualquer mensagem que você enviar. Se não for possível configurar **Enviar mais tarde** ou o encaminhamento, uma tarefa será criada para você enviar a mensagem por lá.

**Responder** só aparece quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam pessoas de acordo com o tipo definido na página delas. A opção que você escolheu (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, além de familiares ou amigos seus, como esposa ou pai, aparecem como Pessoal, seja qual for o endereço de onde escrevem. Sua equipe nunca vê seus contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa**, no topo de Pessoas, ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se já houver alguém parecido no seu Graph, essa pessoa aparecerá primeiro no formulário, para que você possa abrir a página dela. **Adicionar** cria a nova página.

A pessoa que você adicionar continuará na lista, mesmo que ainda não haja mensagens. A primeira mensagem enviada para ela será associada à página.

## Editar alguém

**Editar**, no topo da página, permite alterar o nome, o cargo, a organização, a localização, o perfil do LinkedIn, os telefones e os e-mails da pessoa, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você registrar algo que queira lembrar. As notas permanecem mesmo depois de mesclar pessoas. **Salvar** aplica as alterações. **Cancelar** mantém tudo como estava.

Suas alterações são mantidas mesmo quando os dados da pessoa são consultados novamente, e também após **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para usar de novo o valor consultado. Se você apagar o nome, ele será substituído pelo nome usado nas mensagens da pessoa.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma foto encontrada para essa pessoa ou escolha **Remover foto**. Antes de salvar, ajuste o corte: arraste a imagem para movê-la dentro do círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ampliar ou reduzir até a foto inteira caber. Fotos grandes tiradas no celular são reduzidas automaticamente e ajustadas para ficarem na posição correta. **Salvar** atualiza a foto em todos os lugares na hora. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se elas são a mesma pessoa, e o topo de Pessoas mostra quantos possíveis duplicados existem. **Revisar** mostra os pares em **Mesma pessoa?**. **Mesclar** reúne as duas pessoas, incluindo mensagens, notas, funções e projetos. **Não é a mesma** mantém as pessoas separadas definitivamente. Sua resposta aparece no par por um instante, depois o par sai da lista. A lista desaparece quando não houver mais nada para confirmar.

Alguém com um endereço que apenas parece com um endereço conhecido, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca basta para associar pessoas de domínios diferentes, pois qualquer um pode usar o mesmo nome. Dois endereços em domínios diferentes só são sugeridos quando há outro vínculo, como as mesmas pessoas em comum ou um projeto pequeno. Para associar apenas pelo primeiro nome, como "Sam" e "Sam Lee", é preciso haver mais informações: a mesma empresa, o mesmo telefone ou o mesmo perfil do LinkedIn.

Alguém que usa seu nome em um endereço que não é seu nunca é sugerido como você. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando só o primeiro nome coincide em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Se apenas o primeiro nome coincidir com o de alguém de uma reunião marcada por um chat, ou se o endereço pertencer a alguém que você já conhecia e apenas a pessoa no chat disser que é dela, você terá que confirmar. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou o de uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um contato pessoal com apenas um nome em comum não são associados automaticamente. Eles aparecem como uma sugestão para você confirmar.

**Mesclar todos** reúne todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. **Desfazer** separa todos novamente se você usar essa opção logo em seguida.

Para associar duas pessoas por conta própria, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e a outra pessoa. A página da pessoa mesclada mostra o motivo em **Associada a partir de**, com a opção **Desfazer** para separá-las novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Em seguida, escolha **Excluir**. Isso remove a pessoa e tudo o que sua Machine sabe sobre ela: o cadastro, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas que envolvem essa pessoa permanecem, mas o nome é removido. Ela não será adicionada de novo, nem por uma importação nem por uma tarefa de aniversário do Facebook com o nome ou o endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Se houver outro endereço conhecido, novos rascunhos nunca serão enviados para o endereço devolvido. Se esse for o único endereço, a tela de envio avisa você, mas ainda é possível enviar.

Um e-mail é considerado devolvido quando o servidor de e-mail diz que o endereço não existe ou após três falhas temporárias ao longo de uma semana. O aviso desaparece quando a pessoa escreve novamente usando esse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço corporativo têm cargo, foto, perfil do LinkedIn e cidade consultados como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na Web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta ao site antes da primeira reunião e a busca na Web (veja [Prontos para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre alguém, a página também mostra a descrição da pessoa, desde quando ela ocupa o cargo atual e os dois cargos anteriores. A preparação para reuniões também usa essas informações. A descrição só é usada quando a pessoa não tem uma biografia própria.

Suas conexões ficam mais completas com as informações que os serviços já consultaram: cargo, telefone e fuso horário do Slack; biografia e localização do X; título profissional e foto do LinkedIn; cargos do Google Contacts e do Salesflare; e a foto de um contato do Salesflare, quando o próprio Salesflare a mantém. Passe o cursor sobre a linha abaixo do nome para ver de onde a informação veio.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram vêm da sincronização do WhatsApp e da conexão com seus chats do Telegram: são feitas até 50 consultas por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Grupos do WhatsApp compartilham esse limite diário. Ao salvar uma importação de aniversários do Facebook, a foto do perfil de alguém sem foto também é adicionada ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto de trabalho acompanha o registro compartilhado da pessoa. Fotos do Google Contacts, WhatsApp, Telegram ou Facebook, além das fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, inclusive aliases, são sempre seus, nunca de alguém no seu Graph. Se você pesquisar por si ou adicionar uma pessoa usando um dos seus endereços, **Sobre você** será aberto. Uma importação também ignora sua própria linha.

A página Sobre você lista seus endereços e a fonte de cada um. Altere-os em **Configurações**, na seção Conta. Para compartilhar seu contato com um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que a pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, junto apenas das palavras que indicam a função, como um cargo. A pessoa dizer que é sua contadora ou cliente não basta. Também é preciso haver informações do seu lado, como suas mensagens ou reuniões com ela. Nada fica esperando sua confirmação. Algo está errado? **Editar** na página da pessoa corrige a informação. Você também pode usar **⋯** na linha correspondente em **Mudanças recentes**. The Machine aprende com suas alterações.

## O que sabe sobre alguém

As informações sobre alguém aparecem na página da pessoa, em **O que sabe sobre**. O Aprendizado mantém as informações gerais. **Adicionar** permite incluir outra informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre** essa pessoa transforma a informação em um dado geral de novo, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhidas logo acima da linha do tempo de uma pessoa, organização ou projeto, mostram o que sua Machine alterou ou aprendeu sobre eles: uma função, o local de trabalho de alguém, a relação entre duas pessoas, um fato ou a movimentação de um projeto. Cada linha mostra a data e a fonte. Toque na fonte para ler a mensagem.

Se uma informação estiver errada, use **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para devolver um projeto ao lugar anterior. São exibidas três linhas. **Mostrar mais** exibe as demais.

Uma pessoa atualizada pela sua Machine hoje aparece com um ponto pequeno na lista de Pessoas. O topo da lista também mostra **4 pessoas atualizadas hoje** e os nomes delas. Veja [O Graph](graph.md).

## Tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
