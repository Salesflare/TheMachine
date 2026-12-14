---
title: Calendário
area: calendar
summary: A semana que vem em um só lugar: reuniões, tarefas que vencem, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 7adc4b04bbed9455
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas que vencem naquele dia e tarefas adiadas para o dia em que voltam,
- acompanhamentos de trabalhos que você passou adiante,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) das reservas e dos ingressos que chegam por e-mail.

Uma reunião que aparece em dois calendários é exibida uma só vez. Um calendário compartilhado com você mostra os eventos da outra pessoa em tom esmaecido e com o primeiro nome dela. Esses eventos nunca geram uma tarefa. Eventos que duram o dia todo ou vários dias aparecem como eventos de dia inteiro em cada dia que ocupam. Na Agenda, uma viagem aparece primeiro em cada um dos dias; na Semana e no Mês, aparece como uma faixa que atravessa esses dias, como "Viagem a Lisboa".

Um plano feito em conjunto vira uma única promessa, marcada como "Com" e com o nome da outra pessoa. Uma promessa sobre uma reunião naquele dia com a mesma pessoa aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status dela: **Preparação pronta**, **Preparando** ou **Tarefa**. Uma tarefa que parece concluída, porque você já respondeu ou porque uma execução identificou que ela foi feita, não aparece como **Vence**.

## Agenda, semana ou mês

- **Agenda** lista cada dia. Role para baixo para ver os próximos dias ou para cima (ou toque em **Mostrar dias anteriores**) para ver os dias anteriores. A Agenda volta até uma semana antes de você conectar o calendário, e uma linha no topo indica a partir de qual dia. Depois que o [histórico](history.md) é carregado, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, são exibidos três dias.
- **Mês** mostra o mês inteiro. No computador, aparecem até três itens por dia; no celular, são exibidos pontos. Toque em um dia para ver a lista de itens.

**Hoje**, ‹ e › no topo permitem navegar pelas semanas ou pelos meses. A visualização escolhida fica salva nesse dispositivo.

Na grade semanal, eventos no mesmo horário ficam lado a lado, mas continuam legíveis. Os demais aparecem como **+N**. Toque para abrir aquele dia na Agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar aqui, como a reunião de outra pessoa ou uma reunião com convidados, mostra os detalhes: quando, onde e quem. As pessoas que sua Graph conhece, as organizações e os projetos da reunião são links para as respectivas páginas. Se o convite não informar o nome de alguém, essa pessoa aparece com o nome que sua Graph tem para ela ou, se não houver um, com o endereço.

**Abrir no Google Calendar** (ou **Abrir no Outlook**) no menu **⋮** no canto superior direito abre o evento nesse serviço. A visualização não altera nada.

Uma sala de reunião reservada para um evento aparece em Onde, nunca como pessoa nem na sua Graph.

Um link de reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para entrar.

Os arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**, cada um com um link para o local onde está. Sua Machine guarda apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento de aeroporto chega por e-mail, sua Machine a adiciona a uma viagem. As reservas de uma mesma jornada ficam em uma viagem, mesmo que cheguem a caixas de e-mail diferentes: o trem até o aeroporto, os voos, o carro, a hospedagem e a volta. As reservas são agrupadas quando os dias se sobrepõem ou quando uma começa no fim da outra.

A viagem aparece como uma faixa que atravessa os dias. Abra-a para ver cada reserva em ordem cronológica, com os horários, o endereço, o código da reserva e o assento.

Ingressos para um show, uma partida, um festival ou uma conferência criam um evento, um por evento, com o local, o código da reserva, o assento e o número de ingressos. Um segundo pedido para o mesmo evento é incluído nele. Um evento reservado na sua caixa de e-mail de trabalho é Trabalho; caso contrário, é Pessoal. Ingressos para algo que acontece durante uma viagem são incluídos na viagem.

Para uma viagem que ainda vai acontecer, sua Machine indica o que está faltando, como **Nenhuma hospedagem reservada por 2 noites** ou a falta de uma reserva para ir do aeroporto ao hotel. Essas linhas aparecem em tom esmaecido e com a etiqueta **Nenhuma reserva**. Uma viagem sem nenhuma hospedagem não mostra informações sobre noites.

