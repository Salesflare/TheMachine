---
title: Rotinas
area: cards
summary: Tarefas que sua Machine faz sozinha, em uma frequência definida, como um resumo das suas negociações em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 3c49c6f11a61f16a
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga, em uma linha, o que ela deve fazer e quando: "toda segunda-feira às 9h, resuma minhas negociações em aberto" ou "todas as manhãs dos dias úteis, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Se você não definir um horário, ela será executada às 8h. O horário é o do relógio da sua Machine. Na primeira execução, ela recebe um nome curto.

Ao tocar em **Adicionar**, a rotina é testada primeiro, para você ver o resultado antes de mantê-la. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina na frequência definida, **Mudar** testa outras palavras ou um novo nome e **Cancelar** a descarta.

## Pedir uma rotina no chat

No chat de uma tarefa, no seu chat com The Machine ou em [Falar](talk-live.md), é só pedir: "podemos repetir isso toda semana?", "fique de olho nisso", "faça isso toda primeira segunda-feira até 15 de junho". Ela começa na hora, sem teste, e o chat mostra o nome, a frequência e o próximo horário, com **Abrir** e **Mudar**.

Uma rotina que você pede em uma tarefa se baseia nela: cada execução lê o resultado dessa tarefa e para quem você já escreveu, para que ninguém receba a mesma mensagem duas vezes. A tarefa mostra "Repete toda quarta-feira", mesmo depois de concluída. Toque nela para abrir a rotina.

Quando uma execução tiver mensagens para escrever, até três delas aparecem em uma única tarefa, prontas para você ler e **Enviar**. Nada é enviado automaticamente. Um resultado sem mensagem chega como notificação, e uma execução que não encontra nada novo fica em silêncio.

Pergunte sobre elas do mesmo jeito: "o que você faz por mim toda semana?", "mude para as 9h", "pause", "execute agora", "pare de repetir". Quando uma resposta diz que algo está agendado, está mesmo: The Machine confere a resposta com suas rotinas antes de você vê-la.

## Quando algo acontece

Uma rotina também pode ser executada quando chega uma mensagem. Comece com "sempre que", depois diga o que acontece, uma vírgula e o que fazer: "sempre que um cliente relatar um bug, procure relatos existentes no GitHub e prepare um follow-up". Adicione uma condição com "somente se": "sempre que chegar uma fatura, somente se ela passar de 1.000, adicione-a à minha planilha".

O teste é um **Testar com base no histórico**: ele lista quais mensagens dos últimos 14 dias teriam iniciado a rotina, sem executar nada. Em uma caixa de entrada movimentada, ele verifica as últimas centenas de mensagens e informa até que data conseguiu voltar. Se suas mensagens começarem mais tarde, como em uma caixa de e-mail conectada recentemente, ele informa a partir de quando. **Testar com base no histórico** no cartão da rotina faz o teste de novo. O cartão mostra **Quando** e o que acontece, no lugar de uma frequência.

Depois, **Teste na mais recente** executa a rotina de verdade para a mensagem mais recente encontrada e mostra o resultado, incluindo o que foi lido e o que ficou de fora. Nada é enviado nem salvo. **Experimente no próximo** usa outra mensagem.

Para executar uma habilidade desse jeito, escolha **Executar quando…** nela em Aprendizado > Habilidades. O cartão da rotina mostra o nome da habilidade.

A rotina verifica e-mails e chats, a menos que suas palavras indiquem um serviço ("no Slack", "por e-mail") ou reuniões ("um convite para reunião"). Indique um endereço ou domínio ("qualquer pessoa de acme.com") para monitorar apenas essas mensagens. Indique uma empresa, Trabalho ou Pessoal para manter a rotina nessa área.

Ela só verifica mensagens que chegam depois que você adiciona ou retoma a rotina. Nunca é executada com base no histórico importado, no que chega primeiro de uma conta recém-conectada, nas suas próprias mensagens nem em conteúdo criado por The Machine, como o rascunho de uma rotina.

