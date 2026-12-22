---
title: Rotinas
area: cards
summary: Trabalhos que sua Machine faz sozinha, em uma frequência definida, como um resumo das suas oportunidades em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, mail_cleanup.py, mail_cleanup_app.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 5748955876c052a3
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, resuma minhas oportunidades em aberto" ou "toda manhã de dia útil, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Sem um horário definido, ela é executada às 8h, no horário da sua Machine. A primeira execução dá um nome curto à rotina.

Ao tocar em **Adicionar**, a rotina é testada primeiro para você ver o resultado antes de mantê-la. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina na frequência definida, **Mudar** testa outras palavras ou um novo nome, e **Cancelar** descarta a rotina.

## Quando algo acontece

Uma rotina também pode ser executada quando chega uma mensagem. Comece com "sempre que", depois diga o que acontece, uma vírgula e o que fazer: "sempre que um cliente relatar um bug, confira no GitHub se já existem relatos e prepare um follow-up". Adicione uma condição com "somente se": "sempre que chegar uma fatura, somente se for acima de 1.000, adicione-a à minha planilha".

O teste é um **Testar com base no histórico**: ele lista quais mensagens dos últimos 14 dias teriam iniciado a rotina, sem executá-la. Em uma caixa de entrada movimentada, ele verifica as últimas centenas de mensagens e informa até que data conseguiu voltar. Se suas mensagens começarem mais tarde, como no caso de uma caixa de e-mail conectada há pouco, ele informa a partir de quando elas aparecem. **Testar com base no histórico**, no cartão da rotina, faz o teste novamente. No cartão, **Quando** e o que acontece aparecem no lugar da frequência.

**Teste na mais recente** executa a rotina de verdade na mensagem mais recente encontrada e mostra o resultado, incluindo o que ela leu e o que deixou de fora. Nada é enviado nem salvo. **Experimente no próximo** usa outra mensagem.

Para executar uma habilidade desse jeito, escolha **Executar quando…** nela em Aprendizado > Habilidades. O cartão da rotina mostra o nome da habilidade.

A rotina verifica e-mails e chats, a menos que suas palavras indiquem um serviço ("no Slack", "por e-mail") ou reuniões ("um convite de reunião"). Indique um endereço ou domínio ("qualquer pessoa em acme.com") para monitorar apenas essas pessoas. Indique uma empresa, Trabalho ou Pessoal para manter a rotina naquela área.

Ela só verifica mensagens que chegam depois que você a adiciona ou retoma. Nunca é executada com base no histórico importado, no que uma conta recém-conectada traz na primeira vez, nas suas próprias mensagens nem em conteúdo criado pela The Machine, como o rascunho de uma rotina.

Cada execução permanece na área das mensagens que a iniciaram: a rotina lê apenas as mensagens dessa área e usa apenas o que a The Machine aprendeu nela. Os rascunhos ficam em uma tarefa para você, como acontece com qualquer rotina.

As verificações simples vêm primeiro: o tipo de mensagem, quem a enviou e a área a que pertence. Só quando suas palavras exigem interpretação, como "relata um bug", um modelo pequeno de IA lê as novas mensagens, em lotes e com um limite diário, para manter os custos baixos.

Mensagens de uma mesma conversa iniciam uma única execução, e uma conversa que já iniciou uma execução não inicia outra por 12 horas. Uma mensagem direta no Slack conta como uma conversa; em um canal, cada conversa é definida pelos tópicos. Uma nova resposta de um cliente em uma conversa do Intercom conta como uma nova mensagem, e o modelo pequeno lê essa resposta. Se uma execução ainda estiver aguardando, ela inclui as novas mensagens.

O cartão informa quantas execuções a rotina inicia por dia: até 50, a menos que você escolha outro número. Em **Mudar quando**, você pode definir Execuções por dia como 20, 50, 100 ou Sem limite. Quando todas as execuções do dia forem usadas, o cartão mostra Pausada por hoje e conta as mensagens que ficaram de fora. Aumentar o limite reinicia a rotina na hora.

Com Sem limite, ainda se aplicam o limite diário de mensagens que o modelo pequeno verifica e o limite de uso do seu plano. O mesmo vale para o limite diário de uso de cada rotina: quando ele acaba, a rotina é pausada até amanhã.

