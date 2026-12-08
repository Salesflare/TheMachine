---
title: Calendário
area: calendar
summary: A semana à frente em um só lugar: reuniões, tarefas com prazo, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: a4eab43b6e90404d
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas com prazo naquele dia e tarefas adiadas para o dia em que voltam,
- acompanhamentos do trabalho que você passou adiante,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) dos e-mails de reservas e ingressos.

Uma reunião que aparece em dois calendários é exibida uma só vez. Um calendário compartilhado com você mostra os eventos da outra pessoa em tom esmaecido, com o primeiro nome dela. Esses eventos nunca geram uma tarefa. Eventos que duram o dia todo ou vários dias aparecem como eventos de dia inteiro em cada dia que ocupam. Em **Agenda**, uma viagem aparece primeiro em cada um de seus dias. Em **Semana** e **Mês**, aparece como uma faixa que se estende por todos os dias, como “Viagem a Lisboa”.

Um plano feito em conjunto é uma promessa, marcada com “Com” e o nome da outra pessoa. Uma promessa sobre uma reunião naquele dia com a mesma pessoa aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status dela: **Preparação pronta**, **Preparando** ou **Tarefa**. Uma tarefa que parece concluída, porque você já respondeu ou porque a execução identificou que ela foi concluída, não aparece como **Vence**.

## Agenda, semana ou mês

- **Agenda** lista cada dia. Role para baixo para ver os próximos dias ou para cima, ou toque em **Mostrar dias anteriores**, para ver os dias anteriores. A agenda volta até uma semana antes de você conectar seu calendário, e uma linha no topo indica a partir de qual dia. Quando o [histórico](history.md) estiver disponível, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, mostra três dias.
- **Mês** mostra o mês inteiro. No computador, mostra até três itens por dia. No celular, mostra pontos, e tocar em um deles lista os itens daquele dia.

**Hoje**, ‹ e › no topo permitem navegar pelas semanas ou pelos meses. A visualização escolhida fica salva naquele dispositivo.

Na grade semanal, eventos no mesmo horário aparecem lado a lado, mas continuam fáceis de ler. Os demais aparecem como **+N**. Toque para abrir aquele dia na agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar por aqui, como uma reunião de outra pessoa ou com convidados, mostra os detalhes: quando, onde e quem. Pessoas que sua Graph conhece, além das organizações e dos projetos associados à reunião, têm links para suas páginas. **Abrir no Google Calendar** ou **Abrir no Outlook**, logo abaixo, abre a reunião nesse serviço. Só visualizar não altera nada.

Uma sala de reunião reservada para um evento aparece abaixo de onde, nunca como pessoa nem na sua Graph.

Um link de reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para entrar.

Arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**, cada um com um link para o local onde está. Sua Machine guarda apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento de aeroporto chega ao seu e-mail, sua Machine a adiciona a uma viagem. Reservas para o mesmo trajeto ficam em uma única viagem, de qualquer uma das suas caixas de e-mail: o trem até o aeroporto, os voos, o carro, a hospedagem e a volta. As reservas são agrupadas quando os dias se sobrepõem ou quando uma começa no fim da outra.

A viagem aparece como uma faixa que se estende por todos os dias. Abra para ver cada reserva em ordem de horário, com os horários, o endereço, o código da reserva e o assento.

Ingressos para um show, uma partida, um festival ou uma conferência criam um evento, um para cada ocasião, com o local, o código da reserva, o assento e o número de ingressos. Um segundo pedido para o mesmo evento é adicionado ao evento existente. Um ingresso reservado pela sua caixa de e-mail de trabalho é marcado como Trabalho. Caso contrário, é Pessoal. Ingressos para algo que acontece durante uma viagem são adicionados à viagem.

Para uma viagem que ainda vai acontecer, sua Machine indica o que está faltando, como **Nenhuma hospedagem reservada para 2 noites**, ou que não há reserva para ir do aeroporto ao hotel. Essas linhas aparecem esmaecidas e marcadas como **Nenhuma reserva**. Uma viagem sem hospedagem não informa nada sobre as noites.

- Cada linha indica de quem veio a reserva, como **Do Example Tickets**, e abre o e-mail correspondente.
- Se uma tarefa veio do e-mail, como pagar os ingressos, **Abrir a tarefa** mostra a tarefa.
- Uma reserva alterada atualiza a linha, e uma reserva cancelada é removida. Quando todas as reservas são canceladas, a viagem ou o evento também é removido.
- Uma reserva de outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

A maioria das confirmações traz os detalhes em um formato que sua Machine consegue ler sem IA. Se isso não acontecer, como em um e-mail encaminhado ou em um site de reservas pequeno, seu [modelo](model.md) lê o e-mail em segundo plano, alguns de cada vez, e aguarda quando você está perto do limite de uso. Os e-mails de reserva do ano coberto pelo [histórico](history.md) que sua Machine mantém são lidos em segundo plano assim que o histórico estiver disponível.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** é o resumo: decisões e itens de ação. **Transcrição** registra, palavra por palavra, o que foi dito. Ela começa recolhida e mostra a duração. **Mostrar** abre a transcrição.

