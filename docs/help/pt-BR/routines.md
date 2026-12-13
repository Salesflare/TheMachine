---
title: Rotinas
area: cards
summary: Trabalho que sua Machine faz sozinha, em um ritmo definido, como um resumo das suas negociações em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: a1715788e2c97eb0
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, faça um resumo das minhas negociações em aberto" ou "todas as manhãs de dias úteis, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Sem um horário definido, ela roda às 8h. O horário segue o relógio da sua Machine. Na primeira execução, ela recebe um nome curto.

Ao tocar em **Adicionar**, a rotina é testada primeiro para você ver o resultado antes de mantê-la. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina no ritmo definido, **Mudar** testa outras palavras ou um novo nome, e **Cancelar** a exclui.

## Modelos

Em **Modelos**, na parte de baixo de Rotinas, **Adicionar** ativa uma rotina pronta. Ela roda uma vez na hora e, depois, todas as manhãs às 7h30 (Limpeza de spam roda a cada hora, Achados de usados a cada 3 horas, Ligar os pontos e Descobertas uma vez por semana, e Assinaturas e testes uma vez por mês). O cartão mostra as palavras usadas, como em qualquer rotina. **Editar** permite mudar essas palavras ou o nome.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), aparece uma linha acima das suas tarefas informando quantas chegaram e o que a rotina faria, com **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida da mesma forma quando 5 ou mais e-mails foram movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina como **Adicionar** faz aqui. **Não, obrigado** significa que ela não será oferecida de novo. Um modelo que você já teve também não volta a ser oferecido.

**Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do último dia, cada uma com **Manter** ou **Cancelar inscrição**. Para cancelar a inscrição, a rotina usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento do seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela sua inscrição na página da lista, usando o próprio navegador. Se for preciso fazer login, resolver um captcha ou escolher uma opção, você precisa cuidar disso. A linha explica o motivo e mostra **Abrir página de cancelamento**.

Se você só quer evitar tarefas de uma lista, mas continuar recebendo os e-mails dela, diga "Nenhuma mensagem desta lista precisa virar tarefa" no chat de um desses e-mails.

Recibos, pedidos e avisos de pagamento são ignorados. E-mails recebidos por um endereço de grupo, como um Google Group, aparecem em nome de quem os escreveu e nunca cancelam sua inscrição no grupo. Se o remetente não tiver uma opção própria para cancelar a inscrição, a linha mostra **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Cada um tem a opção **Spam** ou **Não é spam**. O Outlook move o spam para Lixo Eletrônico e o Gmail marca como spam. A rotina verifica os e-mails a cada hora, então o spam costuma aparecer antes de você chegar até ele. Novos e-mails de spam são adicionados à mesma tarefa enquanto ela estiver aberta.

Uma conta do Gmail conectada em modo somente leitura, como em uma Machine hospedada, não pode mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcar o e-mail como spam no Gmail, e a The Machine passa a lembrar que o remetente é spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Remetente desconhecido significa que você nunca escreveu para a pessoa. Uma resposta com “Re:” só é considerada uma conversa se você tiver escrito na conversa. E-mails recebidos por um endereço de grupo, como um Google Group, são associados a quem os escreveu, nunca ao grupo.

Não perguntamos de novo sobre um remetente que você marcou como **Não é spam** nessa caixa de entrada. Se um remetente que você marcou como spam, na tarefa ou na caixa de entrada, voltar a enviar um e-mail para essa caixa, ele aparecerá na próxima tarefa como **Já marcado como spam**, com **Spam** selecionado. Um toque confirma.

**Spam** move somente aquele e-mail, nunca o restante da conversa. E-mails enviados por um grupo ou uma lista de e-mails são analisados do zero todas as vezes. Os e-mails que você mesmo moveu para spam também ajudam a rotina a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou responder que sim em [Conversa](talk-live.md). Toque em um remetente para ler o e-mail primeiro: ele continua como não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da web não carregam, então o remetente não consegue ver que o e-mail foi aberto.

Não perguntamos de novo sobre remetentes que você já avaliou. Se não houver newsletters ou spam em um dia, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Quando você avaliar todos os remetentes, a tarefa informa que foi concluída e mostra **Marcar como concluída**.

**Resumo diário** escolhe, uma vez por dia, as poucas partes de newsletters que valem seu tempo e reúne tudo em uma tarefa. Cada item explica em uma linha por que é relevante para você. Toque no item para ler o e-mail ou use **Abrir no seu e-mail**. A seleção inclui só newsletters. Nunca inclui e-mails de pessoas, recibos, remetentes de quem você cancelou a inscrição ou mensagens que já leu. Se nada se destacar, nenhuma tarefa será criada.

