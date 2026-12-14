---
title: Calendário
area: calendar
summary: A semana à frente em um só lugar: reuniões, tarefas que vencem, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 1d7cb1717eb3c888
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas com vencimento naquele dia e tarefas adiadas no dia em que voltam,
- acompanhamentos de trabalhos que você passou adiante,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) das reservas e dos ingressos que chegam por e-mail.

Uma reunião que aparece em dois calendários é exibida uma vez só. Um calendário compartilhado com você mostra os eventos da outra pessoa esmaecidos, com o primeiro nome dela. Esses eventos nunca geram tarefas. Eventos de dia inteiro ou de vários dias aparecem como eventos de dia inteiro em cada dia que ocupam. Na Agenda, uma viagem aparece primeiro em cada um dos dias. Na Semana e no Mês, aparece como uma faixa que ocupa esses dias, como “Viagem para Lisboa”.

Um plano feito em conjunto vira uma única promessa, marcada como “Com” e com o nome da outra pessoa. Uma promessa sobre uma reunião naquele dia com a mesma pessoa aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status dela: **Preparação pronta**, **Preparando** ou **Tarefa**. Uma tarefa que parece concluída, porque você já respondeu ou porque a execução encontrou a tarefa concluída, não aparece como **Vence**.

## Agenda, semana ou mês

- **Agenda** lista cada dia. Role para baixo para ver os próximos dias ou para cima, ou toque em **Mostrar dias anteriores**, para ver os dias anteriores. Ela volta até uma semana antes de você conectar seu calendário, e uma linha no topo informa a partir de que dia. Depois que o [histórico](history.md) é carregado, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, mostra três dias.
- **Mês** mostra o mês inteiro. No computador, mostra até três itens por dia. No celular, mostra pontos; toque em um dia para ver a lista.

**Hoje**, ‹ e › no topo permitem navegar pelas semanas ou pelos meses. A visualização escolhida fica salva naquele dispositivo.

Na grade semanal, eventos no mesmo horário ficam lado a lado, sem comprometer a leitura. Os demais aparecem como **+N**. Toque para abrir aquele dia na agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar aqui, como a reunião de outra pessoa ou uma com convidados, mostra os detalhes: quando, onde e quem. Alguém conhecido pela sua Graph, assim como as organizações e os projetos da reunião, aparece como link para a respectiva página. Se o convite não informa o nome de alguém, essa pessoa aparece com o nome que sua Graph conhece ou, se não houver um, com o endereço dela.

**Abrir no Google Calendar** ou **Abrir no Outlook**, no menu **⋮** no canto superior direito, abre o evento no serviço correspondente. Visualizar não altera nada.

Uma sala de reunião reservada para uma reunião aparece em “Onde”, nunca como pessoa ou na sua Graph.

O link da reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para entrar.

Os arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**, cada um com um link para o local onde está. Sua Machine guarda apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento no aeroporto chega por e-mail, sua Machine a adiciona a uma viagem. As reservas de uma mesma jornada ficam em uma viagem, mesmo que venham de caixas de e-mail diferentes: o trem até o aeroporto, os voos, o carro, a hospedagem e o caminho de volta. As reservas são agrupadas quando os dias se sobrepõem ou quando uma começa onde a outra termina.

A viagem aparece como uma faixa ao longo dos dias. Abra-a para ver cada reserva em ordem cronológica, com horários, endereço, código da reserva e assento.

Ingressos para um show, jogo, festival ou conferência criam um evento, um por evento, com o local, o código da reserva, o assento e o número de ingressos. Um segundo pedido para o mesmo evento é adicionado ao mesmo evento. Um ingresso reservado na sua caixa de e-mail de trabalho é classificado como Trabalho. Caso contrário, é Pessoal. Ingressos para algo que acontece durante uma viagem são adicionados à viagem.

Para uma viagem futura, sua Machine informa o que está faltando, como **Nenhuma hospedagem reservada para 2 noites** ou que não há reserva para ir do aeroporto ao hotel. Essas linhas aparecem esmaecidas e marcadas como **Nenhuma reserva**. Se a viagem não tiver nenhuma hospedagem, ela não informa nada sobre as noites.

- Cada linha informa de onde veio a reserva, como **Do Example Tickets**, e abre o e-mail correspondente.
- Se o e-mail gerou uma tarefa, como pagar pelos ingressos, **Abrir a tarefa** mostra essa tarefa.
- Uma reserva alterada atualiza a linha, e uma reserva cancelada é removida. Quando todas as reservas são canceladas, a viagem ou o evento também é removido.
- Uma reserva feita para outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

A maioria das confirmações traz os detalhes em um formato que sua Machine consegue ler sem IA. Se não conseguir, como no caso de um e-mail encaminhado ou de um site de reservas pequeno, seu [modelo](model.md) lê o e-mail em segundo plano, alguns de cada vez, e espera quando você está perto do limite de uso. Os e-mails de reserva do ano de [histórico](history.md) que sua Machine mantém são lidos em segundo plano depois que o histórico é carregado.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** é o resumo: decisões e itens de ação. **Transcrição** mostra exatamente o que foi dito, palavra por palavra. Ela começa recolhida, com a duração; **Mostrar** abre a transcrição.

