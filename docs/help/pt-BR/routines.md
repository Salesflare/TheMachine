---
title: Rotinas
area: cards
summary: Tarefas que sua Machine faz sozinha, com uma frequência definida, como um resumo das suas negociações em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: ca907ca675d6b334
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, faça um resumo das minhas negociações em aberto" ou "toda manhã de dia útil, liste os e-mails que ainda preciso responder". Depois, clique em **Adicionar**.

Se você não indicar um horário, ela será executada às 8h. O horário segue o relógio da sua Machine. Na primeira execução, ela recebe um nome curto.

Ao clicar em **Adicionar**, primeiro é feito um teste para você ver o resultado antes de manter a rotina. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina na frequência definida, **Mudar** testa outras palavras ou um nome novo e **Cancelar** descarta tudo.

## Quando algo acontece

Uma rotina também pode ser executada quando chega uma mensagem. Comece com "sempre que", depois diga o que acontece, uma vírgula e o que fazer: "sempre que um cliente relatar um bug, procure relatos existentes no GitHub e prepare um follow-up". Adicione uma condição com "somente se": "sempre que chegar uma fatura, somente se o valor for maior que 1.000, adicione à minha planilha".

O teste é feito com **Testar com base no histórico**: ele lista quais mensagens dos últimos 14 dias teriam iniciado a rotina, mas não executa nada. Em uma caixa de entrada movimentada, ele verifica as últimas centenas de mensagens e informa até onde conseguiu voltar. Se suas mensagens começarem mais tarde, como no caso de uma caixa de e-mail recém-conectada, ele informa onde elas começam. **Testar com base no histórico**, no cartão da rotina, faz o teste novamente. No cartão, aparecem **Quando** e o que acontece, no lugar da frequência.

**Teste na mais recente** executa a rotina de verdade na mensagem mais recente que encontrou e mostra o resultado, incluindo o que ela leu e deixou de fora. Nada é enviado nem salvo. **Experimente no próximo** usa outra mensagem.

Para executar uma habilidade dessa forma, selecione **Executar quando…** nela em Aprendizado > Habilidades. O cartão da rotina mostra o nome da habilidade.

A rotina verifica e-mails e chats, a menos que suas instruções indiquem um serviço ("no Slack", "por e-mail") ou reuniões ("um convite de reunião"). Para acompanhar apenas mensagens de um endereço ou domínio, especifique-o ("qualquer pessoa em acme.com"). Especifique uma empresa, Trabalho ou Pessoal para manter a rotina nessa área.

Ela só verifica mensagens que chegarem depois que você adicionar ou retomar a rotina. Nunca é executada para o histórico importado, o conteúdo que chega primeiro de uma conta recém-conectada, suas próprias mensagens ou qualquer coisa criada pela The Machine, como o rascunho de uma rotina.

Cada execução fica na área das mensagens que a iniciaram: a rotina lê apenas as mensagens dessa área e usa somente o que a The Machine aprendeu nela. Os rascunhos ficam em uma tarefa para você, como acontece com qualquer rotina.

Primeiro, são feitas verificações simples: o tipo de mensagem, quem enviou e a área. Só quando suas instruções exigem uma avaliação, como "relata um bug", um modelo pequeno de IA lê as mensagens novas, em lotes e com um limite diário, para manter o custo baixo.

Mensagens em uma conversa iniciam uma única execução, e uma conversa que já iniciou uma execução não inicia outra por 12 horas. Uma mensagem direta no Slack conta como uma conversa; em um canal, cada thread conta como uma conversa. Uma nova resposta de cliente em uma conversa do Intercom conta como uma nova mensagem, e o modelo pequeno lê essa resposta. Se uma execução ainda estiver em andamento, ela também inclui as novas mensagens.

O cartão mostra quantas execuções a rotina inicia por dia: até 50, a menos que você escolha outro número. Em Mudar quando, você pode definir Execuções por dia como 20, 50, 100 ou Sem limite. Quando o limite diário de execuções é atingido, o cartão mostra Pausada por hoje e conta as mensagens que ficaram de fora. Aumentar o limite reinicia a rotina na hora.

Com Sem limite, ainda valem o limite diário de mensagens verificadas pelo modelo pequeno de IA e seu orçamento de uso, assim como o orçamento diário de uso da própria rotina: quando ele acaba, a rotina é pausada até amanhã.

**Mudar quando** alterna entre uma frequência e instruções do tipo "sempre que...". **Pausar** interrompe as verificações. Depois de **Retomar**, a rotina começa a partir das próximas mensagens que chegarem.

