---
title: Calendário
area: calendar
summary: A semana à frente em um só lugar: reuniões, tarefas com prazo, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: fb0b3b6b5cf171be
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas que vencem naquele dia e tarefas adiadas para o dia em que voltam,
- acompanhamentos de trabalhos que você passou adiante,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) das reservas e dos ingressos que chegam por e-mail.

Uma reunião que aparece em dois calendários é exibida uma vez. Um calendário compartilhado com você mostra os eventos da outra pessoa em tom mais claro, com o primeiro nome dela. Esses eventos nunca viram tarefas. Eventos de dia inteiro ou com vários dias aparecem como eventos de dia inteiro em cada dia que abrangem. Na Agenda, uma viagem aparece primeiro em cada um dos dias. Na Semana e no Mês, aparece como uma faixa que cobre esses dias, como “Viagem a Lisboa”.

Um plano combinado é uma única promessa, marcada com “Com” e o nome da outra pessoa. Uma promessa sobre uma reunião naquele dia com a mesma pessoa aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status dela: **Preparação pronta**, **Preparando** ou **Tarefa**. Uma tarefa que parece concluída, porque você já respondeu ou porque a execução identificou que ela foi concluída, não aparece como **Vence**.

## Agenda, semana ou mês

- **Agenda** lista cada dia. Role para baixo para ver os dias seguintes ou para cima, ou toque em **Mostrar dias anteriores**, para ver os dias anteriores. Ela volta até uma semana antes de você conectar o calendário, e uma linha no topo informa a partir de que dia. Quando o [histórico](history.md) estiver disponível, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, mostra três dias.
- **Mês** mostra o mês inteiro. No computador, aparecem até três itens por dia. No celular, aparecem pontos. Toque em um dia para ver a lista de itens.

**Hoje**, ‹ e › no topo permitem navegar pelas semanas ou pelos meses. A visualização escolhida fica salva nesse dispositivo.

Na grade da semana, eventos no mesmo horário aparecem lado a lado, sem comprometer a leitura. Os demais aparecem como **+N**. Toque para abrir aquele dia na agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar aqui, como uma reunião de outra pessoa ou com convidados, mostra os detalhes: quando e onde acontece e quem participa. Alguém que sua Graph conhece, assim como as organizações e os projetos associados à reunião, aparece como link para a respectiva página. Se o convite não informar o nome de alguém, essa pessoa aparece com o nome que sua Graph tem para ela ou, se não houver, com o endereço.

**Abrir no Google Calendar** ou **Abrir no Outlook**, no menu **⋮** no canto superior direito, abre a reunião no respectivo app. A consulta não altera nada.

Uma sala de reunião reservada para uma reunião aparece abaixo do local, nunca como pessoa ou na sua Graph.

O link da reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para participar.

Os arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**, cada um com um link para o local onde está. Sua Machine guarda apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento de aeroporto chega por e-mail, sua Machine a adiciona a uma viagem. As reservas de uma mesma jornada ficam em uma só viagem, seja qual for a caixa de entrada: o trem até o aeroporto, os voos, o carro, a hospedagem e a volta. As reservas são agrupadas quando os dias se sobrepõem ou quando uma começa onde a outra termina.

A viagem aparece como uma faixa que cobre seus dias. Abra-a para ver cada reserva em ordem cronológica, com horários, endereço, código da reserva e assento.

Ingressos para um show, uma partida, um festival ou uma conferência criam um evento, um para cada ocasião, com o local, o código da reserva, o assento e a quantidade de ingressos. Um segundo pedido para o mesmo evento fica no mesmo evento. Um ingresso reservado pela sua caixa de entrada de trabalho é marcado como Trabalho. Caso contrário, é Pessoal. Ingressos para algo que acontece durante uma viagem ficam na viagem.

Se uma viagem ainda não começou, sua Machine informa o que está faltando, como **Nenhuma hospedagem reservada para 2 noites** ou a falta de uma reserva do aeroporto até o hotel. Essas linhas aparecem em tom mais claro e com a marca **Nenhuma reserva**. Uma viagem sem hospedagem não informa nada sobre as noites.

- Cada linha informa de quem veio a reserva, como **Do Example Tickets**, e abre o e-mail correspondente.
- Se uma tarefa veio do e-mail, como pagar os ingressos, **Abrir a tarefa** mostra a tarefa.
- Uma reserva alterada atualiza a linha correspondente. Uma reserva cancelada é removida. Quando todas as reservas são canceladas, a viagem ou o evento também é removido.
- Uma reserva para outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

A maioria das confirmações traz os detalhes em um formato que sua Machine consegue ler sem IA. Quando isso não acontece, como em um e-mail encaminhado ou de um site pequeno de reservas, seu [modelo](model.md) lê o e-mail em segundo plano, alguns de cada vez, e aguarda quando você está perto do limite de uso. Os e-mails de reservas do ano incluído no [histórico](history.md) que sua Machine mantém são lidos em segundo plano quando o histórico estiver disponível.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** são o resumo: decisões e itens de ação. **Transcrição** é o que foi dito, palavra por palavra. Ela começa recolhida e informa quanto tempo dura. Toque em **Mostrar** para abrir.

