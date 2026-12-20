---
title: Rotinas
area: cards
summary: Trabalho que sua Machine faz sozinha, com uma frequência definida, como um resumo das suas oportunidades em aberto às segundas-feiras. Ela só lê.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 6a600b66594e1c12
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, faça um resumo das minhas oportunidades em aberto" ou "toda manhã de dia útil, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Se você não definir um horário, ela será executada às 8h, no horário da sua Machine. Na primeira execução, ela ganha um nome curto.

Primeiro, **Adicionar** faz um teste para você ver o resultado antes de manter a rotina. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina no ritmo definido, **Mudar** testa outras palavras ou um novo nome e **Cancelar** remove a rotina.

## Quando algo acontece

Uma rotina também pode ser executada quando chega uma mensagem. Comece com "sempre que", diga o que acontece, coloque uma vírgula e diga o que fazer: "sempre que um cliente relatar um bug, confira no GitHub se já existem relatos e prepare um follow-up". Adicione uma condição com "só se": "sempre que chegar uma fatura, só se ela for de mais de 1.000, adicione-a à minha planilha".

O teste é **Testar com base no histórico**: ele lista quais mensagens dos últimos 14 dias teriam iniciado a rotina, sem executar nada. Em uma caixa de entrada movimentada, ele confere as últimas centenas de mensagens e informa até que data conseguiu verificar. Se suas mensagens começarem mais tarde, como no caso de uma caixa de e-mail conectada há pouco, ele informa a data da primeira mensagem. **Testar com base no histórico** no cartão da rotina faz o teste de novo. No cartão, aparecem **Quando** e o que acontece, em vez de uma frequência.

**Teste na mais recente** executa a rotina de verdade na mensagem mais recente encontrada e mostra o resultado, junto com o que ela leu e o que deixou de fora. Nada é enviado nem salvo. **Experimente no próximo** usa outra mensagem.

Para executar uma habilidade dessa forma, escolha **Executar quando…** em Learning > Skills. O cartão da rotina mostra o nome da habilidade.

A rotina verifica e-mails e chats, a menos que suas palavras indiquem um serviço ("no Slack", "por e-mail") ou reuniões ("um convite para reunião"). Diga um endereço ou domínio ("qualquer pessoa em acme.com") para acompanhar apenas essas mensagens. Diga uma empresa, Work ou Personal para manter a rotina nessa área.

Ela só verifica mensagens que chegarem depois que você a adicionar ou retomar. Nunca é executada com base no histórico importado, no que uma conta recém-conectada traz na primeira sincronização, nas suas próprias mensagens ou em qualquer coisa criada pela The Machine, como um rascunho de rotina.

Cada execução permanece na área das mensagens que a iniciaram: a rotina só lê as mensagens dessa área e usa apenas o que a The Machine aprendeu nela. Os rascunhos ficam para você em uma tarefa, como acontece com qualquer rotina.

Primeiro, a rotina faz verificações simples: o tipo de mensagem, quem enviou e a área. Só quando suas palavras exigem uma avaliação, como "relata um bug", um modelo pequeno de IA lê as novas mensagens em lotes, com um limite diário, para manter o custo baixo.

Mensagens da mesma conversa iniciam uma única execução, e uma conversa que já iniciou uma execução não inicia outra por 12 horas. Uma mensagem direta do Slack conta como uma conversa; em um canal, cada conversa é definida pelas respostas na thread. Uma nova resposta de cliente em uma conversa do Intercom conta como uma nova mensagem, e o modelo pequeno lê essa resposta. Se uma execução ainda estiver aguardando, ela inclui as novas mensagens.

O cartão mostra quantas execuções a rotina inicia por dia: até 50, a menos que você escolha outro número. Em **Mudar quando**, há a opção Execuções por dia: 20, 50, 100 ou Sem limite. Quando as execuções do dia acabam, o cartão mostra Pausada por hoje e contabiliza as mensagens deixadas de fora. Aumentar o limite reinicia a rotina na hora.

