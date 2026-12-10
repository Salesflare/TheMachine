---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: a página, o resumo e a linha do tempo de cada uma, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: edd8dfe2d33fc455
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, a partir das suas mensagens e reuniões. Newsletters, recibos e outros e-mails em massa não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista. **Mostrar como pessoa** adiciona alguém. Os campos, as tags e a importação funcionam da mesma forma nas três listas, e cada lista tem seus próprios filtros: veja [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) é vinculada à organização correspondente, não a uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

A página começa com a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversam diariamente · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias"; os contatos mais antigos aparecem como uma data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: os telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou em **Copiar**. O **Aniversário** também aparece aqui, junto com a origem da informação (Contatos do Google, Google Calendar, Facebook, suas notas ou você): veja [O Graph](graph.md#birthday).
- **Com você**: o que a pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do seu Fleet, com **Ver no Fleet**.
- **Também em**: os outros lugares onde vocês conversam. **Slack** abre o perfil da pessoa no Slack ou a conversa mais recente de vocês por lá.
- As **Pessoas** e os **Projetos** dos quais ela faz parte, o que está **Em aberto entre vocês** (promessas nos dois sentidos, com **Marcar como feito** e **Descartar**) e a **Linha do tempo** dela.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal da pessoa em cópia. Isso também pode acontecer quando alguém com quem você conversa marca uma ligação pelo link que você enviou e o sobrenome ou a empresa corresponde.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, toque em **Algo errado?** na parte inferior da página.

## Resumo

Algumas linhas curtas no topo da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com o nome de todos os envolvidos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Normalmente, isso acontece uma vez por dia. Quando algo muda, como um novo prazo ou a retirada de um pedido, o resumo é atualizado em poucas horas.

Informações vagas ficam de fora. Se não houver nada específico para dizer, o resumo não aparece. Cada linha leva à origem da informação: mensagens do mesmo dia ficam agrupadas em uma data, com a quantidade de mensagens, e se abrem juntas.

Toque em **Editar** para escrever do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** retoma a edição do resumo.

Os preparativos para reuniões usam esse resumo, apenas com as linhas relacionadas ao lado daquela tarefa (Trabalho ou Pessoal). Ele fica na sua Machine. Sua equipe nunca o vê.

## Linha do tempo

Toda página de pessoa e organização tem uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** exibe as demais. Uma reunião mostra quem participou, cada pessoa uma só vez. As reuniões com notas ou transcrição mostram **Notas** ou **Transcrição**. Clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Em uma página, toque em **Equipe**, acima da Linha do tempo, para incluir o que os colegas compartilharam. Cada item mostra quem compartilhou. **Meus** mostra apenas o que você compartilhou.

### Responder pela linha do tempo

Clique em uma mensagem para ler. Um chat que permite resposta abre como o próprio chat, a partir da linha do tempo, da Busca, da Caixa de entrada ou de uma tarefa, com o campo de texto na parte inferior. A resposta é enviada para o mesmo chat no LinkedIn, WhatsApp, Slack e outros serviços.

Um e-mail que permite resposta abre como uma conversa, com a mensagem mais recente aberta. As opções **Responder**, **Responder a todos** e **Encaminhar** aparecem abaixo. A resposta vai para a mesma conversa, com os campos **Para** e **Assunto** preenchidos.

A conversa de e-mail mostra o assunto em destaque no topo e cada mensagem em um cartão, com a mais recente no alto da tela. As mensagens antigas ficam recolhidas em uma linha. Toque em uma para abrir. As mensagens não lidas continuam abertas. Em conversas longas, a primeira e a última mensagem aparecem. Clique em **mais mensagens** para ver as demais. Toque em **para …**, abaixo do remetente, para ver De, Para, Cc e a data. Os anexos aparecem em cartões para abrir ou baixar.