- Cada linha indica de quem veio a reserva, como **Do Example Tickets**, e abre o e-mail correspondente.
- Se o e-mail tiver gerado uma tarefa, como pagar pelos ingressos, **Abrir a tarefa** mostra essa tarefa.
- Uma reserva alterada atualiza a linha, e uma reserva cancelada é removida. Quando todas as reservas são canceladas, a viagem ou o evento também é removido.
- Uma reserva para outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

A maioria das confirmações traz os detalhes em um formato que sua Machine consegue ler sem IA. Quando não é o caso, como em um e-mail encaminhado ou em um site de reservas pequeno, seu [modelo](model.md) lê o e-mail em segundo plano, alguns de cada vez, e espera se você estiver perto do limite de uso. Os e-mails de reserva do ano coberto pelo [histórico](history.md) são lidos em segundo plano depois que o histórico é carregado.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** é o resumo: decisões e itens de ação. **Transcrição** registra o que foi dito, palavra por palavra. Ela começa recolhida, com a duração; **Mostrar** abre a transcrição.

Se as notas ou a transcrição não carregarem, o sistema tenta novamente por conta própria por cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada parte tem os próprios botões **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para um arquivo Markdown ou de texto, **Editar** e **Remover** (toque duas vezes). O conteúdo adicionado a uma parte fica nela. Em uma reunião que você pode alterar, **Notas**, abaixo do formulário, abre as notas.

Com [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) ou [Notion](notion.md) conectado, as notas do serviço aparecem em Notas e a transcrição aparece em Transcrição, marcada como **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola** ou **Do Notion**. Elas nunca substituem o que você adicionou: quando há conteúdo dos dois tipos, tudo aparece.

As notas também podem chegar no evento da reunião no próprio calendário, ser adicionadas depois que a reunião começar ou chegar por e-mail do Zoom ou do Gemini. Depois que a reunião termina, The Machine só cria tarefas a partir delas quando há próximos passos claros. Se as mesmas notas chegarem por dois caminhos, elas geram uma única tarefa, cuja origem é a reunião: "Origem: notas da" reunião.

As promessas feitas para você durante uma reunião também são consideradas, inclusive nas notas encaminhadas por um colega. Duas situações passam primeiro por uma verificação: alguém com quem você nunca lidou diz que você concordou com trabalho gratuito, um desconto ou um pagamento; ou alguém pede que você envie algo para um endereço que nunca usou.

Quando as notas ou a transcrição de uma reunião chegam, The Machine escreve as próprias notas automaticamente, marcadas como **A The Machine, com contexto**. Elas aparecem ao lado das suas e das notas do app, sem substituí-las.

As notas têm um resumo curto, decisões e itens de ação com quem vai cuidar deles, no idioma da reunião, além de uma ou duas seções necessárias para aquele tipo de reunião, como objeções em uma conversa de vendas. Para identificar corretamente nomes e cargos, The Machine lê a transcrição (ou as notas do app, se não houver transcrição), quem foi convidado conforme sua Graph os conhece, reuniões anteriores com essas pessoas e promessas em aberto.

Os nomes que a transcrição reconheceu errado são escritos como aparecem na sua Graph. Quando não tem certeza, The Machine avisa: "Dentrion (provavelmente Deltrian)". Quem não é identificado pelo nome só recebe um nome quando está claro quem é. O cargo ou a organização de alguém mencionados na reunião aparecem em **Pessoas**, e sua Graph aprende essas informações.

