---
title: Rotinas
area: cards
summary: Tarefas que sua Machine faz sozinha, em uma frequência definida, como um resumo das suas negociações em aberto às segundas-feiras. Ela só lê.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 1ae1afb4d1c6e6d0
---
## Crie uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, faça um resumo das minhas negociações em aberto" ou "todas as manhãs dos dias úteis, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Se você não definir um horário, ela será executada às 8h, no relógio da sua Machine. A primeira execução dá um nome curto à rotina.

Ao tocar em **Adicionar**, primeiro é feita uma execução de teste para você ver o resultado antes de manter a rotina. Nada é enviado ou salvo. Depois, **Adicionar** mantém a rotina ativa na frequência definida, **Mudar** permite testar outras palavras ou um novo nome, e **Cancelar** descarta a rotina.

## Peça uma rotina no chat

No chat de uma tarefa, no seu chat com a The Machine ou em [Conversa](talk-live.md), basta pedir: "podemos repetir isso toda semana?", "fique de olho nisso", "faça isso toda primeira segunda-feira até 15 de junho". A rotina começa na hora, sem uma execução de teste, e o chat mostra o nome, a frequência e o próximo horário, com **Abrir** e **Mudar**.

Uma rotina pedida em uma tarefa se baseia nela: a cada execução, lê o resultado daquela tarefa e para quem você já escreveu, para ninguém receber a mesma mensagem duas vezes. A tarefa mostra "Repete toda quarta-feira", mesmo depois de concluída. Toque nela para abrir a rotina.

Quando uma execução tiver mensagens para escrever, até três serão agrupadas em uma tarefa, prontas para você ler e **Enviar**. Nada é enviado automaticamente. Se o resultado não tiver uma mensagem, você recebe uma notificação. Se a execução não encontrar nada novo, ela não faz nada.

Peça informações sobre as rotinas do mesmo jeito: "o que você faz por mim toda semana?", "mude para as 9h", "pause", "execute agora", "pare de repetir". Quando uma resposta disser que algo está agendado, está mesmo: a The Machine confere a resposta com suas rotinas antes de você vê-la.

## Quando algo acontece

Uma rotina também pode ser executada quando chega uma mensagem. Comece com "sempre que", diga o que acontece, coloque uma vírgula e diga o que fazer: "sempre que um cliente relatar um bug, procure relatos existentes no GitHub e prepare um follow-up". Adicione uma condição com "só se": "sempre que chegar uma fatura, só se ela passar de 1.000, adicione-a à minha planilha".

A execução de teste é **Testar com base no histórico**: ela lista quais mensagens dos últimos 14 dias teriam iniciado a rotina, sem executar nada. Em uma caixa de entrada movimentada, verifica as centenas de mensagens mais recentes e informa até quando conseguiu voltar. Se suas mensagens começarem mais tarde, como no caso de uma caixa de e-mail conectada recentemente, ela informa a data inicial. **Testar com base no histórico**, no cartão da rotina, faz a verificação de novo. O cartão mostra **Quando** e o que acontece, em vez de uma frequência.

Depois, **Teste na mais recente** executa a rotina de verdade na mensagem mais recente encontrada e mostra o resultado, incluindo o que foi lido e o que ficou de fora. Nada é enviado ou salvo. **Experimente no próximo** usa outra mensagem.

Para executar uma habilidade desse jeito, escolha **Executar quando…** nela em Aprendizado > Habilidades. O cartão da rotina mostra o nome da habilidade.

A rotina verifica e-mails e chats, a menos que suas instruções indiquem um serviço ("no Slack", "por e-mail") ou reuniões ("um convite de reunião"). Indique um endereço ou domínio ("qualquer pessoa em acme.com") para verificar apenas essas mensagens. Indique uma empresa, Trabalho ou Pessoal para limitar a rotina a essa área.

Ela só verifica mensagens que chegam depois que você adiciona ou retoma a rotina. Nunca é executada com base no histórico importado, no que chega quando uma conta recém-conectada sincroniza pela primeira vez, nas suas próprias mensagens ou em conteúdo criado pela The Machine, como um rascunho de rotina.

