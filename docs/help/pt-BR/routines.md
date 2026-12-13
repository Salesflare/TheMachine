---
title: Rotinas
area: cards
summary: Trabalho que sua Machine faz sozinha, em horários definidos, como um resumo das negociações em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 536b45578efd6bea
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: “toda segunda-feira às 9h, faça um resumo das minhas negociações em aberto” ou “todas as manhãs de dias úteis, liste os e-mails que ainda preciso responder”. Depois, **Adicionar**.

Se você não indicar um horário, ela será executada às 8h, no horário da sua Machine. Na primeira execução, ela recebe um nome curto.

**Adicionar** primeiro faz um teste para você ver o resultado antes de manter a rotina. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina no horário definido, **Mudar** testa outras palavras ou um novo nome e **Cancelar** remove a rotina.

## Modelos

Em **Modelos**, na parte inferior de Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30. A Limpeza de spam é executada a cada hora, Achados de usados a cada 3 horas, Ligar os pontos e Descobertas uma vez por semana, e Assinaturas e testes uma vez por mês. O cartão mostra as palavras da rotina, como em qualquer outra, e **Editar** permite mudar essas palavras ou o nome.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), uma linha acima das tarefas informa quantas chegaram e o que a rotina faria, com as opções **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida da mesma forma quando 5 ou mais e-mails foram movidos para spam manualmente em uma semana. **Ativar** adiciona a rotina como **Adicionar** faz aqui. **Não, obrigado** significa que ela não será oferecida novamente. Um modelo que você já tinha não é oferecido de novo.

A **Limpeza de newsletters** cria uma tarefa para cada área, profissional e pessoal, com as newsletters do último dia. Cada uma tem a opção **Manter** ou **Cancelar inscrição**. A opção de cancelar inscrição usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento do seu endereço, quando o envio está ativado. Caso contrário, a The Machine cancela a inscrição na página da lista, no próprio navegador. Se a página pedir login, apresentar um captcha ou oferecer opções, você decide. A linha explica o motivo e inclui **Abrir página de cancelamento**.

Se você só não quiser tarefas de uma lista, mas quiser continuar recebendo os e-mails, diga “Nenhuma mensagem desta lista precisa virar tarefa” no chat de uma delas.

Recibos, pedidos e avisos de pagamento são ignorados. E-mails recebidos por um endereço de grupo, como um Grupo do Google, aparecem em nome de quem os escreveu e nunca cancelam sua inscrição no grupo. Se o remetente não tiver uma opção própria de cancelamento, a linha mostra **Cancelar manualmente**.

A **Limpeza de spam** cria uma tarefa para cada área com e-mails de remetentes desconhecidos que parecem spam. Cada e-mail tem a opção **Spam** ou **Não é spam**. O Outlook move o spam para Lixo eletrônico, e o Gmail marca como spam. A rotina verifica os e-mails a cada hora, então geralmente o spam já está lá quando você confere. Novos e-mails de spam são adicionados à mesma tarefa enquanto ela estiver aberta.

Uma conta do Gmail conectada só para leitura, como em uma Machine hospedada, não pode mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcar o e-mail no Gmail, e a The Machine lembra que o remetente é spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Um remetente é desconhecido se você nunca escreveu para ele. Um “Re:” só conta como conversa em um tópico no qual você escreveu. E-mails recebidos por um endereço de grupo, como um Grupo do Google, são associados a quem os escreveu, nunca ao grupo.

Um remetente que você marcou como **Não é spam** não será perguntado novamente nessa caixa de entrada. Se um remetente que você marcou como spam, na tarefa ou na sua caixa de entrada, voltar a enviar e-mails para essa caixa, ele aparecerá na próxima tarefa como **Já marcado como spam**, com **Spam** selecionado. Basta tocar uma vez para confirmar.

