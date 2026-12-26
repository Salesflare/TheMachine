---
title: Calendário
area: calendar
summary: A semana à frente em um só lugar: reuniões, tarefas que vencem, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 7157c7ccb8e64e7f
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas que vencem naquele dia e tarefas adiadas para o dia em que voltam,
- acompanhamentos do trabalho que você passou adiante,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) das reservas e dos ingressos que chegam por e-mail.

Uma reunião que aparece em dois calendários é exibida uma só vez. Um calendário compartilhado com você mostra os eventos da outra pessoa em uma cor mais discreta, com o primeiro nome dela. Esses eventos nunca geram tarefas. Eventos que duram o dia todo ou vários dias aparecem como eventos de dia inteiro em cada dia que abrangem. Na Agenda, uma viagem aparece primeiro em cada um dos seus dias. Na Semana e no Mês, aparece como uma faixa que atravessa esses dias, como "Viagem a Lisboa".

Um plano feito em conjunto é uma única promessa, marcada como "Com" e com o nome da outra pessoa. Uma promessa sobre uma reunião naquele dia com a mesma pessoa aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status dela: **Preparação pronta**, **Preparando** enquanto a The Machine trabalha nela, ou **Tarefa**. Uma tarefa que parece concluída, porque você já respondeu ou porque a execução a identificou como concluída, não aparece como **Vence**.

## Agenda, semana ou mês

- **Agenda** lista cada dia. Role para baixo para ver os dias seguintes ou para cima, ou toque em **Mostrar dias anteriores**, para ver os anteriores. A Agenda volta até uma semana antes de você conectar o calendário, e uma linha no topo informa a partir de que dia. Depois que o [histórico](history.md) é carregado, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, são exibidos três dias.
- **Mês** mostra o mês inteiro. No computador, aparecem até três itens por dia. No celular, aparecem pontos, e tocar em um dia lista os itens dele.

**Hoje**, ‹ e › no topo permitem navegar pelas semanas ou pelos meses. A visualização escolhida fica salva nesse dispositivo.

Na grade semanal, eventos no mesmo horário aparecem lado a lado, sem perder a legibilidade. Os demais aparecem como **+N**. Toque para abrir aquele dia na Agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar aqui, como a de outra pessoa ou uma com convidados, mostra os detalhes: quando, onde e quem. Uma pessoa que sua Graph conhece, as organizações e os projetos da reunião têm links para suas páginas. Se o convite não informar o nome de alguém, a pessoa aparece com o nome que sua Graph tem para ela ou, se não houver, com o endereço.

Em uma reunião com uma tarefa, clicar na linha abre a reunião. O status dela (**Tarefa**, **Preparação pronta**) abre a tarefa. No celular, abra a reunião e toque na tarefa em **Tarefa**.

**Abrir no Google Calendar** (ou **Abrir no Outlook**) no menu **⋮** no canto superior direito abre o evento nesse serviço. Só visualizar não altera nada.

Uma sala de reunião reservada para uma reunião aparece abaixo do local, nunca como pessoa ou na sua Graph.

Um link de reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para participar.

Os arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**, cada um com um link para o local onde está. Sua Machine guarda apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento no aeroporto chega por e-mail, sua Machine a adiciona a uma viagem. As reservas de uma mesma jornada ficam em uma viagem, de qualquer uma das suas caixas de e-mail: o trem até o aeroporto, os voos, o carro, a hospedagem e a volta. As reservas são agrupadas quando as datas se sobrepõem ou quando uma termina onde a outra começa.

A viagem aparece como uma faixa que atravessa seus dias. Abra-a para ver cada reserva em ordem cronológica, com horários, endereço, código da reserva e assento.

Ingressos para um show, uma partida, um festival ou uma conferência criam um evento, um por evento, com o local, o código da reserva, o assento e o número de ingressos. Um segundo pedido para o mesmo evento é adicionado ao evento existente. Um evento reservado na sua caixa de e-mail de trabalho é classificado como Trabalho. Caso contrário, é Pessoal. Ingressos para algo que acontece durante uma viagem são adicionados à viagem.

Para uma viagem futura, sua Machine avisa o que está faltando, como **Nenhuma hospedagem reservada para 2 noites** ou nenhuma reserva do aeroporto até o hotel. Essas linhas aparecem em uma cor mais discreta e com a etiqueta **Nenhuma reserva**. Uma viagem sem nenhuma hospedagem não mostra avisos sobre noites.

