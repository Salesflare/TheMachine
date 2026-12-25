---
title: Rotinas
area: cards
summary: Tarefas que sua Machine faz sozinha, em uma frequência definida, como um resumo das suas negociações em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: bb080dc28d63bb65
---
## Crie uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, faça um resumo das minhas negociações em aberto" ou "todas as manhãs dos dias úteis, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Sem um horário definido, ela é executada às 8h. O horário segue o relógio da sua Machine. Na primeira execução, ela recebe um nome curto.

Ao tocar em **Adicionar**, a rotina é executada para teste primeiro, para você ver o resultado antes de mantê-la. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina ativa na frequência definida, **Mudar** testa outras palavras ou um nome novo e **Cancelar** a remove.

## Peça uma rotina no chat

No chat de uma tarefa, no seu chat com a The Machine ou em [Falar](talk-live.md), é só pedir: "podemos repetir isso toda semana?", "fique de olho nisso", "faça isso toda primeira segunda-feira até 15 de junho". Ela começa na hora, sem uma execução de teste, e o chat mostra o nome, a frequência e o próximo horário, com **Abrir** e **Mudar**.

Uma rotina que você pede em uma tarefa usa essa tarefa como base: em cada execução, ela lê o resultado da tarefa e vê para quem você já escreveu, para ninguém receber a mesma mensagem duas vezes. A tarefa mostra "Repete toda quarta-feira", mesmo depois de concluída. Toque nela para abrir a rotina.

Quando uma execução tem mensagens para escrever, até três delas chegam em uma única tarefa, prontas para você ler e **Enviar**. Nada é enviado automaticamente. Se o resultado não tiver nenhuma mensagem, você recebe uma notificação. Se a execução não encontrar nada novo, ela não avisa.

Pergunte sobre as rotinas do mesmo jeito: "o que você faz por mim toda semana?", "mude para as 9h", "pause", "execute agora", "pare de repetir". Quando uma resposta diz que algo está agendado, está mesmo: antes de você ver a resposta, a The Machine confere se ela corresponde às suas rotinas.

## Quando algo acontecer

Uma rotina também pode ser executada quando uma mensagem chega. Comece com "sempre que", depois diga o que acontece, uma vírgula e o que fazer: "sempre que um cliente relatar um bug, procure relatos existentes no GitHub e prepare um follow-up". Adicione uma condição com "somente se": "sempre que chegar uma fatura, somente se ela passar de 1.000, adicione-a à minha planilha".

A execução de teste é um **Testar com base no histórico**: ela lista as mensagens dos últimos 14 dias que teriam iniciado a rotina, sem executar nada. Em uma caixa de entrada movimentada, ela verifica as últimas centenas de mensagens e informa até que data conseguiu voltar. Se suas mensagens começarem mais tarde, como no caso de uma caixa de e-mail conectada há pouco, ela informa quando começam. Toque em **Testar com base no histórico** no cartão da rotina para repetir o teste. O cartão mostra **Quando** e o que acontece, em vez de uma frequência.

Depois, **Teste na mais recente** executa a rotina de verdade na mensagem mais recente encontrada e mostra o resultado, o que ela leu e o que deixou de fora. Nada é enviado nem salvo. **Experimente no próximo** usa outra mensagem.

Para executar uma habilidade desse jeito, selecione **Executar quando…** nela em Aprendizado > Habilidades. O cartão da rotina mostra o nome da habilidade.

A rotina verifica e-mails e chats, a menos que você indique um serviço ("no Slack", "por e-mail") ou reuniões ("um convite para reunião"). Indique um endereço ou domínio ("qualquer pessoa em acme.com") para acompanhar apenas essas mensagens. Indique uma empresa, Trabalho ou Pessoal para limitar a rotina a essa área.

Ela só verifica mensagens recebidas depois que você adiciona ou retoma a rotina. Nunca é executada com base no histórico importado, no que uma conta recém-conectada importa primeiro, nas suas próprias mensagens ou em algo criado pela The Machine, como o rascunho de uma rotina.

