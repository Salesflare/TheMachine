---
title: Rotinas
area: cards
summary: Tarefas que sua Machine faz sozinha, em um ritmo definido, como um resumo das oportunidades em aberto às segundas-feiras. Ela só lê.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 14a9ab1cb7cf756e
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, faça um resumo das minhas oportunidades em aberto" ou "todas as manhãs de dias úteis, liste os e-mails que ainda preciso responder". Depois, **Adicionar**.

Se você não definir um horário, ela será executada às 8h, no fuso horário da sua Machine. Na primeira execução, ela recebe um nome curto.

**Adicionar** primeiro faz um teste para você ver o resultado antes de manter a rotina. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina no ritmo definido, **Mudar** testa outras palavras ou um novo nome, e **Cancelar** a remove.

## Modelos

Em **Modelos**, no fim da página Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30 (Limpeza de spam a cada hora, Achados de usados a cada 3 horas, Ligar os pontos e Descobertas uma vez por semana, Assinaturas e testes uma vez por mês). O cartão mostra as palavras usadas, como em qualquer rotina, e **Editar** permite alterá-las ou mudar o nome.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), aparece uma linha acima das suas tarefas com a quantidade recebida e o que a rotina faria, junto com **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida da mesma forma quando 5 ou mais e-mails foram movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina, assim como **Adicionar** faz aqui. Se você tocar em **Não, obrigado**, ela não será oferecida de novo. O mesmo vale para um modelo que você já teve.

**Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do último dia. Cada uma tem as opções **Manter** ou **Cancelar inscrição**. Para cancelar a inscrição, a rotina usa o link de um clique da lista ou envia um e-mail de cancelamento pelo seu endereço, se o envio estiver ativado. Caso contrário, The Machine cancela sua inscrição na página da lista, usando o próprio navegador. Se for necessário fazer login, passar por um captcha ou escolher uma opção, você decide: a linha explica o motivo e mostra **Abrir página de cancelamento**.

Se você quer apenas impedir que uma lista gere tarefas, mas continuar recebendo os e-mails, diga "Nenhuma mensagem desta lista precisa gerar uma tarefa" no chat de uma delas.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails recebidos por um endereço de grupo, como um Google Group, são listados em nome de quem os escreveu e nunca cancelam sua inscrição no grupo. Se o remetente não tiver uma opção própria para cancelar a inscrição, a linha mostra **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Em cada um, você pode escolher **Spam** ou **Não é spam**. O Outlook move o spam para a pasta Lixo eletrônico, e o Gmail marca como spam. A verificação acontece a cada hora, então o spam costuma aparecer antes de você chegar até ele. Novas mensagens de spam são adicionadas à mesma tarefa enquanto ela estiver aberta.

Uma conta do Gmail conectada só para leitura, como em uma Machine hospedada, não pode mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcar a mensagem no Gmail, e The Machine memoriza o remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Um remetente é desconhecido se você nunca escreveu para ele. Uma mensagem com "Re:" só conta como conversa em uma conversa na qual você escreveu. E-mails recebidos por um endereço de grupo, como um Google Group, são associados a quem os escreveu, nunca ao grupo.

Você não verá de novo, nessa caixa de entrada, mensagens de um remetente que marcou como **Não é spam**. Se um remetente que você marcou como spam, na tarefa ou na caixa de entrada, voltar a enviar uma mensagem para essa caixa, ela aparecerá na próxima tarefa como **Já marcado como spam**, com **Spam** já selecionado. Basta tocar uma vez para confirmar.

**Spam** move apenas aquele e-mail, nunca o restante da conversa. Mensagens recebidas por um grupo ou uma lista de e-mails são analisadas do zero a cada vez. O que você mesmo moveu para spam também ajuda a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou dizer que sim em [Falar](talk-live.md). Toque em um remetente para ler o e-mail primeiro: ele continuará como não lido e nada vai mudar. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens externas não carregam, então o remetente não consegue saber que ela foi aberta.

Você não verá de novo mensagens de remetentes sobre os quais já decidiu. Se não houver newsletters ou spam em um dia, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Depois que você decidir sobre todos os remetentes, a tarefa indica que foi concluída e mostra **Marcar como concluída**.

**Resumo diário** seleciona, uma vez por dia, as poucas partes de newsletters que valem seu tempo e reúne tudo em uma tarefa. Cada uma explica em uma linha por que é relevante para você. Toque para ler o e-mail ou use **Abrir no seu e-mail**. O resumo inclui apenas newsletters, nunca e-mails de pessoas, recibos ou mensagens de remetentes cuja inscrição você cancelou. Também não inclui o que você já leu. Se nada se destacar, nenhuma tarefa será criada.

