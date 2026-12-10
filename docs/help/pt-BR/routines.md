---
title: Rotinas
area: cards
summary: Trabalho que sua Machine faz sozinha, em uma frequência definida, como um resumo das negociações em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: daa701b14e5e2599
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: “toda segunda-feira às 9h, faça um resumo das minhas negociações em aberto” ou “toda manhã de dia útil, liste os e-mails que ainda preciso responder”. Depois, toque em **Adicionar**.

Se você não definir um horário, ela será executada às 8h. O horário segue o relógio da sua Machine. Na primeira execução, ela recebe um nome curto.

Ao tocar em **Adicionar** pela primeira vez, a rotina faz um teste para você ver o resultado antes de mantê-la. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina na frequência definida, **Mudar** permite testar outras palavras ou um novo nome, e **Cancelar** exclui a rotina.

## Modelos

Em **Modelos**, no fim da página de Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30. A Limpeza de spam é executada a cada hora, Achados de usados a cada 3 horas e Assinaturas e testes uma vez por mês. O cartão mostra o texto da rotina, como em qualquer outra, e **Editar** permite mudar o texto ou o nome.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada, ou seja, 25 ou mais em uma semana, de pelo menos 5 remetentes, uma linha acima das suas tarefas informa quantas chegaram e o que a rotina faria. Nela, você pode tocar em **Ativar** ou **Não, obrigado**.

A Limpeza de spam é oferecida da mesma forma quando 5 ou mais e-mails foram movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. Se tocar em **Não, obrigado**, ela não será oferecida novamente. O mesmo vale para um modelo que você já teve antes.

A **Limpeza de newsletters** cria uma tarefa por área, de trabalho e pessoal, com as newsletters do último dia. Cada uma tem as opções **Manter** e **Cancelar inscrição**. A opção para cancelar a inscrição usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento pelo seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela sua inscrição na página da lista, usando o próprio navegador. O login, o captcha ou as opções dessa página ficam por sua conta. A linha explica o motivo e mostra **Abrir página de cancelamento**.

Se você não quer tarefas de uma lista, mas quer continuar recebendo os e-mails dela, diga “Não preciso de tarefas desta lista” no chat de um dos e-mails.

Recibos, pedidos e avisos de pagamento são ignorados. E-mails recebidos por um endereço de grupo, como um Google Group, aparecem associados a quem os escreveu. Você nunca terá a inscrição no grupo cancelada. Se o remetente não tiver uma opção própria para cancelar a inscrição, a linha mostrará **Cancelar manualmente**.

A **Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Em cada e-mail, você pode escolher **Spam** ou **Não é spam**. O Outlook move o spam para a pasta Lixo eletrônico, e o Gmail marca como spam. A rotina verifica os e-mails a cada hora, então o spam geralmente aparece antes de você acessá-los. Enquanto a tarefa estiver aberta, novos e-mails de spam serão adicionados a ela.

Se o Gmail estiver conectado somente para leitura, como em uma Machine hospedada, não será possível mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcar o e-mail como spam no Gmail, e a The Machine memoriza o remetente como spam. Se não houver uma conta de e-mail conectada, o modelo mostrará **Conectar e-mail** no lugar de **Adicionar**.

Um remetente é considerado desconhecido se você nunca escreveu para ele. Um “Re:” só é considerado parte de uma conversa em uma conversa na qual você escreveu. E-mails recebidos por um endereço de grupo, como um Google Group, são associados a quem os escreveu, nunca ao grupo.

Você não será perguntado novamente sobre um remetente que marcou como **Não é spam** nessa caixa de entrada. Se um remetente que você marcou como spam, na tarefa ou na caixa de entrada, voltar a enviar e-mails para essa caixa, ele aparecerá na próxima tarefa como **Já marcado como spam**, com **Spam** selecionado. Basta tocar uma vez para confirmar.

**Spam** move somente aquele e-mail, nunca o restante da conversa. E-mails recebidos por um grupo ou uma lista de distribuição são analisados novamente a cada vez. Os e-mails que você mesmo moveu para spam também ajudam a rotina a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou responder que sim em [Converse](talk-live.md). Toque em um remetente para ler o e-mail antes. Ele continuará não lido, e nada será alterado. Na Limpeza de spam, as imagens da internet não são carregadas, então o remetente não consegue saber que o e-mail foi aberto. Os remetentes sobre os quais você já decidiu não serão perguntados novamente. Se não houver newsletters nem spam em um dia, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Depois que você decidir sobre todos os remetentes, a tarefa indicará que foi concluída e mostrará **Marcar como feito**.