Cada execução continua na área das mensagens que a iniciaram: ela lê apenas as mensagens dessa área e usa apenas o que a The Machine aprendeu nela. Os rascunhos ficam à sua espera em uma tarefa, como acontece com qualquer rotina.

As verificações simples vêm primeiro: o tipo de mensagem, quem enviou e a área. Só quando suas instruções exigem uma avaliação, como "relata um bug", um modelo pequeno de IA lê as novas mensagens, em lotes e com um limite diário, para manter o custo baixo.

Mensagens de uma mesma conversa iniciam uma única execução. Uma conversa que já iniciou uma execução não inicia outra por 12 horas. Uma mensagem direta do Slack conta como uma conversa; em um canal, cada thread conta como uma conversa. Uma nova resposta de um cliente em uma conversa do Intercom conta como uma nova mensagem, e o modelo pequeno lê essa resposta. Se uma execução ainda estiver aguardando, ela inclui as novas mensagens.

O cartão informa quantas execuções a rotina inicia por dia: até 50, a menos que você escolha outro número. Em **Mudar quando**, você pode definir Execuções por dia: 20, 50, 100 ou Sem limite. Quando as execuções do dia acabam, o cartão mostra Pausada por hoje e conta as mensagens que ficaram de fora. Aumente o limite para retomá-la na hora.

Mesmo com Sem limite, ainda se aplicam o limite diário de mensagens verificadas pelo modelo pequeno e o limite de uso do seu plano de IA, assim como o limite diário de uso de cada rotina. Quando esse limite acaba, a rotina é pausada até o dia seguinte.

**Mudar quando** alterna entre uma frequência e instruções começando com "sempre que ...". **Pausar** interrompe as verificações. Depois de tocar em **Retomar**, a rotina começa a partir das próximas mensagens recebidas.

## Modelos

Em **Modelos**, na parte inferior de Rotinas, toque em **Adicionar** para ativar uma rotina pronta. Ela é executada na hora uma vez e, depois, todas as manhãs às 7h30 (Limpeza de spam a cada hora, Achados de usados a cada 3 horas, Ligar os pontos, O que mudou? e Descobertas uma vez por semana, Assinaturas e testes uma vez por mês). O cartão mostra as instruções, como em qualquer rotina. Toque em **Editar** para mudar as instruções ou o nome.

Com o GitHub ou o Stripe conectado, a lista começa com um exemplo de rotina executada quando algo acontece:

- “Sempre que uma verificação falhar em main no GitHub, diga o que falhou e por quê”
- “Sempre que um pagamento do Stripe falhar, prepare um e-mail simpático para o cliente”

**Adicionar** mostra primeiro o teste com base no histórico. Toque em **Adicionar** nessa tela para manter a rotina. O resultado aparece no cartão e em uma notificação. Um rascunho fica à sua espera em uma tarefa. O exemplo desaparece quando uma rotina sua é executada nesse serviço.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), uma linha acima das tarefas informa quantas chegaram e o que a rotina faria, com **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida do mesmo jeito quando 5 ou mais e-mails foram movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. **Não, obrigado** significa que ela não será oferecida de novo, e um modelo que você já tinha nunca é oferecido.

**Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do dia anterior. Cada uma tem as opções **Manter** e **Cancelar inscrição**. Para cancelar a inscrição, a rotina usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento do seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela a inscrição na página da lista, usando o próprio navegador. Se a página pedir que você entre na conta, resolva um captcha ou escolha uma opção, você precisa fazer isso. A linha informa o motivo e mostra **Abrir página de cancelamento**.

Se você só quer que uma lista não gere tarefas, mas quer continuar recebendo os e-mails, diga "Esta lista não precisa gerar tarefas" no chat de uma das mensagens.

