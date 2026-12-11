---
title: Rotinas
area: cards
summary: Trabalho que sua Machine faz sozinha, em uma frequência definida, como um resumo das suas negociações em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: 0b6363b7a7bc21a5
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, resuma minhas negociações em aberto" ou "toda manhã de dia útil, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Se você não definir um horário, ela será executada às 8h. O horário segue o relógio da sua Machine. Na primeira execução, ela recebe um nome curto.

Ao tocar em **Adicionar**, primeiro você faz um teste para ver o resultado antes de manter a rotina. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina na frequência definida, **Mudar** testa outras palavras ou um nome novo, e **Cancelar** exclui a rotina.

## Modelos

Em **Modelos**, no fim de Rotinas, toque em **Adicionar** para ativar uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30 (Limpeza de spam a cada hora, Achados de usados a cada 3 horas, Assinaturas e testes uma vez por mês). O cartão mostra o texto da rotina, como em qualquer outra, e **Editar** permite mudar o texto ou o nome.

Quando você recebe muitas newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), aparece uma mensagem acima das tarefas com a quantidade recebida e o que a rotina faria, além das opções **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida da mesma forma quando 5 ou mais e-mails foram movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. Se tocar em **Não, obrigado**, ela não será oferecida novamente. Isso também vale para um modelo que você já teve.

A **Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do último dia. Cada uma tem as opções **Manter** ou **Cancelar inscrição**. A opção para cancelar inscrição usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento pelo seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela sua inscrição na página da lista, no navegador dela. Se for necessário fazer login, passar por um captcha ou escolher opções nessa página, você cuida disso. A tarefa explica o motivo e mostra **Abrir página de cancelamento**.

Se você só quer evitar tarefas de uma lista, mas ainda receber os e-mails dela, diga "Nenhuma mensagem desta lista precisa virar uma tarefa" no chat de uma delas.

Recibos, pedidos e avisos de pagamento são ignorados. E-mails recebidos por um endereço de grupo, como um Google Group, aparecem associados a quem os escreveu, e você nunca será removido do grupo. Se o remetente não tiver uma opção própria para cancelar a inscrição, a tarefa mostra **Cancelar manualmente**.

A **Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Cada um tem as opções **Spam** ou **Não é spam**. O Outlook move o spam para a pasta Lixo eletrônico e o Gmail marca como spam. A rotina verifica a cada hora, então o spam geralmente aparece antes de você chegar. Enquanto a tarefa estiver aberta, novos spams são adicionados a ela.

O Gmail conectado com acesso somente para leitura, como em uma Machine hospedada, não pode mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcar a mensagem como spam no Gmail, e a The Machine memoriza o remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Um remetente é desconhecido se você nunca escreveu para ele. Um "Re:" só conta como conversa em uma conversa na qual você escreveu. E-mails recebidos por um endereço de grupo, como um Google Group, são associados a quem os escreveu, nunca ao grupo.

Você não será perguntado novamente sobre um remetente que marcou como **Não é spam** nessa caixa de entrada. Se um remetente que você marcou como spam, na tarefa ou na caixa de entrada, conseguir enviar outro e-mail para ela, ele aparecerá na próxima tarefa como **Já marcado como spam**, com **Spam** selecionado. Basta tocar uma vez para confirmar.

**Spam** move apenas aquele e-mail, nunca o restante da conversa. E-mails recebidos por um grupo ou uma lista de e-mails são analisados novamente a cada vez. O que você mesmo moveu para spam também ajuda a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou dizer que sim em [Conversa](talk-live.md). Toque em um remetente para ler o e-mail primeiro: ele continua não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da web não carregam, para o remetente não saber que você abriu o e-mail.

Você não será perguntado novamente sobre remetentes com os quais já decidiu o que fazer. Se não houver newsletters ou spam em um dia, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Quando você decidir sobre todos os remetentes, a tarefa informa que foi concluída e mostra **Marcar como feito**.

