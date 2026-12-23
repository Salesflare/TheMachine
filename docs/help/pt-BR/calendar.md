---
title: Calendário
area: calendar
summary: A semana à frente em um só lugar: reuniões, tarefas que vencem, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, machine/meetings/calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, machine/meetings/bookings.py
order: 1
translated: 1c012dc82573c0b0
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas que vencem naquele dia e tarefas adiadas no dia em que voltam,
- acompanhamentos do trabalho que você repassou,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) encontrados nos e-mails de reservas e ingressos.

Uma reunião que aparece em dois calendários é exibida uma só vez. Um calendário compartilhado com você mostra os eventos da outra pessoa em tom suave, com o primeiro nome dela. Esses eventos nunca geram tarefas. Eventos que duram o dia todo ou vários dias aparecem como eventos de dia inteiro em cada dia que abrangem. Na Agenda, uma viagem aparece primeiro em cada um dos dias; na Semana e no Mês, aparece como uma faixa ao longo desses dias, por exemplo, "Viagem a Lisboa".

Um plano combinado é uma única promessa, marcada como "Com" e o nome da outra pessoa. Uma promessa sobre uma reunião naquele dia com a mesma pessoa aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status dela: **Preparação pronta**, **Preparando** enquanto a The Machine trabalha nela ou **Tarefa**. Uma tarefa que parece concluída, porque você já respondeu ou porque uma execução confirmou que foi concluída, não aparece como **Vence**.

## Agenda, semana ou mês

- **Agenda** lista cada dia. Role para baixo para ver os próximos dias ou para cima, ou toque em **Mostrar dias anteriores**, para ver os dias anteriores. Ela volta até uma semana antes de você conectar o calendário e mostra uma linha no topo indicando a partir de qual dia. Quando o [histórico](history.md) for carregado, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, mostra três dias.
- **Mês** mostra o mês inteiro. No computador, aparecem até três itens por dia. No celular, aparecem pontos; toque neles para listar os itens daquele dia.

**Hoje**, ‹ e › no topo permitem navegar pelas semanas ou pelos meses. A visualização escolhida fica salva nesse dispositivo.

Na grade semanal, eventos no mesmo horário ficam lado a lado e continuam legíveis. Os demais aparecem como **+N**. Toque para abrir aquele dia na Agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar aqui, como a de outra pessoa ou uma reunião com convidados, mostra os detalhes: quando, onde e quem. Pessoas conhecidas pelo seu Graph, além das organizações e dos projetos relacionados à reunião, têm links para suas páginas. Se o convite não tiver o nome de alguém, essa pessoa aparece com o nome que seu Graph tem para ela ou, caso não haja um, com o endereço.

Em uma reunião com uma tarefa, a linha abre a reunião, e o status dela (**Tarefa**, **Preparação pronta**) abre a tarefa. No celular, abra a reunião e toque na tarefa abaixo de **Tarefa**.

**Abrir no Google Calendar** (ou **Abrir no Outlook**) no menu **⋮** no canto superior direito abre o evento no serviço correspondente. Só abrir não altera nada.

Uma sala de reunião reservada para uma reunião aparece abaixo do local, nunca como pessoa ou no seu Graph.

O link de uma reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para entrar.

Arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**, cada um com um link para o local onde está. Sua Machine guarda apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando chega ao seu e-mail uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento no aeroporto, sua Machine a adiciona a uma viagem. Reservas da mesma jornada ficam em uma viagem, mesmo que venham de caixas de entrada diferentes: o trem para o aeroporto, os voos, o carro, a hospedagem e o caminho de volta. As reservas são agrupadas quando os dias se sobrepõem ou quando uma começa no dia em que a outra termina.

A viagem aparece como uma faixa ao longo dos dias. Abra-a para ver cada reserva em ordem de horário, com os horários, o endereço, o código da reserva e o assento.

Ingressos para um show, jogo, festival ou conferência criam um evento, um por evento, com o local, o código da reserva, o assento e a quantidade de ingressos. Um segundo pedido para o mesmo evento é adicionado ao evento existente. Um evento reservado pela sua caixa de entrada de trabalho é classificado como Trabalho; caso contrário, é Pessoal. Ingressos para algo que acontece durante uma viagem são adicionados à viagem.

Se ainda houver tempo até a viagem, sua Machine informa o que está faltando, como **Nenhuma hospedagem reservada para 2 noites** ou a falta de uma reserva do aeroporto até o hotel. Essas linhas aparecem em tom suave, com a marcação **Nenhuma reserva**. Se a viagem não tiver nenhuma hospedagem, não aparece nenhuma informação sobre as noites.