**Mudar quando** alterna entre uma frequência e as palavras "sempre que...". **Pausar** impede a rotina de verificar mensagens. Depois de **Retomar**, ela começa a partir do que chegar em seguida.

## Modelos

Em **Modelos**, na parte inferior de Rotinas, toque em **Adicionar** para ativar uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30 (Limpeza de spam a cada hora, Achados de usados a cada 3 horas, Ligar os pontos, O que mudou? e Descobertas uma vez por semana, Assinaturas e testes uma vez por mês). O cartão mostra as palavras da rotina, como em qualquer outra, e **Editar** permite mudar o texto ou o nome.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), uma linha acima das suas tarefas informa quantas chegaram e o que a rotina faria, com as opções **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida do mesmo jeito quando 5 ou mais e-mails foram movidos para spam manualmente em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. **Não, obrigado** significa que ela não será oferecida de novo. Um modelo que você já tinha nunca será oferecido novamente.

**Limpeza de newsletters** cria uma tarefa por área (Trabalho e Pessoal) com as newsletters do último dia. Cada uma tem as opções **Manter** ou **Cancelar inscrição**. A opção para cancelar inscrição usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento pelo seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela sua inscrição na página da lista, usando o próprio navegador. Você cuida de qualquer login, captcha ou escolha nessa página: a tarefa informa o motivo e mostra **Abrir página de cancelamento**.

Se você só quer impedir que uma lista gere tarefas, mas quer continuar recebendo os e-mails, diga "Nenhuma mensagem desta lista precisa virar tarefa" no chat de uma delas.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails recebidos por um endereço de grupo, como um Google Group, são listados com o nome de quem os escreveu e nunca cancelam sua inscrição no grupo. Se o remetente não tiver uma opção própria para cancelar a inscrição, a tarefa mostra **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com mensagens de remetentes desconhecidos que parecem spam. Cada mensagem tem as opções **Spam** ou **Não é spam**. O Outlook move o spam para a pasta Lixo Eletrônico e o Gmail marca como spam. A rotina verifica a cada hora, então o spam costuma aparecer antes de você. Novas mensagens de spam são adicionadas à mesma tarefa enquanto ela estiver aberta.

Uma conta do Gmail conectada apenas para leitura, como em uma Machine hospedada, não pode mover mensagens para spam. Nesse caso, **Spam** mostra um link para marcar a mensagem no Gmail, e a The Machine se lembra do remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Um remetente é desconhecido quando você nunca escreveu para ele. Um "Re:" só conta como conversa em um tópico no qual você escreveu. Mensagens recebidas por um endereço de grupo, como um Google Group, são atribuídas a quem as escreveu, nunca ao grupo.

Não perguntamos de novo sobre um remetente que você marcou como **Não é spam**. Quando uma mensagem de alguém que você marcou como spam, na tarefa ou na sua caixa de entrada, chega de novo nessa caixa de entrada, ela aparece na próxima tarefa como **Já marcado como spam**, com **Spam** selecionado. Um toque confirma a ação.

**Spam** move apenas aquele e-mail, nunca o restante da conversa. Mensagens recebidas por um grupo ou lista de e-mails são analisadas do zero a cada vez. As mensagens que você mesmo moveu para spam também ajudam a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou dizer que sim em [Conversar](talk-live.md). Toque em um remetente para ler o e-mail primeiro: ele continua não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da web não carregam, para que o remetente não saiba que a mensagem foi aberta.

Não perguntamos de novo sobre remetentes cuja classificação você já decidiu. Um dia sem newsletters ou spam não gera uma tarefa, e essas tarefas nunca enviam notificações.

Quando você tiver decidido sobre todos os remetentes, a tarefa informa que terminou e mostra **Marcar como feito**.

**Resumo diário** escolhe, uma vez por dia, os poucos trechos de newsletters que valem seu tempo e reúne tudo em uma tarefa. Cada trecho explica em uma linha por que é relevante para você. Toque nele para ler o e-mail ou use **Abrir no seu e-mail**. Só entram newsletters, nunca mensagens de pessoas, recibos ou remetentes dos quais você cancelou a inscrição, e nunca mensagens que já leu. Se nada se destacar, nenhuma tarefa será criada.