Recibos, pedidos e avisos de pagamento ficam de fora. Os e-mails recebidos por um endereço de grupo, como o Google Groups, aparecem em nome de quem os escreveu e nunca cancelam sua inscrição no grupo. Se o remetente não tiver um link próprio para cancelar a inscrição, a linha mostra **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Cada e-mail tem as opções **Spam** e **Não é spam**. O Outlook move o spam para Lixo eletrônico e o Gmail marca como spam. A rotina verifica a cada hora, então o spam geralmente aparece antes de você. Enquanto a tarefa estiver aberta, novas mensagens de spam são adicionadas a ela.

Uma conta do Gmail conectada com acesso somente para leitura, como em uma Machine hospedada, não pode mover mensagens para spam. Nesse caso, **Spam** mostra um link para marcar a mensagem no Gmail, e a The Machine se lembra do remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Um remetente é desconhecido se você nunca escreveu para ele. Um assunto começando com “Re:” só conta como conversa em uma thread na qual você escreveu. E-mails recebidos por um endereço de grupo, como o Google Groups, são atribuídos a quem os escreveu, nunca ao grupo.

Você não será perguntado de novo sobre um remetente que marcou como **Não é spam** nessa caixa de e-mail. Se um remetente que você marcou como spam, na tarefa ou na caixa de e-mail, voltar a enviar mensagens para essa caixa, ele aparecerá na próxima tarefa como **Já marcado como spam**, com a opção **Spam** selecionada. Basta tocar uma vez para confirmar.

**Spam** move apenas aquele e-mail, nunca o restante da conversa. E-mails enviados por um grupo ou uma lista de e-mails são analisados do zero a cada vez. As mensagens que você mesmo moveu para spam também ajudam a rotina a encontrar mensagens parecidas.

Nada muda até você confirmar na tarefa ou dizer que sim em [Falar](talk-live.md). Toque em um remetente para ler o e-mail primeiro: ele continua como não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da web não carregam, para o remetente não saber que você abriu o e-mail.

Você não será perguntado de novo sobre remetentes que já avaliou. Se não houver newsletters ou spam em um dia, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Depois que todos os remetentes forem avaliados, a tarefa informa que foi concluída e mostra **Marcar como concluída**.

**Resumo diário** escolhe, uma vez por dia, as poucas partes de newsletters que valem seu tempo e as reúne em uma tarefa. Cada uma explica em uma linha por que é relevante para você. Toque nela para ler o e-mail ou use **Abrir no seu e-mail**. A rotina só considera newsletters, nunca e-mails de pessoas, recibos ou remetentes dos quais você cancelou a inscrição, nem mensagens que já leu. Se nada chamar a atenção, nenhuma tarefa será criada.

A rotina aprende o que interessa para você com base no que abre, marca com estrela ou arquiva sem ler, além das opções **Mais assim** e **Menos assim** em cada sugestão. Os temas que ela escolhe aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um tema com × ou adicione o seu. Os temas tracejados foram aprendidos pela própria rotina. Um novo resumo substitui o anterior que ainda estiver aberto, e a rotina nunca envia notificações.

Ela lê apenas o remetente, o assunto e o início de cada newsletter nova, e faz uma pergunta curta à sua IA sobre elas, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Depois que você altera as instruções, a rotina passa a funcionar como qualquer outra, com base nas suas instruções.

**Aniversários** cria uma tarefa para cada contato próximo que faz aniversário hoje: pessoas para quem você mesmo escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de aniversário, preparada no lugar em que você costuma conversar com a pessoa, como o chat dela no WhatsApp ou sua conversa por e-mail, no idioma dela. A mensagem só é enviada quando você a envia. Se ninguém fizer aniversário, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários (eventos de aniversário do Google e o calendário Aniversários, lidos todas as manhãs mesmo quando não estão sincronizados, e o calendário Aniversários do Outlook), dos seus contatos do Google em uma Machine hospedada por você e de um campo de data chamado Birthday em uma pessoa no Graph. Se nenhum deles tiver um aniversário, o resultado mostra **Ainda não há informações sobre aniversários** e explica como adicionar uma.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferecerá a opção de ler a página de aniversários do Facebook. Toque em **Importar** e a The Machine abre a página no próprio navegador, rola até todos os meses carregarem e lê o nome e o aniversário de cada amigo. Ela mostra quantos aniversários encontrou e quem corresponde a pessoas no seu Graph, usando o nome e o sobrenome. Nomes que pertencem a mais de uma pessoa são ignorados e listados.