O **Resumo diário** seleciona as poucas partes de newsletters que valem seu tempo e reúne tudo em uma tarefa por dia. Cada item explica em uma linha por que é relevante para você. Toque nele para ler o e-mail ou use **Abrir no seu e-mail**. A rotina considera apenas newsletters. Ela nunca inclui e-mails de pessoas, recibos, remetentes dos quais você cancelou a inscrição ou mensagens que já leu. Se nada se destacar, nenhuma tarefa será criada.

A rotina aprende o que é importante para você com base no que abre, marca com estrela ou arquiva sem ler, e nas opções **Mais assim** e **Menos assim** de cada item. Os temas que ela seleciona aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um tema com × ou adicione o seu. Os temas tracejados foram aprendidos pela rotina. Um novo resumo substitui o que estiver aberto e nunca envia uma notificação.

A rotina lê somente o remetente, o assunto e o início de cada newsletter nova, e faz à sua IA uma pergunta curta por dia, com um limite diário, para reduzir os custos. **Mudar quando** permite definir o horário. Depois que você mudar o texto, a rotina será executada com as suas instruções, como qualquer outra rotina.

A rotina **Aniversários** cria uma tarefa para cada pessoa próxima cujo aniversário é hoje: pessoas para quem você mesmo escreve, como amigos, familiares e contatos frequentes. Para cada pessoa, ela prepara uma saudação curta no lugar em que você costuma conversar com ela, como no chat do WhatsApp ou na conversa por e-mail, e no idioma da pessoa. A mensagem só é enviada quando você a envia. Se não houver aniversários no dia, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários: eventos de aniversário do Google e o calendário Aniversários, lidos todas as manhãs mesmo quando não estão sincronizados, e o calendário Aniversários do Outlook. Também vêm dos seus contatos do Google em uma Machine hospedada por você e de um campo de data chamado Birthday em uma pessoa no Graph. Se nenhum deles tiver aniversários, o resultado mostrará **Ainda não há informações de aniversário** e explicará como adicionar algumas.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativada, uma tarefa oferecerá a leitura da página de aniversários do Facebook. Toque em **Importar** e a The Machine abrirá a página no próprio navegador, rolará até que todos os meses carreguem e lerá o nome e o aniversário de cada amigo. Ela mostrará quantos aniversários encontrou e quem corresponde a pessoas no seu Graph, comparando o nome e o sobrenome. Se mais de uma pessoa tiver o mesmo nome, ela será ignorada e listada.

Só **Salvar** adiciona os dados, na página de cada pessoa: o aniversário e a foto do perfil do Facebook, se a pessoa ainda não tiver uma foto. Um aniversário ou uma foto que você já tenha definido permanece como está, e uma foto que a pessoa já tem nunca é substituída. Nada é escrito no Facebook.

A rotina nunca lê os dados de novo por conta própria. Para isso, toque em **Importar de novo** na tarefa. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e entre por lá. Depois que você entrar, a rotina lerá a página automaticamente. A The Machine nunca entra na sua conta por você.

A rotina conta os amigos que ninguém no seu Graph tem, mostrando alguns nomes. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de tocar em Salvar. Ela adiciona o nome e o aniversário de cada pessoa, sem compartilhar os dados com um Fleet de Trabalho. Uma pessoa com um nome que já existe no seu Graph, ou que você excluiu permanentemente, será ignorada. Você só recebe lembretes de aniversário de pessoas para quem escreve.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de tocar em **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação nos seus e-mails uma vez por mês e reúne suas assinaturas em uma tarefa. Ela mostra o preço de cada uma, a próxima data de cobrança e um aviso quando um período de teste termina ou o preço aumenta. Só são listadas as assinaturas identificadas com certeza. Se nada for encontrado, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Você não será perguntado novamente sobre as que mantiver, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho de mensagem pedindo o cancelamento. A mensagem só é enviada quando você a envia. Entre uma execução e outra, a rotina verifica as assinaturas todos os dias e cria uma tarefa quando um período de teste ou uma renovação será cobrado nos próximos 7 dias.

