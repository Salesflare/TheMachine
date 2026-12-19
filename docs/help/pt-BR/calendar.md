---
title: Calendário
area: calendar
summary: A semana que vem em um só lugar: reuniões, tarefas que vencem, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 75a3160ccefb6b3e
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas que vencem naquele dia e tarefas adiadas que voltam a aparecer,
- acompanhamentos do trabalho que você repassou,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) das reservas e dos ingressos que chegam por e-mail.

Uma reunião que aparece em dois calendários é exibida uma só vez. Os eventos de um calendário que alguém compartilhou com você aparecem atenuados, com o primeiro nome da pessoa. Eles nunca geram uma tarefa. Eventos de dia inteiro ou de vários dias aparecem como eventos de dia inteiro em cada dia que ocupam. Na Agenda, uma viagem aparece primeiro em cada um dos dias. Na Semana e no Mês, ela aparece como uma faixa que ocupa esses dias, como “Viagem a Lisboa”.

Um plano combinado é uma só promessa, marcada como “Com” e o nome da outra pessoa. Uma promessa sobre uma reunião daquele dia com a mesma pessoa aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status dela: **Preparação pronta**, **Preparando** ou **Tarefa**. Uma tarefa que parece concluída, porque você já respondeu ou a execução identificou que ela foi concluída, não aparece como **Prazo**.

## Agenda, semana ou mês

- **Agenda** lista cada dia. Role para baixo para ver os próximos dias ou para cima, ou toque em **Mostrar dias anteriores**, para ver os dias anteriores. Ela volta até uma semana antes de você conectar o calendário, e uma linha no topo informa a partir de que dia. Quando o [histórico](history.md) for carregado, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, são exibidos três dias.
- **Mês** mostra o mês inteiro. No computador, aparecem até três itens por dia. No celular, aparecem pontos; toque em um dia para ver a lista.

**Hoje**, ‹ e › no topo permitem navegar pelas semanas ou pelos meses. A visualização escolhida fica salva nesse dispositivo.

Na grade semanal, eventos no mesmo horário ficam lado a lado e continuam fáceis de ler. Os demais aparecem como **+N**. Toque para abrir esse dia na agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar aqui, como a de outra pessoa ou uma reunião com convidados, mostra os detalhes: quando, onde e quem. Pessoas que seu Graph conhece, assim como as organizações e os projetos da reunião, têm links para suas páginas. Se o convite não informar o nome de alguém, essa pessoa aparece com o nome que seu Graph tem para ela ou, se não houver, com o endereço.

**Abrir no Google Calendar** (ou **Abrir no Outlook**), no menu **⋮** no canto superior direito, abre o evento no calendário correspondente. A visualização não altera nada.

Uma sala de reunião reservada para uma reunião aparece em “onde”, nunca como pessoa nem no seu Graph.

O link de uma reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para entrar.

Os arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**, cada um com um link para o local onde está. Sua Machine guarda apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento no aeroporto chega por e-mail, sua Machine a adiciona a uma viagem. As reservas de uma mesma jornada ficam em uma só viagem, mesmo que venham de caixas de e-mail diferentes: o trem até o aeroporto, os voos, o carro, a hospedagem e a volta. As reservas são agrupadas quando os dias se sobrepõem ou quando uma começa no mesmo dia em que a outra termina.

A viagem aparece como uma faixa que ocupa os dias correspondentes. Abra para ver cada reserva em ordem cronológica, com horários, endereço, código da reserva e assento.

Ingressos para um show, uma partida, um festival ou uma conferência criam um evento, um para cada evento, com o local, o código da reserva, o assento e o número de ingressos. Um segundo pedido para o mesmo evento é adicionado ao mesmo evento. Um ingresso reservado pela sua caixa de e-mail de trabalho é marcado como Trabalho. Caso contrário, é Pessoal. Ingressos para algo que acontece durante uma viagem são adicionados à viagem.

Para uma viagem futura, sua Machine informa o que está faltando, como **Nenhuma hospedagem reservada por 2 noites**, ou que não há reserva para ir do aeroporto ao hotel. Essas linhas aparecem atenuadas e marcadas como **Nenhuma reserva**. Se a viagem não tiver nenhuma hospedagem, ela não informa nada sobre as noites.