Com Sem limite, continuam valendo o limite diário de mensagens verificadas pelo modelo pequeno, seu orçamento de uso e o orçamento diário de uso de cada rotina. Quando esse orçamento acaba, a rotina é pausada até o dia seguinte.

**Mudar quando** alterna entre uma frequência definida e as instruções que começam com "sempre que...". **Pausar** interrompe as verificações. Depois de **Retomar**, a rotina começa a partir das próximas mensagens que chegarem.

## Modelos

Em **Modelos**, na parte de baixo de Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30 (Limpeza de spam a cada hora, Achados de usados a cada 3 horas, Ligar os pontos, O que mudou? e Descobertas uma vez por semana, Assinaturas e testes uma vez por mês). O cartão mostra as instruções, como em qualquer rotina, e **Editar** permite mudar as instruções ou o nome.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), aparece uma linha acima das tarefas informando quantas chegaram e o que a rotina faria, com as opções **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida da mesma forma quando 5 ou mais e-mails foram movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. **Não, obrigado** significa que ela não será oferecida de novo. Um modelo que você já tinha nunca é oferecido novamente.

**Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do último dia, cada uma com as opções **Manter** ou **Cancelar inscrição**. Para cancelar a inscrição, a rotina usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento do seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela sua inscrição na página da lista, no próprio navegador. Você cuida de qualquer login, verificação captcha ou escolha nessa página. A linha explica o motivo e mostra **Abrir página de cancelamento**.

Se você só não quer criar tarefas com mensagens de uma lista, mas quer continuar recebendo os e-mails, diga "Nenhuma mensagem desta lista precisa virar uma tarefa" no chat de uma delas.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails recebidos por um endereço de grupo, como um Google Group, aparecem pelo nome de quem escreveu. A rotina nunca cancela sua inscrição no grupo. Se o remetente não tiver uma opção própria de cancelamento, a linha mostra **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam, cada um com as opções **Spam** ou **Não é spam**. O Outlook move o spam para a pasta Lixo eletrônico e o Gmail marca o e-mail como spam. A rotina verifica a cada hora, então o spam geralmente já estará lá quando você conferir. Novos e-mails de spam são adicionados à mesma tarefa enquanto ela estiver aberta.

Uma conta do Gmail conectada em modo somente leitura, como em uma Machine hospedada, não pode mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcar o e-mail no Gmail, e a The Machine memoriza o remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** em vez de **Adicionar**.

Um remetente é desconhecido quando você nunca escreveu para ele. Um assunto que começa com “Re:” só conta como conversa em uma thread na qual você escreveu. E-mails recebidos por um endereço de grupo, como um Google Group, contam como mensagens de quem escreveu, nunca do grupo.

Você não será perguntado novamente sobre um remetente para o qual escolheu **Não é spam** nessa caixa de e-mail. Se um remetente que você marcou como spam, na tarefa ou na sua caixa de entrada, voltar a enviar e-mails para essa caixa, ele aparecerá na próxima tarefa como **Já marcado como spam**, com **Spam** selecionado. Um toque confirma a escolha.

**Spam** move apenas esse e-mail, nunca o restante da conversa. E-mails enviados por um grupo ou uma lista de distribuição são avaliados novamente a cada vez. Os e-mails que você moveu para spam também ajudam a rotina a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou dizer que sim em [Conversa](talk-live.md). Toque em um remetente para ler o e-mail primeiro: ele continua como não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da web não carregam, então o remetente não consegue saber que você abriu o e-mail.

Você não será perguntado novamente sobre remetentes cuja decisão já tomou. Se em um dia não houver newsletters nem spam, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Quando você decidir sobre todos os remetentes, a tarefa informa que foi concluída e mostra **Marcar como concluída**.

**Resumo diário** escolhe, uma vez por dia, algumas newsletters que valem seu tempo e reúne tudo em uma tarefa. Cada item explica em uma linha por que é relevante para você. Toque nele para ler o e-mail ou use **Abrir no seu e-mail**. A rotina considera apenas newsletters, nunca e-mails de pessoas, recibos ou remetentes cuja inscrição você cancelou. Ela também não inclui o que você já leu. Se nada se destacar, nenhuma tarefa é criada.