Para cancelar pelo site da empresa, por exemplo, mudando para um plano gratuito, peça isso no chat da tarefa. Esse pedido serve como sua autorização: a The Machine faz isso no próprio navegador. Qualquer ação além do que você pediu aguarda sua confirmação. Consulte [Fazer](do-it.md).

A rotina **Manter contato** lembra você de procurar alguém próximo de vez em quando, mas só quando há um motivo real. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você conversa diretamente, nos dois sentidos, há alguns meses. Remova alguém com ×.

Você só recebe um lembrete quando faz muito mais tempo do que o normal desde a última conversa e há algo específico para dizer: novidades que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda pendente ou uma mensagem que você nunca respondeu.

Se uma novidade tiver uma data futura, como uma mudança no próximo mês, a rotina volta a verificá-la logo depois dessa data, considerando as mensagens mais recentes da pessoa. Ela cria uma tarefa com o motivo e um rascunho curto de mensagem no lugar em que você costuma conversar com a pessoa, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana, um por pessoa por mês, e não envia nenhum para alguém com quem você conversou recentemente. Se você tocar em **Não precisa** em um lembrete, a rotina esperará mais tempo antes de lembrar você daquela pessoa. O intervalo aumenta a cada vez.

A rotina nunca envia notificações e é sempre pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca se baseia em trabalho, ou seja, no que chegou às suas contas de trabalho ou em uma promessa ou um fato sobre o trabalho, e cria rascunhos em uma conversa fora do trabalho, se você tiver uma.

**Achados de usados** acompanha uma busca em um site de produtos usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca no site com os filtros que quiser, copie o endereço dos resultados e cole depois de tocar em **Adicionar**. Se quiser, adicione filtros com suas próprias palavras, como “até 300, num raio de 30 km, sem ‘para peças’”. Cada busca é uma rotina separada, então adicione outra para a próxima busca.

A cada 3 horas, a rotina abre a busca no próprio navegador da The Machine e procura anúncios que ainda não viu. O preço, a distância e as palavras que você excluiu são verificados primeiro, usando código simples.

A rotina abre cada anúncio novo que passar pelos filtros. Sua IA avalia o estado do produto com base na foto e na descrição, e o vendedor com base nas avaliações, na nota e no tempo de existência da conta. Os anúncios que parecem bons são reunidos em uma tarefa, cada um com foto, título, preço e uma avaliação em uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos anúncios encontrados serão adicionados no início, o número de anúncios aumentará e você receberá outra notificação, porque as boas ofertas acabam rápido. Depois que você marcar a tarefa como feita, o próximo anúncio encontrado começará uma nova tarefa. Uma execução sem anúncios interessantes não altera nada.

A rotina é cuidadosa e econômica: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação faz uma pergunta curta à sua IA com uma foto. Na primeira execução, ela verifica os anúncios mais recentes e marca os demais como vistos. Assim, nas próximas execuções, mostra apenas o que há de novo.

Se o site pedir para você entrar na sua conta, mostrar uma verificação de robô ou impedir a leitura, uma tarefa avisará você e mostrará **Abrir** para acessar a página no navegador da The Machine. Entre na sua conta ou conclua a verificação por lá. Na próxima execução, a rotina tentará ler a página novamente. A The Machine nunca entra na sua conta nem resolve verificações por você, e nunca entra em contato com vendedores, dá lances ou compra.

**Alterar busca** no cartão da rotina permite usar outro endereço ou outros filtros. **Mudar quando** permite escolher outra frequência, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas online nos seus e-mails e identifica o que você compra várias vezes, como café, ração ou vitaminas. Quando um produto provavelmente estiver perto de acabar, a rotina cria uma tarefa com o item, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [a finalização da compra na loja](shop.md) com o mesmo item e a mesma quantidade, se a The Machine conseguir confirmar que é o produto certo. Caso contrário, ela abre a página do produto. Confira o pedido e pague no site da loja. A The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo item, feitos em intervalos regulares. Por isso, uma compra única ou um intervalo fora do comum não cria uma tarefa. Por enquanto, ela lê lojas que usam Shopify. Sua IA lê apenas e-mails novos de pedidos dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações, e um novo pedido do item encerra a tarefa em aberto.

