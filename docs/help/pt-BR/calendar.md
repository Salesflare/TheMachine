---
title: Calendário
area: calendar
summary: A semana à frente em um só lugar: reuniões, tarefas que vencem, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 20ceba23bd9a451f
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas que vencem naquele dia e tarefas adiadas no dia em que voltam,
- acompanhamentos de trabalhos que você repassou,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) das suas reservas e dos e-mails com ingressos.

Uma reunião em dois calendários aparece uma só vez. Um calendário que alguém compartilhou com você mostra os eventos dessa pessoa em tom mais apagado, com o primeiro nome dela. Esses eventos nunca geram uma tarefa. Eventos de dia inteiro ou com duração de vários dias aparecem como eventos de dia inteiro em cada dia que ocupam. Em Agenda, uma viagem aparece primeiro em cada um dos seus dias. Em Semana e Mês, aparece como uma faixa que cobre todos os dias, como "Viagem para Lisboa".

Um plano combinado é uma promessa só, marcada com "Com" e o nome da outra pessoa. Uma promessa sobre uma reunião naquele dia com a mesma pessoa aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status: **Preparação pronta**, **Preparando** ou **Tarefa**. Uma tarefa que parece concluída, porque você já respondeu ou porque a execução confirmou que ela foi concluída, não aparece como **Vence**.

## Agenda, semana ou mês

- **Agenda** lista cada dia. Role para baixo para ver dias posteriores ou para cima (ou toque em **Mostrar dias anteriores**) para ver dias anteriores. A visualização volta até uma semana antes de você conectar o calendário, e uma linha no topo indica a partir de que dia. Depois que o [histórico](history.md) for importado, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, mostra três dias.
- **Mês** mostra o mês inteiro. No computador, aparecem até três itens por dia. No celular, aparecem pontos, e tocar neles lista os itens daquele dia.

**Hoje**, ‹ e › no topo permitem navegar pelas semanas ou pelos meses. A visualização escolhida fica salva nesse dispositivo.

Na grade semanal, eventos no mesmo horário ficam lado a lado, sem perder a legibilidade. Os demais aparecem como **+N**. Toque para abrir aquele dia na agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar aqui, como a de outra pessoa ou uma reunião com convidados, mostra os detalhes: quando, onde e quem. Alguém que seu Graph conhece, além das organizações e dos projetos associados à reunião, aparece como link para a respectiva página. Se o convite não informar o nome de alguém, aparece o nome que seu Graph tem para essa pessoa ou, se não houver um, o endereço dela.

**Abrir no Google Calendar** (ou **Abrir no Outlook**) no menu **⋮**, no canto superior direito, abre a reunião no serviço correspondente. Só visualizar não altera nada.

Uma sala de reunião reservada para uma reunião aparece em local, nunca como pessoa ou no seu Graph.

O link de uma reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para participar.

Os arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**, cada um com um link para onde está armazenado. Sua Machine guarda apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento no aeroporto chega por e-mail, sua Machine a adiciona a uma viagem. As reservas de um mesmo trajeto ficam em uma só viagem, de qualquer uma das suas caixas de e-mail: o trem até o aeroporto, os voos, o carro, a hospedagem e o caminho de volta. As reservas são agrupadas quando os dias se sobrepõem ou quando uma começa onde a outra termina.

A viagem aparece como uma faixa que cobre todos os seus dias. Abra-a para ver cada reserva em ordem cronológica, com horários, endereço, código da reserva e assento.

Ingressos para um show, uma partida, um festival ou uma conferência criam um evento, um por evento, com o local, o código da reserva, o assento e a quantidade de ingressos. Um segundo pedido para o mesmo evento é adicionado ao mesmo evento. Um ingresso reservado na sua caixa de e-mail de trabalho é marcado como Trabalho. Caso contrário, é Pessoal. Ingressos para algo que acontece durante uma viagem são adicionados à viagem.

Para uma viagem que ainda vai acontecer, sua Machine indica o que está faltando, como **Nenhuma hospedagem reservada para 2 noites** ou a falta de uma reserva para ir do aeroporto ao hotel. Essas linhas aparecem em tom mais apagado e com a marca **Nenhuma reserva**. Uma viagem sem nenhuma hospedagem não mostra informações sobre noites.