Só **Salvar** importa os dados, na página de cada pessoa: o aniversário e a foto do perfil do Facebook, se a pessoa ainda não tiver uma foto. O aniversário ou a foto que você adicionar nessa página continuam lá, e uma foto que a pessoa já tiver nunca é substituída. Nada é enviado ao Facebook.

A rotina nunca lê os dados de novo sozinha. Toque em **Importar de novo** na tarefa para fazer isso. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e entre na sua conta. Depois de entrar, a rotina lê a página automaticamente. A The Machine nunca entra na sua conta por você.

Os amigos que não estão no seu Graph são contabilizados, e alguns nomes são mostrados. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de tocar em Salvar: cada pessoa é adicionada com nome e aniversário, sem compartilhar esses dados com um Fleet de Trabalho. Um nome que já pertença a alguém no seu Graph ou a alguém que você excluiu permanentemente é ignorado. Os lembretes de aniversário continuam aparecendo apenas para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: o preço de cada uma, a próxima data de cobrança e um aviso quando um período de teste termina ou o preço aumenta. Só aparecem as assinaturas identificadas com segurança. Se nada for encontrado, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Uma assinatura mantida não será mencionada de novo, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento, que só é enviado quando você o envia. Entre uma execução e outra, a rotina verifica as assinaturas diariamente e cria uma tarefa quando um período de teste ou uma renovação será cobrado nos próximos 7 dias.

Para fazer isso no site da empresa, como mudar para um plano grátis, peça no chat da tarefa. O pedido vale como sua autorização: a The Machine faz isso no próprio navegador, e qualquer ação além do que você pediu fica à espera da sua confirmação (consulte [Fazer](do-it.md)).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, só quando há um motivo real. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você mesmo conversa há meses, nos dois sentidos. Ou toque em **Outra pessoa** para procurar qualquer outra pessoa no seu Graph pelo nome ou endereço. Enter adiciona a melhor correspondência e Esc fecha a busca. Contatos de trabalho e colegas não aparecem. Remova alguém com ×.

Você só recebe um lembrete quando faz muito mais tempo do que o normal que vocês não conversam e há algo específico para dizer: uma novidade que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda em aberto ou uma mensagem que você nunca respondeu.

Uma novidade com uma data futura, como uma mudança no próximo mês, é verificada de novo logo depois dessa data, junto com as mensagens mais recentes. Ela vira uma tarefa com o motivo e uma mensagem curta preparada no lugar em que vocês costumam conversar, no idioma da pessoa. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana, um por pessoa por mês, e nenhum para alguém com quem você conversou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais tempo antes de falar sobre essa pessoa. O tempo de espera aumenta a cada vez.

A rotina nunca envia notificações e fica na área Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca se baseia em trabalho (o que chegou às suas contas de trabalho ou uma promessa ou informação sobre trabalho) e, se houver uma conversa fora do trabalho, o rascunho é preparado nela.

**Achados de usados** acompanha uma busca em um site de usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça a busca com os filtros que quiser, copie o endereço dos resultados e cole-o depois de tocar em **Adicionar**. Se quiser, adicione filtros com suas próprias palavras, como “menos de 300, até 30 km, sem anúncios de ‘para peças’”. Cada busca tem sua própria rotina, então adicione outra para cada nova busca.

A cada 3 horas, a rotina abre a busca no próprio navegador da The Machine e procura anúncios que ainda não viu. Primeiro, verifica o preço, a distância e os termos que você excluiu, usando código simples.

