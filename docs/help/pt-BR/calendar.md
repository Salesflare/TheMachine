---
title: Calendário
area: calendar
summary: A semana que vem em um só lugar: reuniões, tarefas com prazo, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, machine/meetings/calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, machine/meetings/bookings.py
order: 1
translated: f652112c343adb18
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas que vencem naquele dia e tarefas adiadas no dia em que voltam,
- acompanhamentos do trabalho que você passou para alguém,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) das reservas e dos ingressos que chegam por e-mail.

Uma reunião que aparece em dois calendários é exibida uma vez só. Um calendário compartilhado com você mostra os eventos da outra pessoa em tom mais claro, com o primeiro nome dela. Esses eventos nunca geram uma tarefa. Eventos de dia inteiro e que duram vários dias aparecem como eventos de dia inteiro em cada dia que abrangem. Na Agenda, uma viagem aparece primeiro em cada um dos dias. Nas visualizações Semana e Mês, aparece como uma faixa que atravessa os dias, como “Viagem a Lisboa”.

Um plano feito em conjunto é uma única promessa, marcada como “Com” e com o nome da outra pessoa. Uma promessa sobre uma reunião naquele dia com a mesma pessoa aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status dela: **Preparação pronta**, **Preparando** enquanto The Machine trabalha nela ou **Tarefa**. Uma tarefa que parece concluída, porque você já respondeu ou porque uma execução encontrou tudo feito, não aparece como **Prazo**.

## Agenda, semana ou mês

- **Agenda** lista cada dia. Role para baixo para ver dias posteriores ou para cima, ou toque em **Mostrar dias anteriores**, para ver dias anteriores. Ela volta até uma semana antes de você conectar o calendário, e uma linha no topo indica a partir de que dia. Quando o [histórico](history.md) estiver disponível, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, mostra três dias.
- **Mês** mostra o mês inteiro. No computador, aparecem até três itens por dia. No celular, aparecem pontos. Toque em um dia para ver a lista de itens.

**Hoje**, ‹ e › no topo permitem avançar e voltar pelas semanas ou pelos meses. A visualização escolhida fica salva nesse dispositivo.

Na grade semanal, eventos no mesmo horário aparecem lado a lado, sem perder a legibilidade. Os demais aparecem como **+N**. Toque para abrir esse dia na Agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar aqui, como uma de outra pessoa ou com convidados, mostra os detalhes: quando, onde e quem. As pessoas que seu Graph conhece, além das organizações e dos projetos relacionados à reunião, são links para as respectivas páginas. Se o convite não informa o nome de alguém, essa pessoa aparece com o nome que seu Graph conhece ou, se não houver um, com o endereço.

Em uma reunião com uma tarefa, clique na linha para abrir a reunião. O rótulo dela (**Tarefa**, **Preparação pronta**) abre a tarefa. No celular, abra a reunião e toque na tarefa em **Tarefa**.

**Abrir no Google Calendar** ou **Abrir no Outlook**, no menu **⋮** no canto superior direito, abre a reunião no respectivo serviço. Só abrir não altera nada.

Uma sala de reunião reservada para uma reunião aparece em “Onde”, nunca como pessoa ou no seu Graph.

O link de uma reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para entrar.

Os arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**. Cada um é um link para o local onde está. Sua Machine guarda apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento de aeroporto chega ao seu e-mail, sua Machine a adiciona a uma viagem. As reservas de uma mesma jornada ficam em uma viagem, não importa em qual das suas caixas de e-mail chegaram: o trem até o aeroporto, os voos, o carro, a hospedagem e a volta. As reservas são agrupadas quando as datas se sobrepõem ou quando uma começa onde a outra termina.

A viagem aparece como uma faixa que atravessa os dias. Abra-a para ver cada reserva em ordem cronológica, com horários, endereço, código da reserva e assento.

Ingressos para um show, uma partida, um festival ou uma conferência criam um evento, um por evento, com o local, o código da reserva, o assento e a quantidade de ingressos. Um segundo pedido para o mesmo evento é adicionado ao evento existente. Um evento reservado no seu e-mail de trabalho é Trabalho; caso contrário, é Pessoal. Ingressos para algo que acontece durante uma viagem são adicionados à viagem.

Se ainda falta algum item para uma viagem futura, sua Machine avisa, por exemplo: **Nenhuma hospedagem reservada para 2 noites** ou nenhum transporte reservado do aeroporto até o hotel. Essas linhas aparecem em tom mais claro e com a etiqueta **Nenhuma reserva**. Se a viagem não tiver nenhuma hospedagem, ela não informa nada sobre as noites.

