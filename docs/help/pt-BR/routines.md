---
title: Rotinas
area: cards
summary: Tarefas que sua Machine faz sozinha, em uma frequência definida, como um resumo das suas oportunidades abertas toda segunda-feira. Ela só lê.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: e2ba7f2d13f62b18
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga, em uma linha, o que ela deve fazer e quando: "toda segunda-feira às 9h, resuma minhas oportunidades abertas" ou "toda manhã dos dias úteis, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Se você não definir um horário, ela será executada às 8h, de acordo com o relógio da sua Machine. Na primeira execução, ela recebe um nome curto.

Ao tocar em **Adicionar**, a rotina é testada primeiro, para você ver o resultado antes de mantê-la. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina na frequência definida, **Mudar** testa outras palavras ou um novo nome e **Cancelar** a remove.

## Modelos

Em **Modelos**, no fim da seção Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30. A Limpeza de spam é executada a cada hora, Achados de usados a cada 3 horas e Assinaturas e testes uma vez por mês. O cartão mostra as instruções da rotina, e **Editar** permite alterá-las ou mudar o nome.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada, ou seja, 25 ou mais em uma semana, de pelo menos 5 remetentes, uma linha acima das suas tarefas informa quantas chegaram e o que a rotina faria. Ela inclui **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida da mesma forma quando 5 ou mais e-mails foram movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. Se você tocar em **Não, obrigado**, ela não será oferecida de novo. Isso também vale para um modelo que você já tinha.

**Limpeza de newsletters** cria uma tarefa para cada área, Trabalho e Pessoal, com as newsletters do último dia. Cada e-mail tem as opções **Manter** ou **Cancelar inscrição**. Para cancelar a inscrição, a rotina usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento do seu endereço, se o envio estiver ativado. Caso contrário, The Machine cancela a inscrição na página da lista, no próprio navegador. Se for necessário fazer login, passar por um captcha ou escolher opções na página, você precisa cuidar disso. A linha explica o motivo e inclui **Abrir página de cancelamento**.

Se você só quer evitar tarefas de uma lista e manter os e-mails dela, diga "Nenhuma mensagem desta lista precisa virar tarefa" no chat de uma das mensagens.

Recibos, pedidos e avisos de pagamento são ignorados. E-mails recebidos por um endereço de grupo, como um Google Group, aparecem com o nome de quem os escreveu e nunca cancelam sua inscrição no grupo. Se o remetente não tiver uma opção própria de cancelamento, a linha mostra **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa para cada área com e-mails de remetentes desconhecidos que parecem ser spam. Cada e-mail tem as opções **Spam** ou **Não é spam**. O Outlook move mensagens para a pasta de lixo eletrônico, e o Gmail marca as mensagens como spam. A rotina verifica a caixa de entrada a cada hora, então o spam costuma aparecer antes de você chegar até ele. Enquanto a tarefa estiver aberta, novas mensagens de spam serão adicionadas a ela.

Uma conta do Gmail conectada somente para leitura, como em uma Machine hospedada, não pode mover mensagens para spam. Nesse caso, **Spam** mostra um link para marcar a mensagem como spam no Gmail, e The Machine memoriza o remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Um remetente é desconhecido se você nunca escreveu para ele. Um "Re:" só é considerado uma conversa se você escreveu na conversa. Se uma mensagem de alguém que você marcou como spam, na tarefa ou na sua caixa de entrada, chegar de novo, ela aparecerá na próxima tarefa com a indicação **Já marcado como spam**. As mensagens que você mesmo moveu para spam também ajudam a rotina a identificar e-mails parecidos.

Nada muda até você confirmar na tarefa. Toque no remetente para ler o e-mail antes: ele continua como não lido e nada muda. Na Limpeza de spam, as imagens da internet não são carregadas, para que o remetente não saiba que você abriu a mensagem. Você não será consultado de novo sobre remetentes cuja classificação já decidiu. Se não houver newsletters nem spam em um dia, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Depois que você decidir sobre todos os remetentes, a tarefa informa que foi concluída e mostra **Marcar como feito**.