Se não carregarem, o app tenta de novo automaticamente por cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada parte tem suas próprias opções **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para um arquivo Markdown ou de texto, **Editar** e **Remover** (toque duas vezes). O conteúdo de uma parte permanece nela. Em uma reunião que você pode alterar, a opção **Notas** abaixo do formulário abre as notas.

Quando [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) ou [Notion](notion.md) está conectado, as notas do serviço aparecem em Notas e a transcrição aparece em Transcrição, identificadas como **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola** ou **Do Notion**. Elas nunca substituem o que você adicionou. Se houver conteúdo dos dois tipos, os dois aparecem.

As notas também podem chegar no próprio evento da reunião no calendário, adicionadas depois que ela começa, ou por e-mail do Zoom ou do Gemini. Depois que a reunião termina, The Machine cria tarefas com base nelas somente quando há próximos passos claros. Se as mesmas notas chegam por dois meios, é criada uma só tarefa, com a reunião como origem: “Origem: notas de” seguida da reunião.

Uma reunião com transcrição e sem notas tem a opção **Gerar notas**. The Machine cria as notas com base na transcrição: um resumo curto, decisões e itens de ação com a pessoa responsável, no idioma da reunião.

Aparece **Escrevendo as notas…**, e o processo continua mesmo que você feche a reunião. Uma reunião longa pode levar alguns minutos e usa seu próprio modelo. As notas são identificadas como **Escrito pela The Machine** e nunca substituem as notas que você adicionou.

The Machine também pode adicioná-las. Peça no chat de uma tarefa, por exemplo: “adicione esta transcrição à reunião de hoje do quadro”. Uma transcrição vai para Transcrição e um resumo vai para Notas. Uma reunião com esses conteúdos mostra **Notas** ou **Transcrição** no Calendário.

The Machine lê as duas partes para identificar os acompanhamentos da reunião. Eles são de Trabalho ou Pessoais, como a reunião, e só vão para sua equipe quando a reunião também for de Trabalho.

A reunião abre com esses detalhes de qualquer lugar em que você a encontre: na linha do tempo, em uma busca de mensagens ou como origem de uma tarefa. A opção **Convite original**, no menu **⋮** no canto superior direito, mostra o convite como chegou. No celular, ele abre em uma tela própria. Toque em **Voltar** no canto superior esquerdo ou use o botão Voltar do celular para retornar ao local de onde você veio.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google por aqui. O Outlook e os outros calendários são somente para consulta. **Novo evento** adiciona um evento. No celular, fica no botão **+** da barra superior. Escolha o calendário, um título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou **Excluir** para removê-lo (toque duas vezes).

**Onde** sugere locais enquanto você digita: primeiro, os que você já usou e suas organizações; depois, endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Somente o texto digitado é enviado para a busca. Escolha uma sugestão ou mantenha o texto que você escreveu.

**Convidar** adiciona pessoas da sua Graph ou qualquer endereço de e-mail. Essa opção só aparece no seu próprio calendário. As pessoas que vão receber um convite aparecem acima do botão, que informa a quantidade: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém recebe um convite ou uma atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar uma retirada. Ela mostra exatamente o que vai mudar, e só a opção **Adicionar**, **Salvar** ou **Excluir** confirma a alteração.