- Cada linha informa de onde veio a reserva, como **Do Example Tickets**, e abre o e-mail correspondente.
- Se o e-mail gerou uma tarefa, como pagar os ingressos, **Abrir a tarefa** mostra essa tarefa.
- Se uma reserva mudar, a linha correspondente é atualizada. Se for cancelada, a linha desaparece. Quando todas as reservas são canceladas, a viagem ou o evento também desaparece.
- Uma reserva de outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

A maioria das confirmações contém os detalhes em um formato que sua Machine consegue ler sem IA. Quando isso não acontece, como em um e-mail encaminhado ou em um site de reservas pequeno, seu [modelo](model.md) lê o e-mail em segundo plano, alguns de cada vez, e aguarda quando você está perto do limite de uso. Os e-mails de reserva do ano incluído no [histórico](history.md) mantido pela sua Machine são lidos em segundo plano assim que o histórico estiver carregado.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** é o resumo, com decisões e itens de ação. **Transcrição** mostra palavra por palavra o que foi dito. Ela começa recolhida, com a duração; **Mostrar** abre a transcrição.

Se não carregarem, elas tentam carregar de novo automaticamente por cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada parte tem suas próprias opções **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para enviar um arquivo Markdown ou de texto, **Editar** e **Remover** (toque duas vezes). O conteúdo de uma parte fica nela. Em uma reunião que você pode alterar, toque em **Notas** abaixo do formulário para abri-las.

Quando [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) estão conectados, as notas do serviço aparecem em Notas e a transcrição em Transcrição, marcadas como **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola**, **Do Fireflies** ou **Do Notion**. Elas nunca substituem o que você adicionou. Quando as duas versões estão disponíveis, ambas aparecem.

As notas também podem chegar no próprio evento da reunião no calendário, ser adicionadas depois que ela começa ou vir por e-mail do Zoom ou do Gemini. Depois que a reunião termina, a The Machine cria tarefas a partir delas apenas quando há próximos passos claros. Se as mesmas notas chegarem por dois caminhos, será criada uma só tarefa, com a reunião como origem: “Origem: notas da reunião”.

Promessas feitas em uma reunião em seu nome também são consideradas, inclusive nas notas encaminhadas por um colega. Há dois casos que exigem uma verificação: alguém com quem você nunca tratou dizendo que você concordou com trabalho gratuito, um preço menor ou um pagamento; e um pedido para enviar algo para um endereço que você nunca usou.

Quando as notas ou a transcrição de uma reunião chegam, a The Machine escreve suas próprias notas automaticamente, marcadas como **A The Machine, com contexto**. Elas aparecem ao lado das suas e das notas do app, sem substituí-las.

Elas incluem um resumo curto, decisões e itens de ação com as pessoas responsáveis, no idioma da reunião, além de uma ou duas seções que façam sentido para aquele tipo de reunião, como objeções em uma conversa de vendas. Para identificar corretamente nomes e funções, a The Machine lê a transcrição ou, se não houver, as notas do app; quem foi convidado, de acordo com seu Graph; reuniões anteriores com essas pessoas; e promessas em aberto.

Os nomes que a transcrição reconheceu incorretamente são escritos como aparecem no seu Graph. Quando não tem certeza, ela avisa: “Dentrion (provavelmente Deltrian)”. Uma pessoa sem nome só recebe um nome quando é possível identificá-la com clareza. A função ou a organização de alguém mencionada na reunião aparece em **Pessoas**, e seu Graph aprende essa informação.