**Spam** move apenas aquele e-mail, nunca o restante da conversa. E-mails enviados por um grupo ou uma lista de distribuição são avaliados novamente a cada vez. Os e-mails que você mesmo moveu para spam também ajudam a rotina a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou dizer que sim em [Conversa](talk-live.md). Toque em um remetente para ler o e-mail primeiro: ele continua não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da web não carregam, então o remetente não consegue saber que você abriu o e-mail.

Os remetentes sobre os quais você já decidiu não são perguntados novamente. Se não houver newsletters ou spam em um dia, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Depois que você decidir sobre todos os remetentes, a tarefa informa que foi concluída e mostra **Marcar como concluída**.

O **Resumo diário** seleciona, uma vez por dia e em uma única tarefa, alguns trechos de newsletters que valem seu tempo. Cada um explica em uma linha por que é relevante para você. Toque para ler o e-mail ou use **Abrir no seu e-mail**. A rotina considera apenas newsletters, nunca e-mails de pessoas, recibos ou remetentes cuja inscrição você cancelou, e nunca inclui mensagens que você já leu. Se nada se destacar, nenhuma tarefa será criada.

A rotina aprende com o que você abre, marca com estrela ou arquiva sem ler, e com as opções **Mais assim** e **Menos assim** em cada sugestão. Os temas usados na seleção aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um tema com × ou adicione um seu. Os temas tracejados foram aprendidos pela rotina. Um novo resumo substitui o que estiver aberto e nunca envia uma notificação.

A rotina lê apenas o remetente, o assunto e o início de cada newsletter nova e faz uma pergunta curta à sua IA sobre elas, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Depois que você mudar as palavras da rotina, ela será executada como qualquer outra rotina, usando as palavras que você definiu.

**Aniversários** cria uma tarefa para cada pessoa próxima cujo aniversário é hoje: pessoas para quem você escreve por conta própria, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de aniversário, preparada no lugar em que você costuma conversar com a pessoa, como o chat dela no WhatsApp ou o tópico de e-mail, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver aniversários no dia, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários: eventos de aniversário do Google e o calendário de Aniversários, lidos todas as manhãs mesmo quando não estão sincronizados, e o calendário de Aniversários do Outlook. Também vêm dos seus contatos do Google em uma Machine auto-hospedada e de um campo de data chamado Birthday em uma pessoa no Graph. Se ainda não houver nenhum aniversário, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar uma.

**Importar aniversários do Facebook**: quando Aniversários estiver ativado, uma tarefa oferecerá a opção de ler a página de aniversários do Facebook. Toque em **Importar** e a The Machine abre a página no próprio navegador, rola até todos os meses carregarem e lê o nome e o aniversário de cada amigo. Ela mostra quantos aniversários encontrou e quem corresponde a pessoas no seu Graph pelo nome e sobrenome. Se mais de uma pessoa tiver o mesmo nome, ela será ignorada e listada.

Só **Salvar** adiciona as informações à página de cada pessoa: o aniversário e a foto do perfil do Facebook, se a pessoa ainda não tiver uma foto. Um aniversário ou uma foto que você definir ali será mantido, e uma foto que a pessoa já tiver nunca será substituída. Nada é publicado no Facebook.

A rotina nunca importa os aniversários novamente por conta própria. Para isso, use **Importar de novo** na tarefa. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e faça login ali. Depois que você entrar, a rotina lê a página automaticamente. A The Machine nunca faz login por você.

Os amigos que ninguém no seu Graph conhece são contabilizados, e alguns nomes são exibidos. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de usar Salvar. Cada pessoa é adicionada com o nome e o aniversário, sem compartilhar essas informações com um Fleet de Trabalho. Pessoas cujo nome já está no seu Graph ou que você excluiu permanentemente são ignoradas. Você só recebe lembretes de aniversário de pessoas para quem escreve.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de usar **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma única tarefa. Ela mostra o custo de cada uma, a próxima data de cobrança e um aviso quando um período de teste termina ou o preço aumenta. A rotina lista apenas as assinaturas que consegue identificar com certeza. Se não encontrar nenhuma, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Uma assinatura mantida não será perguntada novamente, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento. O pedido só é enviado quando você envia. Entre uma execução e outra, a rotina verifica as assinaturas diariamente e cria uma tarefa quando um período de teste ou uma renovação será cobrado nos próximos 7 dias.

