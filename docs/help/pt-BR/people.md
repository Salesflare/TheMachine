---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: perfil, resumo e linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: b48ad64e0788d95c
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, a partir das suas mensagens e reuniões. Newsletters, recibos e outros e-mails enviados em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, nome de uma loja) conta como pertencente à organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

Use **‹ Caixa de entrada** para voltar à conversa de onde você abriu a página. Caso contrário, **‹ Pessoas** leva à lista de pessoas. O mesmo link aparece no computador e no celular.

No início, aparecem a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam todos os dias · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias"; os contatos mais antigos aparecem como uma data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, com a indicação de onde veio (Google Contacts, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa é para você, se é um contato de Trabalho ou Pessoal, e sua Família ou Fleet, com **Ver no Fleet**.
- **Network** (em **Com você**): se nenhuma Machine for encontrada, **Convidar para a The Machine** permite criar um convite. No celular, o botão de convite fica abaixo do status.
- **Documentos**: os arquivos do Google Docs e do Word que a pessoa possui ou editou por último, dos mais recentes para os mais antigos. Veja [Documentos](docs.md#on-people-and-projects).
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- As **Pessoas** e os **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e sua **Linha do tempo**.

Os endereços e chats de alguém são associados automaticamente quando fica claro que são da mesma pessoa, como no caso de um e-mail de trabalho com o endereço da própria pessoa em cópia. Isso também acontece quando alguém com quem você conversa marca uma ligação pelo link que você enviou, e o sobrenome ou a empresa correspondem.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, toque em **Algo errado?** na parte de baixo da página.

## Resumo

Algumas linhas curtas no início da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todos os envolvidos. The Machine atualiza o resumo quando há novidades, somente para pessoas com quem você realmente mantém contato, e confere cada linha antes. Em geral, uma vez por dia; em algumas horas quando algo relacionado à pessoa muda, como um novo prazo ou um pedido retirado.

Uma linha vaga fica de fora. Se não houver nada específico para dizer, não há resumo. Cada linha leva à origem: mensagens do mesmo dia aparecem agrupadas com uma única data e a quantidade de mensagens, e abrem juntas.

**Editar** permite escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

A preparação para reuniões usa esse resumo, apenas as linhas do lado daquela tarefa (Trabalho ou Pessoal). Ele fica na sua Machine; sua equipe nunca o vê.

## Linha do tempo

Toda página de pessoa e organização tem uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no alto mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões ficam no alto, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** mostra o restante. Uma reunião mostra quem participou, cada pessoa uma única vez. As reuniões com notas ou transcrição têm **Notas** ou **Transcrição**; clique para ler.

Suas linhas do tempo são privadas: o Graph da equipe só mostra o que suas regras de compartilhamento permitem. Em uma página, **Equipe**, acima da Linha do tempo, mostra o que colegas compartilharam, com a indicação de quem compartilhou cada item. **Meus** mostra apenas os seus itens.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que aceita respostas abre como o próprio chat, pela linha do tempo, pela Busca, pela Caixa de entrada ou por uma tarefa, com o campo de texto na parte de baixo. A resposta vai para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que aceita respostas abre na conversa, com a mensagem mais recente aberta e as opções **Responder**, **Responder a todos** e **Encaminhar** abaixo. A resposta vai para a mesma conversa, com os campos **Para** e **Assunto** preenchidos.

A conversa de e-mail mostra o assunto em destaque na parte de cima e cada mensagem em um cartão, com a mais recente no alto da tela. As mensagens mais antigas ficam recolhidas em uma linha: toque em uma para abri-la. As mensagens não lidas ficam abertas. Em conversas longas, a primeira e a última mensagem aparecem; clique em **mais mensagens** para ver o restante. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem como cartões que você pode abrir ou baixar.

Toque no nome, na foto ou no espaço vazio do cabeçalho de um chat ou e-mail para abrir **Informações da conversa**. Você também pode encontrar essa opção em **Mais opções** (⋮). Em telas sensíveis ao toque, apenas o controle pressionado fica destacado por um instante.

Na Caixa de entrada em uma tela larga, as Informações da conversa abrem ao lado da conversa. No celular, abrem em uma tela separada. Role para baixo para ver as seções seguintes.

As Informações da conversa mostram com quem você está falando, o número ou endereço e o canal, além de **Perfil** e **Nova tarefa**. Abaixo, aparecem as tarefas (**Mostrar concluídos** para ver as finalizadas), fotos, arquivos, links, pessoas e organizações com seus domínios.

As entradas com um perfil no Graph abrem a página correspondente. Voltar leva à conversa e a qualquer informação que você tenha aberto.

Um grupo, canal ou e-mail para várias pessoas mostra o próprio nome no alto (um canal do Slack aparece como #nome). Grupos do WhatsApp e Telegram mostram a própria foto, se disponível. As Informações da conversa listam primeiro as pessoas que escreveram, das mais recentes para as mais antigas, e depois os outros membros que o serviço lista, por nome. Cada mensagem mostra a foto ou as iniciais de quem a enviou.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abrir a conversa da mesma forma. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para alternar entre conversas. Se não for possível responder, uma mensagem na parte de baixo explica o motivo.

Em um [canal ou DM em grupo do Slack](slack.md#what-it-can-send), escreva no campo para enviar uma mensagem à conversa ou escolha **Responder na conversa** em uma mensagem. Feche a resposta na conversa com **×** para voltar ao canal. Sua mensagem aparece na parte de baixo depois que você pressiona **Enviar**.

As mensagens do WhatsApp mostram [marcas de verificação ao lado do horário](whatsapp.md#what-it-reads) quando o status é conhecido. Outros aplicativos não mostram essas marcas.

Na Caixa de entrada lado a lado, a conversa de e-mail e a resposta ficam centralizadas no painel da conversa. Quando há espaço para três colunas, **Informações da conversa** permanece visível à direita e, por isso, não aparece no menu **⋮**. Uma conversa aberta em uma janela própria ainda tem **Informações da conversa** no menu.

Se o único nome vier da parte do endereço de e-mail antes do @, a Caixa de entrada, o cabeçalho da conversa e **Informações da conversa** mostram o endereço completo. Um nome de exibição da fonte ou um nome conhecido no Graph continua aparecendo como nome.

Clique no nome ou na foto do remetente acima de uma mensagem de chat, em um nome no cabeçalho do e-mail ou em **Informações da conversa**, ou em uma @menção reconhecida por The Machine. Se houver um perfil, ele abre no Graph. Volte para continuar lendo de onde parou.

Se não houver perfil, o nome abre um menu com o endereço ou número, quando disponível. **Mensagem** abre uma conversa individual existente da mesma conta, mesmo que ela não esteja na lista atual da Caixa de entrada. **Nova tarefa** cria uma tarefa com o nome da pessoa. Pressione Enter ou Espaço sobre o nome para selecionar a primeira ação. Pressione Escape para fechar o menu.

Se sua Machine estiver lenta ou reiniciando, o nome da conversa aparece na hora com Carregando… e **Tentar de novo** se não for possível acessá-la.

Um chat tem a aparência de um aplicativo de mensagens. No alto ficam a foto ou as iniciais da pessoa com o ícone do aplicativo, o nome dela e o nome do aplicativo abaixo. A conversa ocupa a tela, com as mensagens mais recentes na parte de baixo. Role para cima para ver as anteriores. Escreva no campo na parte de baixo. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para começar uma nova linha. No celular, Enter cria uma nova linha, e o teclado só abre quando você toca no campo.

Os chats ficam na mensagem mais recente enquanto as fotos carregam. Se você estiver lendo mensagens antigas quando chegar uma nova, selecione **Novas mensagens** para ir até o fim.

No celular, uma mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista, no ponto em que você parou.

Uma resposta de e-mail tem a aparência do Gmail. Pressione **Responder**, **Responder a todos** ou **Encaminhar** para escrever, com o cursor no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do seu texto.

No computador, a resposta abre como um cartão abaixo da última mensagem, com a conversa ainda acima e sua foto ao lado. Os nomes aparecem em uma única linha: clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar, e inclui **Editar assunto** e **Abrir em janela separada**, que abre a resposta ocupando toda a janela.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e salva o que você escreveu como rascunho; o ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular, ou depois de **Abrir em janela separada**, a seta para voltar leva à conversa e mantém o que você escreveu como rascunho no final dela. Para descartar, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, pressione o clipe de papel: dentro do campo do WhatsApp ou do Intercom, ou no alto de uma resposta de e-mail. No celular, a câmera ao lado tira uma foto; em um chat, ela dá espaço para você escrever. É possível enviar arquivos pelo WhatsApp, Intercom e e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo.

O WhatsApp aceita um arquivo por mensagem, e o texto que você escrever aparece abaixo dele. Um e-mail ou uma resposta no Intercom aceita até cinco arquivos e precisa ter algum texto.

Pressione **Encaminhar** abaixo da conversa de e-mail para enviar a mensagem a outra pessoa. Ela será enviada como um novo e-mail, fora da conversa, com o e-mail e seus anexos abaixo do seu texto. Remova um anexo pelo ×.

Pressione o ícone de brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você pressionar enviar. O menu **⋮** no alto à direita contém **Informações da conversa**, **Abrir no** aplicativo (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Uma mensagem que não aceita resposta também tem **Informações da conversa** e **Abrir no** nesse menu.

Na Caixa de entrada e em uma janela de conversa, **Informações da conversa** aparece com um i dentro de um círculo. Fora da Caixa de entrada, o menu **⋮** também oferece **Abrir na Caixa de entrada** se a conversa estiver lá. A mesma mensagem será aberta. O botão Voltar do navegador leva à página de onde você abriu a conversa.

Se você abrir o perfil de alguém pela conversa, Voltar leva à mesma conversa e mantém sua posição de leitura.

O botão mostra **Enviando…** assim que você o pressiona. A conversa continua aberta, e sua mensagem aparece na parte de baixo. Escolha **Cancelar** ao lado de **Aguardando envio** para [interromper o envio](inbox.md#open-and-reply). Se o envio falhar, aparece **Não enviado**. Pressione **Tentar novamente** para tentar de novo. A resposta enviada continua na conversa mesmo antes de o próprio aplicativo sincronizá-la.

Quando você abre a conversa por uma [tarefa](cards.md), a resposta enviada conta para essa tarefa. Um lembrete muda seu status de volta para **Aguardando outras pessoas**. Quando sua Machine precisa ler o que aconteceu com a resposta, a tarefa informa que ela foi enviada e que está verificando o que falta.

Se você fechar a janela sem enviar, seu texto ficará salvo para a próxima vez. Se não for possível salvar uma resposta depois que você trocar de conversa, uma notificação avisará que ela não foi enviada. Abra a conversa original para encontrar o rascunho.

Uma resposta enviada aparece na Atividade como qualquer outra mensagem que você envia. Se **Enviar mais tarde** ou um encaminhamento foi salvo, mas não pôde ser colocado na fila, ele fica em uma tarefa para que você possa enviar por lá.

**Responder** só aparece quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas pelo Tipo indicado em suas páginas. A opção que você escolhe (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, e familiares ou amigos seus (uma esposa, um pai), são Pessoais, seja qual for o endereço de onde escrevem. Sua equipe nunca recebe contatos Pessoais.

## Adicionar alguém

**Nova pessoa**, no alto da lista de Pessoas, ou **+** na barra superior do celular. Informe um nome e, se souber, um e-mail e uma organização. Se já houver alguém parecido no Graph, o formulário mostra essa pessoa primeiro para você abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adiciona fica na lista mesmo sem mensagens. A primeira mensagem dela será associada ao perfil.

## Editar alguém

**Editar**, no alto da página da pessoa, permite alterar nome, cargo, organização, localização, LinkedIn, telefones e e-mails, o que ela é para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para qualquer informação que você queira guardar. As notas permanecem após mesclagens. **Salvar** mantém as alterações; **Cancelar** descarta as alterações.

No computador, um nome longo no cabeçalho de edição termina com reticências se não couber. Passe o cursor sobre ele ou veja o campo **Nome** para ler o nome completo.

Os campos de edição ocupam toda a largura do conteúdo da página. As linhas de telefone e e-mail deixam espaço para um botão de remoção.

Em **Contato**, o link do LinkedIn mostra o identificador público da pessoa, quando disponível. Caso contrário, aparece **Perfil do LinkedIn**. Os dois abrem o perfil salvo.

Suas alterações são mantidas mesmo quando os dados da pessoa são consultados de novo, e também após **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, o nome usado nas mensagens da pessoa volta a aparecer.

Para alterar a foto, clique nela: **Enviar uma imagem**, escolha uma foto encontrada para a pessoa ou **Remover foto**. Antes de salvar, ajuste o corte: arraste para mover a imagem dentro do círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom até a foto inteira caber. Fotos grandes do celular são reduzidas automaticamente e ficam na orientação correta. **Salvar** mostra a nova foto em todos os lugares imediatamente. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se são a mesma pessoa, e o alto da lista de Pessoas mostra quantas duplicatas possíveis há. **Revisar** abre os perfis em **Mesma pessoa?**. **Mesclar** junta os dois, com todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados. Sua resposta aparece no par por um instante; depois, ele sai da lista. A lista desaparece quando não houver mais nada para perguntar.

Alguém com um endereço que apenas se parece com um que você conhece, como acme-corp.example e acmecorp.example, nunca será sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca basta para juntar duas pessoas de domínios diferentes, já que qualquer pessoa pode usar o mesmo nome. Dois endereços de domínios diferentes só são sugeridos quando há outra ligação entre eles, como as mesmas pessoas ou um projeto pequeno. Um primeiro nome sozinho ("Sam" e "Sam Lee") exige mais: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que usa seu nome em um endereço que não é seu nunca será sugerido. Adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome coincide em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando só o primeiro nome coincide com o de alguém de uma reunião marcada pelo chat, ou quando o endereço pertence a alguém que você já conhecia e apenas a pessoa no chat diz que é dela, você precisa confirmar. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que têm apenas um nome em comum não são associados automaticamente: aparecem como uma pergunta.

**Mesclar todos** junta todos os pares da lista de uma só vez, exceto os que você marcou como **Não é a mesma**. **Desfazer**, logo em seguida, separa todos de novo.

Para juntar duas pessoas manualmente, abra uma delas e escolha **⋯**, **Mesma pessoa que…** e a outra pessoa. A página de uma pessoa mesclada lista os motivos em **Mesclado de**, com **Desfazer** para separar os perfis.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…** e depois **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens que só vocês trocaram e as notas sobre ela.

As tarefas relacionadas à pessoa continuam, mas o nome é removido. Ela não será adicionada de novo, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém é devolvido, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa aparece primeiro. Se houver outro endereço conhecido, os novos rascunhos nunca serão enviados para o endereço devolvido. Se esse for o único endereço, a tela de envio avisa você, mas ainda é possível enviar.

Um e-mail é considerado devolvido quando o servidor de e-mail informa que o endereço não existe ou após 3 falhas temporárias em uma semana. O status é removido quando a pessoa escreve novamente usando esse endereço ou quando um e-mail enviado para ele chega ao destino.

## Cargo e foto

Pessoas com um endereço da empresa recebem cargo, foto, perfil do LinkedIn e cidade consultados como os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para obter uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative essa opção em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [busca na web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a leitura de sites antes da primeira reunião e a busca na web (veja [Pronto para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando os dados da pessoa são encontrados, a página também mostra o texto sobre ela, desde quando ela ocupa o cargo atual e os dois cargos anteriores. As preparações também usam essas informações, mas só usam o texto sobre ela quando não há uma biografia própria.

Suas conexões ganham mais informações do que já consultaram: cargo, telefone e fuso horário do Slack; biografia e localização do X; título e foto do LinkedIn; cargos do Google Contacts e do Salesflare; e foto de um contato do Salesflare, quando o próprio serviço a mantém. Passe o cursor sobre a linha abaixo do nome para ver de onde veio a informação.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são obtidas pela sincronização do WhatsApp e pela conexão com os chats do Telegram: até 50 consultas por dia em cada serviço, somente para pessoas que já estão no seu Graph. Os grupos do WhatsApp compartilham esse limite diário. Uma importação de aniversários do Facebook adiciona a foto de perfil de alguém que ainda não tem foto quando você salva a importação ([Rotinas](routines.md)). As fotos ficam na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena de uma foto de trabalho acompanha o perfil compartilhado da pessoa. Fotos do Google Contacts, WhatsApp, Telegram ou Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus endereços e números, inclusive aliases, são sempre seus, nunca de alguém no seu Graph. Se você buscar a si mesmo ou adicionar alguém com um dos seus endereços, **Sobre você** será aberta. Uma importação ignora sua própria linha.

Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seus próprios dados de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa é para você

As funções que sua Machine identifica nas suas mensagens aparecem na página da pessoa, em **Para você**, com apenas as palavras que mostram a função, como um cargo. Dizer que alguém é seu contador ou cliente não basta: também é necessário que isso apareça do seu lado, por exemplo, nas suas próprias mensagens ou reuniões com essa pessoa. Não é preciso esperar você confirmar. Algo está errado? **Editar** na página corrige a informação, assim como **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas edições.

## O que ela sabe sobre alguém

As informações sobre a pessoa ficam na página dela, em **Conhecido sobre**; Aprendizado guarda as informações gerais. **Adicionar** salva mais uma informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre** a pessoa transforma a informação em um fato geral, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu sobre ela: uma função, onde alguém trabalha, como duas pessoas se relacionam, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Quando uma linha está errada, **⋯** permite corrigi-la na hora: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para devolver um projeto ao lugar anterior. São exibidas três linhas; **Mostrar mais** exibe o restante.

Uma pessoa atualizada hoje pela sua Machine aparece com um ponto na lista de Pessoas, e **4 pessoas atualizadas hoje** no alto da lista mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, cria uma tarefa sobre ela.