- Cada linha informa de onde veio a reserva, como **Do Example Tickets**, e abre o e-mail correspondente.
- Se uma tarefa veio do e-mail, como pagar pelos ingressos, **Abrir a tarefa** mostra essa tarefa.
- Uma reserva alterada atualiza a linha correspondente, e uma reserva cancelada é removida. Quando todas as reservas são canceladas, a viagem ou o evento também é removido.
- Uma reserva para outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

A maioria das confirmações traz detalhes em um formato que sua Machine consegue ler sem IA. Quando isso não acontece, como em um e-mail encaminhado ou em um site de reservas pequeno, seu [modelo](model.md) lê as mensagens em segundo plano, algumas de cada vez, e espera quando você está perto do limite de uso. Os e-mails de reserva do ano coberto pelo [histórico](history.md) que sua Machine mantém são lidos em segundo plano quando esse histórico estiver disponível.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** é o resumo: decisões e itens de ação. **Transcrição** é o que foi dito, palavra por palavra. Ela começa recolhida e mostra a duração. Toque em **Mostrar** para abrir.

Se não carregar, ela tenta de novo automaticamente por cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada parte tem suas próprias opções **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para um arquivo Markdown ou de texto, **Editar** e **Remover** (toque duas vezes). O conteúdo de uma parte não aparece na outra. Em uma reunião que você pode alterar, **Notas** abaixo do formulário abre as notas.

Quando [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) está conectado, as notas do serviço aparecem em Notas e a transcrição aparece em Transcrição, com a indicação **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola**, **Do Fireflies** ou **Do Notion**. Elas nunca substituem o que você adicionou: se os dois tipos estiverem disponíveis, ambos aparecem.

As notas também podem chegar no próprio evento da reunião no calendário, depois que ela começa, ou por e-mail do Zoom ou do Gemini. Depois que a reunião termina, The Machine cria tarefas com base nelas apenas para próximos passos claros. Se as mesmas notas chegarem por dois meios, é criada uma única tarefa, com a reunião como origem: “Origem: notas da” reunião.

Promessas feitas por você em uma reunião também são consideradas, inclusive nas notas encaminhadas por um colega. Duas situações exigem uma conferência: alguém com quem você nunca trabalhou dizendo que você concordou com trabalho gratuito, um preço mais baixo ou um pagamento; e um pedido para enviar itens para um endereço que você nunca usou.

Quando as notas ou a transcrição de uma reunião chegam, The Machine escreve suas próprias notas automaticamente, marcadas como **A The Machine, com contexto**. Elas aparecem ao lado das suas e das notas do app, sem substituí-las.

Elas incluem um resumo breve, decisões e itens de ação com a pessoa responsável, no idioma da reunião, além de uma ou duas seções específicas para aquele tipo de reunião, como objeções em uma chamada de vendas. Para acertar nomes e cargos, The Machine lê a transcrição ou, se não houver uma, as notas do app, quem foi convidado segundo seu Graph, reuniões anteriores com essas pessoas e promessas em aberto.

Os nomes que foram transcritos incorretamente aparecem como estão no seu Graph. Quando não tem certeza, The Machine avisa: “Dentrion (provavelmente Deltrian)”. Pessoas sem identificação recebem um nome apenas quando está claro quem são. O cargo ou a organização de alguém mencionado na reunião aparece em **Pessoas**, e seu Graph aprende essa informação.

**Conferido com a apresentação** lista números, nomes ou fatos mencionados na reunião que contradizem um arquivo compartilhado. The Machine verifica os arquivos enviados por e-mail aos convidados perto da data da reunião e seus próprios documentos relevantes, do [Docs](docs.md), do [Notion](notion.md) ou do [Obsidian](obsidian.md). Ela informa os nomes dos arquivos verificados.

A verificação é feita uma vez por reunião, com seu modelo de segundo plano mais econômico e dentro dos seus limites de uso. Enquanto escreve, a reunião mostra **Escrevendo as notas…**. Se não conseguir, a opção **Tentar de novo** aparece.

Você também pode pedir para The Machine adicioná-las. Faça o pedido em uma tarefa, como “adicione esta transcrição à reunião de diretoria de hoje”. A transcrição vai para Transcrição, e um resumo vai para Notas. Uma reunião com notas ou transcrição mostra **Notas** ou **Transcrição** no Calendário.