Enquanto a rotina de um modelo mantiver o texto original do modelo, ela será executada com o próprio código, sem usar o plano da sua IA. A Limpeza de spam, por exemplo, primeiro lista em código os e-mails novos de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra algum. A rotina Manter contato pergunta apenas sobre uma ou duas pessoas que selecionou. Dar um novo nome à rotina não muda isso. Depois que você alterar o texto, ela será executada com suas instruções, como qualquer outra rotina.

A Limpeza de newsletters e a Limpeza de spam continuam criando a mesma tarefa, com uma opção para cada e-mail. Se você editar Aniversários, a rotina mostrará o resultado e, no máximo, um rascunho, em vez de criar uma tarefa por pessoa. Em **Editar**, toque em **Voltar ao modelo** para restaurar o texto original.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e mostra o resultado na página Rotinas. Cada resultado indica **Para revisar**, **Nada de novo**, com o motivo, ou **Não funcionou**, com o motivo. Uma execução que termina sem resultado conta como uma falha, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como o X no navegador. Elas não enviam mensagens, respondem, publicam nem alteram nada. Abrem páginas encontradas no que leram ou em uma busca, endereços de páginas comuns e sites conhecidos. Nunca abrem um endereço inventado para incluir o que leram. Só um modelo pode alterar e-mails, e apenas o que você confirmar na tarefa correspondente.

Quando uma rotina deve terminar com uma publicação ou mensagem, ela faz tudo até essa etapa e mostra o rascunho, por exemplo, **Publicaria no X:**. Depois de uma execução real, o rascunho vira uma tarefa para você aprovar. Em uma execução de teste, ele é apenas exibido.

O nome da rotina indica o assunto e onde o resultado será publicado. A opção **Da sua rotina**, logo abaixo, abre a rotina. O botão indica a etapa, como **Preparar publicação**. Ele deixa tudo pronto, mas não publica nada. Você publica a partir do resultado. Se a The Machine não puder publicar por você, o botão abrirá a página em que você pode fazer isso.

A tarefa começa na área da conta pela qual será enviada, como a área Trabalho para a conta corporativa do X. Assim, ela nunca pedirá para você movê-la.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, escolhidas de acordo com o que a rotina faz. Só as que forem relevantes serão lidas por inteiro. O resultado mostra quais foram usadas em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar alguma coisa.

Suas rotinas ficam em **Suas rotinas**, abaixo das sugestões. Se um resultado for longo, ele será recolhido e mostrará uma prévia curta. Toque em **Mostrar mais** ou no resultado para abri-lo.

Cada execução considera o resultado anterior para informar o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar para si mesma uma receita para as etapas de leitura que se repetem, como os e-mails ou as alterações do GitHub que deve verificar. Nas próximas execuções, essas etapas serão feitas primeiro, usando código simples. Depois, a IA seleciona o que importa e escreve o resultado, com menos tokens. A receita só lê. Se parar de funcionar, a rotina volta a ler por conta própria e a corrige. A receita aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, uma execução perdida não fica acumulada. Apenas a execução mais recente é feita, uma vez. Cada data é executada uma vez, mesmo depois de reiniciar a Machine.

As rotinas são executadas uma de cada vez e aguardam quando o uso do seu plano de IA está baixo, como todo trabalho em segundo plano. **Rodar agora** executa a rotina imediatamente. O resultado aparece no cartão quando estiver pronto.

## Alterar ou parar uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** altera o nome e as instruções. O horário e os resultados anteriores são mantidos. **Mudar quando** permite definir outra frequência com suas próprias palavras, como “todos os dias úteis às 8h”. As duas opções têm **Salvar** e **Cancelar**. No computador, você também pode cancelar com Esc ou clicando fora.

Em **Editar**, **Testar** executa as novas instruções uma vez e mostra o resultado ali. A rotina continua como estava até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. As rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas. Nenhuma execução perdida durante a pausa será feita depois. **Parar** encerra a rotina permanentemente.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma rotina para adicionar outra.

Quando você usa **Pedir mudanças** em uma tarefa da rotina ou escreve no chat dela, e a observação vale para todas as execuções, como “nunca use emojis”, a tarefa oferece **Mudar também a rotina**. A opção aparece na tarefa e no chat, abaixo da resposta. Ela mostra o que será alterado nas instruções da rotina, que só mudam quando você toca em **Mudar**. **Deixar como está** mantém tudo igual. Se a correção for só para aquele rascunho, essa opção não será oferecida.

