---
title: Calendário
area: calendar
summary: A semana à frente em um só lugar: reuniões, tarefas que vencem, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 5e21b7b7c1096954
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas que vencem naquele dia e tarefas adiadas para o dia em que voltam,
- acompanhamentos de trabalhos que você passou adiante,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) das reservas e dos ingressos que chegam por e-mail.

Uma reunião que está em dois calendários aparece uma só vez. Um calendário compartilhado com você mostra os eventos da outra pessoa em uma cor mais apagada, com o primeiro nome dela. Esses eventos nunca geram tarefas. Eventos de dia inteiro e de vários dias aparecem como eventos de dia inteiro em cada dia que ocupam. Na Agenda, uma viagem aparece primeiro em cada um dos seus dias. Na Semana e no Mês, aparece como uma faixa que se estende por esses dias, como "Viagem a Lisboa".

Um plano feito em conjunto é uma promessa, identificada com "Com" e o nome da outra pessoa. Uma promessa sobre uma reunião naquele dia com a mesma pessoa aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status dela: **Preparação pronta**, **Preparando** enquanto a The Machine trabalha nela ou **Tarefa**. Uma tarefa que parece concluída, porque você já respondeu ou porque a execução confirmou que ela foi feita, não aparece como **Vence**.

## Agenda, semana ou mês

- **Agenda** mostra cada dia. Role para baixo para ver os próximos dias ou para cima, ou toque em **Mostrar dias anteriores**, para ver os anteriores. Ela volta até uma semana antes de você conectar o calendário, e uma linha no topo informa a partir de qual dia. Quando o [histórico](history.md) estiver disponível, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, mostra três dias.
- **Mês** mostra o mês inteiro. No computador, aparecem até três itens por dia. No celular, aparecem pontos. Toque em um dia para ver a lista de itens.

**Hoje**, ‹ e ›, no topo, permitem navegar pelas semanas ou pelos meses. A visualização escolhida fica salva nesse dispositivo.

Na grade semanal, eventos no mesmo horário ficam lado a lado, sem comprometer a leitura. Os demais aparecem como **+N**. Toque para abrir aquele dia na agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Se não for possível alterar a reunião por aqui, como quando ela pertence a outra pessoa ou tem convidados, os detalhes serão exibidos: quando, onde e quem. As pessoas que sua Graph conhece, além das organizações e dos projetos relacionados à reunião, têm links para suas páginas. Se o convite não tiver o nome de alguém, essa pessoa aparece com o nome que sua Graph conhece ou, se não houver um, com o endereço dela.

Em uma reunião com uma tarefa, a linha abre a reunião e o status dela (**Tarefa**, **Preparação pronta**) abre a tarefa. No celular, abra a reunião e toque na tarefa em **Tarefa**.

**Abrir no Google Calendar** ou **Abrir no Outlook**, no menu **⋮** no canto superior direito, abre a reunião no respectivo calendário. Apenas visualizar não altera nada.

Uma sala de reunião reservada para uma reunião aparece em "onde", nunca como pessoa ou na sua Graph.

O link de uma reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para participar.

Os arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**. Cada um tem um link para o local onde está. Sua Machine guarda apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento no aeroporto chega por e-mail, sua Machine a adiciona a uma viagem. As reservas de uma mesma jornada ficam em uma só viagem, de qualquer uma das suas caixas de e-mail: o trem até o aeroporto, os voos, o carro, a hospedagem e a volta. As reservas ficam juntas quando os dias se sobrepõem ou quando uma termina onde a próxima começa.

A viagem aparece como uma faixa que se estende pelos seus dias. Abra-a para ver cada reserva em ordem cronológica, com horários, endereço, código da reserva e assento.

Ingressos para um show, uma partida, um festival ou uma conferência criam um evento, um por evento, com o local, o código da reserva, o assento e o número de ingressos. Um segundo pedido para o mesmo evento fica no mesmo evento. Um ingresso reservado pela sua caixa de e-mail de trabalho é de Trabalho. Caso contrário, é Pessoal. Ingressos para algo que acontece durante uma viagem ficam na viagem.

Se ainda houver tempo até a viagem, sua Machine informa o que falta, como **Nenhuma hospedagem reservada para 2 noites** ou que não há reserva para ir do aeroporto ao hotel. Essas linhas aparecem em uma cor mais apagada e com a etiqueta **Nenhuma reserva**. Se não houver hospedagem na viagem, não aparece nenhuma informação sobre as noites.

- Cada linha informa de onde veio a reserva, como **Do Example Tickets**, e abre o e-mail correspondente.
- Se uma tarefa tiver sido criada a partir do e-mail, como pagar os ingressos, **Abrir a tarefa** mostra essa tarefa.
- Se uma reserva for alterada, a linha será atualizada. Se for cancelada, ela desaparecerá. Quando todas as reservas forem canceladas, a viagem ou o evento também desaparecerá.
- Uma reserva de outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

