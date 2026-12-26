---
title: Calendário
area: calendar
summary: A semana que vem em um só lugar: reuniões, tarefas com prazo, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 0b2ec3feb5d3bd0e
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas com prazo naquele dia e tarefas adiadas no dia em que voltam,
- acompanhamentos do trabalho que você repassou,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) das confirmações de reserva e dos ingressos que chegam por e-mail.

Uma reunião que aparece em dois calendários é exibida uma vez. Um calendário compartilhado com você mostra os eventos da outra pessoa em tom mais suave, com o primeiro nome dela. Esses eventos nunca geram uma tarefa. Eventos de dia inteiro e de vários dias aparecem como eventos de dia inteiro em cada dia que ocupam. Na Agenda, uma viagem aparece primeiro em cada um dos dias. Na Semana e no Mês, ela aparece como uma faixa que atravessa os dias, como “Viagem a Lisboa”.

Um plano feito em conjunto é uma única promessa, marcada como “Com” e o nome da outra pessoa. Uma promessa sobre uma reunião com essa mesma pessoa aparece na linha da reunião daquele dia.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status dela: **Preparação pronta**, **Preparando** enquanto a The Machine trabalha nela, ou **Tarefa**. Uma tarefa que parece concluída, porque você já respondeu ou porque a execução identificou que ela foi concluída, não aparece como **Prazo**.

## Agenda, semana ou mês

- **Agenda** mostra cada dia. Role para baixo para ver os dias seguintes ou para cima, ou toque em **Mostrar dias anteriores**, para ver os dias anteriores. Ela volta até uma semana antes de você conectar o calendário, e uma linha no topo indica a partir de que dia. Depois que o [histórico](history.md) é carregado, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, aparecem três dias.
- **Mês** mostra o mês inteiro. No computador, aparecem até três itens por dia. No celular, aparecem pontos; toque em um dia para ver a lista.

**Hoje**, ‹ e › no topo permitem navegar pelas semanas ou pelos meses. A visualização que você escolher fica salva nesse dispositivo.

Na grade semanal, os eventos que acontecem ao mesmo tempo ficam lado a lado, sem perder a legibilidade. Os demais aparecem como **+N**. Toque para abrir esse dia na Agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar aqui, como uma reunião de outra pessoa ou com convidados, mostra os detalhes: quando, onde e quem. As pessoas que sua Graph conhece, além das organizações e dos projetos relacionados à reunião, têm links para suas páginas. Se o convite não informar o nome de alguém, essa pessoa aparece com o nome que sua Graph tem para ela ou, se não houver um, com o endereço.

Em uma reunião com uma tarefa, a linha abre a reunião e o status dela (**Tarefa**, **Preparação pronta**) abre a tarefa. No celular, abra a reunião e toque na tarefa abaixo de **Tarefa**.

**Abrir no Google Calendar** ou **Abrir no Outlook**, no menu **⋮** no canto superior direito, abre o evento no calendário correspondente. Isso não altera nada.

Uma sala de reunião reservada para uma reunião aparece abaixo do local, nunca como uma pessoa ou na sua Graph.

Um link de reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para entrar.

Os arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**, cada um com um link para o local onde está. Sua Machine mantém apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento no aeroporto chega ao seu e-mail, sua Machine a adiciona a uma viagem. As reservas da mesma jornada ficam em uma única viagem, mesmo que venham de caixas de e-mail diferentes: o trem até o aeroporto, os voos, o carro, a hospedagem e o trajeto de volta. As reservas são agrupadas quando os dias se sobrepõem ou quando uma começa onde a outra termina.

A viagem aparece como uma faixa que atravessa os dias. Abra para ver cada reserva em ordem cronológica, com horários, endereço, código da reserva e assento.

Ingressos para um show, uma partida, um festival ou uma conferência criam um evento, um por evento, com o local, o código da reserva, o assento e o número de ingressos. Um segundo pedido para o mesmo evento é adicionado ao evento existente. Um ingresso reservado na sua caixa de e-mail de trabalho é marcado como Trabalho. Caso contrário, é Pessoal. Ingressos para algo que acontece durante uma viagem são adicionados à viagem.

Se uma viagem ainda não aconteceu, sua Machine informa o que está faltando, como **Nenhuma hospedagem reservada para 2 noites** ou que não há reserva de transporte do aeroporto até o hotel. Essas linhas aparecem em tom mais suave e com a etiqueta **Nenhuma reserva**. Uma viagem sem nenhuma hospedagem não mostra informações sobre noites.