- Cada linha informa de onde veio a reserva, como **Do Example Tickets**, e abre o e-mail correspondente.
- Se o e-mail tiver gerado uma tarefa, como pagar os ingressos, **Abrir a tarefa** mostra essa tarefa.
- Uma reserva alterada atualiza a linha. Uma reserva cancelada é removida. Quando todas as reservas são canceladas, a viagem ou o evento também é removido.
- Uma reserva de outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

A maioria das confirmações traz os detalhes em um formato que sua Machine consegue ler sem IA. Para as que não trazem, como e-mails encaminhados ou de sites de reservas pequenos, seu [modelo](model.md) lê o e-mail em segundo plano, alguns de cada vez, e espera quando você está perto do limite de uso. Os e-mails de reservas do ano coberto pelo [histórico](history.md) que sua Machine mantém são lidos em segundo plano quando o histórico é carregado.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** traz o resumo: decisões e ações. **Transcrição** mostra o que foi dito, palavra por palavra. Ela começa recolhida e informa a duração; **Mostrar** abre a transcrição.

Se não carregar, a tentativa é refeita automaticamente por cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada parte tem suas próprias opções **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para um arquivo Markdown ou de texto, **Editar** e **Remover** (toque duas vezes). O conteúdo de uma parte fica nela. Em uma reunião que você pode alterar, **Notas**, abaixo do formulário, abre as notas.

Com [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) conectado, as notas desse serviço aparecem em Notas e a transcrição em Transcrição, com a marcação **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola**, **Do Fireflies** ou **Do Notion**. Elas nunca substituem o que você adicionou: quando há conteúdo nas duas fontes, os dois aparecem.

As notas também podem chegar no próprio evento da reunião no calendário, ser adicionadas depois que a reunião começa ou vir por e-mail do Zoom ou do Gemini. Depois que a reunião termina, a The Machine cria tarefas com base nelas apenas quando há próximos passos claros. Se as mesmas notas chegarem por dois meios, será criada uma única tarefa, com a reunião como origem: "Origem: notas de" seguida da reunião.

Promessas feitas por você em uma reunião também contam, inclusive as registradas em notas encaminhadas por um colega. Duas situações exigem atenção primeiro: alguém com quem você nunca lidou dizer que você concordou em fazer trabalho de graça, baixar um preço ou fazer um pagamento; e um pedido para enviar algo a um endereço que você nunca usou.

Quando as notas ou a transcrição de uma reunião chegam, a The Machine escreve suas próprias notas automaticamente, marcadas como **A The Machine, com contexto**. Elas aparecem ao lado das suas e das notas do app, sem substituí-las.

As notas trazem um resumo curto, decisões e ações com a pessoa responsável, no idioma da reunião, além de uma ou duas seções específicas para aquele tipo de reunião, como objeções em uma ligação de vendas. Para acertar nomes e funções, a The Machine lê a transcrição ou, se não houver uma, as notas do app, quem foi convidado de acordo com seu Graph, reuniões anteriores com essas pessoas e promessas em aberto.

Nomes que a transcrição reconheceu errado são escritos como aparecem no seu Graph. Quando não há certeza, isso fica claro: "Dentrion (provavelmente Deltrian)". Uma pessoa sem nome só recebe um nome quando está claro quem ela é. A profissão ou a organização de alguém mencionada na reunião aparece em **Pessoas**, e seu Graph aprende essa informação.

