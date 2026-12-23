---
title: Rotinas
area: cards
summary: Trabalhos que sua Machine faz sozinha, em intervalos regulares, como um resumo das suas negociações em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: af2b203f2cc05f8c
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, faça um resumo das minhas negociações em aberto" ou "todas as manhãs dos dias úteis, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Se você não definir um horário, ela será executada às 8h. O horário segue o relógio da sua Machine. Na primeira execução, ela recebe um nome curto.

Ao tocar em **Adicionar**, ela é executada uma vez para você ver o resultado antes de mantê-la. Nada é enviado nem salvo. Depois, **Adicionar** a mantém ativa, seguindo o intervalo definido; **Mudar** testa outras palavras ou um nome novo; e **Cancelar** descarta a rotina.

## Pedir uma rotina no chat

No chat de uma tarefa, no chat com The Machine ou em [Conversa](talk-live.md), é só pedir: "podemos repetir isso toda semana?", "fique de olho nisso", "faça isso toda primeira segunda-feira até 15 de junho". Ela começa na hora, sem uma execução de teste, e o chat mostra o nome, o intervalo e o próximo horário, com as opções **Abrir** e **Mudar**.

Uma rotina pedida em uma tarefa usa essa tarefa como base: em cada execução, ela lê o resultado da tarefa e vê para quem você já escreveu, para que ninguém receba a mesma mensagem duas vezes. A tarefa mostra "Repete toda quarta-feira", mesmo depois de concluída. Toque nela para abrir a rotina.

Quando uma execução tiver mensagens para escrever, até três delas chegam em uma única tarefa, prontas para você ler e **Enviar**. Nada é enviado automaticamente. Se o resultado não tiver uma mensagem, você recebe uma notificação. Se a execução não encontrar nada de novo, ela não avisa.

Peça informações sobre as rotinas do mesmo jeito: "o que você faz por mim toda semana?", "mude para as 9h", "pause", "execute agora", "pare de repetir". Quando uma resposta diz que algo está agendado, está mesmo: antes de você ver a resposta, The Machine confere se ela corresponde às suas rotinas.

## Quando algo acontece

Uma rotina também pode ser executada quando chega uma mensagem. Comece com "sempre que", diga o que acontece, coloque uma vírgula e diga o que fazer: "sempre que um cliente relatar um bug, procure relatos existentes no GitHub e prepare um follow-up". Para adicionar uma condição, use "somente se": "sempre que chegar uma fatura, somente se passar de 1.000, adicione-a à minha planilha".

A execução de teste é um **Testar com base no histórico**: ela lista quais mensagens dos últimos 14 dias teriam iniciado a rotina, sem executar nada. Em uma caixa de entrada movimentada, ela verifica as centenas de mensagens mais recentes e informa até que data conseguiu voltar. Se suas mensagens começarem depois, como no caso de uma caixa de e-mail recém-conectada, ela informa a partir de quando. Toque em **Testar com base no histórico** no cartão para fazer o teste de novo. O cartão mostra **Quando** e o que acontece, em vez de um intervalo.

Depois, **Teste na mais recente** executa a rotina de verdade com a mensagem mais recente encontrada e mostra o resultado, incluindo o que foi lido e o que ficou de fora. Nada é enviado nem salvo. **Experimente no próximo** usa outra mensagem.

Para executar uma habilidade desse jeito, selecione **Executar quando…** nela em Aprendizado > Habilidades. O cartão mostra o nome da habilidade.

A rotina analisa e-mails e chats, a menos que você especifique um serviço ("no Slack", "por e-mail") ou reuniões ("um convite de reunião"). Especifique um endereço ou domínio ("qualquer pessoa em acme.com") para monitorar só essas mensagens. Especifique uma empresa, Trabalho ou Pessoal para manter a rotina nessa área.

Ela só analisa mensagens recebidas depois que você adiciona ou retoma a rotina. Nunca é executada com base no histórico importado, no que uma conta recém-conectada importa primeiro, nas suas próprias mensagens nem em conteúdo criado pela The Machine, como o rascunho de uma rotina.

Cada execução se mantém na área das mensagens que a iniciaram: ela só lê as mensagens dessa área e só usa o que The Machine aprendeu nela. Os rascunhos ficam em uma tarefa para você, como acontece com qualquer rotina.

