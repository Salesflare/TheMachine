---
title: Calendário
area: calendar
summary: A semana que vem em um só lugar: reuniões, tarefas com vencimento, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 6d364ba0821a501c
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas com vencimento naquele dia e tarefas adiadas no dia em que voltam,
- acompanhamentos do trabalho que você passou adiante,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) de reservas e ingressos encontrados nos seus e-mails.

Uma reunião que está em dois calendários aparece uma só vez. Um calendário compartilhado com você mostra os eventos da outra pessoa em tom apagado, com o primeiro nome dela. Esses eventos nunca geram uma tarefa. Eventos de dia inteiro e de vários dias aparecem como eventos de dia inteiro em cada dia que ocupam. Na Agenda, uma viagem aparece primeiro em cada um dos dias; nas visualizações Semana e Mês, aparece como uma faixa que percorre esses dias, como "Viagem a Lisboa".

Um plano feito em conjunto é uma promessa, marcada como "Com" e o nome da outra pessoa. Uma promessa sobre uma reunião daquele dia com a mesma pessoa aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status dela: **Preparação pronta**, **Preparando** enquanto a The Machine trabalha nela ou **Tarefa**. Uma tarefa que parece concluída (você já respondeu ou a execução encontrou a tarefa concluída) não aparece como **Prazo**.

## Agenda, semana ou mês

- **Agenda** lista cada dia. Role para baixo para ver os dias seguintes ou para cima (ou toque em **Mostrar dias anteriores**) para ver os anteriores. A visualização volta até uma semana antes de você conectar o calendário, e uma linha no início indica a partir de que dia. Quando o [histórico](history.md) estiver disponível, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, mostra três dias.
- **Mês** mostra o mês inteiro. No computador, aparecem até três itens por dia. No celular, aparecem pontos. Toque em um dia para ver a lista de itens.

**Hoje**, ‹ e › na parte de cima permitem navegar pelas semanas ou pelos meses. A visualização escolhida fica salva nesse dispositivo.

Na grade semanal, eventos no mesmo horário ficam lado a lado, sem comprometer a leitura. Os demais aparecem como **+N**. Toque ali para abrir o dia na agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar aqui, como uma reunião de outra pessoa ou com convidados, mostra os detalhes: quando, onde e quem participa. As pessoas que seu Graph conhece, assim como as organizações e os projetos associados à reunião, têm links para as respectivas páginas. Se o convite não informa o nome de alguém, a pessoa aparece com o nome que seu Graph conhece, ou com o endereço dela, se não houver nome.

Em uma reunião com uma tarefa, clique na linha para abrir a reunião e no status (**Tarefa**, **Preparação pronta**) para abrir a tarefa. No celular, abra a reunião e toque na tarefa em **Tarefa**.

**Abrir no Google Calendar** (ou **Abrir no Outlook**) no menu **⋮** no canto superior direito abre a reunião no serviço correspondente. Só visualizar não altera nada.

Uma sala de reunião reservada para uma reunião aparece em Onde, nunca como pessoa nem no seu Graph.

O link de uma reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para entrar.

Os arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**, cada um com um link para o local onde está. Sua Machine guarda apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento de aeroporto chega ao seu e-mail, sua Machine a adiciona a uma viagem. As reservas da mesma jornada ficam em uma só viagem, mesmo que venham de caixas de entrada diferentes: o trem até o aeroporto, os voos, o carro, a hospedagem e a volta. As reservas são agrupadas quando os dias se sobrepõem ou quando uma termina onde a outra começa.

A viagem aparece como uma faixa que percorre os dias. Abra para ver cada reserva em ordem cronológica, com horários, endereço, código da reserva e assento.

Ingressos para shows, partidas, festivais ou conferências criam um evento, um por evento, com o local, o código da reserva, o assento e a quantidade de ingressos. Um segundo pedido para o mesmo evento é adicionado ao mesmo evento. Um ingresso reservado pelo seu e-mail de trabalho é de Trabalho. Nos outros casos, é Pessoal. Ingressos para algo que acontece durante uma viagem são adicionados à viagem.

Se uma viagem ainda não aconteceu, sua Machine informa o que está faltando, como **Nenhuma hospedagem reservada por 2 noites** ou que não há reserva do aeroporto até o hotel. Essas linhas aparecem em tom apagado e com a marcação **Nenhuma reserva**. Se a viagem não tiver nenhuma hospedagem, não aparece nenhuma informação sobre as noites.

