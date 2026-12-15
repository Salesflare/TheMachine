---
title: Rotinas
area: cards
summary: Trabalho que sua Machine faz sozinha, em uma frequência definida, como um resumo das suas negociações em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: c8e833890b9be29a
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: “toda segunda-feira às 9h, resuma minhas negociações em aberto” ou “todas as manhãs dos dias úteis, liste os e-mails que ainda preciso responder”. Depois, toque em **Adicionar**.

Se você não indicar um horário, ela será executada às 8h. O horário segue o relógio da sua Machine. Na primeira execução, ela recebe um nome curto.

Ao tocar em **Adicionar**, primeiro é feita uma execução de teste para você ver o resultado antes de manter a rotina. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina na frequência definida, **Mudar** testa outras palavras ou um novo nome, e **Cancelar** descarta a rotina.

## Quando algo acontece

Uma rotina também pode ser executada quando uma mensagem chega. Comece com “sempre que”, depois diga o que acontece, uma vírgula e o que fazer: “sempre que um cliente informar um bug, procure relatos existentes no GitHub e prepare um follow-up”. Para adicionar uma condição, use “somente se”: “sempre que chegar uma fatura, somente se for de mais de 1.000, adicione-a à minha planilha”.

A execução de teste é um **Testar com base no histórico**: ela lista as mensagens dos últimos 14 dias que teriam iniciado a rotina, sem executar nada. Em uma caixa de entrada movimentada, ela verifica as centenas de mensagens mais recentes e informa até que data chegou. Se suas mensagens começarem depois, como no caso de uma caixa de e-mail recém-conectada, ela informa a data da primeira mensagem. **Testar com base no histórico** no cartão da rotina faz isso de novo. No cartão, **Quando** e o que acontece aparecem no lugar da frequência.

**Teste na mais recente** executa a rotina de verdade na mensagem mais recente encontrada e mostra o resultado, incluindo o que ela leu e o que deixou de fora. Nada é enviado nem salvo. **Experimente no próximo** usa outra mensagem.

Para executar uma habilidade dessa forma, selecione **Executar quando…** nela em Configurações > Habilidades. O cartão da rotina mostra o nome da habilidade.

A rotina verifica e-mails e chats, a menos que você especifique um serviço (“no Slack”, “por e-mail”) ou reuniões (“um convite de reunião”). Informe um endereço ou domínio (“qualquer pessoa de acme.com”) para acompanhar apenas essas mensagens. Diga o nome de uma empresa, Trabalho ou Pessoal para manter a rotina nessa área.

Ela só verifica mensagens recebidas depois que você a adiciona ou retoma. Nunca é executada com base no histórico importado, no que chega quando uma conta recém-conectada é sincronizada pela primeira vez, nas suas próprias mensagens ou em qualquer coisa criada pela The Machine, como o rascunho de uma rotina.

Cada execução permanece na área das mensagens que a iniciaram: ela lê apenas as mensagens dessa área e usa somente o que a The Machine aprendeu nela. Os rascunhos ficam em uma tarefa para você, como acontece com qualquer rotina.

Primeiro vêm as verificações simples: o tipo de mensagem, quem enviou e a área. Só quando suas instruções exigem uma avaliação, como “informa um bug”, um modelo pequeno de IA lê as mensagens novas, em lotes e com um limite diário, para manter o custo baixo.

Mensagens de uma mesma conversa iniciam uma única execução, e uma conversa que já iniciou uma execução não inicia outra durante 12 horas. Uma mensagem direta do Slack conta como uma conversa; em um canal, cada thread conta como uma conversa. Uma nova resposta do cliente em uma conversa do Intercom conta como uma nova mensagem, e o modelo pequeno lê essa resposta. Se uma execução ainda estiver aguardando, as novas mensagens são incluídas nela.

