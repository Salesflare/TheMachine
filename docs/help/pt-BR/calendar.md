---
title: Calendário
area: calendar
summary: A semana à frente em um só lugar: reuniões, tarefas com prazo, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, dashboard/todos-trips.js, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py, machine/app/plan_todos.py, machine/app/plan_later.py, dashboard/todos-cal-edit.js, dashboard/calendar-conversations.js, machine/meetings/conversations.py
order: 1
translated: e84b8d21f2bf83d6
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas que vencem naquele dia e tarefas adiadas para o dia em que voltam,
- acompanhamentos do trabalho que você repassou,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) das reservas e dos ingressos que chegam por e-mail.

Uma reunião em dois calendários aparece uma vez só. Um calendário compartilhado com você mostra os eventos da outra pessoa em tom mais claro, com o primeiro nome dela. Esses eventos nunca viram tarefas. Eventos de dia inteiro e de vários dias aparecem como eventos de dia inteiro em cada dia que ocupam. Na Agenda, uma viagem aparece primeiro em cada um dos seus dias. Na Semana e no Mês, aparece como uma faixa pelos dias que ocupa, como “Viagem a Lisboa”.

Um plano combinado é uma só promessa, marcada com “Com” e o nome da outra pessoa. Uma promessa sobre uma reunião naquele dia com a mesma pessoa aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status dela: **Preparação pronta**, **Preparando** enquanto a The Machine trabalha nela ou **Tarefa**. Uma tarefa que parece concluída, porque você já respondeu ou porque a execução concluiu que ela foi feita, não aparece como **Vence**.

## Agenda, semana ou mês

- **Agenda** mostra cada dia. Role para baixo para ver os dias seguintes ou para cima (ou toque em **Mostrar dias anteriores**) para ver os anteriores. Ela volta até uma semana antes de você conectar seu calendário, e uma linha no topo informa a partir de que dia. Quando o [histórico](history.md) fica pronto, ela volta cerca de um ano. Seu calendário é lido com 30 dias de antecedência. Os dias posteriores são lidos quando você os abre, em qualquer visualização. Se não for possível ler um calendário nesse momento, o nome dele aparece com **Tentar de novo**.
- **Semana** mostra uma grade de segunda a domingo. No celular, mostra três dias.
- **Mês** mostra o mês inteiro. No computador, aparecem até três itens por dia. No celular, aparecem pontos, e tocar em um dia mostra a lista daquele dia.

**Hoje**, ‹ e › no topo permitem navegar pelas semanas ou pelos meses. A visualização escolhida fica salva nesse dispositivo.

Na grade semanal, eventos no mesmo horário aparecem lado a lado, sem comprometer a leitura. Os demais aparecem como **+N**. Toque para abrir aquele dia na agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar por aqui, como a de outra pessoa ou uma com convidados, mostra os detalhes: quando e onde será, e quem vai participar. Pessoas que a sua Graph conhece, assim como organizações e projetos da reunião, levam às respectivas páginas. Se o convite não informar o nome de alguém, essa pessoa aparece com o nome que a sua Graph conhece ou, se não houver, com o endereço dela.

Em uma reunião com uma tarefa, a linha abre a reunião, e o rótulo (**Tarefa**, **Preparação pronta**) abre a tarefa. No celular, abra a reunião e toque na tarefa em **Tarefa**.

**Abrir no Google Calendar** (ou **Abrir no Outlook**), no menu **⋮** no canto superior direito, abre o evento no calendário correspondente. Só visualizar não altera nada.

Uma sala de reunião reservada para uma reunião aparece abaixo do local, nunca como uma pessoa nem na sua Graph.

O link de uma reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para participar.

Arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**, cada um com um link para onde está armazenado. Sua Machine guarda apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento de aeroporto chega por e-mail, sua Machine a adiciona a uma viagem. As reservas de uma mesma jornada ficam em uma só viagem, mesmo que venham de caixas de e-mail diferentes: o trem até o aeroporto, os voos, o carro, a hospedagem e a volta. As reservas são agrupadas quando os dias se sobrepõem ou quando uma começa onde a outra termina.

A viagem aparece como uma faixa pelos dias que ocupa. Abra-a para ver cada reserva em ordem cronológica, com horários, endereço, código da reserva e assento.