Cada execução fica na área das mensagens que a iniciaram: lê somente as mensagens dessa área e usa apenas o que a The Machine aprendeu nela. Os rascunhos ficam para você em uma tarefa, como acontece com qualquer rotina.

As verificações simples vêm primeiro: o tipo de mensagem, quem enviou e a área. Só quando suas instruções exigem uma avaliação, como "relata um bug", um modelo pequeno de IA lê as mensagens novas, em lotes e com um limite diário, para manter o custo baixo.

Mensagens em uma conversa iniciam uma única execução, e uma conversa que já iniciou uma execução não inicia outra por 12 horas. Uma mensagem direta do Slack conta como uma conversa; em um canal, cada linha de conversa conta separadamente. Uma nova resposta de um cliente em uma conversa do Intercom conta como uma nova mensagem, e o modelo pequeno lê essa resposta.

Se uma execução ainda estiver em andamento, as novas mensagens da conversa serão incluídas nela. Quando chegam mensagens de várias conversas ao mesmo tempo, cada uma tem sua própria execução, uma após a outra.

O cartão informa quantas execuções a rotina inicia por dia: até 50, a menos que você escolha outro número. Em **Mudar quando**, a opção Execuções por dia permite escolher 20, 50, 100 ou Sem limite. Quando as execuções do dia acabam, o cartão mostra Pausada por hoje e contabiliza as mensagens que ficaram de fora. Aumentar o limite faz a rotina voltar a funcionar na hora.

Com Sem limite, ainda valem o limite diário de mensagens verificadas pelo modelo pequeno, o limite de uso do seu plano de IA e o limite diário de uso de cada rotina. Quando o limite de uma rotina acaba, ela fica pausada até o dia seguinte.

**Mudar quando** alterna entre uma frequência e instruções como "sempre que...". **Pausar** interrompe as verificações. Depois de **Retomar**, a rotina começa a partir das próximas mensagens recebidas.

## Modelos

Em **Modelos**, no fim de Rotinas, toque em **Adicionar** para ativar uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30. Limpeza de spam é executada a cada hora, Achados de usados a cada 3 horas, Ligar os pontos, O que mudou? e Descobertas uma vez por semana, e Assinaturas e testes uma vez por mês. O cartão mostra as instruções da rotina, como em qualquer outra, e **Editar** permite alterá-las ou mudar o nome.

Quando o GitHub ou o Stripe estão conectados, a lista começa com um exemplo de rotina acionada por algo que acontece:

- “Sempre que uma verificação falhar em main no GitHub, me diga o que deu errado e por quê”
- “Sempre que um pagamento do Stripe falhar, escreva um e-mail amigável para o cliente”

**Adicionar** primeiro mostra o teste com base no histórico. Toque em **Adicionar** nessa tela para manter a rotina. O resultado aparece no cartão e em uma notificação; um rascunho fica para você em uma tarefa. O exemplo desaparece quando uma rotina sua é executada nesse serviço.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), uma linha acima das tarefas informa quantas chegaram e o que a rotina faria, com **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida do mesmo jeito quando 5 ou mais e-mails foram movidos manualmente para o spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. **Não, obrigado** significa que ela não será oferecida de novo. Um modelo que você já teve nunca é oferecido novamente.

**Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do último dia. Cada uma tem as opções **Manter** e **Cancelar inscrição**. O cancelamento usa o link de um clique da lista ou envia uma mensagem de cancelamento do seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela sua inscrição na página da lista, usando o próprio navegador. Se for preciso fazer login, passar por um captcha ou escolher opções, a tarefa explica o motivo e mostra **Abrir página de cancelamento**.

