---
title: Rotinas
area: cards
summary: Trabalho que sua Machine faz sozinha, em uma frequência, como um resumo das suas negociações em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: cd4980d1ae0b0c1e
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9, resuma minhas negociações em aberto" ou "todas as manhãs de dia útil, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Se você não definir um horário, ela será executada às 8h. O horário segue o relógio da sua Machine. Na primeira execução, ela recebe um nome curto.

Ao tocar em **Adicionar**, primeiro é feita uma execução de teste, para você ver o resultado antes de manter a rotina. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina na frequência escolhida, **Mudar** testa outras palavras ou um novo nome, e **Cancelar** descarta a rotina.

## Modelos

Em **Modelos**, na parte inferior de Rotinas, toque em **Adicionar** para ativar uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30 (Limpeza de spam, a cada hora; Achados de usados, a cada 3 horas; Assinaturas e testes, uma vez por mês). O cartão mostra as instruções, como em qualquer rotina, e **Editar** permite mudar as instruções ou o nome.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), uma mensagem acima das suas tarefas informa quantas chegaram e o que a rotina faria, com as opções **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida da mesma forma quando 5 ou mais e-mails foram movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. Se você tocar em **Não, obrigado**, ela não será oferecida novamente. O mesmo vale para um modelo que você já tinha.

A **Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do último dia. Cada uma tem as opções **Manter** e **Cancelar inscrição**. A opção para cancelar inscrição usa o link de um clique da lista ou envia um e-mail de cancelamento do seu endereço, se o envio estiver ativado. Caso contrário, The Machine cancela a inscrição na página da lista, no próprio navegador. Se for preciso fazer login, passar por um captcha ou escolher opções na página, você faz isso: a tarefa informa o motivo e mostra **Abrir página de cancelamento**.

Se você só não quiser tarefas de uma lista, mas quiser continuar recebendo os e-mails, diga "Nada desta lista precisa virar uma tarefa" no chat de uma das newsletters.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails que chegam por um endereço de grupo, como um Google Group, são listados pelo nome de quem escreveu e nunca cancelam sua inscrição no grupo. Quando o remetente não tem uma opção própria para cancelar a inscrição, a tarefa mostra **Cancelar manualmente**.

A **Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Cada e-mail tem as opções **Spam** e **Não é spam**. O Outlook move o spam para a pasta Lixo eletrônico, e o Gmail marca o e-mail como spam. A rotina verifica a cada hora, então o spam geralmente aparece antes de você ver. Enquanto a tarefa estiver aberta, novos e-mails de spam são adicionados a ela.

Uma conta do Gmail conectada em modo somente leitura, como em uma Machine hospedada, não pode mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcar o e-mail no Gmail, e The Machine memoriza o remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Um remetente é considerado desconhecido se você nunca escreveu para ele. Um “Re:” só é considerado parte de uma conversa se estiver em uma sequência de e-mails na qual você escreveu. E-mails que chegam por um endereço de grupo, como um Google Group, são atribuídos a quem escreveu, nunca ao grupo.

Você não será perguntado de novo sobre um remetente que marcou como **Não é spam** nessa caixa de entrada. Se um remetente que você marcou como spam, na tarefa ou na caixa de entrada, voltar a enviar e-mails para essa caixa, ele aparecerá na próxima tarefa como **Já marcado como spam**, com **Spam** selecionado. Basta tocar uma vez para confirmar.

**Spam** move apenas aquele e-mail, nunca o restante da conversa. E-mails que chegam por um grupo ou uma lista de e-mails são avaliados do zero a cada vez. Os e-mails que você mesmo moveu para spam também ajudam a identificar e-mails parecidos.

Nada muda até você confirmar na tarefa ou dizer que sim em [Conversa](talk-live.md). Toque em um remetente para ler o e-mail primeiro: ele continua como não lido e nada muda. Na Limpeza de spam, as imagens da internet não são carregadas, então o remetente não vê que você abriu o e-mail. Você não será perguntado de novo sobre os remetentes que já avaliou. Se não houver newsletters nem spam em um dia, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Depois que você avaliar todos os remetentes, a tarefa informa que foi concluída e mostra **Marcar como feito**.