Para cancelar no site, por exemplo, mudando para um plano gratuito, peça isso no chat da tarefa. Ao pedir, você autoriza a The Machine a fazer isso no navegador. Qualquer ação além do que você pediu aguarda sua confirmação. Consulte [Fazer](do-it.md).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, mas só quando há um motivo real. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você conversa por conta própria, nos dois sentidos, há meses. Ou toque em **Outra pessoa** para buscar qualquer pessoa no seu Graph pelo nome ou endereço. Pressione Enter para adicionar o primeiro resultado e Esc para fechar. Contatos e colegas de trabalho não aparecem nessa lista. Remova alguém com ×.

Você só recebe um lembrete quando faz muito mais tempo do que o normal desde a última conversa e há algo específico para dizer: uma novidade que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda pendente ou uma mensagem que você nunca respondeu.

Se uma novidade tiver uma data futura, como uma mudança no mês que vem, a rotina volta a verificá-la logo depois dessa data, considerando as mensagens mais recentes. A tarefa inclui o motivo e uma mensagem curta preparada no lugar em que você costuma conversar com a pessoa, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana e um por pessoa por mês. Ela não envia lembretes para alguém com quem você conversou recentemente. **Não precisa** faz a rotina esperar mais antes de lembrar você daquela pessoa, e o tempo aumenta a cada vez.

A rotina nunca envia notificações e continua sendo pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca usa informações profissionais (o que chegou às suas contas de trabalho ou uma promessa ou fato sobre o trabalho) e, quando possível, prepara a mensagem em uma conversa fora do trabalho.

**Achados de usados** acompanha uma busca em um site de usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça a busca no site com os filtros que quiser, copie o endereço dos resultados e cole-o depois de **Adicionar**. Se quiser, inclua filtros com suas próprias palavras, como “menos de 300, em até 30 km, sem ‘para peças’”. Cada busca tem sua própria rotina, então adicione outra para fazer uma nova busca.

A cada 3 horas, a rotina abre a busca no navegador da própria The Machine e procura anúncios que ainda não viu. Primeiro, verifica o preço, a distância e as palavras que você excluiu, usando código simples.

Cada anúncio novo que passar pela verificação é aberto. Sua IA avalia o estado do produto pela foto e pela descrição, e o vendedor pelas avaliações, pela classificação e pelo tempo de existência da conta. Os anúncios que parecem bons aparecem em uma única tarefa, cada um com foto, título, preço e uma avaliação em uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos achados aparecem no início da lista, o número de anúncios aumenta e você recebe outra notificação, porque as boas ofertas acabam rápido. Marque a tarefa como concluída para que o próximo achado inicie uma nova tarefa. Se uma execução não encontrar nada bom, nada muda.

A rotina é econômica e respeitosa com os sites: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação é uma pergunta curta à sua IA com uma foto. Na primeira execução, a rotina verifica os anúncios mais recentes e marca os demais como vistos. Assim, as próximas execuções trazem apenas o que for novo.

Se o site pedir que você entre, mostrar uma verificação de robô ou impedir a leitura, uma tarefa avisa, com **Abrir** para ver o site no navegador da The Machine. Faça login ou passe pela verificação você mesmo. Na próxima execução, a rotina tentará ler novamente. A The Machine nunca faz login nem resolve verificações por você e nunca entra em contato com vendedores, dá lances ou compra.