- Cada linha indica de onde veio a reserva, como **De Example Tickets**, e abre o e-mail correspondente.
- Se o e-mail gerou uma tarefa, como pagar os ingressos, **Abrir a tarefa** mostra essa tarefa.
- Uma reserva alterada atualiza a linha correspondente. Uma reserva cancelada é removida. Quando todas as reservas são canceladas, a viagem ou o evento também é removido.
- Uma reserva para outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

A maioria das confirmações traz os detalhes em um formato que sua Machine lê sem IA. Para uma confirmação que não esteja nesse formato, como um e-mail encaminhado ou de um site de reservas pequeno, seu [modelo](model.md) lê o e-mail em segundo plano, alguns de cada vez, e espera quando você está perto do limite de uso. Os e-mails de reserva do ano coberto pelo [histórico](history.md) mantido pela sua Machine são lidos em segundo plano assim que esse histórico é importado.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** é o resumo: decisões e tarefas. **Transcrição** mostra palavra por palavra o que foi dito. Ela começa recolhida e indica a duração. Toque em **Mostrar** para abrir.

Se não carregar, o app tenta de novo automaticamente por cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada parte tem suas próprias opções **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para um arquivo Markdown ou de texto, **Editar** e **Remover** (toque duas vezes). O que você adicionar a uma parte fica nela. Em uma reunião que você pode alterar, a opção **Notas**, abaixo do formulário, abre as notas.

Com [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) conectado, as notas do serviço aparecem em Notas e a transcrição aparece em Transcrição, marcada como **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola**, **Do Fireflies** ou **Do Notion**. Elas nunca substituem o que você adicionou. Se as duas versões estiverem disponíveis, ambas aparecem.

As notas também podem chegar no próprio evento da reunião no calendário, adicionadas depois que ela começou, ou por e-mail do Zoom ou do Gemini. Depois que a reunião termina, The Machine cria tarefas com base nelas apenas para próximos passos claros. Se as mesmas notas chegarem por dois meios, elas geram uma tarefa só, com a reunião como fonte: "Fonte: notas da" reunião.

As promessas feitas para você em uma reunião também contam, inclusive as que aparecem em notas encaminhadas por um colega. Dois casos passam por uma verificação primeiro: alguém com quem você nunca trabalhou dizendo que você concordou com trabalho gratuito, um desconto ou um pagamento; e um pedido para enviar algo a um endereço que você nunca usou.

Quando as notas ou a transcrição de uma reunião chegam, The Machine escreve suas próprias notas automaticamente, marcadas como **A The Machine, com contexto**. Elas aparecem ao lado das suas e das notas do app, sem substituí-las.

As notas incluem um resumo curto, decisões e tarefas com a pessoa responsável, no idioma da reunião, além de uma ou duas seções específicas para aquele tipo de reunião, como objeções em uma chamada de vendas. Para acertar nomes e funções, The Machine lê a transcrição (ou as notas do app, se não houver transcrição), quem foi convidado segundo seu Graph, reuniões anteriores com essas pessoas e promessas em aberto.

Os nomes que a transcrição reconheceu errado são escritos como aparecem no seu Graph. Quando não tem certeza, The Machine informa: "Dentrion (provavelmente Deltrian)". Quem não foi identificado pelo nome recebe um nome apenas quando fica claro quem é. A função ou a organização de alguém mencionada na reunião aparece em **Pessoas**, e seu Graph aprende essa informação.