A rotina aprende do que você gosta com base no que abre, marca com estrela ou arquiva sem ler, além das opções **Mais assim** e **Menos assim** em cada seleção. Os assuntos escolhidos aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um assunto com × ou adicione o seu. Os assuntos tracejados foram aprendidos pela rotina. Um novo resumo substitui o que estiver aberto e nunca envia uma notificação.

A rotina lê apenas o remetente, o assunto e o início de cada newsletter nova. Depois, faz uma pergunta curta à sua IA sobre elas, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Se você alterar as palavras usadas, a rotina será executada com elas, como qualquer outra rotina.

**Aniversários** cria uma tarefa para cada pessoa próxima cujo aniversário é hoje: pessoas para quem você mesmo escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de aniversário, preparada no lugar onde você costuma conversar com a pessoa, como no chat do WhatsApp ou na conversa por e-mail, no idioma dela. A mensagem só é enviada quando você a envia. Se ninguém faz aniversário no dia, nenhuma tarefa é criada.

Os aniversários vêm dos seus calendários (eventos de aniversário e calendário de Aniversários do Google, lidos todas as manhãs mesmo quando não estão sincronizados, e calendário de Aniversários do Outlook), dos seus contatos do Google em uma Machine auto-hospedada e de um campo de data chamado Birthday para uma pessoa no Graph. Se ainda não houver aniversários em nenhum deles, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar algumas.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferecerá a leitura da página de aniversários do Facebook. Toque em **Importar** e The Machine abrirá a página no próprio navegador, rolará até carregar todos os meses e lerá o nome e o aniversário de cada amigo. Ela mostra quantos encontrou e quem corresponde às pessoas no seu Graph, comparando nome e sobrenome. Nomes compartilhados por mais de uma pessoa são ignorados e listados.

Só **Salvar** adiciona as informações à página de cada pessoa: o aniversário e a foto do perfil do Facebook, caso a pessoa ainda não tenha uma foto. Um aniversário ou uma foto que você adicionar ali será mantido, e uma foto que a pessoa já tenha nunca será substituída. Nada é escrito no Facebook.

A rotina não lê os dados de novo sozinha: **Importar de novo** na tarefa faz isso. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e faça login por lá. Depois que você entrar, a rotina lerá a página automaticamente. The Machine nunca faz login por você.

Os amigos que não estão no seu Graph são contabilizados, e alguns nomes são exibidos. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de **Salvar**: cada contato recebe o nome e o aniversário, e nunca é compartilhado com um Fleet de Trabalho. Um nome que já esteja no seu Graph, ou que pertencia a alguém que você excluiu permanentemente, é ignorado. Os lembretes de aniversário continuam sendo enviados apenas para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: quanto custa cada uma, quando será a próxima cobrança e um alerta quando um período de teste termina ou o preço aumenta. Só as assinaturas identificadas com segurança são listadas. Se nada for encontrado, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Você não verá de novo uma assinatura mantida, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento. A mensagem só é enviada quando você a envia. Entre as verificações mensais, a rotina confere tudo diariamente e cria uma tarefa quando um período de teste ou uma renovação será cobrado nos próximos 7 dias.

Para concluir o cancelamento no site, como mudar para um plano gratuito, peça isso no chat da tarefa. O pedido vale como sua autorização: The Machine faz a alteração no próprio navegador, e qualquer coisa além do que você pediu aguarda sua confirmação (consulte [Fazer](do-it.md)).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, mas só quando houver um motivo real. No cartão da rotina, escolha quem deve participar em uma lista curta de pessoas com quem você conversa diretamente, nos dois sentidos, há vários meses. Remova alguém com ×.

O lembrete só aparece quando faz muito mais tempo do que o normal que vocês não conversam e existe algo específico para dizer: novidades que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda pendente ou uma mensagem que você nunca respondeu.

Se uma novidade tiver uma data futura, como uma mudança no mês que vem, a rotina volta a verificá-la logo depois dessa data, incluindo as mensagens mais recentes. Ela cria uma tarefa com o motivo e uma mensagem curta, preparada no lugar onde você costuma conversar com a pessoa, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana e um por pessoa por mês. Ela não envia nenhum para alguém com quem você conversou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais tempo antes de lembrar você dessa pessoa. Esse intervalo aumenta a cada vez.