## Modelos

Em **Modelos**, na parte inferior de Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez logo em seguida e, depois, todas as manhãs às 7h30 (Limpeza de spam a cada hora, Achados de usados a cada 3 horas, Ligar os pontos e Descobertas uma vez por semana, Assinaturas e testes uma vez por mês). O cartão mostra as instruções, como em qualquer rotina, e **Editar** permite mudar as instruções ou o nome.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), aparece uma mensagem acima das tarefas com a quantidade recebida e o que a rotina faria, além das opções **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida da mesma forma quando 5 ou mais e-mails foram movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina, assim como **Adicionar** faz aqui. **Não, obrigado** significa que ela não será oferecida de novo. Isso não se aplica a um modelo que você já tenha usado.

**Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do último dia. Cada uma tem as opções **Manter** ou **Cancelar inscrição**. A opção Cancelar inscrição usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento do seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela a inscrição na página da lista, usando o próprio navegador. O login, a verificação de captcha ou as opções dessa página ficam por sua conta. A linha informa o motivo e mostra **Abrir página de cancelamento**.

Se você só não quiser tarefas de uma lista, mas quiser continuar recebendo os e-mails, diga "Nada desta lista precisa virar uma tarefa" no chat de uma das mensagens.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails recebidos por um endereço de grupo, como um Google Group, aparecem associados a quem os escreveu, e a inscrição no grupo nunca é cancelada. Se o remetente não tiver uma opção própria de cancelamento, a linha mostra **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Cada um tem as opções **Spam** ou **Não é spam**. No Outlook, os e-mails são movidos para Lixo Eletrônico; no Gmail, são marcados como spam. A rotina verifica a cada hora, então o spam geralmente aparece antes de você chegar. Enquanto a tarefa estiver aberta, novas mensagens de spam são adicionadas a ela.

Uma conta do Gmail conectada com acesso somente para leitura, como em uma Machine hospedada, não pode mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcar a mensagem como spam no Gmail, e a The Machine memoriza o remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Um remetente é desconhecido se você nunca escreveu para ele. Uma mensagem com "Re:" só conta como uma conversa em uma thread na qual você escreveu. E-mails recebidos por um endereço de grupo, como um Google Group, são associados a quem os escreveu, nunca ao grupo.

Você não será perguntado novamente sobre um remetente para o qual escolheu **Não é spam** nessa caixa de e-mail. Se um remetente que você marcou como spam, na tarefa ou na caixa de e-mail, voltar a enviar mensagens para essa caixa, ele aparecerá na próxima tarefa como **Já marcado como spam**, com **Spam** já selecionado. Basta tocar uma vez para confirmar.

**Spam** move somente aquele e-mail, nunca o restante da conversa. E-mails recebidos por um grupo ou lista de distribuição são analisados do zero a cada vez. O que você mesmo moveu para spam também ajuda a rotina a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou responder que sim em [Conversa](talk-live.md). Toque em um remetente para ler o e-mail antes: ele continua não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da web não carregam, para que o remetente não saiba que o e-mail foi aberto.

Você não será perguntado novamente sobre remetentes que já avaliou. Se não houver newsletters ou spam em um dia, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Quando todos os remetentes tiverem sido avaliados, a tarefa informa que foi concluída e mostra **Marcar como concluída**.

**Resumo diário** escolhe, uma vez por dia e em uma única tarefa, alguns artigos de newsletters que valem seu tempo. Cada um explica em uma linha por que é relevante para você. Toque em um artigo para ler o e-mail ou use **Abrir no seu e-mail**. A rotina considera somente newsletters, nunca e-mails de pessoas, recibos ou remetentes dos quais você cancelou a inscrição, e nunca mensagens que já leu. Se nada se destacar, nenhuma tarefa será criada.

A rotina aprende o que interessa a você com base no que abre, marca com estrela ou arquiva sem ler, além das opções **Mais assim** e **Menos assim** em cada seleção. Os assuntos que ela escolhe aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um assunto com × ou adicione o seu. Os assuntos tracejados foram aprendidos pela própria rotina. Um novo resumo substitui o que estiver aberto e nunca envia notificações.

A rotina lê somente o remetente, o assunto e o início de cada newsletter nova, e faz uma pergunta curta sobre eles à sua IA, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Depois que você muda as instruções, a rotina passa a funcionar como qualquer outra, com base nas suas instruções.

