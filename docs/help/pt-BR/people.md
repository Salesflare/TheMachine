---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: páginas, resumos e linhas do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 0a1a726d1f6ddab6
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, com base nas suas mensagens e reuniões. Newsletters, recibos e outros e-mails em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. Selecione Mostrar como pessoa para incluir alguém. Campos, tags e importações funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) conta como parte da organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

A página começa com a foto, o nome, o cargo, a organização e o local da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias"; contatos mais antigos aparecem com a data. Passe o cursor sobre a data para ver a data exata. Abaixo:

- **Contato**: telefones e e-mails da pessoa. Toque em um para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, junto com a origem da informação (Google contacts, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e a **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa agenda uma chamada pelo link que você enviou e a empresa ou o sobrenome corresponde.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** no final da página.

## Resumo

Algumas linhas curtas no topo da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Em geral, uma vez por dia; em poucas horas quando algo relacionado a essa pessoa muda, como um novo prazo ou um pedido retirado.

Linhas vagas ficam de fora. Se não houver nada específico para dizer, não há resumo. Cada linha tem um link para a origem: mensagens do mesmo dia compartilham uma data com a contagem de mensagens e abrem juntas.

Use **Editar** para escrever do seu jeito. Quando houver novidades, The Machine mostra uma **Atualização sugerida** com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

Os preparativos para reuniões usam esse resumo, apenas as linhas relacionadas àquela tarefa, de Trabalho ou Pessoal. Ele fica na sua Machine; sua equipe nunca o vê.

## Linha do tempo

Todas as páginas de pessoas e organizações têm uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros na parte de cima mostram uma fonte de cada vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, da mais próxima para a mais distante. **Mostrar todos os próximos** mostra as demais. Uma reunião mostra quem participou, cada pessoa uma vez. Se houver notas ou uma transcrição, aparece **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são particulares: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Na página, **Equipe** acima da linha do tempo mostra o que os colegas compartilharam, com a indicação de quem enviou cada item; **Meus** mostra apenas o que é seu.

### Responder pela linha do tempo

Clique em uma mensagem para lê-la. Um chat que permite resposta abre como o próprio chat, pela linha do tempo, pela busca, pela caixa de entrada ou por uma tarefa, com o campo de texto na parte inferior. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que permite resposta abre na conversa, com a mensagem mais recente aberta e as opções **Responder**, **Responder a todos** e **Encaminhar** abaixo. A resposta vai para essa conversa, com os campos **Para** e **Assunto** preenchidos.

Em uma conversa por e-mail, o assunto aparece em destaque no topo e cada mensagem aparece em um cartão, com a mais recente no topo da tela. Mensagens mais antigas ficam recolhidas em uma linha. Toque em uma para abri-la. Mensagens não lidas ficam abertas. Em conversas longas, a primeira e a última mensagem aparecem; clique em **mais mensagens** para ver as demais. Toque em **para …** abaixo do remetente para ver De, Para, Cc e a data. Anexos aparecem como cartões que você pode abrir ou baixar.

Toque no topo de um chat ou e-mail, como no WhatsApp, para ver **Informações da conversa**: com quem você está conversando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo ficam as tarefas relacionadas (**Mostrar concluídos** para ver as finalizadas), as fotos, os arquivos e os links compartilhados nas mensagens, as pessoas e todas as organizações que o Graph associa a elas, com seus domínios.

Cada item abre sua própria página. Voltar leva de volta às Informações da conversa no ponto em que você parou e, depois, à conversa. O nome de alguém em uma conversa por e-mail também abre a página dessa pessoa. Pessoas que o Graph ainda não conhece aparecem sem link.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o grupo no topo, com o próprio nome (um canal do Slack aparece como #nome), e não o nome ou a foto de quem escreveu por último. Um grupo do Telegram mostra a própria foto. As informações listam primeiro, por nome, todas as pessoas que já escreveram no grupo, da mais recente para a mais antiga. Depois aparecem os demais membros do WhatsApp, Telegram ou Slack. Cada mensagem mostra a foto do remetente ou as iniciais.

Na caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abri-la do mesmo jeito. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Uma conversa que não permite resposta por aqui também abre para leitura, com uma linha na parte inferior explicando o motivo. Por exemplo, uma publicação sua em um canal do Slack, já que as respostas por aqui vão para uma pessoa só.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece imediatamente com Carregando… e **Tentar de novo** se ela não puder ser acessada.

Um chat tem a aparência de um aplicativo de mensagens. No topo ficam a foto ou as iniciais da pessoa com o ícone do aplicativo, o nome e o aplicativo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte inferior. Role para cima para ver as mensagens mais antigas. Digite no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter adiciona uma nova linha, e o teclado só abre quando você toca no campo.

Os chats permanecem na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens mais antigas quando chegar uma nova, selecione **Novas mensagens** para ir até o final.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista no ponto em que você parou.

Uma resposta por e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever, com o cursor no campo de texto. O ícone antes dos nomes alterna entre as três opções. Selecione **De** quando tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do seu texto.

No computador, a resposta abre como um cartão abaixo da última mensagem, com a conversa acima e sua foto ao lado. Os nomes aparecem em uma linha. Clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar. Ele também tem **Editar assunto** e **Abrir em janela separada**, que abre a resposta em toda a janela.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, e você pode usar **Desfazer** por alguns segundos.

No celular ou depois de **Abrir em janela separada**, a seta para voltar retorna à conversa e salva o que você escreveu como rascunho no final dela. Para descartá-lo, escolha **Descartar rascunho** em ⋮.

Para enviar um arquivo, pressione o clipe de papel: dentro do campo do WhatsApp ou no topo de uma resposta por e-mail. No celular, a câmera ao lado tira uma foto; em um chat, ela sai do caminho enquanto você digita. É possível enviar arquivos pelo WhatsApp e por e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo. O WhatsApp aceita um arquivo por mensagem, e o texto que você digitar vai abaixo dele. Um e-mail aceita até cinco arquivos.

Pressione **Encaminhar** abaixo de uma conversa por e-mail para enviá-la a outra pessoa. Ela será enviada como um novo e-mail, fora da conversa, com o e-mail e os anexos abaixo do seu texto. Remova um anexo pelo ×.

Pressione o brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar o botão de envio. O menu **⋮** no canto superior direito tem **Informações da conversa**, **Abrir no** aplicativo (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não permite resposta também tem **Informações da conversa** e **Abrir no**.

Se você fechar a janela sem enviar, seu texto fica salvo para a próxima vez. Ele aparece em Atividade como qualquer mensagem que você envia. Se não puder ser enviado, fica em uma tarefa para você enviar por lá.

**Responder** aparece apenas onde The Machine pode enviar uma resposta. Reuniões, notificações e mensagens compartilhadas pelos colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas pelo Tipo, que aparece na página de cada uma. A opção que você escolheu (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, assim como familiares e amigos seus (uma esposa, um pai), são contatos Pessoais, independentemente do endereço usado para escrever. Sua equipe nunca vê os contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo de Pessoas ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se alguém parecido já estiver no seu Graph, essa pessoa aparece primeiro no formulário, para que você possa abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adiciona continua na lista, mesmo sem mensagens. A primeira mensagem dela a associa ao perfil.

## Editar alguém

**Editar**, no topo da página da pessoa, permite alterar o nome, o cargo, a organização, o local, o LinkedIn, os telefones e e-mails, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para você registrar o que quiser lembrar. As notas continuam após uma mesclagem. **Salvar** guarda as alterações. **Cancelar** mantém tudo como estava.

Suas edições são mantidas mesmo quando os dados da pessoa são consultados novamente, e também depois de **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, o nome das mensagens da pessoa volta a aparecer.

Para alterar a foto, clique nela: escolha **Enviar uma imagem**, selecione uma das fotos encontradas para a pessoa ou **Remover foto**. Antes de salvar, recorte a imagem: arraste para movê-la dentro do círculo e use o controle deslizante, a roda do mouse ou um gesto de pinça para ajustar o zoom até a foto inteira caber. Fotos grandes do celular são reduzidas automaticamente e ajustadas na posição correta. **Salvar** atualiza a foto em todos os lugares de uma vez. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se elas são a mesma pessoa, e no topo de Pessoas aparece a quantidade de possíveis duplicatas. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** une os perfis e mantém todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados permanentemente. Sua resposta aparece no par por alguns instantes, depois ele sai da lista. A lista desaparece quando não há mais nada para confirmar.

Um endereço que só parece com um que você conhece, como acme-corp.example e acmecorp.example, nunca é oferecido como sendo da mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca basta para associar alguém em dois domínios, já que qualquer pessoa pode digitar o mesmo nome. Dois endereços em domínios diferentes só são oferecidos para mesclagem quando há outra ligação entre eles, como as mesmas pessoas ou um projeto pequeno. Para nomes que só compartilham o primeiro nome ("Sam" e "Sam Lee"), é preciso que a empresa, o número de telefone ou o perfil do LinkedIn também seja o mesmo.

Alguém que usa seu nome em um endereço que não é seu nunca é oferecido para mesclagem. Em vez disso, adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando dois nomes em domínios diferentes compartilham apenas o primeiro nome, como "Sam" e "Sam Lee", eles só são oferecidos para mesclagem se o número de telefone ou o perfil do LinkedIn também for o mesmo.

Se apenas o primeiro nome corresponder ao de alguém de uma reunião marcada por um chat, ou se o endereço pertencer a alguém que você já conhecia e só a pessoa no chat disser que é dela, você será perguntado. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente: eles aparecem como uma pergunta para você.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. Selecione **Desfazer** logo depois para separar todos novamente.

Para unir duas pessoas por conta própria, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e a outra pessoa. A página do perfil mesclado mostra o motivo em **Mesclado de**, com a opção **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…** e, em seguida, **Excluir**. Isso remove a pessoa e as informações que sua Machine tem sobre ela: o perfil, os endereços, os detalhes consultados, as mensagens trocadas somente entre vocês e as notas sobre ela.

As tarefas relacionadas continuam, sem o nome da pessoa. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou o endereço dela. Não é possível desfazer essa ação.

## E-mails devolvidos

Quando um e-mail enviado a alguém é devolvido, o endereço aparece como **Devolvido**, junto com a data, e outro endereço dessa pessoa vem primeiro. Novos rascunhos nunca são enviados para esse endereço quando há outro conhecido. Se for o único endereço, a tela de envio mostra um aviso, mas você ainda pode enviar.

Um e-mail conta como devolvido quando o servidor de e-mail informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço de e-mail corporativo têm cargo, foto, LinkedIn e cidade consultados, como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome e o domínio da empresa. Para buscar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, em Segurança: **Buscar contatos de trabalho**.

Isso também interrompe a [busca na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também impede a leitura de sites antes da primeira reunião e a busca na web (veja [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações, a página da pessoa também mostra a descrição, desde quando ela ocupa o cargo atual e os dois cargos anteriores. Os preparativos também consultam essas informações, mas só usam a descrição quando a pessoa não tem uma biografia própria.

Suas conexões ganham mais informações com o que já consultaram: cargo, telefone e fuso horário do Slack; biografia e local do X; título e foto do LinkedIn; cargos do Google contacts e do Salesflare; e foto de um contato do Salesflare, se ele tiver uma. Passe o cursor sobre a linha abaixo do nome para ver a origem.

Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são adicionadas por meio da sincronização do WhatsApp e da conexão com seus chats do Telegram: até 50 por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Nada é enviado a elas. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tem foto quando você a salva ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena de uma foto de trabalho acompanha o perfil compartilhado da pessoa. Fotos do Google contacts, WhatsApp, Telegram ou Facebook, assim como fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, são sempre seus, nunca de alguém no seu Graph. Se você pesquisar por si ou adicionar alguém usando um dos seus endereços, **Sobre você** será aberto. Uma importação também ignora sua própria linha.

A página Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, em Conta. Para enviar seus dados de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, apenas com as palavras que indicam a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta: é preciso haver algo do seu lado também, como suas próprias mensagens ou reuniões com essa pessoa. Você não precisa confirmar nada. Se estiver errado, use **Editar** na página para corrigir ou **⋯** na linha em **Mudanças recentes**. Ela aprende com suas edições.

## O que sabe sobre alguém

As informações sobre a pessoa ficam na página dela, em **Informações conhecidas**. A seção Aprendizado mantém as informações gerais. Use **Adicionar** para incluir uma informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre** a pessoa transforma a informação em um dado geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu sobre ela: uma função, onde alguém trabalha, a relação entre duas pessoas, uma informação ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se algo estiver errado, use **⋯** na linha para corrigir ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para devolver um projeto ao lugar anterior. São exibidas três linhas. **Mostrar mais** mostra as demais.

Uma pessoa atualizada pela sua Machine hoje aparece com um ponto pequeno na lista Pessoas, e **4 pessoas atualizadas hoje** no topo da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, inicia uma tarefa sobre ela.