**Alterar busca** no cartão da rotina permite usar outro endereço ou filtros. **Mudar quando** permite escolher outro intervalo, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas on-line na sua caixa de entrada e identifica o que você compra repetidamente, como café, ração ou vitaminas. Quando provavelmente estiver na hora de comprar de novo, a rotina cria uma tarefa com o produto, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [a finalização da compra na loja](shop.md) com o mesmo produto e a mesma quantidade, quando a The Machine consegue confirmar que encontrou o item certo. Caso contrário, abre a página do produto. Confira o pedido e pague na página da loja. A The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo produto feitos em intervalos regulares. Por isso, uma compra isolada ou um intervalo fora do comum não gera uma tarefa. Por enquanto, ela lê lojas que usam o Shopify. Em cada execução, sua IA lê apenas e-mails novos sobre pedidos dessas lojas, com uma pergunta curta. Essas tarefas nunca enviam notificações. Se você pedir o produto novamente, a tarefa aberta será concluída.

**Ligar os pontos** lê seus tópicos recentes lado a lado uma vez por semana, procurando trabalhos que só aparecem quando tópicos diferentes são conectados. Por exemplo, três clientes relatam o mesmo erro e outro tópico tem a solução, ou uma data de família coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana. Cada uma cita as mensagens que conectou e inclui um rascunho ou plano pronto. Informações profissionais e pessoais nunca são misturadas. Se a conexão entre as mensagens for fraca, a data já tiver passado ou uma tarefa já cobrir o assunto, nenhuma tarefa será criada. Tópicos conectados uma vez não são conectados novamente. Se não houver nada claro em uma semana, a rotina mostra **Nada de novo**.

A rotina lê cada tópico uma vez e só volta a lê-lo quando chega uma mensagem nova, então uma semana consome apenas algumas perguntas curtas à sua IA. **Rodar agora** inicia a execução imediatamente. **Testar** em **Editar** mostra o que a rotina criaria, sem criar tarefas.

**Descobertas** pesquisa na web uma vez por semana informações que possam mudar o que você faz: um subsídio ou prazo relacionado ao seu trabalho, uma regra que afete um projeto ou uma ferramenta melhor para resolver um problema nas suas tarefas. A rotina considera seus projetos, tarefas que ficaram abertas por dias, o que aprendeu sobre você e seus interesses no resumo. É comum não encontrar nada relevante. Nesse caso, nenhuma tarefa é criada.

As áreas profissional e pessoal são consideradas separadamente. Cada descoberta gera uma tarefa discreta na área correspondente, com uma breve explicação e links para as fontes. A rotina nunca pesquisa a mesma coisa duas vezes em uma semana nem mostra a mesma página duas vezes. **Não precisa**, com um motivo, ajuda a orientar a rotina, e duas descobertas sobre um mesmo tema fazem com que ela pare de procurá-lo. **Fazer** em uma descoberta só inicia uma leitura e prepara um rascunho. Para se inscrever ou enviar algo, a rotina aguarda sua autorização.

As pesquisas usam apenas palavras simples em inglês, palavras dos temas do seu resumo e o ano atual ou o próximo, como “subsídio de inovação para pequena empresa de software”. Todas as outras palavras são excluídas: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. As palavras que você mudar orientam a pesquisa, mas a rotina continua usando o próprio código, e essas mudanças nunca alteram o que uma pesquisa pode enviar.

As pesquisas usam o serviço de busca na web que sua Machine já tem. Cada execução tem um limite de pesquisas e de uso da IA e para quando atinge esse limite.

Enquanto a rotina de um modelo mantiver as palavras do modelo, ela será executada com o próprio código, sem usar seu plano de IA. A Limpeza de spam primeiro lista, com código, os novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA se encontrar algum. Manter contato só pergunta sobre as uma ou duas pessoas que selecionou. Um novo nome não muda isso. Depois que você mudar as palavras da rotina, ela será executada como qualquer outra rotina, usando as palavras que você definiu.