**Resumo diário** escolhe, uma vez por dia, as poucas newsletters que valem seu tempo e as reúne em uma tarefa. Cada uma explica em uma linha por que é relevante para você. Toque em uma para ler o e-mail ou use **Abrir no seu e-mail**. A rotina inclui apenas newsletters, nunca e-mails de pessoas, recibos ou remetentes cuja inscrição você cancelou. Também não inclui e-mails que você já leu. Se nada se destacar, nenhuma tarefa será criada.

A rotina aprende com o que você abre, marca com estrela ou arquiva sem ler, e com as opções **Mais assim** e **Menos assim** em cada sugestão. Os assuntos que ela seleciona aparecem no cartão da rotina, em **Mais de** e **Menos de**. Toque em × para remover um assunto ou adicione o seu. Os assuntos com linha tracejada foram identificados pela rotina. Um novo resumo substitui o que estiver aberto, e a rotina nunca envia notificações.

A rotina lê apenas o remetente, o assunto e o início de cada newsletter nova, e faz uma pergunta curta à sua IA sobre elas, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Depois que você alterar as instruções, a rotina será executada como qualquer outra, usando as instruções que você definiu.

**Aniversários** cria uma tarefa para cada pessoa próxima cujo aniversário é hoje: pessoas para quem você escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de aniversário, preparada no lugar em que você costuma conversar com a pessoa, como no chat do WhatsApp ou na conversa por e-mail, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver aniversários no dia, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários: eventos de aniversário e o calendário de aniversários do Google, lidos todas as manhãs mesmo quando não estão sincronizados, e o calendário de aniversários do Outlook. Também podem vir dos seus contatos do Google, em uma Machine hospedada por você, e de um campo de data chamado Birthday para uma pessoa no Graph. Se ainda não houver aniversários em nenhuma dessas fontes, o resultado informa **Ainda não há informações de aniversário** e explica como adicioná-las.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativada, uma tarefa oferecerá a leitura da página de aniversários do Facebook. Toque em **Importar** e The Machine abrirá a página no próprio navegador, rolará até todos os meses carregarem e lerá o nome e a data de aniversário de cada amigo. Ela mostrará quantos aniversários encontrou e quem corresponde a pessoas no seu Graph pelo nome e sobrenome. Nomes que pertencem a mais de uma pessoa serão ignorados e listados.

Só **Salvar** guarda as informações na página de cada pessoa: o aniversário e a foto do perfil do Facebook, caso a pessoa ainda não tenha uma foto. Um aniversário ou uma foto que você definir ali será mantido, e uma foto que a pessoa já tiver nunca será substituída. Nada é escrito no Facebook.

A rotina não lê os aniversários de novo automaticamente. Para isso, toque em **Importar de novo** na tarefa. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e faça login. Depois que você entrar, a página será lida automaticamente. The Machine nunca entra na sua conta por você.

A rotina conta os amigos que não estão no seu Graph e mostra alguns nomes. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de tocar em Salvar: cada contato terá nome e aniversário e nunca será compartilhado com um Fleet de Trabalho. Um nome que já esteja no seu Graph, ou que tenha pertencido a alguém que você excluiu permanentemente, será ignorado. Você só recebe lembretes de aniversário de pessoas para quem escreve.

A opção **Desfazer** na tarefa remove exatamente essas pessoas, mesmo depois de **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa. Ela mostra o custo de cada uma, a próxima data de cobrança e um aviso se um período de teste estiver terminando ou se o preço aumentar. Só são listadas as assinaturas identificadas com segurança. Se nada for encontrado, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Você não será consultado de novo sobre uma assinatura mantida, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou prepara um rascunho pedindo o cancelamento. A mensagem só é enviada quando você a envia. Entre as execuções mensais, a rotina verifica as assinaturas todos os dias e cria uma tarefa quando um período de teste ou uma renovação for cobrado nos próximos 7 dias.