Primeiro, ela faz verificações simples: tipo de mensagem, quem enviou e a área. Só quando suas instruções exigem uma avaliação, como "relata um bug", um modelo pequeno de IA lê as novas mensagens em lotes e com um limite diário, para manter o custo baixo.

As mensagens de uma conversa iniciam uma única execução, e uma conversa que já iniciou uma execução não inicia outra por 12 horas. Uma mensagem direta do Slack conta como uma conversa; em um canal, cada thread conta como uma conversa. Uma nova resposta de cliente em uma conversa do Intercom conta como uma nova mensagem, e o modelo pequeno lê essa resposta. Se uma execução ainda estiver em andamento, as novas mensagens são incluídas nela.

O cartão informa quantas execuções a rotina pode iniciar por dia: até 50, a menos que você escolha outro número. Em **Mudar quando**, há a opção Execuções por dia: 20, 50, 100 ou Sem limite. Quando o limite diário de execuções acaba, o cartão mostra Pausada por hoje e informa quantas mensagens ficaram de fora. Aumentar o limite retoma a rotina na hora.

Com Sem limite, continuam valendo o limite diário de mensagens analisadas pelo modelo pequeno, seu orçamento de uso e o orçamento diário de uso de cada rotina. Quando o orçamento da rotina acaba, ela é pausada até o dia seguinte.

**Mudar quando** alterna entre um intervalo e as instruções começando com "sempre que...". **Pausar** interrompe o monitoramento. Depois de **Retomar**, a rotina começa com as próximas mensagens recebidas.

## Modelos

Em **Modelos**, na parte de baixo de Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30 (Limpeza de spam a cada hora, Achados de usados a cada 3 horas, Ligar os pontos, O que mudou? e Descobertas uma vez por semana, Assinaturas e testes uma vez por mês). O cartão mostra as instruções, como em qualquer rotina, e **Editar** permite mudá-las ou alterar o nome.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), uma mensagem acima das tarefas informa quantas chegaram e o que a rotina faria, com as opções **Ativar** e **Não, obrigado**.

A Limpeza de spam é sugerida do mesmo jeito quando você moveu manualmente 5 ou mais e-mails para o spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. Se você tocar em **Não, obrigado**, ela não será sugerida de novo. Isso também vale para um modelo que você já usou.

**Limpeza de newsletters** cria uma tarefa para cada área (trabalho e pessoal), com as newsletters do último dia. Cada uma tem as opções **Manter** e **Cancelar inscrição**. O cancelamento usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento do seu endereço, se o envio estiver ativado. Caso contrário, The Machine cancela sua inscrição na página da lista, usando o próprio navegador. Se for preciso fazer login, passar por um captcha ou escolher opções nessa página, você cuida disso. A linha explica o motivo e mostra **Abrir página de cancelamento**.

Se você só quer parar de receber tarefas de uma lista, mas continuar recebendo os e-mails, diga "Nenhuma mensagem desta lista precisa virar uma tarefa" no chat de uma delas.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails recebidos por um endereço de grupo, como um Google Group, são listados em nome de quem escreveu e nunca cancelam sua inscrição no grupo. Se o remetente não tiver uma opção própria de cancelamento, a linha mostra **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa para cada área com e-mails de remetentes desconhecidos que parecem spam. Cada um tem as opções **Spam** e **Não é spam**. O Outlook move os e-mails para Lixo eletrônico, e o Gmail os marca como spam. A rotina verifica a caixa a cada hora, então o spam geralmente aparece antes de você chegar até ele. Novos e-mails de spam são adicionados à mesma tarefa enquanto ela estiver aberta.

Uma conta do Gmail conectada somente para leitura, como em uma Machine hospedada, não pode mover e-mails para o spam. Nesse caso, **Spam** mostra um link para marcá-los no Gmail, e The Machine memoriza que o remetente é spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** em vez de **Adicionar**.

Um remetente é considerado desconhecido se você nunca escreveu para ele. Um "Re:" só conta como conversa em uma thread na qual você escreveu. E-mails recebidos por um endereço de grupo, como um Google Group, são atribuídos a quem escreveu, nunca ao grupo.

Se você marcou um remetente como **Não é spam**, ele não será perguntado de novo nessa caixa de entrada. Se um remetente que você marcou como spam, na tarefa ou na caixa de entrada, voltar a enviar uma mensagem para essa caixa, ela será incluída na próxima tarefa como **Já marcado como spam**, com **Spam** já selecionado. Basta tocar uma vez para confirmar.