A rotina aprende do que você gosta com base no que abre, marca com estrela ou arquiva como não lido, e nas opções **Mais assim** e **Menos assim** de cada seleção. Os temas escolhidos aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um tema com × ou adicione o seu. Os temas com linha tracejada foram aprendidos pela rotina. Um novo resumo substitui o que estiver aberto e nunca envia uma notificação.

A rotina lê apenas o remetente, o assunto e o começo de cada newsletter nova, e faz uma pergunta curta à sua IA sobre elas, com um limite diário para manter os custos baixos. **Mudar quando** define o horário. Depois que você muda as palavras da rotina, ela passa a funcionar como qualquer outra rotina, seguindo as suas instruções.

**Aniversários** cria uma tarefa para cada pessoa próxima que faz aniversário hoje: pessoas para quem você mesmo escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de felicitações, preparada no lugar em que você costuma conversar com a pessoa, como o chat dela no WhatsApp ou a conversa por e-mail, no idioma dela. A mensagem só é enviada quando você a envia. Um dia sem aniversários não gera uma tarefa.

Os aniversários vêm dos seus calendários (eventos de aniversário e o calendário Aniversários do Google, lidos todas as manhãs mesmo quando não estão sincronizados, e o calendário Aniversários do Outlook), dos seus contatos do Google em uma Machine hospedada por você e de um campo de data chamado Birthday em uma pessoa no Graph. Quando nenhum deles tiver um aniversário, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar uma.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferece a opção de ler a página de aniversários do Facebook. Toque em **Importar** e a The Machine abre a página no próprio navegador, rola até todos os meses carregarem e lê o nome e o aniversário de cada amigo. Ela mostra quantos aniversários encontrou e quais pessoas correspondem a pessoas no seu Graph, com base no nome e sobrenome. Nomes que pertencem a mais de uma pessoa são ignorados e listados.

Só **Salvar** mantém os dados, na página de cada pessoa: o aniversário e a foto do perfil do Facebook, caso a pessoa ainda não tenha uma foto. Um aniversário ou uma foto que você definir nessa página permanece, e uma foto que a pessoa já tenha nunca é substituída. Nada é escrito no Facebook.

A rotina não importa os dados novamente sozinha. Toque em **Importar de novo** na tarefa para fazer isso. Você precisa estar com uma sessão iniciada no Facebook pelo navegador. Se não estiver, toque em **Entrar no Facebook** na tarefa e entre por lá. Depois que você entrar, a rotina lê a página sozinha. A The Machine nunca entra por você.

A rotina conta os amigos que ninguém no seu Graph conhece e mostra alguns nomes. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de salvar: cada pessoa com nome e aniversário, sem compartilhar com um Fleet de Trabalho. Pessoas com nomes que alguém no seu Graph já tem, ou que alguém excluiu permanentemente, são ignoradas. Os lembretes de aniversário continuam sendo enviados apenas para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de **Importar de novo**.

**Assinaturas e testes** lê seus recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: o preço de cada uma, a próxima data de cobrança e um aviso quando um teste terminar ou o preço aumentar. Só são listadas as assinaturas identificadas com segurança. Se nenhuma for encontrada, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Não perguntamos de novo sobre uma assinatura mantida, a menos que o preço mude. **Cancelar** mostra a página de cancelamento da assinatura ou prepara um rascunho pedindo o cancelamento, que só é enviado quando você o envia. Entre as execuções mensais, a rotina verifica tudo diariamente e cria uma tarefa quando um teste ou uma renovação será cobrado em até 7 dias.

Para cancelar no site, por exemplo, para mudar para um plano gratuito, peça isso no chat da tarefa. Seu pedido é a sua autorização: a The Machine faz isso no próprio navegador, e qualquer coisa além do que você pediu aguarda sua confirmação (veja [Fazer](do-it.md)).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, mas só quando há um motivo real. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você mesmo conversa nos dois sentidos ao longo de vários meses, ou toque em **Outra pessoa** para buscar qualquer outra pessoa no seu Graph pelo nome ou endereço. Enter adiciona o primeiro resultado; Esc fecha a busca. Contatos de trabalho e colegas não aparecem. Remova alguém com ×.