Cada anúncio novo que passar por essa verificação é aberto. Sua IA avalia o estado do produto com base na foto e na descrição, e o vendedor com base nas avaliações, na nota e no tempo de existência da conta. Os anúncios mais interessantes aparecem em uma tarefa, com foto, título, preço e uma avaliação de uma linha. Toque em um deles para abrir o anúncio no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos achados são adicionados no início da lista, a contagem aumenta e você recebe outra notificação, porque as boas ofertas acabam rápido. Marque a tarefa como concluída para que o próximo achado comece uma nova. Se uma execução não encontrar nada interessante, nada muda.

A rotina é cuidadosa e mantém o custo baixo: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação é uma pergunta curta para sua IA, com uma foto. Na primeira execução, ela verifica os anúncios mais recentes e marca os demais como já vistos. Assim, as próximas execuções trazem apenas novidades.

Se o site pedir que você entre na conta, mostrar uma verificação para robôs ou impedir a leitura, uma tarefa informa o que aconteceu e mostra **Abrir** para você ver a página no navegador da The Machine. Entre na conta ou resolva a verificação por conta própria. Na próxima execução, a rotina tentará ler a página de novo. A The Machine nunca entra na sua conta nem resolve verificações por você, e nunca entra em contato com um vendedor, faz ofertas ou compra.

**Alterar busca** no cartão da rotina permite inserir outro endereço ou mudar os filtros. **Mudar quando** permite escolher outra frequência, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas online que chegam por e-mail e identifica o que você compra repetidamente, como café, ração ou vitaminas. Quando provavelmente estiver na hora de comprar o item de novo, a rotina cria uma tarefa com o item, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [a finalização da compra na loja](shop.md) com o mesmo item e a mesma quantidade, quando a The Machine consegue confirmar que encontrou o produto certo. Caso contrário, abre a página do item na loja. Confira os dados e pague no site da loja. A The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo item em intervalos regulares. Uma compra isolada ou um intervalo fora do comum não gera uma tarefa. No momento, ela lê pedidos de lojas que usam Shopify. Sua IA lê apenas novos e-mails de pedido dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações, e comprar o item de novo fecha a tarefa em aberto.

**Ligar os pontos** lê conversas recentes lado a lado uma vez por semana, procurando algo que só aparece quando mensagens separadas são analisadas em conjunto. Por exemplo, três clientes relatam o mesmo bug e outra conversa tem a solução, ou uma data de família coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana, cada uma com as mensagens que reuniu e um rascunho ou plano pronto. Trabalho e Pessoal nunca se misturam. Uma relação pouco clara, uma data que já passou ou algo que uma tarefa já cobre não gera uma tarefa. Conversas que já foram reunidas uma vez não são reunidas de novo. Se não houver nada claro em uma semana, a rotina mostra **Nada de novo**.

A rotina lê cada conversa uma vez e só volta a lê-la quando chega uma nova mensagem, então uma semana usa algumas perguntas curtas da sua IA. **Rodar agora** verifica na hora. **Testar** em **Editar** mostra o que a rotina criaria, sem criar tarefas.

**O que mudou?** compara novas mensagens com as antigas, uma vez por semana, nos seus e-mails e chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e outros), inclusive entre serviços: uma mensagem no WhatsApp pode mudar o sentido de algo que foi dito em um e-mail meses atrás. Trabalho e Pessoal nunca são comparados. A rotina ainda não está disponível para todos: ela só aparece em Modelos nas Machines em que foi ativada.

Uma funcionalidade que você lançou pode eliminar uma objeção de um comprador, uma recomendação pode atender a uma nova necessidade ou uma decisão que você explicou pode se basear em uma suposição que deixou de ser válida.

A tarefa explica com clareza o que mudou e em relação a quê, como "a Acme agora diz que a exportação está disponível; no e-mail de março, dizia que ainda não estava" ou "sua mensagem de março no WhatsApp", e inclui as duas mensagens e um rascunho ou uma comparação.

Nada é enviado automaticamente. Conversas para saber como vão as coisas, aniversários, newsletters e notícias sem mudanças não geram tarefas. **Não precisa** descarta aquela conversa anterior, mesmo que chegue outra atualização. A rotina verifica uma amostra e cria no máximo quatro tarefas por semana, então pode não encontrar uma correspondência. **Parar** encerra as verificações.

