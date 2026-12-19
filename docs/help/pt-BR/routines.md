---
title: Rotinas
area: cards
summary: Tarefas que sua Machine faz sozinha, em uma frequência definida, como um resumo das suas negociações em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: f778e30313d2c38d
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, faça um resumo das minhas negociações em aberto" ou "todas as manhãs dos dias úteis, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Se você não definir um horário, ela será executada às 8h. O horário segue o relógio da sua Machine. Na primeira execução, ela recebe um nome curto.

Primeiro, **Adicionar** faz um teste para você ver o resultado antes de manter a rotina. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina na frequência definida, **Mudar** testa outras palavras ou um novo nome, e **Cancelar** descarta a rotina.

## Quando algo acontece

Uma rotina também pode ser executada quando uma mensagem chega. Comece com "sempre que", depois diga o que acontece, uma vírgula e o que fazer: "sempre que um cliente relatar um bug, confira no GitHub se já existem relatos e prepare um follow-up". Para adicionar uma condição, use "somente se": "sempre que chegar uma fatura, somente se o valor passar de 1.000, adicione-a à minha planilha".

O teste é **Testar com base no histórico**: ele lista as mensagens dos últimos 14 dias que teriam iniciado a rotina. Nada é executado. Se a caixa de entrada estiver movimentada, a rotina confere as centenas de mensagens mais recentes e informa até que data conseguiu verificar. Se suas mensagens começarem depois, como em uma caixa de e-mail recém-conectada, ela informa a data da primeira mensagem. Toque em **Testar com base no histórico** no cartão para fazer o teste de novo. No lugar da frequência, o cartão mostra **Quando** e o que acontece.

**Teste na mais recente** executa a rotina de verdade na mensagem mais recente encontrada e mostra o resultado, o que ela leu e o que deixou de fora. Nada é enviado nem salvo. **Experimente no próximo** usa outra mensagem.

Para executar uma habilidade dessa forma, escolha **Executar quando…** nela em Aprendizado > Habilidades. O cartão mostra o nome da habilidade.

A rotina verifica e-mails e chats, a menos que você mencione um serviço ("no Slack", "por e-mail") ou reuniões ("um convite para reunião"). Mencione um endereço ou domínio ("qualquer pessoa em acme.com") para monitorar apenas essas mensagens. Mencione uma empresa, Trabalho ou Pessoal para manter a rotina nessa área.

Ela só verifica mensagens que chegam depois que você adiciona ou retoma a rotina. Nunca é executada com base no histórico importado, no que uma conta recém-conectada importa na primeira vez, nas suas próprias mensagens ou em qualquer conteúdo criado pela The Machine, como o rascunho de uma rotina.

Cada execução permanece na área das mensagens que a iniciaram: ela lê apenas as mensagens dessa área e usa somente o que a The Machine aprendeu ali. Os rascunhos ficam em uma tarefa para você, como acontece com qualquer rotina.

Primeiro, são feitas verificações simples: o tipo de mensagem, quem enviou e a área. Só quando suas instruções exigem uma avaliação, como "relata um bug", um modelo pequeno de IA lê as mensagens novas em lotes, com um limite diário para manter os custos baixos.

Mensagens da mesma conversa iniciam uma única execução, e uma conversa que já iniciou uma execução não inicia outra por 12 horas. Uma mensagem direta no Slack conta como uma conversa; em um canal, cada thread conta como uma conversa. Uma nova resposta de cliente em uma conversa do Intercom conta como mensagem nova, e o modelo pequeno lê essa resposta. Se uma execução ainda estiver aguardando, ela inclui as mensagens novas.

O cartão informa quantas execuções a rotina inicia por dia: até 50, a menos que você escolha outro número. Em **Mudar quando**, a opção Execuções por dia permite escolher 20, 50, 100 ou Sem limite. Quando o limite diário de execuções acaba, o cartão mostra Pausada por hoje e conta as mensagens que ficaram de fora. Aumente o limite para a rotina voltar a funcionar na hora.