A rotina aprende o que importa para você com base no que abre, marca com estrela ou arquiva sem ler, além das opções **Mais assim** e **Menos assim** em cada seleção. Os temas usados para escolher aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um tema com × ou adicione um tema seu. Os temas tracejados foram aprendidos pela própria rotina. Um novo resumo substitui o que estiver aberto, e nunca envia uma notificação.

A rotina só lê o remetente, o assunto e o início de cada nova newsletter. Ela faz uma pergunta curta à sua IA sobre essas informações, com um limite diário, para manter o custo baixo. **Mudar quando** define o horário. Depois que você mudar as instruções, ela será executada com base nelas, como qualquer rotina.

**Aniversários** cria uma tarefa para cada pessoa próxima que faz aniversário hoje: pessoas para quem você mesmo escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de aniversário, preparada onde vocês costumam conversar, como no chat do WhatsApp ou na thread de e-mail, no idioma da pessoa. A mensagem só é enviada quando você a envia. Se ninguém fizer aniversário no dia, nenhuma tarefa é criada.

Os aniversários vêm dos seus calendários (eventos de aniversário do Google e o calendário Aniversários, lidos todas as manhãs mesmo quando não estão sincronizados, e o calendário Aniversários do Outlook), dos seus contatos do Google em uma Machine hospedada por você e de um campo de data chamado Birthday em uma pessoa no Graph. Se nenhuma dessas fontes tiver um aniversário, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar uma.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferece a opção de ler a página de aniversários do Facebook. Toque em **Importar** e a The Machine abre a página no próprio navegador, rola até todos os meses carregarem e lê o nome e o aniversário de cada amigo. Ela mostra quantos encontrou e quais correspondem a pessoas no seu Graph pelo nome e sobrenome. Nomes que pertencem a mais de uma pessoa são ignorados e listados.

Só **Salvar** mantém os dados, na página de cada pessoa: o aniversário e a foto de perfil do Facebook, se a pessoa ainda não tiver uma foto. Um aniversário ou uma foto que você definir nessa página permanece. Uma foto que a pessoa já tiver nunca é substituída. Nada é escrito no Facebook.

A rotina nunca importa os dados de novo sozinha. Para isso, toque em **Importar de novo** na tarefa. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e faça login. Depois que você entrar, a rotina lê a página sozinha. A The Machine nunca faz login por você.

A rotina conta os amigos que não estão no seu Graph e mostra alguns nomes. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de tocar em Salvar: cada pessoa recebe um nome e um aniversário, que nunca são compartilhados com um Fleet de Trabalho. Nomes que alguém no seu Graph já tem, ou que alguém que você excluiu permanentemente tinha, são ignorados. Os lembretes de aniversário continuam sendo enviados apenas para pessoas com quem você conversa.

A opção **Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: o custo de cada uma, a próxima data de cobrança e um aviso quando um período de teste terminar ou o preço subir. A rotina lista apenas as assinaturas que consegue identificar com segurança. Se não encontrar nenhuma, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Você não será perguntado novamente sobre uma assinatura mantida, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento. A mensagem só é enviada quando você a envia. Entre uma execução e outra, a rotina verifica tudo diariamente e cria uma tarefa quando um período de teste ou uma renovação estiver a até 7 dias de acontecer.

Para fazer algo no site da assinatura, como mudar para um plano grátis, peça isso no chat da tarefa. Seu pedido é a autorização: a The Machine faz isso no navegador, e qualquer ação além do que você pediu espera sua confirmação (consulte [Fazer](do-it.md)).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, mas só quando há um motivo concreto. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você conversa diretamente, nos dois sentidos, ao longo de vários meses. Ou toque em **Outra pessoa** para encontrar qualquer outra pessoa no seu Graph pelo nome ou endereço. Pressione Enter para adicionar o primeiro resultado e Esc para fechar. Contatos de trabalho e colegas não aparecem nessa lista. Remova alguém com ×.