Se elas não carregarem, o sistema tenta novamente por conta própria por cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada parte tem as próprias opções **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para um arquivo Markdown ou de texto, **Editar** e **Remover** (toque duas vezes). O conteúdo de uma parte fica nela. Em uma reunião que você pode alterar, **Notas**, abaixo do formulário, abre as notas.

Com [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) ou [Notion](notion.md) conectado, as notas do serviço aparecem em Notas e a transcrição aparece em Transcrição, marcada como **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola** ou **Do Notion**. Elas nunca substituem o que você adicionou. Se houver conteúdo dos dois tipos, os dois aparecem.

As notas também podem chegar no próprio evento da reunião no calendário, adicionadas depois que ela começou, ou por e-mail do Zoom ou Gemini. Depois que a reunião termina, The Machine cria tarefas a partir delas apenas para os próximos passos claros. Se as mesmas notas chegarem por dois caminhos, será criada uma só tarefa, com a reunião como origem: “Origem: notas da” reunião.

Uma reunião com transcrição e sem notas tem a opção **Gerar notas**. The Machine cria as notas com base na transcrição: um resumo curto, decisões e itens de ação com responsáveis, no idioma da reunião.

A mensagem **Escrevendo as notas…** aparece, e o processo continua quando você fecha a reunião. Uma reunião longa leva alguns minutos e usa seu próprio modelo. As notas indicam **Escrito pela The Machine** e nunca substituem as notas que você adicionou.

The Machine também pode adicioná-las. Peça isso no chat de uma tarefa, por exemplo: “adicione esta transcrição à reunião de equipe de hoje”. Uma transcrição vai para Transcrição e um resumo vai para Notas. Uma reunião com notas ou transcrição mostra **Notas** ou **Transcrição** no Calendário.

The Machine lê as duas partes para identificar os acompanhamentos da reunião. Eles são de Trabalho ou Pessoais, conforme a reunião, e só vão para sua equipe se a reunião também for compartilhada com ela.

A reunião abre com esses detalhes onde quer que você a encontre: na linha do tempo, em uma busca de mensagens ou como origem de uma tarefa. **Convite original**, no fim, mostra o convite como chegou.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google por aqui. O Outlook e outros calendários são somente para visualização. **Novo evento** adiciona um evento. No celular, essa opção fica em **+**, na barra superior. Escolha o calendário, um título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou **Excluir** para removê-lo (toque duas vezes).

**Onde** sugere lugares conforme você digita: primeiro os que você já usou e suas organizações, depois endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Só as palavras que você digitar são enviadas para a busca. Escolha uma sugestão ou mantenha o texto que você escreveu.

**Convidar** adiciona pessoas da sua Graph ou qualquer endereço de e-mail. Essa opção só aparece no seu próprio calendário. As pessoas convidadas aparecem acima do botão, que indica quantas são: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém recebe convite nem atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar um embarque. Ela mostra exatamente o que vai mudar. A alteração só acontece quando você toca em **Adicionar**, **Salvar** ou **Excluir**.