**Conferido com a apresentação** lista números, nomes ou fatos mencionados na reunião que divergem de um arquivo compartilhado. A verificação considera arquivos enviados por e-mail com os convidados perto do horário da reunião e seus próprios documentos relacionados, do [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Os arquivos verificados são identificados pelo nome.

A verificação é feita uma vez por reunião, usando seu modelo de segundo plano mais econômico e respeitando seus limites de uso. Enquanto as notas são escritas, a reunião mostra **Escrevendo as notas…**. Se não for possível concluir, aparece **Tentar de novo**.

A The Machine também pode adicioná-las. Peça isso em uma tarefa, por exemplo: “adicione esta transcrição à reunião do conselho de hoje”. Uma transcrição vai para Transcrição; um resumo, para Notas. Uma reunião com essas informações mostra **Notas** ou **Transcrição** no Calendário.

A The Machine lê as duas partes para identificar os follow-ups da reunião. Eles são marcados como Trabalho ou Pessoal, de acordo com a reunião, e só são enviados à sua equipe quando a reunião também é.

A reunião é aberta com esses detalhes onde quer que você a encontre: na linha do tempo, em uma busca de mensagens ou como origem de uma tarefa. **Convite original**, no menu **⋮** no canto superior direito, mostra o convite como chegou. No celular, ele abre em uma tela própria. Toque em **Voltar** no canto superior esquerdo ou use o botão Voltar do celular para retornar à tela anterior.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google por aqui. O Outlook e outros calendários só permitem visualizar. **Novo evento** adiciona um evento (no celular, fica em **+** na barra superior): escolha o calendário, o título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou em **Excluir** para apagá-lo (toque duas vezes).

**Onde** sugere lugares enquanto você digita: primeiro, lugares que você já usou e suas organizações; depois, endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Só as palavras que você digitar serão enviadas para a busca. Escolha uma sugestão ou mantenha o texto que escreveu.

**Convidar** adiciona pessoas do seu Graph ou qualquer endereço de e-mail. Essa opção só aparece no seu próprio calendário. As pessoas convidadas aparecem acima do botão, que informa quantas são: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém é convidado nem recebe uma atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar um local de retirada. Ela mostra exatamente o que vai mudar. A alteração só acontece quando você toca em **Adicionar**, **Salvar** ou **Excluir**.

Ainda não tem reuniões? Sem um calendário conectado, **Conecte seu calendário** abre Conexões. Conecte o [Google Calendar](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com seu outro calendário

Quando uma reunião de trabalho coincide com algo do seu calendário pessoal, ou vice-versa, a The Machine cria uma tarefa sobre o evento mais recente. Ela pode escrever uma mensagem curta para sugerir outro horário ou oferecer a opção de recusar o convite. Nada é enviado antes da sua aprovação.

Se um evento coincidir com vários outros, é criada uma só tarefa sobre esse evento. Novos conflitos são adicionados a ela enquanto estiver em aberto. Depois que for concluída ou descartada, ela só volta a aparecer quando uma reunião for criada ou alterada mais tarde.

Eventos de dia inteiro, com disponibilidade marcada como livre ou provisórios nunca contam, e cada conflito aparece uma única vez. O local de trabalho, o período de concentração e o status de ausência do Google também não contam. Um bloqueio criado por você que inclua outras reuniões, como um dia no escritório, também não conta. Só as reuniões dentro dele podem entrar em conflito. Um bloqueio sem outras pessoas nem reuniões, como um voo, ainda pode entrar em conflito com um evento que tenha outras pessoas.

Uma tarefa de Trabalho só informa que há um conflito, para que sua equipe nunca veja o evento pessoal. Só você vê com o que ele coincide: os dois primeiros eventos e, depois, a quantidade de outros. Uma tarefa sobre a qual você não fez nada se fecha automaticamente quando o conflito é com outra tarefa ou quando não deveria ter sido considerado um conflito.

## Prepare-se para suas reuniões

Antes de uma reunião com pessoas de fora da sua empresa, a The Machine cria uma tarefa: **Prepare-se para** a reunião. É um briefing curto:

- **Quem:** quem são essas pessoas, de acordo com seu Graph, com informações sobre o histórico delas quando disponíveis.
- **Organização:** o que a empresa faz, para quem e a que preço, quando isso for relevante para a reunião.
- **Até agora:** o que vocês discutiram, pediram e ofereceram, e em que ponto estão. Depois da reunião, essas mensagens ficam como fontes da tarefa.
- **Combinado antes:**, **O que mudou:** e **Ainda em aberto:** o que surgiu em reuniões anteriores com as mesmas pessoas, com cada linha indicando a reunião ou mensagem de origem.
- **Promessas em aberto:** o que você ou essas pessoas ainda precisam cumprir, com base nas promessas na sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decidir ou levar:** o que precisa ser decidido ou levado e o que provavelmente será importante para essas pessoas.

O briefing chega na manhã de um dia útil: no próprio dia da reunião, se ela acontecer à tarde; caso contrário, no dia útil anterior. Ele serve para consulta. Toque em **Feito** depois de ler. Uma promessa ou pergunta que exija alguma ação tem sua própria tarefa.

Pergunte sobre a reunião no chat dela ou adicione o que você sabe. A The Machine responde ou inclui sua nota no briefing, por exemplo em **Decidir ou levar**, e aprende com ela. Nada é enviado a partir de um briefing.

**Pratique esta reunião** é uma prévia antecipada e fica desativada até `meeting_practice` ativar o recurso no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Quando o recurso estiver ativado, escolha **Pratique esta reunião** quando um briefing de Trabalho incluir informações anteriores e algo a resolver. Se quiser, adicione um objetivo. Digite ou use o microfone, confira o texto e toque em **Responder**. Uma simulação faz até três perguntas com base no briefing e nas suas respostas. Ela não sabe o que ninguém pensa. Se houver uma voz local disponível, ela poderá ler as perguntas em voz alta depois que você usar o microfone.

Quando o [Conversa ao vivo](talk-live.md) estiver configurado, escolha **Pratique por voz** para ensaiar em voz alta. A pessoa simulada fala primeiro e reage ao que você diz, por até 10 minutos. As falas aparecem como **Simulação**. Nada do que for dito fica salvo no chat da tarefa.

Depois de responder, escolha **Ver feedback** para receber uma oportunidade perdida e uma resposta melhor, quando o briefing tiver informações suficientes. O treino usa as configurações do seu modelo e da entrada de voz. Ele não pode aprovar nada, enviar mensagens, fazer promessas nem ensinar a The Machine. Feche para descartar. Use o chat normal para fazer alterações que queira manter.

Reuniões anteriores são consideradas quando há alguém de fora em ambas, independentemente do nome da reunião ou do endereço usado. A The Machine lê as notas que sua Machine tem: as suas, as do app de reuniões ou as que chegaram por e-mail. Se não houver notas, ela lê a transcrição ou as notas do evento no calendário. As notas mais recentes têm mais peso, e um assunto resolvido depois não aparece como em aberto.

Notas e mensagens do [Histórico](history.md) também são consideradas, para que o briefing inclua reuniões anteriores ao início do uso.

Um briefing de trabalho não lê notas pessoais nem informações da Machine de outra pessoa. O texto fica só com você: ele não é levado em um repasse e não pode ser enviado para revisão. Se não houver notas, essas linhas não aparecem.

O briefing usa o que já está na sua Machine. Para uma primeira reunião com alguém de uma empresa, ele também lê a página inicial do site da empresa.

Ele também faz uma breve busca na web pelo nome da pessoa e pela empresa. Usa o provedor de busca configurado no OpenClaw ou, se não houver um, sua conta do ChatGPT ou do Claude, consumindo um pouco do limite desse plano. Sem uma chave da API da OpenAI ou de outro modelo e sem um provedor, nada será pesquisado. Para desativar apenas a busca pela conta conectada, defina `meeting_prep_signin_search` como `false` em `config.json`.

A busca recebe apenas o nome público da pessoa, o nome da empresa e o site, nunca suas mensagens. O resultado vem acompanhado de um link e é reutilizado por 30 dias. No ChatGPT, o modelo escolhe o link e nada verifica as informações. Abra o link antes de confiar no que ele diz. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode ter um briefing antes de vocês trocarem qualquer palavra: o que a empresa faz, o que isso significa para você e, quando essa informação estiver disponível, quem é a pessoa. Se você tiver apenas o primeiro nome, as informações da busca só serão usadas quando apontarem para uma única pessoa. Com **Buscar contatos de trabalho** desativado em Configurações, Segurança, nada será consultado nem pesquisado.

Uma reunião recorrente só recebe um briefing quando há algo novo desde a última vez: uma mensagem, notas ou uma promessa. Ele informa o que há de novo, não repete o briefing anterior. O briefing chega depois que o horário da reunião anterior termina, para no máximo duas reuniões recorrentes por dia.

Uma reunião só com sua equipe recebe um briefing apenas quando as notas anteriores da mesma série, ou do mesmo título com uma das mesmas pessoas, deixam algo pendente para você: uma ação sua, uma pergunta para você, uma decisão a tomar ou uma promessa sua. Ações que cabem apenas a colegas não geram um briefing. A The Machine não pesquisa informações sobre seus colegas, e o briefing chega na manhã da reunião, quando possível.

Se não houver nada útil a dizer, nenhuma tarefa será criada. Reuniões pessoais ou recusadas não geram tarefas. Se uma reunião mudar de horário, ela mantém a mesma tarefa, com o novo horário. Uma tarefa descartada não volta a aparecer, e a tarefa de uma reunião cancelada se fecha automaticamente.

Quando uma atualização muda as informações de um briefing, os briefings de reuniões futuras são reescritos uma vez com as novas informações. O título, as fontes e a posição na lista não mudam. Um briefing que você alterou, adiou ou fechou permanece como está. O mesmo vale para um briefing de uma reunião que começa nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**, a um toque de distância do chat.