O lembrete só aparece quando faz muito mais tempo do que o normal que vocês não conversam e há algo específico para dizer: uma novidade que a pessoa contou, inclusive no resumo da página dela, uma promessa ainda em aberto ou uma mensagem que você nunca respondeu.

Uma novidade com uma data futura, como uma mudança no mês que vem, é verificada de novo logo depois dessa data, junto com as mensagens mais recentes. Ela aparece em uma tarefa com o motivo e uma mensagem curta preparada onde vocês costumam conversar, no idioma da pessoa. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa é criada.

A rotina envia no máximo dois lembretes por semana, um por pessoa por mês, e nenhum para alguém com quem você falou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais para falar daquela pessoa. O tempo de espera aumenta a cada vez.

A rotina nunca envia uma notificação e permanece na área pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca se baseia em trabalho (o que chegou às suas contas de trabalho ou uma promessa ou fato sobre o trabalho) e prepara mensagens em uma conversa fora do trabalho, quando houver uma.

**Achados de usados** acompanha uma busca em um site de usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca com os filtros desejados, copie o endereço dos resultados e cole depois de tocar em **Adicionar**. Se quiser, adicione filtros com suas próprias palavras, como “abaixo de 300, em até 30 km, sem ‘para peças’”. Cada busca é uma rotina separada, então adicione-a novamente para fazer outra busca.

A cada 3 horas, a rotina abre a busca no navegador da The Machine e procura anúncios que ainda não viu. Primeiro, verifica o preço, a distância e as palavras que você quer excluir, usando código simples.

A rotina abre cada anúncio novo que passar pelos filtros. Sua IA avalia o estado do produto com base na foto e na descrição, e o vendedor com base nas avaliações, na nota e no tempo de existência da conta. Os anúncios que parecem bons são reunidos em uma tarefa, cada um com foto, título, preço e uma avaliação em uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos anúncios são adicionados no topo, a contagem aumenta e você recebe outra notificação, porque boas ofertas acabam rápido. Marque a tarefa como concluída para que a próxima descoberta inicie uma nova tarefa. Se uma execução não encontrar nada interessante, nada muda.

A rotina é cuidadosa e mantém o custo baixo: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação é uma pergunta curta para sua IA, com uma foto. Na primeira execução, ela verifica os anúncios mais recentes e considera os demais já vistos. Assim, as execuções seguintes mostram apenas as novidades.

Se o site pedir para você entrar, mostrar uma verificação de robô ou impedir a leitura, uma tarefa informa o que aconteceu e mostra **Abrir** para você conferir no navegador da The Machine. Entre ou faça a verificação por conta própria. Na próxima execução, a rotina tenta ler de novo. A The Machine nunca faz login nem resolve verificações por você, e nunca entra em contato com vendedores, faz ofertas ou compra.

**Alterar busca** no cartão da rotina permite usar um novo endereço ou filtros. **Mudar quando** permite escolher outra frequência, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas on-line no seu e-mail e identifica o que você compra repetidamente, como café, ração ou vitaminas. Quando provavelmente estiver na hora de comprar de novo, ela cria uma tarefa com o item, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [o checkout da loja](shop.md) com o mesmo item e a mesma quantidade, quando a The Machine consegue confirmar que encontrou o produto certo. Caso contrário, abre a página do produto. Confira os detalhes e pague na página da loja. A The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo item feitos em intervalos regulares. Por isso, uma compra única ou um intervalo fora do normal não cria uma tarefa. No momento, ela lê lojas que usam Shopify. Sua IA lê apenas novos e-mails de pedidos dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações, e comprar o item de novo fecha a tarefa em aberto.

**Ligar os pontos** compara threads recentes uma vez por semana para encontrar coisas que só aparecem quando informações de threads diferentes são combinadas. Por exemplo, três clientes relatam o mesmo bug e outra thread tem a solução, ou uma data de família coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana. Cada uma cita as mensagens relacionadas e inclui um rascunho ou plano pronto. Trabalho e área pessoal nunca são misturados. Se a relação entre as mensagens for fraca, a data já tiver passado ou uma tarefa já abordar o assunto, nenhuma tarefa será criada. Threads que já foram relacionadas não são combinadas novamente. Se não houver nada claro na semana, a rotina mostra **Nada de novo**.