**Descobertas** pesquisa na web uma vez por semana para encontrar coisas que podem mudar o que você faz: uma bolsa ou um prazo relevante para seu trabalho, uma regra que afeta um projeto ou uma ferramenta melhor para resolver um problema das suas tarefas. A rotina considera seus projetos, tarefas abertas há vários dias, o que aprendeu sobre você e os temas de interesse do seu resumo. É comum não encontrar nada. Nesse caso, nenhuma tarefa é criada.

Trabalho e Pessoal são analisados separadamente, e cada descoberta vira uma tarefa discreta na área correspondente, com uma breve explicação e links para as fontes. A rotina nunca pesquisa a mesma coisa duas vezes na mesma semana nem mostra a mesma página duas vezes. Se você marcar **Não precisa** e informar um motivo, a rotina leva isso em conta. Duas descobertas sobre o mesmo tema fazem com que ela pare de procurar esse tema. **Fazer** em uma descoberta apenas lê e prepara um rascunho. Para se inscrever ou enviar algo, ela espera sua autorização.

As buscas usam apenas palavras simples em inglês, palavras dos temas do seu resumo e este ano ou o próximo, como “small software firm innovation grant”. Todas as outras palavras ficam de fora: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. As palavras que você alterar orientam o que a rotina procura, mas ela continua usando o próprio código, e essas palavras nunca mudam o que uma busca pode enviar.

As buscas usam o serviço de pesquisa na web que sua Machine já tem. Cada execução tem um limite de buscas e de uso de IA e para quando chega a esse limite.

Enquanto a rotina de um modelo mantiver as instruções originais, ela usa o próprio código, sem usar seu plano de IA (a Limpeza de spam lista primeiro os novos e-mails de remetentes desconhecidos usando código, e só faz uma pergunta curta à sua IA quando encontra algum; Manter contato só pergunta sobre uma ou duas pessoas escolhidas). Um novo nome não muda isso. Depois que você alterar as instruções, a rotina passa a funcionar como qualquer outra, com base nas suas instruções.

A Limpeza de newsletters e a Limpeza de spam continuam criando a mesma tarefa, com uma opção para cada e-mail. Uma rotina de Aniversários editada mostra o resultado e, no máximo, um rascunho, em vez de criar uma tarefa por pessoa. Toque em **Voltar ao modelo** em **Editar** para restaurar as instruções originais.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e mostra o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem um resultado conta como uma execução que não funcionou, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como o X no navegador. Elas não enviam, respondem, publicam nem alteram nada. Abrem páginas encontradas no que leram ou em uma busca, endereços simples de páginas e sites conhecidos. Nunca abrem um endereço inventado para incluir o que leram. Só um modelo pode alterar e-mails, e apenas depois que você confirma na tarefa correspondente.

Quando a rotina termina com uma publicação ou mensagem, ela faz tudo até essa etapa e mostra o rascunho, como **Publicaria no X:**. Depois de uma execução real, o rascunho aparece como uma tarefa para você aprovar. Uma execução de teste só o mostra na tela.

O nome da rotina informa o assunto e para onde ela vai. Toque em **Da sua rotina**, abaixo do nome, para abrir a rotina. O botão indica a etapa, como **Preparar publicação**: ele deixa tudo pronto, mas não publica nada. Você publica a partir do resultado. Se a The Machine não puder publicar por você, o botão abre a página em que você pode fazer isso.

A tarefa começa na área da conta pela qual será enviada, como Trabalho para a conta X da sua empresa, então não é preciso movê-la.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, escolhidas com base no que a rotina faz. Só as habilidades relevantes são lidas na íntegra. O resultado lista essas habilidades em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar nada.

Suas rotinas aparecem em **Suas rotinas**, abaixo das sugestões. Um resultado longo é recolhido em uma prévia curta. Toque em **Mostrar mais** ou no próprio resultado para abri-lo.