Se você só não quiser tarefas de uma lista, mas quiser continuar recebendo os e-mails dela, diga "Esta lista não precisa gerar tarefas" no chat de uma das mensagens.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails recebidos por um endereço de grupo, como um Google Group, aparecem sob o nome de quem os escreveu e nunca cancelam sua inscrição no grupo. Se o remetente não tiver uma opção própria de cancelamento, a tarefa mostra **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Cada um tem as opções **Spam** e **Não é spam**. O Outlook move o spam para a pasta de lixo eletrônico, e o Gmail marca como spam. A rotina verifica a cada hora, então o spam costuma aparecer antes que você chegue até ele. Novas mensagens de spam são adicionadas à mesma tarefa enquanto ela estiver aberta.

Uma conta do Gmail conectada com acesso somente para leitura, como em uma Machine hospedada, não pode mover e-mails para o spam. Nesse caso, **Spam** mostra um link para marcar a mensagem no Gmail, e a The Machine se lembra do remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Um remetente é desconhecido quando você nunca escreveu para ele. Um assunto com “Re:” só conta como conversa em uma linha de conversa na qual você escreveu. E-mails recebidos por um endereço de grupo, como um Google Group, são associados a quem os escreveu, nunca ao grupo.

Um remetente que você marcou como **Não é spam** não volta a ser consultado nessa caixa de e-mail. Se um remetente que você marcou como spam, na tarefa ou na sua caixa de e-mail, voltar a enviar mensagens para essa caixa, elas aparecem na próxima tarefa como **Já marcado como spam**, com **Spam** selecionado. Basta tocar uma vez para confirmar.

**Spam** move apenas aquele e-mail, nunca o restante da conversa. E-mails recebidos por um grupo ou lista de distribuição são analisados do zero a cada vez. O que você mesmo moveu para o spam também ajuda a rotina a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou dizer que sim em [Conversa](talk-live.md). Toque em um remetente para ler o e-mail primeiro: ele continua como não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da internet não carregam, para o remetente não saber que você abriu o e-mail.

Os remetentes sobre os quais você já decidiu não serão consultados de novo. Se em um dia não houver newsletters ou spam, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Depois que você decidir sobre todos os remetentes, a tarefa mostra que está concluída e inclui **Marcar como concluído**.

**Resumo diário** escolhe, uma vez por dia, os poucos trechos de newsletters que valem seu tempo e reúne tudo em uma tarefa. Cada trecho explica em uma linha por que é relevante para você. Toque nele para ler o e-mail ou use **Abrir no seu e-mail**. A rotina considera apenas newsletters: nunca e-mails de pessoas, recibos ou remetentes dos quais você cancelou a inscrição, nem mensagens que você já leu. Se nada se destacar, nenhuma tarefa será criada.

Ela aprende o que é importante para você com o que você abre, marca com estrela ou arquiva sem ler, além das opções **Mais assim** e **Menos assim** em cada sugestão. Os temas que a rotina seleciona aparecem no cartão dela, em **Mais de** e **Menos de**. Remova um tema com × ou adicione o seu. Os temas com contorno tracejado foram aprendidos pela rotina. Um novo resumo substitui o que estiver aberto e nunca gera uma notificação.

Ela lê apenas o remetente, o assunto e o início de cada newsletter nova e faz uma pergunta curta à sua IA sobre elas, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Depois que você altera as instruções, a rotina passa a funcionar com elas, como qualquer outra rotina.

**Aniversários** cria uma tarefa para cada contato próximo que faz aniversário hoje: pessoas para quem você mesmo escreve, como amigos, familiares e contatos frequentes. Cada pessoa vem com uma mensagem curta de aniversário, escrita no idioma dela e preparada no lugar em que vocês costumam conversar, como o chat do WhatsApp ou a conversa por e-mail. A mensagem só é enviada quando você a envia. Se ninguém fizer aniversário naquele dia, nenhuma tarefa é criada.

Os aniversários vêm dos seus calendários (eventos de aniversário e calendário de Aniversários do Google, lidos todas as manhãs mesmo quando não estão sincronizados, e calendário de Aniversários do Outlook), dos seus contatos do Google em uma Machine hospedada por você e de um campo de data chamado Birthday para uma pessoa no Graph. Se nenhum deles tiver um aniversário, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar uma.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferece a leitura da página de aniversários do Facebook. Toque em **Importar** e a The Machine abre a página no próprio navegador, rola até carregar todos os meses e lê o nome e o aniversário de cada amigo. Ela mostra quantos aniversários encontrou e quem corresponde a pessoas no seu Graph, com base no nome e sobrenome. Se mais de uma pessoa tiver o mesmo nome, ela será ignorada e incluída na lista.

