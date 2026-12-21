---
title: Calendário
area: calendar
summary: A semana à frente em um só lugar: reuniões, tarefas com prazo, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 77b3a5bd165b1311
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas que vencem naquele dia e tarefas adiadas para o dia em que voltam,
- acompanhamentos de trabalhos que você repassou,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) das confirmações de reservas e ingressos que chegam por e-mail.

Uma reunião em dois calendários aparece uma vez só. Um calendário que alguém compartilhou com você mostra os eventos dessa pessoa em tom mais claro, com o primeiro nome dela. Esses eventos nunca viram tarefas. Eventos de dia inteiro ou de vários dias aparecem como eventos de dia inteiro em cada dia que ocupam. Na Agenda, uma viagem aparece primeiro em cada um de seus dias. Na Semana e no Mês, ela aparece como uma faixa que ocupa esses dias, como "Viagem a Lisboa".

Um plano feito em conjunto é uma única promessa, marcada como "Com" e com o nome da outra pessoa. Uma promessa sobre uma reunião daquele dia com a mesma pessoa aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status: **Preparação pronta**, **Preparando** enquanto a The Machine trabalha nela, ou **Tarefa**. Uma tarefa que parece concluída, porque você já respondeu ou porque a execução identificou que ela foi concluída, não aparece como **Vence**.

## Agenda, semana ou mês

- **Agenda** lista cada dia. Role para baixo para ver os próximos dias ou para cima, ou toque em **Mostrar dias anteriores**, para ver os dias anteriores. Ela volta até uma semana antes de você conectar o calendário e mostra no topo a partir de que dia. Quando o [histórico](history.md) for carregado, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, mostra três dias.
- **Mês** mostra o mês inteiro. No computador, aparecem até três itens por dia. No celular, aparecem pontos. Toque em um dia para ver os itens dele.

**Hoje**, ‹ e › na parte de cima permitem percorrer as semanas ou os meses. A visualização escolhida fica salva nesse dispositivo.

Na grade da semana, eventos que acontecem no mesmo horário ficam lado a lado, sem perder a legibilidade. Os demais aparecem como **+N**. Toque para abrir esse dia na agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar aqui, como a reunião de outra pessoa ou uma reunião com convidados, mostra os detalhes: quando, onde e quem. As pessoas que a sua Graph conhece e as organizações e os projetos relacionados à reunião têm links para as respectivas páginas. Se o convite não informa o nome de alguém, aparece o nome que a sua Graph tem para essa pessoa ou, se não houver, o endereço dela.

Em uma reunião com uma tarefa, clique na linha para abrir a reunião e no status (**Tarefa**, **Preparação pronta**) para abrir a tarefa. No celular, abra a reunião e toque na tarefa em **Tarefa**.

**Abrir no Google Calendar** (ou **Abrir no Outlook**) no menu **⋮**, no canto superior direito, abre o item nesse serviço. Só visualizar não altera nada.

Uma sala de reunião reservada para uma reunião aparece em local, nunca como pessoa ou na sua Graph.

Um link de reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para participar.

Os arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**, cada um com um link para o local onde está. Sua Machine guarda apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento no aeroporto chega por e-mail, sua Machine a adiciona a uma viagem. As reservas da mesma jornada ficam em uma só viagem, de qualquer uma das suas caixas de e-mail: o trem até o aeroporto, os voos, o carro, a hospedagem e o trajeto de volta. As reservas são agrupadas quando os dias se sobrepõem ou quando uma começa onde a outra termina.

A viagem aparece como uma faixa que ocupa seus dias. Abra-a para ver cada reserva em ordem cronológica, com horários, endereço, código da reserva e assento.

Ingressos para um show, jogo, festival ou conferência criam um evento, um por evento, com o local, o código da reserva, o assento e a quantidade de ingressos. Um segundo pedido para o mesmo evento é adicionado ao evento existente. Um evento reservado pela sua caixa de e-mail de trabalho é de Trabalho. Caso contrário, é Pessoal. Ingressos para algo durante uma viagem são adicionados à viagem.

Para uma viagem que ainda vai acontecer, sua Machine informa o que está faltando, como **Nenhuma hospedagem reservada por 2 noites** ou que não há nada reservado do aeroporto até o hotel. Essas linhas aparecem em tom mais claro e com a marcação **Nenhuma reserva**. Se a viagem não tiver nenhuma hospedagem, não aparece nenhuma informação sobre noites.