Ingressos para um show, jogo, festival ou conferência criam um evento, um por evento, com o local, o código da reserva, o assento e a quantidade de ingressos. Um segundo pedido para o mesmo evento fica junto do primeiro. Um ingresso reservado pelo seu e-mail de trabalho é marcado como Trabalho. Caso contrário, é Pessoal. Ingressos para algo que acontece durante uma viagem ficam na viagem.

Se uma viagem ainda não começou, sua Machine avisa o que está faltando, como **Nenhuma hospedagem reservada para 2 noites**, ou que não há reserva para ir do aeroporto ao hotel. Essas linhas aparecem em tom mais claro e com o rótulo **Nenhuma reserva**. Se a viagem não tiver hospedagem, a página mostra apenas **Nenhuma hospedagem encontrada nos seus e-mails**, já que você pode ficar na casa de amigos.

- Cada linha informa de quem veio a reserva, como **Do Example Tickets**, e abre o e-mail correspondente.
- Se uma tarefa veio do e-mail, como pagar os ingressos, **Abrir a tarefa** mostra essa tarefa.
- Uma reserva alterada atualiza a linha; uma reserva cancelada é removida. Quando todas as reservas são canceladas, a viagem ou o evento também desaparece.
- Uma reserva para outra pessoa, como o voo de um colega que foi encaminhado para você, não aparece nas suas viagens.

### Sua próxima viagem acima das tarefas

Esse recurso ainda está em teste e está desativado. Em uma Machine hospedada por você, `trip_line` em `config.json` ativa o recurso.

Desde uma semana antes da viagem até o fim dela, uma linha acima das suas tarefas mostra a viagem: as datas e, depois, o voo, trem, ônibus ou balsa de amanhã ou de hoje, com horário e assento. Se um e-mail alterar o horário, por dois dias a linha mostra o horário novo e o anterior.

Se houver hospedagem em algumas noites, mas não em outras, a linha aparece com duas semanas de antecedência e informa quantas noites estão sem hospedagem, como **1 noite sem hospedagem**. A faixa no Calendário também mostra essa informação.

Com essa opção ativada, a página da viagem também mostra o que foi cancelado:

- Uma reserva cancelada continua na página, em tom mais claro, como **Cancelada: …**, enquanto o restante da viagem continua.
- Uma [promessa de reembolso](promises.md#refunds) de uma reserva aparece na linha dela: quando é esperado, se está atrasado ou se já chegou. Uma promessa atrasada gera uma tarefa, que informa o nome da viagem. **Abrir a tarefa** abre essa tarefa.

Toque na linha para abrir a viagem. **×** oculta a viagem em todos os seus dispositivos. Isso não é uma tarefa e nunca envia uma notificação.

### Como as reservas são lidas

A maioria das confirmações traz os detalhes em um formato que sua Machine lê sem IA. Se isso não acontecer, como em um e-mail encaminhado ou em um site de reservas pequeno, seu [modelo](model.md) lê o e-mail em segundo plano, alguns de cada vez, e aguarda quando você está perto do limite de uso. Os e-mails de reserva do ano coberto pelo [histórico](history.md) que sua Machine mantém são lidos em segundo plano quando esse histórico fica pronto.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** são o resumo: decisões e itens de ação. **Transcrição** registra palavra por palavra o que foi dito. Ela começa recolhida e mostra sua duração. Toque em **Mostrar** para abrir.

Se não carregarem, elas tentam carregar de novo automaticamente por cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada parte tem opções próprias: **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para um arquivo Markdown ou de texto, **Editar** e **Remover** (toque duas vezes). O conteúdo de uma parte fica nela. Em uma reunião que você pode alterar, **Notas**, abaixo do formulário, abre as notas.

Quando [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) está conectado, as notas do serviço aparecem em Notas e a transcrição, em Transcrição, com os rótulos **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola**, **Do Fireflies** ou **Do Notion**. Elas nunca substituem o que você adicionou. Se houver conteúdo dos dois tipos, os dois aparecem.

As notas também podem vir do próprio evento no calendário da reunião, ser adicionadas depois que ela começar ou chegar por e-mail do Zoom ou do Gemini. Quando a reunião termina, a The Machine cria tarefas com base nelas apenas para próximos passos claros. Se as mesmas notas chegarem por dois meios, será criada uma tarefa só, com a reunião como origem: “Origem: notas da” reunião.

Promessas feitas por você durante uma reunião são consideradas, inclusive as que aparecem em notas encaminhadas por um colega. Duas situações passam por uma verificação: alguém com quem você nunca lidou diz que você concordou com trabalho gratuito, um preço menor ou um pagamento; ou alguém pede que você envie algo para um endereço que nunca usou.

Quando as notas ou a transcrição de uma reunião chegam, a The Machine cria as próprias notas automaticamente, marcadas como **A The Machine, com contexto**. Elas aparecem ao lado das suas e das notas do app, sem substituí-las.

As notas incluem um resumo curto, decisões e itens de ação com quem vai executá-los, no idioma da reunião, além de uma ou duas partes específicas para aquele tipo de reunião, como objeções em uma conversa de vendas. Para acertar nomes e funções, ela lê a transcrição (ou, se não houver, as notas do app), quem foi convidado segundo a sua Graph, reuniões anteriores com essas pessoas e promessas em aberto.

Os nomes que a transcrição reconheceu errado são escritos como aparecem na sua Graph. Quando não tem certeza, ela avisa: “Dentrion (provavelmente Deltrian)”. Uma pessoa sem nome só recebe um nome quando está claro quem ela é. A função ou organização de alguém mencionada na reunião aparece em **Pessoas**, e sua Graph aprende essa informação.

**Conferido com a apresentação** lista números, nomes ou fatos mencionados na reunião que não correspondem ao que diz um arquivo compartilhado. Ela verifica arquivos enviados por e-mail aos convidados perto do horário da reunião e documentos seus relacionados a ela, do [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Os arquivos verificados são identificados pelo nome.

A verificação é feita uma vez por reunião, com seu modelo econômico de segundo plano e dentro dos limites de uso. Enquanto as notas são escritas, a reunião mostra **Escrevendo as notas…**. Se não for possível concluir, aparece **Tentar de novo**.

A The Machine também pode adicioná-las. Peça isso em uma tarefa, por exemplo: “adicione esta transcrição à reunião de hoje sobre o quadro”. A transcrição vai para Transcrição; o resumo, para Notas. No Calendário, uma reunião com notas ou transcrição mostra **Notas** ou **Transcrição**.

A The Machine lê as duas partes para identificar os follow-ups da reunião. Eles são marcados como Trabalho ou Pessoal, conforme a reunião, e só vão para sua equipe quando a reunião também for de trabalho.

Os detalhes da reunião aparecem onde quer que você a encontre: na linha do tempo, em uma busca de mensagens ou como origem de uma tarefa. **Convite original**, no menu **⋮** no canto superior direito, mostra o convite como chegou. No celular, ele abre em uma tela própria. Toque em **Voltar** no canto superior esquerdo ou use o botão Voltar do celular para retornar à tela anterior.

### Conversas fora de uma reunião

Uma gravação do seu relógio, celular ou computador que não correspondeu a nenhuma reunião aparece no dia e horário em que começou, como uma linha fina e discreta com o título. Ela não ocupa espaço de um evento nem deixa você ocupado, e não entra na contagem do dia. Na visualização Mês, nada aparece na grade. Só você vê essas gravações, mesmo quando compartilha um calendário.

Se houver mais de três no mesmo dia, elas aparecem em uma única linha, como **12 conversas**. Toque nela para ver cada uma.

Toque em uma para abrir as notas, com a **Transcrição** recolhida abaixo. **Excluir**, no menu **⋮**, remove as notas e a transcrição juntas, assim como tudo que fez referência a elas. O app pede confirmação uma vez. Se encontrar uma gravação na busca, ela abre do mesmo jeito.

## Adicionar ou alterar um evento

Só é possível alterar seu próprio calendário do Google por aqui quando o acesso permite fazer alterações. Os calendários configurados pela The Machine permitem apenas leitura. Nesse caso, altere os eventos diretamente no Google Calendar. [Saiba quais acessos permitem fazer alterações](google-calendar.md#what-it-can-do). O Outlook e outros calendários são somente para consulta.

Com um acesso que permite fazer alterações, **Novo evento** adiciona um evento (no celular, fica em **+** na barra superior): escolha o calendário, o título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou toque em **Excluir** (duas vezes) para removê-lo.

**Onde** sugere lugares conforme você digita: primeiro, lugares que você usou antes e suas organizações; depois, endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Só as palavras que você digitar são enviadas para a busca. Escolha uma sugestão ou mantenha o texto que escreveu.

Em uma Machine hospedada por você, também é possível escolher seu próprio serviço Photon para buscar endereços ou desativar a busca: `place_search` em `config.json`.

**Convidar** adiciona pessoas da sua Graph ou qualquer endereço de e-mail. O convite fica apenas no seu calendário. Quem será convidado aparece acima do botão, que informa quem ou quantas pessoas: **Adicionar e convidar Kim** ou **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém é convidado nem recebe uma atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar um horário para buscar alguém. Ela mostra exatamente o que vai mudar. A mudança só acontece quando você toca em **Adicionar**, **Salvar** ou **Excluir**. No seu próprio calendário do Google, também é possível [convidar pessoas](google-calendar.md#invite-people-from-a-to-do) por uma tarefa.

Tocar em **Editar** permite mudar primeiro o título, o dia, o horário, o local ou as notas. Para um evento novo, também permite escolher o calendário. O que aparece na tela quando você toca é o que será adicionado. Se você definir um horário de início sem horário de término, o evento dura uma hora. Se fechar sem adicionar, a tarefa mostra **Editada, não adicionada**. Abra-a novamente para encontrar suas alterações.

**Convidar**, no mesmo formulário, adiciona pessoas, assim como na página Calendário: em um evento novo ou em um evento que você organiza e ainda não tem convidados. Toque em × para remover alguém. Um calendário que não permite enviar convites informa isso e não inclui essas pessoas.

Em um evento Pessoal, o botão sugere até duas pessoas que você costuma levar, como **Convidar Kim**: seu parceiro, se você contou à sua Machine quem é, e quem você mais convidou no último ano. Nada é enviado até você tocar em **Adicionar e convidar Kim**.

Ainda não tem reuniões? Se não houver um calendário conectado, **Conecte seu calendário** abre Conexões. Conecte o [Google Agenda](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Dias sem aula

Quando um e-mail da escola, da creche, do clube ou do acampamento informa que não haverá aula, que o local vai fechar mais cedo ou que seu filho tem um passeio, jogo ou apresentação, sua Machine pode anotar o dia. Ela também lê esse tipo de e-mail quando seu parceiro encaminha para você. O dia aparece no seu Calendário aqui, com um nome como “Escola fechada” ou “Passeio à Fazenda Willow”. Seu resumo da manhã inclui os dias de hoje e de amanhã.

Uma tarefa aparece quando um dia sem aula cai em um dos seus dias de trabalho ou quando é preciso fazer algo nesse dia, como buscar seu filho mais cedo, levar alguma coisa, assinar ou pagar. Ela aparece duas semanas antes, uma única vez, e não aparece se esse e-mail já tiver gerado outra tarefa.

O mesmo dia mencionado em vários e-mails aparece uma única vez. Se um e-mail posterior mudar a data ou cancelar o dia, seu Calendário é atualizado, e uma tarefa em que você não mexeu é encerrada automaticamente. Se sua Machine souber em qual turma seu filho está, com base no que você contou, ela deixa de fora as outras turmas. Caso contrário, o dia informa a turma mencionada no e-mail. Ela nunca tenta adivinhar de qual filho se trata.

Clique em um dia para ler o e-mail correspondente. Ele fica sempre em Pessoal e nunca é compartilhado com sua equipe. Esses dias nunca são adicionados automaticamente ao Google Agenda ou ao Outlook.

Esse recurso ainda está em teste e está desativado. Em uma Machine hospedada por você, `school_days` em `config.json` ativa o recurso. São lidos no máximo cinco e-mails por dia, usando o [modelo](model.md) que você usa no trabalho ou, com IA incluída, um modelo maior, até atingir 80% do limite mensal. O recurso não funciona com um modelo pequeno.

## Planos dos seus chats

Esse recurso ainda está em teste e está desativado. Em uma Machine hospedada por você, `chat_plans` em `config.json` ativa o recurso.

Quando você combina com alguém em um chat de fazer algo em um dia, como “sábado às 14h na nossa casa” e “sim!”, sua Machine pode criar uma tarefa que oferece adicionar o compromisso ao Google Agenda. Ela mostra o dia por extenso, como “terça-feira, 12 de janeiro”, ao lado da mensagem de origem. **Adicionar ao calendário** adiciona o compromisso. Nada é adicionado até você tocar no botão, e ninguém é convidado, a menos que você adicione a pessoa em **Convidar**.

É preciso que uma pessoa aceite e a outra faça uma pergunta, e uma delas precisa ser você. Isso deve acontecer no mesmo chat. Um talvez, uma brincadeira ou um compromisso combinado entre outras pessoas de um grupo não gera uma tarefa. Dois compromissos no mesmo chat geram duas tarefas. Cada compromisso aparece uma única vez, e não aparece se já estiver em um calendário. Se o compromisso for cancelado, mudar de dia ou você mesmo adicioná-lo, a tarefa será encerrada. Um evento que você já adicionou continua no calendário: altere-o por lá.

Se uma mensagem posterior informar ou alterar o horário ou o local, a tarefa em aberto acompanha a mudança e mostra uma linha com a mensagem de origem, como “Sam: 13h seria bom”. Se a pessoa apenas sugeriu algo e você ainda não respondeu, a linha informa que foi uma sugestão. Uma resposta negativa remove a sugestão.

Se você mesmo editou o evento, o seu continua como está e um botão oferece a opção da outra pessoa, como **Alterar para 13h**. Se você já adicionou o evento, uma nova tarefa oferece a opção de alterar esse mesmo evento.

Algumas expressões podem indicar dois dias: em alemão, francês e holandês, “daqui a 8 dias” pode significar uma semana a partir de hoje. Nesse caso, a tarefa pergunta em qual dia vocês combinaram. Escolha um dia para adicionar o compromisso ao calendário com **Adicionar ao calendário**.

Quando ninguém diz quanto tempo vai durar, o compromisso fica marcado por uma hora. Sem horário, ele ocupa o dia inteiro. Uma escolha que ninguém decidiu, como “o parque ou a piscina?”, não é preenchida. Enquanto o GPT-6.2 Sol lê suas mensagens, a tarefa mostra essa pergunta como pendente. Um emoji em uma mensagem pode indicar que a pessoa concordou, mas nunca escolhe entre duas opções.

O recurso funciona enquanto o GPT-6.2 Sol lê suas mensagens ou com a [IA incluída](model.md), usando os [modelos](model.md) que tiveram bons resultados nos nossos testes. Com a IA incluída, um chat que talvez contenha um compromisso é lido mais uma vez. Isso conta para o limite mensal e para quando 80% dele for usado.

## Conflitos com seu outro calendário

Quando uma reunião de trabalho se sobrepõe a algo no seu calendário pessoal, ou vice-versa, a The Machine cria uma tarefa sobre o evento mais recente. Ela pode preparar uma mensagem curta para pedir que o horário seja alterado ou oferecer a opção de recusar. Nada é enviado até você aprovar.

Se um evento se sobrepuser a vários outros, será criada uma tarefa só sobre esse evento. Novos conflitos são adicionados a ela enquanto estiver em aberto. Quando a tarefa for concluída ou descartada, só uma reunião criada ou alterada depois disso fará com que ela apareça novamente.

Eventos de dia inteiro, gratuitos ou provisórios nunca contam. Cada conflito aparece uma vez, a menos que desapareça e volte a acontecer.

O local de trabalho, o horário de concentração e o status de ausência do Google também não contam. Um bloqueio seu com outras reuniões, como um dia no escritório, também não conta. Só as reuniões dentro dele podem gerar conflitos. Um bloqueio sem outras pessoas nem reuniões, como um voo, ainda pode conflitar com um evento que tenha outras pessoas.

Uma tarefa de Trabalho informa apenas que há um conflito, para que sua equipe nunca veja o evento pessoal. Só você vê com o que ele conflita: os dois primeiros eventos e, depois, quantos outros há. Uma tarefa que você não fez é encerrada automaticamente se você mudar, cancelar ou recusar um dos dois eventos, se o conflito estiver em outra tarefa ou se não houver conflito.

## Preparação para suas reuniões

Antes de uma reunião com pessoas de fora da sua empresa, a The Machine cria uma tarefa: **Preparar para** a reunião. Ela traz um resumo curto:

- **Quem:** quem são, segundo a sua Graph, com informações sobre o histórico delas quando houver.
- **Organização:** o que a empresa delas faz, para quem e a que preço, quando isso for relevante para a reunião.
- **Até agora:** o que vocês discutiram, perguntaram e ofereceram, e em que ponto está. Depois da reunião, essas mensagens aparecem como fontes da tarefa.
- **Combinado antes:**, **Mudou desde então:** e **Ainda em aberto:** o que surgiu em reuniões anteriores com as mesmas pessoas, com cada linha indicando a reunião ou mensagem de origem.
- **Promessas em aberto:** o que você ou elas ainda precisam fazer, com base nas promessas da sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decidir ou levar:** o que precisa ser decidido ou levado, e o que provavelmente será importante para elas.

Se novas mensagens sobre a reunião chegarem depois, o que elas dizem aparece no início, em **Mudou desde então:**. O restante do resumo continua igual.

A tarefa aparece na manhã de um dia útil: no próprio dia da reunião se ela acontecer à tarde; caso contrário, no dia útil anterior. Ela serve para você ler. Toque em **Feito** quando terminar. Uma promessa ou pergunta que exija uma ação tem sua própria tarefa.

Pergunte sobre a reunião no chat dela ou acrescente o que você sabe. A The Machine responde ou inclui sua observação no resumo, por exemplo em **Decidir ou levar**, e aprende com ela. Nada é enviado a partir de um resumo.

Reuniões anteriores são consideradas quando alguém de fora participa das duas, independentemente do nome da reunião ou do endereço usado. A The Machine lê as notas que sua Machine tem: as suas, as do app de reuniões ou as que foram enviadas por e-mail. Se não houver, lê a transcrição ou as notas do evento no calendário. As notas mais recentes têm mais peso, e um assunto resolvido depois não aparece como em aberto.

Notas e mensagens do [Histórico](history.md) também são consideradas, então o resumo pode incluir reuniões de antes de você começar a usar o serviço.

Um resumo de trabalho não lê notas pessoais nem informações da Machine de outra pessoa. Talvez você veja esse resumo em uma tela compartilhada, então ele também não inclui e-mails da sua caixa de trabalho que só geraram tarefas pessoais, como uma pergunta sobre fotos de uma festa. O texto fica só com você: um repasse nunca o leva junto, e não é possível enviá-lo para revisão. Se não houver notas, essas linhas não aparecem.

O resumo usa o que já está na sua Machine. Para uma primeira reunião com alguém de uma empresa, também consulta a página inicial do site da empresa.

Ela também faz uma busca rápida na web pelo nome da pessoa e da empresa. Para isso, usa seu acesso pessoal ao ChatGPT ou Claude, o que consome um pouco do seu plano. Se você configurar um provedor de busca no OpenClaw, ela usará esse provedor. Com a IA incluída, uma chave de API da OpenAI ou outro modelo e sem um provedor de busca, nada é pesquisado. Para desativar apenas a busca que usa seu acesso, defina `meeting_prep_signin_search` como `false` em `config.json`.

A busca recebe apenas o nome público da pessoa, o nome da empresa e o site, nunca suas mensagens. Os resultados incluem um link e são reutilizados por 30 dias. No ChatGPT, o modelo escolhe o link e ninguém verifica as informações. Abra-o antes de confiar no conteúdo. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode ter um resumo antes mesmo de vocês trocarem uma palavra: o que a empresa faz, o que isso significa para você e, quando possível, quem é a pessoa. Se houver apenas o primeiro nome, as informações da busca só serão usadas quando apontarem para uma única pessoa. Com **Buscar contatos de trabalho** desativado (em Configurações, Segurança), nada é consultado nem pesquisado.

Uma reunião recorrente só recebe um resumo quando há novidades desde a última vez: uma mensagem, notas ou uma promessa. O resumo informa o que é novo, não o que dizia o resumo anterior. Ele chega depois que a reunião anterior termina, no máximo para duas reuniões recorrentes por dia.

Uma reunião só com sua equipe recebe um resumo apenas quando as notas anteriores da mesma série (ou do mesmo título, se você participou de uma delas) deixam algo pendente para você: uma etapa que cabe a você, uma pergunta para você, uma decisão que ainda precisa tomar ou uma promessa que fez. Etapas que só os colegas precisam cumprir não geram um resumo. A The Machine não pesquisa informações sobre seus colegas. Quando possível, o resumo chega na manhã da reunião.

Se não houver nada útil para informar, nenhuma tarefa é criada. Reuniões pessoais e recusadas não geram tarefas. Se uma reunião mudar de horário, a mesma tarefa é mantida no novo horário. Uma tarefa descartada não reaparece, e a tarefa de uma reunião recusada ou cancelada é encerrada automaticamente.

Quando uma atualização altera o conteúdo de um resumo, os resumos abertos de reuniões futuras são reescritos uma vez, com as informações novas. O título, as fontes e o lugar na lista continuam iguais. Um resumo que você alterou, adiou ou encerrou permanece como está. O mesmo acontece com o de uma reunião que começa nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**, a um toque de distância do chat.