Para concluir uma ação no site da assinatura, como mudar para um plano gratuito, peça isso no chat da tarefa. O pedido vale como sua autorização: The Machine faz a ação no navegador e pede sua confirmação para qualquer coisa além do que você solicitou. Consulte [Fazer](do-it.md).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, mas só quando há um motivo concreto. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você conversa diretamente, nos dois sentidos, há vários meses. Toque em × para remover alguém.

Você só recebe um lembrete quando faz muito mais tempo do que o normal desde a última conversa e há algo específico para dizer: novidades que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda em aberto ou uma mensagem que você nunca respondeu.

Uma novidade com uma data futura, como uma mudança no mês que vem, será verificada de novo logo depois dessa data, com as mensagens mais recentes da pessoa. A rotina cria uma tarefa com o motivo e uma mensagem curta preparada no lugar em que você costuma conversar com ela, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana e um por pessoa por mês. Ela não envia lembretes para alguém com quem você falou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais antes de lembrar você daquela pessoa. A cada vez, o intervalo aumenta.

A rotina nunca envia notificações e permanece Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca se baseia em trabalho, ou seja, no que chegou às suas contas de trabalho nem em uma promessa ou um fato relacionado ao trabalho, e prepara mensagens em uma conversa fora do trabalho, quando houver uma.

**Achados de usados** acompanha uma busca em um site de usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca no site com os filtros que quiser, copie o endereço dos resultados e cole-o depois de tocar em **Adicionar**. Se quiser, inclua filtros com suas próprias palavras, como "até 300, em um raio de 30 km, sem ‘para peças’". Cada busca é uma rotina independente. Para adicionar outra, repita o processo.

A cada 3 horas, a rotina abre a busca no navegador da própria The Machine e procura anúncios que ainda não viu. Primeiro, verifica o preço, a distância e as palavras que você excluiu, usando código simples.

Cada novo anúncio que passar por essa verificação é aberto. Sua IA avalia o estado do produto pela foto e pela descrição, e o vendedor pelas avaliações, pela classificação e pelo tempo de existência da conta. Os anúncios que parecem bons são reunidos em uma tarefa, cada um com foto, título, preço e uma avaliação em uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos achados serão adicionados no início, a contagem aumentará e você receberá outra notificação, porque as boas ofertas acabam rápido. Quando você marcar a tarefa como feita, o próximo achado iniciará uma nova tarefa. Uma execução sem bons resultados não muda nada.

A rotina é cuidadosa e econômica: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação faz uma pergunta curta à sua IA com uma foto. Na primeira execução, ela verifica os anúncios mais recentes e considera os demais já vistos. Assim, nas próximas execuções, aparecem apenas anúncios novos.

Se o site pedir para você entrar, mostrar uma verificação para provar que você não é um robô ou impedir a leitura, uma tarefa avisará e incluirá **Abrir** para ver a página no navegador da The Machine. Faça login ou passe pela verificação por conta própria. A próxima execução tentará ler a página de novo. The Machine nunca entra na sua conta nem resolve verificações por você. Ela nunca entra em contato com vendedores, dá lances ou compra.

**Alterar busca** no cartão da rotina permite usar um novo endereço ou novos filtros. **Mudar quando** permite definir outra frequência, como "a cada 6 horas".

**Recompras** lê as confirmações de pedidos de lojas online no seu e-mail e identifica o que você compra repetidamente, como café, ração ou vitaminas. Quando uma compra provavelmente estiver perto de ser necessária de novo, a rotina cria uma tarefa com o produto, a loja, o preço da última compra e a data em que você o comprou. **Abrir na loja** leva você à página do produto para comprá-lo. Nada é comprado por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo produto, em intervalos regulares. Por isso, uma compra isolada ou um intervalo fora do comum não gera uma tarefa. Por enquanto, ela lê lojas que usam Shopify. Sua IA lê apenas e-mails novos de pedidos dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações, e comprar o produto de novo encerra a tarefa aberta.

Enquanto a rotina de um modelo mantiver as instruções originais, ela será executada com o próprio código do modelo, sem usar o plano da sua IA. A Limpeza de spam primeiro lista, usando código, novas mensagens de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra alguma. Manter contato só pergunta sobre uma ou duas pessoas selecionadas. Um novo nome mantém esse comportamento. Depois que você alterar as instruções, a rotina será executada como qualquer outra, usando as instruções que você definiu.