**Aniversários** cria uma tarefa para cada contato próximo que faz aniversário hoje: pessoas para quem você mesmo escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma saudação curta, preparada no lugar em que você costuma conversar com a pessoa, como o chat dela no WhatsApp ou sua conversa por e-mail, no idioma dela. A mensagem só é enviada quando você a envia. Se ninguém fizer aniversário, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários (eventos de aniversário do Google e o calendário Aniversários, lidos todas as manhãs mesmo quando não estão sincronizados, e o calendário Aniversários do Outlook), dos seus contatos do Google em uma Machine auto-hospedada e de um campo de data chamado Birthday de uma pessoa no Graph. Se nenhum deles tiver um aniversário, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar uma.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferece a opção de ler a página de aniversários do Facebook. Toque em **Importar** e a The Machine abre a página no próprio navegador, rola até todos os meses carregarem e lê o nome e a data de aniversário de cada amigo. Ela mostra quantos aniversários encontrou e quais pessoas corresponderam a pessoas no seu Graph pelo nome e sobrenome. Nomes que correspondam a mais de uma pessoa são ignorados e listados.

Só **Salvar** mantém os dados, na página de cada pessoa: a data de aniversário e a foto de perfil do Facebook, caso a pessoa ainda não tenha uma foto. Uma data de aniversário ou foto definida por você nessa página é mantida, e uma foto que a pessoa já tenha nunca é substituída. Nada é escrito no Facebook.

A rotina não importa os aniversários novamente por conta própria. Para isso, use **Importar de novo** na tarefa. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e entre por lá. Depois que você entrar, a rotina lê a página automaticamente. A The Machine nunca entra na sua conta por você.

Pessoas que não estão no seu Graph são contabilizadas, com alguns nomes. **Adicionar … como contatos pessoais** adiciona todas de uma vez, inclusive depois de usar Salvar: cada pessoa é adicionada com nome e data de aniversário, sem nunca ser compartilhada com um Fleet de Trabalho. Uma pessoa cujo nome já esteja no seu Graph, ou que você tenha excluído permanentemente, é ignorada. Os lembretes de aniversário continuam aparecendo somente para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de usar **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: o custo de cada uma, quando será cobrada novamente e um aviso se um período de teste estiver terminando ou se o preço aumentar. Só aparecem as assinaturas identificadas com certeza. Se nada for encontrado, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Você não será perguntado novamente sobre uma assinatura mantida, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento, que só é enviado quando você o envia. Entre as verificações mensais, a rotina verifica tudo diariamente e cria uma tarefa quando um período de teste ou uma renovação for cobrado nos próximos 7 dias.

Para concluir a ação no site, como mudar para um plano grátis, peça isso no chat da tarefa. Seu pedido é a autorização para a The Machine fazer a ação no navegador. Qualquer coisa além do que você pediu aguarda sua confirmação. Consulte [Fazer](do-it.md).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, mas só quando há um motivo real. No cartão, escolha quem incluir em uma lista curta de pessoas com quem você conversa diretamente, nos dois sentidos, ao longo de vários meses. Ou toque em **Outra pessoa** para encontrar alguém pelo nome ou endereço no seu Graph. Pressione Enter para adicionar o primeiro resultado e Esc para fechar. Contatos de trabalho e colegas não aparecem. Remova alguém com ×.

Você só recebe um lembrete quando faz muito mais tempo do que o normal desde a última conversa e há algo específico para dizer: uma notícia que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda não cumprida ou uma mensagem que você nunca respondeu.

Notícias com uma data futura, como uma mudança no próximo mês, são verificadas novamente logo depois dessa data, junto com as mensagens mais recentes da pessoa. A tarefa inclui o motivo e uma mensagem curta preparada no lugar em que você costuma conversar com ela, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana e um por pessoa por mês. Ela não envia lembretes para quem você contatou recentemente. **Não precisa** em um lembrete faz com que a rotina espere mais tempo antes de lembrar você daquela pessoa, e ainda mais tempo a cada vez.

A rotina nunca envia notificações e fica na área Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca se baseia em trabalho (o que chegou às suas contas de Trabalho ou uma promessa ou informação sobre trabalho) e, quando há uma conversa fora do trabalho, o rascunho é preparado nela.

**Achados de usados** acompanha uma busca em um site de produtos usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça a busca com os filtros que quiser, copie o endereço dos resultados e cole depois de clicar em **Adicionar**. Se quiser, adicione filtros com suas próprias palavras, como “menos de 300, até 30 km, sem ‘para peças’”. Cada busca é uma rotina própria, então adicione-a novamente para criar outra.