O **Resumo diário** escolhe, uma vez por dia, as poucas partes das newsletters que valem seu tempo e reúne tudo em uma tarefa. Cada item explica em uma linha por que é relevante para você. Toque nele para ler o e-mail ou use **Abrir no seu e-mail**. A rotina considera apenas newsletters, nunca e-mails de pessoas, recibos ou remetentes dos quais você cancelou a inscrição, e nunca o que você já leu. Se nada se destacar, nenhuma tarefa será criada.

Ela aprende com o que você abre, marca com estrela ou arquiva sem ler, além das opções **Mais assim** e **Menos assim** em cada item. Os assuntos que ela seleciona aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um assunto com × ou adicione o seu. Os assuntos tracejados foram identificados pela rotina. Um novo resumo substitui o que está aberto e nunca envia notificações.

A rotina lê apenas o remetente, o assunto e o começo de cada newsletter nova, e faz uma pergunta curta por dia à sua IA sobre elas, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Depois que você mudar o texto, a rotina será executada como qualquer outra, com base no que você escreveu.

**Aniversários** cria uma tarefa para cada contato próximo cujo aniversário é hoje: pessoas com quem você mesmo conversa, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de felicitação, preparada no lugar onde você costuma conversar com a pessoa, como no chat do WhatsApp ou na conversa por e-mail, e no idioma dela. A mensagem só é enviada quando você a envia. Se não houver aniversários no dia, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários (eventos de aniversário do Google e o calendário Aniversários, lidos todas as manhãs mesmo quando não estão sincronizados, e o calendário Aniversários do Outlook), dos seus contatos do Google em uma Machine auto-hospedada e de um campo de data chamado Birthday na página de uma pessoa no Graph. Se nenhum deles tiver um aniversário, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferecerá a leitura da página de aniversários do Facebook. Toque em **Importar** e a The Machine abrirá a página no navegador dela, rolará até carregar todos os meses e lerá o nome e o aniversário de cada amigo. Ela informa quantos encontrou e quais correspondem a pessoas no seu Graph pelo nome e sobrenome. Nomes que pertencem a mais de uma pessoa são ignorados e listados.

Só **Salvar** guarda os dados na página de cada pessoa: o aniversário e a foto de perfil do Facebook, se a pessoa ainda não tiver uma foto. Um aniversário ou uma foto que você definir ali permanece, e uma foto que a pessoa já tiver nunca será substituída. Nada é escrito no Facebook.

A The Machine nunca lê a página novamente por conta própria. Para isso, toque em **Importar de novo** na tarefa. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e faça login. Depois que você entrar, a página será lida automaticamente. A The Machine nunca faz login por você.

Os amigos que ninguém no seu Graph conhece são contabilizados, com alguns nomes. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de tocar em Salvar: cada um com nome e aniversário, nunca compartilhados com um Fleet de Trabalho. Pessoas com um nome que alguém no seu Graph já tem, ou que alguém que você excluiu permanentemente tinha, são ignoradas. Os lembretes de aniversário continuam aparecendo apenas para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de tocar em **Importar de novo**.

**Assinaturas e testes** lê seus recibos, notas fiscais e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: o custo de cada uma, a próxima data de cobrança e um aviso quando um período de teste termina ou o preço aumenta. Ela lista apenas as assinaturas que consegue identificar com segurança. Se não encontrar nenhuma, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Você não será perguntado novamente sobre uma assinatura mantida, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento, que só será enviado quando você enviar. Entre uma execução e outra, a rotina verifica as assinaturas todos os dias e cria uma tarefa quando um teste ou uma renovação será cobrado nos próximos 7 dias.

Para fazer isso no site, como mudar para um plano gratuito, peça no chat da tarefa. Seu pedido vale como autorização: a The Machine faz isso no navegador dela, e qualquer coisa além do que você pediu fica aguardando sua confirmação (veja [Fazer](do-it.md)).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, mas só quando houver um motivo real. No cartão da rotina, escolha as pessoas que farão parte dela em uma lista curta de pessoas com quem você mesmo conversa, nos dois sentidos, ao longo de vários meses. Remova alguém com ×.