Cada execução permanece na área das mensagens que a iniciaram: ela lê apenas as mensagens dessa área e usa apenas o que The Machine aprendeu nela. Os rascunhos ficam à sua espera em uma tarefa, como acontece com qualquer rotina.

Primeiro vêm as verificações simples: o tipo de mensagem, quem a enviou e a área. Só quando suas palavras exigem avaliação, como "relata um bug", um modelo pequeno de IA lê as mensagens novas, em lotes e com um limite diário, para manter o custo baixo.

Mensagens de uma mesma conversa iniciam uma única execução, e uma conversa que já iniciou uma execução não inicia outra por 12 horas. Uma mensagem direta do Slack conta como uma conversa; um canal é dividido por tópicos. Uma nova resposta de um cliente em uma conversa do Intercom conta como uma nova mensagem, e o modelo pequeno lê essa resposta. Se uma execução ainda estiver aguardando, as novas mensagens são incluídas nela.

O cartão informa quantas execuções a rotina pode iniciar por dia: até 50, a menos que você escolha outro número. Em **Mudar quando**, você pode definir Execuções por dia: 20, 50, 100 ou Sem limite. Quando o limite diário de execuções acaba, o cartão mostra Pausada por hoje e conta as mensagens que ficaram de fora. Aumentar o limite retoma a rotina na hora.

Mesmo com Sem limite, continuam valendo o limite diário de mensagens verificadas pelo modelo pequeno e o orçamento de uso, assim como o orçamento diário de uso de cada rotina. Quando esse orçamento acaba, a rotina é pausada até amanhã.

**Mudar quando** alterna entre uma frequência e as palavras "sempre que...". **Pausar** interrompe as verificações. Depois de **Retomar**, a rotina começa com as próximas mensagens recebidas.

## Modelos

Em **Modelos**, na parte de baixo de Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30 (Limpeza de spam a cada hora, Achados de usados a cada 3 horas, Ligar os pontos, O que mudou? e Descobertas uma vez por semana, Assinaturas e testes uma vez por mês). O cartão mostra as palavras da rotina, como em qualquer outra, e **Editar** permite mudar o texto ou o nome.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), aparece uma linha acima das tarefas com a quantidade recebida e o que a rotina faria, junto de **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida do mesmo jeito quando 5 ou mais e-mails foram movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. **Não, obrigado** significa que ela não será oferecida de novo. Isso também vale para um modelo que você já tinha.

**Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do último dia. Cada uma tem as opções **Manter** ou **Cancelar inscrição**. A opção de cancelar usa o link de cancelamento da lista ou envia um e-mail de cancelamento do seu endereço, quando o envio está ativado. Caso contrário, The Machine cancela a inscrição na página da lista, no próprio navegador. Você cuida de qualquer login, captcha ou escolha nessa página. A linha explica o motivo e mostra **Abrir página de cancelamento**.

Se quiser apenas não criar tarefas para uma lista, mas continuar recebendo os e-mails, diga "Não preciso de tarefas para nada desta lista" no chat de uma das mensagens dela.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails recebidos por um endereço de grupo, como um Google Group, são listados com o nome de quem os escreveu, e o cancelamento nunca remove você do grupo. Se o remetente não tiver uma opção própria de cancelamento, a linha mostra **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Cada um tem as opções **Spam** ou **Não é spam**. O Outlook move o spam para Lixo Eletrônico, e o Gmail o marca como spam. A rotina verifica a cada hora, então o spam geralmente já está lá antes de você ver. Novas mensagens de spam são adicionadas à mesma tarefa enquanto ela estiver aberta.

Uma conta do Gmail conectada somente para leitura, como em uma Machine hospedada, não pode mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcá-lo no Gmail, e The Machine memoriza o remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Um remetente é desconhecido quando você nunca escreveu para ele. Uma mensagem com "Re:" só conta como conversa em uma linha de conversa na qual você escreveu. E-mails recebidos por um endereço de grupo, como um Google Group, são associados a quem os escreveu, nunca ao grupo.

