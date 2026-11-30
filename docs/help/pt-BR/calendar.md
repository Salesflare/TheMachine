---
title: Calendário
area: calendar
summary: A semana que vem em um só lugar: reuniões, tarefas que vencem, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 907fe573ce632e69
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas que vencem naquele dia e tarefas adiadas para o dia em que voltam,
- acompanhamentos de trabalho que você passou para outras pessoas,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) dos e-mails de reservas e ingressos.

Uma reunião que aparece em dois calendários é exibida uma só vez. Um calendário compartilhado com você mostra os eventos da outra pessoa em tom esmaecido, com o primeiro nome dela. Esses eventos nunca geram uma tarefa. Eventos de dia inteiro ou de vários dias aparecem como eventos de dia inteiro em cada dia que ocupam. Na Agenda, uma viagem aparece primeiro em cada um dos dias; nas visualizações Semana e Mês, aparece como uma faixa ao longo desses dias, como “Viagem a Lisboa”.

Um plano feito em conjunto é uma única promessa, marcada como “Com” e com o nome da outra pessoa. Uma promessa sobre uma reunião naquele dia com a mesma pessoa aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status: **Preparação pronta**, **Preparando** ou **Tarefa**. Uma tarefa que parece concluída, porque você já respondeu ou porque sua execução detectou que ela foi concluída, não aparece como **Prazo**.

## Agenda, semana ou mês

- **Agenda** lista cada dia. Role para baixo para ver os dias seguintes ou para cima, ou toque em **Mostrar dias anteriores**, para ver os dias anteriores. Ela volta até uma semana antes de você conectar seu calendário e mostra uma linha no topo indicando a partir de que dia. Quando o [histórico](history.md) estiver disponível, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, mostra três dias.
- **Mês** mostra o mês inteiro. No computador, mostra até três itens por dia; no celular, mostra pontos, e tocar neles lista os eventos daquele dia.

**Hoje**, ‹ e › no topo permitem navegar pelas semanas ou pelos meses. A visualização escolhida fica salva naquele dispositivo.

Na grade semanal, eventos no mesmo horário aparecem lado a lado, sem perder a legibilidade. Os demais aparecem como **+N**. Toque para abrir aquele dia na agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar aqui, como a de outra pessoa ou uma com convidados, mostra os detalhes: quando e onde será e quem vai participar. Pessoas que o Graph conhece, além das organizações e dos projetos da reunião, têm links para suas páginas. **Abrir no Google Calendar** ou **Abrir no Outlook**, abaixo desses links, abre a reunião no respectivo serviço. Apenas visualizar não altera nada.

Uma sala de reunião reservada para uma reunião aparece abaixo do local, nunca como pessoa nem no seu Graph.

O link da reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para entrar.

Os arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**, cada um com um link para o local onde está. Sua Machine guarda apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento de aeroporto chega ao seu e-mail, sua Machine a adiciona a uma viagem. Reservas da mesma jornada ficam em uma só viagem, de qualquer uma das suas caixas de e-mail: o trem até o aeroporto, os voos, o carro, a hospedagem e a volta. As reservas são agrupadas quando as datas se sobrepõem ou quando uma começa no dia em que a outra termina.

A viagem aparece como uma faixa ao longo dos dias. Abra para ver cada reserva em ordem cronológica, com horários, endereço, código da reserva e assento.

Ingressos para um show, jogo, festival ou conferência criam um evento, um por evento, com o local, o código da reserva, o assento e o número de ingressos. Um segundo pedido para o mesmo evento é adicionado ao mesmo evento. Um ingresso reservado pela sua caixa de e-mail de trabalho é Trabalho. Caso contrário, é Pessoal. Ingressos para algo que acontece durante uma viagem são adicionados à viagem.

Para uma viagem futura, sua Machine indica o que está faltando, como **Nenhuma hospedagem reservada para 2 noites**, ou que não há nenhuma reserva para ir do aeroporto ao hotel. Essas linhas aparecem em tom esmaecido e com a etiqueta **Nenhuma reserva**. Se a viagem não tiver nenhuma hospedagem, não aparece nenhuma informação sobre noites.

- Cada linha informa de quem veio a reserva, como **Do Example Tickets**, e abre o e-mail correspondente.
- Se o e-mail gerou uma tarefa, como pagar pelos ingressos, **Abrir a tarefa** mostra essa tarefa.
- Uma reserva alterada atualiza a linha, e uma reserva cancelada desaparece. Quando todas as reservas são canceladas, a viagem ou o evento também desaparece.
- Uma reserva de outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

A maioria das confirmações inclui os detalhes em um formato que sua Machine consegue ler sem IA. Quando isso não acontece, como em um e-mail encaminhado ou de um site de reservas pequeno, seu [modelo](model.md) lê o e-mail em segundo plano, alguns de cada vez, e espera quando você está perto do limite de uso. Os e-mails de reservas do ano abrangido pelo [histórico](history.md) que sua Machine guarda são lidos em segundo plano quando esse histórico estiver disponível.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** é o resumo: decisões e itens de ação. **Transcrição** registra, palavra por palavra, o que foi dito. Ela começa recolhida, com a duração indicada. Toque em **Mostrar** para abrir.