Com Sem limite, ainda valem o limite diário de mensagens que o modelo pequeno verifica e o limite de uso do seu plano. O limite diário de uso de cada rotina também se aplica: quando ele acaba, a rotina fica pausada até amanhã.

**Mudar quando** alterna entre uma frequência definida e instruções com "sempre que...". **Pausar** impede a rotina de verificar mensagens. Depois que você tocar em **Retomar**, ela começa a partir das próximas mensagens recebidas.

## Modelos

Em **Modelos**, na parte inferior de Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30 (Limpeza de spam a cada hora; Achados de usados a cada 3 horas; Ligar os pontos, O que mudou? e Descobertas uma vez por semana; Assinaturas e testes uma vez por mês). O cartão mostra as instruções, como em qualquer rotina, e **Editar** permite alterá-las ou mudar o nome.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), uma mensagem acima das suas tarefas informa quantas chegaram e o que a rotina faria, com as opções **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida da mesma forma quando 5 ou mais e-mails foram movidos manualmente para o spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. **Não, obrigado** significa que ela não será oferecida novamente. Isso também vale para um modelo que você já usou.

**Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do dia anterior. Cada uma tem as opções **Manter** ou **Cancelar inscrição**. A opção para cancelar inscrição usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento pelo seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela a inscrição na página da lista, usando o próprio navegador. O login, o captcha e as opções dessa página ficam por sua conta: a linha explica o motivo e mostra **Abrir página de cancelamento**.

Se você só não quiser receber tarefas de uma lista, mas quiser continuar recebendo os e-mails, diga "Nenhuma mensagem desta lista precisa virar uma tarefa" no chat de uma delas.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails recebidos por um endereço de grupo, como um Google Group, são listados pelo nome de quem os escreveu e nunca cancelam sua inscrição no grupo. Se o remetente não tiver uma opção de cancelamento, a linha mostra **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Cada um tem as opções **Spam** ou **Não é spam**. O Outlook move o spam para Lixo Eletrônico, e o Gmail marca como spam. A rotina verifica a cada hora, então o spam geralmente aparece antes de você chegar até ele. Enquanto a tarefa estiver aberta, novos e-mails de spam serão adicionados a ela.

Uma conta do Gmail conectada somente para leitura, como em uma Machine hospedada, não pode mover e-mails para o spam. Nesse caso, **Spam** mostra um link para marcar o e-mail como spam no Gmail, e a The Machine memoriza o remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Remetentes desconhecidos são aqueles para quem você nunca escreveu. Um "Re:" só conta como conversa em uma thread na qual você escreveu. E-mails recebidos por um endereço de grupo, como um Google Group, são associados a quem os escreveu, nunca ao grupo.

Você não receberá outra pergunta sobre um remetente que marcou como **Não é spam** nessa caixa de e-mail. Se um remetente que você marcou como spam, na tarefa ou na caixa de e-mail, conseguir enviar outro e-mail para essa caixa, ele aparecerá na próxima tarefa como **Já marcado como spam**, com **Spam** selecionado. Basta tocar uma vez para confirmar.

**Spam** move apenas aquele e-mail, nunca o restante da conversa. E-mails enviados por um grupo ou lista de e-mails são analisados do zero todas as vezes. Os e-mails que você mesmo moveu para o spam também ajudam a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou dizer que sim em [Conversa](talk-live.md). Toque em um remetente para ler o e-mail primeiro: ele continua como não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da web não carregam, para que o remetente não saiba que o e-mail foi aberto.

Você não receberá outra pergunta sobre remetentes que já avaliou. Se não houver newsletters ou spam em um dia, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Quando você avaliar todos os remetentes, a tarefa informa que foi concluída e mostra **Marcar como concluída**.

**Resumo diário** reúne em uma única tarefa, uma vez por dia, as poucas partes de newsletters que valem seu tempo. Cada item explica em uma linha por que é relevante para você. Toque nele para ler o e-mail ou use **Abrir no seu e-mail**. A seleção inclui apenas newsletters, nunca e-mails de pessoas, recibos ou remetentes cuja inscrição você cancelou, nem mensagens que você já leu. Se nada se destacar, nenhuma tarefa será criada.