Você não volta a receber perguntas sobre um remetente que marcou como **Não é spam** nessa caixa de entrada. Se um remetente que você marcou como spam, na tarefa ou na caixa de entrada, enviar algo de novo para essa caixa, a mensagem aparece na próxima tarefa como **Já marcado como spam**, com **Spam** já selecionado. Um toque confirma.

**Spam** move apenas aquele e-mail, nunca o restante da conversa. E-mails recebidos por um grupo ou uma lista de discussão são avaliados novamente a cada vez. O que você mesmo moveu para spam também ajuda a rotina a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou dizer sim em [Falar](talk-live.md). Toque em um remetente para ler o e-mail primeiro: ele continua não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da web não carregam, então o remetente não consegue ver que você abriu a mensagem.

Você não volta a receber perguntas sobre remetentes sobre os quais já decidiu. Se passar um dia sem newsletters ou spam, nenhuma tarefa é criada. Essas tarefas nunca enviam notificações.

Depois que você decidir sobre todos os remetentes, a tarefa informa que terminou e mostra **Marcar como concluído**.

**Resumo diário** seleciona, uma vez por dia, os poucos conteúdos de newsletters que valem seu tempo e reúne tudo em uma tarefa. Cada item explica em uma linha por que é relevante para você. Toque nele para ler o e-mail ou use **Abrir no seu e-mail**. A seleção inclui somente newsletters, nunca e-mails de pessoas, recibos, remetentes dos quais você cancelou a inscrição ou mensagens que já leu. Se nada se destacar, nenhuma tarefa é criada.

A rotina aprende do que você gosta com base no que abre, marca com estrela ou arquiva sem ler, e nas opções **Mais assim** e **Menos assim** de cada seleção. Os assuntos selecionados aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um assunto com × ou adicione o seu. Os assuntos tracejados foram aprendidos pela própria rotina. Um novo resumo substitui o que estiver aberto, e nunca envia uma notificação.

A rotina lê apenas o remetente, o assunto e o início de cada nova newsletter. Depois, faz uma pergunta curta à sua IA sobre elas, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Depois que você muda as palavras da rotina, ela passa a funcionar como qualquer outra rotina, com base nelas.

**Aniversários** cria uma tarefa para cada pessoa próxima cujo aniversário é hoje: pessoas para quem você mesmo escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta, preparada no lugar em que você costuma conversar com a pessoa, como o chat dela no WhatsApp ou sua conversa por e-mail, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver aniversários no dia, nenhuma tarefa é criada.

Os aniversários vêm dos seus calendários (eventos de aniversário do Google e o calendário Aniversários, lido todas as manhãs mesmo quando não está sincronizado, e o calendário Aniversários do Outlook), dos seus contatos do Google em uma Machine auto-hospedada e de um campo de data chamado Birthday na página de uma pessoa no Graph. Se nenhum deles tiver um aniversário, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar uma.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferece a opção de ler a página de aniversários do Facebook. Toque em **Importar** e The Machine abre a página no próprio navegador, rola até carregar todos os meses e lê o nome e o aniversário de cada amigo. Ela mostra quantos aniversários encontrou e quais pessoas correspondem a contatos no seu Graph pelo nome e sobrenome. Se mais de uma pessoa tiver o mesmo nome, ela será ignorada e listada.

Somente **Salvar** guarda as informações na página de cada pessoa: o aniversário e a foto do perfil do Facebook, caso a pessoa ainda não tenha uma foto. Um aniversário ou uma foto que você já tenha definido continua como está, e uma foto existente nunca é substituída. Nada é escrito no Facebook.

A rotina não importa os dados de novo sozinha. Para isso, toque em **Importar de novo** na tarefa. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e faça login. Quando entrar, a rotina lê a página sozinha. The Machine nunca entra na sua conta por você.

