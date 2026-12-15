---
title: Calendário
area: calendar
summary: A semana à frente em um só lugar: reuniões, tarefas que vencem, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: a3896a015dc23327
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas que vencem naquele dia e tarefas adiadas no dia em que voltam,
- acompanhamentos do trabalho que você repassou,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) encontrados nos e-mails de reservas e ingressos.

Uma reunião que aparece em dois calendários é mostrada uma só vez. Um calendário compartilhado com você mostra os eventos da outra pessoa em tom discreto, com o primeiro nome dela. Esses eventos nunca geram uma tarefa. Eventos de dia inteiro e de vários dias aparecem como eventos de dia inteiro em cada dia que ocupam. Na Agenda, uma viagem aparece primeiro em cada um dos seus dias. Na Semana e no Mês, aparece como uma faixa que se estende pelos dias, como "Viagem a Lisboa".

Um plano feito em conjunto é uma única promessa, marcada como "Com" e o nome da outra pessoa. Uma promessa sobre uma reunião naquele dia com a mesma pessoa aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status dela: **Preparação pronta**, **Preparando** ou **Tarefa**. Uma tarefa que parece concluída (porque você já respondeu ou porque uma execução confirmou que ela foi feita) não aparece como **Prazo**.

## Agenda, semana ou mês

- **Agenda** lista cada dia. Role para baixo para ver os próximos dias ou para cima, ou toque em **Mostrar dias anteriores**, para ver os anteriores. Ela volta até uma semana antes de você conectar o calendário, e uma linha no topo informa a partir de que dia. Quando o [histórico](history.md) estiver disponível, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, mostra três dias.
- **Mês** mostra o mês inteiro. No computador, mostra até três itens por dia. No celular, mostra pontos, e tocar neles lista os eventos daquele dia.

**Hoje**, ‹ e ›, no topo, permitem navegar pelas semanas ou pelos meses. A visualização escolhida fica salva nesse dispositivo.

Na grade semanal, eventos no mesmo horário ficam lado a lado, mas continuam legíveis. Os demais aparecem como **+N**. Toque neles para abrir aquele dia na agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar aqui, como uma reunião de outra pessoa ou com convidados, mostra os detalhes: quando e onde acontece e quem participa. Uma pessoa que seu Graph conhece, e as organizações e os projetos associados à reunião, têm links para suas páginas. Se o convite não informar o nome de alguém, essa pessoa aparece com o nome que seu Graph tem para ela ou, se não houver um, com o endereço.

**Abrir no Google Calendar** (ou **Abrir no Outlook**) no menu **⋮**, no canto superior direito, abre a reunião no serviço correspondente. A visualização não altera nada.

Uma sala de reunião reservada para uma reunião aparece em onde, nunca como uma pessoa ou no seu Graph.

O link de uma reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para participar.

Os arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**, cada um com um link para o local onde está. Sua Machine guarda apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando um e-mail com uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento no aeroporto chega, sua Machine adiciona a reserva a uma viagem. As reservas de uma mesma jornada ficam em uma única viagem, mesmo que venham de caixas de e-mail diferentes: o trem até o aeroporto, os voos, o carro, a hospedagem e a volta. As reservas são agrupadas quando os dias se sobrepõem ou quando uma começa no mesmo dia em que a outra termina.

A viagem aparece como uma faixa que se estende pelos dias. Abra-a para ver cada reserva em ordem cronológica, com horários, endereço, código da reserva e assento.

Ingressos para um show, uma partida, um festival ou uma conferência criam um evento, um por evento, com o local, o código da reserva, o assento e a quantidade de ingressos. Um segundo pedido para o mesmo evento é adicionado ao evento existente. Um ingresso reservado pela sua caixa de e-mail de trabalho é Trabalho. Caso contrário, é Pessoal. Ingressos para algo que acontece durante uma viagem são adicionados à viagem.

Para uma viagem que ainda vai acontecer, sua Machine informa o que está faltando, como **Nenhuma hospedagem reservada para 2 noites** ou nenhuma reserva entre o aeroporto e o hotel. Essas linhas aparecem em tom discreto e com a marcação **Nenhuma reserva**. Uma viagem sem nenhuma hospedagem não mostra informações sobre as noites.

