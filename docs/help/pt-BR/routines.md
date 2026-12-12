---
title: Rotinas
area: cards
summary: Tarefas que sua Machine faz sozinha, em uma frequência definida, como um resumo das negociações em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities
translated: 87fe1cee596fb9c3
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, faça um resumo das minhas negociações em aberto" ou "todas as manhãs dos dias úteis, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Se você não definir um horário, a rotina será executada às 8h. O horário é o da sua Machine. Na primeira execução, ela recebe um nome curto.

A primeira coisa que **Adicionar** faz é uma execução de teste, para você ver o resultado antes de manter a rotina. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina na frequência definida, **Mudar** testa outras palavras ou um novo nome, e **Cancelar** remove a rotina.

## Modelos

Em **Modelos**, no fim da página de Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30 (Limpeza de spam a cada hora, Achados de usados a cada 3 horas, Ligar os pontos uma vez por semana, Assinaturas e testes uma vez por mês). O cartão mostra as instruções, como em qualquer rotina, e **Editar** permite mudar as instruções ou o nome.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), aparece uma linha acima das tarefas informando quantas chegaram e o que a rotina faria, com as opções **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida da mesma forma quando você move manualmente 5 ou mais e-mails para spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. Se você tocar em **Não, obrigado**, ela não será oferecida de novo. O mesmo vale para um modelo que você já teve.

A **Limpeza de newsletters** cria uma tarefa para cada área (trabalho e pessoal) com as newsletters do último dia. Cada uma tem as opções **Manter** e **Cancelar inscrição**. Para cancelar a inscrição, a rotina usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento do seu endereço, se o envio estiver ativado. Caso contrário, The Machine cancela a inscrição na página da lista, usando o próprio navegador. Você precisa cuidar de qualquer login, captcha ou opção nessa página. A tarefa explica o motivo e mostra **Abrir página de cancelamento**.

Se você só não quiser tarefas de uma lista, mas quiser continuar recebendo os e-mails dela, diga "Nenhum e-mail desta lista precisa virar tarefa" no chat de um dos e-mails.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails que chegam por um endereço de grupo, como um Google Group, aparecem em nome de quem os enviou e nunca cancelam sua inscrição no grupo. Se o remetente não tiver uma opção própria para cancelar a inscrição, a tarefa mostra **Cancelar manualmente**.

A **Limpeza de spam** cria uma tarefa para cada área com e-mails de remetentes desconhecidos que parecem spam. Cada e-mail tem as opções **Spam** e **Não é spam**. O Outlook move o spam para Lixo Eletrônico, e o Gmail marca como spam. A verificação acontece a cada hora, então o spam geralmente já está lá quando você chega. Enquanto a tarefa estiver aberta, novos e-mails de spam são adicionados a ela.

Uma conta do Gmail conectada em modo somente leitura, como em uma Machine hospedada, não pode mover e-mails para spam. Nesse caso, **Spam** abre um link para marcar o e-mail como spam no Gmail, e The Machine passa a reconhecer o remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** em vez de **Adicionar**.

Um remetente é desconhecido quando você nunca escreveu para ele. Uma resposta com “Re:” só conta como conversa em uma conversa na qual você escreveu. E-mails que chegam por um endereço de grupo, como um Google Group, são associados a quem os enviou, nunca ao grupo.

Você não receberá outra pergunta sobre um remetente que marcou como **Não é spam** nessa caixa de entrada. Se um remetente que você marcou como spam, na tarefa ou na caixa de entrada, conseguir enviar outro e-mail para essa caixa, ele aparecerá na próxima tarefa como **Já marcado como spam**, com **Spam** já selecionado. Um toque confirma a opção.

**Spam** move apenas aquele e-mail, nunca o restante da conversa. E-mails enviados por um grupo ou uma lista de e-mails são analisados do zero a cada vez. Os e-mails que você mesmo moveu para spam também ajudam a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou dizer que sim em [Conversa](talk-live.md). Toque no remetente para ler o e-mail antes: ele continuará como não lido e nada mudará. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da internet não carregam, então o remetente não consegue saber que você abriu o e-mail.

Você não receberá outra pergunta sobre remetentes sobre os quais já decidiu. Se não houver newsletters ou spam em um dia, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Depois que você decidir sobre todos os remetentes, a tarefa informa que foi concluída e mostra **Marcar como concluída**.

