---
title: Calendário
area: calendar
summary: A semana que vem em um só lugar: reuniões, tarefas com prazo, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: f5880a11037237d0
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas com prazo para aquele dia e tarefas adiadas para o dia em que voltam,
- acompanhamentos do trabalho que você repassou,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) das reservas e dos ingressos que chegam por e-mail.

Uma reunião em dois calendários aparece uma vez. Um calendário compartilhado com você mostra os eventos da outra pessoa em tom mais suave, com o primeiro nome dela. Esses eventos nunca geram uma tarefa. Eventos de dia inteiro e de vários dias aparecem como eventos de dia inteiro em cada dia que ocupam. Na Agenda, uma viagem aparece primeiro em cada um dos seus dias. Na Semana e no Mês, aparece como uma faixa ao longo dos dias, como “Viagem a Lisboa”.

Um plano combinado é uma única promessa, marcada como “Com” e com o nome da outra pessoa. Uma promessa sobre uma reunião naquele dia com a mesma pessoa aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra: **Preparação pronta**, **Preparando** enquanto a The Machine trabalha nela, ou **Tarefa**. Uma tarefa que parece concluída, porque você já respondeu ou porque a execução encontrou a tarefa concluída, não aparece como **Vence**.

## Agenda, semana ou mês

- **Agenda** lista cada dia. Role para baixo para ver os próximos dias ou para cima, ou toque em **Mostrar dias anteriores**, para ver os dias anteriores. Ela volta até uma semana antes de você conectar o calendário, e uma linha no topo indica a partir de que dia. Quando o [histórico](history.md) for carregado, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, mostra três dias.
- **Mês** mostra o mês inteiro. No computador, mostra até três itens por dia. No celular, mostra pontos. Toque em um dia para ver a lista de eventos.

**Hoje**, ‹ e › no topo permitem navegar pelas semanas ou pelos meses. A visualização escolhida fica salva nesse dispositivo.

Na grade semanal, os eventos que acontecem no mesmo horário ficam lado a lado, sem perder a legibilidade. Os demais aparecem como **+N**. Toque para abrir aquele dia na agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar por aqui, como a reunião de outra pessoa ou uma reunião com convidados, mostra os detalhes: quando, onde e quem. Alguém que sua Graph conhece, e as organizações e os projetos da reunião, têm links para suas páginas. Se o convite não informa o nome de alguém, a pessoa aparece com o nome que sua Graph tem para ela ou, se não houver, com o endereço.

Em uma reunião com uma tarefa, a linha abre a reunião, e o rótulo (**Tarefa**, **Preparação pronta**) abre a tarefa. No celular, abra a reunião e toque na tarefa em **Tarefa**.

**Abrir no Google Calendar** (ou **Abrir no Outlook**), no menu **⋮** no canto superior direito, abre a reunião no respectivo calendário. Só abrir não faz nenhuma alteração.

Uma sala de reunião reservada para uma reunião aparece abaixo do local, nunca como pessoa ou na sua Graph.

O link de uma reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para participar.

Os arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**, cada um com um link para o local onde está. Sua Machine guarda apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento no aeroporto chega ao seu e-mail, sua Machine a adiciona a uma viagem. As reservas de uma mesma jornada ficam em uma única viagem, de qualquer uma das suas caixas de e-mail: o trem até o aeroporto, os voos, o carro, a hospedagem e a volta. As reservas são agrupadas quando os dias se sobrepõem ou quando uma começa onde a outra termina.

A viagem aparece como uma faixa ao longo dos dias. Abra-a para ver cada reserva na ordem em que acontece, com os horários, o endereço, o código da reserva e o assento.

Ingressos para um show, uma partida, um festival ou uma conferência criam um evento, um por evento, com o local, o código da reserva, o assento e o número de ingressos. Um segundo pedido para o mesmo evento é adicionado ao evento existente. Um evento reservado pela sua caixa de trabalho é Trabalho. Caso contrário, é Pessoal. Ingressos para algo que acontece durante uma viagem são adicionados à viagem.

Para uma viagem que ainda vai acontecer, sua Machine informa o que está faltando, como **Nenhuma hospedagem reservada para 2 noites**, ou que não há reserva para ir do aeroporto ao hotel. Essas linhas aparecem em tom mais suave e com a etiqueta **Nenhuma reserva**. Se a viagem não tiver nenhuma hospedagem, ela não informa nada sobre as noites.