Só **Salvar** importa os dados, na página de cada pessoa: o aniversário e a foto de perfil do Facebook, se a pessoa ainda não tiver uma foto. Um aniversário ou uma foto que você definir nessa página permanece, e uma foto que a pessoa já tiver nunca é substituída. Nada é escrito no Facebook.

A rotina nunca importa os dados de novo sozinha. Para isso, toque em **Importar de novo** na tarefa. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e faça login. Depois que você entrar, a rotina lê a página automaticamente. A The Machine nunca faz login por você.

Os amigos que não estão no seu Graph são contabilizados, e alguns nomes são exibidos. **Adicionar … como contatos pessoais** adiciona todos de uma vez, também depois de tocar em Salvar: cada pessoa fica com o nome e o aniversário, sem compartilhar os dados com um Fleet de Trabalho. Uma pessoa com nome que já exista no seu Graph, ou que você tenha excluído permanentemente, é ignorada. Os lembretes de aniversário continuam sendo enviados apenas para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de tocar em **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: o custo de cada uma, a próxima data de cobrança e um aviso quando um teste termina ou o preço aumenta. A rotina lista apenas as assinaturas que consegue identificar com segurança. Se não encontrar nenhuma, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Uma assinatura mantida não será consultada de novo, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento, que só é enviado quando você o envia. Entre as execuções mensais, a rotina verifica as assinaturas diariamente e cria uma tarefa quando um teste ou uma renovação será cobrado nos próximos 7 dias.

Para concluir a ação no site, como mudar para um plano gratuito, peça isso no chat da tarefa. O pedido serve como sua autorização: a The Machine faz a ação no próprio navegador, e qualquer coisa além do que você pediu espera sua confirmação (consulte [Fazer](do-it.md)).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, só quando há um motivo de verdade. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você mesmo conversa, nos dois sentidos, há meses. Ou toque em **Outra pessoa** para procurar alguém pelo nome ou endereço no seu Graph. Pressione Enter para adicionar o primeiro resultado e Esc para fechar. Contatos de trabalho e colegas não aparecem. Remova alguém com ×.

Você só recebe um lembrete quando faz muito mais tempo do que o normal que vocês não conversam e há algo específico a dizer: uma novidade que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda não cumprida ou uma mensagem que você nunca respondeu.

Se uma novidade tiver uma data futura, como uma mudança no próximo mês, a rotina verifica de novo logo depois dessa data, com as mensagens mais recentes da pessoa. Uma única tarefa traz o motivo e uma mensagem curta, escrita no idioma da pessoa e preparada no lugar em que vocês costumam conversar. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana, um por pessoa por mês, e não envia lembretes para alguém com quem você conversou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais antes de lembrar você daquela pessoa. O tempo de espera aumenta a cada vez.

A rotina nunca envia notificações e fica sempre na área Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca se baseia em assuntos de trabalho (o que chegou às suas contas de Trabalho ou uma promessa ou informação sobre trabalho) e prepara a mensagem fora de uma conversa de trabalho, quando houver uma.

**Achados de usados** acompanha buscas em sites de produtos usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca no site com os filtros que quiser, copie o endereço dos resultados e cole depois de tocar em **Adicionar**. Se quiser, escreva outros filtros com suas palavras, como “menos de 300, até 30 km, sem ‘para peças’”. Cada busca é uma rotina separada, então adicione uma nova para fazer outra busca.

A cada 3 horas, a rotina abre a busca no navegador da própria The Machine e procura anúncios que ainda não viu. Primeiro, verifica o preço, a distância e as palavras que você excluiu, usando código simples.