A Limpeza de newsletters e a Limpeza de spam continuam criando uma única tarefa com uma opção para cada e-mail. Uma rotina Aniversários editada mostra o resultado e, no máximo, um rascunho, em vez de uma tarefa por pessoa. **Voltar ao modelo**, em **Editar**, restaura as instruções originais.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e coloca o resultado na página Rotinas. Cada resultado indica **Para revisar**, **Nada de novo**, com o motivo, ou **Não funcionou**, também com o motivo. Uma execução que termina sem resultado conta como uma execução que não funcionou, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam mensagens, respondem, publicam nem alteram nada. Elas abrem páginas encontradas no conteúdo que leram ou em uma busca, endereços de páginas simples e sites conhecidos. Nunca abrem um endereço inventado para transportar o que leram. Só um modelo pode alterar e-mails, e apenas aquilo que você confirmar na tarefa correspondente.

Quando o trabalho de uma rotina termina com uma publicação ou mensagem, ela executa tudo até essa etapa e mostra um rascunho, como **Publicaria no X:**. Depois de uma execução real, o rascunho aparece como uma tarefa para você aprovar. Uma execução de teste apenas o mostra.

O nome da tarefa informa o assunto e onde ela será publicada, e **Da sua rotina**, logo abaixo, abre a rotina. O botão indica a etapa, como **Preparar publicação**: ele prepara o conteúdo, mas não publica nada. Você publica pelo resultado. Se The Machine não puder publicar por você, o botão abre a página em que você pode fazer isso.

A tarefa começa na área da conta de onde será enviada, como Trabalho para a conta da sua empresa no X, então nunca pede para você movê-la.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, selecionadas de acordo com o que a rotina faz. Só as habilidades relevantes são lidas na íntegra. O resultado lista essas habilidades em **Usadas:**. Uma habilidade nunca faz a rotina enviar ou alterar nada.

Suas rotinas aparecem em **Suas rotinas**, abaixo das sugestões, se houver. Um resultado longo é recolhido e aparece como uma prévia curta. Toque em **Mostrar mais** ou no resultado para abri-lo.

Cada execução leva em conta o resultado anterior, para informar o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para repetir a parte da leitura que não muda, como quais e-mails ou alterações do GitHub verificar. Nas próximas execuções, ela lê essas informações primeiro, usando código simples. A IA só seleciona o que importa e escreve o resultado, com menos tokens. Uma receita só lê. Se parar de funcionar, a rotina faz a leitura por conta própria e corrige a receita. Ela aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, as execuções perdidas não se acumulam: só a mais recente é executada, uma vez. Cada data é processada uma vez, mesmo depois de uma reinicialização.

As rotinas são executadas uma de cada vez e aguardam quando há pouco uso disponível no plano da sua IA, como todas as tarefas em segundo plano. **Rodar agora** executa a rotina na hora. Quando estiver pronto, o resultado aparece no cartão.

## Alterar ou interromper uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** permite mudar o nome e o que ela faz. O horário e os resultados anteriores são mantidos. **Mudar quando** permite definir outra frequência com suas próprias palavras, como "todos os dias úteis às 8h". As duas opções têm **Salvar** e **Cancelar**. No computador, pressionar Esc ou clicar fora também cancela.

Em **Editar**, **Testar** executa uma vez usando as novas instruções e mostra o resultado ali. A rotina continua como estava até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas. As execuções perdidas durante a pausa não são feitas depois. **Parar** encerra a rotina permanentemente.

É possível ter até 20 rotinas, incluindo as pausadas. Pare uma rotina para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e a observação vale para todas as execuções, como "nunca use emojis", a tarefa oferece **Mudar também a rotina**, tanto na tarefa quanto no chat, abaixo da resposta. Ela mostra o que será alterado nas instruções da rotina, que só muda quando você toca em **Mudar**. **Deixar como está** mantém tudo igual. Se a correção valer apenas para aquele rascunho, essa opção não será oferecida.

## Avançado: etapas de script