A rotina aprende o que interessa para você com o que abre, marca com estrela ou arquiva sem ler, e com as opções **Mais assim** e **Menos assim** de cada item. Os temas selecionados aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um tema com × ou adicione o seu. Os temas com linha pontilhada foram aprendidos pela rotina. Um novo resumo substitui o que estiver aberto e nunca envia uma notificação.

A rotina lê somente o remetente, o assunto e o início de cada newsletter nova, e faz uma pergunta curta por dia à sua IA sobre elas, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Depois que você mudar as palavras da rotina, ela passa a rodar com essas palavras, como qualquer outra rotina.

**Aniversários** cria uma tarefa para cada contato próximo que faz aniversário hoje: pessoas para quem você mesmo escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de felicitação, preparada no lugar onde você costuma conversar com a pessoa, como o chat dela no WhatsApp ou uma conversa por e-mail, no idioma dela. A mensagem só é enviada quando você envia. Se ninguém fizer aniversário naquele dia, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários (eventos de aniversário e o calendário Aniversários do Google, lidos todas as manhãs mesmo quando não estão sincronizados, e o calendário Aniversários do Outlook), dos seus contatos do Google em uma Machine auto-hospedada e de um campo de data chamado Birthday na página de uma pessoa no Graph. Se nenhum deles tiver um aniversário, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar uma.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferece a opção de ler a página de aniversários do Facebook. Toque em **Importar** e a The Machine abre a página no próprio navegador, rola até carregar todos os meses e lê o nome e a data de aniversário de cada amigo. Ela mostra quantos aniversários encontrou e quem corresponde a pessoas no seu Graph, comparando nome e sobrenome. Se mais de uma pessoa tiver o mesmo nome, ela será ignorada e listada.

Somente **Salvar** salva os dados na página de cada pessoa: a data de aniversário e a foto do perfil do Facebook, se a pessoa ainda não tiver uma foto. Uma data de aniversário ou foto que você definir ali será mantida. Uma foto que a pessoa já tenha nunca será substituída. Nada é escrito no Facebook.

A rotina nunca lê os dados de novo sozinha. Para fazer isso, toque em **Importar de novo** na tarefa. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e faça login. Depois disso, a rotina lê a página sozinha. A The Machine nunca faz login por você.

A rotina conta os amigos que não estão no seu Graph e mostra alguns nomes. **Adicionar … como contatos pessoais** adiciona todos de uma vez, também depois de salvar. Cada contato terá nome e data de aniversário, e nunca será compartilhado com um Fleet de Trabalho. A rotina ignora nomes que já estejam no seu Graph ou de pessoas que você excluiu permanentemente. Os lembretes de aniversário continuam sendo enviados somente para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: o custo de cada uma, a próxima data de cobrança e um aviso quando um teste termina ou o preço aumenta. A rotina só lista assinaturas que consegue identificar com segurança. Se não encontrar nenhuma, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. A rotina não pergunta de novo sobre uma assinatura mantida, a menos que o preço mude. **Cancelar** abre a página de cancelamento ou prepara um rascunho pedindo o cancelamento, que só será enviado quando você enviar. Entre as execuções mensais, a rotina verifica tudo diariamente e cria uma tarefa quando um teste ou uma renovação será cobrado nos próximos 7 dias.

Para concluir a ação no site, como mudar para um plano gratuito, peça isso no chat da tarefa. Seu pedido vale como autorização: a The Machine realiza a ação no próprio navegador. Qualquer coisa além do que você pediu aguarda sua confirmação (consulte [Fazer](do-it.md)).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, mas só quando há um motivo real. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você conversa diretamente, nos dois sentidos, ao longo de vários meses. Remova alguém com ×.

A rotina só envia um lembrete quando você não conversa com a pessoa há muito mais tempo que o normal e há algo específico a dizer: novidades que ela compartilhou, inclusive no resumo da página dela, uma promessa ainda pendente ou uma mensagem que você nunca respondeu.

Se uma novidade tiver uma data futura, como uma mudança no mês que vem, a rotina verifica de novo logo depois dessa data, levando em conta as mensagens mais recentes da pessoa. Ela cria uma tarefa com o motivo e uma mensagem curta, preparada no lugar onde você costuma conversar com a pessoa, no idioma dela. A mensagem só é enviada quando você envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana, um por pessoa por mês, e nenhum para alguém com quem você conversou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais antes de lembrar você sobre aquela pessoa. O tempo de espera aumenta a cada vez.