O **Resumo diário** seleciona, uma vez por dia, os poucos trechos de newsletters que valem seu tempo e reúne tudo em uma tarefa. Cada trecho explica em uma linha por que é relevante para você. Toque nele para ler o e-mail ou use **Abrir no seu e-mail**. Só entram newsletters, nunca e-mails de pessoas, recibos ou remetentes dos quais você cancelou a inscrição. E nada que você já tenha lido. Se nenhum trecho se destacar, nenhuma tarefa será criada.

A rotina aprende o que é importante para você com base no que abre, marca com estrela ou arquiva sem ler, além das opções **Mais assim** e **Menos assim** em cada sugestão. Os tópicos selecionados aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um tópico com × ou adicione o seu. Os tópicos tracejados foram aprendidos pela rotina. Um novo resumo substitui o que ainda estiver aberto e nunca envia notificações.

A rotina lê apenas o remetente, o assunto e o início de cada newsletter nova. Depois, faz uma pergunta curta à sua IA sobre elas, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Quando você muda as instruções, a rotina passa a funcionar como qualquer outra, seguindo o que você escreveu.

A rotina **Aniversários** cria uma tarefa para cada pessoa próxima que faz aniversário hoje: pessoas para quem você mesmo escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de aniversário, preparada no lugar onde você costuma conversar com a pessoa, como o chat dela no WhatsApp ou a conversa por e-mail, e no idioma dela. A mensagem só é enviada quando você a envia. Se não houver aniversários no dia, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários (eventos de aniversário do Google e o calendário Aniversários, lidos todas as manhãs mesmo quando não estão sincronizados, e o calendário Aniversários do Outlook), dos seus contatos do Google em uma Machine hospedada por você e de um campo de data chamado Birthday em uma pessoa no Graph. Se ainda não houver aniversários em nenhum desses lugares, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar algumas.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativada, uma tarefa oferece a opção de ler a página de aniversários do Facebook. Toque em **Importar**, e The Machine abre a página no próprio navegador, rola até carregar todos os meses e lê o nome e a data de aniversário de cada amigo. Ela mostra quantas datas encontrou e quem corresponde a pessoas no seu Graph pelo nome e sobrenome. Se mais de uma pessoa tiver o mesmo nome, essa pessoa será ignorada e aparecerá na lista.

Só **Salvar** importa os dados para a página de cada pessoa: a data de aniversário e a foto do perfil do Facebook, se a pessoa ainda não tiver uma foto. Uma data de aniversário ou foto que você já adicionou não será alterada, e uma foto que a pessoa já tiver nunca será substituída. Nada é publicado no Facebook.

A rotina nunca lê os dados de novo sozinha. Para isso, toque em **Importar de novo** na tarefa. É preciso estar conectado ao Facebook no navegador. Se não estiver, toque em **Entrar no Facebook** na tarefa e faça login. Depois que você entrar, a rotina lerá a página sozinha. The Machine nunca faz login por você.

A rotina conta as pessoas que não estão no seu Graph e mostra alguns nomes. **Adicionar … como contatos pessoais** adiciona todas de uma vez, inclusive depois que você toca em Salvar. Cada pessoa é adicionada com nome e data de aniversário, nunca compartilhados com um Fleet de Trabalho. A rotina ignora nomes que já pertencem a alguém no seu Graph ou a alguém que você excluiu permanentemente. Os lembretes de aniversário continuam sendo criados apenas para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois que você toca em **Importar de novo**.

A rotina **Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne as assinaturas em uma tarefa: quanto custa cada uma, quando será a próxima cobrança e um aviso quando um teste termina ou o preço aumenta. Ela só lista assinaturas que consegue identificar com segurança. Se não encontrar nenhuma, não cria uma tarefa.

Escolha **Manter** ou **Cancelar** para cada assinatura. A rotina não pergunta de novo sobre uma assinatura mantida, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento. O pedido só é enviado quando você envia. Entre uma execução e outra, a rotina verifica tudo diariamente e cria uma tarefa quando um teste ou uma renovação será cobrado nos próximos 7 dias.

Para cancelar no site da empresa, por exemplo, mudando para um plano gratuito, peça isso no chat da tarefa. O pedido vale como sua autorização: The Machine faz a alteração no próprio navegador, e qualquer coisa além do que você pediu espera pela sua confirmação (consulte [Fazer](do-it.md)).