Você só recebe um lembrete quando faz muito mais tempo do que o normal que vocês não conversam e há algo específico para dizer: uma novidade que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda pendente ou uma mensagem que você nunca respondeu.

Novidades com uma data futura, como uma mudança no mês que vem, são verificadas novamente logo depois dessa data, junto com as mensagens mais recentes. A rotina cria uma tarefa com o motivo e uma mensagem curta preparada no lugar onde você costuma conversar com a pessoa, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana e um por pessoa por mês, e não envia nenhum para alguém com quem você conversou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais tempo para lembrar você daquela pessoa, e cada vez o intervalo aumenta.

A rotina nunca envia notificações e continua sendo pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca usa informações de trabalho (o que chegou às suas contas de trabalho ou uma promessa ou fato sobre o trabalho) e, quando possível, prepara a mensagem em uma conversa fora do trabalho.

**Achados de usados** acompanha uma busca em um site de produtos usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca no site com os filtros que quiser, copie o endereço dos resultados e cole depois de tocar em **Adicionar**. Se quiser, inclua filtros com suas próprias palavras, como "abaixo de 300, até 30 km, sem ‘para peças’". Cada busca tem sua própria rotina, então adicione outra para a próxima busca.

A cada 3 horas, a The Machine abre a busca no navegador dela e procura anúncios que ainda não viu. Primeiro, ela verifica o preço, a distância e os termos que você excluiu, usando código simples.

Cada anúncio novo que passar pela verificação é aberto. Sua IA avalia o estado do produto pela foto e pela descrição, e o vendedor pelas avaliações, nota e tempo de existência da conta. Os bons anúncios aparecem em uma única tarefa, cada um com foto, título, preço e uma avaliação em uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novas descobertas aparecem no topo, a quantidade aumenta e você recebe outra notificação, já que boas ofertas acabam rápido. Marque a tarefa como feita e a próxima descoberta inicia uma nova. Uma execução sem bons resultados não muda nada.

A rotina é cuidadosa e econômica: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução com uma pausa entre eles e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação é uma pergunta curta à sua IA com uma foto. Na primeira execução, ela verifica os anúncios mais recentes e marca os demais como vistos. Assim, nas execuções seguintes, ela mostra apenas as novidades.

Se o site pedir para você entrar, mostrar uma verificação de robô ou impedir a leitura, uma tarefa avisará e terá a opção **Abrir** para você ver a página no navegador da The Machine. Entre ou passe pela verificação por conta própria. Na próxima execução, a página será lida novamente. A The Machine nunca faz login nem resolve verificações por você, e nunca entra em contato com vendedores, dá lances ou compra.

**Alterar busca** no cartão da rotina permite usar um novo endereço ou novos filtros. **Mudar quando** define outra frequência, como "a cada 6 horas".

**Recompras** lê as confirmações de pedidos de lojas online no seu e-mail e identifica o que você compra repetidamente, como café, ração ou vitaminas. Quando for provável que você precise comprar algo de novo, ela cria uma tarefa com o produto, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [a página de finalização da compra da loja](shop.md) com o mesmo produto e a mesma quantidade, quando a The Machine consegue confirmar que encontrou o item certo. Se não conseguir, abre a página do produto. Confira o pedido e pague na página da loja. A The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo produto, feitos em intervalos regulares. Por isso, uma compra única ou um intervalo fora do comum não cria uma tarefa. No momento, ela lê lojas que usam Shopify. Sua IA lê apenas e-mails novos de pedidos dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações, e comprar o produto novamente fecha a tarefa aberta.

Enquanto a rotina de um modelo mantiver o texto original do modelo, ela será executada com código próprio, sem usar seu plano de IA (a Limpeza de spam primeiro lista em código os novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando há algum; Manter contato só pergunta sobre uma ou duas pessoas selecionadas). Um nome novo mantém esse comportamento. Depois que você mudar o texto, a rotina será executada como qualquer outra, com base no que você escreveu.

