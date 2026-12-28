---
title: Calendário
area: calendar
summary: A semana à frente em um só lugar: reuniões, tarefas com prazo, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, dashboard/todos-trips.js, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 7f64182a89928d0b
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas com prazo naquele dia e tarefas adiadas para o dia em que voltam,
- acompanhamentos do trabalho que você repassou,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) das reservas e dos ingressos que chegam por e-mail.

Uma reunião que aparece em dois calendários é exibida uma só vez. Um calendário compartilhado com você mostra os eventos da outra pessoa em tom esmaecido, com o primeiro nome dela. Esses eventos nunca geram uma tarefa. Eventos de dia inteiro ou de vários dias aparecem como eventos de dia inteiro em cada dia que ocupam. Na Agenda, uma viagem aparece primeiro em cada um dos seus dias; na Semana e no Mês, aparece como uma faixa ao longo dos dias, por exemplo, "Viagem a Lisboa".

Um plano feito em conjunto vira uma única promessa, marcada como "Com" e o nome da outra pessoa. Uma promessa sobre uma reunião com essa pessoa no mesmo dia aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status: **Preparação pronta**, **Preparando** enquanto a The Machine trabalha nela, ou **Tarefa**. Uma tarefa que parece concluída (você já respondeu ou a execução encontrou a tarefa concluída) não aparece como **Prazo**.

## Agenda, semana ou mês

- **Agenda** lista cada dia. Role para baixo para ver os próximos dias ou para cima (ou toque em **Mostrar dias anteriores**) para ver os anteriores. Ela volta até uma semana antes de você conectar o calendário, e uma linha no topo informa a partir de que dia. Quando o [histórico](history.md) for carregado, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, mostra três dias.
- **Mês** mostra o mês inteiro. No computador, mostra até três itens por dia; no celular, mostra pontos, e um toque lista os itens daquele dia.

**Hoje**, ‹ e › no topo permitem avançar ou voltar pelas semanas ou pelos meses. A visualização escolhida fica salva nesse dispositivo.

Na grade semanal, eventos no mesmo horário ficam lado a lado e continuam legíveis. Os demais aparecem como **+N**. Toque para abrir aquele dia na agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar aqui, como uma reunião de outra pessoa ou com convidados, mostra os detalhes: quando, onde e quem. Uma pessoa que seu Graph conhece, e as organizações e os projetos da reunião, têm links para suas páginas. Se o convite não informar o nome de alguém, essa pessoa aparece com o nome que seu Graph tem para ela ou, se não houver, com o endereço.

Em uma reunião com uma tarefa, clique na linha para abrir a reunião. O status (**Tarefa**, **Preparação pronta**) abre a tarefa. No celular, abra a reunião e toque na tarefa em **Tarefa**.

**Abrir no Google Calendar** (ou **Abrir no Outlook**) no menu **⋮**, no canto superior direito, abre o item no calendário correspondente. Só visualizar não altera nada.

Uma sala de reunião reservada para uma reunião aparece abaixo do local, nunca como pessoa nem no seu Graph.

Um link de reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para participar.

Os arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**, cada um com um link para o local onde está salvo. Sua Machine guarda só o título e o link, nunca o arquivo.

## Viagens e eventos

Quando uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento no aeroporto chega por e-mail, sua Machine a adiciona a uma viagem. As reservas de um mesmo trajeto ficam em uma única viagem, de qualquer uma das suas caixas de e-mail: o trem até o aeroporto, os voos, o carro, a hospedagem e a volta. As reservas são agrupadas quando as datas se sobrepõem ou quando uma começa onde a outra termina.

A viagem aparece como uma faixa ao longo dos dias. Abra-a para ver cada reserva em ordem cronológica, com horários, endereço, código da reserva e assento.

Ingressos para um show, uma partida, um festival ou uma conferência criam um evento, um por evento, com o local, o código da reserva, o assento e o número de ingressos. Um segundo pedido para o mesmo evento é adicionado ao mesmo evento. Um ingresso reservado na sua caixa de e-mail de trabalho é marcado como Trabalho; caso contrário, é Pessoal. Ingressos para algo que acontece durante uma viagem são adicionados à viagem.

Para uma viagem que ainda vai acontecer, sua Machine informa o que está faltando, como **Nenhuma hospedagem reservada para 2 noites** ou que não há reserva do aeroporto até o hotel. Essas linhas aparecem em tom esmaecido e com a etiqueta **Nenhuma reserva**. Se não houver nenhuma hospedagem na viagem, a página dela só mostra **Nenhuma hospedagem encontrada nos seus e-mails**, já que você pode estar na casa de amigos.