O **Resumo diário** escolhe, uma vez por dia, as poucas partes de newsletters que valem seu tempo e reúne tudo em uma tarefa. Cada item explica em uma linha por que é relevante para você. Toque nele para ler o e-mail ou use **Abrir no seu e-mail**. A rotina considera apenas newsletters, nunca e-mails de pessoas, recibos ou remetentes dos quais você cancelou a inscrição. Também não inclui e-mails que você já leu. Se nada se destacar, nenhuma tarefa será criada.

Ela aprende o que interessa para você com o que abre, marca com estrela ou arquiva sem ler, além das opções **Mais assim** e **Menos assim** em cada sugestão. Os temas usados pela rotina aparecem no cartão dela, em **Mais de** e **Menos de**. Remova um tema com × ou adicione o seu. Os temas tracejados foram aprendidos pela própria rotina. Um novo resumo substitui o que ainda estiver aberto e nunca envia uma notificação.

Ela lê apenas o remetente, o assunto e o início de cada newsletter nova, e faz uma pergunta curta à sua IA sobre elas, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Depois que você muda as instruções, a rotina passa a funcionar como qualquer outra, seguindo o que você escreveu.

**Aniversários** cria uma tarefa para cada pessoa próxima que faz aniversário naquele dia: pessoas para quem você mesmo escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de felicitação, escrita no lugar onde você costuma conversar com a pessoa, como o chat dela no WhatsApp ou a conversa por e-mail, no idioma dela. A mensagem só é enviada quando você a envia. Se ninguém fizer aniversário naquele dia, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários (eventos de aniversário e calendário de Aniversários do Google, lidos todas as manhãs mesmo quando não estão sincronizados, e o calendário de Aniversários do Outlook), dos seus contatos do Google em uma Machine auto-hospedada e de um campo de data chamado Birthday para uma pessoa no Graph. Se nenhum deles tiver um aniversário, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar uma.

**Importar aniversários do Facebook**: quando Aniversários estiver ativado, uma tarefa oferece a opção de ler a página de aniversários do Facebook. Toque em **Importar** e The Machine abre a página no navegador, rola até carregar todos os meses e lê o nome e o aniversário de cada amigo. Ela mostra quantos encontrou e quem corresponde a pessoas no seu Graph pelo nome e sobrenome. Nomes que pertencem a mais de uma pessoa são ignorados e listados.

Só **Salvar** adiciona os dados à página de cada pessoa: o aniversário e a foto do perfil do Facebook, se ela ainda não tiver uma foto. Um aniversário ou uma foto que você já adicionou permanece, e uma foto que a pessoa já tenha nunca é substituída. Nada é publicado no Facebook.

A rotina não lê os aniversários de novo por conta própria. Para isso, toque em **Importar de novo** na tarefa. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e entre por lá. Depois que você entrar, a rotina lê a página automaticamente. The Machine nunca entra na sua conta por você.

Amigos que não estão no seu Graph são contabilizados, com alguns nomes. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de tocar em Salvar: cada pessoa com seu nome e aniversário, sem compartilhar esses dados com um Fleet de Trabalho. Nomes de pessoas que já estão no seu Graph ou de quem você excluiu permanentemente são ignorados. Os lembretes de aniversário continuam aparecendo apenas para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas de novo, inclusive depois de **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação dos seus e-mails uma vez por mês e reúne suas assinaturas em uma tarefa. Ela mostra o custo de cada uma, a próxima data de cobrança e um aviso quando um teste termina ou o preço aumenta. Só são listadas as assinaturas que a rotina consegue identificar com segurança. Se nada for encontrado, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Você não será perguntado novamente sobre as que mantiver, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento, que só é enviado quando você o envia. Entre as execuções mensais, a rotina verifica tudo diariamente e cria uma tarefa quando um teste ou uma renovação será cobrado nos próximos 7 dias.