A Limpeza de newsletters e a Limpeza de spam continuam criando uma única tarefa com uma opção para cada e-mail. Uma rotina de Aniversários editada mostra o resultado e, no máximo, um rascunho, não uma tarefa por pessoa. Toque em **Voltar ao modelo**, em **Editar**, para restaurar o texto original.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e mostra o resultado na página Rotinas. Cada resultado informa **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma execução que não funcionou, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam mensagens, respondem, publicam nem alteram nada. Abrem páginas encontradas no que leram ou em uma busca, endereços de páginas comuns e sites conhecidos, nunca um endereço criado para transportar o que leram. Só um modelo altera e-mails, e apenas o que você confirmar na tarefa dele.

Quando o trabalho de uma rotina termina com uma publicação ou mensagem, ela faz tudo até essa etapa e mostra o rascunho, como em **Publicaria no X:**. Depois de uma execução real, você recebe uma tarefa para aprovar o rascunho. Uma execução de teste apenas o mostra.

O nome informa o assunto e onde o resultado será publicado. **Da sua rotina**, abaixo do nome, abre a rotina. O botão indica a etapa, como **Preparar publicação**: ele deixa a publicação pronta, mas não publica nada. Você publica a partir do resultado. Se a The Machine não puder publicar por você, o botão abre a página onde você pode fazer isso.

A tarefa começa na área da conta pela qual será enviada, como Trabalho para a conta da sua empresa no X, para que você nunca precise movê-la.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, escolhidas de acordo com o que a rotina faz. Só as que forem relevantes são lidas por inteiro. O resultado lista as habilidades em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar nada.

Suas rotinas aparecem em **Suas rotinas**, abaixo de todas as sugestões. Um resultado longo é recolhido e mostra uma prévia curta. Toque em **Mostrar mais** ou no resultado para abri-lo.

Cada execução considera o resultado anterior, então pode informar o que mudou desde a última vez.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para as etapas de leitura que se repetem, como quais e-mails ou alterações do GitHub verificar. Nas próximas execuções, essas etapas são feitas primeiro, com código simples. Depois, a IA seleciona o que importa e escreve o resultado, usando menos tokens. Uma receita só lê. Se parar de funcionar, a rotina volta a ler por conta própria e corrige o problema. A receita aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, as execuções perdidas não se acumulam. Apenas a mais recente é executada, uma vez. Cada data é executada uma única vez, mesmo depois de uma reinicialização.

As rotinas são executadas uma de cada vez e aguardam quando há pouco uso disponível no seu plano de IA, como todo trabalho em segundo plano. **Rodar agora** executa a rotina imediatamente. O resultado aparece no cartão quando estiver pronto.

## Alterar ou parar uma rotina

Essas opções estão no menu ⋯ da rotina. **Editar** altera o nome e o que ela faz. O horário e os resultados anteriores permanecem. **Mudar quando** define uma nova frequência com suas próprias palavras, como "todos os dias úteis às 8h". Ambas as opções têm **Salvar** e **Cancelar**. No computador, Esc ou um clique fora da janela também cancela.

Em **Editar**, **Testar** executa o novo texto uma vez e mostra o resultado. A rotina continua como estava até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas. O que não foi executado durante a pausa não será executado depois. **Parar** encerra uma rotina de vez.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e a observação vale para todas as execuções, como "nunca use emojis", a tarefa oferece **Mudar também a rotina**, na própria tarefa e no chat, abaixo da resposta. A opção mostra o que será alterado no texto da rotina, que só muda quando você toca em **Mudar**. **Deixar como está** mantém tudo igual. Uma correção que vale apenas para aquele rascunho não oferece essa opção.

## Avançado: etapas de script

Não é preciso usar scripts: diga com suas próprias palavras o que a rotina deve fazer e sua Machine resolve o resto.