O cartão informa quantas execuções a rotina inicia por dia: até 50, a menos que você escolha outro número. Em Mudar quando, há a opção Execuções por dia: 20, 50, 100 ou Sem limite. Quando as execuções do dia acabam, o cartão informa Pausado por hoje e conta as mensagens que ficaram de fora. Aumentar o limite retoma a rotina na hora.

Com a opção Sem limite, ainda se aplicam o limite diário de mensagens verificadas pelo modelo pequeno e seu orçamento de uso. O mesmo vale para o orçamento diário de uso de cada rotina: quando ele acaba, a rotina é pausada até amanhã.

**Mudar quando** alterna entre uma frequência e instruções do tipo “sempre que...”. **Pausar** interrompe as verificações. Depois de tocar em **Retomar**, a rotina começa a partir das próximas mensagens recebidas.

## Modelos

Em **Modelos**, na parte inferior de Rotinas, toque em **Adicionar** para ativar uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30. Limpeza de spam é executada a cada hora; Achados de usados, a cada 3 horas; Ligar os pontos e Descobertas, uma vez por semana; e Assinaturas e testes, uma vez por mês. O cartão mostra as instruções, como o de qualquer rotina, e **Editar** permite mudar as instruções ou o nome.

Quando chegam muitos e-mails de newsletters e Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), aparece uma mensagem acima das tarefas informando quantas chegaram e o que a rotina faria, com as opções **Ativar** e **Não, obrigado**.

Limpeza de spam é oferecida da mesma forma quando 5 ou mais e-mails foram movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. Se você tocar em **Não, obrigado**, ela não será oferecida novamente. Isso também vale para um modelo que você já teve.

**Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do último dia. Cada uma tem as opções **Manter** e **Cancelar inscrição**. A opção Cancelar inscrição usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento do seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela a inscrição na página da lista usando o próprio navegador. Você cuida do login, do captcha ou das opções disponíveis na página. A linha informa o motivo e oferece **Abrir página de cancelamento**.

Se você só quer evitar tarefas de uma lista e manter os e-mails dela, diga “Nenhuma mensagem desta lista precisa virar uma tarefa” no chat de uma das mensagens.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails recebidos por um endereço de grupo, como um Google Group, são listados com o nome de quem escreveu, e a inscrição no grupo nunca é cancelada. Se o remetente não tiver uma opção própria de cancelamento, a linha mostra **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Cada um tem as opções **Spam** e **Não é spam**. O Outlook move o spam para a pasta Lixo Eletrônico, e o Gmail marca como spam. A rotina verifica os e-mails a cada hora, então o spam geralmente já estará lá quando você abrir a tarefa. Novas mensagens de spam são adicionadas à mesma tarefa enquanto ela estiver aberta.

Uma conta do Gmail conectada com acesso somente para leitura, como em uma Machine hospedada, não consegue mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcar a mensagem no Gmail, e a The Machine memoriza o remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Remetentes desconhecidos são aqueles para quem você nunca escreveu. Uma mensagem com “Re:” só conta como conversa em uma thread na qual você escreveu. E-mails recebidos por um endereço de grupo, como um Google Group, são associados a quem escreveu, nunca ao grupo.

A rotina não pergunta de novo sobre um remetente que você marcou como **Não é spam** nessa caixa de e-mail. Se uma mensagem de um remetente que você marcou como spam, na tarefa ou na caixa de e-mail, chegar novamente a essa caixa, ela aparecerá na próxima tarefa como **Já marcado como spam**, com **Spam** já selecionado. Um toque confirma.

**Spam** move somente aquele e-mail, nunca o restante da conversa. E-mails recebidos por um grupo ou lista de distribuição são avaliados do zero a cada vez. O que você mesmo moveu para spam também ajuda a rotina a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou dizer sim em [Conversa](talk-live.md). Toque em um remetente para ler o e-mail primeiro: ele continua como não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da internet não carregam, então o remetente não consegue ver que você abriu o e-mail.