The Machine usa as duas partes para identificar follow-ups da reunião. Eles são de Trabalho ou Pessoal, como a reunião, e só vão para sua equipe quando a reunião também vai.

A reunião abre com esses detalhes onde quer que você a encontre: em uma linha do tempo, em uma busca de mensagens ou como origem de uma tarefa. **Convite original**, no menu **⋮** no canto superior direito, mostra o convite como chegou. No celular, ele abre em uma tela própria. Toque em **Voltar** no canto superior esquerdo ou use o botão Voltar do celular para retornar à tela anterior.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google por aqui. O Outlook e outros calendários são apenas para consulta. **Novo evento** adiciona um evento (no celular, essa opção fica em **+** na barra superior): escolha o calendário, um título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou **Excluir** (toque duas vezes).

**Onde** sugere lugares conforme você digita: primeiro, os que você já usou e suas organizações; depois, endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Só as palavras que você digitar são enviadas para a busca. Escolha uma sugestão ou mantenha o texto que escreveu.

**Convidar** adiciona pessoas do seu Graph ou qualquer endereço de e-mail. Essa opção aparece apenas no seu próprio calendário. Os convidados aparecem acima do botão, e o botão mostra quantos são: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém recebe convite ou atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar uma retirada. Ela mostra exatamente o que vai mudar. A alteração só acontece quando você toca em **Adicionar**, **Salvar** ou **Excluir**.