- Cada linha informa de onde veio a reserva, como **Do Example Tickets**, e abre o e-mail correspondente.
- Se o e-mail gerou uma tarefa, como pagar pelos ingressos, **Abrir a tarefa** mostra a tarefa.
- Uma reserva alterada atualiza a linha, e uma reserva cancelada é removida. Quando todas as reservas são canceladas, a viagem ou o evento também é removido.
- Uma reserva para outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

A maioria das confirmações traz os detalhes em um formato que sua Machine lê sem IA. Quando isso não acontece, como em um e-mail encaminhado ou em um site de reservas pequeno, seu [modelo](model.md) lê o e-mail em segundo plano, alguns de cada vez, e aguarda quando você está perto do limite de uso. Os e-mails de reserva do ano incluído no [histórico](history.md) da sua Machine são lidos em segundo plano quando esse histórico é carregado.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** é o resumo: decisões e itens de ação. **Transcrição** é o que foi dito, palavra por palavra. Ela começa recolhida e mostra a duração. Toque em **Mostrar** para abrir.

Se não carregar, a reunião tenta carregar de novo automaticamente por cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada parte tem suas próprias opções **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para um arquivo Markdown ou de texto, **Editar** e **Remover** (toque duas vezes). O conteúdo de uma parte permanece nela. Em uma reunião que você pode alterar, **Notas** abaixo do formulário abre as notas.

Quando [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) está conectado, as notas do serviço aparecem em Notas e a transcrição, em Transcrição, com as etiquetas **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola**, **Do Fireflies** ou **Do Notion**. Elas nunca substituem o que você adicionou. Se as duas versões estiverem disponíveis, as duas aparecem.

As notas também podem chegar no próprio evento da reunião no calendário, adicionadas depois que ela começou, ou por e-mail do Zoom ou do Gemini. Depois que a reunião termina, a The Machine cria tarefas a partir delas apenas para próximos passos claros. Se as mesmas notas chegam por dois caminhos, elas geram uma única tarefa, com a reunião como origem: “Origem: notas da” reunião.

Promessas feitas por você em uma reunião também são consideradas, inclusive nas notas encaminhadas por um colega. Dois tipos de situação exigem uma confirmação primeiro: alguém com quem você nunca trabalhou dizendo que você aceitou fazer um trabalho de graça, baixar o preço ou fazer um pagamento; e um pedido para enviar algo para um endereço que você nunca usou.

Quando chegam as notas ou a transcrição de uma reunião, a The Machine escreve as próprias notas automaticamente, marcadas como **A The Machine, com contexto**. Elas aparecem ao lado das suas e das notas do app, sem substituí-las.

Elas incluem um resumo breve, decisões e itens de ação com quem vai cuidar de cada um, no idioma da reunião. Também incluem uma ou duas seções específicas para aquele tipo de reunião, como objeções em uma ligação de vendas. Para identificar corretamente nomes e funções, a The Machine lê a transcrição ou, se não houver, as notas do app, quem foi convidado segundo sua Graph, reuniões anteriores com essas pessoas e promessas em aberto.

Os nomes que a transcrição reconheceu errado aparecem como estão na sua Graph. Se houver dúvida, isso fica claro: “Dentrion (provavelmente Deltrian)”. Pessoas sem nome só recebem um nome quando dá para saber com clareza quem são. A função ou a organização de alguém mencionada na reunião aparece em **Pessoas**, e sua Graph aprende essa informação.