A maioria das confirmações traz os detalhes em um formato que sua Machine consegue ler sem IA. Se isso não acontecer, como em um e-mail encaminhado ou em um site de reservas pequeno, seu [modelo](model.md) lê o e-mail em segundo plano, alguns de cada vez, e aguarda quando você está perto do limite de uso. Os e-mails de reserva do ano incluído no [histórico](history.md) da sua Machine são lidos em segundo plano depois que o histórico estiver disponível.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** é o resumo: decisões e tarefas. **Transcrição** registra palavra por palavra o que foi dito. Ela começa recolhida e mostra a duração. Toque em **Mostrar** para abrir.

Se não carregarem, elas tentam carregar de novo automaticamente por cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada parte tem seus próprios comandos **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para um arquivo Markdown ou de texto, **Editar** e **Remover**. Toque duas vezes para remover. O que você adiciona a uma parte fica nela. Em uma reunião que você pode alterar, **Notas**, abaixo do formulário, abre as notas.

Quando [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md) está conectado, as notas do serviço aparecem em Notas e a transcrição aparece em Transcrição, identificadas como **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola**, **Do Fireflies** ou **Do Notion**. Elas nunca substituem o que você adicionou. Quando as duas versões estão disponíveis, ambas aparecem.

As notas também podem chegar no evento da reunião no calendário, adicionadas depois que ela começou, ou por e-mail do Zoom ou do Gemini. Depois que a reunião termina, a The Machine cria tarefas a partir delas somente para próximos passos claros. Se as mesmas notas chegarem por dois caminhos, será criada uma só tarefa, com a reunião como origem: "Origem: notas de" a reunião.

As promessas feitas a você em uma reunião também contam, inclusive nas notas encaminhadas por um colega de equipe. Dois casos precisam de uma confirmação antes: alguém com quem você nunca tratou dizer que você concordou em fazer um trabalho de graça, baixar um preço ou fazer um pagamento; e um pedido para enviar itens a um endereço que você nunca usou.

Quando as notas ou a transcrição de uma reunião chegam, a The Machine escreve suas próprias notas automaticamente, identificadas como **A The Machine, com contexto**. Elas aparecem ao lado das suas e das notas do aplicativo, sem substituí-las.

Elas incluem um resumo curto, decisões e tarefas com quem vai realizá-las, no idioma da reunião, além de uma ou duas seções que sejam úteis para aquele tipo de reunião, como objeções em uma conversa de vendas. Para acertar nomes e funções, a The Machine lê a transcrição ou, se não houver uma, as notas do aplicativo, quem foi convidado segundo a sua Graph, reuniões anteriores com essas pessoas e promessas em aberto.

Os nomes que a transcrição registrou incorretamente aparecem como sua Graph os conhece. Quando não tiver certeza, a The Machine avisa: "Dentrion (provavelmente Deltrian)". Uma pessoa sem nome só recebe um nome quando está claro quem é. A função ou a organização de alguém mencionada na reunião aparece em **Pessoas**, e sua Graph aprende essa informação.