A rotina não pergunta de novo sobre remetentes que você já avaliou. Se em um dia não houver newsletters nem spam, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Quando você avaliar todos os remetentes, a tarefa indicará que terminou e mostrará **Marcar como concluída**.

**Resumo diário** seleciona, uma vez por dia, as poucas matérias de newsletters que valem seu tempo e reúne tudo em uma tarefa. Cada item explica em uma linha por que é relevante para você. Toque nele para ler o e-mail ou use **Abrir no seu e-mail**. A rotina considera apenas newsletters, nunca e-mails de pessoas, recibos ou remetentes cuja inscrição você cancelou, e nunca inclui algo que você já leu. Se nada se destacar, nenhuma tarefa será criada.

A rotina aprende o que interessa a você com base no que abre, marca com estrela ou arquiva sem ler, e nas opções **Mais assim** e **Menos assim** de cada item. Os temas que ela seleciona aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um tema com × ou adicione o seu. Os temas tracejados foram aprendidos pela própria rotina. Um novo resumo substitui o que estiver aberto e nunca envia uma notificação.

Ela lê somente o remetente, o assunto e o começo de cada nova newsletter e faz uma pergunta curta sobre eles à sua IA, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Depois que você altera as instruções, a rotina é executada com base nelas, como qualquer outra rotina.

**Aniversários** cria uma tarefa para cada contato próximo que faz aniversário hoje: pessoas para quem você escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de felicitação, preparada no lugar em que você costuma conversar com a pessoa, como o chat dela no WhatsApp ou sua conversa por e-mail, no idioma dela. A mensagem só é enviada quando você envia. Se ninguém fizer aniversário, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários (eventos de aniversário do Google e o calendário Aniversários, lidos todas as manhãs mesmo quando não estão sincronizados, e o calendário Aniversários do Outlook), dos seus contatos do Google em uma Machine auto-hospedada e de um campo de data chamado Birthday de uma pessoa no Graph. Se nenhum deles tiver uma data de aniversário, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar algumas.

**Importar aniversários do Facebook**: quando Aniversários estiver ativado, uma tarefa oferecerá a opção de ler a página de aniversários do Facebook. Toque em **Importar** e a The Machine abrirá a página no próprio navegador, rolará até que todos os meses carreguem e lerá o nome e a data de aniversário de cada amigo. Ela mostrará quantos aniversários encontrou e quais pessoas correspondem a alguém no seu Graph, com base no nome e sobrenome. Se mais de uma pessoa tiver o mesmo nome, ela será ignorada e aparecerá na lista.

Somente **Salvar** guarda os dados na página de cada pessoa: a data de aniversário e a foto de perfil do Facebook, caso a pessoa ainda não tenha uma foto. Uma data de aniversário ou foto que você já tenha definido permanece, e uma foto que a pessoa já tenha nunca é substituída. Nada é escrito no Facebook.

A rotina nunca lê a página de novo sozinha. Para isso, toque em **Importar de novo** na tarefa. É preciso estar conectado ao Facebook no navegador. Se não estiver, toque em **Entrar no Facebook** na tarefa e entre na sua conta. Depois que entrar, a rotina lerá a página sozinha. A The Machine nunca entra na sua conta por você.

Os amigos que não estão no seu Graph são contabilizados, e alguns nomes são mostrados. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de tocar em **Salvar**. Cada pessoa é adicionada com nome e data de aniversário, e nunca é compartilhada com um Fleet de Trabalho. Pessoas cujo nome já está no seu Graph, ou que você excluiu permanentemente, são ignoradas. Os lembretes de aniversário continuam sendo enviados somente para as pessoas com quem você conversa.