A cada 3 horas, a rotina abre a busca no navegador da The Machine e procura anúncios que ainda não viu. Primeiro, verifica o preço, a distância e as palavras que você quer excluir, usando código simples.

Cada anúncio novo que passar por essa etapa é aberto. Sua IA avalia o estado do produto com base na foto e na descrição, e o vendedor com base nas avaliações, na classificação e no tempo de existência da conta. Os anúncios que parecem bons são reunidos em uma tarefa, cada um com foto, título, preço e uma avaliação em uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos anúncios encontrados são adicionados ao início da lista, o total aumenta e você recebe outra notificação, porque boas ofertas acabam rápido. Marque a tarefa como concluída para que o próximo achado inicie uma nova. Se uma execução não encontrar nada interessante, nada muda.

A rotina é cuidadosa e econômica: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação é uma pergunta curta à sua IA, com uma foto. Na primeira execução, ela verifica alguns dos anúncios mais recentes e marca os demais como vistos. Assim, nas próximas execuções, aparecem somente os anúncios novos.

Se o site pedir para você entrar, mostrar uma verificação para confirmar que você não é um robô ou impedir a leitura, a tarefa informa o que aconteceu e mostra **Abrir** para você ver a página no navegador da The Machine. Entre na conta ou faça a verificação você mesmo. A próxima execução tentará ler a página de novo. A The Machine nunca entra na sua conta nem resolve verificações por você. Ela também nunca entra em contato com um vendedor, faz lances ou compras.

**Alterar busca**, no cartão da rotina, permite usar um novo endereço ou filtros. **Mudar quando** permite escolher outra frequência, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas on-line que chegam por e-mail e identifica o que você compra repetidamente, como café, ração ou vitaminas. Quando for provável que você precise comprar um item novamente, ela cria uma tarefa com o produto, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [a finalização da compra na loja](shop.md) com o mesmo produto e a mesma quantidade, quando a The Machine consegue confirmar que encontrou o item certo. Se não conseguir, ela abre a página do produto na loja. Confira o pedido e pague na página da loja. A The Machine nunca compra nada por você.

A rotina precisa identificar pelo menos três pedidos do mesmo produto em intervalos regulares. Por isso, uma compra única ou um intervalo fora do comum não gera uma tarefa. No momento, ela lê pedidos de lojas que usam Shopify. Sua IA lê somente novos e-mails de pedido dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações. Fazer outro pedido do produto fecha a tarefa aberta.

**Ligar os pontos** compara suas conversas recentes uma vez por semana para encontrar coisas que só ficam claras quando conversas separadas são analisadas em conjunto. Por exemplo, três clientes relatam o mesmo bug e outra conversa inclui a solução, ou uma data importante da família coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana, cada uma citando as mensagens relacionadas e incluindo um rascunho ou plano. Trabalho e Pessoal nunca são misturados. Se a conexão entre as mensagens for fraca, a data já tiver passado ou uma tarefa já cobrir o assunto, nenhuma tarefa será criada. Conversas relacionadas uma vez não são relacionadas novamente. Se não houver nada claro na semana, a rotina mostra **Nada de novo**.

A rotina lê cada conversa uma vez e só volta a lê-la quando chega uma mensagem nova. Assim, ela faz algumas perguntas curtas à sua IA por semana. **Rodar agora** executa a rotina na hora. **Testar** em **Editar** mostra o que ela criaria, sem criar tarefas.

**Descobertas** pesquisa na web uma vez por semana coisas que podem mudar o que você faz: um subsídio ou prazo relacionado ao seu trabalho, uma regra que afeta um projeto ou uma ferramenta melhor para um problema das suas tarefas. A rotina considera seus projetos, tarefas que ficaram abertas por vários dias, o que aprendeu sobre você e seus interesses no resumo. É comum não encontrar nada. Nesse caso, nenhuma tarefa é criada.

Trabalho e Pessoal são analisados separadamente, e cada achado vira uma tarefa discreta naquela área, com uma explicação curta e links para as fontes. A rotina nunca pesquisa a mesma coisa duas vezes em uma semana nem mostra a mesma página duas vezes. A opção **Não precisa**, acompanhada de um motivo, ajuda a orientar a rotina. Dois achados sobre o mesmo assunto fazem com que ela pare de procurá-lo. **Fazer** em um achado só faz a rotina ler e criar um rascunho. Para se inscrever ou enviar algo, ela aguarda sua autorização.