A rotina **Manter contato** lembra você de vez em quando de falar com alguém próximo, mas só quando há um motivo de verdade. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você conversa pessoalmente, nos dois sentidos, há meses. Remova alguém com ×.

Você só recebe um lembrete quando faz muito mais tempo do que o normal desde a última conversa e há algo específico para dizer: novidades que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda em aberto ou uma mensagem que você nunca respondeu.

Se uma novidade tiver uma data futura, como uma mudança no mês que vem, a rotina volta a verificá-la logo depois dessa data, junto com as mensagens mais recentes da pessoa. Ela cria uma tarefa com o motivo e uma mensagem curta, preparada no lugar onde você costuma conversar com a pessoa e no idioma dela. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana e um por pessoa por mês. Ela não envia lembretes para alguém com quem você conversou recentemente. Se você tocar em **Não precisa** em um lembrete, a rotina espera mais tempo antes de lembrar você sobre aquela pessoa, e aumenta esse intervalo a cada vez.

A rotina nunca envia notificações e continua sendo Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca usa informações de trabalho (o que chegou às suas contas de trabalho ou uma promessa ou fato sobre o trabalho) e prepara a mensagem em uma conversa fora do trabalho, se houver uma.

A rotina **Achados de usados** acompanha uma busca em um site de produtos usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca com os filtros que quiser, copie o endereço dos resultados e cole depois de tocar em **Adicionar**. Se quiser, inclua filtros com suas próprias palavras, como “menos de 300, até 30 km, sem ‘para retirada de peças’”. Cada busca tem sua própria rotina, então adicione outra para a próxima.

A cada 3 horas, a rotina abre a busca no próprio navegador da The Machine e procura anúncios que ainda não viu. O preço, a distância e as palavras que você excluiu são verificados primeiro, com código simples.

A rotina abre cada novo anúncio que atende aos critérios. Sua IA avalia o estado do produto pela foto e pela descrição, e o vendedor pelas avaliações, nota e tempo de existência da conta. Os anúncios que parecem bons são reunidos em uma tarefa, cada um com foto, título, preço e um parecer de uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos achados são adicionados ao início da lista, o total aumenta e você recebe outra notificação, porque bons negócios não duram muito. Marque a tarefa como concluída para que o próximo achado comece uma nova. Se uma execução não encontrar nada bom, nada muda.

A rotina é cuidadosa e mantém os custos baixos: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação é uma pergunta curta à sua IA com uma foto. Na primeira execução, ela verifica os anúncios mais recentes e considera os demais como vistos. Nas próximas execuções, traz apenas o que for novo.

Se o site pedir para você entrar, mostrar uma verificação de robô ou impedir a leitura, uma tarefa avisa você e mostra **Abrir** para ver a página no navegador da The Machine. Entre na conta ou faça a verificação por conta própria. A próxima execução tentará ler a página de novo. The Machine nunca entra na conta nem resolve uma verificação por você e nunca entra em contato com vendedores, faz ofertas ou compra.

**Alterar busca** no cartão da rotina permite inserir um novo endereço ou filtros. **Mudar quando** permite escolher outra frequência, como “a cada 6 horas”.

A rotina **Recompras** lê as confirmações de pedidos de lojas on-line no seu e-mail e identifica o que você compra repetidamente, como café, ração ou vitaminas. Quando estiver na hora de comprar um item de novo, ela cria uma tarefa com o produto, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [a página de finalização da compra da loja](shop.md) com o mesmo produto e quantidade, quando The Machine consegue confirmar que encontrou o item certo. Se não conseguir, abre a página do produto. Confira os detalhes e pague na página da loja. The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo produto, em intervalos regulares. Por isso, uma compra isolada ou um intervalo incomum não cria uma tarefa. Por enquanto, ela lê lojas que usam Shopify. Sua IA lê apenas novos e-mails de pedidos dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações, e comprar o produto de novo fecha a tarefa aberta.

A rotina **Ligar os pontos** compara conversas recentes lado a lado uma vez por semana, procurando trabalho que só aparece quando se juntam conversas separadas. Por exemplo, três clientes relatam o mesmo problema e outra conversa tem a solução, ou uma data em família coincide com uma reserva.