A rotina conta os amigos que não estão no seu Graph e mostra alguns nomes. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de salvar: cada um com nome e aniversário, sem compartilhar com um Fleet de Trabalho. Um nome que já esteja no seu Graph, ou que tenha pertencido a alguém que você excluiu permanentemente, é ignorado. Os lembretes de aniversário continuam sendo enviados apenas para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: o custo de cada uma, a próxima data de cobrança e um aviso quando um período de teste termina ou o preço aumenta. A lista inclui apenas as assinaturas que a rotina consegue identificar com certeza. Se não encontrar nenhuma, nenhuma tarefa é criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Uma assinatura mantida não será mencionada de novo, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento, que só é enviado quando você envia. Entre as execuções, a rotina verifica diariamente e cria uma tarefa quando um período de teste ou uma renovação será cobrado nos próximos 7 dias.

Para cancelar no site do serviço, por exemplo, mudando para um plano gratuito, peça isso no chat da tarefa. Seu pedido é a autorização: The Machine faz isso no próprio navegador, e qualquer coisa além do que você pediu fica à espera da sua confirmação (consulte [Fazer](do-it.md)).

**Manter contato** lembra você de vez em quando de procurar alguém próximo, mas só quando há um motivo de verdade. No cartão, escolha quem incluir em uma lista curta de pessoas com quem você conversa diretamente, nos dois sentidos, há meses. Ou toque em **Outra pessoa** para buscar qualquer outra pessoa no seu Graph pelo nome ou endereço. Pressione Enter para adicionar o primeiro resultado e Esc para fechar. Contatos de trabalho e colegas não aparecem nessa lista. Remova alguém com ×.

Você só recebe um lembrete quando faz muito mais tempo do que o normal que vocês não conversam e há algo específico para dizer: uma notícia que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda em aberto ou uma mensagem que você nunca respondeu.

Uma notícia com data futura, como uma mudança no mês seguinte, é verificada de novo logo depois dessa data, com as mensagens mais recentes. Ela aparece em uma tarefa com o motivo e uma mensagem curta preparada no lugar em que você costuma conversar com a pessoa, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa é criada.

A rotina envia no máximo dois lembretes por semana e um por pessoa por mês. Ela não envia nenhum para alguém com quem você conversou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais tempo para falar com essa pessoa, e cada vez a espera aumenta.

A rotina nunca envia notificações e permanece na área Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca se baseia em assuntos de trabalho (o que chegou às suas contas de Trabalho, ou uma promessa ou fato sobre trabalho) e, quando possível, prepara a mensagem em uma conversa fora do trabalho.

**Achados de usados** monitora uma busca em um site de produtos usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca com os filtros desejados, copie o endereço dos resultados e cole-o depois de tocar em **Adicionar**. Se quiser, acrescente filtros com suas próprias palavras, como “menos de 300, até 30 km, sem ‘para peças’”. Cada busca é uma rotina separada. Para fazer outra, adicione-a também.

A cada 3 horas, a rotina abre a busca no próprio navegador de The Machine e procura anúncios que ainda não viu. Primeiro, filtros de preço, distância e palavras excluídas são verificados com código simples.

Cada anúncio novo que passar pela primeira verificação é aberto. Sua IA avalia o estado do produto com base na foto e na descrição, e o vendedor com base nas avaliações, na classificação e no tempo de existência da conta. Os anúncios interessantes aparecem em uma única tarefa, cada um com foto, título, preço e uma avaliação em uma linha. Toque em um anúncio para abri-lo no navegador de The Machine.

Enquanto a tarefa estiver aberta, novos anúncios são adicionados no início, a contagem aumenta e você recebe outra notificação, porque boas ofertas acabam rápido. Marque a tarefa como concluída e o próximo anúncio inicia uma nova. Uma execução sem anúncios interessantes não muda nada.