- Cada linha informa de onde veio a reserva, como **Do Example Tickets**, e abre o e-mail correspondente.
- Se uma tarefa veio do e-mail, como pagar os ingressos, **Abrir a tarefa** mostra essa tarefa.
- Uma reserva alterada atualiza a linha, e uma reserva cancelada é removida. Quando todas as reservas são canceladas, a viagem ou o evento também é removido.
- Uma reserva para outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

A maioria das confirmações traz os detalhes em um formato que sua Machine consegue ler sem IA. Se uma confirmação não estiver nesse formato, como um e-mail encaminhado ou de um site de reservas pequeno, seu [modelo](model.md) lê o e-mail em segundo plano, alguns de cada vez, e espera quando você está perto do limite de uso. Os e-mails de reserva do ano de [histórico](history.md) que sua Machine guarda são lidos em segundo plano depois que esse histórico é carregado.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** é o resumo: decisões e itens de ação. **Transcrição** é o que foi dito, palavra por palavra. Ela começa recolhida, com a duração; **Mostrar** abre a transcrição.

Se não carregarem, a The Machine tenta de novo automaticamente por cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada parte tem suas próprias opções **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para um arquivo Markdown ou de texto, **Editar** e **Remover** (toque duas vezes). O conteúdo de uma parte fica nela. Em uma reunião que você pode alterar, **Notas** abaixo do formulário abre as notas.

Quando [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) está conectado, as notas do serviço aparecem em Notas e a transcrição aparece em Transcrição, identificadas como **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola**, **Do Fireflies** ou **Do Notion**. Elas nunca substituem o que você adicionou. Quando há conteúdo dos dois tipos, os dois aparecem.

As notas também podem chegar no próprio evento da reunião no calendário, adicionadas depois que a reunião começou, ou por e-mail do Zoom ou do Gemini. Depois que a reunião termina, a The Machine cria tarefas a partir delas apenas para próximos passos claros. Se as mesmas notas chegam por dois meios, é criada uma única tarefa, com a reunião como origem: "Origem: notas da" reunião.

Promessas feitas por você em uma reunião também são consideradas, inclusive nas notas encaminhadas por um colega. Duas situações precisam ser conferidas primeiro: alguém com quem você nunca tratou dizer que você concordou com trabalho gratuito, um preço mais baixo ou um pagamento; e um pedido para enviar coisas a um endereço que você nunca usou.

Quando chegam as notas ou a transcrição de uma reunião, a The Machine escreve suas próprias notas automaticamente, identificadas como **A The Machine, com contexto**. Elas aparecem ao lado das suas e das notas do app, sem substituí-las.

Elas incluem um resumo curto, decisões e itens de ação com quem vai cuidar de cada um, no idioma da reunião, além de uma ou duas seções específicas para aquele tipo de reunião, como objeções em uma reunião de vendas. Para acertar nomes e cargos, a The Machine lê a transcrição ou, se não houver, as notas do app; quem foi convidado, de acordo com sua Graph; reuniões anteriores com essas pessoas; e promessas em aberto.

Os nomes que foram transcritos incorretamente aparecem como estão na sua Graph. Quando não tem certeza, a The Machine avisa: "Dentrion (provavelmente Deltrian)". Pessoas sem nome só recebem um nome quando dá para identificá-las com clareza. O cargo ou a organização de alguém mencionados na reunião aparecem em **Pessoas**, e sua Graph aprende essa informação.