Você só recebe um lembrete quando faz muito mais tempo do que o normal que não conversa com a pessoa e há algo específico para dizer: novidades que ela compartilhou, inclusive no resumo da página dela, uma promessa ainda não cumprida ou uma mensagem que você nunca respondeu.

Novidades com uma data futura, como uma mudança no mês que vem, são verificadas de novo logo depois dessa data, junto com as mensagens mais recentes. A tarefa inclui o motivo e uma mensagem curta preparada no lugar em que você costuma conversar com a pessoa, no idioma dela. Ela só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana, um por pessoa por mês, e nenhum para alguém com quem você conversou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais tempo antes de sugerir essa pessoa, e o intervalo aumenta a cada vez.

A rotina nunca envia notificações e fica na área Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca se baseia em trabalho (o que chegou às suas contas de Trabalho ou uma promessa ou fato sobre trabalho) e prepara a mensagem em uma conversa fora do trabalho, se houver uma.

**Achados de usados** monitora uma busca em um site de usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça a busca no site com os filtros que quiser, copie o endereço dos resultados e cole depois de tocar em **Adicionar**. Se quiser, adicione filtros com suas próprias palavras, como “abaixo de 300, até 30 km, sem ‘para peças’”. Cada busca tem sua própria rotina. Para fazer outra, adicione uma nova.

A cada 3 horas, a The Machine abre a busca no próprio navegador e procura anúncios que ainda não viu. O preço, a distância e os termos que você excluiu são verificados primeiro, com código simples.

Cada novo anúncio que passar por esses filtros é aberto, e sua IA avalia o estado do produto com base na foto e na descrição, além do vendedor com base nas avaliações, na classificação e no tempo de existência da conta. Os anúncios interessantes aparecem em uma tarefa, com foto, título, preço e uma avaliação de uma linha. Toque em um deles para abrir o anúncio no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos achados aparecem no topo, o número de resultados aumenta e você recebe outra notificação, porque boas ofertas acabam rápido. Quando você marca a tarefa como feita, o próximo achado inicia uma nova tarefa. Uma execução sem bons resultados não muda nada.

A rotina é cuidadosa e econômica: uma leitura da busca por execução, no máximo 6 anúncios abertos por execução, com uma pausa entre eles, e no máximo 40 anúncios verificados por dia em todas as suas buscas. Cada verificação é uma pergunta curta à sua IA, com uma foto. Na primeira execução, ela verifica os anúncios mais recentes e considera os demais como já vistos. Assim, as próximas execuções trazem apenas anúncios novos.

Se o site pedir que você entre, mostrar uma verificação de robô ou impedir a leitura, uma tarefa avisa você e mostra **Abrir** para ver a página no navegador da The Machine. Entre ou faça a verificação por conta própria. A próxima execução fará uma nova leitura. A The Machine nunca entra nem resolve verificações por você e nunca entra em contato com vendedores, faz ofertas ou compra.

**Alterar busca**, no cartão da rotina, permite adicionar um novo endereço ou filtros. **Mudar quando** permite escolher outra frequência, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas on-line no seu e-mail e identifica o que você compra várias vezes, como café, ração ou vitaminas. Quando estiver perto da hora de comprar de novo, a rotina cria uma tarefa com o produto, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [a finalização da compra na loja](shop.md) com o mesmo produto e a mesma quantidade, quando a The Machine consegue confirmar que encontrou o produto certo. Caso contrário, ela abre a página do produto. Confira o pedido e pague na página da loja. A The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo produto em intervalos regulares. Por isso, uma compra única ou um intervalo fora do comum não gera uma tarefa. Por enquanto, ela lê lojas que usam Shopify. Sua IA lê apenas e-mails novos de pedidos dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações, e um novo pedido do produto fecha a tarefa aberta.

**Ligar os pontos** lê lado a lado suas conversas recentes uma vez por semana, em busca de coisas que só aparecem quando conversas separadas são analisadas juntas. Por exemplo, três clientes relatam o mesmo bug e outra conversa tem a solução, ou uma data de família entra em conflito com uma reserva.