Cada execução sabe qual foi o resultado anterior e pode dizer o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para automatizar a leitura que se repete, como quais e-mails ou mudanças no GitHub verificar. Nas próximas execuções, ela verifica esses dados primeiro, usando código simples. A IA só escolhe o que importa e escreve o resultado, com menos tokens. A receita só lê. Se parar de funcionar, a rotina lê os dados por conta própria e corrige a receita. Ela aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, as execuções perdidas não se acumulam: só a mais recente é executada, uma vez. Cada data tem uma única execução, inclusive depois de uma reinicialização.

A rotina começa a ser executada cerca de um minuto depois do horário definido. Se duas rotinas estiverem marcadas para o mesmo horário, uma será executada depois da outra. Todas aguardam quando o limite de uso do seu plano de IA está baixo, como acontece com as outras tarefas em segundo plano.

Em um computador pequeno com OpenClaw, uma rotina pode esperar até meia hora para que a verificação das suas mensagens termine.

**Rodar agora** executa a rotina na hora, antes das execuções agendadas. Quando o resultado estiver pronto, ele aparece no cartão. Se uma execução travar ou não puder começar naquele dia, ela aparece como não concluída e a próxima execução tentará de novo.

Se uma execução for interrompida por uma reinicialização, uma perda de conexão ou um serviço de IA muito ocupado, sua Machine tenta executá-la de novo no mesmo dia: depois de 1, 10, 30 e 120 minutos e, quando houver espaço, assim que o limite do seu plano de IA permitir. O cartão informa quando. Essa ainda é a única execução daquele dia, então você nunca recebe dois resultados. Não quer esperar? Toque em **Rodar agora**.

Se a execução continuar sem funcionar ou o dia acabar, o cartão explica o motivo. Toque em **Rodar agora** para executá-la mais uma vez. No caso de uma rotina que funciona quando algo acontece, toque em **Rodar de novo**.

## Altere ou pare a rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** muda o nome e o que ela faz. O horário e os resultados anteriores continuam iguais. **Mudar quando** permite escolher outra frequência com suas próprias palavras, como "todos os dias úteis às 8h". As duas opções têm **Salvar** e **Cancelar**. Em um computador, Esc ou um clique fora da janela também cancela.

Em **Editar**, **Testar** executa uma vez com as novas instruções e mostra o resultado na tela. A rotina continua como estava até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas. O que deixou de ser executado durante a pausa não é executado depois. **Parar** encerra a rotina de vez.

É possível ter até 20 rotinas, incluindo as pausadas. Pare uma para adicionar outra.

Quando você toca em **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela e a observação vale para todas as execuções, como "nunca use emoji", a tarefa oferece **Mudar também a rotina**, na própria tarefa e no chat, abaixo da resposta. A rotina mostra o que mudaria nas instruções e só é alterada quando você toca em **Mudar**. **Deixar como está** mantém as instruções. Uma correção que só se aplica àquele rascunho não gera essa opção.

## Avançado: etapas de script

Não precisa escrever um script. Diga com suas próprias palavras o que uma rotina deve fazer, e sua Machine cuida do resto.

Para quem precisa de mais controle, uma rotina também pode executar seus próprios comandos na sua Machine. No menu ⋯, selecione **Avançado: etapas de script**. **Editar** só mostra as etapas quando a rotina já tem alguma. **Buscar dados** executa um comando antes, na pasta indicada (ou na sua pasta pessoal, se o campo estiver vazio), por no máximo o número de segundos definido. O que o comando exibe é usado pela rotina. Se você não escrever nenhuma instrução, o resultado será o que o comando exibir.

Depois de duas execuções que falham do mesmo jeito, sua Machine verifica se uma habilidade está desativada, se falta um comando ou uma pasta, se algo está inacessível ou se uma página de busca não existe. Se encontrar algum desses problemas, ela avisa uma vez e espera. Abra a rotina para corrigir o problema. As execuções automáticas são retomadas quando a configuração voltar a funcionar. Uma rotina que você pausou continua pausada.