A rotina nunca envia notificações e permanece pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca usa informações de trabalho (o que chegou às suas contas de trabalho, ou uma promessa ou fato relacionado ao trabalho) e, quando possível, prepara as mensagens em uma conversa fora do trabalho.

**Achados de usados** monitora uma busca em um site de usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca no site com os filtros que quiser, copie o endereço dos resultados e cole depois de tocar em **Adicionar**. Se quiser, acrescente filtros com suas próprias palavras, como "menos de 300, até 30 km, sem ‘para peças’". Cada busca é uma rotina separada, então adicione outra para fazer uma nova busca.

A cada 3 horas, a rotina abre a busca no próprio navegador da The Machine e procura anúncios que ainda não viu. O preço, a distância e os termos que você excluiu são verificados primeiro, com código simples.

Cada novo anúncio que passar pela verificação é aberto. Sua IA avalia o estado do produto com base na foto e na descrição, e o vendedor com base nas avaliações, na nota e no tempo de existência da conta. Os anúncios mais interessantes aparecem em uma tarefa, cada um com foto, título, preço e uma avaliação em uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novas descobertas são adicionadas no topo, o número de anúncios aumenta e você recebe outra notificação, porque boas ofertas acabam rápido. Marque a tarefa como concluída para que a próxima descoberta comece uma nova. Se uma execução não encontrar nada interessante, nada muda.

A rotina é cuidadosa e econômica: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação faz uma pergunta curta à sua IA e inclui uma foto. Na primeira execução, ela verifica os anúncios mais recentes e marca os demais como vistos. Assim, nas execuções seguintes, aparecem apenas anúncios novos.

Se o site pedir que você faça login, exibir uma verificação de robô ou impedir a leitura, uma tarefa avisa você e mostra **Abrir** para ver a página no navegador da The Machine. Faça login ou passe pela verificação por conta própria. A próxima execução tentará ler a página novamente. The Machine nunca faz login nem resolve verificações por você, e nunca entra em contato com vendedores, dá lances ou compra.

**Alterar busca** no cartão da rotina permite usar um novo endereço ou novos filtros. **Mudar quando** permite escolher outro ritmo, como "a cada 6 horas".

**Recompras** lê as confirmações de pedidos de lojas on-line nos seus e-mails e identifica o que você compra repetidamente, como café, ração para animais ou vitaminas. Quando for provável que você precise comprar um item de novo, a rotina cria uma tarefa com o produto, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [a página de finalização da compra da loja](shop.md) com o mesmo produto e a mesma quantidade, quando The Machine consegue confirmar a correspondência. Se não conseguir, abre a página do produto. Confira o pedido e pague no site da loja. The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo produto em intervalos regulares. Por isso, uma compra isolada ou um intervalo fora do comum não gera uma tarefa. Por enquanto, ela lê lojas que usam Shopify. Sua IA só lê e-mails novos de pedidos dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações. Se você pedir o produto de novo, a tarefa em aberto será encerrada.

**Ligar os pontos** lê lado a lado suas conversas recentes uma vez por semana, procurando algo que só fica claro quando conversas diferentes são combinadas. Por exemplo, três clientes relatam o mesmo erro e outra conversa traz a solução, ou uma data familiar coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana. Cada uma cita as mensagens que conecta e inclui um rascunho ou plano pronto. Trabalho e pessoal nunca são misturados. Se a relação entre as mensagens não for clara, a data já tiver passado ou uma tarefa já cobrir o assunto, nenhuma tarefa será criada. Conversas conectadas uma vez não serão conectadas de novo. Se não houver nada claro naquela semana, a rotina mostra **Nada de novo**.

A rotina lê cada conversa uma vez e só volta a lê-la quando chega uma mensagem nova, então uma semana custa apenas algumas perguntas curtas à sua IA. **Rodar agora** inicia a rotina imediatamente. **Testar** em **Editar** mostra o que ela criaria, sem criar tarefas.

**Descobertas** pesquisa na web uma vez por semana coisas que poderiam mudar o que você faz: um subsídio ou prazo adequado ao seu trabalho, uma regra que afeta um projeto ou uma ferramenta melhor para resolver um problema das suas tarefas. A rotina usa como referência seus projetos, tarefas que estão em aberto há dias, o que aprendeu sobre você e seus interesses no resumo. É comum não encontrar nada. Nesse caso, nenhuma tarefa será criada.