A rotina cria no máximo quatro tarefas por semana. Cada uma cita as mensagens que relaciona e inclui um rascunho ou plano pronto. Trabalho e Pessoal nunca se misturam. Uma conexão fraca, uma data que já passou ou algo que uma tarefa já cobre não gera uma nova tarefa. Conversas que já foram relacionadas uma vez não são analisadas juntas de novo. Se nada relevante aparecer durante a semana, a rotina mostra **Nada de novo**.

A rotina lê cada conversa uma vez e só volta a lê-la quando chega uma nova mensagem. Assim, uma semana usa apenas algumas perguntas curtas da sua IA. **Rodar agora** inicia a rotina imediatamente. **Testar**, em **Editar**, mostra o que ela criaria sem criar tarefas.

**O que mudou?** compara mensagens novas com mensagens mais antigas uma vez por semana, nos seus e-mails e chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e outros), inclusive entre serviços. Uma mensagem no WhatsApp pode mudar o significado de algo dito em um e-mail meses atrás. Trabalho e Pessoal nunca são comparados. A rotina ainda não está disponível para todo mundo: ela aparece em Modelos apenas nas Machines em que foi ativada.

Um recurso que você lançou pode ter resolvido uma objeção de um comprador, uma recomendação pode atender a uma nova necessidade ou uma decisão que você explicou pode se basear em uma suposição que já não vale.

Uma tarefa explica claramente o que mudou e em relação a quê, como "agora a Acme diz que a exportação está disponível; no e-mail de março, dizia que estava faltando" ou "sua mensagem de março no WhatsApp", e inclui as duas mensagens e um rascunho ou comparação.

Nada é enviado automaticamente. Mensagens para saber como alguém está, aniversários, newsletters e novidades sem mudanças não geram tarefas. **Não precisa** descarta aquela conversa anterior, mesmo que chegue outra atualização. A rotina verifica uma amostra e cria no máximo quatro tarefas por semana, então pode não encontrar algumas correspondências. **Parar** encerra as verificações.

**Descobertas** pesquisa na web uma vez por semana coisas que podem mudar o que você faz: um subsídio ou prazo relacionado ao seu trabalho, uma regra que afeta um projeto ou uma ferramenta melhor para um problema que aparece nas suas tarefas. A rotina usa seus projetos, tarefas que ficaram abertas por vários dias, o que aprendeu sobre você e seus interesses no resumo diário. É comum não encontrar nada. Nesse caso, nenhuma tarefa será criada.

Trabalho e Pessoal são analisados separadamente. Cada descoberta vira uma tarefa discreta naquela área, com uma explicação curta e links para as fontes. A rotina nunca pesquisa a mesma coisa duas vezes em uma semana nem mostra a mesma página duas vezes. **Não precisa**, acompanhado de um motivo, ajuda a direcionar as próximas buscas. Duas descobertas sobre o mesmo tema fazem a rotina parar de procurá-lo. **Fazer** em uma descoberta apenas lê e prepara rascunhos. A rotina só se inscreve em algo ou envia algo com a sua autorização.

As buscas enviam apenas palavras simples em inglês, palavras dos temas do seu resumo e o ano atual ou o próximo, como “small software firm innovation grant”. Todos os outros termos ficam de fora: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. As palavras que você mudar ajudam a direcionar as buscas, mas a rotina continua usando o próprio código, e elas nunca alteram o que uma busca pode enviar.

As buscas usam o serviço de pesquisa na web que sua Machine já tem. Cada execução tem um limite de buscas e de uso de IA e para quando chega a esse limite.

Enquanto a rotina de um modelo mantiver as palavras originais, ela usa o próprio código, sem consumir seu plano de IA. (A Limpeza de spam primeiro lista em código as novas mensagens de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando há alguma mensagem. Manter contato só faz perguntas sobre uma ou duas pessoas escolhidas.) Um novo nome não muda isso. Depois que você muda as palavras da rotina, ela passa a funcionar como qualquer outra rotina, seguindo as suas instruções.