Se não carregarem, elas tentam carregar novamente por conta própria por cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada parte tem suas próprias opções: **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para um arquivo Markdown ou de texto, **Editar** e **Remover**. Para remover, toque duas vezes. O conteúdo de uma parte fica nela. Em uma reunião que você pode alterar, a opção **Notas**, abaixo do formulário, abre as notas.

Quando [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) ou [Notion](notion.md) está conectado, as notas do serviço aparecem em Notas e a transcrição em Transcrição, marcadas como **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola** ou **Do Notion**. Elas nunca substituem o que você adicionou. Quando as duas estão disponíveis, ambas aparecem.

As notas também podem chegar no próprio evento da reunião no calendário, ser adicionadas depois que ela começa ou vir por e-mail do Zoom ou do Gemini. Depois que a reunião termina, The Machine cria tarefas a partir delas somente quando há próximos passos claros. Se as mesmas notas chegam por dois meios, elas geram uma única tarefa, que tem a reunião como origem: “Origem: notas da reunião”.

Promessas feitas por você em uma reunião também contam, inclusive em notas encaminhadas por um colega. Duas situações são verificadas primeiro: alguém com quem você nunca lidou dizendo que você concordou com trabalho gratuito, um desconto ou um pagamento; e um pedido para enviar algo a um endereço que você nunca usou.

Uma reunião com transcrição, mas sem notas, tem a opção **Gerar notas**. The Machine cria as notas com base na transcrição: um resumo curto, decisões e itens de ação com as pessoas responsáveis, no idioma da reunião.

A indicação **Escrevendo as notas…** aparece, e o processo continua mesmo que você feche a reunião. Uma reunião longa pode levar alguns minutos, usando seu próprio modelo. As notas dizem **Escrito pela The Machine** e nunca substituem as notas que você adicionou.

The Machine também pode adicioná-las. Peça isso no chat de uma tarefa, por exemplo: “adicione esta transcrição à reunião de hoje sobre o quadro”. A transcrição vai para Transcrição e o resumo, para Notas. No Calendário, uma reunião com esses conteúdos mostra **Notas** ou **Transcrição**.

The Machine lê os dois conteúdos para encontrar os follow-ups da reunião. Eles são classificados como Trabalho ou Pessoal, assim como a reunião, e só vão para sua equipe quando a reunião também vai.

A reunião abre com esses detalhes onde quer que você a encontre: em uma linha do tempo, em uma busca de mensagens ou como origem de uma tarefa. **Convite original**, no menu **⋮** no canto superior direito, mostra o convite como chegou. No celular, ele abre em uma tela própria: **Voltar** no canto superior esquerdo ou o botão Voltar do celular leva você de volta ao lugar onde estava.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google por aqui. O Outlook e outros calendários são somente para consulta. **Novo evento** adiciona um evento. No celular, essa opção fica em **+** na barra superior. Escolha o calendário, um título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou **Excluir**. Para excluir, toque duas vezes.

**Onde** sugere lugares enquanto você digita: primeiro, os que já usou e suas organizações; depois, endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Só as palavras que você digitar são enviadas para a busca. Escolha um lugar ou mantenha o texto que escreveu.

**Convidar** adiciona pessoas da sua Graph ou qualquer endereço de e-mail. Essa opção só aparece no seu próprio calendário. As pessoas que receberão o convite aparecem acima do botão, que mostra a quantidade: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém recebe convite ou atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar uma retirada. Ela mostra exatamente o que será alterado, e só **Adicionar**, **Salvar** ou **Excluir** faz a alteração.