A rotina aprende o que é importante para você com base no que abre, marca com estrela ou arquiva sem ler, e nas opções **Mais assim** e **Menos assim** de cada item. Os temas usados ficam no cartão da rotina, em **Mais de** e **Menos de**. Remova um tema com × ou adicione o seu. Os temas com linha tracejada foram aprendidos automaticamente. Um novo resumo substitui o que ainda estiver aberto e nunca envia notificações.

A rotina lê somente o remetente, o assunto e o início de cada newsletter nova. Ela faz uma pergunta curta sobre elas à sua IA, com um limite diário para manter os custos baixos. **Mudar quando** define o horário. Depois que você altera as instruções, a rotina passa a funcionar como qualquer outra, com base no que você escreveu.

**Aniversários** cria uma tarefa para cada pessoa próxima cujo aniversário é hoje: pessoas para quem você mesmo escreve, como amigos, familiares e contatos frequentes. Cada pessoa recebe uma saudação curta, preparada no lugar onde vocês costumam conversar, como o chat do WhatsApp ou a conversa por e-mail, no idioma dela. A saudação só é enviada quando você a envia. Se não houver aniversários no dia, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários (eventos de aniversário do Google e o calendário Aniversários, verificados todas as manhãs mesmo quando não estão sincronizados, e o calendário Aniversários do Outlook), dos seus contatos do Google em uma Machine auto-hospedada e de um campo de data chamado Birthday em uma pessoa do Graph. Se nenhum deles tiver um aniversário, o resultado mostra **Ainda não há informações de aniversário** e explica como adicioná-las.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferece a opção de ler a página de aniversários do Facebook. Toque em **Importar**, e a The Machine abre a página no navegador dela, rola até carregar todos os meses e lê o nome e o aniversário de cada amigo. Ela mostra quantos aniversários encontrou e quais nomes correspondem a pessoas no seu Graph, com base no nome e sobrenome. Se mais de uma pessoa tiver o mesmo nome, ela não será incluída e aparecerá na lista.

Só **Salvar** importa os dados para a página de cada pessoa: o aniversário e, se ela ainda não tiver uma foto, a foto de perfil do Facebook. O aniversário ou a foto que você adicionar ali não será alterado, e uma foto existente nunca será substituída. Nada é gravado no Facebook.

A rotina não faz outra leitura automaticamente. Para isso, toque em **Importar de novo** na tarefa. O navegador precisa estar conectado ao Facebook. Caso não esteja, toque em **Entrar no Facebook** na tarefa e entre na sua conta. Depois que você entrar, a rotina lerá a página sozinha. A The Machine nunca entra na sua conta por você.

Os amigos que não estão no seu Graph são contabilizados, e alguns nomes são mostrados. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de tocar em Salvar: cada contato recebe o nome e o aniversário, sem ser compartilhado com um Fleet de Trabalho. Um nome que já esteja no seu Graph ou que tenha pertencido a alguém que você excluiu permanentemente será ignorado. Os lembretes de aniversário só são enviados para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: o preço de cada uma, a próxima data de cobrança e um aviso quando um teste termina ou o preço aumenta. Só são listadas as assinaturas identificadas com certeza. Se nada for encontrado, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Você não receberá outra pergunta sobre uma assinatura mantida, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento, que só será enviado quando você o enviar. Entre as execuções, a rotina verifica tudo diariamente e cria uma tarefa se um teste ou uma renovação for cobrado nos próximos 7 dias.

Para concluir a ação no site, como mudar para um plano gratuito, peça isso no chat da tarefa. Seu pedido vale como autorização: a The Machine faz a ação no navegador dela, e qualquer coisa além do que você pediu espera pela sua confirmação (consulte [Fazer](do-it.md)).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, mas só quando houver um motivo concreto. No cartão, escolha quem incluir em uma lista curta de pessoas com quem você conversa diretamente, nos dois sentidos, ao longo de vários meses. Ou toque em **Outra pessoa** para encontrar qualquer outra pessoa no seu Graph pelo nome ou endereço. Pressione Enter para adicionar o primeiro resultado e Esc para fechar. Contatos de trabalho e colegas não aparecem. Remova alguém com ×.