- Cada linha informa de onde veio a reserva, como **Do Example Tickets**, e abre o e-mail correspondente.
- Se o e-mail tiver gerado uma tarefa, como pagar pelos ingressos, **Abrir a tarefa** mostra essa tarefa.
- Uma reserva alterada atualiza a linha correspondente, e uma reserva cancelada é removida. Quando todas as reservas são canceladas, a viagem ou o evento também é removido.
- Uma reserva feita para outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

A maioria das confirmações contém os detalhes em um formato que sua Machine consegue ler sem IA. Se isso não acontecer, como em um e-mail encaminhado ou de um site de reservas pequeno, seu [modelo](model.md) lê o e-mail em segundo plano, alguns de cada vez, e espera quando você está perto do limite de uso. Os e-mails de reservas do ano incluído no [histórico](history.md) da sua Machine são lidos em segundo plano depois que o histórico fica disponível.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** é o resumo: decisões e itens de ação. **Transcrição** é o que foi dito, palavra por palavra. Ela começa recolhida e mostra a duração. Toque em **Mostrar** para abri-la.

Se não carregarem, elas tentam carregar de novo automaticamente por cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada parte tem as próprias opções **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para um arquivo Markdown ou de texto, **Editar** e **Remover** (toque duas vezes). O conteúdo de uma não vai para a outra. Em uma reunião que você pode alterar, **Notas** abaixo do formulário abre as notas.

Se [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) estiver conectado, as notas aparecem em Notas e a transcrição aparece em Transcrição, com a marcação **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola**, **Do Fireflies** ou **Do Notion**. Elas nunca substituem o que você adicionou. Se houver conteúdo nas duas partes, os dois aparecem.

As notas também podem vir do próprio evento da reunião no calendário, ser adicionadas depois que a reunião começa ou chegar por e-mail do Zoom ou do Gemini. Quando a reunião termina, The Machine cria tarefas a partir delas apenas para próximos passos claros. Se as mesmas notas chegarem por dois caminhos, será criada uma única tarefa, com a reunião como origem: "Origem: notas da" reunião.

Promessas feitas por você durante uma reunião também são contabilizadas, inclusive nas notas encaminhadas por um colega. Duas situações precisam de confirmação: alguém com quem você nunca trabalhou dizendo que você concordou com trabalho gratuito, um preço mais baixo ou um pagamento; e um pedido para enviar itens a um endereço que você nunca usou.

Quando as notas ou a transcrição de uma reunião chegam, The Machine escreve as próprias notas automaticamente, marcadas como **A The Machine, com contexto**. Elas aparecem ao lado das suas e das notas do app, sem substituí-las.

Elas incluem um resumo curto, decisões e itens de ação com quem vai cuidar deles, no idioma da reunião, além de uma ou duas seções que façam sentido para aquele tipo de reunião, como objeções em uma conversa de vendas. Para acertar nomes e funções, a assistente lê a transcrição (ou as notas do app, se não houver transcrição), quem foi convidado conforme seu Graph, reuniões anteriores com essas pessoas e promessas em aberto.

Os nomes que a transcrição reconheceu errado são escritos conforme aparecem no seu Graph. Quando não tem certeza, ela avisa: "Dentrion (provavelmente Deltrian)". Pessoas sem nome só recebem um nome quando fica claro quem são. A função ou organização de alguém mencionada na reunião aparece em **Pessoas**, e seu Graph aprende essa informação.