A rotina lê cada thread uma vez e só volta a lê-la quando chega uma nova mensagem, então uma semana custa apenas algumas perguntas curtas para sua IA. **Rodar agora** executa a rotina na hora. **Testar** em **Editar** mostra o que ela criaria, sem criar tarefas.

**O que mudou?** compara novas mensagens com mensagens anteriores uma vez por semana, nos seus e-mails e chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e outros), inclusive entre eles: uma mensagem no WhatsApp pode mudar o sentido de algo que foi dito por e-mail meses atrás. Trabalho e área pessoal nunca são comparados. A rotina ainda não está disponível para todos. Ela só aparece em Modelos nas Machines em que foi ativada.

Um recurso que você lançou pode remover uma objeção de um comprador, uma recomendação pode atender a uma necessidade nova ou uma decisão que você explicou pode se basear em uma suposição que já não vale.

Uma tarefa explica com clareza o que mudou e em relação a quê, como "a Acme diz agora que a exportação está disponível; o e-mail de março dizia que ela ainda não estava" ou "sua mensagem de março no WhatsApp", e inclui as duas mensagens e um rascunho ou comparação.

Nada é enviado automaticamente. Check-ins, aniversários, newsletters e notícias sem mudanças não criam tarefas. **Não precisa** descarta a thread anterior, mesmo que chegue outra atualização. A rotina verifica uma amostra e cria no máximo quatro tarefas por semana, então pode não encontrar uma relação. **Parar** encerra as verificações.

**Descobertas** pesquisa na web uma vez por semana para encontrar algo que possa mudar o que você faz: um auxílio ou prazo que combine com seu trabalho, uma regra que afete um projeto ou uma ferramenta melhor para um problema das suas tarefas. A rotina usa como base seus projetos, tarefas abertas há vários dias, o que aprendeu sobre você e os interesses do seu resumo. É comum não encontrar nada. Nesse caso, nenhuma tarefa é criada.

As áreas de trabalho e pessoal são analisadas separadamente. Cada descoberta vira uma tarefa discreta na área correspondente, com uma breve explicação e links para as fontes. A rotina nunca pesquisa a mesma coisa duas vezes na mesma semana nem mostra a mesma página duas vezes. **Não precisa**, com um motivo, ajuda a orientar a rotina. Duas descobertas sobre o mesmo assunto fazem a rotina parar de procurá-lo. **Fazer** em uma descoberta apenas lê e prepara rascunhos. Para se inscrever ou enviar algo, ela espera sua autorização.

As buscas enviam apenas palavras simples em inglês, palavras dos temas do seu resumo e este ano ou o próximo, como “small software firm innovation grant”. Todos os outros dados são excluídos: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. As palavras que você mudar orientam a busca, mas a rotina continua usando seu próprio código, e essas palavras nunca alteram o que uma busca pode enviar.

As buscas usam o serviço de pesquisa na web que sua Machine já tem. Cada execução tem um limite de buscas e de uso de IA e para quando atinge esse limite.

Enquanto uma rotina de modelo mantiver as instruções do modelo, ela será executada com código próprio, sem usar seu plano de IA. Por exemplo, a Limpeza de spam primeiro lista em código os novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra algum. Manter contato pergunta apenas sobre uma ou duas pessoas que selecionou. Um nome novo não muda isso. Depois que você alterar as instruções, a rotina será executada com base nelas, como qualquer outra.

A Limpeza de newsletters e a Limpeza de spam continuam criando uma tarefa com uma escolha para cada e-mail. Uma rotina de Aniversários editada mostra o resultado e, no máximo, um rascunho, em vez de uma tarefa por pessoa. **Voltar ao modelo** em **Editar** restaura as instruções originais.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e mostra o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma falha, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam mensagens, respondem, publicam nem mudam nada. Elas abrem páginas encontradas no que leram ou em uma busca, endereços simples de páginas e sites conhecidos. Nunca abrem um endereço criado para carregar o que leram. Apenas um modelo pode mudar e-mails, e só quando você confirma na tarefa correspondente.