Ao tocar em **Desfazer** na tarefa, você remove exatamente essas pessoas, inclusive depois de tocar em **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa. Ela mostra o preço de cada uma, a próxima data de cobrança e um aviso quando um período de teste termina ou o preço aumenta. Só são listadas as assinaturas identificadas com segurança. Se nenhuma for encontrada, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. A rotina não pergunta de novo sobre uma assinatura mantida, a menos que o preço mude. **Cancelar** mostra a página de cancelamento do serviço ou um rascunho pedindo o cancelamento. O e-mail só é enviado quando você envia. Entre uma execução e outra, a rotina verifica as assinaturas diariamente e cria uma tarefa quando faltam 7 dias ou menos para uma cobrança de período de teste ou renovação.

Para concluir o cancelamento no site, como mudar para um plano gratuito, peça isso no chat da tarefa. Esse pedido é sua autorização: a The Machine faz a alteração no próprio navegador, e qualquer coisa além do que você pediu espera sua confirmação. Consulte [Fazer](do-it.md).

**Manter contato** lembra você de procurar alguém próximo de vez em quando, somente quando houver um motivo real. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você conversa diretamente, nos dois sentidos, ao longo de vários meses. Ou toque em **Outra pessoa** para procurar qualquer outra pessoa no seu Graph pelo nome ou endereço. Pressione Enter para adicionar o primeiro resultado, ou Esc para fechar. Contatos de trabalho e colegas não aparecem. Remova alguém com ×.

O lembrete só aparece quando faz muito mais tempo do que o normal desde a última conversa e há algo específico para dizer: novidades que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda não cumprida ou uma mensagem que você nunca respondeu.

Novidades com uma data futura, como uma mudança no próximo mês, são verificadas de novo logo depois dessa data, junto com as mensagens mais recentes da pessoa. A rotina cria uma tarefa com o motivo e uma mensagem curta, preparada no lugar em que você costuma conversar com ela, no idioma dela. A mensagem só é enviada quando você envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana, um por pessoa por mês, e nenhum para alguém com quem você conversou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais tempo antes de lembrar você daquela pessoa. O intervalo aumenta a cada vez.

A rotina nunca envia uma notificação e permanece na área Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca se baseia em trabalho (o que chegou às suas contas de trabalho ou uma promessa ou fato relacionado ao trabalho) e, quando possível, prepara a mensagem em uma conversa fora do trabalho.

**Achados de usados** acompanha uma busca em um site de produtos usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca no site com os filtros que quiser, copie o endereço dos resultados e cole depois de tocar em **Adicionar**. Se quiser, acrescente filtros com suas próprias palavras, como “menos de 300, a até 30 km, sem ‘para peças’”. Cada busca é uma rotina separada, então adicione outra para fazer uma nova busca.

A cada 3 horas, a rotina abre a busca no próprio navegador da The Machine e procura anúncios que ainda não viu. Primeiro, o preço, a distância e os termos que você excluiu são verificados com código simples.

Cada novo anúncio que passar pela verificação é aberto. Sua IA avalia o estado do produto com base na foto e na descrição, e o vendedor com base nas avaliações, na nota e no tempo de existência da conta. Os anúncios interessantes aparecem em uma única tarefa, cada um com foto, título, preço e uma avaliação de uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos anúncios são adicionados ao topo, a quantidade aumenta e você recebe outra notificação, porque as boas ofertas acabam rápido. Marque a tarefa como concluída para que o próximo anúncio inicie uma nova tarefa. Uma execução sem anúncios interessantes não muda nada.

A rotina é cuidadosa e mantém o custo baixo: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação é uma pergunta curta à sua IA com uma foto. Na primeira execução, a rotina verifica os anúncios mais recentes e considera os demais como já vistos. Assim, nas execuções seguintes, ela traz apenas o que for novo.

Se o site pedir para você entrar, mostrar uma verificação de robô ou impedir a leitura, uma tarefa avisará você e mostrará **Abrir** para visualizar a página no navegador da The Machine. Entre ou conclua a verificação por conta própria. Na próxima execução, a rotina tentará ler a página de novo. A The Machine nunca entra na sua conta nem resolve verificações por você, e nunca entra em contato com vendedores, dá lances ou compra.