A rotina é cuidadosa e mantém os custos baixos: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação é uma pergunta curta para sua IA, com uma foto. Na primeira execução, ela verifica os anúncios mais recentes e considera os demais como já vistos. Assim, as próximas execuções mostram apenas novidades.

Se o site pedir para você entrar, mostrar uma verificação de robô ou impedir a leitura, a tarefa informa isso e mostra **Abrir** para ver a página no navegador de The Machine. Faça login ou passe pela verificação por conta própria. A próxima execução tentará ler a página de novo. The Machine nunca entra na sua conta nem resolve verificações por você. Ela também nunca entra em contato com vendedores, dá lances ou compra.

**Alterar busca** no cartão da rotina permite inserir outro endereço ou mudar os filtros. **Mudar quando** permite definir outra frequência, como "a cada 6 horas".

**Recompras** lê as confirmações de pedidos de lojas on-line que chegam por e-mail e percebe o que você compra com frequência, como café, ração ou vitaminas. Quando parece que está na hora de comprar de novo, ela cria uma tarefa com o produto, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [o checkout da loja](shop.md) com o mesmo produto e a mesma quantidade, quando The Machine consegue confirmar que encontrou o produto certo. Caso contrário, abre a página do produto. Confira o pedido e pague no site da loja. The Machine nunca compra nada por você.

A rotina precisa identificar pelo menos três pedidos do mesmo produto em intervalos regulares. Por isso, uma compra única ou um intervalo fora do normal não cria uma tarefa. Por enquanto, ela lê lojas que usam o Shopify. Sua IA lê apenas novos e-mails de pedidos dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações, e uma nova compra do produto encerra a tarefa em aberto.

**Ligar os pontos** lê lado a lado suas conversas recentes, uma vez por semana, em busca de situações que só ficam claras quando conversas separadas são consideradas em conjunto. Por exemplo, três clientes relatam o mesmo bug e outra conversa traz a solução, ou um compromisso familiar coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana. Cada uma cita as mensagens relacionadas e inclui um rascunho ou plano pronto. Trabalho e Pessoal nunca são misturados. Uma relação fraca, uma data que já passou ou algo que uma tarefa já contempla não cria uma nova tarefa. Conversas que já foram relacionadas não são analisadas de novo em conjunto. Se não encontrar nada claro na semana, a rotina mostra **Nada de novo**.

A rotina lê cada conversa uma vez e só volta a lê-la quando chega uma nova mensagem. Assim, uma semana usa apenas algumas perguntas curtas da sua IA. **Rodar agora** executa a rotina na hora. **Testar** em **Editar** mostra o que ela criaria, sem criar tarefas.

**O que mudou?** compara novas mensagens com mensagens antigas, uma vez por semana, no seu e-mail e nos seus chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e outros), inclusive entre serviços: uma mensagem no WhatsApp pode mudar o sentido de algo que foi dito por e-mail meses atrás. Trabalho e Pessoal nunca são comparados. A rotina ainda não está disponível para todo mundo: ela só aparece em Modelos nas Machines em que foi ativada.

Um recurso que você lançou pode eliminar a objeção de um comprador, uma recomendação pode atender a uma nova necessidade ou uma decisão que você explicou pode depender de uma suposição que já não vale.

A tarefa explica com clareza o que mudou e em relação a quê, como "agora a Acme diz que a exportação está disponível; no e-mail de março, ela dizia que estava faltando" ou "sua mensagem de março no WhatsApp", com as duas mensagens e um rascunho ou comparação.

Nada é enviado automaticamente. Mensagens de acompanhamento, aniversários, newsletters e notícias sem mudanças não criam tarefas. **Não precisa** descarta a conversa anterior, mesmo que chegue outra atualização. A rotina verifica uma amostra e cria no máximo quatro tarefas por semana, então pode deixar passar algo. **Parar** encerra as verificações.