Quando a rotina precisa publicar ou enviar uma mensagem, ela faz tudo até essa etapa e mostra o rascunho, como **Publicaria no X:**. Depois de uma execução de verdade, o rascunho aparece como uma tarefa para você aprovar. Um teste só mostra o rascunho.

O nome da tarefa indica o assunto e onde ela será publicada. **Da sua rotina**, logo abaixo, abre a rotina. O botão indica a etapa, como **Preparar publicação**: ele deixa tudo pronto, mas não publica nada. Você publica pelo resultado. Se a The Machine não puder publicar por você, o botão abre a página onde você pode fazer isso.

A tarefa começa na área da conta de onde a mensagem será enviada, como Trabalho para a conta X da sua empresa, então ela nunca pede para ser movida.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, escolhidas de acordo com o que a rotina faz. Só as habilidades relevantes são lidas por completo. O resultado mostra os nomes em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou mudar algo.

Suas rotinas aparecem em **Suas rotinas**, abaixo das sugestões. Resultados longos são reduzidos a uma prévia curta. **Mostrar mais** ou tocar no resultado abre o texto completo.

Cada execução conhece o resultado anterior, então pode dizer o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para as partes da leitura que se repetem, como os e-mails ou as mudanças no GitHub que deve verificar. Nas próximas execuções, ela faz essas leituras primeiro, usando código simples. Depois, a IA escolhe o que importa e escreve o resultado, com menos tokens. Uma receita só lê. Se parar de funcionar, a rotina faz a leitura por conta própria e corrige o problema. A receita aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, uma execução perdida não fica acumulada. Apenas a mais recente é executada, uma vez. Cada data é processada uma única vez, mesmo depois de reiniciar.

As rotinas são executadas uma de cada vez e aguardam quando o uso do seu plano de IA está baixo, como qualquer tarefa em segundo plano. **Rodar agora** executa a rotina na hora, antes das execuções programadas. O resultado aparece no cartão quando estiver pronto. Se uma execução travar ou não puder começar naquele dia, ela aparece como não funcionou, e a próxima execução tenta de novo.

## Alterar ou parar uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** permite mudar o nome e o que a rotina faz. A frequência e os resultados anteriores permanecem iguais. **Mudar quando** permite definir outra frequência com suas próprias palavras, como "todos os dias úteis às 8h". As duas opções têm **Salvar** e **Cancelar**. No computador, Esc ou um clique fora da janela também cancela.

Em **Editar**, **Testar** executa uma vez as novas instruções e mostra o resultado ali. A rotina permanece como estava até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas, e nada do que deixaram de executar durante a pausa será executado depois. **Parar** encerra a rotina de vez.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e sua observação vale para todas as execuções, como "nunca use emojis", a tarefa oferece **Mudar também a rotina**, tanto na tarefa quanto no chat, abaixo da resposta. A opção mostra o que será alterado nas instruções da rotina. A rotina só muda quando você toca em **Mudar**. **Deixar como está** mantém tudo igual. Uma correção que só se aplica àquele rascunho não oferece essa opção.

## Avançado: etapas de script

Não é preciso escrever scripts. Diga com suas próprias palavras o que a rotina deve fazer, e sua Machine cuida do resto.

Para usuários avançados, uma rotina também pode executar seus próprios comandos na sua Machine. No menu ⋯, escolha **Avançado: etapas de script**. **Editar** só aparece quando a rotina já tem alguma etapa. **Buscar dados** executa um comando primeiro, na pasta dele (na sua pasta pessoal se nenhuma for definida), por no máximo o número de segundos indicado. O resultado impresso pelo comando é enviado para a rotina usar. Se você não escrever instruções, o resultado impresso será usado como resultado da rotina.