**Alterar busca** no cartão da rotina permite usar um novo endereço ou novos filtros. **Mudar quando** permite escolher outra frequência, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas on-line nos seus e-mails e identifica o que você compra repetidamente, como café, ração para animais ou vitaminas. Quando é provável que esteja na hora de comprar algo de novo, a rotina cria uma tarefa com o produto, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [o checkout da loja](shop.md) com o mesmo produto e a mesma quantidade, quando a The Machine consegue confirmar que encontrou o produto certo. Caso contrário, abre a página do produto na loja. Confira o pedido e pague na página da loja. A The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo produto em intervalos regulares. Por isso, uma compra única ou um intervalo fora do padrão não gera uma tarefa. Por enquanto, ela lê pedidos de lojas que usam Shopify. Sua IA lê somente novos e-mails de pedidos dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações. Comprar o produto de novo fecha a tarefa aberta.

**Ligar os pontos** lê lado a lado suas conversas recentes uma vez por semana, procurando tarefas que só aparecem quando conversas separadas são analisadas em conjunto. Por exemplo, três clientes relatam o mesmo bug e outra conversa tem a solução, ou uma data familiar coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana. Cada uma cita as mensagens que relaciona e inclui um rascunho ou plano pronto. Trabalho e Pessoal nunca são misturados. Se a relação não for clara, a data já tiver passado ou uma tarefa já cobrir o assunto, nenhuma tarefa será criada. Conversas que a rotina já relacionou não serão relacionadas de novo. Se não houver nada claro durante a semana, ela mostrará **Nada de novo**.

A rotina lê cada conversa uma vez e só a lê novamente quando chega uma nova mensagem. Assim, o uso semanal da sua IA se limita a algumas perguntas curtas. **Rodar agora** executa a rotina na hora. **Testar** em **Editar** mostra o que ela criaria, sem criar tarefas.

**Descobertas** pesquisa na web uma vez por semana coisas que podem mudar o que você faz: um subsídio ou prazo relacionado ao seu trabalho, uma regra que afeta um projeto ou uma ferramenta melhor para um problema nas suas tarefas. A rotina usa seus projetos, tarefas abertas há dias, o que aprendeu sobre você e seus interesses no resumo. É comum não encontrar nada. Nesse caso, nenhuma tarefa é criada.

Trabalho e Pessoal são analisados separadamente. Cada descoberta vira uma tarefa discreta na área correspondente, com uma explicação curta e links para as fontes. A rotina nunca pesquisa a mesma coisa duas vezes na semana nem mostra a mesma página duas vezes. Ao tocar em **Não precisa** e informar um motivo, você orienta a rotina. Duas descobertas sobre o mesmo assunto fazem com que ela pare de procurar esse assunto. **Fazer** em uma descoberta apenas lê e prepara um rascunho. Inscrever-se ou enviar algo exige sua autorização.

O que uma pesquisa envia se limita a palavras simples em inglês, palavras dos temas do seu resumo e este ano ou o próximo, como “small software firm innovation grant”. Todo o restante fica de fora: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. As palavras que você alterar orientam a pesquisa, mas ela continua sendo executada com o próprio código, e essas alterações nunca mudam o que uma pesquisa pode enviar.

As pesquisas são feitas pelo mecanismo de busca na web que sua Machine já usa. Cada execução tem um limite de pesquisas e de uso de IA e é interrompida quando atinge esse limite.

Enquanto a rotina de um modelo mantiver as instruções originais, ela será executada com o próprio código, sem usar seu plano de IA. A Limpeza de spam, por exemplo, primeiro lista com código os novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra algum. Manter contato só faz perguntas sobre uma ou duas pessoas selecionadas. Um novo nome mantém esse funcionamento. Depois que você altera as instruções, a rotina é executada com base nelas, como qualquer outra rotina.