Você só recebe um lembrete quando faz muito mais tempo do que o normal desde a última conversa e há algo específico para dizer: uma novidade compartilhada pela pessoa, inclusive no resumo da página dela, uma promessa ainda pendente ou uma mensagem que você nunca respondeu.

Novidades com uma data futura, como uma mudança no mês que vem, são verificadas de novo logo depois dessa data, junto com as mensagens mais recentes da pessoa. A rotina cria uma tarefa com o motivo e uma mensagem curta, preparada no lugar onde vocês costumam conversar, no idioma dela. A mensagem só será enviada quando você a enviar. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana, um por pessoa por mês, e nenhum para alguém com quem você conversou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais tempo antes de sugeri-lo de novo. O intervalo aumenta a cada vez.

A rotina nunca envia notificações e fica sempre na área Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca se baseia em conteúdo de trabalho (o que chegou às suas contas de trabalho ou uma promessa ou fato sobre o trabalho) e prepara mensagens em uma conversa fora do trabalho, quando houver uma.

**Achados de usados** monitora uma busca em um site de produtos usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca no site com os filtros que quiser, copie o endereço dos resultados e cole depois de tocar em **Adicionar**. Se quiser, adicione filtros com suas próprias palavras, como “até 300, em um raio de 30 km, sem ‘para peças’”. Cada busca é uma rotina própria, então adicione outra para fazer uma nova busca.

A cada 3 horas, a rotina abre a busca no navegador da The Machine e procura anúncios que ainda não viu. Primeiro, ela verifica o preço, a distância e os termos que você excluiu, usando código simples.

Cada novo anúncio que passar pela verificação é aberto. Sua IA avalia o estado do produto com base na foto e na descrição, e o vendedor com base nas avaliações, na classificação e no tempo de existência da conta. Os anúncios que parecem bons são reunidos em uma tarefa, cada um com foto, título, preço e uma avaliação em uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos anúncios aparecem no topo, o total aumenta e você recebe outra notificação, porque boas ofertas não duram muito. Marque a tarefa como concluída para que o próximo anúncio inicie uma nova. Se uma execução não encontrar nada interessante, nada muda.

A rotina é cuidadosa e mantém os custos baixos: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação faz uma pergunta curta à sua IA e inclui uma foto. Na primeira execução, ela verifica os anúncios mais recentes e considera os demais como já vistos. Assim, as próximas execuções mostram apenas as novidades.

Se o site pedir que você entre na sua conta, mostrar uma verificação para robôs ou impedir a leitura, uma tarefa informa isso e mostra **Abrir** para você acessar o site no navegador da The Machine. Entre na sua conta ou resolva a verificação você mesmo. A próxima execução tentará ler a página de novo. A The Machine nunca entra na sua conta nem resolve verificações por você, e nunca entra em contato com vendedores, faz lances ou compra produtos.

**Alterar busca** no cartão da rotina permite usar um novo endereço ou mudar os filtros. **Mudar quando** permite escolher outra frequência, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas on-line que chegam ao seu e-mail e identifica os produtos que você compra repetidamente, como café, ração ou vitaminas. Quando parece que está na hora de comprar um produto de novo, ela cria uma tarefa com o produto, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [o checkout da loja](shop.md) com o mesmo produto e a mesma quantidade, quando a The Machine consegue confirmar que encontrou o produto certo. Caso contrário, abre a página do produto na loja. Confira o pedido e pague no site da loja. A The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo produto em intervalos regulares. Por isso, uma compra isolada ou um intervalo fora do comum não cria uma tarefa. Por enquanto, ela lê lojas que usam Shopify. Sua IA lê apenas e-mails novos de pedidos dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações. Quando você compra o produto de novo, a tarefa aberta é encerrada.