- Cada linha informa de quem veio a reserva, como **Do Example Tickets**, e abre o e-mail correspondente.
- Se o e-mail gerou uma tarefa, como pagar os ingressos, **Abrir a tarefa** mostra essa tarefa.
- Uma reserva alterada atualiza a linha, e uma reserva cancelada é removida. Quando todas as reservas forem canceladas, a viagem ou o evento também é removido.
- Um reembolso atrasado gera uma tarefa própria. Quando ela informa o código de uma reserva da viagem, **Abrir a tarefa** aparece naquela linha.
- Uma reserva para outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

### Sua próxima viagem acima das tarefas

Da semana anterior à viagem até o fim dela, uma linha acima das suas tarefas mostra a viagem: as datas e, em seguida, o voo, trem, ônibus ou balsa de amanhã ou de hoje, com horário e assento. Quando um e-mail altera um horário, por dois dias a linha mostra o horário novo e o antigo.

Se houver hospedagem em algumas noites, mas não em outras, a linha aparece com duas semanas de antecedência e informa quantas são, por exemplo, **1 noite sem hospedagem**. A faixa no Calendário também mostra essa contagem.

Toque na linha para abrir a viagem. **×** oculta a viagem em todos os seus dispositivos. Ela não é uma tarefa e nunca envia uma notificação. Em uma Machine que você mesmo hospeda, `trip_line` em `config.json` ativa esse recurso.

### Como as reservas são lidas

A maioria das confirmações inclui os detalhes em um formato que sua Machine lê sem IA. Quando isso não acontece, como em um e-mail encaminhado ou de um site de reservas pequeno, seu [modelo](model.md) lê o e-mail em segundo plano, aos poucos, e espera quando você está perto do limite de uso. Os e-mails de reservas do ano incluído no [histórico](history.md) que sua Machine mantém são lidos em segundo plano assim que o histórico é carregado.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** são o resumo: decisões e itens de ação. **Transcrição** registra, palavra por palavra, o que foi dito. Ela começa recolhida, com a duração; **Mostrar** abre a transcrição.

Se não carregar, o sistema tenta de novo automaticamente por cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada parte tem seus próprios botões **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para um arquivo Markdown ou de texto, **Editar** e **Remover** (toque duas vezes). O conteúdo de uma parte não vai para a outra. Em uma reunião que você pode alterar, **Notas**, abaixo do formulário, abre as notas.

Com [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) conectado, as notas do serviço aparecem em Notas e a transcrição aparece em Transcrição, com as etiquetas **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola**, **Do Fireflies** ou **Do Notion**. Elas nunca substituem o que você adicionou: quando as duas versões estão disponíveis, ambas aparecem.

As notas também podem chegar no próprio evento da reunião no calendário, adicionadas depois do início, ou por e-mail do Zoom ou do Gemini. Depois que a reunião termina, a The Machine cria tarefas a partir delas somente quando há próximos passos claros. Se as mesmas notas chegarem por dois caminhos, será criada uma única tarefa, com a reunião como fonte: "Fonte: notas de" a reunião.

Promessas feitas a você em uma reunião também são consideradas, inclusive nas notas encaminhadas por um colega. Dois casos precisam de uma confirmação primeiro: alguém com quem você nunca tratou dizer que você concordou com trabalho gratuito, um preço mais baixo ou um pagamento; e um pedido para enviar coisas a um endereço que você nunca usou.

Quando as notas ou a transcrição de uma reunião chegam, a The Machine escreve suas próprias notas automaticamente, marcadas como **A The Machine, com contexto**. Elas aparecem ao lado das suas e das notas do app, sem substituí-las.

Elas incluem um resumo curto, decisões e itens de ação com quem deve realizá-los, no idioma da reunião, além de uma ou duas seções necessárias para aquele tipo de reunião, como objeções em uma chamada de vendas. Para identificar corretamente nomes e funções, a The Machine lê a transcrição (ou as notas do app), quem foi convidado de acordo com o seu Graph, reuniões anteriores com essas pessoas e promessas em aberto.

Os nomes que a transcrição reconheceu incorretamente são escritos como aparecem no seu Graph. Quando não tem certeza, a The Machine avisa: "Dentrion (provavelmente Deltrian)". Uma pessoa sem nome só recebe um nome quando está claro quem é. A função ou a organização de alguém, quando mencionada na reunião, aparece em **Pessoas**, e seu Graph aprende essa informação.