**Spam** move apenas aquele e-mail, nunca o restante da conversa. E-mails recebidos por um grupo ou lista de distribuição são analisados do zero a cada vez. Os e-mails que você mesmo moveu para o spam também ajudam a rotina a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou dizer que sim em [Conversa](talk-live.md). Toque em um remetente para ler o e-mail primeiro: ele continua não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da web não carregam, para que o remetente não saiba que você abriu o e-mail.

Os remetentes sobre os quais você já decidiu não são perguntados de novo. Se não houver newsletters ou spam em um dia, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Quando você decidir sobre todos os remetentes, a tarefa informa que foi concluída e mostra **Marcar como concluída**.

**Resumo diário** seleciona, uma vez por dia e em uma única tarefa, algumas newsletters que valem seu tempo. Cada uma explica em uma linha por que é relevante para você. Toque para ler o e-mail ou use **Abrir no seu e-mail**. Só entram newsletters, nunca e-mails de pessoas, recibos ou mensagens de remetentes dos quais você cancelou a inscrição, nem mensagens que você já leu. Se nada se destacar, nenhuma tarefa será criada.

A rotina aprende o que interessa a você com base no que abre, marca com estrela ou arquiva sem ler, e nas opções **Mais assim** e **Menos assim** de cada sugestão. Os tópicos escolhidos aparecem no cartão da rotina em **Mais de** e **Menos de**. Remova um tópico com × ou adicione um. Os tópicos tracejados foram aprendidos pela rotina. Um novo resumo substitui o anterior que estiver aberto, e nunca envia uma notificação.

A rotina lê somente o remetente, o assunto e o início de cada newsletter nova e faz uma pergunta curta à sua IA sobre elas, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Depois que você altera as instruções, ela funciona como qualquer rotina baseada nas suas instruções.

**Aniversários** cria uma tarefa para cada pessoa próxima que faz aniversário hoje: pessoas com quem você mesmo conversa, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de felicitação, preparada no canal que você costuma usar com a pessoa, como o chat do WhatsApp ou a conversa por e-mail, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver aniversários no dia, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários (eventos de aniversário e o calendário Birthdays do Google, lidos todas as manhãs mesmo que não estejam sincronizados, e o calendário Birthdays do Outlook), dos seus contatos do Google em uma Machine hospedada por você e de um campo de data chamado Birthday em uma pessoa no Graph. Se nenhum deles tiver um aniversário, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar algumas.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferece a opção de ler a página de aniversários do Facebook. Toque em **Importar** e The Machine abre a página no navegador, rola até carregar todos os meses e lê o nome e o aniversário de cada amigo. Ela mostra quantos aniversários encontrou e quem correspondeu a pessoas no seu Graph, comparando nome e sobrenome. Se mais de uma pessoa tiver o mesmo nome, ela não importa essas pessoas e as lista.

Só **Salvar** guarda os dados na página de cada pessoa: o aniversário e a foto de perfil do Facebook, se a pessoa ainda não tiver uma foto. Um aniversário ou uma foto que você definir lá não é substituído, e uma foto que a pessoa já tiver nunca será trocada. Nada é escrito no Facebook.

A rotina não importa os dados de novo por conta própria. Para isso, toque em **Importar de novo** na tarefa. É preciso ter uma sessão aberta no Facebook no navegador. Se não tiver, toque em **Entrar no Facebook** na tarefa e faça login. Depois de entrar, a rotina lê a página automaticamente. The Machine nunca faz login por você.

A rotina conta os amigos que não estão no seu Graph e mostra alguns nomes. **Adicionar … como contatos pessoais** adiciona todos de uma vez, mesmo depois de tocar em Salvar: cada um com seu nome e aniversário, sem compartilhar esses dados com um Fleet de Trabalho. A rotina ignora nomes que já estejam no seu Graph ou de pessoas que você excluiu permanentemente. Os lembretes de aniversário continuam sendo enviados somente para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas, mesmo depois de **Importar de novo**.

**Assinaturas e testes** analisa seus recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: o custo de cada uma, a próxima data de cobrança e um aviso quando um período de teste terminar ou o preço aumentar. Só são listadas as assinaturas identificadas com segurança. Se nada for encontrado, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Uma assinatura mantida não volta a ser mencionada, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou prepara um rascunho pedindo o cancelamento, que só será enviado quando você enviar. Entre uma execução e outra, a rotina verifica as assinaturas todos os dias e cria uma tarefa quando um teste ou uma renovação estiver a até 7 dias da cobrança.