**Ligar os pontos** compara suas conversas recentes uma vez por semana para encontrar tarefas que só ficam claras quando mensagens de conversas diferentes são analisadas em conjunto. Por exemplo, três clientes relatam o mesmo bug e outra conversa tem a correção, ou uma data em família coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana. Cada uma inclui as mensagens relacionadas e um rascunho ou plano pronto. Trabalho e Pessoal nunca são misturados. Uma relação fraca, uma data que já passou ou algo que uma tarefa já cobre não cria uma tarefa. Conversas que já foram relacionadas não são analisadas juntas de novo. Se não encontrar nada relevante durante a semana, ela mostra **Nada de novo**.

A rotina lê cada conversa uma vez e só volta a lê-la quando chega uma mensagem nova. Assim, uma semana custa algumas perguntas curtas à sua IA. **Rodar agora** executa a rotina na hora. **Testar** em **Editar** mostra o que ela criaria, sem criar tarefas.

**O que mudou?** compara os e-mails novos com mensagens mais antigas da mesma caixa de e-mail todas as semanas. A rotina ainda não está disponível para todo mundo: só aparece em Modelos nas Machines em que foi ativada. Por exemplo, uma funcionalidade que você lançou pode eliminar a objeção de um comprador, uma recomendação pode atender a uma nova necessidade ou uma decisão que você explicou pode se basear em uma suposição que já não vale.

Uma tarefa explica com clareza o que mudou e em relação a quê, como "A Acme agora diz que a exportação está disponível; no e-mail de março, dizia que ainda não estava", e inclui as duas mensagens e um rascunho ou comparação.

Nada é enviado automaticamente. Check-ins, aniversários, newsletters e notícias sem mudanças não criam tarefas. **Não precisa** descarta a conversa anterior, mesmo que chegue outra atualização. A rotina analisa uma amostra e cria no máximo quatro tarefas por semana, então pode não encontrar algo. Toque em **Parar** para encerrar as verificações.

**Descobertas** faz buscas na web uma vez por semana para encontrar algo que possa mudar suas ações: uma bolsa ou prazo relacionado ao seu trabalho, uma regra que afete um projeto ou uma ferramenta melhor para resolver um problema mencionado nas suas tarefas. A rotina usa seus projetos, tarefas que permanecem abertas por dias, o que aprendeu sobre você e seus interesses no resumo. É comum não encontrar nada. Nesse caso, nenhuma tarefa é criada.

Trabalho e Pessoal são analisados separadamente. Cada descoberta vira uma tarefa discreta na área correspondente, com uma explicação curta e links para as fontes. A rotina nunca pesquisa a mesma coisa duas vezes na semana nem mostra a mesma página duas vezes. **Não precisa**, com um motivo, orienta a rotina, e duas respostas sobre o mesmo tema fazem com que ela pare de mostrar esse tema. **Fazer** em uma descoberta apenas lê e prepara rascunhos. Inscrições ou envios esperam pela sua autorização.

Uma busca envia somente palavras comuns em inglês, termos dos temas do seu resumo e este ano ou o próximo, como “small software firm innovation grant”. Todos os outros termos ficam de fora: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. As palavras que você altera orientam o que a rotina procura, mas ela continua funcionando com o próprio código, e essas palavras nunca alteram o que uma busca pode enviar.

As buscas usam o serviço de pesquisa na web que sua Machine já tem. Cada execução tem um limite de buscas e de uso da IA e para quando chega a esse limite.

Enquanto a rotina de um modelo mantiver as instruções originais, ela será executada com o próprio código, sem usar seu plano de IA. Por exemplo, a Limpeza de spam primeiro lista com código os novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra algum. Manter contato só pergunta sobre uma ou duas pessoas selecionadas. Depois que você altera as instruções, a rotina passa a funcionar como qualquer outra, com base no que você escreveu.