Cada anúncio novo que passar por essa etapa é aberto. Sua IA avalia o estado do produto com base na foto e na descrição, e o vendedor com base nas avaliações, na nota e no tempo de existência da conta. Os bons anúncios aparecem em uma única tarefa, cada um com foto, título, preço e uma avaliação de uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos anúncios são adicionados no início, o contador aumenta e você recebe outra notificação, porque boas ofertas desaparecem rápido. Marque a tarefa como concluída para que o próximo anúncio encontrado inicie uma nova tarefa. Se uma execução não encontrar nada interessante, nada muda.

A rotina é cuidadosa e econômica: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação faz uma pergunta curta à sua IA e inclui uma foto. Na primeira execução, verifica os anúncios mais recentes e marca o restante como visto. Assim, as próximas execuções trazem apenas novidades.

Se o site pedir que você entre, mostrar uma verificação de robô ou impedir a leitura, a tarefa avisa e mostra **Abrir** para você ver a página no navegador da The Machine. Faça login ou passe pela verificação por conta própria. A próxima execução tentará ler a página de novo. A The Machine nunca faz login nem resolve verificações por você, e nunca entra em contato com vendedores, faz lances ou compras.

**Alterar busca**, no cartão da rotina, permite inserir um novo endereço ou mudar os filtros. **Mudar quando** permite definir outra frequência, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas online que chegam ao seu e-mail e identifica o que você compra repetidamente, como café, ração ou vitaminas. Quando for provável que esteja na hora de comprar de novo, cria uma tarefa com o produto, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [a finalização da compra na loja](shop.md) com o mesmo produto e quantidade, quando a The Machine consegue confirmar que encontrou o produto certo. Caso contrário, abre a página do produto. Confira o pedido e pague no site da loja. A The Machine nunca compra nada por você.

A rotina precisa de pelo menos três pedidos do mesmo produto em intervalos regulares. Por isso, uma compra única ou um intervalo fora do comum não cria uma tarefa. No momento, ela lê e-mails de lojas que usam Shopify. Sua IA lê apenas e-mails novos de pedidos dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações, e comprar o produto de novo fecha a tarefa aberta.

**Ligar os pontos** lê suas conversas recentes lado a lado uma vez por semana e procura situações de trabalho que só aparecem quando conversas separadas são analisadas em conjunto. Por exemplo, três clientes relatam o mesmo bug e outra conversa tem a solução, ou uma data de família coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana. Cada uma cita as mensagens que relacionou e inclui um rascunho ou plano pronto. Trabalho e Pessoal nunca são combinados. Uma relação pouco clara, uma data que já passou ou um assunto que uma tarefa já aborda não cria uma tarefa. Conversas que já foram relacionadas não serão combinadas de novo. Se não houver nada claro em uma semana, a rotina mostra **Nada de novo**.

A rotina lê cada conversa uma vez e volta a lê-la apenas quando chega uma nova mensagem, então uma semana custa apenas algumas perguntas curtas à sua IA. **Rodar agora** faz a verificação na hora. **Testar**, em **Editar**, mostra o que a rotina criaria, sem criar tarefas.

**O que mudou?** compara mensagens novas com mensagens antigas uma vez por semana, no e-mail e nos chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e outros), inclusive entre esses serviços: uma mensagem do WhatsApp pode mudar o sentido de algo dito por e-mail meses atrás. Trabalho e Pessoal nunca são comparados. A rotina ainda não está disponível para todo mundo: ela aparece em Modelos apenas nas Machines em que foi ativada.

Um recurso que você lançou pode eliminar a objeção de um comprador, uma recomendação pode atender a uma nova necessidade ou uma decisão que você explicou pode se basear em uma suposição que já não vale.

A tarefa explica com clareza o que mudou e em relação a quê, como em “Agora a Acme diz que a exportação está no ar; no e-mail de março, dizia que faltava” ou “sua mensagem de março no WhatsApp”, e inclui as duas mensagens e um rascunho ou uma comparação.