A Limpeza de newsletters e a Limpeza de spam continuam gerando a mesma tarefa, com uma escolha para cada e-mail. Uma rotina de Aniversários editada mostra o resultado e, no máximo, um rascunho, em vez de criar uma tarefa por pessoa. **Voltar ao modelo** em **Editar** restaura as palavras do modelo.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e mostra o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo**, com o motivo, ou **Não funcionou**, também com o motivo. Uma execução que termina sem resultado conta como uma execução que não funcionou, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam mensagens, respondem, publicam nem mudam nada. Abrem páginas encontradas no conteúdo que leem ou em uma pesquisa, endereços de páginas simples e sites conhecidos, nunca um endereço criado para transmitir o que leram. Só um modelo pode alterar e-mails, e apenas o que você confirmar na tarefa correspondente.

Quando o trabalho de uma rotina termina com uma publicação ou mensagem, ela executa tudo até essa etapa e mostra o rascunho, por exemplo, **Publicaria no X:**. Depois de uma execução real, o rascunho aparece como uma tarefa para você aprovar. Uma execução de teste só o mostra.

O nome da rotina indica o assunto e o destino. **Da sua rotina**, abaixo do nome, abre a rotina. O botão identifica a etapa, como **Preparar publicação**. Ele prepara o conteúdo, mas não publica nada. Você publica pelo resultado. Se a The Machine não puder publicar por você, o botão abre a página em que você pode fazer isso.

A tarefa começa na área da conta usada para enviá-la, como Trabalho para a conta da sua empresa no X. Assim, ela nunca pede que você a mova.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, escolhidas de acordo com o que a rotina faz. Só as habilidades relevantes são lidas por completo. O resultado lista as habilidades em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar nada.

Suas rotinas aparecem em **Suas rotinas**, abaixo de qualquer sugestão. Resultados longos são recolhidos em uma prévia curta. **Mostrar mais** ou tocar no resultado o abre.

Cada execução conhece o resultado anterior, então pode indicar o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para as leituras que se repetem, como quais e-mails ou alterações do GitHub verificar. Nas próximas execuções, essas leituras são feitas primeiro, com código simples. Depois, a IA seleciona o que importa e escreve o resultado, usando menos tokens. A receita só lê. Se ela parar de funcionar, a rotina volta a ler por conta própria e corrige o problema. A receita aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, as execuções perdidas não se acumulam. Só a mais recente é executada, uma vez. Cada data é processada uma vez, mesmo depois de uma reinicialização.

As rotinas são executadas uma de cada vez e aguardam quando o uso do seu plano de IA está baixo, como todo trabalho em segundo plano. **Rodar agora** executa a rotina imediatamente, antes das execuções programadas. Quando estiver pronto, o resultado aparecerá no cartão. Se uma execução travar ou não puder começar naquele dia, ela aparecerá como malsucedida, e a próxima execução tentará novamente.

## Alterar ou parar uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** altera o nome e o que ela faz. O horário e os resultados anteriores são mantidos. **Mudar quando** permite escolher outro intervalo com suas próprias palavras, como “todos os dias úteis às 8h”. As duas opções têm **Salvar** e **Cancelar**. Em um computador, Esc ou um clique fora da janela também cancela.

Em **Editar**, **Testar** executa uma vez as novas instruções e mostra o resultado ali. A rotina continua igual até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas, e as execuções perdidas durante a pausa não são realizadas depois. **Parar** encerra a rotina definitivamente.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma rotina para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e a observação vale para todas as execuções, como “nunca use emojis”, a tarefa oferece **Mudar também a rotina**. Essa opção aparece na tarefa e no chat, abaixo da resposta. Ela mostra o que será alterado nas instruções da rotina, que só mudam quando você toca em **Mudar**. **Deixar como está** mantém tudo igual. Se o ajuste for apenas para aquele rascunho, a opção não aparece.

## Avançado: etapas de script

Não precisa de script. Diga com suas próprias palavras o que a rotina deve fazer, e sua Machine resolve o resto.