Ainda não há reuniões? Sem um calendário conectado, **Conecte seu calendário** abre Conexões. Conecte o [Google Calendar](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com seu outro calendário

Quando uma reunião de trabalho coincide com algo do seu calendário pessoal, ou vice-versa, The Machine cria uma tarefa sobre o evento mais recente. Ela pode criar um recado curto para remarcar ou oferecer a opção de recusar o convite. Nada é enviado até você aprovar.

Um evento que coincide com vários outros gera uma tarefa só, sobre aquele evento. Uma nova sobreposição é adicionada à tarefa enquanto ela estiver em aberto. Depois que ela for concluída ou descartada, só uma reunião criada ou alterada mais tarde fará com que apareça de novo.

Eventos de dia inteiro, marcados como livres ou provisórios nunca contam, e cada conflito aparece uma vez. Local de trabalho, tempo de concentração e ausência do Google também não contam. Um bloqueio criado por você que contém outras reuniões, como um dia no escritório, também não conta. Só as reuniões dentro dele podem gerar conflitos. Um bloqueio sem outras pessoas e sem reuniões, como um voo, ainda pode gerar conflito com um evento que tenha outras pessoas.

Uma tarefa de Trabalho apenas indica que há um conflito, então sua equipe nunca vê o evento pessoal. Só você vê com o que ele coincide: os dois primeiros eventos e, em seguida, quantos outros há. Uma tarefa sobre a qual você não fez nada é fechada automaticamente quando o conflito está em outra tarefa ou quando não era um conflito, afinal.

## Prepare-se para suas reuniões

Antes de uma reunião com pessoas de fora da sua empresa, The Machine cria uma tarefa: **Preparação para** a reunião. É um resumo curto com informações úteis:

- **Quem:** quem são, com base na sua Graph, e informações sobre o histórico deles, quando disponíveis.
- **Organização:** o que a empresa faz, para quem e a que preço, quando isso for relevante para a reunião.
- **Até agora:** o que vocês discutiram, pediram e ofereceram, e em que ponto estão. Depois da reunião, essas mensagens aparecem como fontes da tarefa.
- **Combinado antes:**, **Mudanças desde então:** e **Ainda em aberto:** o que surgiu em reuniões anteriores com as mesmas pessoas, com cada linha indicando a reunião ou mensagem de origem.
- **Promessas em aberto:** o que você ou essas pessoas ainda precisam cumprir, com base nas promessas da sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decidir ou levar:** o que precisa ser decidido ou levado, e o que provavelmente será importante para as outras pessoas.

A tarefa aparece pela manhã em um dia útil: no próprio dia da reunião, se ela for à tarde; caso contrário, no dia útil anterior. Ela serve para você ler: aparece como **Feito** quando você termina de ler. Uma promessa ou pergunta que exige uma ação tem sua própria tarefa.

Pergunte sobre a reunião no chat dela ou adicione o que você sabe. The Machine responde ou inclui sua observação no resumo, por exemplo, em **Decidir ou levar**, e aprende com ela. Nada é enviado a partir do resumo.

Reuniões anteriores contam quando alguém de fora participou das duas, independentemente do nome da reunião ou do endereço usado. The Machine lê as notas que sua Machine tem: as suas, as do app de reuniões ou as que o app enviou por e-mail. Se não houver nenhuma, lê a transcrição ou as notas no evento do calendário. As notas mais recentes têm mais peso, e um assunto resolvido depois não aparece como em aberto.

Notas e mensagens do [Histórico](history.md) também contam, então o resumo pode incluir reuniões anteriores ao momento em que você começou a usar o produto.

Um resumo de trabalho não lê notas pessoais nem conteúdo da Machine de outra pessoa. O texto fica só com você: ele não é levado em um repasse nem pode ser enviado para revisão. Se não houver notas, essas linhas não aparecem.

O resumo usa o que já está na sua Machine. Para uma primeira reunião com alguém de uma empresa, também lê a página inicial do site da empresa.

The Machine também faz uma busca rápida na web pelo nome da pessoa e pela empresa. Usa o provedor de busca configurado no OpenClaw ou, se não houver um, sua própria conta do ChatGPT ou do Claude, o que consome um pouco do seu plano. Se você usa uma chave de API da OpenAI ou outro modelo e não tem um provedor, nada é pesquisado. Para desativar apenas a busca pela conta, defina `meeting_prep_signin_search` como `false` em `config.json`.

Só o nome público da pessoa, o nome da empresa e o site são enviados para a busca, nunca suas mensagens. Os resultados vêm com um link e são reutilizados por 30 dias. No ChatGPT, o modelo escolhe o link, e ninguém verifica se ele está correto. Abra o link antes de confiar nas informações. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode ter um resumo pronto antes mesmo de vocês trocarem uma palavra: o que a empresa faz, o que isso significa para você e, quando houver informações, quem é a pessoa. Se você só tiver o primeiro nome, os resultados da busca só serão incluídos quando apontarem para uma única pessoa. Com **Buscar contatos de trabalho** desativado em Configurações, Segurança, nada é pesquisado nem consultado.

Uma reunião recorrente só gera um resumo se houver algo novo desde a última vez: uma mensagem, notas ou uma promessa. O resumo mostra as novidades, não o que dizia o resumo anterior. Ele aparece depois que a reunião anterior termina, para no máximo duas reuniões recorrentes por dia.

Uma reunião só com sua equipe recebe um resumo apenas quando as notas anteriores da mesma série, ou com o mesmo título e com pelo menos uma das mesmas pessoas, deixam algo pendente para você: uma ação sua, uma pergunta para você, uma decisão a tomar ou uma promessa que você fez. Ações que só os colegas precisam cumprir não geram um resumo. The Machine não pesquisa informações sobre seus colegas, e o resumo aparece, quando possível, na manhã da própria reunião.

Se não houver nada útil a dizer, nenhuma tarefa é criada. Reuniões pessoais ou recusadas não geram tarefas. Se o horário de uma reunião mudar, ela mantém a mesma tarefa, atualizada para o novo horário. Uma tarefa descartada não volta, e a tarefa de uma reunião cancelada é fechada automaticamente.

Quando uma atualização altera as informações do resumo, os resumos de reuniões futuras em aberto são reescritos uma vez, com as informações atualizadas. O título, as fontes e o lugar na lista continuam iguais. Um resumo que você alterou, adiou ou fechou não muda. O mesmo vale para uma reunião que começa nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**, a um toque do chat.