A Limpeza de newsletters e a Limpeza de spam continuam criando a mesma tarefa, com uma opção para cada e-mail. Uma rotina Aniversários editada mostra o resultado e, no máximo, um rascunho, em vez de criar uma tarefa por pessoa. **Voltar ao modelo** em **Editar** restaura as instruções originais.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e coloca o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como falha, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam mensagens, respondem, publicam nem alteram nada. Abrem páginas encontradas no que leram ou em uma busca, endereços simples de páginas e sites conhecidos. Nunca abrem um endereço inventado para incluir o que leram. Só um modelo pode alterar e-mails, e apenas quando você confirma na tarefa dele.

Quando o trabalho de uma rotina termina com uma publicação ou mensagem, ela faz tudo até essa etapa e mostra o rascunho, como **Publicaria no X:**. Depois de uma execução real, o rascunho aparece em uma tarefa para você aprovar. Em um teste, ele só é exibido.

O nome da rotina informa do que ela trata e onde o resultado será publicado. Toque em **Da sua rotina**, abaixo do nome, para abrir a rotina. O botão indica a etapa, como **Preparar publicação**: ele prepara o conteúdo, mas não publica. Você publica a partir do resultado. Se a The Machine não puder publicar por você, o botão abre a página onde você pode fazer isso.

A tarefa começa na área da conta de onde será enviada, como Trabalho para a conta X da sua empresa, então nunca é necessário pedir para movê-la.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, escolhidas de acordo com o que a rotina faz. Só as habilidades relevantes são lidas por completo. O resultado lista as habilidades em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar nada.

Suas rotinas aparecem em **Suas rotinas**, abaixo das sugestões. Um resultado longo é recolhido em uma prévia curta. Toque em **Mostrar mais** ou no resultado para abri-lo.

Cada execução conhece o resultado anterior, então pode informar o que mudou desde a última vez.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para automatizar as etapas de leitura que se repetem, como quais e-mails ou alterações do GitHub verificar. As próximas execuções começam por essas etapas, usando código simples. A IA só seleciona o que é importante e escreve o resultado, com menos tokens. A receita só lê. Se parar de funcionar, a rotina lê por conta própria e a corrige. A receita aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, as execuções perdidas não se acumulam: somente a mais recente será executada, uma vez. Cada data tem no máximo uma execução, mesmo depois de reiniciar.

As rotinas são executadas uma de cada vez e aguardam quando o uso do seu plano de IA está baixo, como todo trabalho em segundo plano. **Rodar agora** executa a rotina na hora, antes das execuções agendadas. O resultado aparece no cartão quando estiver pronto. Se uma execução travar ou não puder começar naquele dia, ela será marcada como não funcionou e a próxima tentará de novo.

## Alterar ou interromper uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** altera o nome e o que ela faz. A frequência e os resultados anteriores são mantidos. **Mudar quando** permite definir uma nova frequência com suas próprias palavras, como "todos os dias úteis às 8h". As duas opções têm **Salvar** e **Cancelar**. No computador, também é possível cancelar pressionando Esc ou clicando fora.

Em **Editar**, **Testar** executa uma vez com as novas instruções e mostra o resultado ali. A rotina não muda até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. As rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas. As execuções que deixaram de acontecer durante a pausa não serão feitas depois. **Parar** encerra a rotina permanentemente.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma rotina para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e a observação deve valer para todas as execuções, como "nunca use emoji", a tarefa oferece **Mudar também a rotina**, na tarefa e no chat, abaixo da resposta. Ela mostra o que será alterado nas instruções da rotina. A rotina só muda quando você toca em **Mudar**. **Deixar como está** mantém tudo igual. Se a alteração servir apenas para aquele rascunho, essa opção não aparece.

## Avançado: etapas de script

Não é preciso usar scripts: diga com suas próprias palavras o que a rotina deve fazer, e sua Machine cuidará do resto.

Para usuários avançados, também é possível executar seus próprios comandos na sua Machine. No menu ⋯, escolha **Avançado: etapas de script**. **Editar** só mostra as etapas quando a rotina já tem alguma. **Buscar dados** executa um comando primeiro, na pasta indicada (ou na pasta pessoal, se não houver nenhuma) e por até o número de segundos definido. O que o comando exibir será usado pela execução. Se não houver instruções, o resultado será o que o comando exibir.