Limpeza de newsletters e Limpeza de spam continuam criando a mesma tarefa, com uma opção para cada e-mail. Uma rotina de Aniversários editada mostra o resultado e no máximo um rascunho, em vez de criar uma tarefa por pessoa. **Voltar ao modelo** em **Editar** restaura as instruções originais.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e coloca o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma execução que não funcionou, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como o X no navegador. Elas não enviam mensagens, respondem, publicam nem alteram nada. Elas abrem páginas encontradas no que leram ou em uma pesquisa, endereços simples de páginas e sites conhecidos. Nunca abrem um endereço inventado para carregar o conteúdo lido. Somente um modelo pode alterar e-mails, e apenas o que você confirmar na tarefa correspondente.

Quando a rotina precisa publicar ou enviar uma mensagem, ela faz tudo até essa etapa e mostra o rascunho, por exemplo, **Publicaria no X:**. Depois de uma execução real, o rascunho vira uma tarefa para você aprovar. Uma execução de teste apenas o mostra.

O nome da tarefa indica o assunto e onde ela será publicada. **Da sua rotina**, abaixo do nome, abre a rotina. O botão indica a etapa, como **Preparar publicação**. Ele prepara o conteúdo, mas não publica nada. Você publica a partir do resultado. Se a The Machine não puder publicar por você, o botão abre a página onde você pode fazer isso.

A tarefa começa na área da conta usada para publicá-la, como Trabalho para a conta da sua empresa no X, então ela nunca pede para ser movida.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, selecionadas com base no que a rotina faz. Somente as habilidades relevantes são lidas por completo. O resultado as lista em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar nada.

Suas rotinas aparecem em **Suas rotinas**, abaixo das sugestões. Resultados longos são recolhidos em uma prévia curta. **Mostrar mais** ou um toque no resultado abre o texto completo.

Cada execução conhece o resultado anterior e, por isso, pode dizer o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para a parte da leitura que é sempre igual, como quais e-mails ou alterações do GitHub verificar. Nas próximas execuções, essa parte é feita primeiro, com código simples. A IA só seleciona o que importa e escreve o resultado, usando menos tokens. A receita só lê. Se deixar de funcionar, a rotina faz a leitura por conta própria e corrige a receita. Ela aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, uma execução perdida não fica na fila: somente a mais recente é executada, uma vez. Cada data é processada uma vez, mesmo depois de uma reinicialização.

As rotinas são executadas uma de cada vez e aguardam quando o uso do seu plano de IA está baixo, como todo trabalho em segundo plano. **Rodar agora** executa a rotina na hora, antes das execuções programadas. O resultado aparece no cartão quando estiver pronto. Se uma execução travar ou não puder começar naquele dia, ela aparecerá como não funcionou, e a próxima execução tentará de novo.

## Alterar ou interromper uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** permite mudar o nome e o que ela faz. A frequência e os resultados anteriores não mudam. **Mudar quando** permite definir uma nova frequência com suas próprias palavras, como “todos os dias úteis às 8h”. As duas opções têm **Salvar** e **Cancelar**. No computador, Esc ou um clique fora da janela também cancela.

Em **Editar**, **Testar** executa as novas instruções uma vez e mostra o resultado. A rotina continua como estava até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas, e nada do que acontecer durante a pausa será executado depois. **Parar** encerra uma rotina permanentemente.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e a observação vale para todas as execuções, como “nunca use emoji”, a tarefa oferece **Mudar também a rotina**, na própria tarefa e no chat, abaixo da resposta. Ela mostra o que será alterado nas instruções. A rotina só muda quando você toca em **Mudar**. **Deixar como está** mantém tudo igual. Se a alteração for apenas para aquele rascunho, essa opção não aparece.

## Avançado: etapas de script

Não é preciso escrever um script: diga com suas próprias palavras o que a rotina deve fazer, e sua Machine decide como fazer.