Para concluir o cancelamento no site, como mudar para um plano gratuito, peça isso no chat da tarefa. Ao pedir, você está autorizando a ação: The Machine faz o que você pediu no navegador, e qualquer coisa além disso fica aguardando sua confirmação (veja [Fazer](do-it.md)).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, mas só quando houver um motivo concreto. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você mesmo conversa, nos dois sentidos, ao longo de vários meses. Ou toque em **Outra pessoa** para procurar pelo nome ou endereço qualquer outra pessoa no seu Graph. Pressione Enter para adicionar o primeiro resultado e Esc para fechar. Contatos de trabalho e colegas não aparecem. Remova alguém com ×.

O lembrete só aparece quando faz muito mais tempo que o normal desde a última conversa e existe algo específico para dizer: uma novidade que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda em aberto ou uma mensagem que você nunca respondeu.

Se a novidade tiver uma data futura, como uma mudança no mês que vem, a rotina volta a verificá-la logo depois dessa data, usando as mensagens mais recentes da pessoa. Ela cria uma única tarefa com o motivo e uma mensagem curta preparada no canal que você costuma usar, no idioma da pessoa. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana e um por pessoa por mês. Ela não envia lembretes para alguém com quem você conversou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais tempo antes de falar daquela pessoa. O tempo de espera aumenta a cada vez.

A rotina nunca envia notificações e fica na área Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca se baseia em trabalho (o que chegou às suas contas de trabalho ou uma promessa ou fato sobre trabalho) e, se houver uma conversa fora do trabalho, prepara o rascunho nela.

**Achados de usados** monitora uma busca em um site de produtos usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca no site com os filtros que quiser, copie o endereço dos resultados e cole-o depois de tocar em **Adicionar**. Se quiser, adicione filtros com suas próprias palavras, como “até 300, a no máximo 30 km, sem ‘para peças’”. Cada busca é uma rotina própria, então adicione outra para a próxima busca.

A cada 3 horas, a rotina abre a busca no navegador da própria The Machine e procura anúncios que ainda não viu. Primeiro, ela verifica o preço, a distância e as palavras que você excluiu, usando código simples.

Cada novo anúncio que passar por essa verificação é aberto. Sua IA avalia o estado do produto com base na foto e na descrição, e avalia o vendedor com base nas avaliações, na classificação e no tempo de existência da conta. Os bons anúncios são reunidos em uma tarefa, cada um com foto, título, preço e uma avaliação em uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos achados são adicionados no topo, o número de anúncios aumenta e a rotina envia outra notificação, porque boas ofertas desaparecem rápido. Marque a tarefa como concluída para que o próximo achado crie uma nova. Se uma execução não encontrar nada bom, nada muda.

A rotina é cuidadosa e mantém o custo baixo: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação é uma pergunta curta à sua IA sobre uma única foto. Na primeira execução, ela verifica alguns dos anúncios mais recentes e considera os outros já vistos. Assim, as execuções seguintes mostram apenas as novidades.

Se o site pedir que você entre, mostrar uma verificação de robô ou impedir a leitura, uma tarefa avisa você e mostra **Abrir** para ver a página no navegador da The Machine. Faça login ou passe pela verificação por conta própria. A próxima execução fará uma nova leitura. The Machine nunca faz login nem resolve uma verificação por você, e nunca entra em contato com um vendedor, dá lances ou compra.

**Alterar busca** no cartão da rotina permite inserir outro endereço ou outros filtros. **Mudar quando** permite definir outro intervalo, como “a cada 6 horas”.

**Recompras** analisa as confirmações de pedidos de lojas on-line na sua caixa de entrada e identifica o que você compra repetidamente, como café, ração ou vitaminas. Quando parece que está na hora de comprar de novo, a rotina cria uma tarefa com o produto, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [o checkout da loja](shop.md) com o mesmo produto e a mesma quantidade, quando The Machine consegue confirmar que encontrou o produto certo. Caso contrário, abre a página do produto. Confira o pedido e pague na página da loja. The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo produto em intervalos regulares. Por isso, uma compra isolada ou um intervalo fora do comum não cria uma tarefa. Por enquanto, ela analisa lojas que usam Shopify. Sua IA lê somente novos e-mails de pedido dessas lojas, fazendo uma pergunta curta por execução. Essas tarefas nunca enviam notificações. Se você pedir o produto novamente, a tarefa aberta será encerrada.