Ela cria no máximo quatro tarefas por semana, cada uma com as mensagens relacionadas e um rascunho ou plano pronto. Trabalho e Pessoal nunca se misturam. Um vínculo fraco, uma data que já passou ou algo que uma tarefa já cobre não cria uma tarefa. A rotina também não relaciona de novo conversas que já juntou. Se não houver nada claro em uma semana, ela mostra **Nada de novo**.

A rotina lê cada conversa uma vez e volta a lê-la apenas quando chega uma mensagem nova. Assim, uma semana custa poucas perguntas curtas à sua IA. **Rodar agora** verifica na hora. **Testar** em **Editar** mostra o que a rotina criaria, sem criar tarefas.

Enquanto uma rotina de modelo mantiver as instruções do modelo, ela será executada com código próprio, sem usar seu plano de IA. A Limpeza de spam, por exemplo, primeiro lista em código os novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra algum. A rotina Manter contato só pergunta sobre uma ou duas pessoas que selecionou. Se você escolher um novo nome, as instruções do modelo serão mantidas. Quando você muda as instruções, a rotina passa a funcionar como qualquer outra, seguindo o que você escreveu.

A Limpeza de newsletters e a Limpeza de spam continuam criando uma tarefa com uma opção para cada e-mail. Uma rotina Aniversários editada mostra o resultado e, no máximo, um rascunho, não uma tarefa por pessoa. **Voltar ao modelo** em **Editar** restaura as instruções do modelo.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e mostra o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma falha, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da internet, GitHub e sites como X no navegador. Elas não enviam mensagens, respondem, publicam nem mudam nada. Elas abrem páginas encontradas no que leram ou em uma busca, endereços simples de páginas e sites conhecidos. Nunca abrem um endereço inventado para transmitir o que leram. Só um modelo pode alterar e-mails, e apenas o que você confirmar na tarefa correspondente.

Quando o trabalho de uma rotina termina com uma publicação ou mensagem, ela faz tudo até essa etapa e mostra o rascunho, como **Publicaria no X:**. Depois de uma execução real, você recebe o rascunho em uma tarefa para aprovar. Uma execução de teste apenas o mostra.

O nome da rotina informa o assunto e onde o resultado será usado. A opção **Da sua rotina**, abaixo do nome, abre a rotina. O botão indica a etapa, como **Preparar publicação**. Ele prepara o conteúdo, mas não publica nada. Você publica a partir do resultado. Se The Machine não puder publicar por você, o botão abre a página onde você pode fazer isso.

A tarefa começa na área da conta de onde será enviada, como Trabalho para a conta da empresa no X, então ela nunca pede para mudar de área.

Uma rotina pode seguir suas [habilidades](skills.md) ativadas, selecionadas de acordo com o que ela faz. Ela lê por inteiro apenas as habilidades relevantes. O resultado mostra as habilidades em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar nada.

Suas rotinas aparecem em **Suas rotinas**, abaixo de todas as sugestões. Um resultado longo é recolhido em uma prévia curta. Toque em **Mostrar mais** ou no resultado para abri-lo.

Cada execução sabe qual foi o último resultado, então pode informar o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode escrever uma receita para as mesmas tarefas de leitura feitas toda vez, como quais e-mails ou alterações no GitHub verificar. Nas próximas execuções, ela lê esses dados primeiro, com código simples. Depois, a IA seleciona o que importa e escreve o resultado usando menos tokens. A receita só lê. Se parar de funcionar, a rotina volta a ler por conta própria e corrige o problema. A receita aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, as execuções perdidas não ficam acumuladas. Só a mais recente será executada, uma vez. Cada data é executada uma vez, mesmo depois de uma reinicialização.

As rotinas são executadas uma de cada vez e aguardam quando há pouco uso disponível no seu plano de IA, como todo trabalho em segundo plano. **Rodar agora** executa a rotina na hora. O resultado aparece no cartão quando estiver pronto.

## Alterar ou parar uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** permite mudar o nome e o que ela faz. O horário e os resultados anteriores são mantidos. **Mudar quando** permite definir outra frequência com suas próprias palavras, como "todos os dias úteis às 8h". As duas opções têm **Salvar** e **Cancelar**. No computador, Esc ou um clique fora também cancela.