Para quem tem mais experiência, uma rotina também pode executar comandos próprios na sua Machine. No menu ⋯, escolha **Avançado: etapas de script**. **Editar** só mostra as etapas quando a rotina já tem alguma. **Buscar dados** executa primeiro um comando, na pasta indicada, ou na sua pasta pessoal se o campo estiver vazio, por até o número de segundos definido. O que o comando exibir fica disponível para a rotina usar. Se não houver instruções, o resultado será o que o comando exibir.

**Verificação** recebe o resultado da rotina como entrada. Se a verificação terminar com um erro, a rotina mostra **Não funcionou** e inclui a mensagem da verificação. Se um comando de Buscar dados falhar, a rotina mostra a mesma mensagem.

Cada comando deve estar em uma única linha e é executado sem um shell. Não use pipes nem variáveis. As etapas de script são suas e só podem ser configuradas no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e avisam você. Mesmo assim, elas não enviam nem guardam nada. Uma rotina nunca envia nada, então uma etapa de script só deve ler.

## Dos seus jobs do OpenClaw

Se você já criou jobs programados no OpenClaw, sua Machine os lê, sem nunca alterá-los, e sugere como rotinas os que forem adequados, em **Sugerido**. Cada job é executado uma vez para que você veja um resultado real.

A rotina mantém as correções que você fez no job e deixa de fora o que ele enviou ou publicou. Se um job executou um script ou leu dados coletados por um script, ele traz esses dados como Buscar dados. **Adicionar** transforma o job em uma rotina. **Não, obrigado** impede que o job seja oferecido novamente. Um job que lembrava você de fazer algo aparece em Tarefas como uma sugestão de tarefa recorrente.

Antes de adicionar uma sugestão, **Editar** e **Mudar quando**, no menu ⋯, permitem alterá-la como qualquer rotina. **Rodar de novo** executa a rotina com as instruções atuais para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela só lê, é executada uma vez por toque e substitui o resultado anterior pelo novo.

No máximo três sugestões ficam disponíveis ao mesmo tempo. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só será desativada quando você tocar em **Desativar**. Você pode ativá-la novamente no OpenClaw. **Manter** deixa as duas rotinas em execução.

## Com base no que você faz

Sua Machine também identifica tarefas que você faz regularmente e as sugere como rotinas em **Sugerido**, mesmo sem usar o OpenClaw. Ela procura:

- o mesmo pedido três ou mais vezes seguidas, como “resuma os tickets de suporte em aberto” toda segunda-feira;
- um e-mail que você envia regularmente, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualizações que chegam toda semana;
- um canal do Slack movimentado em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como e-mails da escola e do clube para seu parceiro ou sua parceira. Um resumo semanal evita que você precise encaminhá-los;
- o mesmo pedido que você responde regularmente, como uma aprovação mensal para a mesma pessoa.

Cada sugestão explica o que identificou, como “Pedido feito 4 vezes seguidas” ou “6 e-mails encaminhados para Sam em 3 semanas”, e já foi executada uma vez para você ver um resultado real. Pense em um resumo para a equipe, uma breve preparação antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um acompanhamento dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere algo que seja específico para você e claramente útil: um resumo de notícias inclui apenas suas próprias newsletters, nunca um resumo genérico. Se nada se encaixar, nenhuma sugestão será criada.

A rotina verifica os dados no máximo uma vez por dia e apresenta no máximo uma nova sugestão por semana, sem enviar notificações. **Não, obrigado** impede que aquela sugestão apareça novamente. Os encaminhamentos e as respostas continuam vinculados à conta de onde foram enviados, então Trabalho e Pessoal não se misturam. Tudo fica na sua Machine. Uma tarefa que você conclui regularmente é sugerida como tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é um trabalho que sua Machine faz por conta própria e mostra para você. Use uma tarefa recorrente para “pagar o aluguel no dia primeiro” e uma rotina para “toda sexta-feira, me diga quais negociações ficaram paradas”.