Nada é enviado automaticamente. Check-ins, aniversários, newsletters e notícias sem mudanças não criam tarefas. **Não precisa** descarta aquela conversa anterior, mesmo que chegue outra atualização. A rotina verifica uma amostra e cria no máximo quatro tarefas por semana, então pode deixar passar uma correspondência. **Parar** encerra as verificações.

**Descobertas** pesquisa na web uma vez por semana o que poderia mudar a forma como você trabalha: um subsídio ou prazo relacionado ao seu trabalho, uma regra que afeta um projeto, uma ferramenta melhor para resolver um problema em suas tarefas. A rotina considera seus projetos, tarefas que ficaram abertas por dias, o que aprendeu sobre você e seus interesses no resumo. É comum não encontrar nada. Nesse caso, nenhuma tarefa é criada.

Trabalho e Pessoal são analisados separadamente. Cada descoberta aparece como uma tarefa discreta na área correspondente, com uma explicação curta e links para as fontes. A rotina nunca pesquisa a mesma coisa duas vezes na mesma semana nem mostra a mesma página duas vezes. **Não precisa**, junto com um motivo, ajuda a orientar a rotina. Duas descobertas sobre o mesmo tema fazem com que ela pare de procurá-lo. **Fazer** em uma descoberta apenas lê e prepara rascunhos. Para se inscrever ou enviar algo, a rotina precisa da sua autorização.

As buscas enviam apenas palavras simples em inglês, palavras dos temas do seu resumo e o ano atual ou o próximo, como “small software firm innovation grant”. Todo o resto fica de fora: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. As palavras que você mudar orientam o que a rotina procura, mas ela continua usando o próprio código e essas palavras nunca alteram o que uma busca pode enviar.

As buscas usam a pesquisa na web que sua Machine já tem. Cada execução tem um limite de buscas e de uso de IA e para quando chega a esse limite.

Enquanto uma rotina de modelo mantiver as instruções do modelo, ela usa o próprio código e não consome seu plano de IA. A Limpeza de spam, por exemplo, primeiro lista em código as novas mensagens de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra alguma. Manter contato só faz perguntas sobre uma ou duas pessoas selecionadas. Quando você muda as instruções, a rotina passa a funcionar com elas, como qualquer outra rotina.

A Limpeza de newsletters e a Limpeza de spam continuam criando a mesma tarefa, com uma opção para cada e-mail. Se você editar Aniversários, a rotina mostra o resultado e no máximo um rascunho, em vez de criar uma tarefa para cada pessoa. **Voltar ao modelo**, em **Editar**, restaura as instruções originais.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e coloca o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma execução que não funcionou, nunca como concluída.

As rotinas apenas leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam mensagens, respondem, publicam nem mudam nada. Abrem páginas que encontraram no conteúdo lido ou em uma busca, endereços de páginas simples e sites conhecidos, mas nunca um endereço inventado para transportar o que leram. Apenas um modelo altera e-mails, e somente o que você confirmar na tarefa correspondente.

Quando a tarefa de uma rotina termina em uma publicação ou mensagem, ela faz tudo até essa etapa e mostra o rascunho, como em **Publicaria no X:**. Depois de uma execução real, você recebe o resultado em uma tarefa para aprovar. Uma execução de teste apenas o mostra.

O nome da tarefa informa o assunto e onde será feito. **Da sua rotina**, abaixo do nome, abre a rotina. O botão indica a etapa, como **Preparar publicação**: isso prepara a publicação, mas não publica nada. Você publica a partir do resultado. Se a The Machine não puder publicar por você, o botão abre a página em que você pode fazer isso.

A tarefa começa na área da conta de onde será enviada, como Trabalho para a conta da sua empresa no X, então nunca pede para você mudá-la de área.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, escolhidas com base no que a rotina faz: as habilidades compatíveis são lidas por inteiro. O resultado lista essas habilidades em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar nada.

Suas rotinas aparecem em **Suas rotinas**, abaixo de qualquer sugestão. Um resultado longo é recolhido e mostra uma prévia curta. **Mostrar mais** ou tocar nele abre o resultado.