Depois de duas execuções com a mesma falha, sua Machine verifica se uma habilidade está desativada, se um comando ou uma pasta está faltando ou inacessível, ou se uma página de busca não existe mais. Se for esse o caso, ela avisa uma vez e aguarda. Abra a rotina para corrigir o problema. As execuções automáticas voltam quando a configuração estiver funcionando. Uma rotina que você pausou continua pausada.

Indisponibilidades temporárias, limites de uso, tempo limite do navegador e **Nada de novo** não colocam uma rotina em espera. **Testar** não conta para as duas falhas.

**Verificação** recebe o resultado como entrada depois da execução. Se o comando terminar com erro, a execução mostra **Não funcionou** e a mensagem da verificação. Um comando de Buscar dados que falhar também mostra a mesma mensagem.

Um comando ocupa uma linha e é executado sem shell: não use pipes nem variáveis. As etapas de script são suas e só podem ser configuradas no seu painel. Um teste e **Testar** também executam Buscar dados e avisam quando isso acontece. Mesmo assim, não enviam nem guardam nada. Uma rotina nunca envia nada, então uma etapa de script deve apenas ler.

## Das suas tarefas do OpenClaw

Se você já tinha criado tarefas programadas no OpenClaw, sua Machine as lê, mas nunca as altera, e oferece as que funcionam como rotinas em **Sugerido**. Cada uma foi executada uma vez, então você pode ver um resultado real.

A rotina mantém as correções que você fez na tarefa e exclui o que ela enviou ou publicou. Se uma tarefa executava um script ou lia dados coletados por uma tarefa com script, o script é incluído em Buscar dados. **Adicionar** cria uma rotina, e **Não, obrigado** impede que a tarefa seja oferecida novamente. Uma tarefa que lembrava você de fazer algo aparece em Tarefas como uma oferta recorrente de tarefa.

Antes de adicionar uma sugestão, **Editar** e **Mudar quando**, no menu ⋯, permitem alterá-la como qualquer outra rotina. **Rodar de novo** executa a rotina na hora com as instruções atuais para você ver resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela só lê, é executada uma vez por toque e o novo resultado substitui o anterior.

No máximo três sugestões ficam disponíveis de cada vez. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só será desativada quando você tocar em **Desativar**. Você pode ativá-la novamente no OpenClaw. **Manter** deixa as duas rotinas em execução.

## Com base no que você faz

Sua Machine também identifica tarefas que você faz com frequência e oferece uma rotina em **Sugerido**, mesmo sem OpenClaw. Ela procura:

- o mesmo pedido feito três vezes seguidas ou mais, como "faça um resumo dos chamados de suporte em aberto" toda segunda-feira;
- um e-mail que você envia com frequência, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como e-mails da escola e do clube que você encaminha para sua parceria. Um resumo semanal para essa pessoa evita que você precise encaminhar cada e-mail;
- o mesmo pedido ao qual você responde com frequência, como uma aprovação mensal para a mesma pessoa.

Cada sugestão explica o que identificou, como "Pedido feito 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e já foi executada uma vez para você ver um resultado real. Pense em um resumo da equipe, um briefing antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um acompanhamento dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere algo que seja específico para você e claramente útil. Um resumo de notícias, por exemplo, inclui apenas as suas newsletters, nunca um resumo genérico. Se nada se encaixar, nenhuma sugestão é criada.

A rotina verifica as atividades no máximo uma vez por dia e apresenta no máximo uma nova sugestão por semana, sem enviar uma notificação. **Não, obrigado** impede que a sugestão apareça novamente. Encaminhamentos e respostas permanecem na conta de onde foram enviados, então as áreas de trabalho e pessoal não se misturam. Tudo fica na sua Machine. Uma tarefa que você conclui com frequência aparece como uma oferta recorrente de tarefa.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é um trabalho que sua Machine faz sozinha e mostra para você. Use uma tarefa recorrente para "pagar o aluguel no primeiro dia do mês" e uma rotina para "toda sexta-feira, me diga quais oportunidades ficaram paradas".