Para usuários avançados, uma rotina também pode executar seus próprios comandos na sua Machine. No menu ⋯, selecione **Avançado: etapas de script**. **Editar** mostra as etapas somente quando a rotina já tem alguma. **Buscar dados** executa primeiro um comando na pasta dele, ou na sua pasta pessoal se nenhuma pasta for especificada, por no máximo o tempo definido em segundos. O que o comando exibe é enviado para a execução usar. Se não houver instruções, o que o comando exibe será o resultado.

**Verificação** recebe o resultado como entrada depois da execução. Se o comando terminar com um erro, a execução mostrará **Não funcionou** e a mensagem da verificação. Se um comando de Buscar dados falhar, o resultado será o mesmo.

Um comando deve estar em uma linha e é executado sem um shell: não use pipes nem variáveis. As etapas de script são suas e só podem ser definidas no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e informam isso. Mesmo assim, elas não enviam nem salvam nada. Uma rotina nunca envia nada, então uma etapa de script deve apenas ler.

## Dos seus jobs do OpenClaw

Se você já criou jobs agendados no OpenClaw, sua Machine os lê (nunca os altera) e oferece como rotinas, em **Sugerido**, os que forem adequados. Cada um foi executado uma vez, então você pode ver um resultado real.

A rotina mantém as correções que você fez no job e exclui o que ele enviou ou publicou. Se um job executou um script ou leu o conteúdo coletado por um script, ele é incluído como Buscar dados. **Adicionar** cria uma rotina, e **Não, obrigado** faz com que ela nunca pergunte de novo sobre aquele job. Um job que lembra você de fazer algo aparece em Tarefas como uma sugestão de tarefa recorrente.

Antes de adicionar uma sugestão, **Editar** e **Mudar quando**, no menu ⋯, permitem alterá-la como qualquer rotina. **Rodar de novo** executa a rotina com as instruções atuais para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela só lê, é executada uma vez por toque e substitui o resultado anterior pelo novo.

No máximo três sugestões ficam disponíveis de cada vez. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. O job só é desativado quando você toca em **Desativar**. Você pode ativá-lo novamente no OpenClaw. **Manter** deixa os dois em execução.

## Com base no que você faz

Sua Machine também identifica tarefas que você faz com frequência e as oferece como rotinas em **Sugerido**, mesmo sem OpenClaw. Ela procura:

- o mesmo pedido três vezes seguidas ou mais, como “resuma os chamados de suporte em aberto” toda segunda-feira;
- um e-mail que você envia com frequência, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como mensagens da escola e de clubes para seu parceiro ou parceira. Um resumo semanal para essa pessoa evita que você precise encaminhá-las;
- o mesmo pedido que você responde com frequência, como uma aprovação mensal para a mesma pessoa.

Cada sugestão informa o que encontrou, como “Pedido feito 4 vezes seguidas” ou “6 e-mails encaminhados para Sam em 3 semanas”, e já foi executada uma vez para você ver um resultado real. Pense em um resumo da equipe, um briefing antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um panorama dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere algo específico para você e claramente útil: um resumo de notícias baseado somente nas suas próprias newsletters, nunca um resumo genérico. Se nada for adequado, nenhuma sugestão será criada.

Ela verifica no máximo uma vez por dia e mostra no máximo uma nova sugestão por semana, sem enviar uma notificação. **Não, obrigado** impede que aquela sugestão apareça de novo. Encaminhamentos e respostas continuam na conta de onde foram enviados, então Trabalho e Pessoal não se misturam. Tudo permanece na sua Machine. Uma tarefa que você conclui com frequência aparece como uma sugestão de tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é um trabalho que sua Machine faz sozinha e mostra para você. Use uma tarefa recorrente para “pagar o aluguel no dia primeiro” e uma rotina para “toda sexta-feira, me diga quais negociações esfriaram”.