**Ligar os pontos** analisa lado a lado as conversas recentes uma vez por semana, procurando questões de trabalho que só aparecem quando conversas diferentes são combinadas. Por exemplo, três clientes relatam o mesmo bug e outra conversa tem a solução, ou uma data em família coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana. Cada uma cita as mensagens que relaciona e inclui um rascunho ou plano pronto. Trabalho e Pessoal nunca são combinados. Uma relação fraca, uma data que já passou ou algo que uma tarefa já cobre não gera uma tarefa. A rotina também não relaciona novamente conversas que já combinou antes. Se não encontrar nada claro na semana, mostra **Nada de novo**.

A rotina lê cada conversa uma vez e só volta a lê-la quando chega uma nova mensagem. Assim, uma semana usa apenas algumas perguntas curtas à sua IA. **Rodar agora** executa a rotina na hora. **Testar** em **Editar** mostra o que ela criaria, sem criar tarefas.

**O que mudou?** compara novas mensagens com mensagens antigas uma vez por semana, nos seus e-mails e chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e outros), inclusive entre serviços: uma mensagem do WhatsApp pode mudar o sentido de um e-mail de meses atrás. Trabalho e Pessoal nunca são comparados. A rotina ainda não está disponível para todos. Ela só aparece em Modelos nas Machines em que foi ativada.

Um recurso lançado pode acabar com uma objeção de um comprador, uma recomendação pode atender a uma nova necessidade, ou uma decisão que você explicou pode se basear em uma suposição que já não é válida.

A tarefa explica com clareza o que mudou e em relação a quê, como "a Acme agora diz que a exportação está disponível; no e-mail de março, dizia que ainda não estava" ou "sua mensagem de WhatsApp de março", e inclui as duas mensagens e um rascunho ou uma comparação.

Nada é enviado automaticamente. Conversas de acompanhamento, aniversários de relacionamento, newsletters e novidades sem mudanças não criam tarefas. **Não precisa** descarta aquela conversa anterior, mesmo que chegue outra atualização. A rotina analisa uma amostra e cria no máximo quatro tarefas por semana, então pode deixar passar algo. **Parar** encerra as verificações.

**Descobertas** faz uma busca na web uma vez por semana por novidades que possam mudar o que você faz: uma bolsa ou um prazo relacionado ao seu trabalho, uma regra que afete um projeto, uma ferramenta melhor para um problema nas suas tarefas. A rotina usa como base seus projetos, tarefas que ficaram abertas por dias, o que aprendeu sobre você e os assuntos do seu resumo. É comum não encontrar nada. Nesse caso, nenhuma tarefa é criada.

Trabalho e Pessoal são analisados separadamente. Cada descoberta vira uma tarefa discreta nessa área, com uma breve explicação e links para as fontes. A rotina nunca pesquisa a mesma coisa duas vezes na semana nem mostra a mesma página duas vezes. **Não precisa**, acompanhado de um motivo, ajuda a orientar a rotina, e duas descobertas sobre um mesmo tópico fazem com que ela pare. **Fazer** em uma descoberta apenas lê e prepara um rascunho. A inscrição ou o envio ficam aguardando sua aprovação.

As buscas usam somente palavras comuns em inglês, palavras dos tópicos do seu resumo e referências a este ano ou ao próximo, como “small software firm innovation grant”. Todo o restante é excluído: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. As palavras que você alterar orientam as buscas, mas a rotina continua usando seu próprio código, e essas palavras nunca mudam o que uma busca pode enviar.

As buscas usam o serviço de pesquisa na web que sua Machine já tem. Cada execução tem um limite de buscas e de uso de IA e para quando chega a esse limite.

Enquanto uma rotina de modelo mantiver as instruções do modelo, ela usará seu próprio código, sem o plano de IA (a Limpeza de spam primeiro lista em código os novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra algum; Manter contato só pergunta sobre uma ou duas pessoas selecionadas). Um nome novo não muda isso. Depois que você altera as instruções, ela funciona como qualquer rotina baseada nas suas instruções.