Ainda não tem reuniões? Se você não tiver um calendário conectado, **Conecte seu calendário** abre Conexões. Conecte o [Google Calendar](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com seu outro calendário

Quando uma reunião de trabalho coincide com algo no seu calendário pessoal, ou vice-versa, The Machine cria uma tarefa sobre o evento mais recente. Ela pode preparar uma mensagem curta para remarcar ou oferecer a opção de recusar. Nada é enviado até você aprovar.

Um evento que coincide com vários outros gera uma única tarefa, sobre aquele evento. Uma nova sobreposição é adicionada à tarefa enquanto ela estiver em aberto. Quando a tarefa é concluída ou descartada, só uma reunião criada ou alterada depois faz com que ela volte.

Eventos de dia inteiro, com disponibilidade livre ou provisórios nunca contam, e cada conflito aparece uma vez. O local de trabalho, o horário de concentração e a ausência temporária do Google também não contam. O mesmo vale para um bloqueio criado por você que contém outras reuniões, como um dia no escritório: só as reuniões dentro dele podem gerar conflitos. Um bloqueio sem outras pessoas ou reuniões, como um voo, ainda pode gerar conflito com um evento que tenha outras pessoas.

Uma tarefa de Trabalho só informa que há um conflito, para que sua equipe nunca veja o evento pessoal. Só você vê com o que ele coincide: primeiro os dois eventos, depois quantos outros há. Uma tarefa à qual você não fez nada se fecha sozinha quando o conflito está relacionado a outra tarefa ou não era um conflito.

## Prepare-se para suas reuniões

Antes de uma reunião com pessoas de fora da sua empresa, The Machine cria uma tarefa: **Preparar para** a reunião. É um resumo breve:

- **Quem:** quem são essas pessoas, de acordo com sua Graph, com informações sobre o histórico delas quando disponíveis.
- **Organização:** o que a empresa delas faz, para quem e a que preço, quando isso for relevante para a reunião.
- **Até agora:** o que vocês conversaram, pediram e ofereceram, e em que ponto estão. Depois da reunião, essas mensagens aparecem como fontes da tarefa.
- **Combinado antes:**, **Mudou desde então:** e **Ainda em aberto:** o que ficou definido em reuniões anteriores com as mesmas pessoas, cada linha com a reunião ou mensagem de origem.
- **Promessas em aberto:** o que você ou essas pessoas ainda precisam cumprir, com base nas promessas da sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decidir ou levar:** o que precisa ser definido ou levado, e o que provavelmente será importante para essas pessoas.

O resumo chega na manhã de um dia de trabalho: no próprio dia da reunião, se ela for à tarde; caso contrário, no dia de trabalho anterior. Ele serve para consulta: marque **Feito** depois de ler. Uma promessa ou pergunta que exige uma ação tem sua própria tarefa.

Pergunte sobre a reunião no chat dela ou adicione o que você sabe. The Machine responde ou incorpora sua nota ao resumo, por exemplo em **Decidir ou levar**, e aprende com ela. Nada é enviado a partir do resumo.

Reuniões anteriores são consideradas quando alguém de fora da empresa participa das duas, independentemente do título da reunião ou do endereço usado. The Machine lê as notas que sua Machine tem: as suas, as do app de reuniões ou as que ele enviou por e-mail. Se não houver, lê a transcrição ou as notas do evento no calendário. As notas mais recentes têm mais peso, e um ponto resolvido depois não aparece como em aberto.

Notas e mensagens do [Histórico](history.md) também contam. Assim, o resumo pode incluir reuniões de antes de você começar a usar o serviço.

Um resumo de Trabalho não lê notas pessoais nem nada da Machine de outra pessoa. O texto fica só com você: um repasse nunca o leva junto, e ele não pode ser enviado para revisão. Se não houver notas, essas linhas não aparecem.

O resumo usa o que já está na sua Machine. Para uma primeira reunião com alguém de uma empresa, também lê a página inicial do site da empresa.

Ele também faz uma busca rápida na web pelo nome da pessoa e da empresa. Usa o provedor de busca que você configurou no OpenClaw ou, se não houver um, seu login do ChatGPT ou do Claude, que consome um pouco do seu plano. Sem uma chave de API da OpenAI ou de outro modelo e sem um provedor, nada é pesquisado. Para desativar somente a busca feita com o login, defina `meeting_prep_signin_search` como `false` em `config.json`.

Só o nome público da pessoa, o nome da empresa e o site são enviados para a busca, nunca suas mensagens. Os resultados vêm com um link e são reutilizados por 30 dias. No ChatGPT, o modelo dá o nome ao link, mas ninguém verifica as informações. Abra o link antes de confiar no que ele diz. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode ter um resumo antes de vocês trocarem uma palavra: o que a empresa faz, o que isso significa para você e, quando disponível, quem é a pessoa. Se você tiver apenas o primeiro nome, as informações da busca só serão usadas quando apontarem para uma única pessoa. Com **Buscar contatos de trabalho** desativado em Configurações, Segurança, nada é pesquisado nem consultado.

Uma reunião recorrente só recebe um resumo quando há algo novo desde a última vez: uma mensagem, notas ou uma promessa. O resumo informa o que mudou, não o que dizia o resumo anterior. Ele chega depois que a reunião anterior termina, no máximo para duas reuniões recorrentes por dia.

Uma reunião só com sua equipe tem um resumo apenas quando as notas anteriores da mesma série, ou com o mesmo título e pelo menos uma das mesmas pessoas, deixam algo pendente para você: uma ação sua, uma pergunta para você, uma decisão a tomar ou uma promessa que você fez. Ações que só os colegas precisam cumprir não geram um resumo. The Machine não pesquisa informações sobre seus colegas, e o resumo chega na manhã da própria reunião, quando possível.

Se não houver nada útil para dizer, nenhuma tarefa é criada. Reuniões pessoais ou recusadas não recebem tarefas. Se uma reunião mudar de horário, ela mantém a mesma tarefa, no novo horário. Uma tarefa descartada não volta, e a tarefa de uma reunião cancelada se fecha sozinha.

Quando uma atualização altera o conteúdo de um resumo, os resumos abertos de reuniões futuras são reescritos uma vez com as novas informações. O título, as fontes e o lugar na lista permanecem iguais. Um resumo que você alterou, adiou ou fechou não muda, assim como um de uma reunião que começa nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**, a um toque do chat dela.