As buscas enviam somente palavras simples em inglês, palavras dos assuntos do seu resumo e referências a este ano ou ao próximo, como “subsídio de inovação para pequena empresa de software”. Todas as outras palavras ficam de fora: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. As palavras que você mudar orientam o que a rotina procura, mas ela continua sendo executada com o próprio código e essas mudanças nunca alteram o que uma busca pode enviar.

As buscas usam a pesquisa na web que sua Machine já tem. Cada execução tem um limite de pesquisas e de uso de IA e para quando o atinge.

Enquanto uma rotina de modelo mantiver as instruções do modelo, ela é executada com o próprio código, sem usar seu plano de IA (a Limpeza de spam primeiro lista por código os e-mails novos de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra algum; Manter contato só pergunta sobre uma ou duas pessoas selecionadas). Um nome novo não muda isso. Depois que você altera as instruções, a rotina passa a funcionar como qualquer outra, com base nas suas instruções.

A Limpeza de newsletters e a Limpeza de spam continuam gerando uma única tarefa com uma opção para cada e-mail. Uma rotina de Aniversários editada mostra o resultado e, no máximo, um rascunho, sem criar uma tarefa para cada pessoa. **Voltar ao modelo** em **Editar** restaura as instruções originais.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e mostra o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma execução que não funcionou, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam mensagens, respondem, publicam nem alteram nada. Elas abrem páginas encontradas no que leram ou em uma busca, endereços simples de páginas e sites conhecidos, nunca um endereço inventado para transmitir o que leram. Somente um modelo altera e-mails, e somente o que você confirmar na tarefa correspondente.

Quando o trabalho de uma rotina termina com uma publicação ou mensagem, ela executa tudo até essa etapa e mostra o rascunho, como em **Publicaria no X:**. Depois de uma execução real, o rascunho aparece como uma tarefa para você aprovar. Em um teste, ele só é exibido.

O nome indica o assunto e onde o conteúdo será publicado. **Da sua rotina**, logo abaixo do nome, abre a rotina. O botão indica a etapa, como **Preparar publicação**: ele deixa o conteúdo pronto, mas não publica nada. Você publica a partir do resultado. Se a The Machine não puder publicar por você, o botão abre a página em que você pode fazer isso.

A tarefa começa na área da conta de onde será enviada, como Trabalho, no caso da conta X da sua empresa, então você nunca precisa pedir para mudar a área.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, selecionadas com base no que a rotina faz. Somente as habilidades relevantes são lidas na íntegra. O resultado lista as habilidades em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar algo.

Suas rotinas aparecem em **Suas rotinas**, abaixo das sugestões, se houver. Resultados longos são recolhidos em uma prévia curta. **Mostrar mais** ou tocar no resultado abre o conteúdo completo.

Cada execução sabe qual foi o resultado anterior, então pode dizer o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para automatizar a leitura que se repete, como quais e-mails ou alterações do GitHub verificar. Nas próximas execuções, ela lê esses dados primeiro com código simples, e a IA seleciona somente o que importa e escreve o resultado, usando menos tokens. Uma receita só lê. Se parar de funcionar, a rotina lê por conta própria e corrige o problema. A receita aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estava desligada ou ocupada, uma execução perdida não fica acumulada. Somente a mais recente é executada, uma vez. Cada data tem uma única execução, mesmo depois de reiniciar.

As rotinas são executadas uma de cada vez e aguardam quando o uso do seu plano de IA está baixo, como todo trabalho em segundo plano. **Rodar agora** executa a rotina imediatamente, antes das execuções programadas. O resultado aparece no cartão quando estiver pronto. Se uma execução travar ou não puder começar naquele dia, ela será marcada como não concluída, e a próxima execução tentará novamente.

## Mudar ou parar uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** muda o nome e o que a rotina faz. O horário e os resultados anteriores são mantidos. **Mudar quando** permite definir uma nova frequência com suas próprias palavras, como "todos os dias de semana às 8h". As duas opções têm **Salvar** e **Cancelar**. No computador, você também pode cancelar com Esc ou clicando fora.

Em **Editar**, **Testar** executa uma vez as novas instruções e mostra o resultado ali. A rotina continua igual até você clicar em **Salvar**.

**Pausar** interrompe as execuções até você clicar em **Retomar** no cartão. As rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas. O que deixaria de ser executado durante a pausa não é executado depois. **Parar** encerra uma rotina de vez.