Em **Editar**, **Testar** executa as novas instruções uma vez e mostra o resultado ali. A rotina continua como estava até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas, e as execuções perdidas durante a pausa não são feitas depois. **Parar** encerra uma rotina de vez.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e a observação vale para todas as execuções, como "nunca use emojis", a tarefa oferece **Mudar também a rotina**, na tarefa e no chat, abaixo da resposta. A rotina mostra o que será alterado nas instruções e só muda quando você toca em **Mudar**. **Deixar como está** mantém tudo igual. Se a correção for só para aquele rascunho, essa opção não será oferecida.

## Avançado: etapas de script

Não é preciso usar scripts. Diga com suas próprias palavras o que a rotina deve fazer e sua Machine cuida do resto.

Para quem tem mais experiência, uma rotina também pode executar comandos próprios na sua Machine. No menu ⋯, escolha **Avançado: etapas de script**. **Editar** mostra as etapas apenas quando a rotina já tem alguma. **Buscar dados** executa primeiro um comando, na pasta dele (ou na sua pasta pessoal, se o campo estiver vazio), por no máximo o número de segundos definido. O que o comando exibe fica disponível para a rotina. Se não houver instruções, o resultado será o que o comando exibir.

**Verificação** recebe o resultado como entrada depois da execução. Se o comando terminar com um erro, a execução mostra **Não funcionou** e a mensagem da verificação. Se um comando de Buscar dados falhar, a rotina mostra o mesmo tipo de resultado.

Cada comando deve estar em uma linha e é executado sem um shell. Não use pipes nem variáveis. As etapas de script são suas e só podem ser configuradas no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e avisam você. Elas continuam sem enviar nem guardar nada. Uma rotina nunca envia nada, então as etapas de script devem apenas ler.

## Dos seus jobs do OpenClaw

Se você criou jobs agendados no OpenClaw, sua Machine os lê, mas nunca os altera, e oferece como rotinas os que forem adequados, em **Sugerido**. Cada job foi executado uma vez, então você pode ver um resultado real.

A rotina mantém as correções que você fez no job e exclui o que ele enviou ou publicou. Se um job executou um script ou leu dados coletados por um script, a rotina inclui esse script como Buscar dados. **Adicionar** transforma o job em uma rotina. **Não, obrigado** faz com que a rotina não pergunte de novo sobre esse job. Se um job lembrava você de fazer algo, ele aparece em Tarefas como uma sugestão de tarefa recorrente.

Antes de adicionar uma sugestão, use **Editar** e **Mudar quando** no menu ⋯ para alterá-la, como faria com qualquer rotina. **Rodar de novo** executa o job agora com as instruções atuais para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ele só lê, é executado uma vez por toque e substitui o resultado anterior pelo novo.

No máximo três sugestões ficam disponíveis de cada vez. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. O job só é desativado quando você toca em **Desativar**. Você pode reativá-lo no OpenClaw. **Manter** deixa os dois em execução.

## Com base no que você faz

Sua Machine também identifica tarefas que você faz com frequência e sugere uma rotina em **Sugerido**, mesmo que você não use o OpenClaw. Ela procura:

- o mesmo pedido três vezes seguidas ou mais, como "faça um resumo dos chamados de suporte em aberto" todas as segundas-feiras;
- um e-mail que você envia com frequência, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como e-mails da escola e de clubes para seu parceiro ou sua parceira. Um resumo semanal para essa pessoa evita que você precise encaminhá-los;
- o mesmo pedido que você responde com frequência, como uma aprovação mensal para a mesma pessoa.

Cada sugestão explica o que a rotina identificou, como "Pedido feito 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e já foi executada uma vez para você ver um resultado real. Pense em um resumo da equipe, uma pauta antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um acompanhamento dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere algo específico para você e claramente útil. Por exemplo, um resumo de notícias inclui apenas suas próprias newsletters, nunca um resumo genérico. Se nada se encaixar, nenhuma sugestão será criada.

A rotina verifica no máximo uma vez por dia e mostra no máximo uma sugestão nova por semana, sem enviar notificações. **Não, obrigado** faz com que aquela sugestão não apareça de novo. Os encaminhamentos e as respostas continuam na conta de onde foram enviados, então Trabalho e Pessoal não se misturam. Tudo fica na sua Machine. Uma tarefa que você conclui com frequência aparece como sugestão de tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é um trabalho que sua Machine faz sozinha e mostra para você. Use uma tarefa recorrente para "pagar o aluguel no dia primeiro" e uma rotina para "toda sexta-feira, me diga quais negociações estão sem novidades".