Se não carregarem, o sistema tenta novamente por conta própria por cerca de meio minuto. Depois, toque em **Tentar de novo**.

Cada uma tem opções próprias de **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** em formato Markdown ou texto, **Editar** e **Remover**. Toque duas vezes para remover. O que for adicionado a uma delas fica nela. Em uma reunião que você pode alterar, toque em **Notas** abaixo do formulário para abrir as notas.

Quando [Zoom](zoom.md), [Google Meet](google-meet.md) ou [Granola](granola.md) está conectado, as notas aparecem em Notas e a transcrição em Transcrição, identificadas como **Do Zoom**, **Do Google Meet** ou **Do Granola**. Elas nunca substituem o que você adicionou: se houver as duas, ambas aparecem.

As notas também podem ser adicionadas ao evento da reunião no calendário depois que ela começar, ou chegar por e-mail do Zoom ou do Gemini. Depois que a reunião termina, The Machine cria tarefas com base nelas apenas para próximos passos claros. Se as mesmas notas chegarem por dois meios, é criada uma única tarefa, com a reunião como origem: “Fonte: notas da” reunião.

Uma reunião com transcrição e sem notas tem a opção **Gerar notas**. The Machine cria as notas com base na transcrição: um resumo curto, decisões e itens de ação com a pessoa responsável, no idioma da reunião.

A mensagem **Escrevendo as notas…** aparece, e o processo continua mesmo que você feche a reunião. Uma reunião longa pode levar alguns minutos, usando seu próprio modelo. As notas indicam **Escritas pela The Machine** e nunca substituem as notas que você adicionou.

The Machine também pode adicioná-las. Peça isso no chat de uma tarefa, por exemplo: “adicione esta transcrição à reunião de hoje sobre o quadro”. Uma transcrição vai para Transcrição, e um resumo vai para Notas. Reuniões com notas ou transcrições mostram **Notas** ou **Transcrição** no Calendário.

The Machine lê ambas para identificar os acompanhamentos da reunião. Eles são de Trabalho ou Pessoal, assim como a reunião, e só são enviados à sua equipe quando a reunião também é.

A reunião abre com esses detalhes onde quer que você a encontre: em uma linha do tempo, em uma busca de mensagens ou como origem de uma tarefa. **Convite original**, na parte inferior, mostra o convite como foi recebido.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google por aqui. O Outlook e outros calendários são apenas para visualização. **Novo evento** adiciona um evento. No celular, fica em **+** na barra superior. Escolha o calendário, um título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou em **Excluir** para removê-lo. Toque duas vezes para excluir.

**Onde** sugere lugares enquanto você digita: primeiro, os que você já usou e suas organizações; depois, endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Apenas as palavras que você digitar são enviadas para a busca. Escolha uma sugestão ou mantenha o texto que você escreveu.

**Convidar** adiciona pessoas do seu Graph ou qualquer endereço de e-mail. Essa opção só aparece no seu próprio calendário. As pessoas convidadas aparecem acima do botão, que informa quantas são: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém recebe um convite ou uma atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar uma retirada. Ela mostra exatamente o que vai mudar, e só será alterada quando você tocar em **Adicionar**, **Salvar** ou **Excluir**.