Para quem tem mais experiência, uma rotina também pode executar seus próprios comandos na sua Machine. No menu ⋯, escolha **Avançado: etapas de script**. **Editar** mostra as etapas somente depois que a rotina tiver alguma. **Buscar dados** executa um comando primeiro, na pasta dele (sua pasta pessoal, se o campo estiver vazio), pelo tempo máximo definido em segundos. O que o comando exibe fica disponível para a rotina usar. Se você não escrever instruções, o resultado do comando será o resultado da rotina.

**Verificação** recebe o resultado como entrada depois da execução. Se o comando terminar com um erro, a rotina mostra **Não funcionou** e o que a verificação informou. Um comando de Buscar dados que falhar também mostra o mesmo resultado.

Um comando deve estar em uma única linha e é executado sem um shell: não use pipes nem variáveis. As etapas de script são suas e só podem ser definidas no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e avisam você. Ainda assim, não enviam nem guardam nada. Uma rotina nunca envia nada, então uma etapa de script deve apenas ler.

## Dos seus jobs do OpenClaw

Se você já criou jobs agendados no OpenClaw, sua Machine os lê (nunca os altera) e oferece os que funcionam como rotinas, em **Sugerido**. Cada um foi executado uma vez, então você pode ver um resultado real.

A rotina mantém suas correções ao job e ignora o que ele enviou ou publicou. Se um job executou um script ou leu dados coletados por um job de script, a rotina inclui isso em Buscar dados. **Adicionar** transforma o job em uma rotina. **Não, obrigado** faz com que você não seja perguntado novamente sobre aquele job. Um job que lembrava você de fazer algo aparece em To-dos como uma sugestão de tarefa recorrente.

Antes de adicionar uma sugestão, **Editar** e **Mudar quando**, no menu ⋯, permitem alterá-la como qualquer rotina. **Rodar de novo** executa a rotina com o texto atual para buscar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela só lê, é executada uma vez por toque e substitui o resultado anterior pelo novo.

No máximo três sugestões podem ficar aguardando ao mesmo tempo. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. O job só é desativado quando você toca em **Desativar**, e você pode ativá-lo novamente no OpenClaw. **Manter** deixa os dois em execução.

## Com base no que você faz

Sua Machine também identifica tarefas que você faz regularmente e as oferece como rotinas em **Sugerido**, mesmo sem usar o OpenClaw. Ela procura:

- o mesmo pedido três vezes seguidas ou mais, como "resuma os chamados de suporte em aberto" toda segunda-feira;
- um e-mail que você envia regularmente, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como e-mails da escola e do clube para sua parceira: um resumo semanal para ela evita que você precise encaminhar cada e-mail;
- o mesmo pedido que você responde regularmente, como uma aprovação mensal para a mesma pessoa.

Cada sugestão diz o que a rotina identificou, como "Pedido 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e já foi executada uma vez para você ver um resultado real. Pense em um resumo da equipe, uma preparação para uma reunião semanal, um resumo de suporte ou desenvolvimento, uma atualização dos seus números ou um resumo das newsletters que você recebe.

Ela só sugere rotinas que sejam específicas para você e claramente úteis: um resumo de notícias considera apenas suas próprias newsletters, nunca um resumo genérico. Se nada for adequado, nenhuma sugestão será feita.

A rotina verifica isso no máximo uma vez por dia e traz no máximo uma sugestão nova por semana, sem enviar notificações. **Não, obrigado** impede que aquela sugestão apareça novamente. Encaminhamentos e respostas continuam associados à conta de onde foram enviados, então Trabalho e Pessoal não se misturam. Tudo fica na sua Machine. Uma tarefa que você conclui regularmente aparece como sugestão de tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é um trabalho que sua Machine faz sozinha e mostra para você. Use uma tarefa recorrente para "pagar o aluguel no dia primeiro" e uma rotina para "toda sexta-feira, me diga quais negociações ficaram paradas".