Para fazer algo no site da empresa, como mudar para um plano gratuito, peça isso no chat da tarefa. Seu pedido é a autorização: The Machine faz a ação no navegador, e qualquer coisa além do que você pediu aguarda sua confirmação (veja [Fazer](do-it.md)).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, mas só quando há um motivo real. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você mesmo conversa há meses, nos dois sentidos. Remova alguém com ×.

O lembrete só aparece quando faz muito mais tempo do que o normal que vocês não conversam e há algo específico para dizer: uma novidade que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda em aberto ou uma mensagem que você nunca respondeu.

Uma novidade com data futura, como uma mudança no mês que vem, é verificada de novo logo depois dessa data, junto com as mensagens mais recentes da pessoa. Tudo aparece em uma tarefa, com o motivo e uma mensagem curta escrita no lugar onde vocês costumam conversar, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana e um por pessoa por mês, e não envia nenhum para alguém com quem você conversou recentemente. Se você tocar em **Não precisa** em um lembrete, a rotina espera mais tempo antes de lembrar você dessa pessoa. O tempo de espera aumenta a cada vez.

Ela nunca envia notificações e continua sendo pessoal: não é compartilhada com um Fleet de Trabalho, nunca usa informações de trabalho (o que chegou às suas contas de trabalho ou uma promessa ou fato sobre o trabalho) e, quando possível, prepara mensagens em uma conversa fora do trabalho.

**Achados de usados** acompanha uma busca em um site de usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça a busca no site com os filtros que quiser, copie o endereço dos resultados e cole depois de tocar em **Adicionar**. Se quiser, adicione filtros com suas próprias palavras, como “menos de 300, até 30 km, sem ‘para peças’”. Cada busca tem sua própria rotina, então adicione uma nova para a próxima.

A cada 3 horas, a rotina abre a busca no navegador da própria The Machine e procura anúncios que ainda não viu. Primeiro, o preço, a distância e as palavras que você quer excluir são verificados com código simples.

Cada novo anúncio que passa por essa etapa é aberto. Sua IA avalia o estado do produto pela foto e pela descrição, e o vendedor pelas avaliações, pela nota e pelo tempo de existência da conta. Os anúncios que parecem bons são reunidos em uma tarefa, cada um com foto, título, preço e uma avaliação de uma linha. Toque em um deles para abrir o anúncio no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos achados são adicionados no topo, o número de itens aumenta e você recebe outra notificação, porque boas ofertas acabam rápido. Marque a tarefa como feita e o próximo achado inicia uma nova. Se uma execução não encontrar nada bom, nada muda.

A rotina é cuidadosa e econômica: faz uma leitura da busca por execução, abre no máximo 6 anúncios por execução com uma pausa entre eles e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada avaliação é uma pergunta curta à sua IA, com uma foto. Na primeira execução, ela verifica os anúncios mais recentes e considera os demais como vistos, para que as próximas execuções tragam apenas novidades.

Se o site pedir para você entrar, mostrar uma verificação de robô ou impedir a leitura, uma tarefa avisa e mostra **Abrir** para você ver a página no navegador da The Machine. Entre na conta ou passe pela verificação por conta própria. A próxima execução fará uma nova leitura. The Machine nunca entra na sua conta nem resolve verificações por você, e nunca entra em contato com vendedores, dá lances ou compra.

**Alterar busca** no cartão da rotina permite usar um novo endereço ou mudar os filtros. **Mudar quando** permite definir outra frequência, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas on-line nos seus e-mails e percebe o que você compra repetidamente, como café, ração ou vitaminas. Quando é provável que esteja na hora de comprar de novo, a rotina cria uma tarefa com o produto, a loja, o último preço e a data da última compra. **Abrir na loja** leva você à página do produto para comprá-lo por conta própria. Nada é comprado por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo produto em intervalos regulares. Por isso, uma compra única ou um intervalo fora do comum não gera uma tarefa. Por enquanto, ela lê lojas que usam Shopify. Sua IA lê apenas novos e-mails de pedidos dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações. Quando você pede o produto de novo, a tarefa em aberto é encerrada.