- Cada linha indica a origem da reserva, como **Do Example Tickets**, e abre o e-mail correspondente.
- Se o e-mail gerou uma tarefa, como pagar pelos ingressos, **Abrir a tarefa** mostra essa tarefa.
- Uma reserva alterada atualiza a linha correspondente, e uma reserva cancelada é removida. Quando todas as reservas são canceladas, a viagem ou o evento também é removido.
- Uma reserva feita para outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

A maioria das confirmações inclui os detalhes em um formato que sua Machine consegue ler sem IA. Para as que não incluem, como um e-mail encaminhado ou de um site pequeno de reservas, seu [modelo](model.md) lê o e-mail em segundo plano, alguns de cada vez, e aguarda quando você está perto do limite de uso. Os e-mails de reserva do ano do [histórico](history.md) mantido pela sua Machine são lidos em segundo plano depois que esse histórico é carregado.

## Notas e transcrição de reuniões

Os detalhes de uma reunião têm duas partes. **Notas** são o resumo: decisões e itens de ação. **Transcrição** mostra o que foi dito, palavra por palavra. Ela começa recolhida, com a duração indicada. **Mostrar** abre a transcrição.

Se não carregarem, elas tentam carregar novamente por conta própria por cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada parte tem suas próprias opções **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para enviar um arquivo Markdown ou de texto, **Editar** e **Remover**. Para remover, toque duas vezes. O que você adiciona em uma parte fica nela. Em uma reunião que você pode alterar, **Notas**, abaixo do formulário, abre as notas.

Com [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) conectado, as notas do serviço aparecem em Notas e a transcrição aparece em Transcrição, com a indicação **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola**, **Do Fireflies** ou **Do Notion**. Elas nunca substituem o que você adicionou. Se as duas versões estiverem disponíveis, ambas aparecem.

As notas também podem chegar no evento da reunião no próprio calendário, adicionadas depois que ela começou, ou por e-mail do Zoom ou do Gemini. Depois que a reunião termina, a The Machine cria tarefas com base nelas somente quando há próximos passos claros. Se as mesmas notas chegam por dois caminhos, é criada uma única tarefa, com a reunião como origem: “Origem: notas da” reunião.

Promessas feitas a você em uma reunião também são consideradas, inclusive nas notas encaminhadas por um colega. Duas situações são verificadas primeiro: alguém com quem você nunca tratou dizendo que você concordou com trabalho gratuito, um preço menor ou um pagamento; e um pedido para enviar itens para um endereço que você nunca usou.

Quando chegam as notas ou a transcrição de uma reunião, a The Machine escreve suas próprias notas automaticamente, com a indicação **A The Machine, com contexto**. Elas aparecem junto das suas e das notas do aplicativo, sem substituí-las.

As notas incluem um resumo breve, decisões e itens de ação com a pessoa responsável, no idioma da reunião, além de uma ou duas seções específicas para aquele tipo de reunião, como objeções em uma ligação de vendas. Para acertar nomes e funções, a The Machine lê a transcrição ou, se não houver uma, as notas do aplicativo; quem foi convidado, conforme sua Graph; reuniões anteriores com essas pessoas; e promessas em aberto.

Os nomes que a transcrição reconheceu errado são escritos como aparecem na sua Graph. Quando não tem certeza, a The Machine avisa: “Dentrion (provavelmente Deltrian)”. Quem não foi identificado como participante só recebe um nome quando está claro quem é. A função ou organização de alguém mencionada na reunião aparece em **Pessoas**, e sua Graph aprende essa informação.