- Cada linha informa de onde veio a reserva, como **De Example Tickets**, e abre o e-mail correspondente.
- Se o e-mail gerou uma tarefa, como pagar pelos ingressos, **Abrir a tarefa** mostra essa tarefa.
- Uma reserva alterada atualiza a linha, e uma cancelada é removida. Quando todas as reservas são canceladas, a viagem ou o evento também é removido.
- Uma reserva de outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

A maioria das confirmações traz os detalhes em um formato que sua Machine lê sem IA. Quando isso não acontece, como em um e-mail encaminhado ou em um site de reservas pequeno, seu [modelo](model.md) lê o e-mail em segundo plano, alguns de cada vez, e aguarda quando você está perto do limite de uso. Os e-mails de reserva do ano incluído no [histórico](history.md) que sua Machine mantém são lidos em segundo plano quando esse histórico é carregado.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** é o resumo, com decisões e itens de ação. **Transcrição** é o que foi dito, palavra por palavra. Ela começa recolhida e mostra sua duração. Toque em **Mostrar** para abri-la.

Se não carregarem, as notas e a transcrição tentam carregar de novo automaticamente por cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada uma tem suas próprias opções **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para um arquivo Markdown ou de texto, **Editar** e **Remover** (toque duas vezes). O conteúdo de uma fica separado do da outra. Em uma reunião que você pode alterar, **Notas**, abaixo do formulário, abre as notas.

Quando [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) está conectado, as notas aparecem em Notas e a transcrição em Transcrição, com a marcação **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola**, **Do Fireflies** ou **Do Notion**. Elas nunca substituem o que você adicionou. Quando há conteúdo dos dois tipos, os dois aparecem.

As notas também podem chegar no próprio evento da reunião no calendário, adicionadas depois que ela começou, ou por e-mail do Zoom ou Gemini. Depois que a reunião termina, The Machine cria tarefas a partir delas somente quando há próximos passos claros. Se as mesmas notas chegarem por dois meios, será criada uma única tarefa, com a reunião como origem: "Origem: notas da" reunião.

As promessas feitas por você em uma reunião contam, inclusive nas notas encaminhadas por um colega. Duas situações são verificadas primeiro: alguém com quem você nunca lidou dizendo que você concordou com trabalho gratuito, um preço mais baixo ou um pagamento, e um pedido para enviar algo para um endereço que você nunca usou.

Quando as notas ou a transcrição de uma reunião chegam, The Machine escreve as próprias notas automaticamente, marcadas como **A The Machine, com contexto**. Elas aparecem ao lado das suas e das notas do app, sem substituí-las.

As notas trazem um resumo curto, decisões e itens de ação com as pessoas responsáveis, no idioma da reunião, além de uma ou duas seções adequadas ao tipo de reunião, como objeções em uma chamada de vendas. Para acertar os nomes e as funções, ela lê a transcrição ou, se não houver, as notas do app, quem foi convidado segundo a sua Graph, reuniões anteriores com essas pessoas e promessas em aberto.

Os nomes identificados incorretamente na transcrição são escritos como aparecem na sua Graph. Quando não tem certeza, ela avisa: "Dentrion (provavelmente Deltrian)". Os participantes sem nome só recebem um nome quando está claro quem são. A função ou organização de alguém mencionada na reunião aparece em **Pessoas**, e sua Graph aprende essa informação.