Não é preciso usar scripts. Diga com suas próprias palavras o que uma rotina deve fazer, e sua Machine cuida do resto.

Usuários avançados também podem configurar uma rotina para executar comandos na própria Machine. No menu ⋯, escolha **Avançado: etapas de script**. **Editar** só mostra as etapas quando a rotina já tem alguma. **Buscar dados** executa um comando primeiro, na pasta definida, ou na sua pasta pessoal se o campo estiver vazio, por até o número de segundos configurado. O que o comando exibe fica disponível para a rotina usar. Se você não definir instruções, o resultado será o que o comando exibir.

**Verificação** recebe o resultado da rotina como entrada. Se terminar com erro, a execução mostra **Não funcionou** e o que a verificação informou. Se um comando de Buscar dados falhar, a rotina mostra a mesma coisa.

Um comando deve estar em uma única linha e é executado sem shell: não use pipes nem variáveis. As etapas de script são definidas por você e ficam apenas no seu painel. Uma execução de teste ou **Testar** também executa Buscar dados e informa isso. Mesmo assim, nada é enviado nem salvo. Como uma rotina nunca envia nada, as etapas de script devem apenas ler.

## Dos seus jobs do OpenClaw

Se você já tinha criado jobs agendados no OpenClaw, sua Machine os lê, sem alterá-los, e sugere como rotinas os que forem adequados, em **Sugerido**. Cada um é executado uma vez para que você veja um resultado real.

A rotina mantém as correções que você fez no job e ignora o que ele enviou ou publicou. Se um job executava um script ou lia informações coletadas por um script, esse conteúdo é mantido como Buscar dados. **Adicionar** transforma o job em uma rotina. **Não, obrigado** faz com que você não receba outra sugestão para esse job. Um job que lembrava você de fazer algo aparece em To-dos como uma sugestão de tarefa recorrente.

Antes de adicionar uma sugestão, use **Editar** e **Mudar quando** no menu ⋯ para alterá-la como qualquer rotina. **Rodar de novo** executa a rotina com as instruções atuais, para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela apenas lê, executa uma vez por toque e substitui o resultado anterior pelo novo.

Pode haver até três sugestões aguardando ao mesmo tempo. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só será desativada se você tocar em **Desativar**. Você pode ativá-la de novo no OpenClaw. **Manter** deixa os dois em execução.

## Pelo que você faz

Sua Machine também percebe tarefas de trabalho que você faz regularmente e as sugere como rotinas em **Sugerido**, mesmo sem usar o OpenClaw. Ela procura por:

- o mesmo pedido feito três vezes seguidas ou mais, como "resuma os tickets de suporte em aberto" toda segunda-feira;
- um e-mail que você envia com frequência, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como mensagens da escola e do clube para seu parceiro ou sua parceira. Um resumo semanal evita que você precise encaminhá-los;
- o mesmo pedido ao qual você responde com frequência, como uma aprovação mensal para a mesma pessoa.

Cada sugestão informa o que a rotina identificou, como "Pedido 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e é executada uma vez para você ver um resultado real. Pense em um resumo da equipe, uma pauta antes de uma chamada semanal, um resumo de suporte ou desenvolvimento, um acompanhamento dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere tarefas específicas para você e claramente úteis. Um resumo de notícias, por exemplo, incluiria apenas as newsletters que você recebe, nunca um resumo genérico. Se nada for adequado, nenhuma sugestão será feita.

A rotina verifica o que você faz no máximo uma vez por dia e apresenta no máximo uma sugestão nova por semana, sem enviar notificações. **Não, obrigado** faz com que aquela sugestão não apareça de novo. Encaminhamentos e respostas continuam vinculados à conta de onde foram enviados, então Trabalho e Pessoal não se misturam. Tudo permanece na sua Machine. Uma tarefa que você conclui regularmente aparece como uma sugestão de tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é um trabalho que sua Machine faz sozinha e mostra para você. Use uma tarefa recorrente para "pagar o aluguel no primeiro dia do mês" e uma rotina para "toda sexta-feira, me dizer quais oportunidades estão paradas".