**Conferido com a apresentação** lista números, nomes ou fatos mencionados na reunião que aparecem de outra forma em um arquivo compartilhado. A The Machine verifica arquivos enviados por e-mail aos convidados perto da data da reunião e seus próprios documentos relacionados, em [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Os arquivos verificados são identificados pelo nome.

A verificação acontece uma vez por reunião, com seu modelo econômico de segundo plano e dentro dos seus limites de uso. Enquanto escreve, a reunião mostra **Escrevendo as notas…**. Se a verificação não for concluída, aparece **Tentar de novo**.

A The Machine também pode adicioná-las. Peça isso em uma tarefa, por exemplo: “adicione esta transcrição à reunião de equipe de hoje”. Uma transcrição é adicionada a Transcrição e um resumo, a Notas. Uma reunião com esses itens mostra **Notas** ou **Transcrição** no Calendário.

A The Machine lê ambos para identificar os acompanhamentos da reunião. Eles são classificados como Trabalho ou Pessoal, assim como a reunião, e só vão para sua equipe quando a reunião também é de trabalho.

A reunião abre com esses detalhes em qualquer lugar onde você a encontrar: na linha do tempo, nos resultados de uma busca de mensagens ou como origem de uma tarefa. **Convite original**, no menu **⋮** no canto superior direito, mostra o convite como foi recebido. No celular, ele abre em uma tela própria. Toque em **Voltar** no canto superior esquerdo ou use o botão Voltar do celular para retornar à tela anterior.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google aqui. O Outlook e os outros calendários são somente para consulta. **Novo evento** adiciona um evento. No celular, essa opção fica em **+** na barra superior. Escolha o calendário, um título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou em **Excluir** para removê-lo. Toque duas vezes para excluir.

**Onde** sugere locais enquanto você digita: primeiro, os que você já usou e os das suas organizações; depois, endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Somente o texto digitado é enviado para a busca. Escolha uma sugestão ou mantenha o texto que você escreveu.

Com uma Machine auto-hospedada, você também pode escolher seu próprio serviço Photon para buscar endereços ou desativar essa opção: `place_search` em `config.json`.

**Convidar** adiciona pessoas da sua Graph ou qualquer endereço de e-mail. Essa opção só aparece no seu próprio calendário. As pessoas que receberão um convite aparecem acima do botão, que indica a quantidade: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém recebe um convite ou uma atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar um local de retirada. Ela mostra exatamente o que será alterado, e a alteração só é feita quando você toca em **Adicionar**, **Salvar** ou **Excluir**.

Ainda não há reuniões? Se você não tiver um calendário conectado, **Conecte seu calendário** abre Conexões. Conecte o [Google Calendar](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com outro calendário

Quando uma reunião de trabalho se sobrepõe a um evento no seu calendário pessoal, ou vice-versa, a The Machine cria uma tarefa sobre o evento mais recente. Ela pode preparar uma mensagem breve para remarcar o evento ou sugerir que você recuse o convite. Nada é enviado até você aprovar.

Um evento que se sobrepõe a vários outros gera uma única tarefa sobre ele. Uma nova sobreposição é adicionada à tarefa enquanto ela estiver aberta. Depois que ela for concluída ou descartada, só uma reunião criada ou alterada posteriormente fará com que volte a aparecer.

Eventos de dia inteiro, como livre e provisório nunca contam, e cada conflito aparece uma vez. O local de trabalho, o tempo de concentração e a ausência do Google também não contam. Um bloqueio criado por você que contém outras reuniões, como um dia no escritório, também não conta. Só as reuniões dentro dele podem entrar em conflito. Um bloqueio sem outras pessoas e sem reuniões, como um voo, ainda pode entrar em conflito com um evento que tenha outras pessoas.

Uma tarefa de Trabalho só indica que há um conflito, para que sua equipe nunca veja o evento pessoal. Só você vê com o que ele entra em conflito: os dois primeiros eventos e, depois, quantos outros há. Uma tarefa em que você não fez nada é encerrada automaticamente quando o conflito está relacionado a outra tarefa ou quando se descobre que não havia conflito.

## Prepare-se para suas reuniões

Antes de uma reunião com pessoas de fora da sua empresa, a The Machine cria uma tarefa: **Preparar-se para** a reunião. É um resumo breve:

- **Quem:** quem são, de acordo com sua Graph, e informações sobre seu histórico, quando disponíveis.
- **Organização:** o que a empresa faz, para quem e a que preço, quando isso for relevante para a reunião.
- **Até agora:** o que vocês discutiram, pediram e ofereceram, e em que ponto estão. Depois da reunião, essas mensagens ficam como fontes da tarefa.
- **Acordado anteriormente:**, **Mudou desde então:** e **Ainda em aberto:** o que surgiu em reuniões anteriores com as mesmas pessoas. Cada linha indica a reunião ou mensagem de origem.
- **Promessas em aberto:** o que você ou as outras pessoas ainda precisam cumprir, com base nas promessas da sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decidir ou levar:** o que precisa ser decidido ou levado, e o que provavelmente será importante para as outras pessoas.

Se novas mensagens sobre a reunião chegarem depois, o conteúdo delas aparece no início, em **Mudou desde então:**, e o restante do resumo permanece.

A tarefa chega na manhã de um dia útil: no próprio dia da reunião, se ela acontecer à tarde; caso contrário, no dia útil anterior. Ela serve para leitura: marque **Feito** quando terminar de ler. Uma promessa ou pergunta que exija uma ação tem sua própria tarefa.

Pergunte sobre a reunião no chat dela ou adicione o que você sabe. A The Machine responde ou incorpora sua anotação ao resumo, por exemplo em **Decidir ou levar**, e aprende com ela. Nada é enviado a partir do resumo.

**Pratique esta reunião** é uma prévia antecipada, desativada até que `meeting_practice` a ative no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Com a opção ativada, se um resumo de Trabalho tiver histórico e algo a resolver, escolha **Pratique esta reunião**. Se quiser, adicione um objetivo. Digite ou use o microfone, confira o texto e toque em **Responder**. Uma simulação faz até três perguntas com base no resumo e nas suas respostas. Ela não sabe o que ninguém pensa. Se houver uma voz local disponível, ela pode ler as perguntas em voz alta depois que você usar o microfone.

Uma reunião sobre a qual você acabou de enviar um e-mail geralmente já tem uma tarefa e, nesse caso, não recebe um resumo. **Pratique esta reunião** aparece nessa tarefa até o início da reunião e usa as informações da tarefa e das mensagens relacionadas.

Quando o [Converse ao vivo](talk-live.md) estiver configurado, escolha **Pratique por voz** para ensaiar em voz alta. A simulação fala primeiro e reage ao que você diz, por até 10 minutos. As falas aparecem como **Simulação**. Nada do que for dito fica salvo no chat da tarefa.

Depois de responder, escolha **Ver feedback** para receber uma oportunidade que você deixou passar e uma resposta melhor, quando houver informações suficientes no resumo. A prática usa as configurações do seu modelo e da entrada de voz. Ela não pode aprovar nada, enviar mensagens, fazer promessas ou ensinar a The Machine. Feche para descartá-la. Use o chat normal para fazer alterações que você queira manter.

Reuniões anteriores são consideradas quando alguém de fora da sua empresa participa de ambas, independentemente do nome da reunião ou do endereço usado. A The Machine lê as notas salvas na sua Machine: as suas, as do aplicativo de reuniões ou as que recebeu por e-mail. Se não houver notas, lê a transcrição ou as notas do evento no calendário. As notas mais recentes têm mais peso, e um assunto resolvido depois não aparece como pendente.

Notas e mensagens do [Histórico](history.md) também são consideradas. Assim, o resumo pode incluir reuniões anteriores ao início do uso da The Machine.

Um resumo de Trabalho não lê notas pessoais nem informações da Machine de outra pessoa. O texto fica com você: um repasse não o leva junto, e ele não pode ser enviado para revisão. Sem notas, essas linhas não aparecem.

O resumo usa as informações que já estão na sua Machine. Para uma primeira reunião com alguém de uma empresa, também consulta a página inicial do site da empresa.

A The Machine também faz uma breve busca na web pelo nome da pessoa e da empresa. Ela usa sua conta do ChatGPT ou do Claude, o que consome um pouco do seu plano. Se você configurar um provedor de busca no OpenClaw, ela usará esse provedor. Se você tiver uma chave de API da OpenAI ou outro modelo, mas não tiver um provedor, nada será pesquisado. Para desativar somente a busca feita com sua conta, defina `meeting_prep_signin_search` como `false` em `config.json`.

Somente o nome público da pessoa, o nome da empresa e o site são enviados para a busca, nunca suas mensagens. Os resultados aparecem com um link e são reutilizados por 30 dias. No ChatGPT, o modelo escolhe o link, e nada verifica as informações. Abra o link antes de confiar no que ele diz. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode receber um resumo antes mesmo de vocês trocarem uma palavra: o que a empresa faz, o que isso significa para você e, quando disponível, quem é a pessoa. Se você tiver somente o primeiro nome, os resultados da busca só serão usados quando apontarem para uma única pessoa. Com **Buscar contatos de trabalho** desativado em Configurações, Segurança, nenhuma busca é feita.

Uma reunião recorrente só recebe um resumo se houver algo novo desde a última vez: uma mensagem, notas ou uma promessa. O resumo mostra o que mudou, não o que dizia o resumo anterior. Ele chega depois do fim da reunião anterior, para no máximo duas reuniões recorrentes por dia.

Uma reunião apenas com sua equipe só recebe um resumo quando as notas de reuniões anteriores da mesma série, ou com o mesmo título e pelo menos uma das mesmas pessoas, deixam algo pendente para você: uma ação sua, uma pergunta para você, uma decisão a tomar ou uma promessa sua. Ações que só os colegas precisam cumprir não geram um resumo. A The Machine não pesquisa seus colegas, e o resumo chega na manhã da reunião quando possível.

Se não houver nada útil a dizer, nenhuma tarefa é criada. Reuniões pessoais e recusadas não recebem tarefas. Se uma reunião mudar de horário, a tarefa continua sendo a mesma, no novo horário. Uma tarefa descartada não volta, e a tarefa de uma reunião cancelada é encerrada automaticamente.

Quando uma atualização altera o conteúdo de um resumo, os resumos de reuniões futuras em aberto são reescritos uma vez, já com as informações novas. O título, as fontes e a posição na lista permanecem. Um resumo que você alterou, adiou ou encerrou não muda, assim como o de uma reunião que começa nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**, a um toque de distância do chat.