A rotina nunca envia notificações e é sempre Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca usa informações de trabalho (o que chegou às suas contas de trabalho, ou uma promessa ou fato relacionado ao trabalho) e prepara mensagens em uma conversa fora do trabalho, quando houver uma.

**Achados de usados** acompanha uma busca em um site de produtos usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca no site com os filtros que quiser, copie o endereço dos resultados e cole depois de tocar em **Adicionar**. Se quiser, adicione filtros com suas próprias palavras, como “abaixo de 300, até 30 km, sem ‘para retirar peças’”. Cada busca é uma rotina própria. Para criar outra, adicione-a novamente.

A cada 3 horas, a rotina abre a busca no navegador da própria The Machine e procura anúncios que ainda não viu. Primeiro, ela verifica o preço, a distância e as palavras que você quer excluir, usando código simples.

A rotina abre cada anúncio novo que passar pelos filtros. Sua IA avalia o estado do produto pela foto e pela descrição, e o vendedor pelas avaliações, nota e tempo de existência da conta. Os bons anúncios aparecem em uma única tarefa, cada um com foto, título, preço e uma avaliação em uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos achados são adicionados no topo, o total aumenta e você recebe outra notificação, porque boas ofertas acabam rápido. Marque a tarefa como concluída para que o próximo achado comece uma nova. Uma execução sem bons achados não muda nada.

A rotina age com cuidado e mantém os custos baixos: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação é uma pergunta curta para sua IA, com uma foto. Na primeira execução, ela verifica os anúncios mais recentes e considera os demais como vistos. Assim, nas próximas execuções, mostra somente o que for novo.

Se o site pedir para você entrar, mostrar uma verificação de robô ou bloquear a leitura, uma tarefa avisa você e mostra **Abrir** para ver a página no navegador da The Machine. Entre ou passe pela verificação você mesmo. Na próxima execução, a rotina tenta ler a página de novo. A The Machine nunca faz login nem resolve verificações por você, e nunca entra em contato com vendedores, faz lances ou compra.

**Alterar busca** no cartão da rotina permite usar um novo endereço ou filtros. **Mudar quando** permite definir outro ritmo, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas on-line na sua caixa de entrada e identifica itens que você compra repetidamente, como café, ração ou vitaminas. Quando estiver na hora provável de comprar um item de novo, a rotina cria uma tarefa com o item, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [a finalização da compra na loja](shop.md) com o mesmo item e quantidade, quando a The Machine consegue confirmar que encontrou o produto certo. Se não conseguir, abre a página do item. Confira o pedido e pague na página da loja. A The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo item em intervalos regulares. Por isso, uma compra isolada ou um intervalo incomum não cria uma tarefa. Por enquanto, ela lê lojas que usam Shopify. Sua IA só lê e-mails novos de pedidos dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações. Quando você faz um novo pedido do item, a tarefa aberta é concluída.

**Ligar os pontos** lê suas conversas recentes lado a lado uma vez por semana, procurando trabalhos que só aparecem quando você combina informações de conversas separadas. Por exemplo, três clientes relatam o mesmo bug e outra conversa tem a correção, ou uma data de família coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana, cada uma com as mensagens relacionadas e um rascunho ou plano pronto. Trabalho e Pessoal nunca se misturam. Se a relação entre as informações for fraca, a data já tiver passado ou o assunto já estiver em uma tarefa, nenhuma tarefa será criada. A rotina também não relaciona de novo conversas que já analisou juntas. Se não houver nada claro naquela semana, ela mostra **Nada de novo**.

A rotina lê cada conversa uma vez e só volta a lê-la quando chega uma mensagem nova. Assim, cada semana custa apenas algumas perguntas curtas à sua IA. **Rodar agora** inicia a rotina na hora. **Testar** em **Editar** mostra o que ela criaria, sem criar tarefas.

**Descobertas** pesquisa na web uma vez por semana coisas que podem mudar o que você faz: uma bolsa ou um prazo que se encaixa no seu trabalho, uma regra que afeta um projeto ou uma ferramenta melhor para resolver um problema nas suas tarefas. A rotina usa informações dos seus projetos, das tarefas abertas há dias, do que aprendeu sobre você e dos seus interesses no resumo. É comum não encontrar nada. Nesse caso, nenhuma tarefa será criada.