**Conferido com a apresentação** lista números, nomes ou fatos mencionados na reunião que aparecem de outra forma em um arquivo compartilhado. A verificação considera arquivos enviados por e-mail aos convidados perto da data da reunião e seus próprios documentos relacionados, do [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Os arquivos verificados são identificados pelo nome.

A verificação é feita uma vez por reunião, usando seu modelo em segundo plano mais barato e respeitando seus limites de uso. Enquanto as notas são escritas, a reunião mostra **Escrevendo as notas…**. Se não foi possível escrevê-las, aparece a opção **Tentar de novo**.

The Machine também pode adicioná-las. Peça isso em uma tarefa, por exemplo: "adicione esta transcrição à reunião de diretoria de hoje". Uma transcrição vai para Transcrição e um resumo vai para Notas. No Calendário, uma reunião com notas ou transcrição mostra **Notas** ou **Transcrição**.

The Machine lê as duas partes para identificar os follow-ups da reunião. Eles são de Trabalho ou Pessoal, como a reunião, e só vão para sua equipe quando a reunião também vai.

A reunião abre com esses detalhes onde quer que você a encontre: na linha do tempo, em uma busca de mensagens ou como origem de uma tarefa. **Convite original**, no menu **⋮**, no canto superior direito, mostra o convite como chegou. No celular, ele abre em uma tela própria: toque em **Voltar**, no canto superior esquerdo, ou use o botão Voltar do celular para voltar para onde estava.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google aqui. O Outlook e os outros calendários são apenas para visualização. **Novo evento** adiciona um evento (no celular, fica em **+** na barra superior): escolha o calendário, o título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou **Excluir** (toque duas vezes).

**Onde** sugere lugares enquanto você digita: primeiro, lugares usados antes e suas organizações; depois, endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Apenas as palavras que você digitar serão enviadas para a busca. Escolha uma sugestão ou mantenha o texto que escreveu.

**Convidar** adiciona pessoas do seu Graph ou qualquer endereço de e-mail. Essa opção só aparece no seu próprio calendário. As pessoas que receberão um convite aparecem acima do botão, que informa a quantidade: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém recebe um convite ou uma atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar uma parada para buscar alguém. Ela mostra exatamente o que será alterado. A alteração só acontece quando você toca em **Adicionar**, **Salvar** ou **Excluir**.

Ainda sem reuniões? Se você não tiver um calendário conectado, **Conecte seu calendário** abre Conexões. Conecte o [Google Calendar](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com seu outro calendário

Quando uma reunião de trabalho coincide com algo no seu calendário pessoal, ou vice-versa, The Machine cria uma tarefa sobre o evento mais recente dos dois. Ela pode preparar uma mensagem curta para mudar o horário ou oferecer a opção de recusar o convite. Nada é enviado antes da sua aprovação.

Um evento que coincide com vários outros gera uma única tarefa sobre ele. Um novo conflito é adicionado à tarefa enquanto ela estiver em aberto. Depois que ela for concluída ou descartada, só uma reunião criada ou alterada mais tarde fará com que o conflito apareça de novo.

Eventos de dia inteiro, marcados como livre ou provisórios nunca contam, e cada conflito aparece uma vez. O local de trabalho, o horário de concentração e o status de ausência do Google também não contam. Um bloqueio criado por você que contenha outras reuniões, como um dia no escritório, também não conta. Só as reuniões dentro dele podem gerar conflitos. Um bloqueio sem outras pessoas nem reuniões, como um voo, ainda pode gerar conflito com um evento que tenha outras pessoas.

Uma tarefa de Trabalho informa apenas que há um conflito. Assim, sua equipe nunca vê o evento pessoal. Só você vê com o que ele conflita: os dois primeiros eventos e, depois, a quantidade dos demais. Uma tarefa que você não fez nada para resolver é fechada automaticamente quando o conflito está em outra tarefa ou quando não era um conflito, afinal.

## Preparação para suas reuniões

Antes de uma reunião com pessoas de fora da sua empresa, The Machine cria uma tarefa: **Preparar para** a reunião. Ela traz um briefing curto:

- **Quem:** quem são essas pessoas, de acordo com seu Graph, e informações sobre o histórico delas, quando disponíveis.
- **Organização:** o que a empresa faz, para quem e a que preço, quando isso for relevante para a reunião.
- **Até agora:** o que vocês discutiram, perguntaram e ofereceram, e em que ponto está. Depois da reunião, essas mensagens são as origens da tarefa.
- **Combinado antes:**, **Mudou desde então:** e **Ainda em aberto:** o que aconteceu em reuniões anteriores com as mesmas pessoas. Cada linha indica a reunião ou mensagem de onde veio.
- **Promessas em aberto:** o que você ou essas pessoas ainda precisam cumprir, com base nas promessas da sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decidir ou levar:** o que precisa ser decidido ou levado, e o que provavelmente será importante para as outras pessoas.

O briefing chega na manhã de um dia útil: no próprio dia da reunião, se ela for à tarde; caso contrário, no dia útil anterior. Ele é feito para você ler. Marque **Feito** quando terminar. Uma promessa ou pergunta que exija uma ação tem sua própria tarefa.

Pergunte sobre a reunião no chat dela ou adicione o que você sabe. The Machine responde ou incorpora sua nota ao briefing, por exemplo em **Decidir ou levar**, e aprende com ela. Nada é enviado a partir do briefing.

Reuniões anteriores são consideradas quando há uma pessoa de fora em ambas, independentemente do nome da reunião ou do endereço usado por ela. The Machine lê as notas que sua Machine tem: as suas, as do app da reunião ou as que o app enviou por e-mail. Se não houver notas, lê a transcrição ou as notas do evento no calendário. As notas mais recentes têm mais peso, e um assunto resolvido depois não aparece como pendente.

Notas e mensagens do [Histórico](history.md) também são consideradas. Assim, o briefing pode incluir reuniões de antes de você começar a usar o serviço.

Um briefing de Trabalho não lê notas pessoais nem conteúdo da Machine de outra pessoa. O texto fica com você: um repasse nunca o leva junto, e ele não pode ser enviado para revisão. Se não houver notas, essas linhas não aparecem.

O briefing usa o que já está na sua Machine. Para uma primeira reunião com alguém de uma empresa, também lê a página inicial do site da empresa.

Ele também faz uma busca rápida na web pelo nome da pessoa e da empresa. Usa o provedor de busca configurado no OpenClaw ou, se não houver um, sua própria conta do ChatGPT ou do Claude, o que consome um pouco do limite desse plano. Se você usar uma chave de API da OpenAI ou outro modelo e não tiver um provedor, nada será pesquisado. Para desativar apenas as buscas feitas com sua conta, defina `meeting_prep_signin_search` como `false` em `config.json`.

A busca recebe apenas o nome público da pessoa, o nome da empresa e o site, nunca suas mensagens. O resultado vem acompanhado de um link e é reutilizado por 30 dias. No ChatGPT, o modelo indica o link, mas ninguém verifica se a informação está correta. Abra o link antes de confiar no que ele diz. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode ter um briefing antes mesmo de vocês trocarem uma palavra: o que a empresa faz, o que isso significa para você e, quando disponível, quem é a pessoa. Se você tiver apenas o primeiro nome, os resultados da busca só serão usados quando indicarem uma única pessoa. Com **Buscar contatos de trabalho** desativado em Configurações, Segurança, nada será pesquisado nem buscado.

Uma reunião recorrente só gera um briefing quando algo acontece desde a última reunião: uma mensagem, notas ou uma promessa. O briefing informa o que há de novo, não repete o briefing anterior. Ele chega depois que o horário da reunião anterior termina, para no máximo duas reuniões recorrentes por dia.

Uma reunião apenas com sua equipe só tem briefing quando as notas anteriores da mesma série, ou do mesmo título com alguém em comum, deixam algum ponto para você: uma etapa sua em aberto, uma pergunta para você, uma decisão pendente ou uma promessa sua. Etapas que só os colegas precisam cumprir não geram um briefing. The Machine não busca informações sobre seus colegas, e o briefing chega, quando possível, na manhã da própria reunião.

Se não houver nada útil para dizer, não haverá tarefa. Reuniões pessoais e recusadas não geram tarefas. Se uma reunião mudar de horário, a mesma tarefa continua valendo no novo horário. Uma tarefa descartada não volta, e a tarefa de uma reunião cancelada é fechada automaticamente.

Quando uma atualização altera o conteúdo de um briefing, briefings abertos de reuniões futuras são reescritos uma vez com as novas informações. O título, as origens e a posição na lista continuam iguais. Um briefing que você alterou, adiou ou fechou não muda. O mesmo vale para reuniões que começam nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**. Toque uma vez para abrir o chat dela.