**Descobertas** pesquisa na web uma vez por semana o que poderia mudar suas decisões: uma bolsa ou um prazo relacionado ao seu trabalho, uma regra que afeta um projeto ou uma ferramenta melhor para um problema mencionado nas suas tarefas. Ela usa seus projetos, tarefas que estão abertas há dias, o que aprendeu sobre você e seus interesses no resumo. É comum não encontrar nada. Nesse caso, nenhuma tarefa é criada.

Trabalho e Pessoal são analisados separadamente. Cada descoberta aparece como uma tarefa discreta nessa área, com uma breve explicação e links para as fontes. A rotina nunca pesquisa o mesmo assunto duas vezes na mesma semana nem mostra a mesma página duas vezes. **Não precisa**, junto com um motivo, orienta a rotina, e duas descobertas sobre o mesmo assunto a fazem parar. **Fazer** em uma descoberta apenas consulta informações e prepara rascunhos. Para se inscrever ou enviar algo, ela espera sua autorização.

As buscas enviam apenas palavras simples em inglês, palavras dos assuntos do seu resumo e o ano atual ou seguinte, como “small software firm innovation grant”. Todas as outras palavras ficam de fora: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. As palavras que você mudar orientam o que a rotina procura, mas ela continua funcionando com o próprio código, e essas palavras nunca mudam o que uma busca pode enviar.

As buscas usam o mecanismo de busca na web que sua Machine já tem. Cada execução tem um limite de buscas e de uso de IA e para quando o atinge.

Enquanto a rotina de um modelo mantiver as palavras do modelo, ela funciona com o próprio código, sem usar seu plano de IA. Por exemplo, a Limpeza de spam primeiro lista em código os novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra algum. Manter contato pergunta apenas sobre uma ou duas pessoas selecionadas. Um novo nome mantém esse funcionamento. Depois que você muda as palavras da rotina, ela passa a funcionar como qualquer outra rotina, com base nelas.

A Limpeza de newsletters e a Limpeza de spam continuam criando uma única tarefa com uma escolha para cada e-mail. Uma rotina de Aniversários editada mostra o resultado e, no máximo, um rascunho, em vez de criar uma tarefa por pessoa. **Voltar ao modelo** em **Editar** restaura as palavras do modelo.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e coloca o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma execução que não funcionou, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam, respondem, publicam nem mudam nada. Abrem páginas encontradas no conteúdo que leram ou em uma busca, endereços de páginas simples e sites conhecidos, nunca um endereço criado para levar o conteúdo que leram. Apenas um modelo pode alterar e-mails, e somente o que você confirmar na tarefa correspondente.

Quando uma rotina termina em uma publicação ou mensagem, ela faz tudo até essa etapa e mostra o rascunho, como **Publicaria no X:**. Depois de uma execução real, o rascunho aparece como uma tarefa para você aprovar. Um teste apenas o mostra.

O nome indica o assunto da rotina e onde o resultado será usado. **Da sua rotina**, logo abaixo, abre a rotina. O botão dá nome à etapa, como **Preparar publicação**: isso deixa a publicação pronta, mas não a publica. Você publica pelo resultado. Se The Machine não puder publicar por você, o botão abre a página em que você pode fazer isso.

A tarefa começa na área da conta pela qual a mensagem será enviada. Por exemplo, ela fica em Trabalho quando é para a conta do X da sua empresa, então você nunca precisa pedir para movê-la.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, selecionadas de acordo com o que a rotina faz. Só as habilidades relevantes são lidas por inteiro. O resultado lista essas habilidades em **Usou:**. Uma habilidade nunca faz uma rotina enviar ou alterar nada.

Suas rotinas aparecem em **Suas rotinas**, abaixo das sugestões. Resultados longos são recolhidos em uma prévia curta. **Mostrar mais** ou tocar no resultado o abre por inteiro.