A Limpeza de newsletters e a Limpeza de spam continuam criando uma única tarefa com uma opção para cada e-mail. Uma rotina de Aniversários editada mostra o resultado e, no máximo, um rascunho, em vez de criar uma tarefa por pessoa. **Voltar ao modelo** em **Editar** restaura as instruções do modelo.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e coloca o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma falha, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam mensagens, respondem, publicam nem alteram nada. Elas abrem páginas encontradas no conteúdo lido ou em uma busca, endereços simples de páginas e sites conhecidos. Nunca abrem um endereço inventado para transportar o que leram. Somente um modelo altera e-mails, e apenas quando você confirma na tarefa correspondente.

Quando uma rotina tem como objetivo final publicar algo ou enviar uma mensagem, ela faz tudo até essa etapa e mostra o rascunho, como **Publicaria no X:**. Depois de uma execução real, o rascunho aparece em uma tarefa para você aprovar. Uma execução de teste apenas o mostra.

O nome da tarefa indica o assunto e onde o conteúdo será publicado, e **Da sua rotina** logo abaixo abre a rotina. O botão indica a etapa, como **Preparar publicação**: ele prepara o conteúdo, mas não publica nada. Você publica pelo resultado. Se The Machine não puder publicar por você, o botão abre a página em que você pode fazer isso.

A tarefa começa na área da conta pela qual o conteúdo será enviado, como Trabalho para a conta da sua empresa no X. Assim, ela nunca pede para você mudar a área.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, escolhidas com base no que a rotina faz. Só as habilidades relevantes são lidas por completo. O resultado lista as habilidades em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar alguma coisa.

Suas rotinas aparecem em **Suas rotinas**, abaixo de quaisquer sugestões. Um resultado longo é recolhido em uma prévia curta. Toque nele ou em **Mostrar mais** para abrir o resultado completo.

Cada execução considera o último resultado e pode dizer o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para as etapas de leitura que se repetem, como quais e-mails ou mudanças no GitHub verificar. As execuções seguintes começam por essas etapas, usando código simples. Depois, a IA seleciona o que importa e escreve o resultado, com menos tokens. A receita só lê. Se parar de funcionar, a rotina volta a ler por conta própria e corrige o problema. A receita aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, as execuções perdidas não se acumulam: só a mais recente é executada, uma vez. Cada data tem uma única execução, mesmo depois de uma reinicialização.

As rotinas são executadas uma por vez e aguardam quando o uso do seu plano de IA está baixo, como todo trabalho em segundo plano. **Rodar agora** executa a rotina imediatamente, antes das execuções agendadas. O resultado aparece no cartão quando estiver pronto. Se uma execução travar ou não puder começar naquele dia, ela será marcada como não funcionou, e a próxima tentará de novo.

## Mudar ou parar uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** permite mudar o nome e o que ela faz. O horário e os resultados anteriores são mantidos. **Mudar quando** permite definir um novo intervalo com suas próprias palavras, como "todos os dias úteis às 8h". As duas opções têm **Salvar** e **Cancelar**. No computador, Esc ou um clique fora da janela também cancela.

Em **Editar**, **Testar** executa uma vez as novas instruções e mostra o resultado. A rotina permanece como está até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas. Nada do que deixou de ser executado enquanto a rotina estava pausada será executado depois. **Parar** encerra a rotina permanentemente.

Você pode ter até 20 rotinas, incluindo as pausadas. Para adicionar outra, pare uma delas.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e sua observação deve valer para todas as execuções, como "nunca use emojis", a tarefa oferece **Mudar também a rotina**, tanto na tarefa quanto no chat, abaixo da resposta. A opção mostra o que será alterado nas instruções da rotina, que só muda quando você toca em **Mudar**. **Deixar como está** mantém tudo igual. Se a mudança for só para aquele rascunho, a opção não aparece.

## Avançado: etapas de script

Não precisa de script: diga com suas próprias palavras o que a rotina deve fazer, e sua Machine cuida do resto.

Para usuários avançados, uma rotina também pode executar comandos próprios na sua Machine. No menu ⋯, selecione **Avançado: etapas de script**. **Editar** mostra as etapas somente quando a rotina já tem alguma. **Buscar dados** executa um comando primeiro, na pasta definida (sua pasta pessoal, se o campo estiver vazio), por até o tempo indicado em segundos. O resultado impresso pelo comando fica disponível para a rotina usar. Se você não escrever instruções, esse resultado será o resultado da rotina.