Ainda não tem reuniões? Se não houver um calendário conectado, **Conecte seu calendário** abre Conexões. Conecte o [Google Calendar](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com seu outro calendário

Quando uma reunião de trabalho se sobrepõe a algo no seu calendário pessoal, ou vice-versa, The Machine cria uma tarefa sobre o evento mais recente. Ela pode escrever uma mensagem curta para pedir que ele seja remarcado ou sugerir recusá-lo. Nada é enviado até você aprovar.

Se um evento se sobrepõe a vários outros, é criada uma tarefa sobre esse evento. Um novo conflito é adicionado a ela enquanto estiver em aberto. Depois que a tarefa for concluída ou descartada, só uma reunião criada ou alterada posteriormente fará com que ela volte.

Eventos de dia inteiro, com status livre ou provisórios nunca são considerados, e cada conflito aparece uma vez. O local de trabalho, o tempo de concentração e a ausência do escritório do Google também não contam. O mesmo vale para um bloqueio criado por você que inclua outras reuniões, como um dia no escritório: apenas as reuniões dentro dele podem entrar em conflito. Um bloqueio sem outras pessoas nem reuniões, como um voo, ainda pode entrar em conflito com um evento que tenha outras pessoas.

Uma tarefa de Trabalho apenas informa que há um conflito, então sua equipe nunca vê o evento pessoal. Só você vê com o que ele entra em conflito: primeiro os dois primeiros eventos, depois a quantidade dos demais. Uma tarefa que você não fez nada para resolver é encerrada automaticamente quando o conflito está em outra tarefa ou quando, na verdade, não havia conflito.

## Prepare-se para suas reuniões

Antes de uma reunião com pessoas de fora da sua empresa, The Machine cria uma tarefa: **Prepare-se para** a reunião. É um resumo breve:

- **Quem:** quem são, de acordo com seu Graph, e algo sobre o histórico profissional delas, quando disponível.
- **Organização:** o que a empresa delas faz, para quem e a que preço, quando isso for importante para a reunião.
- **Até agora:** o que vocês conversaram, pediram e ofereceram, e em que ponto está. Depois da reunião, essas mensagens aparecem como fontes da tarefa.
- **Combinado anteriormente:**, **Mudou desde então:** e **Ainda em aberto:** o que surgiu em reuniões anteriores com as mesmas pessoas, com cada linha indicando a reunião ou mensagem de origem.
- **Promessas em aberto:** o que você ou elas ainda precisam cumprir, com base nas promessas na sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decidir ou levar:** o que precisa ser decidido ou levado e o que provavelmente será importante para elas.

O resumo aparece na manhã de um dia útil: no próprio dia da reunião, se ela for à tarde; caso contrário, no dia útil anterior. Ele é para você ler. O status muda para **Feito** quando você terminar. Qualquer promessa ou pergunta que exija uma ação vira uma tarefa separada.

Pergunte sobre a reunião no chat dela ou adicione o que você sabe. The Machine responde ou incorpora sua observação ao resumo, por exemplo, em **Decidir ou levar**, e aprende com ela. Nada é enviado a partir do resumo.

Reuniões anteriores são consideradas quando alguém de fora participa de ambas, não importa como foram chamadas nem qual endereço essa pessoa usou. The Machine lê as notas que sua Machine tem: as suas, as do aplicativo de reuniões ou as que ele enviou por e-mail. Se não houver, usa a transcrição ou as notas do evento no calendário. As mais recentes têm mais peso, e um ponto resolvido depois não aparece como em aberto.

Notas e mensagens do [Histórico](history.md) também são consideradas, para que o resumo inclua reuniões anteriores ao início do uso.

Um resumo de trabalho não lê notas pessoais nem nada da Machine de outra pessoa. O texto fica com você: um repasse nunca o leva junto, e ele não pode ser enviado para revisão. Se não houver notas, essas linhas não aparecem.

O resumo usa o que já está na sua Machine. Para uma primeira reunião com alguém de uma empresa, ele também consulta a página inicial do site da empresa.

Também é feita uma busca rápida na web pelo nome da pessoa e pela empresa. É usado o provedor de busca configurado no OpenClaw ou, se não houver, seu login no ChatGPT ou no Claude, que consome uma pequena parte do seu plano. Se você usar uma chave de API da OpenAI ou outro modelo sem configurar um provedor, nada será pesquisado. Para desativar somente a busca feita com o login, defina `meeting_prep_signin_search` como `false` em `config.json`.

Somente o nome público da pessoa, o nome da empresa e o site são enviados para a busca, nunca suas mensagens. Os resultados vêm com um link e são reutilizados por 30 dias. No ChatGPT, o modelo escolhe o link e ninguém verifica o conteúdo. Abra o link antes de confiar nas informações. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode ter um resumo antes mesmo de vocês trocarem uma palavra: o que a empresa faz, o que isso significa para você e, quando possível, quem é a pessoa. Se você tiver apenas o primeiro nome, os resultados da busca só serão usados quando apontarem para uma única pessoa. Com **Buscar contatos de trabalho** desativado, em Configurações, Segurança, nada é consultado ou pesquisado.

Uma reunião recorrente só recebe um resumo quando há algo novo desde a última vez: uma mensagem, notas ou uma promessa. O resumo informa o que mudou, não o que dizia o resumo anterior. Ele aparece depois do fim da reunião anterior, para no máximo duas reuniões recorrentes por dia.

Uma reunião apenas com sua equipe recebe um resumo somente quando as notas anteriores da mesma série, ou do mesmo título com alguém em comum, indicam algo que depende de você: uma etapa sua em aberto, uma pergunta para você, uma decisão que ainda precisa ser tomada ou uma promessa sua. Etapas que cabem apenas aos colegas não geram um resumo. Ele não pesquisa sobre seus colegas e, quando possível, aparece na manhã do dia da reunião.

Se não houver nada útil para dizer, nenhuma tarefa é criada. Reuniões pessoais ou recusadas não geram tarefas. Se uma reunião mudar de horário, a tarefa continua sendo a mesma, no novo horário. Uma tarefa descartada não volta, e a tarefa de uma reunião cancelada é encerrada automaticamente.

Quando uma atualização altera o conteúdo de um resumo, os resumos de reuniões futuras em aberto são reescritos uma vez, com as informações novas. O título, as fontes e a posição na lista permanecem iguais. Um resumo que você alterou, adiou ou fechou não muda. O mesmo vale para reuniões que começam nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**, a um toque do chat.