Cada execução conhece o resultado anterior e pode dizer o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para as etapas de leitura que se repetem, como quais e-mails ou mudanças no GitHub verificar. Nas execuções seguintes, essas etapas são lidas primeiro, com código simples. Depois, a IA seleciona o que importa e escreve o resultado usando menos tokens. Uma receita só lê. Se parar de funcionar, a execução é feita pela própria rotina, que corrige a receita. Ela aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, as execuções perdidas não se acumulam: apenas a mais recente é executada, uma vez. Cada data tem uma única execução, mesmo depois de uma reinicialização.

As rotinas são executadas uma de cada vez e aguardam quando há pouco uso disponível no seu plano de IA, como qualquer tarefa em segundo plano. **Rodar agora** executa a rotina imediatamente, antes das execuções agendadas. O resultado aparece no cartão quando estiver pronto. Se uma execução travar ou não puder começar naquele dia, ela aparece como não concluída, e a próxima execução tentará de novo.

Se uma execução for interrompida por uma reinicialização, perda de conexão ou indisponibilidade do serviço de IA, sua Machine tenta executá-la de novo no mesmo dia, após 1, 10, 30 e 120 minutos. Também tenta quando o limite do seu plano de IA liberar espaço. O cartão informa o horário. Ainda é a única execução daquela data, então você nunca recebe dois resultados. Não quer esperar? Toque em **Rodar agora**.

Se a rotina continuar sem funcionar ou o dia terminar, o cartão mostra o motivo. **Rodar agora** a executa mais uma vez. Para uma rotina iniciada por um acontecimento, toque em **Rodar de novo**.

## Alterar ou parar uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** altera o nome e o que ela faz. A frequência e os resultados anteriores continuam como estão. **Mudar quando** permite definir uma nova frequência com suas próprias palavras, como "todos os dias úteis às 8h". As duas opções têm **Salvar** e **Cancelar**. No computador, também é possível cancelar com Esc ou clicando fora.

Em **Editar**, **Testar** executa uma vez as novas instruções e mostra o resultado ali. A rotina continua como estava até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas, e as execuções perdidas durante a pausa não são feitas depois. **Parar** encerra a rotina de vez.

É possível ter até 20 rotinas, incluindo as pausadas. Pare uma para adicionar outra.

Se você tocar em **Pedir mudanças** em uma tarefa da rotina ou escrever no chat dela e a observação for para todas as execuções, como "nunca use emoji", a tarefa oferece **Mudar também a rotina**, tanto na própria tarefa quanto no chat, abaixo da resposta. Ela mostra o que será alterado nas instruções da rotina, que só muda quando você toca em **Mudar**. **Deixar como está** mantém a rotina igual. Se você pedir para corrigir apenas aquele rascunho, essa opção não aparece.

## Avançado: etapas de script

Não é preciso usar scripts: diga com suas próprias palavras o que uma rotina deve fazer, e sua Machine cuida do resto.

Para usuários avançados, uma rotina também pode executar comandos próprios na sua Machine. No menu ⋯, escolha **Avançado: etapas de script**. **Editar** mostra as etapas somente quando a rotina já tem alguma. **Buscar dados** executa um comando primeiro, na pasta dele (ou na sua pasta pessoal, se o campo estiver vazio), por no máximo o tempo definido em segundos. O que o comando imprimir é enviado à execução para ser usado. Se você não definir instruções, o que for impresso será o resultado.

Depois de duas execuções falharem do mesmo jeito, sua Machine verifica se uma habilidade está desativada, se falta um comando ou uma pasta, se algo está inacessível ou se uma página de busca está faltando. Se esse for o caso, ela avisa uma vez e aguarda. Abra a rotina para corrigir o problema. As execuções automáticas são retomadas quando tudo estiver funcionando de novo. Uma rotina que você pausou continua pausada.

Indisponibilidades temporárias, limites de uso, tempos limite do navegador e **Nada de novo** não pausam uma rotina. **Testar** não conta para as duas falhas.

