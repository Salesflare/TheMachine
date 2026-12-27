---
title: Calendário
area: calendar
summary: A semana à frente em um só lugar: reuniões, tarefas com prazo, tarefas adiadas e promessas.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 18e2b2c51bcdccd9
---
## O que aparece

Seus dias a partir de hoje, com:

- reuniões dos calendários que você conectou,
- tarefas com prazo naquele dia e tarefas adiadas no dia em que voltam,
- acompanhamentos do trabalho que você repassou,
- promessas com data,
- [viagens e eventos](calendar.md#trips-and-events) das reservas e dos ingressos que chegam por e-mail.

Uma reunião que está em dois calendários aparece uma vez só. Um calendário compartilhado com você mostra os eventos da outra pessoa em tom mais discreto, com o primeiro nome dela. Esses eventos nunca geram uma tarefa. Eventos de dia inteiro e de vários dias aparecem como eventos de dia inteiro em cada dia que ocupam. Na Agenda, uma viagem aparece primeiro em cada um dos seus dias; na Semana e no Mês, aparece como uma faixa que ocupa todos esses dias, como “Viagem para Lisboa”.

Um plano feito em conjunto é uma só promessa, marcada como “Com” e o nome da outra pessoa. Uma promessa sobre uma reunião naquele dia com a mesma pessoa aparece na linha da reunião.

**Atrasada** aparece primeiro. Uma reunião com uma tarefa em aberto mostra o status dela: **Preparação pronta**, **Preparando** enquanto The Machine trabalha nela ou **Tarefa**. Uma tarefa que parece concluída, porque você já respondeu ou porque a execução identificou que ela foi feita, não aparece como **Prazo**.

## Agenda, semana ou mês

- **Agenda** lista cada dia. Role para baixo para ver os próximos dias ou para cima, ou toque em **Mostrar dias anteriores**, para ver os dias anteriores. Ela volta até uma semana antes de você conectar o calendário, e uma linha no topo indica a partir de que dia. Quando o [histórico](history.md) estiver carregado, ela volta cerca de um ano.
- **Semana** mostra uma grade de segunda a domingo. No celular, mostra três dias.
- **Mês** mostra o mês inteiro. No computador, aparecem até três itens por dia. No celular, aparecem pontos. Toque em um dia para ver a lista de itens.

**Hoje**, ‹ e ›, no topo, permitem navegar pelas semanas ou pelos meses. A visualização escolhida fica salva nesse dispositivo.

Na grade semanal, os eventos no mesmo horário aparecem lado a lado, sem comprometer a leitura. Os demais aparecem como **+N**. Toque para abrir esse dia na agenda.

## Abrir um item

Clique em uma linha para abrir o chat da tarefa, a promessa, a viagem ou o evento, ou a reunião. Uma reunião que você não pode alterar aqui, como uma reunião de outra pessoa ou com convidados, mostra os detalhes: quando, onde e quem participa. Quem está na sua Graph, além das organizações e dos projetos relacionados à reunião, tem um link para a própria página. Se o convite não dá o nome de alguém, essa pessoa aparece com o nome que sua Graph tem para ela ou, se não houver, com o endereço.

Em uma reunião com uma tarefa, clique na linha para abrir a reunião e no status dela (**Tarefa**, **Preparação pronta**) para abrir a tarefa. No celular, abra a reunião e toque na tarefa em **Tarefa**.

**Abrir no Google Calendar** (ou **Abrir no Outlook**), no menu **⋮** no canto superior direito, abre o evento nesse calendário. Só visualizar não altera nada.

Uma sala de reunião reservada para um evento aparece em “onde”, nunca como uma pessoa nem na sua Graph.

O link de uma reunião aparece com o nome do serviço, como Zoom, Google Meet ou Teams, ou como **Videochamada**. Abra a reunião para entrar.

Os arquivos anexados a um convite do Google Calendar aparecem em **Arquivos**, cada um com um link para o local onde está. Sua Machine guarda apenas o título e o link, nunca o arquivo.

## Viagens e eventos

Quando uma reserva de voo, hotel, casa de temporada, trem, ônibus, balsa, carro alugado, táxi ou estacionamento no aeroporto chega por e-mail, sua Machine a adiciona a uma viagem. As reservas de uma mesma jornada ficam em uma só viagem, de qualquer uma das suas caixas de e-mail: o trem até o aeroporto, os voos, o carro, a hospedagem e a volta. As reservas são agrupadas quando os dias se sobrepõem ou quando uma começa no dia em que a outra termina.

A viagem aparece como uma faixa que ocupa todos os dias. Abra-a para ver cada reserva em ordem cronológica, com horários, endereço, código da reserva e assento.

Ingressos para um show, uma partida, um festival ou uma conferência criam um evento, um por evento, com o local, o código da reserva, o assento e a quantidade de ingressos. Um segundo pedido para o mesmo evento é adicionado ao mesmo evento. Um ingresso reservado pela sua caixa de e-mail de trabalho é classificado como Trabalho. Caso contrário, é Pessoal. Ingressos para algo que acontece durante uma viagem são adicionados à viagem.

Se ainda falta algo para uma viagem futura, sua Machine avisa, por exemplo **Nenhuma hospedagem reservada para 2 noites** ou que não há nada reservado do aeroporto até o hotel. Essas linhas aparecem em tom mais discreto e com a etiqueta **Nenhuma reserva**. Se a viagem não tiver nenhuma hospedagem, ela não mostra nada sobre as noites.

- Cada linha indica de quem veio a reserva, como **Do Example Tickets**, e abre o e-mail correspondente.
- Se o e-mail gerou uma tarefa, como pagar os ingressos, **Abrir a tarefa** mostra essa tarefa.
- Uma reserva alterada atualiza a linha correspondente, e uma reserva cancelada é removida. Quando todas as reservas forem canceladas, a viagem ou o evento também será removido.
- Uma reserva para outra pessoa, como o voo de um colega encaminhado para você, não aparece nas suas viagens.

A maioria das confirmações traz os detalhes em um formato que sua Machine lê sem IA. Se uma confirmação não estiver nesse formato, como um e-mail encaminhado ou de um site de reservas pequeno, seu [modelo](model.md) lê o e-mail em segundo plano, alguns de cada vez, e espera quando você está perto do limite de uso. Quando o histórico estiver carregado, os e-mails de reservas do ano que sua Machine mantém no [histórico](history.md) serão lidos em segundo plano.

## Notas e transcrição da reunião

Os detalhes de uma reunião têm duas partes. **Notas** é o resumo, com decisões e itens de ação. **Transcrição** é o que foi dito, palavra por palavra. Ela começa recolhida e mostra a duração. **Mostrar** abre a transcrição.

Se não carregarem, elas tentam carregar de novo automaticamente por cerca de meio minuto. Depois disso, toque em **Tentar de novo**.

Cada parte tem suas próprias opções **Adicionar notas** ou **Adicionar transcrição**, **Enviar arquivo** para um arquivo Markdown ou de texto, **Editar** e **Remover** (toque duas vezes). O conteúdo de uma parte fica nela. Em uma reunião que você pode alterar, **Notas**, abaixo do formulário, abre as notas.

Se você conectou [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) ou [Notion](notion.md), as notas do serviço aparecem em Notas, e a transcrição aparece em Transcrição, com a indicação **Do Zoom**, **Do Google Meet**, **Do Teams**, **Do Granola**, **Do Fireflies** ou **Do Notion**. Elas nunca substituem o que você adicionou. Quando as duas versões estão disponíveis, ambas aparecem.

As notas também podem chegar no próprio evento da reunião no calendário, ser adicionadas depois que ela começa ou chegar por e-mail do Zoom ou do Gemini. Depois que a reunião termina, The Machine cria tarefas com base nelas apenas quando há próximos passos claros. Se as mesmas notas chegam por dois meios, é criada uma só tarefa, com a reunião como origem: “Origem: notas de” seguida da reunião.

Promessas feitas por você em uma reunião também contam, inclusive as que aparecem nas notas encaminhadas por um colega. Duas situações precisam de uma conferência antes: alguém com quem você nunca lidou dizer que você concordou com trabalho gratuito, um preço mais baixo ou um pagamento; e um pedido para enviar algo a um endereço que você nunca usou.

Quando chegam as notas ou a transcrição de uma reunião, The Machine escreve suas próprias notas automaticamente, marcadas como **A The Machine, com contexto**. Elas aparecem ao lado das suas e das notas do app, sem substituí-las.

Elas incluem um resumo breve, decisões e itens de ação com a pessoa responsável, no idioma da reunião, além de uma ou duas partes específicas daquele tipo de reunião, como objeções em uma conversa de vendas. Para acertar nomes e cargos, The Machine lê a transcrição ou, se ela não estiver disponível, as notas do app; também verifica quem foi convidado segundo sua Graph, reuniões anteriores com essas pessoas e promessas em aberto.

Os nomes que a transcrição identificou errado são escritos como aparecem na sua Graph. Quando há dúvida, isso fica claro: “Dentrion (provavelmente Deltrian)”. Quem não foi identificado recebe um nome apenas quando dá para saber com clareza quem é. O cargo ou a organização de alguém mencionados na reunião aparecem em **Pessoas**, e sua Graph aprende essa informação.

**Conferido com a apresentação** lista números, nomes ou fatos mencionados na reunião que contradizem um arquivo compartilhado. The Machine confere arquivos enviados por e-mail aos convidados perto do horário da reunião e seus próprios documentos relacionados, de [Docs](docs.md), [Notion](notion.md) ou [Obsidian](obsidian.md). Os nomes dos arquivos conferidos aparecem na lista.

Essa análise é feita uma vez por reunião, com seu modelo de segundo plano mais econômico e dentro dos limites de uso. Enquanto as notas são escritas, a reunião mostra **Escrevendo as notas…**. Se não foi possível concluir, aparece **Tentar de novo**.

The Machine também pode adicioná-las. Peça isso em uma tarefa, por exemplo: “adicione esta transcrição à reunião do conselho de hoje”. A transcrição vai para Transcrição e o resumo, para Notas. Uma reunião com essas informações mostra **Notas** ou **Transcrição** no Calendário.

The Machine lê as duas partes para identificar os follow-ups da reunião. Eles são classificados como Trabalho ou Pessoal, assim como a reunião, e só vão para sua equipe quando a reunião também for de Trabalho.

A reunião abre com esses detalhes onde quer que você a encontre: em uma linha do tempo, em uma busca de mensagens ou como origem de uma tarefa. **Convite original**, no menu **⋮** no canto superior direito, mostra o convite como chegou. No celular, ele abre em uma tela própria. Toque em **Voltar** no canto superior esquerdo ou use o botão Voltar do celular para retornar à tela anterior.

## Adicionar ou alterar um evento

Você pode alterar seu próprio calendário do Google por aqui. O Outlook e os outros calendários são apenas para visualização. **Novo evento** adiciona um evento (no celular, fica em **+** na barra superior): escolha o calendário, um título e o horário. Clique em um evento sem convidados nesse calendário para alterá-lo ou **Excluir** (toque duas vezes).

**Onde** sugere lugares enquanto você digita: primeiro, os que você já usou e suas organizações; depois, endereços do [OpenStreetMap](https://www.openstreetmap.org), um mapa gratuito. Só as palavras que você digita são enviadas para a busca. Escolha uma sugestão ou mantenha o texto que escreveu.

Com uma Machine auto-hospedada, você também pode escolher seu próprio serviço Photon para buscar endereços ou desativar essa opção: `place_search` em `config.json`.

**Convidar** adiciona pessoas da sua Graph ou qualquer endereço de e-mail. Essa opção só aparece no seu próprio calendário. As pessoas convidadas aparecem acima do botão, que indica quantas são: **Adicionar e convidar 2**. O Google envia os convites quando você toca no botão, não antes. Sem convidados, ninguém recebe um convite nem uma atualização.

Uma tarefa também pode sugerir uma alteração, como adicionar um local de retirada. Ela mostra exatamente o que será alterado, e só **Adicionar**, **Salvar** ou **Excluir** confirma a alteração. No seu próprio calendário do Google, ela também pode [convidar pessoas](google-calendar.md#invite-people-from-a-to-do).

Ainda não tem reuniões? Se você não conectou um calendário, **Conecte seu calendário** abre Conexões. Conecte o [Google Agenda](google-calendar.md), o [Outlook Calendar](microsoft.md) ou [outro calendário](other-calendars.md).

## Conflitos com seu outro calendário

Quando uma reunião de trabalho se sobrepõe a algo no seu calendário pessoal, ou vice-versa, The Machine cria uma tarefa sobre o evento mais recente. Ela pode preparar uma mensagem curta para remarcar ou oferecer a opção de recusar. Nada é enviado até você aprovar.

Um evento que se sobrepõe a vários outros gera uma só tarefa, sobre esse evento. Uma nova sobreposição é adicionada à tarefa enquanto ela estiver em aberto. Quando a tarefa é concluída ou descartada, ela só volta a aparecer se uma reunião for criada ou alterada depois disso.

Eventos de dia inteiro, eventos marcados como livre e eventos provisórios nunca contam, e cada conflito aparece uma vez. O local de trabalho, o horário de foco e o status de ausência do Google também não contam. Um bloqueio criado por você que inclui outras reuniões, como um dia no escritório, também não conta. Só as reuniões dentro dele podem entrar em conflito. Um bloqueio sem outras pessoas e sem reuniões, como um voo, ainda pode entrar em conflito com um evento que tenha outras pessoas.

Uma tarefa de Trabalho informa apenas que existe um conflito, para que sua equipe nunca veja o evento pessoal. Só você vê com o que ele conflita: os dois primeiros eventos e, depois, a quantidade dos demais. Uma tarefa que você não fez nada para resolver é encerrada automaticamente quando o conflito envolve outra tarefa ou quando não era um conflito, afinal.

## Prepare-se para as reuniões

Antes de uma reunião com pessoas de fora da sua empresa, The Machine cria uma tarefa: **Preparar-se para** a reunião. Ela traz um resumo breve:

- **Quem:** quem são as pessoas, segundo sua Graph, e alguma informação sobre o histórico delas, quando disponível.
- **Organização:** o que a empresa delas faz, para quem e por qual preço, quando isso for relevante para a reunião.
- **Até agora:** o que vocês conversaram, pediram e ofereceram, e em que pé está. Depois da reunião, essas mensagens ficam como fontes da tarefa.
- **Combinado antes:**, **Mudou desde então:** e **Ainda em aberto:** o que resultou de reuniões anteriores com as mesmas pessoas, com uma linha para cada item e um link para a reunião ou mensagem de origem.
- **Promessas em aberto:** o que você ou as outras pessoas ainda precisam cumprir, de acordo com as promessas na sua Machine.
- **Perguntas em aberto:** o que ainda não foi respondido.
- **Decidir ou levar:** o que precisa ser decidido ou levado, e o que provavelmente será importante para as outras pessoas.

Se chegarem novas mensagens sobre a reunião, o conteúdo delas aparece no início em **Mudou desde então:**, e o restante do resumo continua igual.

A tarefa chega na manhã de um dia de trabalho: no próprio dia da reunião, se ela acontecer à tarde; caso contrário, no dia de trabalho anterior. Ela serve para você ler. Quando terminar, marque como **Feito**. Uma promessa ou pergunta que exija uma ação tem sua própria tarefa.

Pergunte sobre a reunião no chat dela ou adicione o que você sabe. The Machine responde ou incorpora sua nota ao resumo, por exemplo em **Decidir ou levar**, e aprende com ela. Nada é enviado a partir do resumo.

Reuniões anteriores contam quando alguém de fora participa das duas, independentemente do nome da reunião ou do endereço usado. The Machine lê as notas que sua Machine tem: as suas, as do app de reuniões ou as que recebeu por e-mail. Se não houver notas, lê a transcrição ou as notas do evento no calendário. As notas mais recentes têm mais peso, e algo resolvido depois não aparece como pendente.

Notas e mensagens do [Histórico](history.md) também contam, para que o resumo inclua reuniões de antes de você começar a usar o serviço.

Um resumo de trabalho não lê notas pessoais nem informações de uma Machine de outra pessoa. Você pode ler o resumo em uma tela compartilhada, então um e-mail na sua caixa de trabalho que gerou apenas tarefas Pessoais também fica de fora, como uma pergunta sobre fotos de uma festa. O texto fica com você: não é levado junto em um repasse e não pode ser enviado para revisão. Se não houver notas, essas linhas não aparecem.

O resumo usa o que já está na sua Machine. Para uma primeira reunião com alguém de uma empresa, também lê a página inicial do site da empresa.

Também faz uma busca rápida na web pelo nome da pessoa e da empresa. A busca usa sua conta do ChatGPT ou do Claude e consome uma pequena parte do seu plano. Se você configurou um provedor de busca no OpenClaw, ele usa esse provedor. Sem um provedor, não há busca quando você usa uma chave de API da OpenAI ou outro modelo. Para desativar apenas a busca feita com sua conta, defina `meeting_prep_signin_search` como `false` em `config.json`.

A busca usa apenas o nome público da pessoa, o nome da empresa e o site, nunca suas mensagens. Os resultados vêm com links e são reutilizados por 30 dias. No ChatGPT, o modelo escolhe os links, sem que ninguém confira. Abra-os antes de confiar nas informações. O chat da tarefa mostra **Pesquisou na web**.

Assim, uma primeira reunião que você aceitou pode ter um resumo pronto antes de vocês trocarem uma palavra: o que a empresa faz, o que isso significa para você e, quando disponível, quem é a pessoa. Se você só tiver o primeiro nome, os resultados da busca só serão usados quando apontarem para uma única pessoa. Com **Buscar contatos de trabalho** desativado em Configurações, Segurança, nada será consultado nem pesquisado.

Uma reunião recorrente só recebe um resumo quando há novidades desde a última vez: uma mensagem, notas ou uma promessa. O resumo mostra o que há de novo, não o que aparecia no resumo anterior. Ele chega depois que o horário da reunião anterior termina, para no máximo duas reuniões recorrentes por dia.

Uma reunião só com sua equipe recebe um resumo apenas quando as notas anteriores da mesma série, ou do mesmo título e com pelo menos uma das mesmas pessoas, deixam algo para você: uma ação sua em aberto, uma pergunta para você, uma decisão ainda pendente ou uma promessa sua. Ações que só os colegas precisam fazer não geram um resumo. The Machine não pesquisa seus colegas, e o resumo chega, quando possível, na manhã do dia da reunião.

Se não houver nada útil para dizer, nenhuma tarefa é criada. Reuniões pessoais ou recusadas não geram tarefas. Se uma reunião mudar de horário, a mesma tarefa continua valendo no novo horário. Uma tarefa descartada não volta, e a tarefa de uma reunião cancelada é encerrada automaticamente.

Se uma atualização mudar o conteúdo do resumo, os resumos das reuniões futuras que ainda estiverem em aberto são reescritos uma vez, na nova versão. O título, as fontes e o lugar na lista continuam iguais. Um resumo que você alterou, adiou ou encerrou não muda. O mesmo vale para um resumo de uma reunião que começa nos próximos minutos.

Os detalhes da reunião mostram a tarefa em **Tarefa**, a um toque do chat dela.