- Cada linha informa de onde veio a reserva, como **Do Example Tickets**, e abre o e-mail correspondente.
- Se um e-mail gerou uma tarefa, como pagar os ingressos, **Abrir a tarefa** mostra essa tarefa.
- Se uma reserva for alterada, a linha correspondente é atualizada. Se for cancelada, a linha é removida. Quando todas as reservas são canceladas, a viagem ou o evento também é removido.
- Uma reserva feita para outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

A maioria das confirmações traz os detalhes em um formato que sua Machine consegue ler sem IA. Se não for o caso, como em um e-mail encaminhado ou de um site pequeno de reservas, seu [modelo](model.md) lê o e-mail em segundo plano, alguns de cada vez, e espera quando você está perto do limite de uso. Os e-mails de reserva do ano coberto pelo [histórico](history.md) da sua Machine são lidos em segundo plano quando o histórico estiver disponível.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** é o resumo: decisões e itens de ação. **Transcrição** mostra exatamente o que foi dito, palavra por palavra. Ela começa recolhida, com a duração indicada. **Mostrar** abre a transcrição.

Se as notas ou a transcrição não carregarem, o app tenta de novo por conta própria durante cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada parte tem suas próprias opções **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para um arquivo Markdown ou de texto, **Editar** e **Remover** (toque duas vezes). O conteúdo de uma parte permanece nela. Em uma reunião que você pode alterar, **Notas**, abaixo do formulário, abre as notas.

Quando [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) está conectado, as notas do serviço aparecem em Notas e a transcrição em Transcrição, marcadas como **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola**, **Do Fireflies** ou **Do Notion**. Elas nunca substituem o que você adicionou. Se as duas versões estiverem disponíveis, ambas aparecem.

As notas também podem vir do próprio evento da reunião no calendário, adicionadas depois que ela começou, ou por e-mail do Zoom ou do Gemini. Depois que a reunião termina, a The Machine cria tarefas com base nelas apenas quando há próximos passos claros. Se as mesmas notas chegarem por dois meios, será criada uma só tarefa, com a reunião como origem: "Origem: notas de" seguida da reunião.

Promessas feitas por você durante uma reunião também são consideradas, inclusive as que aparecem nas notas encaminhadas por um colega. Duas situações precisam de confirmação: alguém com quem você nunca tratou dizer que você concordou em fazer um trabalho de graça, reduzir um preço ou fazer um pagamento; e um pedido para enviar algo a um endereço que você nunca usou.

Quando as notas ou a transcrição de uma reunião chegam, a The Machine cria suas próprias notas automaticamente, marcadas como **A The Machine, com contexto**. Elas aparecem ao lado das suas e das notas do app, sem substituí-las.

As notas incluem um resumo curto, as decisões e os itens de ação com a pessoa responsável, no idioma da reunião, além de uma ou duas seções adequadas ao tipo de reunião, como objeções em uma chamada de vendas. Para identificar nomes e cargos corretamente, a The Machine lê a transcrição (ou as notas do app, se não houver transcrição), quem foi convidado conforme seu Graph os conhece, reuniões anteriores com essas pessoas e promessas em aberto.

Os nomes que a transcrição reconheceu errado são escritos como aparecem no seu Graph. Se houver dúvida, isso fica claro: "Dentrion (provavelmente Deltrian)". Pessoas sem nome só recebem um nome quando dá para saber quem são. O cargo ou a organização de alguém mencionados na reunião aparecem em **Pessoas**, e seu Graph aprende essa informação.