**Conferido com a apresentação** lista números, nomes ou fatos mencionados na reunião que contradizem o que consta em um arquivo compartilhado. The Machine verifica arquivos enviados por e-mail aos convidados perto da data da reunião e seus próprios documentos relevantes, no [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Os nomes dos arquivos verificados são informados.

A verificação é feita uma vez por reunião, com seu modelo de segundo plano mais barato, dentro dos limites de uso. Enquanto escreve, a reunião mostra **Escrevendo as notas…**. Se não conseguir, aparece a opção **Tentar de novo**.

The Machine também pode adicionar as notas ou a transcrição. Peça isso em uma tarefa, por exemplo: "adicione esta transcrição à reunião de equipe de hoje". Uma transcrição vai para Transcrição e um resumo vai para Notas. Uma reunião que tenha notas ou transcrição mostra **Notas** ou **Transcrição** no Calendário.

The Machine lê as duas partes para encontrar follow-ups da reunião. Eles são marcados como Trabalho ou Pessoal, assim como a reunião, e só vão para sua equipe quando a reunião também vai.

A reunião abre com esses detalhes onde quer que você a encontre: em uma linha do tempo, nos resultados de uma busca de mensagens ou como fonte de uma tarefa. **Convite original**, no menu **⋮** no canto superior direito, mostra o convite como chegou. No celular, ele abre em uma tela própria. Toque em **Voltar**, no canto superior esquerdo, ou use o botão Voltar do celular para retornar ao que estava fazendo.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google por aqui. O Outlook e outros calendários são somente para visualização. **Novo evento** adiciona um evento (no celular, fica em **+** na barra superior): escolha o calendário, um título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou toque em **Excluir** (duas vezes).

**Onde** sugere lugares enquanto você digita: primeiro, lugares que você já usou e suas organizações; depois, endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Só as palavras digitadas são enviadas para a busca. Escolha uma sugestão ou mantenha o texto que escreveu.

**Convidar** adiciona pessoas do seu Graph ou qualquer endereço de e-mail. Essa opção só aparece no seu próprio calendário. As pessoas que receberão o convite aparecem acima do botão, que indica a quantidade: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém recebe convite ou atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar uma retirada. Ela mostra exatamente o que vai mudar, e a mudança só acontece quando você toca em **Adicionar**, **Salvar** ou **Excluir**.

Ainda sem reuniões? Se você não tiver um calendário, **Conecte seu calendário** abre Conexões. Conecte o [Google Calendar](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com seu outro calendário

Quando uma reunião de trabalho coincide com algo no seu calendário pessoal, ou vice-versa, The Machine cria uma tarefa sobre o evento mais recente. Ela pode preparar uma mensagem curta para mudar o horário ou sugerir que você recuse. Nada é enviado antes da sua aprovação.

Um evento que coincide com vários outros gera uma tarefa só, sobre esse evento. Se surgir uma nova sobreposição enquanto a tarefa estiver em aberto, ela é adicionada à mesma tarefa. Depois que a tarefa for concluída ou descartada, só uma reunião criada ou alterada depois fará com que ela volte.

Eventos de dia inteiro, marcados como livre ou provisórios nunca contam, e cada conflito aparece uma vez. O local de trabalho, o horário de concentração e o status de ausência do Google também não contam. Um bloqueio criado por você que contenha outras reuniões, como um dia no escritório, também não conta. Só as reuniões dentro dele podem gerar conflito. Já um bloqueio sem outras pessoas nem reuniões, como um voo, pode entrar em conflito com um evento que tenha outras pessoas.

Uma tarefa de Trabalho só informa que existe um conflito, então sua equipe nunca vê o evento pessoal. Só você vê com o que ele coincide: os dois primeiros eventos e, depois, a quantidade dos demais. Uma tarefa sobre a qual você não fez nada é encerrada automaticamente quando o conflito já está coberto por outra tarefa ou não existia de fato.

## Preparação para suas reuniões

Antes de uma reunião com pessoas de fora da sua empresa, The Machine cria uma tarefa: **Preparar para** a reunião. É um resumo breve:

- **Quem:** quem são as pessoas, segundo seu Graph, com informações sobre o histórico delas quando disponíveis.
- **Organização:** o que a empresa delas faz, para quem e a que preço, quando isso for relevante para a reunião.
- **Até agora:** o que vocês conversaram, pediram e ofereceram, e em que ponto estão. Depois da reunião, essas mensagens aparecem como fontes da tarefa.
- **Combinado antes:**, **Mudou desde então:** e **Ainda em aberto:** o que aconteceu em reuniões anteriores com as mesmas pessoas, com cada linha indicando a reunião ou mensagem de origem.
- **Promessas em aberto:** o que você ou elas ainda precisam fazer, com base nas promessas da sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decidir ou levar:** o que precisa ser decidido ou levado, e o que provavelmente será importante para elas.

A tarefa chega na manhã de um dia útil: no próprio dia da reunião, se ela acontecer à tarde; caso contrário, no dia útil anterior. Ela serve para consulta. Quando você terminar de ler, marque **Feito**. Uma promessa ou pergunta que exija uma ação gera sua própria tarefa.

Pergunte sobre a reunião no chat dela ou adicione o que você sabe. The Machine responde ou incorpora sua nota ao resumo, por exemplo em **Decidir ou levar**, e aprende com ela. Nada é enviado a partir do resumo.

Reuniões anteriores contam quando incluem alguém de fora, independentemente do nome da reunião ou do endereço usado pela pessoa. The Machine lê as notas disponíveis na sua Machine: as suas, as do app de reuniões, as enviadas por e-mail ou, se não houver outras, a transcrição ou as notas do evento no calendário. As notas mais recentes têm mais peso, e um assunto resolvido depois não aparece como em aberto.

Notas e mensagens do [Histórico](history.md) também contam, para que o resumo inclua reuniões de antes de você começar a usar o app.

Um resumo de trabalho não lê notas pessoais nem informações da Machine de outra pessoa. O texto fica só com você: não é incluído em um repasse nem pode ser enviado para revisão. Se não houver notas, essas linhas não aparecem.

O resumo usa as informações que já estão na sua Machine. Para a primeira reunião com alguém de uma empresa, também consulta a página inicial do site da empresa.

The Machine também faz uma busca rápida na web pelo nome da pessoa e pela empresa. Usa o provedor de busca configurado no OpenClaw ou, se não houver, seu login do ChatGPT ou Claude, que consome uma pequena parte do seu plano. Sem um provedor e sem uma chave de API da OpenAI ou de outro modelo, nada é pesquisado. Para desativar apenas a busca que usa seu login, defina `meeting_prep_signin_search` como `false` em `config.json`.

Só o nome público da pessoa, o nome da empresa e o site são enviados para a busca, nunca suas mensagens. Os resultados vêm com um link e são reutilizados por 30 dias. No ChatGPT, o modelo escolhe o nome do link, e ninguém confere se está correto. Abra o link antes de confiar no conteúdo. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou já pode ter um resumo antes mesmo de vocês trocarem uma palavra: o que a empresa faz, o que isso significa para você e, quando essa informação estiver disponível, quem é a pessoa. Se você só tiver o primeiro nome, The Machine só mantém o resultado da busca quando ele apontar para uma única pessoa. Com **Buscar contatos de trabalho** desativado (Configurações, Segurança), nada é pesquisado nem consultado.

Uma reunião recorrente só gera um resumo quando há novidades desde a última vez: uma mensagem, notas ou uma promessa. O resumo indica o que mudou, não o que o resumo anterior dizia. Ele chega depois que o horário da reunião anterior termina, para no máximo duas reuniões recorrentes por dia.

Uma reunião só com sua própria equipe só tem um resumo quando as notas anteriores da mesma série (ou do mesmo título, com pelo menos uma das pessoas presentes) deixam algo para você fazer: uma tarefa sua em aberto, uma pergunta para você, uma decisão a tomar ou uma promessa sua. Tarefas que só colegas precisam cumprir não geram um resumo. The Machine não pesquisa informações sobre seus colegas, e o resumo chega na manhã da reunião, quando possível.

Se não houver nada útil a dizer, não há tarefa. Reuniões pessoais ou recusadas não geram tarefas. Se uma reunião mudar de horário, a tarefa continua sendo a mesma, no novo horário. Uma tarefa descartada não volta, e a tarefa de uma reunião cancelada é encerrada automaticamente.

Quando uma atualização muda o conteúdo de um resumo, resumos abertos de reuniões futuras são reescritos uma vez com as novas informações. O título, as fontes e o lugar na lista continuam iguais. Um resumo que você alterou, adiou ou encerrou não muda. O mesmo vale para uma reunião que vai começar nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**, a um toque de distância do chat.