**Conferido com a apresentação** lista números, nomes ou fatos mencionados na reunião que são diferentes do que consta em um arquivo compartilhado. A verificação considera os arquivos enviados por e-mail aos convidados perto do horário da reunião e os seus próprios documentos relacionados a ela, do [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Os nomes dos arquivos verificados são exibidos.

A verificação é feita uma vez por reunião, usando seu modelo de segundo plano mais econômico e respeitando os limites de uso. Enquanto as notas são escritas, a reunião mostra **Escrevendo as notas…**. Se não for possível, aparece **Tentar de novo**.

The Machine também pode adicioná-las. Peça isso em uma tarefa, por exemplo: "adicione esta transcrição à reunião de hoje com a diretoria". A transcrição vai para Transcrição e o resumo, para Notas. Uma reunião com notas ou transcrição mostra **Notas** ou **Transcrição** no Calendário.

The Machine lê os dois conteúdos para encontrar os follow-ups da reunião. Eles são de Trabalho ou Pessoal, como a reunião, e só vão para a equipe quando a reunião também vai.

A reunião abre com esses detalhes onde quer que você a encontre: na linha do tempo, em uma busca de mensagens ou como origem de uma tarefa. **Convite original**, no menu **⋮** no canto superior direito, mostra o convite como chegou. No celular, ele abre em uma tela própria. Toque em **Voltar**, no canto superior esquerdo, ou use o botão de voltar do celular para retornar ao lugar onde estava.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google por aqui. O Outlook e os outros calendários são apenas para visualização. **Novo evento** adiciona um evento (no celular, fica em **+** na barra superior): escolha o calendário, um título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou **Excluir** (toque duas vezes).

**Onde** sugere lugares enquanto você digita: primeiro os que você já usou e suas organizações, depois endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Só as palavras que você digita são enviadas para a busca. Escolha uma sugestão ou mantenha o texto que escreveu.

**Convidar** adiciona pessoas da sua Graph ou qualquer endereço de e-mail. Essa opção só aparece no seu próprio calendário. As pessoas que vão receber um convite aparecem acima do botão, que informa a quantidade: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém recebe convite ou atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar um embarque. Ela mostra exatamente o que vai mudar, e a alteração só é feita quando você toca em **Adicionar**, **Salvar** ou **Excluir**.

Ainda não tem reuniões? Se você não tiver um calendário conectado, **Conecte seu calendário** abre Conexões. Conecte o [Google Calendar](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com seu outro calendário

Quando uma reunião de trabalho coincide com algo no seu calendário pessoal, ou o contrário, The Machine cria uma tarefa sobre o evento mais recente. Ela pode preparar uma mensagem curta para pedir que ele seja remarcado ou sugerir recusá-lo. Nada é enviado até você aprovar.

Um evento que coincide com vários outros gera uma única tarefa, sobre esse evento. Um novo conflito é adicionado à tarefa enquanto ela estiver em aberto. Depois que ela for concluída ou descartada, só volta a aparecer se uma reunião for criada ou alterada mais tarde.

Eventos de dia inteiro, com status livre ou provisório nunca contam, e cada conflito aparece uma só vez. O local de trabalho, o horário de concentração e o status de ausência do Google também não contam. O mesmo vale para um bloqueio criado por você que inclui outras reuniões, como um dia no escritório. Só as reuniões dentro dele podem gerar conflitos. Um bloqueio sem outras pessoas nem reuniões, como um voo, ainda pode gerar conflito com um evento que tenha outras pessoas.

Uma tarefa de Trabalho só informa que há um conflito. Assim, sua equipe nunca vê o evento pessoal. Só você vê com o que há conflito: os dois primeiros eventos e a quantidade dos demais. Uma tarefa que você não fez nada para resolver é fechada automaticamente quando o conflito envolve outra tarefa ou não era um conflito, afinal.

## Prepare-se para as reuniões

Antes de uma reunião com pessoas de fora da sua empresa, The Machine cria uma tarefa: **Preparar-se para** a reunião. É um resumo curto:

- **Quem:** quem são essas pessoas, segundo a sua Graph, com informações sobre o histórico delas, quando disponíveis.
- **Organização:** o que a empresa dessas pessoas faz, para quem e a que preço, quando isso for relevante para a reunião.
- **Até agora:** o que vocês conversaram, pediram e ofereceram, e em que ponto estão. Depois da reunião, essas mensagens aparecem como fontes da tarefa.
- **Combinado antes:**, **Mudou desde então:** e **Ainda em aberto:** o que aconteceu em reuniões anteriores com as mesmas pessoas. Cada linha indica a reunião ou mensagem de onde veio a informação.
- **Promessas em aberto:** o que você ou as outras pessoas ainda precisam cumprir, com base nas promessas da sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decidir ou levar:** o que precisa ser resolvido ou levado, e o que provavelmente será importante para as outras pessoas.

O resumo chega na manhã de um dia útil: no próprio dia da reunião, se ela acontecer à tarde; caso contrário, no dia útil anterior. Ele serve para leitura. Toque em **Feito** depois de ler. Uma promessa ou pergunta que exija uma ação tem sua própria tarefa.

Pergunte sobre a reunião no chat dela ou adicione o que você sabe. The Machine responde ou incorpora sua anotação ao resumo, por exemplo em **Decidir ou levar**, e aprende com ela. Nada é enviado pelo resumo.

**Pratique esta reunião** é uma prévia antecipada, desativada até que `meeting_practice` seja habilitado no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Com a opção ativada, quando um resumo de Trabalho tem histórico e algo a resolver, escolha **Pratique esta reunião**. Se quiser, adicione um objetivo. Digite ou use o microfone, confira o texto e toque em **Responder**. Uma simulação faz até três perguntas com base no resumo e nas suas respostas. Ela não sabe o que ninguém está pensando. Se houver uma voz local disponível, ela pode ler as perguntas em voz alta depois que você usar o microfone.

Quando [Conversa ao vivo](talk-live.md) estiver configurado, escolha **Pratique por voz** para ensaiar em voz alta. A pessoa simulada fala primeiro e reage ao que você diz, por até 10 minutos. As falas dela aparecem como **Simulação**. Nada do que for dito fica salvo no chat da tarefa.

Depois de responder, escolha **Ver feedback** para ver uma oportunidade perdida e uma resposta melhor, quando o resumo tiver informações suficientes. A prática usa as configurações do seu modelo e da entrada de voz. Ela não pode aprovar nada, enviar mensagens, fazer promessas nem ensinar nada à The Machine. Feche a simulação para descartá-la. Use o chat normal para alterações que você quer manter.

Reuniões anteriores contam quando alguém de fora participou de ambas, independentemente do nome da reunião ou do endereço usado. The Machine lê as notas que sua Machine tem: as suas, as do app de reuniões, as que o app enviou por e-mail ou, se não houver, a transcrição ou as notas do evento no calendário. As notas mais recentes têm mais peso, e um assunto resolvido depois não aparece como em aberto.

Notas e mensagens do [Histórico](history.md) também contam. Assim, o resumo pode incluir reuniões anteriores ao momento em que você começou a usar a The Machine.

Um resumo de Trabalho não lê notas pessoais nem conteúdo da Machine de outra pessoa. O texto fica só com você: não é levado junto em um repasse e não pode ser enviado para revisão. Se não houver notas, essas linhas não aparecem.

O resumo usa o que já está na sua Machine. Para uma primeira reunião com alguém de uma empresa, também lê a página inicial do site da empresa.

Ele também faz uma busca rápida na web pelo nome da pessoa e da empresa. Usa o provedor de busca configurado no OpenClaw ou, se não houver, o acesso à sua conta do ChatGPT ou Claude, que consome uma pequena parte do seu plano. Sem uma chave de API da OpenAI ou outro modelo e sem um provedor, nada é pesquisado. Para desativar somente a busca feita com seu acesso à conta, defina `meeting_prep_signin_search` como `false` em `config.json`.

A busca recebe apenas o nome público da pessoa, o nome da empresa e o site, nunca suas mensagens. Os resultados incluem um link e são reutilizados por 30 dias. No ChatGPT, o modelo informa o link, mas nada verifica o conteúdo. Abra o link antes de confiar nas informações. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode ter um resumo antes mesmo de vocês trocarem uma palavra: o que a empresa faz, o que isso significa para você e, quando for possível saber, quem é a pessoa. Se você tiver apenas o primeiro nome, o resumo só usa o resultado da busca quando ele aponta para uma única pessoa. Com **Buscar contatos de trabalho** desativado em Configurações, Segurança, nada é pesquisado nem buscado.

Uma reunião recorrente só recebe um resumo quando há novidades desde a última vez: uma mensagem, notas ou uma promessa. O resumo informa o que há de novo, não o que apareceu no resumo anterior. Ele chega quando a reunião anterior já terminou, para no máximo duas reuniões recorrentes por dia.

Uma reunião só com sua equipe recebe um resumo quando as notas anteriores da mesma série, ou do mesmo título e com pelo menos uma das mesmas pessoas, indicam algo que cabe a você: uma etapa sua em aberto, uma pergunta para você, uma decisão ainda a tomar ou uma promessa que você fez. Etapas que só os colegas precisam cumprir não geram um resumo. Ele não pesquisa informações sobre seus colegas e chega na manhã da própria reunião, quando possível.

Se não houver nada útil para dizer, nenhuma tarefa é criada. Reuniões pessoais ou recusadas não geram tarefas. Se uma reunião mudar de horário, ela mantém a mesma tarefa, atualizada para o novo horário. Uma tarefa descartada não volta, e a tarefa de uma reunião cancelada é fechada automaticamente.

Quando uma atualização altera o conteúdo de um resumo, os resumos das reuniões que ainda vão acontecer são reescritos uma vez com as novas informações. O título, as fontes e o lugar na lista não mudam. Um resumo que você alterou, adiou ou fechou continua como está, assim como o de uma reunião que começa nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**, a um toque de distância do chat dela.