**Conferido com a apresentação** lista números, nomes ou fatos mencionados na reunião que contradizem o que está em um arquivo compartilhado. A verificação inclui arquivos enviados por e-mail aos convidados perto da data da reunião e seus próprios documentos relacionados a ela, de [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Os nomes dos arquivos verificados são exibidos.

A verificação é feita uma vez por reunião, com seu modelo de segundo plano mais econômico e dentro dos seus limites de uso. Enquanto as notas são escritas, a reunião mostra **Escrevendo as notas…**. Se não for possível criá-las, aparece a opção **Tentar de novo**.

The Machine também pode adicioná-las. Peça isso em uma tarefa, por exemplo: "adicione esta transcrição à reunião do conselho de hoje". Uma transcrição vai para Transcrição; um resumo vai para Notas. No Calendário, uma reunião com essas informações mostra **Notas** ou **Transcrição**.

The Machine lê as duas partes para identificar os follow-ups da reunião. Eles são marcados como Trabalho ou Pessoal, assim como a reunião, e só vão para sua equipe se a reunião também for para ela.

A reunião abre com esses detalhes em qualquer lugar onde você a encontrar: em uma linha do tempo, em uma busca de mensagens ou como origem de uma tarefa. **Convite original**, no menu **⋮** no canto superior direito, mostra o convite como chegou. No celular, ele abre em uma tela própria. Toque em **Voltar** no canto superior esquerdo ou use o botão Voltar do celular para retornar ao lugar onde estava.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google aqui. O Outlook e outros calendários só podem ser visualizados. **Novo evento** adiciona um evento (no celular, fica em **+** na barra superior): escolha o calendário, um título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou **Excluir** para apagá-lo (toque duas vezes).

**Onde** sugere lugares enquanto você digita: primeiro, lugares que você usou antes e suas organizações; depois, endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Apenas as palavras que você digitar são enviadas para a busca. Escolha uma sugestão ou mantenha o texto que escreveu.

**Convidar** adiciona pessoas da sua Graph ou qualquer endereço de e-mail. Essa opção só aparece no seu próprio calendário. As pessoas que receberão um convite aparecem acima do botão, e o botão informa quantas são: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém é convidado nem recebe uma atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar uma busca. Ela mostra exatamente o que vai mudar, e a alteração só acontece quando você toca em **Adicionar**, **Salvar** ou **Excluir**.

Ainda não tem reuniões? Se você não tiver um calendário conectado, **Conecte seu calendário** abre Conexões. Conecte o [Google Calendar](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com seu outro calendário

Quando uma reunião de trabalho coincide com algo no seu calendário pessoal, ou vice-versa, The Machine cria uma tarefa sobre o evento mais recente. Ela pode escrever um recado curto para sugerir outro horário ou oferecer a opção de recusar o convite. Nada é enviado até você aprovar.

Um evento que coincide com vários outros gera uma única tarefa sobre ele. Um novo conflito é incluído nessa tarefa enquanto ela estiver aberta. Depois que a tarefa é concluída ou descartada, só uma reunião criada ou alterada posteriormente faz com que ela apareça de novo.

Eventos de dia inteiro, marcados como livre ou provisórios nunca contam, e cada conflito aparece uma só vez. O local de trabalho, o horário de concentração e a ausência do escritório configurados no Google também não contam. Um bloqueio da sua agenda que inclui outras reuniões, como um dia no escritório, também não conta. Só as reuniões incluídas nele podem gerar conflitos. Já um bloqueio sem outras pessoas e sem reuniões, como um voo, ainda pode coincidir com um evento que tenha outras pessoas.

Uma tarefa de Trabalho só informa que há um conflito, para que sua equipe nunca veja o evento pessoal. Só você vê com o que ele coincide: os dois primeiros itens e, depois, quantos outros há. Uma tarefa sobre a qual você não fez nada é encerrada automaticamente quando o conflito envolve outra tarefa ou quando se descobre que não era um conflito.

## Preparação para suas reuniões

Antes de uma reunião com pessoas de fora da sua empresa, The Machine cria uma tarefa: **Preparar-se para** a reunião. É um briefing curto:

- **Quem:** quem são essas pessoas, de acordo com sua Graph, com informações sobre o histórico delas quando disponíveis.
- **Organização:** o que a empresa delas faz, para quem e a que preço, quando isso for relevante para a reunião.
- **Até agora:** o que vocês conversaram, perguntaram e ofereceram, e em que ponto está. Essas mensagens viram fontes da tarefa depois da reunião.
- **Combinado antes:**, **Mudou desde então:** e **Ainda em aberto:** o que surgiu em reuniões anteriores com as mesmas pessoas, com uma indicação em cada linha da reunião ou mensagem de origem.
- **Promessas em aberto:** o que você ou essas pessoas ainda têm a cumprir, com base nas promessas na sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decisões ou materiais:** o que precisa ser decidido ou levado, e o que provavelmente será importante para as outras pessoas.

O briefing chega na manhã de um dia de trabalho: no próprio dia da reunião, se ela for à tarde; caso contrário, no dia de trabalho anterior. Ele fica disponível para leitura: o status muda para **Feito** quando você o lê. Uma promessa ou pergunta que exija uma ação tem sua própria tarefa.

Pergunte sobre a reunião no chat dela ou adicione o que você sabe. The Machine responde ou incorpora sua observação ao briefing, por exemplo, em **Decisões ou materiais**, e aprende com ela. Nada é enviado a partir de um briefing.

Reuniões anteriores são consideradas quando alguém de fora da empresa participa das duas, independentemente do nome da reunião e do endereço que a pessoa usou. The Machine lê as notas que sua Machine tem: as suas, as do app de reuniões ou as que o app enviou por e-mail. Se não houver notas, lê a transcrição ou as notas no evento do calendário. As notas mais recentes têm mais peso, e um assunto resolvido depois não aparece como em aberto.

Notas e mensagens do [Histórico](history.md) também são consideradas, para que o briefing saiba sobre reuniões anteriores ao início do uso.

Um briefing de trabalho não lê notas pessoais nem informações da Machine de outra pessoa. O conteúdo fica com você: não é incluído em um repasse e não pode ser enviado para revisão. Se não houver notas, essas linhas não aparecem.

O briefing usa o que já está na sua Machine. Para uma primeira reunião com alguém de uma empresa, também lê a página inicial do site da empresa.

The Machine também faz uma busca rápida na web pelo nome da pessoa e da empresa. Usa o provedor de busca configurado no OpenClaw ou, se não houver um, seu login do ChatGPT ou do Claude, o que consome um pouco do seu plano. Se você usar uma chave de API da OpenAI ou outro modelo e não tiver um provedor, nada será pesquisado. Para desativar apenas a busca que usa seu login, defina `meeting_prep_signin_search` como `false` em `config.json`.

A busca usa apenas o nome público da pessoa, o nome da empresa e o site. Suas mensagens nunca são enviadas. Os resultados vêm com um link e são reutilizados por 30 dias. No ChatGPT, o modelo escolhe o link e nada verifica se ele está correto. Abra-o antes de confiar nas informações. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode ter um briefing antes de você trocar uma palavra com a outra pessoa: o que a empresa dela faz, o que isso significa para você e, quando disponível, quem ela é. Se você tiver apenas o primeiro nome, o que a busca encontrar só será usado quando apontar para uma única pessoa. Com **Buscar contatos de trabalho** desativado em Configurações, Segurança, nenhuma informação é pesquisada ou buscada.

Uma reunião recorrente só recebe um briefing quando há alguma novidade desde a última vez: uma mensagem, notas ou uma promessa. O briefing indica o que há de novo, não o que dizia o briefing anterior. Ele chega depois que o horário da reunião anterior termina, para no máximo duas reuniões recorrentes por dia.

Uma reunião apenas com sua equipe só recebe um briefing quando as notas anteriores da mesma série (ou do mesmo título, com alguém que participou de uma delas) deixam algo pendente para você: uma ação sua, uma pergunta para você, uma decisão a tomar ou uma promessa sua. Ações pendentes de colegas, por si só, não geram um briefing. The Machine não pesquisa informações sobre seus colegas, e o briefing chega na manhã do próprio dia da reunião, quando possível.

Se não houver nada útil para dizer, nenhuma tarefa é criada. Reuniões pessoais ou recusadas não recebem briefings. Se uma reunião mudar de horário, a tarefa é mantida no novo horário. Uma tarefa descartada não volta, e a tarefa de uma reunião cancelada é encerrada automaticamente.

Quando uma atualização muda as informações do briefing, briefings abertos de reuniões futuras são atualizados uma vez. O título, as fontes e o lugar na lista continuam iguais. Um briefing que você alterou, adiou ou encerrou não muda. O mesmo vale para um briefing de uma reunião que vai começar nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**, a um toque de distância do chat.