**Conferido com a apresentação** lista números, nomes ou fatos mencionados na reunião que são diferentes do que consta em um arquivo compartilhado. A verificação inclui arquivos enviados por e-mail aos convidados perto do horário da reunião e documentos seus relacionados a ela, do [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Os arquivos verificados são identificados pelo nome.

A verificação é feita uma vez por reunião, usando seu modelo de segundo plano mais econômico e respeitando seus limites de uso. Enquanto as notas são criadas, a reunião mostra **Escrevendo as notas…**. Se não for possível criá-las, a opção **Tentar de novo** aparece.

A The Machine também pode adicioná-las. Peça isso em uma tarefa, por exemplo: "adicione esta transcrição à reunião de planejamento de hoje". Uma transcrição vai para Transcrição, e um resumo, para Notas. Uma reunião com notas ou transcrição mostra **Notas** ou **Transcrição** no Calendário.

A The Machine lê as notas e a transcrição para identificar os follow-ups da reunião. Eles são de Trabalho ou Pessoal, conforme a reunião, e só vão para sua equipe se a reunião também for compartilhada com ela.

A reunião abre com esses detalhes onde quer que você a encontre: na linha do tempo, em uma busca de mensagens ou como origem de uma tarefa. **Convite original**, no menu **⋮** no canto superior direito, mostra o convite como chegou. No celular, ele abre em uma tela própria. Toque em **Voltar**, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à tela anterior.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google por aqui. O Outlook e os outros calendários são apenas para consulta. **Novo evento** adiciona um evento (no celular, fica em **+** na barra superior): escolha o calendário, um título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou toque em **Excluir** (toque duas vezes) para apagá-lo.

**Onde** sugere lugares enquanto você digita: primeiro, os que você já usou e os das suas organizações; depois, endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Só as palavras que você digitar são enviadas para a busca. Escolha uma sugestão ou mantenha o texto que escreveu.

Com uma Machine auto-hospedada, você também pode escolher sua própria busca de endereços do Photon ou desativá-la: `place_search` em `config.json`.

**Convidar** adiciona pessoas do seu Graph ou qualquer endereço de e-mail. Essa opção só aparece no seu próprio calendário. As pessoas convidadas aparecem acima do botão, que informa a quantidade: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém recebe convite ou atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar um local de embarque. Ela mostra exatamente o que vai mudar. A alteração só é feita quando você toca em **Adicionar**, **Salvar** ou **Excluir**.

Ainda não há reuniões? Se você não tiver um calendário conectado, **Conecte seu calendário** abre Conexões. Conecte o [Google Calendar](google-calendar.md), o [Calendário do Outlook](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com seu outro calendário

Quando uma reunião de trabalho se sobrepõe a algo do seu calendário pessoal, ou vice-versa, a The Machine cria uma tarefa sobre o evento mais recente. Ela pode criar um rascunho de mensagem curta para mudar o horário ou sugerir que você recuse o convite. Nada é enviado até você aprovar.

Se um evento se sobrepõe a vários outros, é criada uma tarefa só sobre esse evento. Se surgir uma nova sobreposição enquanto a tarefa estiver em aberto, ela é adicionada à tarefa. Depois que a tarefa for concluída ou descartada, só uma reunião criada ou alterada mais tarde fará o conflito aparecer de novo.

Eventos de dia inteiro, com disponibilidade livre ou provisória nunca contam, e cada conflito aparece uma vez. O local de trabalho, o tempo de concentração e o status de ausência do Google também não contam. Um bloqueio na sua agenda que inclui outras reuniões, como um dia no escritório, também não conta. Só as reuniões dentro dele podem entrar em conflito. Já um bloqueio sem outras pessoas e sem reuniões, como um voo, ainda pode entrar em conflito com um evento que inclua outras pessoas.

Uma tarefa de Trabalho só informa que existe um conflito, para que sua equipe nunca veja o evento pessoal. Só você vê com o que ele conflita: os dois primeiros eventos e, depois, a quantidade de outros. Uma tarefa que você não fez nada a respeito é fechada automaticamente quando o conflito está em outra tarefa ou, no fim das contas, não existia.

## Prepare-se para suas reuniões

Antes de uma reunião com pessoas de fora da sua empresa, a The Machine cria uma tarefa: **Preparar para** a reunião. É um resumo breve:

- **Quem:** quem são as pessoas, de acordo com seu Graph, incluindo informações sobre o histórico delas quando disponíveis.
- **Organização:** o que a empresa delas faz, para quem e a que preço, quando isso for relevante para a reunião.
- **Até agora:** o que vocês conversaram, pediram e ofereceram, e em que pé está a situação. Depois da reunião, essas mensagens aparecem como fontes da tarefa.
- **Combinado antes:**, **Alterado desde então:** e **Ainda em aberto:** o que surgiu em reuniões anteriores com as mesmas pessoas. Cada linha indica a reunião ou mensagem de origem.
- **Promessas em aberto:** o que você ou as outras pessoas ainda precisam cumprir, com base nas promessas da sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decidir ou levar:** o que precisa ser decidido ou levado e o que provavelmente será importante para as outras pessoas.

A tarefa chega na manhã de um dia útil: no próprio dia da reunião, se ela for à tarde; caso contrário, no dia útil anterior. Ela é para leitura. Toque em **Feito** quando terminar de ler. Uma promessa ou pergunta que exija alguma ação tem sua própria tarefa.

Pergunte sobre a reunião no chat dela ou adicione o que você sabe. A The Machine responde ou inclui sua informação no resumo, por exemplo em **Decidir ou levar**, e aprende com ela. Nada é enviado a partir do resumo.

**Pratique esta reunião** é uma prévia antecipada, desativada por padrão. Para ativá-la, defina `meeting_practice` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Com a opção ativada, quando um resumo de Trabalho tiver contexto e algo a decidir, escolha **Pratique esta reunião**. Se quiser, adicione um objetivo. Digite ou use o microfone, confira o texto e toque em **Responder**. Uma simulação faz até três perguntas com base no resumo e nas suas respostas. Ela não sabe o que ninguém está pensando. Se houver uma voz local disponível, a simulação pode ler as perguntas em voz alta depois que você usar o microfone.

Quando o [Converse ao vivo](talk-live.md) estiver configurado, escolha **Pratique por voz** para ensaiar em voz alta. A outra parte da simulação começa falando e reage ao que você diz, por até 10 minutos. As falas aparecem como **Simulação**. Nada do que você disser fica salvo no chat da tarefa.

Depois de responder, escolha **Ver feedback** para receber uma oportunidade perdida e uma resposta melhor, quando houver informações suficientes no resumo. A prática usa as configurações do seu modelo e da entrada de voz. Não pode aprovar nada, enviar mensagens, fazer promessas nem ensinar nada à The Machine. Feche a tela para descartar a prática. Para fazer alterações que você quer manter, use o chat normal.

Reuniões anteriores contam quando alguém de fora participa das duas, independentemente do nome da reunião ou do endereço usado. A The Machine lê as notas que sua Machine tem: as suas, as do app de reunião, as que recebeu por e-mail ou, se não houver nenhuma dessas, a transcrição ou as notas do evento no calendário. As notas mais recentes têm mais peso, e um assunto resolvido depois não aparece como pendente.

As notas e mensagens do [Histórico](history.md) também contam, para que o resumo considere reuniões de antes de você começar a usar a The Machine.

Um resumo de Trabalho não lê notas pessoais nem conteúdo da Machine de outra pessoa. O texto fica só com você: um repasse nunca leva o resumo junto, e ele não pode ser enviado para revisão. Se não houver notas, essas seções não aparecem.

A The Machine usa as informações que já estão na sua Machine. Para a primeira reunião com alguém de uma empresa, também lê a página inicial do site da empresa.

A The Machine também faz uma busca rápida na web pelo nome da pessoa e da empresa. Usa sua conta do ChatGPT ou do Claude, consumindo um pouco do plano correspondente. Se você configurar um provedor de busca no OpenClaw, a The Machine usa esse provedor. Se você usar uma chave de API da OpenAI ou outro modelo sem configurar um provedor, nada será pesquisado. Para desativar apenas a busca que usa a conta conectada, defina `meeting_prep_signin_search` como `false` em `config.json`.

Só o nome público da pessoa, o nome da empresa e o site dela são enviados para a busca, nunca suas mensagens. Os resultados vêm com um link e são reutilizados por 30 dias. No ChatGPT, o modelo escolhe o link, e ninguém verifica as informações. Abra o link antes de confiar no que ele diz. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode ter um resumo antes de vocês trocarem uma palavra: o que a empresa faz, o que isso significa para você e, quando disponível, quem é a pessoa. Se você tiver apenas o primeiro nome, a The Machine só usa o resultado da busca quando ele aponta para uma única pessoa. Com **Buscar contatos de trabalho** desativado em Configurações, nenhum dado é consultado nem pesquisado.

Uma reunião recorrente só recebe um resumo quando algo acontece desde a última vez: uma mensagem, notas ou uma promessa. O resumo informa o que há de novo, não repete o conteúdo do resumo anterior. Ele chega depois do horário da reunião anterior e pode chegar para, no máximo, duas reuniões recorrentes por dia.

Uma reunião só com sua equipe recebe um resumo apenas quando as notas anteriores da mesma série (ou com o mesmo título, com pelo menos uma das mesmas pessoas) deixam algo para você: uma tarefa sua em aberto, uma pergunta dirigida a você, uma decisão pendente ou uma promessa sua. Tarefas que só os colegas precisam cumprir não geram um resumo. A The Machine não pesquisa informações sobre seus colegas. Quando possível, o resumo chega na manhã do dia da reunião.

Se não houver nada útil para dizer, nenhuma tarefa é criada. Reuniões pessoais e recusadas não geram tarefas. Se uma reunião mudar de horário, a mesma tarefa é mantida com o novo horário. Uma tarefa descartada não volta, e a tarefa de uma reunião cancelada é fechada automaticamente.

Se uma atualização mudar o conteúdo do resumo, os resumos de reuniões futuras ainda em aberto são reescritos uma vez, com as informações atualizadas. O título, as fontes e a posição na lista permanecem iguais. Um resumo que você alterou, adiou ou fechou não muda. O mesmo vale para reuniões que começam nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**, a um toque de distância do chat.