Ainda não há reuniões? Se você não tiver um calendário conectado, **Conecte seu calendário** abre Conexões. Conecte o [Google Calendar](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com seu outro calendário

Quando uma reunião de trabalho coincide com algo do seu calendário pessoal, ou vice-versa, The Machine cria uma tarefa sobre o evento mais recente. Ela pode preparar uma mensagem curta para pedir a alteração do horário ou sugerir recusar o convite. Nada é enviado até você aprovar.

Um evento que coincide com vários outros gera uma tarefa sobre esse evento. Um novo conflito é adicionado à tarefa enquanto ela estiver em aberto. Depois que ela for concluída ou descartada, só uma reunião criada ou alterada mais tarde fará com que o conflito volte a aparecer.

Eventos de dia inteiro, com status livre ou provisório nunca contam, e cada conflito aparece uma vez. O local de trabalho, o tempo de concentração e o status de ausência do Google também não contam. Um bloqueio da sua própria agenda que inclui outras reuniões, como um dia no escritório, também não conta. Só as reuniões dentro dele podem gerar conflitos. Já um bloqueio sem outras pessoas e sem reuniões, como um voo, ainda pode gerar conflito com um evento que tenha outras pessoas.

Uma tarefa de Trabalho só informa que há um conflito, então sua equipe nunca vê o evento pessoal. Só você vê com o que ele coincide: os dois primeiros eventos e a quantidade dos demais. Uma tarefa que você não abriu nem alterou é fechada automaticamente quando o conflito está em outra tarefa ou não era um conflito, afinal.

## Preparação para suas reuniões

Antes de uma reunião com pessoas de fora da sua empresa, The Machine cria uma tarefa: **Preparar-se para** a reunião. É um resumo breve:

- **Quem:** quem são essas pessoas, de acordo com sua Graph, com informações sobre o histórico delas quando disponíveis.
- **Organização:** o que a empresa faz, para quem e a que preço, quando isso for relevante para a reunião.
- **Até agora:** o que vocês conversaram, pediram e ofereceram, e em que ponto estão. Essas mensagens viram as fontes da tarefa depois da reunião.
- **Combinado antes:**, **Mudou desde então:** e **Ainda em aberto:** o que surgiu em reuniões anteriores com as mesmas pessoas. Cada linha informa a reunião ou a mensagem de origem.
- **Promessas em aberto:** o que você ou as outras pessoas ainda precisam cumprir, com base nas promessas da sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decidir ou levar:** o que definir ou levar, e o que provavelmente será importante para as outras pessoas.

A tarefa aparece na manhã de um dia de trabalho: no próprio dia da reunião, se ela for à tarde; caso contrário, no dia de trabalho anterior. Ela serve para consulta. Quando você a ler, marque como **Feito**. Uma promessa ou pergunta que exigir uma ação vira sua própria tarefa.

Pergunte sobre a reunião no chat dela ou adicione o que você sabe. The Machine responde ou inclui sua nota no resumo, por exemplo em **Decidir ou levar**, e aprende com ela. Nada é enviado a partir do resumo.

Reuniões anteriores contam quando há alguém de fora em ambas, independentemente do nome da reunião ou do endereço usado. The Machine lê as notas disponíveis na sua Machine: as suas, as do app de reunião ou as que recebeu por e-mail. Se não houver notas, usa a transcrição ou as notas do evento no calendário. As notas mais recentes têm mais peso, e um assunto resolvido depois não aparece como pendente.

Notas e mensagens do [Histórico](history.md) também contam, para que o resumo inclua reuniões anteriores ao início do uso.

Um resumo de Trabalho não lê notas pessoais nem nada da Machine de outra pessoa. O conteúdo fica com você: não é levado junto em um repasse e não pode ser enviado para revisão. Se não houver notas, essas linhas não aparecem.

O resumo usa o que já está na sua Machine. Para uma primeira reunião com alguém de uma empresa, também lê a página inicial do site da empresa.

Também faz uma busca rápida na web pelo nome da pessoa e pela empresa. Usa o provedor de busca configurado no OpenClaw ou, se não houver, sua conta do ChatGPT ou Claude, o que consome um pouco do plano. Se você usa uma chave de API da OpenAI ou outro modelo e não configurou um provedor, nada é pesquisado. Para desativar apenas a busca com a conta, defina `meeting_prep_signin_search` como `false` em `config.json`.

A busca recebe somente o nome público da pessoa, o nome da empresa e o site, nunca suas mensagens. Os resultados vêm com um link e são reutilizados por 30 dias. No ChatGPT, o modelo escolhe o link, sem que ninguém confira o conteúdo. Abra o link antes de confiar no que ele diz. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode ter um resumo antes mesmo de vocês trocarem uma palavra: o que a empresa faz, o que isso significa para você e, quando disponível, quem é a pessoa. Se você tiver apenas o primeiro nome, as informações encontradas na busca só serão usadas quando apontarem para uma única pessoa. Com **Buscar contatos de trabalho** desativado em Configurações, Segurança, nada é pesquisado nem consultado.

Uma reunião recorrente só recebe um resumo quando há novidades desde a última vez: uma mensagem, notas ou uma promessa. O resumo informa o que há de novo, não o que dizia o resumo anterior. Ele aparece depois que termina o horário da reunião anterior e, no máximo, para duas reuniões recorrentes por dia.

Uma reunião só com sua equipe recebe um resumo apenas quando as notas anteriores da mesma série, ou do mesmo título com alguém em comum, deixam algo pendente para você: uma ação sua, uma pergunta para você, uma decisão a tomar ou uma promessa sua. Ações que cabem somente aos colegas não geram um resumo. Ele não consulta informações sobre seus colegas e, quando possível, aparece na manhã do dia da reunião.

Se não houver nada útil para dizer, não há tarefa. Reuniões pessoais ou recusadas não geram tarefas. Se uma reunião mudar de horário, sua tarefa continua, com o novo horário. Uma tarefa descartada não volta a aparecer, e a tarefa de uma reunião cancelada é fechada automaticamente.

Quando uma atualização altera o conteúdo do resumo, os resumos das reuniões futuras em aberto são reescritos uma vez, no novo formato. O título, as fontes e o lugar na lista permanecem. Um resumo que você alterou, adiou ou fechou continua como está. O mesmo vale para uma reunião que começa nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**, a um toque do chat dela.