**Conferido com a apresentação** lista números, nomes ou fatos mencionados na reunião que diferem do que consta em um arquivo compartilhado. A The Machine verifica arquivos enviados por e-mail aos convidados perto da data da reunião e os seus próprios documentos relacionados, em [Documentos](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Os nomes dos arquivos verificados são informados.

A verificação é feita uma vez por reunião, com seu modelo de segundo plano mais econômico e dentro dos seus limites de uso. Enquanto escreve, a reunião mostra **Escrevendo as notas…**. Se não conseguir, **Tentar de novo** fica disponível.

A The Machine também pode adicioná-las. Peça isso em uma tarefa, por exemplo: “adicione esta transcrição à reunião do conselho de hoje”. Uma transcrição vai para Transcrição e um resumo, para Notas. Uma reunião com notas ou transcrição mostra **Notas** ou **Transcrição** no Calendário.

A The Machine usa as duas partes para encontrar os follow-ups da reunião. Eles são de Trabalho ou Pessoais, como a reunião, e só vão para sua equipe quando a reunião também for compartilhada com ela.

A reunião abre com esses detalhes onde quer que você a encontre: em uma linha do tempo, em uma busca de mensagens ou como origem de uma tarefa. **Convite original**, no menu **⋮** no canto superior direito, mostra o convite como chegou. No celular, ele abre em uma tela própria: toque em **Voltar** no canto superior esquerdo ou use o botão Voltar do celular para voltar ao ponto em que estava.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google por aqui. O Outlook e os outros calendários são apenas para visualização. **Novo evento** adiciona um evento. No celular, a opção fica em **+** na barra superior. Escolha o calendário, o título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou **Excluir** para apagá-lo (toque duas vezes).

**Onde** sugere locais enquanto você digita: primeiro, os que você já usou e os das suas organizações; depois, endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Só as palavras que você digita são enviadas para a busca. Escolha uma sugestão ou mantenha o texto que escreveu.

Com uma Machine auto-hospedada, você também pode escolher sua própria busca de endereços do Photon ou desativá-la: `place_search` em `config.json`.

**Convidar** adiciona pessoas da sua Graph ou qualquer endereço de e-mail. Essa opção só aparece no seu próprio calendário. As pessoas que vão receber um convite aparecem acima do botão, e o botão informa quantas são: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém recebe um convite ou uma atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar uma retirada. Ela mostra exatamente o que vai mudar, e só **Adicionar**, **Salvar** ou **Excluir** confirma a alteração.

Ainda não há reuniões? Se você não tiver um calendário, toque em **Conecte seu calendário** para abrir Conexões e conectar o [Google Calendar](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com seu outro calendário

Quando uma reunião de trabalho coincide com algo no seu calendário pessoal, ou vice-versa, a The Machine cria uma tarefa sobre o evento mais recente. Ela pode escrever uma mensagem curta para remarcar ou sugerir que você recuse o convite. Nada é enviado até você aprovar.

Um evento que coincide com vários outros gera uma única tarefa sobre esse evento. Se surgir outro conflito enquanto a tarefa estiver em aberto, ele é adicionado a ela. Depois que a tarefa é concluída ou descartada, só uma reunião criada ou alterada mais tarde faz com que o conflito volte a aparecer.

Eventos de dia inteiro, eventos marcados como livre e eventos provisórios nunca contam, e cada conflito aparece uma vez. O local de trabalho, o tempo de concentração e o período de ausência do Google também não contam. Um bloqueio criado por você que contém outras reuniões, como um dia no escritório, também não conta. Só as reuniões dentro dele podem gerar conflitos. Um bloqueio sem outras pessoas nem reuniões, como um voo, ainda pode entrar em conflito com um evento que tenha outras pessoas.

Uma tarefa de Trabalho só informa que há um conflito, para que sua equipe nunca veja o evento pessoal. Só você vê com o que ele conflita: os dois primeiros eventos e a quantidade dos demais. Uma tarefa em que você não fez nada é encerrada automaticamente se o conflito envolver outra tarefa ou se, na verdade, não houver conflito.

## Prepare-se para as reuniões

Antes de uma reunião com pessoas de fora da sua empresa, a The Machine cria uma tarefa: **Prepare-se para** a reunião. É um resumo breve:

- **Quem:** quem são essas pessoas, segundo sua Graph, e informações sobre o histórico delas, quando disponíveis.
- **Organização:** o que a empresa delas faz, para quem e por qual preço, quando isso for relevante para a reunião.
- **Até agora:** o que vocês discutiram, pediram e ofereceram, e como está a situação. Essas mensagens viram as fontes da tarefa depois da reunião.
- **Combinado anteriormente:**, **O que mudou desde então:** e **Ainda em aberto:** o que aconteceu em reuniões anteriores com as mesmas pessoas. Cada linha indica a reunião ou mensagem de origem.
- **Promessas em aberto:** o que você ou elas ainda precisam cumprir, com base nas promessas na sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decida ou leve:** o que precisa ser decidido ou levado, e o que provavelmente será importante para as outras pessoas.

O resumo chega na manhã de um dia útil: no próprio dia da reunião, se ela for à tarde; caso contrário, no dia útil anterior. Ele serve para consulta. Quando você o lê, fica **Feito**. Uma promessa ou pergunta que exija uma ação tem sua própria tarefa.

Pergunte sobre a reunião no chat dela ou adicione o que você sabe. A The Machine responde ou incorpora sua nota ao resumo, por exemplo, em **Decida ou leve**, e aprende com ela. Nada é enviado a partir do resumo.

**Pratique esta reunião** é uma prévia inicial e fica desativada até `meeting_practice` ser ativado no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Com a opção ativada, escolha **Pratique esta reunião** quando um resumo de Trabalho tiver histórico e algum assunto a resolver. Se quiser, adicione um objetivo. Digite ou use o microfone, confira o texto e toque em **Responder**. Uma simulação faz até três perguntas com base no resumo e nas suas respostas. Ela não sabe o que ninguém está pensando. Se houver uma voz local disponível, as perguntas podem ser lidas em voz alta depois que você usar o microfone.

Quando o [Converse ao vivo](talk-live.md) estiver configurado, escolha **Pratique por voz** para ensaiar em voz alta. A outra parte da simulação fala primeiro e reage ao que você diz, por até 10 minutos. As falas aparecem como **Simulação**. Nada do que você disser fica salvo no chat da tarefa.

Depois de responder, escolha **Ver feedback** para receber uma oportunidade que você deixou passar e uma resposta melhor, quando o resumo tiver informações suficientes. A prática usa as configurações do seu modelo e da entrada de voz. Ela não pode aprovar nada, enviar mensagens, fazer promessas ou ensinar à The Machine. Feche para descartar. Use o chat normal para fazer alterações que você queira manter.

Reuniões anteriores contam quando alguém de fora participou das duas, independentemente do nome da reunião ou do endereço usado. A The Machine lê as notas que sua Machine tem: as suas, as do app da reunião ou as que o app enviou por e-mail. Se não houver, ela usa a transcrição ou as notas do evento no calendário. As notas mais recentes têm mais peso, e um assunto resolvido depois não aparece como pendente.

Notas e mensagens do [Histórico](history.md) também contam, para que o resumo saiba de reuniões anteriores ao seu início de uso.

Um resumo de Trabalho não lê notas pessoais nem conteúdo da Machine de outra pessoa. O texto fica só com você: um repasse nunca o inclui, e ele não pode ser enviado para revisão. Se não houver notas, essas linhas não aparecem.

O resumo usa o que já está na sua Machine. Para uma primeira reunião com alguém de uma empresa, também consulta a página inicial do site da empresa.

A The Machine também faz uma busca rápida na web pelo nome da pessoa e pela empresa. Ela usa o provedor de busca configurado no OpenClaw ou, se não houver, sua própria conta do ChatGPT ou Claude, consumindo uma pequena parte do plano. Sem uma chave de API da OpenAI ou outro modelo e sem um provedor, nada é pesquisado. Para desativar apenas a busca pela conta, defina `meeting_prep_signin_search` como `false` em `config.json`.

A busca recebe apenas o nome público da pessoa, o nome da empresa e o site, nunca suas mensagens. Os resultados vêm acompanhados de um link e são reutilizados por 30 dias. No ChatGPT, o modelo escolhe o link e ninguém verifica as informações. Abra o link antes de confiar no que ele diz. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode ter um resumo antes mesmo de vocês trocarem uma palavra: o que a empresa faz, o que isso significa para você e, quando disponível, quem é a pessoa. Se você tiver apenas o primeiro nome, a busca só será usada quando apontar para uma única pessoa. Com **Buscar contatos de trabalho** desativado em Configurações, Segurança, nada é consultado ou pesquisado.

Uma reunião recorrente só recebe um resumo se houver novidades desde a última vez: uma mensagem, notas ou uma promessa. O resumo informa o que mudou, não o que o resumo anterior já dizia. Ele chega quando a reunião anterior termina, no máximo para duas reuniões recorrentes por dia.

Uma reunião só com a sua equipe recebe um resumo apenas quando as notas anteriores da mesma série, ou do mesmo título com uma pessoa em comum, indicam algo pendente para você: uma tarefa sua, uma pergunta para você, uma decisão a tomar ou uma promessa sua. Tarefas que só colegas precisam cumprir não geram um resumo. A The Machine não pesquisa informações dos seus colegas. Quando possível, o resumo chega na manhã da própria reunião.

Se não houver nada útil a dizer, não é criada uma tarefa. Reuniões pessoais e recusadas não geram tarefas. Se uma reunião mudar de horário, a tarefa é mantida no novo horário. Uma tarefa descartada não volta, e a tarefa de uma reunião cancelada é encerrada automaticamente.

Quando uma atualização altera o conteúdo do resumo, os resumos em aberto de reuniões futuras são atualizados uma vez. O título, as fontes e o lugar na lista continuam iguais. Um resumo que você alterou, adiou ou encerrou permanece como está, assim como o de uma reunião que começa nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**, a um toque de distância do chat dela.