Trabalho e Pessoal são analisados separadamente. Cada achado aparece como uma tarefa discreta, com uma explicação curta e links para as fontes. A rotina nunca pesquisa a mesma coisa duas vezes na mesma semana nem mostra a mesma página duas vezes. **Não precisa**, com um motivo, orienta o que ela pesquisa. Se você marcar duas descobertas sobre o mesmo tema, a rotina para de procurar esse tema. **Fazer** em um achado só lê informações e prepara um rascunho. Para se inscrever ou enviar algo, ela espera sua autorização.

O texto enviado na busca consiste somente em palavras simples em inglês, palavras dos temas do seu resumo e este ano ou o próximo, como “small software firm innovation grant”. Todas as outras palavras são excluídas: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. As palavras que você mudar orientam o que a rotina pesquisa, mas ela continua usando o próprio código. Essas palavras nunca mudam o que uma busca pode enviar.

As buscas são feitas pelo serviço de busca na web que sua Machine já usa. Cada execução tem um limite de buscas e de uso da IA, e para quando atinge esse limite.

Enquanto a rotina de um modelo mantiver as palavras do modelo, ela usa o próprio código, sem seu plano de IA. A Limpeza de spam lista primeiro, usando código, os novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando há algum. Manter contato só pergunta sobre uma ou duas pessoas escolhidas pela rotina. Se você mudar as palavras, a rotina passa a funcionar com elas, como qualquer outra rotina.

A Limpeza de newsletters e a Limpeza de spam continuam criando uma única tarefa com uma opção para cada e-mail. Uma rotina de Aniversários editada mostra o resultado e, no máximo, um rascunho, em vez de criar uma tarefa por pessoa. **Voltar ao modelo** em **Editar** restaura as palavras do modelo.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e coloca o resultado na página de Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma que não funcionou, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam mensagens, respondem, publicam nem alteram nada. Abrem páginas que encontraram no que leram ou em uma busca, endereços simples de páginas e sites conhecidos. Nunca abrem um endereço criado para carregar o que leram. Somente um modelo pode alterar e-mails, e só o que você confirmar na tarefa.

Quando o trabalho de uma rotina termina com uma publicação ou mensagem, ela faz tudo até essa etapa e mostra o rascunho, como em **Publicaria no X:**. Depois de uma execução real, você recebe o rascunho como tarefa para aprovar. Uma execução de teste apenas mostra o rascunho.

O nome da tarefa indica o assunto e onde ela será publicada. Em **Da sua rotina**, abaixo do nome, você pode abrir a rotina. O botão indica a etapa, como **Preparar publicação**: ele deixa a publicação pronta, mas não publica nada. Você publica pelo resultado. Se a The Machine não puder publicar por você, o botão abre a página onde você pode fazer isso.

A tarefa começa na área da conta de onde será enviada, como Trabalho para a conta da sua empresa no X, então ela nunca pede que você a mova.

Uma execução pode usar suas [habilidades](skills.md) ativadas, escolhidas de acordo com o que a rotina faz. Ela lê por inteiro somente as habilidades relevantes. O resultado lista essas habilidades em **Usado:**. Uma habilidade nunca faz uma rotina enviar ou alterar algo.

Suas rotinas aparecem em **Suas rotinas**, abaixo das sugestões. Resultados longos são recolhidos em uma prévia curta. Toque em **Mostrar mais** ou no resultado para abri-lo.

Cada execução sabe qual foi o último resultado e pode dizer o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para a parte da leitura que se repete, como quais e-mails ou alterações no GitHub verificar. Nas próximas execuções, ela começa lendo essas informações usando código simples. A IA só escolhe o que importa e escreve o resultado, usando menos tokens. A receita só lê. Se parar de funcionar, a rotina lê as informações por conta própria e corrige a receita. Ela aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, as execuções perdidas não se acumulam: só a mais recente roda, uma vez. Cada data tem uma única execução, mesmo depois de reiniciar.

As rotinas rodam uma de cada vez e aguardam quando o uso do seu plano de IA está baixo, como todo trabalho em segundo plano. **Rodar agora** inicia a rotina na hora, antes das execuções programadas. Quando estiver pronto, o resultado aparecerá no cartão. Se uma execução travar ou não puder começar naquele dia, aparecerá como não funcionou, e a próxima execução tentará de novo.

## Alterar ou parar uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** muda o nome e o que ela faz. O horário das execuções e os resultados anteriores são mantidos. **Mudar quando** permite definir um novo ritmo com suas próprias palavras, como "todos os dias úteis às 8h". As duas opções têm **Salvar** e **Cancelar**. No computador, Esc ou um clique fora da janela também cancela.