Enquanto a rotina de um modelo mantiver as instruções originais, ela funciona com código próprio, sem usar seu plano de IA. A Limpeza de spam, por exemplo, primeiro lista em código os novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA se encontrar algum. Manter contato pergunta apenas sobre uma ou duas pessoas selecionadas. Depois que você muda as instruções, a rotina passa a funcionar como qualquer outra, seguindo o que você escreveu.

A Limpeza de newsletters e a Limpeza de spam continuam gerando a mesma tarefa, com uma opção para cada e-mail. Uma rotina de Aniversários editada mostra o resultado e, no máximo, um rascunho, em vez de criar uma tarefa por pessoa. Toque em **Voltar ao modelo**, em **Editar**, para restaurar as instruções originais.

## O que uma rotina faz

No horário programado, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e exibe o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma falha, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam, respondem, publicam nem alteram nada. Elas abrem páginas encontradas no que leram ou em uma busca, endereços de páginas simples e sites conhecidos, nunca um endereço inventado para transportar o que leram. Só um modelo altera e-mails, e apenas o que você confirmar na tarefa correspondente.

Quando uma rotina termina com uma publicação ou mensagem, ela faz tudo até essa etapa e mostra o rascunho, como em **Publicaria no X:**. Depois de uma execução real, o rascunho aparece como uma tarefa para você aprovar. Uma execução de teste apenas mostra o rascunho.

O nome da rotina diz do que ela trata e onde o resultado será publicado. **Da sua rotina**, logo abaixo, abre a rotina. O botão indica a etapa, como **Preparar publicação**: ele prepara o conteúdo, mas não publica nada. Você publica a partir do resultado. Se The Machine não puder publicar por você, o botão abre a página onde você pode fazer isso.

A tarefa começa na área da conta pela qual será enviada, como Trabalho para a conta da sua empresa no X, então ela nunca pede para você movê-la.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, selecionadas de acordo com o que a rotina faz. Só as habilidades relevantes são lidas por inteiro. O resultado as lista em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar algo.

Suas rotinas ficam em **Suas rotinas**, abaixo das sugestões. Resultados longos são recolhidos em uma prévia curta. Toque em **Mostrar mais** ou no próprio resultado para abri-lo.

Cada execução tem acesso ao resultado anterior, então pode dizer o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para as partes da leitura que se repetem, como quais e-mails ou alterações do GitHub verificar. Nas próximas execuções, essas partes são lidas primeiro com código simples. A IA só seleciona o que importa e escreve o resultado, usando menos tokens. A receita só lê. Se parar de funcionar, a rotina volta a ler por conta própria e corrige a receita. Ela aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estava desligada ou ocupada, as execuções perdidas não se acumulam: só a mais recente é executada, uma vez. Cada data é executada uma vez, mesmo depois de uma reinicialização.

As rotinas são executadas uma por vez e aguardam quando o uso do seu plano de IA está baixo, como todo trabalho em segundo plano. **Rodar agora** executa a rotina imediatamente. O resultado aparece no cartão quando estiver pronto.

## Mudar ou parar uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** muda o nome e o que ela faz. O horário e os resultados anteriores são mantidos. **Mudar quando** permite definir outra frequência com suas próprias palavras, como “todos os dias de semana às 8”. As duas opções têm **Salvar** e **Cancelar**. No computador, Esc ou um clique fora da janela também cancela.

Em **Editar**, **Testar** executa uma vez com as novas instruções e mostra o resultado ali. A rotina continua igual até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas. O que deixar de ser executado durante a pausa não será executado depois. **Parar** encerra uma rotina de vez.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma para adicionar outra.

Quando você toca em **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e a observação vale para todas as execuções, como “nunca use emoji”, a tarefa oferece a opção **Mudar também a rotina**, tanto na própria tarefa quanto no chat, abaixo da resposta. Ela mostra o que mudará nas instruções da rotina, que só serão alteradas quando você tocar em **Mudar**. **Deixar como está** mantém tudo igual. Uma correção que vale só para aquele rascunho não oferece essa opção.

## Avançado: etapas de script