Trabalho e pessoal são analisados separadamente, e cada descoberta gera uma tarefa discreta na área correspondente, com uma explicação curta e links para as fontes. A rotina nunca pesquisa a mesma coisa duas vezes em uma semana nem mostra a mesma página duas vezes. A opção **Não precisa**, acompanhada de um motivo, ajuda a orientar a rotina. Duas descobertas sobre o mesmo assunto fazem com que ela pare de procurá-lo. **Fazer** em uma descoberta apenas lê e prepara rascunhos. Fazer inscrições ou enviar mensagens aguarda sua autorização.

Uma busca envia apenas palavras simples em inglês, palavras dos assuntos do seu resumo e este ano ou o próximo, como "small software firm innovation grant". Todas as outras palavras ficam de fora: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. As palavras que você alterar orientam a busca, mas a rotina continua usando o próprio código. Elas nunca mudam o que uma busca pode enviar.

As buscas usam a pesquisa na web que sua Machine já tem. Cada execução tem um limite de buscas e de uso da IA, e para quando o limite é atingido.

Enquanto a rotina de um modelo mantiver as palavras do modelo, ela será executada com o próprio código, sem usar seu plano de IA. A Limpeza de spam, por exemplo, lista primeiro, com código, os novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra algum. Manter contato só pergunta sobre uma ou duas pessoas selecionadas. Se você alterar as palavras usadas, a rotina será executada com elas, como qualquer outra rotina.

Limpeza de newsletters e Limpeza de spam continuam criando uma única tarefa com uma opção para cada e-mail. Se você editar Aniversários, a rotina apresenta o resultado e, no máximo, um rascunho, em vez de uma tarefa por pessoa. **Voltar ao modelo** em **Editar** restaura as palavras do modelo.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e mostra o resultado na página Rotinas. Cada resultado indica **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma execução que não funcionou, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam, respondem, publicam nem alteram nada. Abrem páginas encontradas no que leram ou em uma busca, endereços simples de páginas e sites conhecidos. Nunca abrem um endereço inventado para transmitir o que leram. Só um modelo altera e-mails, e apenas aquilo que você confirmar na tarefa.

Quando o trabalho de uma rotina termina com uma publicação ou mensagem, ela faz tudo até essa etapa e mostra o rascunho, como **Publicaria no X:**. Depois de uma execução real, você recebe o rascunho como tarefa para aprovar. Uma execução de teste apenas o mostra.

O nome da rotina diz qual é o assunto e para onde vai. **Da sua rotina**, logo abaixo, abre a rotina. O botão indica a etapa, como **Preparar publicação**: essa opção prepara a publicação, mas não publica nada. Você publica pelo resultado. Se The Machine não puder publicar por você, o botão abre a página em que você pode fazer isso.

A tarefa começa na área da conta pela qual será enviada, como Trabalho para a conta da empresa no X. Assim, você não precisa pedir para movê-la.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, escolhidas de acordo com o que a rotina faz. Só as que forem relevantes são lidas por inteiro. O resultado lista essas habilidades em **Usou:**. Uma habilidade nunca faz uma rotina enviar ou alterar nada.

Suas rotinas ficam em **Suas rotinas**, abaixo das sugestões, se houver. Resultados longos são recolhidos para mostrar uma prévia curta. **Mostrar mais** ou tocar no resultado abre o texto completo.

Cada execução leva o resultado anterior em conta, então pode dizer o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para as etapas de leitura que se repetem, como quais e-mails ou alterações no GitHub devem ser analisados. Nas próximas execuções, essas etapas são feitas primeiro, com código simples. A IA só seleciona o que importa e escreve o resultado, usando menos tokens. Uma receita só lê. Se parar de funcionar, a execução volta a fazer a leitura por conta própria e corrige o problema. A receita aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, as execuções perdidas não se acumulam: apenas a mais recente é executada, uma vez. Cada data é processada uma única vez, mesmo depois de uma reinicialização.

As rotinas são executadas uma de cada vez e aguardam quando o uso do seu plano de IA está baixo, como todo trabalho em segundo plano. **Rodar agora** inicia a rotina imediatamente. O resultado aparece no cartão quando estiver pronto.

## Alterar ou parar uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** altera o nome e o que ela faz. O horário e os resultados anteriores são mantidos. **Mudar quando** define um novo ritmo com suas próprias palavras, como "todos os dias úteis às 8h". As duas opções têm **Salvar** e **Cancelar**. No computador, você também pode cancelar com Esc ou clicando fora da janela.