## Avançado: etapas de script

Não é preciso escrever um script. Diga com suas próprias palavras o que a rotina deve fazer, e sua Machine descobre o resto.

Se você tem mais experiência, também pode configurar uma rotina para executar seus próprios comandos na sua Machine. No menu ⋯, escolha **Avançado: etapas de script**. **Editar** mostra as etapas somente depois que a rotina tiver alguma. **Buscar dados** executa um comando primeiro, na pasta indicada, ou na pasta pessoal se nenhuma pasta for definida, por até o número de segundos especificado. O que o comando exibir será enviado para a rotina usar. Se não houver outras instruções, o resultado do comando será o resultado da rotina.

**Verificação** recebe o resultado como entrada depois da execução. Se o comando terminar com um erro, a rotina mostrará **Não funcionou** e a mensagem da verificação. Se um comando de Buscar dados falhar, a rotina mostrará a mesma coisa.

Cada comando deve ocupar uma linha e é executado sem um shell: não use pipes nem variáveis. As etapas de script são configuradas por você, somente no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e avisam você. Elas ainda não enviam nem guardam nada. Uma rotina nunca envia nada, então as etapas de script devem servir apenas para leitura.

## Dos seus jobs do OpenClaw

Se você já criou jobs agendados no OpenClaw, sua Machine os lê, sem alterá-los, e sugere os que podem virar rotinas em **Sugerido**. Cada sugestão já foi executada uma vez, então você vê um resultado real.

A rotina mantém as correções que você fez no job e deixa de fora o que ele enviou ou publicou. Se o job executava um script ou lia dados coletados por um job de script, esses dados são incluídos como Buscar dados. **Adicionar** transforma o job em uma rotina. **Não, obrigado** impede que o job seja sugerido novamente. Se o job lembrava você de fazer alguma coisa, ele aparece em Tarefas como uma sugestão de tarefa recorrente.

Antes de adicionar uma sugestão, use **Editar** e **Mudar quando** no menu ⋯ para alterá-la, como qualquer rotina. **Rodar de novo** executa a rotina agora com as instruções atuais, para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela só lê, é executada uma vez por toque e substitui o resultado anterior pelo novo.

Pode haver até três sugestões por vez. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. O job só é desativado se você tocar em **Desativar**. Você pode ativá-lo novamente no OpenClaw. **Manter** deixa os dois em execução.

## Com base no que você faz

Sua Machine também identifica tarefas que você faz regularmente e sugere transformá-las em rotinas em **Sugerido**, mesmo que você não use o OpenClaw. Ela procura:

- o mesmo pedido feito três vezes seguidas ou mais, como “resuma os chamados de suporte em aberto” toda segunda-feira;
- um e-mail que você envia regularmente, como um relatório semanal para a equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um a um para a mesma pessoa, como e-mails da escola ou de clubes enviados para sua parceira ou seu parceiro. Um resumo semanal poupa você de encaminhá-los;
- o mesmo pedido ao qual você responde regularmente, como uma aprovação mensal para a mesma pessoa.

Cada sugestão diz o que a rotina identificou, como “Pedido 4 vezes seguidas” ou “6 e-mails encaminhados para Sam em 3 semanas”. A rotina já foi executada uma vez, então você vê um resultado real. Por exemplo, um resumo da equipe, um briefing antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um panorama dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere algo que seja específico para você e claramente útil. Por exemplo, um resumo de notícias deve considerar somente as suas newsletters, nunca ser genérico. Se nada for relevante, nenhuma sugestão será criada.

A rotina verifica os dados no máximo uma vez por dia e cria no máximo uma sugestão nova por semana, sem enviar uma notificação. **Não, obrigado** impede que aquela sugestão apareça novamente. Os e-mails encaminhados e as respostas continuam associados à conta de origem, para que Trabalho e Pessoal não se misturem. Tudo fica na sua Machine. Se você fechar uma tarefa regularmente, ela será sugerida como uma tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer alguma coisa. Uma rotina é um trabalho que sua Machine faz sozinha e mostra para você. Use uma tarefa recorrente para “pagar o aluguel no dia primeiro” e uma rotina para “toda sexta-feira, me diga quais negociações pararam de avançar”.