Depois de duas execuções que falharem da mesma maneira, sua Machine verifica se uma habilidade está desativada, se falta um comando ou uma pasta, se algo está inacessível ou se uma página de busca não foi encontrada. Se for o caso, ela avisa uma vez e aguarda. Abra a rotina para corrigir o problema. As execuções automáticas recomeçam quando tudo estiver funcionando. Uma rotina pausada continua pausada.

Indisponibilidades temporárias, limites de uso, tempo limite do navegador e **Nada de novo** não pausam uma rotina. **Testar** não conta para as duas falhas.

**Verificação** recebe o resultado como entrada depois da execução. Se o comando terminar com um erro, a execução mostra **Não funcionou** e a mensagem da verificação. Se um comando Buscar dados falhar, o resultado será o mesmo.

Um comando ocupa uma linha e é executado sem shell: sem pipes nem variáveis. As etapas de script são suas e só podem ser configuradas no seu painel. Um teste ou uma execução com **Testar** também executa Buscar dados e informa isso. Mesmo assim, nada é enviado nem salvo. Uma rotina nunca envia nada, então as etapas de script devem servir apenas para leitura.

## Dos jobs do OpenClaw

Se você já tinha criado jobs agendados no OpenClaw, sua Machine os lê, mas nunca os altera, e sugere como rotinas aqueles que se encaixam. As sugestões aparecem em **Sugerido**. Cada job já foi executado uma vez, então você vê um resultado real.

A rotina mantém as correções que você fez no job e deixa de fora o que ele enviou ou publicou. Se o job executou um script ou leu dados coletados por um job com script, o conteúdo é incluído como Buscar dados. **Adicionar** cria uma rotina. **Não, obrigado** impede que a rotina volte a perguntar sobre esse job. Um job que lembrava você de fazer algo aparece como uma oferta de tarefa recorrente em Tarefas.

Antes de adicionar uma sugestão, use **Editar** e **Mudar quando** no menu ⋯ para alterá-la, como qualquer rotina. **Rodar de novo** executa a rotina na hora com as instruções atuais, para mostrar resultados mais recentes, por exemplo, depois de um fim de semana mais tranquilo. Ela só lê, é executada uma vez por toque e substitui o resultado anterior pelo novo.

Pode haver até três sugestões aguardando ao mesmo tempo. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só será desativada se você tocar em **Desativar**. Você pode ativá-la de novo no OpenClaw. **Manter** deixa os dois ativos.

## Com base no que você faz

Sua Machine também percebe tarefas que você repete com frequência e sugere uma rotina em **Sugerido**, mesmo que você não use o OpenClaw. Ela procura:

- o mesmo pedido três vezes seguidas ou mais, como "resuma os chamados de suporte em aberto" toda segunda-feira;
- um e-mail que você envia regularmente, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um a um para a mesma pessoa, como mensagens da escola e do clube para sua parceira: um resumo semanal poupa o trabalho de encaminhar cada mensagem;
- o mesmo pedido ao qual você responde com frequência, como uma aprovação mensal para a mesma pessoa.

Cada sugestão explica o que encontrou, como "Pedido feito 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e já foi executada uma vez para que você veja um resultado real. Pense em um resumo da equipe, uma apresentação antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um acompanhamento dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere o que é específico para você e claramente útil: um resumo de notícias apenas com as newsletters que você recebe, nunca um resumo genérico. Se nada se encaixar, nenhuma sugestão será criada.

Ela verifica no máximo uma vez por dia e apresenta no máximo uma sugestão nova por semana, sem enviar notificações. **Não, obrigado** impede que a sugestão apareça de novo. Os encaminhamentos e as respostas continuam associados à conta de onde foram enviados, então Trabalho e Pessoal não se misturam. Tudo fica na sua Machine. Se você concluir uma tarefa regularmente, ela será oferecida como tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é uma tarefa que sua Machine faz sozinha e mostra para você. Use uma tarefa recorrente para "pagar o aluguel no dia primeiro" e uma rotina para "toda sexta-feira, me diga quais negociações esfriaram".