Não precisa de script: diga com suas próprias palavras o que a rotina deve fazer, e sua Machine cuida do resto.

Para quem quer ter mais controle, a rotina também pode executar comandos na sua Machine. No menu ⋯, escolha **Avançado: etapas de script**. **Editar** mostra as etapas somente quando a rotina já tiver alguma. **Buscar dados** executa primeiro um comando, na pasta dele (sua pasta pessoal, se o campo estiver vazio), por no máximo o número de segundos definido. O que o comando exibir fica disponível para a rotina usar. Se não houver instruções, o resultado será o que o comando exibir.

**Verificação** recebe o resultado como entrada depois da execução. Se terminar com um erro, a execução mostra **Não funcionou** e o que a verificação informou. Um comando de Buscar dados que falhar mostra a mesma coisa.

Cada comando deve estar em uma única linha e é executado sem um shell: não use pipes nem variáveis. As etapas de script são suas e só podem ser configuradas no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e avisam que fizeram isso. Mesmo assim, não enviam nem salvam nada. Uma rotina nunca envia nada, então uma etapa de script deve apenas ler.

## Dos seus jobs do OpenClaw

Se você já tinha criado jobs agendados no OpenClaw, sua Machine os lê (nunca os altera) e oferece os que se encaixam como rotinas em **Sugerido**. Cada um foi executado uma vez, então você pode ver um resultado real.

A rotina mantém as correções que você fez no job e exclui o que ele enviou ou publicou. Se um job executava um script ou lia o que um job de script coletava, a rotina inclui isso como Buscar dados. **Adicionar** cria uma rotina, e **Não, obrigado** faz com que aquele job não seja oferecido de novo. Um job que lembrava você de fazer algo aparece como uma oferta de tarefa recorrente em Tarefas.

Antes de adicionar uma sugestão, use **Editar** e **Mudar quando**, no menu ⋯, para alterá-la como qualquer rotina. **Rodar de novo** executa a rotina agora com as instruções atuais, para você ver resultados mais recentes, por exemplo depois de um fim de semana tranquilo. Ela só lê, é executada uma vez por toque e substitui o resultado anterior pelo novo.

No máximo três sugestões ficam aguardando de cada vez. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só será desativada se você tocar em **Desativar**. Você pode ativá-la de novo no OpenClaw. **Manter** deixa as duas em execução.

## Com base no que você faz

Sua Machine também percebe tarefas de trabalho que você faz com frequência e oferece uma rotina em **Sugerido**, mesmo sem OpenClaw. Ela procura por:

- o mesmo pedido feito três vezes seguidas ou mais, como “resuma os chamados de suporte em aberto” toda segunda-feira;
- um e-mail que você envia com frequência, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um sempre para a mesma pessoa, como e-mails da escola e do clube para sua parceira: um resumo semanal poupa você de encaminhá-los;
- a mesma solicitação a que você responde com frequência, como uma aprovação mensal para a mesma pessoa.

Cada sugestão explica o que identificou, como “Pedido feito 4 vezes seguidas” ou “6 e-mails encaminhados para Sam em 3 semanas”, e já foi executada uma vez para você ver um resultado real. Pense em um resumo da equipe, um briefing antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um panorama dos seus números ou um resumo das newsletters que você recebe.

Ela só sugere algo que seja específico para você e claramente útil: um resumo de notícias feito apenas com suas próprias newsletters, nunca um resumo genérico. Se nada se encaixar, não haverá sugestão.

Ela verifica isso no máximo uma vez por dia e apresenta no máximo uma nova sugestão por semana, sem enviar notificações. **Não, obrigado** impede que aquela sugestão apareça novamente. Os encaminhamentos e as respostas permanecem na conta de onde foram enviados, para que Trabalho e Pessoal não se misturem. Tudo fica na sua Machine. Uma tarefa que você conclui com frequência aparece como uma oferta de tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é um trabalho que sua Machine faz sozinha e mostra para você. Use uma tarefa recorrente para “pagar o aluguel no dia primeiro” e uma rotina para “toda sexta-feira, me diga quais negociações ficaram paradas”.