**Verificação** recebe o resultado como entrada depois da execução. Se terminar com um erro, a execução mostra **Não funcionou** e o que a verificação informou. Se um comando de Buscar dados falhar, o resultado é o mesmo.

Cada comando ocupa uma linha e é executado sem um shell: não use pipes nem variáveis. Os scripts são seus e só podem ser configurados no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e informam isso. Mesmo assim, não enviam nem salvam nada. Uma rotina nunca envia nada, então uma etapa de script deve apenas ler.

## Das tarefas do OpenClaw

Se você já criou tarefas agendadas no OpenClaw, sua Machine as lê, sem alterá-las, e oferece como rotinas as que se encaixam, em **Sugerido**. Cada uma foi executada uma vez, então você vê um resultado real.

A rotina mantém suas correções à tarefa e ignora o que ela enviou ou publicou. Se a tarefa executou um script ou leu o que um script coletou, isso é incluído como Buscar dados. **Adicionar** transforma a tarefa em uma rotina. **Não, obrigado** impede que a tarefa seja oferecida novamente. Uma tarefa que lembrava você de fazer algo aparece em Tarefas como uma sugestão de tarefa recorrente.

Antes de adicionar uma sugestão, use **Editar** e **Mudar quando** no menu ⋯ para alterá-la como qualquer rotina. **Rodar de novo** a executa agora com as instruções atuais, para você ver resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. A rotina só lê e é executada uma vez por toque. O resultado novo substitui o anterior.

Se o chat de uma tarefa criou uma tarefa desse tipo para você, ela também aparece em **Sugerido**, com um link para a tarefa original. Ao tocar em **Adicionar**, a tarefa antiga é desativada na mesma hora, para que nada seja executado duas vezes.

No máximo três outras sugestões ficam disponíveis ao mesmo tempo. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só é desativada quando você toca em **Desativar**. Você pode ativá-la de novo no OpenClaw. **Manter** deixa as duas em execução.

## Com base no que você faz

Sua Machine também percebe tarefas que você faz com frequência e oferece uma rotina em **Sugerido**, mesmo sem OpenClaw. Ela procura:

- o mesmo pedido três vezes seguidas ou mais, como "resuma os chamados de suporte em aberto" toda segunda-feira;
- um e-mail que você envia com frequência, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como e-mails da escola e de atividades para seu parceiro ou parceira. Um resumo semanal para essa pessoa evita encaminhar cada mensagem;
- o mesmo pedido ao qual você responde com frequência, como uma aprovação mensal para a mesma pessoa.

Cada sugestão explica o que encontrou, como "Pedido feito 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e já foi executada uma vez para você ver um resultado real. Pense em um resumo da equipe, um briefing antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, uma atualização dos seus números ou um resumo das newsletters que você recebe.

Ela só sugere algo específico para você e claramente útil. Por exemplo, um resumo de notícias usa apenas as suas newsletters, nunca notícias genéricas. Se nada se encaixar, nenhuma sugestão aparece.

A rotina verifica isso no máximo uma vez por dia e apresenta no máximo uma nova sugestão por semana, sem enviar notificações. **Não, obrigado** impede que a mesma sugestão apareça de novo. Os encaminhamentos e as respostas permanecem na conta de onde foram enviados, para que Trabalho e Pessoal não se misturem. Tudo permanece na sua Machine. Uma tarefa que você conclui com frequência aparece como sugestão de tarefa recorrente.

## Rotinas e tarefas recorrentes

Tudo depende de quem faz o trabalho a cada vez. Se é você, uma [tarefa recorrente](recurring.md) volta a aparecer. Se é sua Machine, é uma rotina, mesmo que você ainda aprove o rascunho. Quando você pede algo no chat, ela escolhe a opção certa. Use uma tarefa recorrente para "pagar o aluguel no primeiro dia do mês" e uma rotina para "toda sexta-feira, me diga quais negociações estão paradas".