Cada execução conhece o resultado anterior e pode dizer o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para as etapas de leitura que se repetem, como quais e-mails ou mudanças no GitHub verificar. Nas próximas execuções, essas etapas são feitas primeiro com código simples. A IA seleciona apenas o que importa e escreve o resultado, usando menos tokens. Uma receita apenas lê. Se deixar de funcionar, a rotina lê por conta própria e corrige a receita. Ela aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, as execuções perdidas não se acumulam: apenas a mais recente é executada, uma vez. Cada data tem uma única execução, inclusive depois de uma reinicialização.

A rotina começa a ser executada até cerca de um minuto depois do horário definido. Se duas rotinas estiverem marcadas para o mesmo horário, uma é executada depois da outra. Todas esperam quando há pouco uso disponível no seu plano de IA, como acontece com qualquer tarefa em segundo plano.

Em um computador pequeno com OpenClaw, uma rotina pode esperar até meia hora que uma verificação das suas mensagens termine.

**Rodar agora** executa a rotina na hora, antes das execuções agendadas. Quando o resultado estiver pronto, ele aparecerá no cartão. Se uma execução travar ou não puder começar naquele dia, ela será marcada como não funcionou, e a próxima execução tentará de novo.

Se uma execução for interrompida por uma reinicialização, perda de conexão ou serviço de IA ocupado, sua Machine tenta executá-la de novo no mesmo dia: após 1, 10, 30 e 120 minutos e, quando houver espaço, assim que o limite do seu plano de IA permitir. O cartão informa quando. Ainda é a única execução daquela data, então você nunca recebe dois resultados. Não quer esperar? Toque em **Rodar agora**.

Se a execução continuar sem funcionar ou o dia terminar, o cartão informa o motivo. **Rodar agora** executa a rotina mais uma vez. Em uma rotina acionada por algo que acontece, use **Rodar de novo**.

## Mude ou pare uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** permite mudar o nome e o que ela faz. A frequência e os resultados anteriores permanecem. **Mudar quando** permite definir uma nova frequência com suas próprias palavras, como “todos os dias úteis às 8h”. As duas opções têm **Salvar** e **Cancelar**. Em um computador, Esc ou um clique fora da janela também cancela.

Em **Editar**, **Testar** executa uma vez as novas instruções e mostra o resultado ali. A rotina continua igual até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas, e nada do que deixou de ser executado durante a pausa será executado depois. **Parar** encerra a rotina de vez.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma rotina para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, se a observação valer para todas as execuções, como “nunca use emoji”, a tarefa oferece **Mudar também a rotina**, tanto na tarefa quanto no chat, abaixo da resposta. A opção mostra o que será alterado nas instruções da rotina. Ela só muda quando você toca em **Mudar**. **Deixar como está** mantém tudo igual. Se a correção servir apenas para aquele rascunho, a opção não aparece.

## Avançado: etapas de script

Não é necessário escrever scripts: diga com suas próprias palavras o que a rotina deve fazer, e sua Machine cuida do resto.

Para usuários avançados, uma rotina também pode executar seus próprios comandos na sua Machine. No menu ⋯, escolha **Avançado: etapas de script**. **Editar** só aparece quando a rotina já tem etapas. **Buscar dados** executa primeiro um comando na pasta definida (ou na sua pasta pessoal, se o campo estiver vazio), pelo tempo máximo definido em segundos. O resultado do comando é enviado à rotina para ser usado. Se não houver instruções, o resultado do comando será o resultado da rotina.

Depois de duas execuções que falharem do mesmo jeito, sua Machine verifica se uma habilidade está desativada, se um comando ou pasta está ausente ou inacessível, ou se uma página de busca não existe. Se for esse o caso, ela avisa uma vez e espera. Abra a rotina para corrigir o problema. As execuções automáticas voltam quando a configuração estiver funcionando de novo. Uma rotina que você pausou continua pausada.

Interrupções temporárias, limites de uso, tempo esgotado no navegador e **Nada de novo** não pausam uma rotina. **Testar** não conta para o limite de duas falhas.