Em **Editar**, **Testar** executa uma vez com as novas palavras e mostra o resultado ali. A rotina continua como estava até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas. As execuções que não acontecerem enquanto estiverem pausadas não serão feitas depois. **Parar** encerra uma rotina permanentemente.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e sua observação vale para todas as execuções, como "nunca use emojis", a tarefa oferece **Mudar também a rotina**, tanto na tarefa quanto no chat, abaixo da resposta. Ela mostra o que será alterado nas palavras da rotina, que só muda quando você toca em **Mudar**. **Deixar como está** mantém tudo igual. Uma correção que se aplica apenas ao rascunho não oferece essa opção.

## Avançado: etapas de script

Não é preciso usar scripts: diga com suas próprias palavras o que uma rotina deve fazer, e sua Machine cuida do resto.

Para usuários avançados, uma rotina também pode executar seus próprios comandos na sua Machine. No menu ⋯, escolha **Avançado: etapas de script**. **Editar** mostra as etapas apenas quando a rotina já tem alguma. **Buscar dados** executa primeiro um comando, na pasta indicada (na sua pasta pessoal, se o campo estiver vazio), por até o número de segundos definido. O que o comando exibe fica disponível para a rotina usar. Se você não escrever nenhuma instrução, o resultado exibido pelo comando será o resultado da rotina.

**Verificação** recebe o resultado como entrada depois da execução. Se o comando terminar com erro, a execução mostra **Não funcionou** e a mensagem do erro. Se um comando de Buscar dados falhar, o resultado é o mesmo.

O comando deve estar em uma linha e será executado sem um shell: não use pipes nem variáveis. As etapas de script são suas e só podem ser definidas no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e avisam você. Mesmo assim, elas não enviam nem guardam nada. Uma rotina nunca envia nada, então uma etapa de script deve apenas ler.

## Dos seus jobs do OpenClaw

Se você já criou jobs agendados no OpenClaw, sua Machine os lê, mas nunca os altera, e sugere como rotinas os que forem adequados, em **Sugerido**. Cada um foi executado uma vez para que você veja um resultado real.

A rotina mantém as correções que você fez no job e exclui o que ele enviou ou publicou. Se um job executava um script ou lia informações coletadas por um script, ele as inclui como Buscar dados. **Adicionar** cria uma rotina, e **Não, obrigado** impede que esse job seja oferecido de novo. Um job que lembrava você de fazer algo aparece como sugestão de tarefa recorrente em Tarefas.

Antes de adicionar uma sugestão, você pode alterá-la como qualquer rotina usando **Editar** e **Mudar quando** no menu ⋯. **Rodar de novo** executa a rotina agora com as palavras atuais para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela só lê, é executada uma vez por toque e substitui o resultado anterior.

Você pode ter até três sugestões pendentes por vez. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só será desativada se você tocar em **Desativar**. Você pode reativá-la no OpenClaw. **Manter** deixa os dois jobs em execução.

## Com base no que você faz

Sua Machine também identifica tarefas que você faz regularmente e oferece uma rotina em **Sugerido**, mesmo sem usar o OpenClaw. Ela procura:

- o mesmo pedido três vezes ou mais seguidas, como "faça um resumo dos chamados de suporte em aberto" toda segunda-feira;
- um e-mail que você envia regularmente, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como mensagens da escola e do clube para seu parceiro ou sua parceira. Um resumo semanal poupa você de encaminhá-los;
- o mesmo pedido ao qual você responde regularmente, como uma aprovação mensal para a mesma pessoa.

Cada sugestão explica o que identificou, como "Pedido feito 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e já foi executada uma vez para que você veja um resultado real. Pode ser um resumo da equipe, uma pauta antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um panorama dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere o que for específico para você e claramente útil: um resumo de notícias apenas das suas newsletters, nunca um resumo genérico. Se nada for adequado, nenhuma sugestão será criada.

A rotina verifica isso no máximo uma vez por dia e apresenta no máximo uma nova sugestão por semana, sem enviar notificações. **Não, obrigado** impede que a sugestão apareça de novo. Encaminhamentos e respostas continuam associados à conta de onde foram enviados, para que Trabalho e pessoal não se misturem. Tudo permanece na sua Machine. Uma tarefa que você conclui regularmente aparece como sugestão de tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é um trabalho que sua Machine faz sozinha e mostra para você. Use uma tarefa recorrente para "pagar o aluguel no primeiro dia do mês" e uma rotina para "todas as sextas-feiras, me diga quais oportunidades ficaram paradas".