**Conferido com a apresentação** lista números, nomes ou fatos mencionados na reunião que diferem do que consta em um arquivo compartilhado. A The Machine verifica arquivos enviados por e-mail aos convidados perto do horário da reunião e seus próprios documentos relacionados, de [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Os arquivos conferidos são identificados.

A verificação é feita uma vez por reunião, com seu modelo de segundo plano mais econômico e dentro dos limites de uso. Enquanto escreve, a reunião mostra **Escrevendo as notas…**. Se não conseguir, aparece **Tentar de novo**.

A The Machine também pode adicionar notas e transcrições. Peça isso em uma tarefa, por exemplo: "adicione esta transcrição à reunião de hoje do conselho". Uma transcrição vai para Transcrição e um resumo vai para Notas. Uma reunião com notas ou transcrição mostra **Notas** ou **Transcrição** no Calendário.

A The Machine lê as duas partes para identificar os acompanhamentos da reunião. Eles são classificados como Trabalho ou Pessoal, assim como a reunião, e só vão para sua equipe quando a reunião também for de trabalho.

Uma reunião abre com esses detalhes onde quer que você a encontre: em uma linha do tempo, em uma busca de mensagens ou como origem de uma tarefa. **Convite original** no menu **⋮** no canto superior direito mostra o convite como chegou. No celular, ele abre em uma tela própria. Toque em **Voltar** no canto superior esquerdo ou use o botão de voltar do celular para retornar à tela anterior.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google aqui. O Outlook e outros calendários são apenas para visualização. **Novo evento** adiciona um evento (no celular, fica em **+** na barra superior): escolha o calendário, um título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou **Excluir** (toque duas vezes).

**Onde** sugere lugares enquanto você digita: primeiro, os lugares que você já usou e suas organizações; depois, endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Só as palavras que você digitar serão enviadas para a busca. Escolha uma sugestão ou mantenha o texto que escreveu.

Com uma Machine auto-hospedada, você também pode escolher sua própria busca de endereços do Photon ou desativá-la: `place_search` em `config.json`.

**Convidar** adiciona pessoas da sua Graph ou qualquer endereço de e-mail. Essa opção só aparece no seu próprio calendário. As pessoas que receberão um convite aparecem acima do botão, que informa quantas são: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém recebe convite ou atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar uma retirada. Ela mostra exatamente o que será alterado. A alteração só acontece quando você toca em **Adicionar**, **Salvar** ou **Excluir**.

Ainda não há reuniões? Se você não tem um calendário conectado, **Conecte seu calendário** abre Conexões. Conecte o [Google Calendar](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com seu outro calendário

Quando uma reunião de trabalho coincide com algo no seu calendário pessoal, ou vice-versa, a The Machine cria uma tarefa sobre o evento mais recente. Ela pode preparar uma mensagem curta para mudar o horário ou sugerir que você recuse. Nada é enviado até você aprovar.

Se um evento coincide com vários outros, é criada uma única tarefa sobre esse evento. Novos conflitos são adicionados a ela enquanto estiver em aberto. Depois que for concluída ou descartada, só uma reunião criada ou alterada mais tarde fará com que ela volte.

Eventos de dia inteiro, com disponibilidade livre ou provisória nunca contam, e cada conflito é identificado uma vez. O local de trabalho, o horário de concentração e o aviso de ausência do Google também não contam. Um bloqueio criado por você que inclui outras reuniões, como um dia no escritório, também não conta: só as reuniões dentro dele podem gerar conflitos. Um bloqueio sem outras pessoas e sem reuniões, como um voo, ainda pode gerar conflito com um evento que tenha outras pessoas.

Uma tarefa de Trabalho só informa que há um conflito, para que sua equipe nunca veja o evento pessoal. Só você vê com o que ele coincide: os dois primeiros eventos e quantos outros há. Uma tarefa sobre a qual você não fez nada é encerrada automaticamente quando o conflito envolve outra tarefa ou quando não havia conflito.

## Prepare-se para as reuniões

Antes de uma reunião com pessoas de fora da sua empresa, a The Machine cria uma tarefa: **Preparar para** a reunião. É um resumo breve:

- **Quem:** quem são, de acordo com sua Graph, com informações sobre o histórico delas quando disponíveis.
- **Organização:** o que a empresa delas faz, para quem e a que preço, quando isso for importante para a reunião.
- **Até agora:** o que vocês discutiram, pediram e ofereceram, e em que ponto estão. Essas mensagens são as fontes da tarefa depois da reunião.
- **Combinado antes:**, **Alterado desde então:** e **Ainda em aberto:** o que aconteceu em reuniões anteriores com as mesmas pessoas, cada linha com a reunião ou mensagem de origem.
- **Promessas em aberto:** o que você ou elas ainda precisam cumprir, com base nas promessas na sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decidir ou levar:** o que precisa ser decidido ou levado e o que provavelmente será importante para elas.

A tarefa chega na manhã de um dia útil: no próprio dia da reunião se ela for à tarde, ou no dia útil anterior. Ela fica disponível para leitura. Quando você terminar de ler, marque como **Feito**. Uma promessa ou pergunta que exija ação tem sua própria tarefa.

Pergunte sobre a reunião no chat dela ou adicione o que você sabe. A The Machine responde ou incorpora sua nota ao resumo, por exemplo, em **Decidir ou levar**, e aprende com ela. Nada é enviado a partir do resumo.

**Pratique esta reunião** é uma prévia antecipada, desativada até que `meeting_practice` seja ativado no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Quando essa opção estiver ativada, escolha **Pratique esta reunião** se um resumo de Trabalho incluir histórico e algum assunto a resolver. Se quiser, adicione um objetivo. Digite ou use o microfone, confira as palavras e toque em **Responder**. Uma simulação faz até três perguntas com base no resumo e nas suas respostas. Ela não sabe o que ninguém pensa. Se houver uma voz local disponível, ela poderá ler as perguntas em voz alta depois que você usar o microfone.

Uma reunião sobre a qual você acabou de enviar um e-mail muitas vezes já tem uma tarefa e, nesse caso, não recebe um resumo. **Pratique esta reunião** aparece nessa tarefa até o início da reunião e usa as informações da tarefa e das mensagens dela.

Quando o [Converse ao vivo](talk-live.md) estiver configurado, escolha **Pratique por voz** para ensaiar em voz alta. A outra parte da simulação fala primeiro e reage ao que você diz, por até 10 minutos. As falas dela aparecem como **Simulação**. Nada do que for dito fica salvo no chat da tarefa.

Depois de responder, escolha **Ver feedback** para receber uma oportunidade perdida e uma resposta melhor, quando o resumo permitir. A prática usa as configurações do seu modelo e da entrada de voz. Ela não pode aprovar nada, enviar mensagens, fazer promessas ou ensinar a The Machine. Feche para descartar a simulação. Use o chat normal para fazer alterações que você queira manter.

Reuniões anteriores são consideradas quando alguém de fora participa de ambas, não importa o nome da reunião nem o endereço usado. A The Machine lê as notas que sua Machine tem: as suas, as do app de reunião, as enviadas por e-mail ou, se não houver, a transcrição ou as notas do evento no calendário. As mais recentes têm mais peso, e um assunto resolvido depois não aparece como em aberto.

Notas e mensagens do [Histórico](history.md) também são consideradas, para que o resumo inclua reuniões de antes de você começar a usar a The Machine.

Um resumo de Trabalho não lê notas pessoais nem conteúdo da Machine de outra pessoa. O texto fica com você: um repasse nunca o leva junto, e ele não pode ser enviado para revisão. Se não houver notas, essas linhas não aparecem.

O resumo usa o que já está na sua Machine. Para uma primeira reunião com alguém de uma empresa, a The Machine também consulta a página inicial do site da empresa.

A The Machine também faz uma busca breve na web pelo nome e pela empresa da pessoa. Ela usa seu login do ChatGPT ou Claude, consumindo um pouco do seu plano. Se você configurar um provedor de busca no OpenClaw, ela usa esse provedor. Sem um provedor e com uma chave de API da OpenAI ou outro modelo, nada é pesquisado. Para desativar apenas a busca feita com o login, defina `meeting_prep_signin_search` como `false` em `config.json`.

Só o nome público da pessoa, o nome da empresa e o site são enviados para a busca, nunca suas mensagens. Os resultados vêm com um link e são reutilizados por 30 dias. No ChatGPT, o modelo informa o link, mas nada verifica o conteúdo. Abra o link antes de confiar no que ele diz. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode receber um resumo antes de vocês trocarem uma palavra: o que a empresa faz, o que isso significa para você e, quando disponível, quem é a pessoa. Se você só tiver o primeiro nome, as informações encontradas na busca só serão usadas quando apontarem para uma única pessoa. Com **Buscar contatos de trabalho** desativado em Configurações, Segurança, nada será consultado nem pesquisado.

Uma reunião recorrente só recebe um resumo quando houver novidades desde a última vez: uma mensagem, notas ou uma promessa. O resumo diz o que há de novo, não repete o que dizia o último. Ele chega depois que a reunião anterior termina, para no máximo duas reuniões recorrentes por dia.

Uma reunião só com sua equipe recebe um resumo apenas quando as notas anteriores da mesma série, ou do mesmo título com alguém da série, indicarem algo pendente para você: uma tarefa sua em aberto, uma pergunta para você, uma decisão a tomar ou uma promessa que você fez. Tarefas que só os colegas precisam cumprir não geram um resumo. A The Machine não pesquisa informações sobre seus colegas, e o resumo chega na manhã da reunião, quando possível.

Se não houver nada útil a dizer, nenhuma tarefa é criada. Reuniões pessoais ou recusadas não recebem tarefas. Uma reunião que muda de horário mantém a mesma tarefa no novo horário. Uma tarefa descartada não volta, e a tarefa de uma reunião cancelada é encerrada automaticamente.

Quando uma atualização muda o conteúdo de um resumo, os resumos abertos de reuniões futuras são atualizados uma vez. O título, as fontes e o lugar na lista não mudam. Um resumo que você alterou, adiou ou encerrou continua como está. O mesmo vale para reuniões que começam nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**, a um toque do chat.