**Verificação** usa o resultado como entrada depois da execução. Se terminar com um erro, a execução mostra **Não funcionou** e o que a verificação informou. Um comando de Buscar dados que falhar mostra a mesma coisa.

Cada comando ocupa uma linha e é executado sem um shell: não use pipes nem variáveis. As etapas de script são suas e só podem ser configuradas no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e informam isso, mas ainda não enviam nem salvam nada. Uma rotina nunca envia mensagens, então uma etapa de script só deve ler.

## Das suas tarefas do OpenClaw

Se você já criou tarefas agendadas no OpenClaw, sua Machine as lê (nunca as altera) e oferece as que servem como rotinas, em **Sugerido**. Cada uma foi executada uma vez, então você vê um resultado real.

A rotina mantém as correções feitas por você na tarefa e exclui o que ela enviou ou publicou. Se uma tarefa executava um script ou lia dados coletados por uma tarefa de script, esses dados são mantidos como Buscar dados. **Adicionar** transforma a tarefa em uma rotina. **Não, obrigado** faz com que a sugestão daquela tarefa não apareça de novo. Uma tarefa que lembrava você de fazer algo aparece em Tarefas como uma sugestão de tarefa recorrente.

Antes de adicionar uma sugestão, **Editar** e **Mudar quando**, no menu ⋯, permitem alterá-la como qualquer outra rotina. **Rodar de novo** executa a rotina na hora com as instruções atuais para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela apenas lê, é executada uma vez por toque e o novo resultado substitui o anterior.

Se o chat de uma tarefa criou uma tarefa do OpenClaw para você, ela também aparece em **Sugerido**, com um link para a tarefa. Nesse caso, **Adicionar** desativa a tarefa antiga do OpenClaw no mesmo toque para que nada seja executado duas vezes.

Até três outras sugestões podem ficar disponíveis ao mesmo tempo. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só é desativada se você tocar em **Desativar**. Você pode ativá-la de novo no OpenClaw. **Manter** deixa as duas rotinas funcionando.

## Com base no que você faz

Sua Machine também identifica tarefas que você costuma fazer e oferece transformá-las em rotinas, mesmo sem OpenClaw. Ela procura:

- o mesmo pedido três vezes seguidas ou mais, como “faça um resumo dos chamados de suporte em aberto” toda segunda-feira;
- um e-mail que você envia regularmente, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como e-mails da escola e de atividades dos filhos enviados à sua pessoa parceira. Um resumo semanal para ela evita que você precise encaminhar tudo;
- o mesmo pedido ao qual você responde regularmente, como uma aprovação mensal para a mesma pessoa.

Cada sugestão explica o que a rotina identificou, como “Pedido 4 vezes seguidas” ou “Encaminhou 6 e-mails para Sam em 3 semanas”, e já foi executada uma vez para você ver um resultado real. Pense em um resumo da equipe, um briefing antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, uma atualização dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere algo específico para você e claramente útil: um resumo de notícias considera apenas as suas newsletters, nunca um resumo genérico. Se nada se encaixar, nenhuma sugestão será criada.

A rotina verifica isso no máximo uma vez por dia e traz no máximo uma nova sugestão por semana, sem notificação. **Não, obrigado** faz com que aquela sugestão não apareça de novo. Encaminhamentos e respostas ficam na conta de onde foram enviados, para que Trabalho e Pessoal não se misturem. Tudo fica na sua Machine. Uma tarefa que você conclui regularmente aparece como sugestão de tarefa recorrente.

## Rotinas e tarefas recorrentes

A escolha depende de quem faz o trabalho a cada vez. Se for você, uma [tarefa recorrente](recurring.md) aparece de novo. Se for sua Machine, é uma rotina, inclusive quando você ainda precisa aprovar o que ela preparou. Quando você pede isso em um chat, a The Machine escolhe a opção certa. Use uma tarefa recorrente para “pagar o aluguel no primeiro dia do mês” e uma rotina para “toda sexta-feira, me diga quais negociações pararam de avançar”.