**Conferido com a apresentação** lista números, nomes ou fatos mencionados na reunião que aparecem de outra forma em um arquivo compartilhado. A The Machine confere arquivos enviados por e-mail aos convidados perto do horário da reunião e seus próprios documentos relacionados a ela, do [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Os nomes dos arquivos conferidos aparecem na lista.

A verificação acontece uma vez por reunião, com seu modelo de segundo plano mais barato e dentro dos limites de uso. Enquanto as notas são escritas, a reunião mostra **Escrevendo as notas…**. Se não for possível escrevê-las, aparece **Tentar de novo**.

Você também pode pedir à The Machine para adicioná-las. Peça no chat de uma tarefa, por exemplo: "adicione esta transcrição à reunião de hoje sobre o quadro". Uma transcrição vai para Transcrição, e um resumo, para Notas. No Calendário, uma reunião com notas mostra **Notas** ou **Transcrição**.

A The Machine lê as duas partes para encontrar follow-ups da reunião. Eles são classificados como Trabalho ou Pessoal, de acordo com a reunião, e só vão para sua equipe quando a reunião também for de trabalho.

A reunião abre com esses detalhes onde quer que você a encontre: em uma linha do tempo, em uma busca de mensagens ou como origem de uma tarefa. **Convite original**, no menu **⋮** no canto superior direito, mostra o convite como chegou. No celular, ele abre em uma tela própria. Toque em **Voltar**, no canto superior esquerdo, ou use o botão Voltar do celular para retornar à tela anterior.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google por aqui. O Outlook e outros calendários permitem apenas visualizar. **Novo evento** adiciona um evento (no celular, a opção fica em **+** na barra superior): escolha o calendário, um título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou **Excluir** para removê-lo (toque duas vezes).

**Onde** sugere lugares conforme você digita: primeiro, os que você já usou e suas organizações; depois, endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Só as palavras que você digitar são enviadas para a busca. Escolha uma sugestão ou mantenha o texto que escreveu.

Com uma Machine auto-hospedada, você também pode escolher seu próprio serviço Photon para buscar endereços ou desativar a busca: `place_search` em `config.json`.

**Convidar** adiciona pessoas do seu Graph ou qualquer endereço de e-mail. Essa opção aparece apenas no seu próprio calendário. As pessoas convidadas aparecem acima do botão, que informa quantas são: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém recebe convite ou atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar um local de retirada. Ela mostra exatamente o que será alterado, e a alteração só acontece quando você toca em **Adicionar**, **Salvar** ou **Excluir**.

Ainda não há reuniões? Se você não tiver um calendário conectado, **Conecte seu calendário** abre Conexões. Conecte o [Google Calendar](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com seu outro calendário

Quando uma reunião de trabalho coincide com algo no seu calendário pessoal, ou vice-versa, a The Machine cria uma tarefa sobre o evento mais recente. Ela pode preparar um recado curto para mudar o horário ou sugerir recusar o convite. Nada é enviado até você aprovar.

Se um evento coincidir com vários outros, será criada uma única tarefa sobre esse evento. Novos conflitos são adicionados enquanto a tarefa estiver em aberto. Depois que ela for concluída ou descartada, só uma reunião criada ou alterada mais tarde fará com que volte.

Eventos de dia inteiro, livres ou provisórios nunca contam, e cada conflito é identificado uma única vez. O local de trabalho, o horário de concentração e o status de ausência do Google também não contam. O mesmo vale para um bloqueio criado por você que inclua outras reuniões, como um dia no escritório: só as reuniões dentro dele podem gerar conflitos. Um bloqueio sem outras pessoas nem reuniões, como um voo, ainda pode gerar conflito com um evento que tenha outras pessoas.

Uma tarefa de Trabalho informa apenas que há um conflito, para que sua equipe nunca veja o evento pessoal. Só você vê com o que ele conflita: os dois primeiros eventos e quantos mais há. Uma tarefa que você não mexeu é fechada automaticamente quando o conflito já está coberto por outra tarefa ou quando se descobre que não havia conflito.

## Preparação para suas reuniões

Antes de uma reunião com pessoas de fora da sua empresa, a The Machine cria uma tarefa: **Preparar para** a reunião. É um resumo curto:

- **Quem:** quem são, de acordo com seu Graph, incluindo informações sobre a trajetória delas quando disponíveis.
- **Organização:** o que a empresa delas faz, para quem e por qual preço, quando isso for relevante para a reunião.
- **Até agora:** o que vocês discutiram, pediram e ofereceram, e em que ponto está. Depois da reunião, essas mensagens aparecem como fontes da tarefa.
- **Combinado antes:**, **Mudou desde então:** e **Ainda em aberto:** o que aconteceu nas reuniões anteriores com as mesmas pessoas. Cada linha indica a reunião ou mensagem de origem.
- **Promessas em aberto:** o que você ou elas ainda precisam cumprir, com base nas promessas na sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decidir ou levar:** o que precisa ser decidido ou levado e o que provavelmente será importante para elas.

A tarefa chega pela manhã em um dia útil: no próprio dia da reunião, se ela for à tarde; caso contrário, no dia útil anterior. Ela serve para consulta: fica marcada como **Feito** quando você a lê. Uma promessa ou pergunta que exija uma ação gera uma tarefa própria.

Pergunte sobre a reunião no chat dela ou adicione o que você sabe. A The Machine responde ou incorpora sua nota ao resumo, por exemplo em **Decidir ou levar**, e aprende com ela. Nada é enviado a partir do resumo.

**Pratique esta reunião** é uma prévia antecipada, desativada até que `meeting_practice` seja ativado no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Quando a opção estiver ativada, escolha **Pratique esta reunião** em um resumo de Trabalho que tenha histórico e algo a resolver. Se quiser, adicione um objetivo. Digite ou use o microfone, confira o texto e toque em **Responder**. Uma simulação faz até três perguntas com base no resumo e nas suas respostas. Ela não sabe o que ninguém está pensando. Se houver uma voz local disponível, ela poderá ler as perguntas em voz alta depois que você usar o microfone.

Quando o [Converse ao vivo](talk-live.md) estiver configurado, escolha **Pratique por voz** para ensaiar falando em voz alta. A outra parte da simulação fala primeiro e reage ao que você diz, por até 10 minutos. As falas dela aparecem como **Simulação**. Nada do que for dito fica salvo no chat da tarefa.

Toque em **Ver feedback** depois de uma resposta para ver uma oportunidade perdida e uma resposta melhor, quando o resumo permitir. A prática usa as configurações do seu modelo e de entrada de voz. Ela não pode aprovar nada, enviar mensagens, fazer promessas ou ensinar a The Machine. Feche para descartar. Use o chat normal para fazer alterações que queira manter.

Reuniões anteriores contam quando há alguém de fora em ambas, independentemente do nome da reunião ou do endereço usado. A The Machine lê as notas que sua Machine tem: as suas, as do app de reuniões, as que foram enviadas por e-mail ou, se não houver, a transcrição ou as notas no evento do calendário. As mais recentes têm mais peso, e um assunto resolvido depois não aparece como pendente.

Notas e mensagens do [Histórico](history.md) também contam. Assim, o resumo pode incluir reuniões anteriores ao início do uso.

Um resumo de Trabalho não lê notas pessoais nem informações da Machine de outra pessoa. O texto fica só com você: não acompanha um repasse e não pode ser enviado para revisão. Sem notas, essas linhas não aparecem.

O resumo usa o que já está na sua Machine. Para uma primeira reunião com alguém de uma empresa, a The Machine também consulta a página inicial do site da empresa.

A The Machine também faz uma busca rápida na web pelo nome da pessoa e da empresa. Ela usa o serviço de busca configurado no OpenClaw ou, se não houver um, o seu próprio login do ChatGPT ou Claude, o que consome um pouco do seu plano. Se você usar uma chave de API da OpenAI ou outro modelo e não tiver um serviço de busca, nada será pesquisado. Para desativar somente as buscas feitas com o login, defina `meeting_prep_signin_search` como `false` em `config.json`.

Só o nome público da pessoa, o nome da empresa e o site são enviados para a busca, nunca suas mensagens. Os resultados vêm acompanhados de um link e são reutilizados por 30 dias. No ChatGPT, o modelo escolhe o link, e ninguém confere o conteúdo. Abra o link antes de confiar no que ele diz. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode ter um resumo antes mesmo de vocês trocarem uma palavra: o que a empresa faz, o que isso significa para você e, quando houver essa informação, quem é a pessoa. Se você souber apenas o primeiro nome, a The Machine só guarda os resultados da busca quando eles apontam para uma única pessoa. Com **Buscar contatos de trabalho** desativado em Configurações, Segurança, nada é consultado ou pesquisado.

Uma reunião recorrente só gera um resumo quando algo aconteceu desde a última vez: uma mensagem, notas ou uma promessa. O resumo informa o que há de novo, não repete o anterior. Ele chega depois que o horário da reunião anterior termina, para no máximo duas reuniões recorrentes por dia.

Uma reunião só com sua equipe tem um resumo apenas quando as notas anteriores da mesma série (ou do mesmo título, com uma pessoa em comum) deixam algo pendente para você: uma ação sua, uma pergunta para você, uma decisão a tomar ou uma promessa que você fez. Ações que cabem apenas aos colegas não geram um resumo. A The Machine não pesquisa sobre seus colegas, e o resumo chega na manhã da reunião, quando possível.

Se não houver nada útil para informar, nenhuma tarefa é criada. Reuniões pessoais ou recusadas não geram tarefas. Se uma reunião mudar de horário, a mesma tarefa é mantida no novo horário. Uma tarefa descartada não volta, e a tarefa de uma reunião cancelada é fechada automaticamente.

Quando uma atualização mudar o conteúdo de um resumo, os resumos de reuniões futuras em aberto são reescritos uma vez, com as novas informações. O título, as fontes e o lugar na lista continuam iguais. Um resumo que você alterou, adiou ou fechou permanece como está. O mesmo vale para um resumo cuja reunião começa nos próximos minutos.

Os detalhes da reunião mostram a tarefa abaixo de **Tarefa**, a um toque do chat dela.