**Conferido com a apresentação** lista números, nomes ou fatos mencionados na reunião que diferem do que aparece em um arquivo compartilhado. A The Machine verifica arquivos enviados por e-mail aos convidados perto do horário da reunião e seus próprios documentos relacionados, de [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Os nomes dos arquivos verificados são informados.

A análise acontece uma vez por reunião, usando seu modelo em segundo plano mais econômico e respeitando seus limites de uso. Enquanto as notas são escritas, a reunião mostra **Escrevendo as notas…**. Se não for possível concluir, aparece **Tentar de novo**.

A The Machine também pode adicioná-las. Peça isso em uma tarefa, por exemplo: "adicione esta transcrição à reunião de equipe de hoje". Uma transcrição vai para Transcrição; um resumo, para Notas. No Calendário, uma reunião com notas ou transcrição mostra **Notas** ou **Transcrição**.

A The Machine lê as duas partes para identificar os follow-ups da reunião. Eles são de Trabalho ou Pessoais, como a reunião, e só vão para sua equipe quando a reunião também for de Trabalho.

Você pode abrir os detalhes da reunião onde quer que a encontre: em uma linha do tempo, em uma busca de mensagens ou como origem de uma tarefa. **Convite original**, no menu **⋮** no canto superior direito, mostra o convite como chegou. No celular, ele abre em uma tela própria. Toque em **Voltar**, no canto superior esquerdo, ou use o botão Voltar do celular para voltar ao que estava vendo.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google por aqui. O Outlook e os outros calendários só permitem visualizar. **Novo evento** adiciona um evento. No celular, fica em **+**, na barra superior. Escolha o calendário, um título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou toque em **Excluir**. Toque duas vezes para excluir.

**Onde** sugere lugares enquanto você digita: primeiro, os que você já usou e os das suas organizações. Depois, aparecem endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Somente as palavras digitadas são enviadas para a busca. Escolha uma sugestão ou mantenha o texto que você escreveu.

Em uma Machine hospedada por você, também é possível escolher sua própria busca de endereços Photon ou desativá-la: `place_search` em `config.json`.

**Convidar** adiciona pessoas da sua Graph ou qualquer endereço de e-mail. Essa opção só aparece no seu próprio calendário. As pessoas convidadas aparecem acima do botão, que informa quantas são: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém recebe um convite ou uma atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar um local de embarque. Ela mostra exatamente o que vai mudar. A alteração só acontece quando você toca em **Adicionar**, **Salvar** ou **Excluir**.

Ainda não tem reuniões? Se você não tiver um calendário conectado, **Conecte seu calendário** abre Conexões. Conecte o [Google Calendar](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com seu outro calendário

Quando uma reunião de trabalho coincide com algo do seu calendário pessoal, ou vice-versa, a The Machine cria uma tarefa sobre o evento mais recente. Ela pode preparar uma mensagem curta para mudar o horário ou oferecer a opção de recusar. Nada é enviado até você aprovar.

Um evento que coincide com vários outros gera uma só tarefa sobre ele. Se surgir um novo conflito enquanto a tarefa estiver em aberto, ele será adicionado a ela. Depois que a tarefa for concluída ou descartada, só uma reunião criada ou alterada mais tarde fará o conflito aparecer de novo.

Eventos de dia inteiro, com status livre ou provisório nunca contam, e cada conflito aparece uma vez. O local de trabalho, o tempo de foco e o status de ausência do Google também não contam. O mesmo vale para um bloqueio criado por você que inclua outras reuniões, como um dia no escritório: só as reuniões dentro dele podem entrar em conflito. Um bloqueio sem outras pessoas nem reuniões, como um voo, ainda pode entrar em conflito com um evento que tenha outras pessoas.

Uma tarefa de Trabalho só informa que existe um conflito, então sua equipe nunca vê o evento pessoal. Só você vê com o que ele coincide: os dois primeiros eventos e, depois, quantos outros há. Uma tarefa em que você não fez nada é encerrada automaticamente quando o conflito está em outra tarefa ou não era um conflito, afinal.

## Prepare-se para suas reuniões

Antes de uma reunião com pessoas de fora da sua empresa, a The Machine cria uma tarefa: **Preparar-se para** a reunião. É um resumo curto com informações úteis:

- **Quem:** quem são essas pessoas, segundo sua Graph, e informações sobre a trajetória delas, quando disponíveis.
- **Organização:** o que a empresa delas faz, para quem e a que preço, quando isso for relevante para a reunião.
- **Até agora:** o que vocês conversaram, pediram e ofereceram, e em que ponto estão. Depois da reunião, essas mensagens aparecem como fontes da tarefa.
- **Combinado antes:**, **Mudou desde então:** e **Ainda em aberto:** o que surgiu em reuniões anteriores com as mesmas pessoas. Cada linha mostra a reunião ou a mensagem de onde veio.
- **Promessas em aberto:** o que você ou essas pessoas ainda precisam fazer, com base nas promessas da sua Machine.
- **Dúvidas em aberto:** o que ainda não foi respondido.
- **Decidir ou levar:** o que precisa ser decidido ou levado, e o que provavelmente será importante para essas pessoas.

Quando chegarem novas mensagens sobre a reunião, o conteúdo delas aparece no início, em **Mudou desde então:**, e o restante do resumo continua igual.

O resumo chega na manhã de um dia útil: no próprio dia da reunião, se ela for à tarde; caso contrário, no dia útil anterior. Ele é para você ler: marque **Feito** depois de ler. Uma promessa ou dúvida que exija uma ação tem sua própria tarefa.

Pergunte sobre a reunião no chat dela ou adicione o que você sabe. A The Machine responde ou incorpora sua observação ao resumo, por exemplo em **Decidir ou levar**, e aprende com ela. Nada é enviado a partir do resumo.

**Pratique esta reunião** é uma prévia antecipada e fica desativada até que `meeting_practice` seja ativado no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Quando estiver ativada, escolha **Pratique esta reunião** se um resumo de Trabalho tiver histórico e algo a resolver. Se quiser, adicione um objetivo. Digite ou use o microfone, confira as palavras e toque em **Responder**. Uma simulação faz até três perguntas com base no resumo e nas suas respostas. Ela não sabe o que ninguém está pensando. Se houver uma voz local disponível, ela pode ler as perguntas em voz alta depois que você usar o microfone.

Uma reunião sobre a qual você acabou de enviar um e-mail muitas vezes já tem uma tarefa e, nesse caso, não recebe um resumo. **Pratique esta reunião** aparece nessa tarefa até o início da reunião e usa o que a tarefa e as mensagens dizem.

Quando o [Converse ao vivo](talk-live.md) estiver configurado, escolha **Pratique por voz** para ensaiar em voz alta. O lado simulado fala primeiro e reage ao que você diz, por até 10 minutos. As falas aparecem como **Simulação**. Se não houver resposta, a The Machine avisa em poucos segundos. Escolha **Tentar de novo**. Nada do que for dito fica salvo no chat da tarefa.

Depois de uma resposta, escolha **Ver feedback** para receber uma oportunidade perdida e uma resposta melhor, se houver informações suficientes no resumo. A prática usa as configurações do seu modelo e da entrada de voz. Ela não pode aprovar nada, enviar mensagens, fazer promessas nem ensinar a The Machine. Escolha **Praticar de novo** para fazer outra rodada ou feche para descartá-la. Use o chat normal para as alterações que quiser manter.

Reuniões anteriores contam quando incluem alguém de fora, independentemente do nome da reunião ou do endereço usado por essa pessoa. A The Machine lê as notas que sua Machine tem: as suas, as do aplicativo de reunião ou as que foram enviadas por e-mail. Se não houver notas, ela usa a transcrição ou as notas do evento no calendário. As mais recentes têm mais peso, e um assunto resolvido depois não aparece como em aberto.

Notas e mensagens do [Histórico](history.md) também contam. Assim, o resumo pode incluir reuniões de antes de você começar a usar a The Machine.

Um resumo de Trabalho não lê notas pessoais nem nada da Machine de outra pessoa. Talvez você leia o resumo em uma tela compartilhada. Por isso, e-mails na sua caixa de trabalho que levaram apenas a tarefas Pessoais também ficam de fora, como uma pergunta sobre fotos de uma festa. O conteúdo do resumo fica só com você: um repasse não o leva junto, e ele não pode ser enviado para revisão. Sem notas, essas linhas não aparecem.

A The Machine usa o que já está na sua Machine. Para uma primeira reunião com alguém de uma empresa, também consulta a página inicial do site da empresa.

A The Machine também faz uma busca rápida na web pelo nome da pessoa e da empresa. Usa sua conta do ChatGPT ou do Claude, consumindo um pouco do plano. Se você configurar um provedor de busca no OpenClaw, ela usará esse provedor. Se você usar uma chave de API da OpenAI ou outro modelo e não tiver um provedor configurado, nada será pesquisado. Para desativar somente a busca feita com a conta conectada, defina `meeting_prep_signin_search` como `false` em `config.json`.

Somente o nome público da pessoa, o nome da empresa e o site são enviados para a busca, nunca suas mensagens. Os resultados vêm com um link e são reutilizados por 30 dias. No ChatGPT, o modelo informa o link, mas nada verifica o conteúdo. Abra o link antes de confiar nas informações. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode receber um resumo antes mesmo de vocês trocarem uma palavra: o que a empresa faz, o que isso significa para você e, quando disponível, quem é a pessoa. Se você souber apenas o primeiro nome, a The Machine só usa o resultado da busca quando ele aponta para uma única pessoa. Com **Buscar contatos de trabalho** desativado em Configurações, Segurança, nada é consultado ou pesquisado.

Uma reunião recorrente só recebe um resumo quando há algo novo desde a última vez: uma mensagem, notas ou uma promessa. O resumo mostra o que mudou, não o que o resumo anterior dizia. Ele chega depois que o horário da reunião anterior passa, para no máximo duas reuniões recorrentes por dia.

Uma reunião apenas com sua própria equipe só recebe um resumo quando as notas anteriores da mesma série, ou com o mesmo título e alguém em comum, deixam algo para você: uma tarefa sua em aberto, uma pergunta dirigida a você, uma decisão a tomar ou uma promessa que você fez. Tarefas que só os colegas precisam cumprir não geram um resumo. A The Machine não pesquisa seus colegas, e o resumo chega, quando possível, na manhã do dia da reunião.

Se não houver nada útil a dizer, nenhuma tarefa será criada. Reuniões pessoais ou recusadas não geram tarefas. Se o horário da reunião mudar, a tarefa continua sendo a mesma, no novo horário. Uma tarefa descartada não volta, e a tarefa de uma reunião cancelada é encerrada automaticamente.

Quando uma atualização altera o conteúdo de um resumo, os resumos de reuniões futuras em aberto são reescritos uma vez, no novo formato. O título, as fontes e o lugar na lista continuam iguais. Um resumo que você alterou, adiou ou encerrou permanece como está, assim como o de uma reunião que começa nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**, a um toque de distância do chat dela.