**Conferido com a apresentação** lista números, nomes ou fatos mencionados na reunião que não correspondem ao que diz um arquivo compartilhado. A The Machine confere arquivos enviados por e-mail aos convidados perto do horário da reunião e seus próprios documentos relacionados, de [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Ela informa quais arquivos foram conferidos.

A verificação é feita uma vez por reunião, com o modelo de segundo plano mais barato, dentro dos seus limites de uso. Enquanto as notas são escritas, a reunião mostra **Escrevendo as notas…**. Se não for possível, aparece **Tentar de novo**.

A The Machine também pode adicioná-las. Peça isso em uma tarefa, por exemplo: "adicione esta transcrição à reunião do conselho de hoje". Uma transcrição vai para Transcrição; um resumo, para Notas. No Calendário, uma reunião com notas ou transcrição mostra **Notas** ou **Transcrição**.

A The Machine lê as duas partes para encontrar os follow-ups da reunião. Eles são de Trabalho ou Pessoais, como a reunião, e só vão para sua equipe quando a reunião também for de Trabalho.

Os detalhes da reunião aparecem onde quer que você a encontre: na linha do tempo, em uma busca de mensagens ou como fonte de uma tarefa. **Convite original**, no menu **⋮** no canto superior direito, mostra o convite como chegou. No celular, ele abre em uma tela própria: **Voltar** no canto superior esquerdo ou o botão Voltar do celular leva você de volta à tela anterior.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google aqui. O Outlook e outros calendários são somente para visualização. **Novo evento** adiciona um evento (no celular, fica em **+** na barra superior): escolha o calendário, um título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou **Excluir** (toque duas vezes).

**Onde** sugere lugares enquanto você digita: primeiro, lugares que você já usou e suas organizações; depois, endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Só as palavras que você digita são enviadas para a busca. Escolha uma sugestão ou mantenha o texto que escreveu.

Com uma Machine auto-hospedada, você também pode escolher sua própria busca de endereços Photon ou desativá-la: `place_search` em `config.json`.

**Convidar** adiciona pessoas do seu Graph ou qualquer endereço de e-mail. Essa opção só aparece no seu próprio calendário. As pessoas que receberão um convite aparecem acima do botão, que informa quantas são: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém recebe convite ou atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar uma retirada. Ela mostra exatamente o que vai mudar, e só a opção **Adicionar**, **Salvar** ou **Excluir** confirma a alteração. No seu próprio calendário do Google, ela também pode [convidar pessoas](google-calendar.md#invite-people-from-a-to-do).

Ainda não tem reuniões? Se você não tiver um calendário conectado, **Conecte seu calendário** abre Conexões: conecte o [Google Agenda](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com seu outro calendário

Quando uma reunião de trabalho coincide com algo no seu calendário pessoal, ou vice-versa, a The Machine cria uma tarefa sobre o evento mais recente. Ela pode escrever uma mensagem curta para remarcar ou sugerir que você recuse o convite. Nada é enviado até você aprovar.

Um evento que coincide com vários outros gera uma única tarefa sobre ele. Um novo conflito é adicionado à tarefa enquanto ela estiver em aberto. Depois que ela for concluída ou descartada, só uma reunião criada ou alterada mais tarde fará com que o conflito apareça de novo.

Eventos de dia inteiro, marcados como livre ou provisórios nunca contam, e cada conflito aparece uma vez. O local de trabalho, o horário de concentração e o status "fora do escritório" do Google também não contam. Um bloco criado por você que contém outras reuniões, como um dia no escritório, também não conta: só as reuniões dentro dele podem gerar conflitos. Um bloco sem outras pessoas e sem reuniões, como um voo, ainda pode gerar conflito com um evento que tenha outras pessoas.

Uma tarefa de Trabalho só informa que há um conflito, para que sua equipe nunca veja o evento pessoal. Só você vê com o que ele coincide: os dois primeiros eventos e, depois, quantos mais há. Uma tarefa que você não resolveu é fechada automaticamente quando o conflito está em outra tarefa ou não era um conflito, afinal.

## Preparação para suas reuniões

Antes de uma reunião com pessoas de fora da sua empresa, a The Machine cria uma tarefa: **Preparar para** a reunião. É um briefing curto:

- **Quem:** quem são, de acordo com seu Graph, com informações sobre o histórico delas quando disponíveis.
- **Organização:** o que a empresa faz, para quem e a que preço, quando isso for relevante para a reunião.
- **Até agora:** o que vocês discutiram, pediram e ofereceram, e em que ponto estão. Depois da reunião, essas mensagens aparecem como fontes da tarefa.
- **Combinado antes:**, **Mudou desde então:** e **Ainda em aberto:** o que aconteceu em reuniões anteriores com as mesmas pessoas. Cada linha informa a reunião ou mensagem de origem.
- **Promessas em aberto:** o que você ou a outra pessoa ainda precisa cumprir, com base nas promessas da sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decidir ou levar:** o que precisa ser decidido ou levado e o que provavelmente será importante para as outras pessoas.

Quando novas mensagens sobre a reunião chegam depois, o conteúdo delas aparece no topo em **Mudou desde então:**, e o restante do briefing permanece.

O briefing chega na manhã de um dia útil: no próprio dia da reunião, se ela for à tarde; caso contrário, no dia útil anterior. Ele serve para consulta: marque **Feito** depois de ler. Uma promessa ou pergunta que exija alguma ação tem sua própria tarefa.

Pergunte sobre a reunião no chat dela ou acrescente o que você sabe: a The Machine responde ou inclui sua anotação no briefing, por exemplo, em **Decidir ou levar**, e aprende com ela. Nada é enviado a partir de um briefing.

Reuniões anteriores são consideradas quando há alguém de fora em ambas, não importa o nome da reunião nem o endereço usado. A The Machine lê as notas que sua Machine tem: as suas, as do app de reuniões ou as que o app enviou por e-mail. Se não houver, ela lê a transcrição ou as notas do evento no calendário. As mais recentes têm mais peso, e um assunto resolvido depois não aparece como em aberto.

Notas e mensagens do [Histórico](history.md) também são consideradas, para que o briefing inclua reuniões de antes de você começar a usar a The Machine.

Um briefing de Trabalho não lê notas pessoais nem conteúdo da Machine de outra pessoa. Como você pode ler o briefing em uma tela compartilhada, e-mails da sua caixa de trabalho que geraram apenas tarefas Pessoais também ficam de fora, como uma pergunta sobre fotos para uma festa. O conteúdo fica com você: um repasse nunca o leva junto, e ele não pode ser enviado para revisão. Sem notas, essas linhas não aparecem.

O briefing usa o que já está na sua Machine. Para uma primeira reunião com alguém de uma empresa, também consulta a página inicial do site da empresa.

A The Machine também faz uma busca rápida na web pelo nome da pessoa e pela empresa. Ela usa sua conta do ChatGPT ou do Claude, consumindo um pouco do seu plano. Se você configurou um provedor de busca no OpenClaw, ela usa esse provedor. Sem um provedor, não faz buscas se você estiver usando uma chave de API da OpenAI ou outro modelo. Para desativar apenas a busca feita com a conta conectada, defina `meeting_prep_signin_search` como `false` em `config.json`.

A busca usa somente o nome público da pessoa, o nome da empresa e o site, nunca suas mensagens. Os resultados vêm com um link e são reutilizados por 30 dias. No ChatGPT, o modelo escolhe o link, e nada é verificado: abra-o antes de confiar nas informações. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode ter um briefing antes mesmo de vocês trocarem uma palavra: o que a empresa faz, o que isso significa para você e, quando houver essa informação, quem é a pessoa. Se houver apenas o primeiro nome, a The Machine só mantém o resultado da busca quando ele aponta para uma única pessoa. Com **Buscar contatos de trabalho** desativado (Configurações, Segurança), nada é consultado nem pesquisado.

Uma reunião recorrente só recebe um briefing quando há novidades desde a última: uma mensagem, notas ou uma promessa. O briefing mostra o que há de novo, não o que dizia o briefing anterior. Ele chega depois que o horário da reunião anterior passa, para no máximo duas reuniões recorrentes por dia.

Uma reunião apenas com pessoas da sua equipe só recebe um briefing quando notas anteriores da mesma série (ou do mesmo título, com uma das pessoas presentes) indicam algo pendente para você: uma etapa sua em aberto, uma pergunta para você, uma decisão a tomar ou uma promessa sua. Etapas que só os colegas precisam cumprir não geram um briefing. A The Machine não pesquisa informações sobre seus colegas, e o briefing chega na manhã da reunião, quando possível.

Se não houver nada útil para dizer, não haverá tarefa. Reuniões pessoais ou recusadas não geram tarefas. Se uma reunião mudar de horário, ela mantém a mesma tarefa, no novo horário. Uma tarefa descartada não volta, e a tarefa de uma reunião cancelada é fechada automaticamente.

Quando uma atualização muda o conteúdo de um briefing, os briefings abertos de reuniões futuras são reescritos uma vez, com as novas informações. O título, as fontes e a posição na lista continuam iguais. Um briefing que você alterou, adiou ou fechou não muda, assim como um briefing de uma reunião que começa nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**, a um toque do chat dela.