Toque no topo de um chat ou e-mail, como no WhatsApp, para abrir **Informações da conversa**: com quem você está conversando, o número ou endereço da pessoa e o canal, além de **Perfil** e **Nova tarefa**. Abaixo aparecem as tarefas da conversa (toque em **Mostrar concluídos** para ver as que foram finalizadas), as fotos, os arquivos e os links enviados nas mensagens, as pessoas e todas as organizações que o Graph associa a elas, com seus domínios.

Cada item abre sua própria página. Voltar leva às Informações da conversa, no ponto em que você parou, e depois à conversa. O nome de um remetente em uma conversa de e-mail também abre a página da pessoa. Pessoas que o Graph ainda não conhece aparecem sem link.

Um grupo, canal ou e-mail enviado para várias pessoas mostra o grupo no topo, com o nome dele (um canal do Slack aparece como #name), e não o nome ou a foto de quem escreveu por último. Um grupo do Telegram mostra a própria foto. Nas informações, aparecem primeiro os nomes de todos que escreveram no grupo, do mais recente para o mais antigo. Depois, aparecem os demais integrantes do WhatsApp, Telegram ou Slack, em ordem alfabética. Cada mensagem mostra a foto do remetente ou suas iniciais.

Na Caixa de entrada, clique ou toque em uma linha, ou pressione Enter sobre ela, para abrir a conversa do mesmo jeito. Em uma tela larga, a lista fica à esquerda e a conversa abre ao lado. Use as setas para cima e para baixo para mudar de conversa. Uma conversa que não permite resposta por aqui também abre para leitura, com uma linha na parte inferior explicando o motivo. Por exemplo, uma publicação sua em um canal do Slack, já que as respostas por aqui são enviadas a uma pessoa.

Um chat aparece como em um app de mensagens. No topo, aparecem a foto ou as iniciais da pessoa com o ícone do app, o nome dela e o app. A conversa ocupa a tela, com as mensagens mais recentes na parte inferior. Role para cima para ver mensagens mais antigas. Digite no campo na parte inferior. Pressione Enter ou o botão redondo de envio para enviar, ou Shift+Enter para pular uma linha. No celular, Enter pula uma linha, e o teclado só abre quando você toca no campo.

No celular, cada mensagem abre em uma tela própria. Toque na seta para voltar, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à lista no ponto em que parou.

Uma resposta de e-mail funciona como no Gmail. Toque em **Responder**, **Responder a todos** ou **Encaminhar** para escrever. O cursor já fica no campo de texto. O ícone antes dos nomes alterna entre as três opções. Escolha **De** se você tiver mais de um endereço. A seta ao lado de **Para** mostra Cco e o assunto. Toque em um nome para ver o endereço ou no × para removê-lo. Sua assinatura e o e-mail citado, atrás de **•••**, aparecem abaixo do texto.

No computador, a resposta abre em um cartão abaixo da última mensagem, com a conversa ainda acima e sua foto ao lado. Os nomes aparecem em uma única linha. Clique nela para alterar Para, Cc e Cco.

O menu no início alterna entre Responder, Responder a todos e Encaminhar. Ele também tem **Editar assunto** e **Abrir em janela separada**, que abre a resposta na janela inteira.

Pressione Ctrl+Enter ou ⌘Enter para enviar. Esc fecha o cartão e mantém o que você escreveu como rascunho. O ícone da lixeira descarta o rascunho, com a opção **Desfazer** disponível por alguns segundos.

No celular ou depois de tocar em **Abrir em janela separada**, a seta para voltar retorna à conversa e mantém o que você escreveu como rascunho no final dela. Para descartá-lo, escolha **Descartar rascunho** no menu ⋮.

Para enviar um arquivo, toque no clipe: dentro do campo do WhatsApp ou no topo de uma resposta de e-mail. No celular, a câmera ao lado tira uma foto. Em um chat, ela sai do caminho enquanto você digita. Os arquivos podem ser enviados pelo WhatsApp e por e-mail. Nos outros chats, só é possível enviar texto. Cada arquivo aparece acima do campo, com um × para removê-lo. O WhatsApp aceita um arquivo por mensagem, e o texto digitado fica abaixo dele. Um e-mail aceita até cinco arquivos.

Toque em **Encaminhar**, abaixo da conversa de e-mail, para enviar a outra pessoa. O e-mail é enviado como uma nova mensagem, fora da conversa, com o e-mail original e seus anexos abaixo do texto. Remova um anexo pelo ×.

Toque no brilho (**Criar rascunho para mim**) para criar um rascunho que você pode editar. Nada é enviado até você tocar em enviar. O menu **⋮**, no canto superior direito, tem **Informações da conversa**, **Abrir no** app (WhatsApp, Gmail e outros) e **Enviar mais tarde**. Se não for possível responder à mensagem, o menu também mostra **Informações da conversa** e **Abrir no**.

Se você fechar a janela sem enviar, o texto fica salvo para a próxima vez. Ele aparece em Atividade, como qualquer mensagem que você envia. Se não for possível enviá-lo, ele fica em uma tarefa para que você possa enviar por lá.

**Responder** só aparece quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas pelos colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas de acordo com o Tipo indicado na página delas. Sua escolha (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, além de quem é da família ou amigo para você (sua esposa, seu pai), ficam em Pessoal, independentemente do endereço usado para escrever. Sua equipe nunca tem acesso aos contatos Pessoais.

## Adicionar alguém

Toque em **Nova pessoa**, no topo de Pessoas, ou em **+** na barra superior do celular. Informe o nome e, se tiver, o e-mail e a organização. Se alguém parecido já estiver no seu Graph, o formulário mostra essa pessoa primeiro para que você possa abrir o perfil existente. **Adicionar** abre a nova página.

A pessoa que você adiciona fica salva, mesmo sem mensagens. A primeira mensagem dela é associada ao perfil.

## Editar alguém

**Editar**, no topo da página, permite alterar o nome, cargo, organização, localização, LinkedIn, telefones e e-mails da pessoa, o que ela representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para guardar o que você quiser lembrar. As notas são mantidas quando você mescla pessoas. **Salvar** guarda as alterações; **Cancelar** mantém tudo como estava.

Suas alterações são mantidas quando os dados da pessoa são consultados novamente e também quando você usa **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, o nome usado nas mensagens volta a aparecer.

Para trocar a foto, clique nela e escolha **Enviar uma imagem**, selecione uma das fotos encontradas para a pessoa ou toque em **Remover foto**. Antes de salvar, recorte a imagem: arraste-a para movê-la dentro do círculo e use o controle deslizante, a roda do mouse ou o gesto de pinça para ajustar o zoom até a imagem caber inteira. Fotos grandes do celular são reduzidas automaticamente e ajustadas na posição correta. **Salvar** atualiza a foto em todos os lugares de uma vez. Ela fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página pergunta se elas são a mesma pessoa e, no topo de Pessoas, aparece a quantidade de possíveis duplicatas. **Revisar** mostra as pessoas em **Mesma pessoa?**. **Mesclar** une os perfis e reúne todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém os perfis separados permanentemente. Sua resposta aparece por um momento no par, que depois sai da lista. A lista desaparece quando não restar nada para revisar.

Alguém com um endereço parecido com o de uma pessoa conhecida, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome, sozinho, nunca basta para associar pessoas de domínios diferentes, já que qualquer pessoa pode usá-lo. Endereços em domínios diferentes só são sugeridos quando há outra ligação entre eles, como as mesmas pessoas ou um projeto pequeno. Um primeiro nome sozinho ("Sam" e "Sam Lee") exige mais informações: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que usa seu nome em um endereço que não é seu nunca é sugerido. Em vez disso, adicione seus outros endereços em Configurações, em [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome coincide entre domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Se apenas o primeiro nome coincidir com o de alguém que marcou uma reunião a partir de um chat, ou se o endereço pertencer a alguém que você já conhecia e só a pessoa no chat disser que ele é dela, você será perguntado. The Machine nunca abre um link para confirmar.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente. Eles aparecem como uma pergunta.

**Mesclar todos** mescla todos os pares da lista de uma vez, exceto os que você marcou como **Não é a mesma**. Toque em **Desfazer** logo depois para separar todos novamente.

Para associar duas pessoas, abra uma delas e toque em **⋯**, **Mesma pessoa que…** e escolha a outra. A página de uma pessoa mesclada mostra os motivos em **Associada a partir de**, com a opção **Desfazer** para separar os perfis novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**. Em seguida, toque em **Excluir**. Isso remove a pessoa e tudo que sua Machine sabe sobre ela: o perfil, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas relacionadas à pessoa continuam, mas o nome dela é removido. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversários do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mails devolvidos

Quando um e-mail enviado para alguém volta, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa é exibido primeiro. Novos rascunhos nunca são enviados para esse endereço se outro endereço for conhecido. Se for o único endereço, a tela de envio mostra um aviso, mas você ainda pode enviar.

Um e-mail é marcado como devolvido quando o servidor de e-mail informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve de novo usando esse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço da empresa têm cargo, foto, LinkedIn e cidade consultados da mesma forma que os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para encontrar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative a consulta em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na Web antes de uma primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a consulta de sites antes de uma primeira reunião e a pesquisa na Web (veja [Preparativos para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando a consulta encontra informações sobre a pessoa, a página também mostra o texto Sobre dela, quando começou no cargo atual e os dois cargos anteriores. Os preparativos também usam essas informações, mas só mostram o texto Sobre quando a pessoa não tem uma biografia própria.

Suas conexões também podem incluir informações que já foram consultadas em outros lugares: cargo, telefone e fuso horário do Slack; biografia e localização do X; título profissional e foto do LinkedIn; cargos dos Contatos do Google e do Salesflare; e a foto de um contato do Salesflare, se o próprio serviço tiver uma. Passe o cursor sobre a linha abaixo do nome para ver a origem da informação.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são adicionadas pela sincronização do WhatsApp e pela conexão com seus chats do Telegram: até 50 por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Nada é enviado a elas. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que ainda não tem foto quando você salva a tarefa ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto profissional acompanha o registro compartilhado da pessoa. Fotos dos Contatos do Google, WhatsApp, Telegram ou Facebook, assim como fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus próprios endereços e números, incluindo aliases, sempre são seus, nunca de alguém no seu Graph. Se você buscar por si mesmo ou adicionar alguém usando um dos seus endereços, **Sobre você** será aberto. Uma importação também ignora sua própria linha.

Sobre você lista seus endereços e a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seu contato a um colega ou amigo, escolha **Compartilhar meu contato**. Veja [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, junto apenas das palavras que indicam a função, como um cargo. Alguém dizer que é seu contador ou cliente não basta: também é preciso haver informações do seu lado, como mensagens suas ou reuniões com essa pessoa. Não é preciso esperar você confirmar. Se estiver errado, use **Editar** na página da pessoa ou **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas alterações.

## O que a Machine sabe sobre alguém

As informações sobre uma pessoa aparecem na página dela, em **Conhecido sobre**. Aprendizado guarda as informações gerais. **Adicionar** permite incluir outra informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** permite alterar o conteúdo ali mesmo.
- **Não é sobre** essa pessoa transforma a informação em algo geral novamente, em **Aprendizado**, **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, mostra o que sua Machine alterou ou aprendeu sobre ela: uma função, o local de trabalho, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a origem. Toque na origem para ler a mensagem.

Se uma informação estiver errada, toque em **⋯** na linha para corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre** a pessoa ou **Desfazer** para devolver um projeto ao lugar anterior. São exibidas três linhas. **Mostrar mais** mostra as demais.

Uma pessoa atualizada pela sua Machine hoje aparece com um ponto na lista Pessoas. No topo da lista, **4 pessoas atualizadas hoje** mostra quem são. Veja [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, inicia uma tarefa sobre ela.