A Limpeza de newsletters e a Limpeza de spam continuam gerando a mesma tarefa, com uma opção por e-mail. Uma rotina de Aniversários editada mostra o resultado e, no máximo, um rascunho, em vez de criar uma tarefa por pessoa. **Voltar ao modelo**, em **Editar**, restaura as palavras originais.

## O que uma rotina faz

No horário programado, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e coloca o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma que não funcionou, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam, respondem, publicam nem alteram nada. Abrem páginas encontradas no que leram ou em uma busca, endereços simples de páginas e sites conhecidos, nunca um endereço inventado para transmitir o que leram. Só um modelo pode alterar e-mails, e apenas o que você confirmar na tarefa correspondente.

Quando o trabalho de uma rotina inclui publicar ou enviar uma mensagem, ela faz tudo até essa etapa e mostra o rascunho, como **Publicaria no X:**. Depois de uma execução real, o rascunho aparece em uma tarefa para você aprovar. Um teste apenas o mostra.

O nome da tarefa diz do que se trata e onde será publicada, e **Da sua rotina**, logo abaixo, abre a rotina. O botão indica a etapa, como **Preparar publicação**: ele prepara o conteúdo, mas não publica nada. Você publica a partir do resultado. Se a The Machine não puder publicar por você, o botão abre a página onde você pode fazer isso.

A tarefa começa na área da conta de onde será enviada, como Trabalho para a conta da empresa no X, então você nunca precisa pedir que ela seja movida.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, escolhidas de acordo com o que a rotina faz: apenas as que forem adequadas são lidas por completo. O resultado as lista em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar algo.

Suas rotinas aparecem em **Suas rotinas**, abaixo das sugestões. Resultados longos são recolhidos em uma prévia curta. **Mostrar mais**, ou tocar no resultado, abre o conteúdo completo.

Cada execução sabe qual foi o último resultado e pode dizer o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para as etapas de leitura que se repetem, como quais e-mails ou alterações no GitHub verificar. Nas próximas execuções, essas etapas são lidas primeiro, com código simples, e a IA escolhe o que importa e escreve o resultado, usando menos tokens. Uma receita só lê. Se parar de funcionar, a rotina faz a leitura por conta própria e corrige a receita. Ela aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine ficou desligada ou ocupada, as execuções perdidas não se acumulam: só a mais recente é executada, uma vez. Cada data gera uma única execução, mesmo depois de uma reinicialização.

As rotinas são executadas uma de cada vez e aguardam quando o uso do seu plano de IA está baixo, como todo trabalho em segundo plano. **Rodar agora** inicia a rotina imediatamente, antes das execuções programadas. O resultado aparece no cartão quando estiver pronto. Se uma execução travar ou não puder começar naquele dia, ela aparece como não funcionando, e a próxima execução tenta de novo.

## Mudar ou parar uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** muda o nome e o que ela faz; a frequência e os resultados anteriores permanecem. **Mudar quando** permite definir outra frequência com suas próprias palavras, como "todos os dias úteis às 8h". As duas opções incluem **Salvar** e **Cancelar**. No computador, Esc ou um clique fora da janela também cancela.

Em **Editar**, **Testar** executa uma vez as novas instruções e mostra o resultado ali. A rotina continua como estava até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas, e nada do que deixaram de executar durante a pausa é executado depois. **Parar** encerra a rotina de vez.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e sua observação vale para todas as execuções, como "nunca use emojis", a tarefa mostra **Mudar também a rotina**, na própria tarefa e no chat, abaixo da resposta. Ela mostra quais palavras da rotina serão alteradas. A rotina só muda quando você toca em **Mudar**. **Deixar como está** mantém tudo igual. Uma correção que vale apenas para aquele rascunho não oferece essa opção.

## Avançado: etapas de script

Não é necessário usar scripts: diga com suas próprias palavras o que a rotina deve fazer, e sua Machine cuida do resto.

Para usuários avançados, a rotina também pode executar seus próprios comandos na sua Machine: abra o menu ⋯ e escolha **Avançado: etapas de script**. **Editar** só mostra os comandos quando a rotina já tem algum. **Buscar dados** executa primeiro um comando na pasta dele (na sua pasta pessoal, se o campo estiver vazio), pelo tempo máximo definido em segundos. O que o comando exibe fica disponível para a rotina usar. Se você não der instruções, o que ele exibir será o resultado.