Interrupções temporárias, limites de uso, tempo limite do navegador e **Nada de novo** não pausam uma rotina. **Testar** não conta para o limite de duas falhas.

**Verificação** recebe o resultado como entrada depois da execução. Se terminar com um erro, a execução mostra **Não funcionou** e a mensagem da verificação. Um comando de Buscar dados que falhar mostra a mesma mensagem.

Cada comando deve estar em uma única linha e é executado sem shell: sem pipes nem variáveis. As etapas de script são suas e só podem ser definidas no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e avisam que fizeram isso, mas não enviam nem salvam nada. Uma rotina nunca envia nada, então uma etapa de script deve apenas ler.

## Das suas tarefas do OpenClaw

Se você já tinha criado tarefas agendadas no OpenClaw, sua Machine as lê (nunca as altera) e oferece como rotinas, em **Sugerido**, aquelas que podem funcionar. Cada uma foi executada uma vez, então você vê um resultado real.

A rotina mantém suas correções à tarefa e deixa de fora o que ela enviou ou publicou. Uma tarefa que executava um script ou lia o resultado de um script é incluída como Buscar dados. **Adicionar** transforma a tarefa em rotina. **Não, obrigado** impede que a sugestão dessa tarefa apareça de novo. Uma tarefa que lembrava você de fazer algo aparece em To-dos como uma sugestão de tarefa recorrente.

Antes de adicionar uma sugestão, use **Editar** e **Mudar quando** no menu ⋯ para alterá-la, como faria com qualquer rotina. **Rodar de novo** executa a rotina agora com as instruções atuais para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela só lê, é executada uma vez por toque e o resultado novo substitui o anterior.

Se o chat de uma tarefa criou uma tarefa desse tipo para você, ela também aparece em **Sugerido**, com um link para a tarefa. Ao tocar em **Adicionar**, a tarefa antiga é desativada na mesma hora, para que nada seja executado duas vezes.

No máximo três outras sugestões ficam disponíveis por vez. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só é desativada se você tocar em **Desativar**. Você pode ativá-la de novo no OpenClaw. **Manter** deixa as duas em execução.

## Com base no que você faz

Sua Machine também percebe tarefas que você faz com frequência e oferece uma rotina em **Sugerido**, mesmo sem OpenClaw. Ela procura:

- o mesmo pedido feito três vezes seguidas ou mais, como "faça um resumo dos chamados de suporte em aberto" toda segunda-feira;
- um e-mail que você envia regularmente, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha, um por um, para a mesma pessoa, como e-mails da escola e do clube para seu parceiro: um resumo semanal para essa pessoa evita encaminhar cada e-mail;
- o mesmo pedido que você responde regularmente, como uma aprovação mensal para a mesma pessoa.

Cada sugestão informa o que a rotina identificou, como "Pedido 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e já foi executada uma vez para você ver um resultado real. Pense em um resumo da equipe, um briefing antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um acompanhamento dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere algo que seja específico para você e claramente útil: um resumo de notícias baseado apenas nas suas próprias newsletters, nunca um resumo genérico. Se nada se encaixar, nenhuma sugestão será criada.

Ela verifica no máximo uma vez por dia e adiciona no máximo uma sugestão por semana, sem enviar notificações. **Não, obrigado** impede que aquela sugestão volte a aparecer. Mensagens encaminhadas e respostas continuam na conta de onde foram enviadas, então Trabalho e Pessoal não se misturam. Tudo permanece na sua Machine. Uma tarefa que você conclui regularmente aparece como sugestão de tarefa recorrente.

## Rotinas e tarefas recorrentes

A escolha depende de quem faz o trabalho a cada vez. Se é você, uma [tarefa recorrente](recurring.md) volta a aparecer. Se é sua Machine, crie uma rotina, mesmo que você ainda aprove o que ela preparou. Se pedir pelo chat, ela escolhe a opção certa. Use uma tarefa recorrente para "pagar o aluguel no primeiro dia do mês" e uma rotina para "toda sexta-feira, me diga quais negociações ficaram paradas".