É possível ter até 20 rotinas, incluindo as pausadas. Pare uma para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e a observação vale para todas as execuções, como "nunca use emojis", a tarefa oferece **Mudar também a rotina**, na própria tarefa e no chat, abaixo da resposta. A opção mostra o que vai mudar nas instruções da rotina, que só serão alteradas quando você tocar em **Mudar**. **Deixar como está** mantém tudo igual. Se a correção servir somente para aquele rascunho, nenhuma opção será oferecida.

## Avançado: etapas de script

Não é preciso usar scripts: diga com suas próprias palavras o que a rotina deve fazer, e sua Machine cuida do resto.

Para usuários avançados, uma rotina também pode executar seus próprios comandos na sua Machine. No menu ⋯, selecione **Avançado: etapas de script**. **Editar** só mostra as etapas quando a rotina já tem alguma. **Buscar dados** executa primeiro um comando, na pasta dele (ou na sua pasta inicial, se o campo estiver vazio), por no máximo o número de segundos definido. O que o comando exibe é passado para a rotina. Se você não fornecer instruções, o que ele exibir será o resultado.

**Verificação** recebe o resultado como entrada depois da execução. Se o comando terminar com um erro, a execução mostrará **Não funcionou** e a mensagem da verificação. Um comando de Buscar dados que falhar será mostrado da mesma forma.

Cada comando deve estar em uma única linha e é executado sem um shell: não use pipes nem variáveis. As etapas de script são suas e só são configuradas no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e avisam você. Ainda assim, elas não enviam nem mantêm nada. Uma rotina nunca envia conteúdo, então as etapas de script devem apenas ler.

## Dos jobs do OpenClaw

Se você já tinha jobs programados no OpenClaw, sua Machine os lê, mas nunca os altera, e oferece os que servirem como rotinas em **Sugerido**. Cada job é executado uma vez, então você vê um resultado real.

A rotina mantém as correções feitas no job e deixa de fora o que ele enviou ou publicou. Se um job executou um script ou leu dados coletados por um script, ele os inclui como Buscar dados. **Adicionar** transforma o job em uma rotina. **Não, obrigado** faz com que ela nunca mais pergunte sobre aquele job. Um job que lembrava você de fazer algo é oferecido como uma tarefa recorrente em Tarefas.

Antes de adicionar uma sugestão, **Editar** e **Mudar quando**, no menu ⋯, permitem alterá-la como qualquer rotina. **Rodar de novo** executa a rotina agora com as instruções atuais para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela só lê, executa uma vez por toque e substitui o resultado antigo pelo novo.

No máximo três sugestões podem ficar aguardando ao mesmo tempo. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só desativa o job se você tocar em **Desativar**. Você pode ativá-lo novamente no OpenClaw. **Manter** mantém os dois em execução.

## Com base no que você faz

Sua Machine também identifica tarefas que você faz com frequência e as oferece como rotinas em **Sugerido**, mesmo sem OpenClaw. Ela procura:

- o mesmo pedido três vezes seguidas ou mais, como "resuma os chamados de suporte em aberto" toda segunda-feira;
- um e-mail que você envia regularmente, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como e-mails da escola e de atividades para seu parceiro ou parceira. Um resumo semanal para essa pessoa evita que você tenha que encaminhá-los;
- a mesma solicitação que você responde regularmente, como uma aprovação mensal para a mesma pessoa.

Cada sugestão diz o que a rotina identificou, como "Pedido feito 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e é executada uma vez para que você veja um resultado real. Considere criar um resumo da equipe, uma preparação para uma reunião semanal, um resumo de suporte ou desenvolvimento, uma visão geral dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere tarefas específicas para você e claramente úteis: um resumo de notícias, por exemplo, considera somente suas próprias newsletters, nunca notícias genéricas. Se nada se encaixar, nenhuma sugestão será criada.

A rotina verifica isso no máximo uma vez por dia e apresenta no máximo uma nova sugestão por semana, sem enviar notificações. **Não, obrigado** faz com que a sugestão descartada não apareça novamente. Os encaminhamentos e as respostas ficam associados à conta de onde foram enviados, para que Trabalho e Pessoal não se misturem. Tudo fica na sua Machine. Uma tarefa que você conclui regularmente é oferecida como uma tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é um trabalho que sua Machine faz sozinha e mostra para você. Use uma tarefa recorrente para "pagar o aluguel no dia primeiro" e uma rotina para "toda sexta-feira, me diga quais negociações esfriaram".