Ainda não tem reuniões? Se você não conectou um calendário, **Conecte seu calendário** abre Conexões. Conecte o [Google Calendar](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com seu outro calendário

Quando uma reunião de trabalho se sobrepõe a algo no seu calendário pessoal, ou o contrário, The Machine cria uma tarefa sobre o evento mais recente. Ela pode preparar uma mensagem curta para reagendar ou sugerir que você recuse. Nada é enviado antes de você aprovar.

Se um evento se sobrepuser a vários outros, será criada uma única tarefa sobre esse evento. Novos conflitos são adicionados a ela enquanto estiver em aberto. Depois que ela for concluída ou descartada, só uma reunião criada ou alterada posteriormente fará com que volte a aparecer.

Eventos de dia inteiro, com disponibilidade livre ou provisórios nunca são considerados, e cada conflito aparece uma vez. O local de trabalho, o horário de concentração e o status de ausência do Google também não contam. Um bloqueio criado por você que inclua outras reuniões, como um dia no escritório, também não conta. Só as reuniões dentro dele podem gerar conflito. Um bloqueio sem outras pessoas e sem reuniões, como um voo, ainda pode entrar em conflito com um evento que tenha outras pessoas.

Uma tarefa de Trabalho só informa que há um conflito, então sua equipe nunca vê o evento pessoal. Só você vê com o que ele entra em conflito: os dois primeiros eventos e, depois, quantos outros há. Uma tarefa que você não fez nada para resolver é fechada automaticamente quando o conflito está em outra tarefa ou não existia de fato.

## Prepare-se para suas reuniões

Antes de uma reunião com pessoas de fora da sua empresa, The Machine cria uma tarefa: **Preparar para** a reunião. É um resumo breve:

- **Quem:** quem são as pessoas, segundo seu Graph, com informações sobre o histórico delas quando disponíveis.
- **Organização:** o que a empresa delas faz, para quem e a que preço, quando isso for relevante para a reunião.
- **Até agora:** o que foi discutido, pedido e oferecido, e em que ponto está. Depois da reunião, essas mensagens aparecem como fontes da tarefa.
- **Combinado antes:**, **Mudou desde então:** e **Ainda em aberto:** o que surgiu em reuniões anteriores com as mesmas pessoas, com uma linha para cada item e a reunião ou mensagem de origem.
- **Promessas em aberto:** o que você ou as outras pessoas ainda têm a cumprir, com base nas promessas da sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decidir ou levar:** o que precisa ser decidido ou levado e o que provavelmente será importante para as outras pessoas.

O resumo chega na manhã de um dia útil: no próprio dia da reunião, se ela for à tarde; caso contrário, no dia útil anterior. Ele é para você ler: marque **Feito** quando terminar. Uma promessa ou pergunta que exija alguma ação tem sua própria tarefa.

Pergunte sobre a reunião no chat dela ou adicione o que você sabe. The Machine responde ou incorpora sua observação ao resumo, por exemplo, em **Decidir ou levar**, e aprende com ela. Nada é enviado a partir do resumo.

**Pratique esta reunião** é uma prévia antecipada, desativada até que `meeting_practice` a ative no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Quando a opção estiver ativada, escolha **Pratique esta reunião** se um resumo de Trabalho incluir o histórico e algo a decidir. Se quiser, adicione um objetivo. Digite ou use o microfone, confira o texto e toque em **Responder**. Uma simulação faz até três perguntas com base no resumo e nas suas respostas. Ela não sabe o que ninguém pensa. Se houver uma voz local disponível, ela pode ler as perguntas em voz alta depois que você usar o microfone.

Quando o [Conversar ao vivo](talk-live.md) estiver configurado, escolha **Pratique por voz** para ensaiar em voz alta. O lado simulado fala primeiro e reage ao que você diz, por até 10 minutos. As falas aparecem como **Simulação**. Nada do que for dito fica salvo no chat da tarefa.

Depois de uma resposta, escolha **Ver feedback** para receber uma oportunidade perdida e uma resposta melhor, se o resumo tiver informações para isso. A prática usa seu modelo e as configurações de entrada de voz. Ela não pode aprovar nada, enviar mensagens, fazer promessas nem ensinar nada a The Machine. Feche para descartar. Use o chat normal para fazer alterações que você quer manter.

Reuniões anteriores são consideradas quando alguém de fora participa das duas, independentemente do nome da reunião ou do endereço usado. The Machine lê as notas que sua Machine tem: as suas, as do app de reuniões ou as enviadas por e-mail. Se não houver notas, ela usa a transcrição ou as notas do evento no calendário. As notas mais recentes têm mais peso, e um ponto resolvido depois não aparece como em aberto.

Notas e mensagens do [Histórico](history.md) também são consideradas. Assim, o resumo pode incluir reuniões de antes de você começar a usar o app.

Um resumo de Trabalho não lê notas pessoais nem conteúdo da Machine de outra pessoa. O texto fica só com você: ele nunca é levado por um repasse nem enviado para revisão. Sem notas, essas linhas não aparecem.

O resumo usa o que já está na sua Machine. Para uma primeira reunião com alguém de uma empresa, também consulta a página inicial do site da empresa.

The Machine também faz uma breve busca na web pelo nome da pessoa e pela empresa. Ela usa o provedor de busca que você configurou no OpenClaw ou, se não houver um, sua própria conta do ChatGPT ou do Claude, que consome um pouco do plano. Se você não tiver uma chave de API da OpenAI nem outro modelo ou provedor de busca, nada será pesquisado. Para desativar apenas a busca pela conta, defina `meeting_prep_signin_search` como `false` em `config.json`.

A busca recebe apenas o nome público da pessoa, o nome da empresa e o site, nunca suas mensagens. O que ela encontra vem com um link e é reutilizado por 30 dias. No ChatGPT, o modelo informa o link, mas ninguém verifica as informações. Abra o link antes de confiar no que está escrito. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode ter um resumo antes mesmo de vocês trocarem uma palavra: o que a empresa faz, o que isso significa para você e, quando possível, quem é a pessoa. Se você tiver apenas o primeiro nome, The Machine só aproveita os resultados da busca quando eles apontam para uma única pessoa. Com **Buscar contatos de trabalho** desativado em Configurações, Segurança, nada é pesquisado nem consultado.

Uma reunião recorrente só recebe um resumo quando há novidades desde a última vez: uma mensagem, notas ou uma promessa. O resumo mostra o que há de novo, não o que o anterior dizia. Ele chega depois do término da reunião anterior, para no máximo duas reuniões recorrentes por dia.

Uma reunião só com sua equipe recebe um resumo apenas quando notas anteriores da mesma série, ou do mesmo título com alguém que participou, deixam algo pendente para você: uma ação sua, uma pergunta para você, uma decisão a tomar ou uma promessa sua. Ações que só os colegas precisam cumprir não geram um resumo. The Machine não consulta informações sobre seus colegas, e o resumo chega, quando possível, na manhã da própria reunião.

Se não houver nada útil para dizer, nenhuma tarefa será criada. Reuniões pessoais ou recusadas não geram tarefas. Se uma reunião mudar de horário, ela mantém a mesma tarefa, agora no novo horário. Uma tarefa descartada não volta, e a tarefa de uma reunião cancelada é fechada automaticamente.

Quando uma atualização mudar o conteúdo de um resumo, os resumos das reuniões que ainda vão acontecer são atualizados uma vez, com as novas informações. O título, as fontes e o lugar na lista permanecem. Um resumo que você alterou, adiou ou fechou não muda. O mesmo vale para um resumo de uma reunião que começa nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**, a um toque do chat dela.