Depois de duas execuções que falharem pelo mesmo motivo, sua Machine verifica se uma habilidade está desativada, se um comando ou uma pasta está faltando ou inacessível, ou se uma página de busca está indisponível. Se estiver, ela avisa você uma vez e aguarda. Abra a rotina para corrigir o problema. As execuções automáticas voltam quando a configuração funcionar novamente. Uma rotina pausada continua pausada.

Indisponibilidades temporárias, limites de uso, tempo limite do navegador e **Nada de novo** não pausam uma rotina. **Testar** não conta entre as duas falhas.

**Verificação** recebe o resultado como entrada depois da execução. Se o comando terminar com erro, a execução mostra **Não funcionou** e a mensagem da verificação. Se um comando de Buscar dados falhar, a rotina mostra a mesma coisa.

Um comando deve estar em uma única linha e é executado sem um shell: não use pipes nem variáveis. As etapas de script são suas e só podem ser configuradas no seu painel. Um teste e **Testar** também executam Buscar dados e avisam você. Mesmo assim, nada é enviado nem salvo. Como uma rotina nunca envia nada, uma etapa de script só deve ler.

## Dos seus jobs do OpenClaw

Se você criou jobs programados no OpenClaw, sua Machine os lê (nunca os altera) e sugere os que podem virar rotinas em **Sugerido**. Cada job é executado uma vez, então você vê um resultado real.

A rotina mantém as correções que você fez no job e deixa de fora o que ele enviou ou publicou. Se o job executou um script ou leu dados coletados por um job de script, a rotina inclui essa etapa em Buscar dados. **Adicionar** transforma o job em uma rotina. **Não, obrigado** impede que a rotina pergunte de novo sobre esse job. Um job que lembrava você de fazer algo aparece em Tarefas como uma sugestão de tarefa recorrente.

Antes de adicionar uma sugestão, **Editar** e **Mudar quando**, no menu ⋯, permitem alterá-la como qualquer rotina. **Rodar de novo** executa a rotina na hora com as instruções atuais para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. A rotina só lê, executa uma vez por toque e substitui o resultado anterior pelo novo.

Pode haver no máximo três sugestões pendentes por vez. Depois de uma semana de boas execuções, a rotina pergunta **Desativar o antigo job do OpenClaw?**. O job só é desativado quando você toca em **Desativar**, e você pode ativá-lo novamente no OpenClaw. **Manter** deixa os dois em execução.

## Com base no que você faz

Sua Machine também percebe tarefas que você faz com frequência e as sugere como rotinas em **Sugerido**, mesmo sem o OpenClaw. Ela procura por:

- o mesmo pedido feito pelo menos três vezes seguidas, como "resuma os chamados de suporte em aberto" toda segunda-feira;
- um e-mail que você envia regularmente, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como mensagens da escola e do clube para sua parceira: um resumo semanal para ela evita que você precise encaminhar cada mensagem;
- o mesmo pedido que você responde regularmente, como uma aprovação mensal para a mesma pessoa.

Cada sugestão explica o que a rotina percebeu, como "Pedido 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e foi executada uma vez para você ver um resultado real. Pode ser um resumo da equipe, uma pauta antes de uma chamada semanal, um resumo de suporte ou desenvolvimento, um acompanhamento dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere algo específico para você e claramente útil: um resumo de notícias baseado apenas nas suas newsletters, nunca um resumo genérico. Se nada for adequado, não haverá sugestões.

Ela verifica no máximo uma vez por dia e apresenta no máximo uma nova sugestão por semana, sem enviar uma notificação. **Não, obrigado** impede que essa sugestão volte a aparecer. Encaminhamentos e respostas permanecem na conta de onde foram enviados, então Trabalho e Pessoal não se misturam. Tudo permanece na sua Machine. Uma tarefa que você fecha regularmente aparece como uma sugestão de tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é um trabalho que sua Machine faz sozinha e mostra para você. Use uma tarefa recorrente para "pagar o aluguel no primeiro dia do mês" e uma rotina para "toda sexta-feira, me diga quais oportunidades ficaram paradas".