Depois de duas execuções com a mesma falha, sua Machine verifica se uma habilidade está desativada, se um comando ou uma pasta não existe ou não pode ser acessado, ou se uma página de busca está indisponível. Se encontrar um desses problemas, ela avisa você uma vez e aguarda. Abra a rotina para corrigir o problema. As execuções automáticas voltam quando tudo estiver funcionando. Uma rotina que você pausou continua pausada.

Indisponibilidades temporárias, limites de uso, tempo limite do navegador e **Nada de novo** não pausam uma rotina. **Testar** não conta entre as duas falhas.

**Verificação** recebe o resultado como entrada depois da execução. Se terminar com erro, o resultado mostra **Não funcionou** e a mensagem da verificação. Se um comando de Buscar dados falhar, o resultado também aparece assim.

Cada comando deve estar em uma única linha e é executado sem um shell: não use pipes nem variáveis. Os scripts são seus e só podem ser definidos no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e avisam você. Ainda assim, nada é enviado nem mantido. Uma rotina nunca envia nada, então uma etapa de script só deve ler.

## Dos seus jobs do OpenClaw

Se você já criou jobs agendados no OpenClaw, sua Machine os lê, sem nunca alterá-los, e sugere como rotinas aqueles que se encaixam, em **Sugerido**. Cada rotina foi executada uma vez, então você já pode ver um resultado real.

A rotina mantém as correções que você fez no job e omite o que ele enviou ou publicou. Se um job executou um script ou leu dados coletados por um script, a rotina inclui essa etapa em Buscar dados. **Adicionar** transforma o job em uma rotina. **Não, obrigado** impede que a rotina sugira aquele job de novo. Se um job lembrava você de fazer algo, ele aparece como uma sugestão de tarefa recorrente em Tarefas.

Antes de adicionar uma sugestão, use **Editar** e **Mudar quando** no menu ⋯ para alterá-la, como qualquer rotina. **Rodar de novo** executa a rotina com as instruções atuais para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela só lê, é executada uma vez por toque e substitui o resultado anterior pelo novo.

Se o chat de uma tarefa criou um job desse tipo para você, ele também aparece em **Sugerido**, com um link para a tarefa. Ao tocar em **Adicionar**, o job antigo é desativado ao mesmo tempo, para que nada seja executado duas vezes.

Você pode ter até três outras sugestões aguardando ao mesmo tempo. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só é desativada quando você toca em **Desativar**. Você pode ativá-la de novo no OpenClaw. **Manter** deixa as duas ativas.

## Com base no que você faz

Sua Machine também percebe tarefas que você repete e sugere transformá-las em rotinas em **Sugerido**, mesmo sem OpenClaw. Ela procura por:

- o mesmo pedido três ou mais vezes seguidas, como "faça um resumo dos chamados de suporte em aberto" toda segunda-feira;
- um e-mail que você envia regularmente, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como mensagens da escola e do clube para seu parceiro: um resumo semanal evita que você precise encaminhar tudo;
- o mesmo pedido que você responde regularmente, como uma aprovação mensal para a mesma pessoa.

Cada sugestão diz o que a rotina observou, como "Pedido 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e já foi executada uma vez para mostrar um resultado real. Pense em um resumo da equipe, um briefing antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um panorama dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere tarefas específicas para você e claramente úteis: um resumo de notícias que inclua apenas suas newsletters, nunca um resumo genérico. Se nada se encaixar, nenhuma sugestão será feita.

A rotina verifica isso no máximo uma vez por dia e apresenta no máximo uma sugestão nova por semana, sem enviar uma notificação. **Não, obrigado** impede que aquela sugestão apareça de novo. Os encaminhamentos e as respostas ficam na conta de onde foram enviados, para que Trabalho e Pessoal não se misturem. Tudo permanece na sua Machine. Uma tarefa que você conclui regularmente aparece como sugestão de tarefa recorrente.

## Rotinas e tarefas recorrentes

Tudo depende de quem faz o trabalho a cada vez. Se for você, uma [tarefa recorrente](recurring.md) aparece de novo. Se for sua Machine, é uma rotina, mesmo quando você ainda precisa aprovar o rascunho. Quando você pede algo no chat, a rotina escolhe a opção certa. Use uma tarefa recorrente para "pagar o aluguel no dia primeiro" e uma rotina para "toda sexta-feira, me diga quais negociações esfriaram".