Em **Editar**, **Testar** executa as novas instruções uma vez e mostra o resultado ali. A rotina continua igual até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas. O que deixou de ser executado durante a pausa não roda depois. **Parar** encerra uma rotina permanentemente.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma rotina para adicionar outra.

Quando você usa **Pedir mudanças** em uma tarefa da rotina ou escreve no chat dela e sua observação vale para todas as execuções, como "nunca use emoji", a tarefa oferece **Mudar também a rotina**. Essa opção aparece na tarefa e no chat, abaixo da resposta. A rotina mostra o que mudaria nas instruções e só é alterada quando você toca em **Mudar**. **Deixar como está** mantém tudo igual. Uma correção que vale somente para aquele rascunho não oferece essa opção.

## Avançado: etapas de script

Não precisa de script: diga com suas próprias palavras o que a rotina deve fazer e sua Machine cuida do resto.

Para usuários avançados, uma rotina também pode executar comandos próprios na sua Machine. No menu ⋯, escolha **Avançado: etapas de script**. **Editar** só mostra os comandos quando a rotina já tem algum. **Buscar dados** executa um comando primeiro, na pasta dele (sua pasta pessoal, se nenhuma for definida), pelo tempo indicado em segundos, no máximo. O que o comando mostrar é enviado à execução para ser usado. Se não houver instruções, o resultado é o que o comando mostrar.

**Verificação** recebe o resultado como entrada depois da execução. Se o comando terminar com um erro, a execução mostra **Não funcionou** e o que a verificação informou. Se um comando de Buscar dados falhar, acontece o mesmo.

Um comando deve estar em uma única linha e é executado sem um shell: não use pipes nem variáveis. Você define as etapas de script no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e informam isso. Mesmo assim, não enviam nem mantêm nada. Uma rotina nunca envia nada, então uma etapa de script deve apenas ler.

## Dos seus jobs do OpenClaw

Se você já criou jobs programados no OpenClaw, sua Machine os lê, mas nunca os altera, e oferece os que se encaixam como rotinas em **Sugerido**. Cada um foi executado uma vez, então você pode ver um resultado real.

A rotina mantém as correções que você fez no job e exclui o que ele enviou ou publicou. Se o job executou um script ou leu dados coletados por um job de script, ele os inclui como Buscar dados. **Adicionar** cria uma rotina. **Não, obrigado** não pergunta de novo sobre aquele job. Se um job lembrava você de fazer algo, em vez disso, ele aparece em Tarefas como uma oferta de tarefa recorrente.

Antes de adicionar uma sugestão, **Editar** e **Mudar quando**, no menu ⋯, permitem alterá-la como qualquer outra rotina. **Rodar de novo** executa a rotina com as instruções atuais para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela só lê, executa uma vez por toque e substitui o resultado anterior pelo novo.

No máximo três sugestões ficam disponíveis ao mesmo tempo. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só é desativada quando você toca em **Desativar**. Você pode ativá-la de novo no OpenClaw. **Manter** deixa os dois jobs em execução.

## Com base no que você faz

Sua Machine também percebe tarefas que você faz com frequência e oferece uma rotina em **Sugerido**, mesmo que você não use o OpenClaw. Ela procura:

- o mesmo pedido três vezes seguidas ou mais, como "faça um resumo dos chamados de suporte em aberto" toda segunda-feira;
- um e-mail que você envia com frequência, como um relatório semanal para a equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como mensagens da escola e do clube para sua parceira: um resumo semanal poupa o trabalho de encaminhar cada mensagem;
- o mesmo pedido ao qual você responde com frequência, como uma aprovação mensal para a mesma pessoa.

Cada sugestão explica o que percebeu, como "Pedido 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e já foi executada uma vez para você ver um resultado real. Pense em um resumo da equipe, uma pauta antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um acompanhamento dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere algo específico para você e claramente útil, como um resumo de notícias feito somente com as suas newsletters, nunca um resumo genérico. Se nada se encaixar, nenhuma sugestão será criada.

A rotina verifica no máximo uma vez por dia e apresenta no máximo uma sugestão nova por semana, sem enviar notificações. **Não, obrigado** impede que ela mostre a mesma sugestão de novo. Mensagens encaminhadas e respostas ficam na conta de onde foram enviadas, então Trabalho e Pessoal não se misturam. Tudo fica na sua Machine. Uma tarefa que você conclui com frequência aparece como uma oferta de tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é um trabalho que sua Machine faz sozinha e mostra para você. Use uma tarefa recorrente para "pagar o aluguel no primeiro dia do mês" e uma rotina para "toda sexta-feira, me diga quais negociações esfriaram".
