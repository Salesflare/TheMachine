---
title: Rotinas
area: cards
summary: Tarefas que sua Machine faz sozinha, no ritmo que você definir, como um resumo das oportunidades abertas toda segunda-feira. Ela só lê.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 3aedb98c1f81442c
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga, em uma linha, o que ela deve fazer e quando: "toda segunda-feira às 9h, resuma minhas oportunidades abertas" ou "todas as manhãs dos dias úteis, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Se você não definir um horário, a rotina será executada às 8h. O horário segue o relógio da sua Machine. Na primeira execução, ela recebe um nome curto.

Ao tocar em **Adicionar**, a rotina é testada primeiro para você ver o resultado antes de mantê-la. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina no ritmo definido, **Mudar** testa outras palavras ou um nome novo, e **Cancelar** descarta a rotina.

## Pedir uma rotina no chat

No chat de uma tarefa, no seu chat com The Machine ou em [Conversa](talk-live.md), basta pedir: "podemos repetir isso toda semana?", "fique de olho nisso", "faça isso toda primeira segunda-feira até 15 de junho". A rotina começa na hora, sem teste, e o chat mostra o nome, o ritmo e o próximo horário, com as opções **Abrir** e **Mudar**.

Uma rotina pedida em uma tarefa usa essa tarefa como base: em cada execução, ela lê o resultado da tarefa e vê para quem você já escreveu, para não mandar a mesma mensagem duas vezes. A tarefa mostra "Repete toda quarta-feira", mesmo depois de concluída. Toque nela para abrir a rotina.

Quando uma execução tiver mensagens para escrever, até três serão reunidas em uma tarefa, prontas para você ler e **Enviar**. Nada é enviado automaticamente. Se o resultado não incluir uma mensagem, você recebe uma notificação. Se a execução não encontrar nada novo, ela não avisa.

Peça informações sobre as rotinas do mesmo jeito: "o que você faz por mim toda semana?", "mude para as 9h", "pause", "execute agora", "pare de repetir". Quando uma resposta disser que algo está agendado, está mesmo: The Machine confere a resposta com suas rotinas antes de você vê-la.

## Quando algo acontece

Uma rotina também pode ser executada quando chega uma mensagem. Comece com "sempre que", depois diga o que acontece, uma vírgula e o que fazer: "sempre que um cliente relatar um bug, verifique se já há relatos no GitHub e prepare um follow-up". Para adicionar uma condição, use "só se": "sempre que chegar uma fatura, só se for acima de 1.000, adicione-a à minha planilha".

O teste é um **Testar com base no histórico**: ele lista as mensagens dos últimos 14 dias que teriam iniciado a rotina, sem executar nada. Em uma caixa de entrada movimentada, ele verifica as últimas centenas de mensagens e informa até que data conseguiu voltar. Se suas mensagens começarem mais tarde, por exemplo, porque você acabou de conectar uma caixa de e-mail, ele informa quando elas começam. A opção **Testar com base no histórico** no cartão da rotina repete o teste. O cartão mostra **Quando** e o que acontece, em vez do ritmo.

Depois, **Teste na mais recente** executa a rotina de verdade na mensagem mais recente encontrada e mostra o resultado, o que foi lido e o que ficou de fora. Nada é enviado nem salvo. **Experimente no próximo** usa outra mensagem.

Para executar uma habilidade desse jeito, escolha **Executar quando…** nela em Aprendizado > Habilidades. O cartão da rotina mostra o nome da habilidade.

A rotina verifica e-mails e chats, a menos que suas palavras indiquem um serviço ("no Slack", "por e-mail") ou reuniões ("um convite para reunião"). Indique um endereço ou domínio ("qualquer pessoa de acme.com") para monitorar apenas essas mensagens. Indique uma empresa, Trabalho ou Pessoal para limitar a rotina a essa área.

A rotina só verifica mensagens que chegam depois que você a adiciona ou retoma. Ela nunca é executada com base no histórico importado, no que chega quando uma conta recém-conectada sincroniza pela primeira vez, nas suas próprias mensagens ou em qualquer coisa criada por The Machine, como o rascunho de uma rotina.

Cada execução fica na área das mensagens que a iniciaram: ela lê apenas as mensagens dessa área e usa somente o que The Machine aprendeu nela. Os rascunhos ficam em uma tarefa para você, como os de qualquer rotina.

Primeiro, são feitas verificações simples: o tipo de mensagem, quem a enviou e a área a que pertence. Só quando suas palavras exigem uma avaliação, como "relatar um bug", um modelo pequeno de IA lê as mensagens novas, em lotes e com um limite diário, para reduzir os custos.

As mensagens de uma conversa iniciam uma única execução, e uma conversa que já iniciou uma execução não inicia outra por 12 horas. Uma mensagem direta no Slack conta como uma conversa; em um canal, cada thread conta como uma conversa. Uma nova resposta de cliente em uma conversa no Intercom conta como uma nova mensagem, que o modelo pequeno lê. Se uma execução ainda estiver aguardando, ela inclui as mensagens novas.

O cartão mostra quantas execuções a rotina inicia por dia: até 50, a menos que você escolha outro número. Em **Mudar quando**, você pode escolher Execuções por dia: 20, 50, 100 ou Sem limite. Quando todas as execuções do dia forem usadas, o cartão mostrará Pausada por hoje e contará as mensagens que ficaram de fora. Aumentar o limite faz a rotina voltar a funcionar na hora.

Mesmo com Sem limite, ainda valem o limite diário de mensagens verificadas pelo modelo pequeno, seu limite de uso e o limite diário de uso de cada rotina. Quando o limite de uma rotina acabar, ela será pausada até amanhã.

**Mudar quando** alterna entre um ritmo e uma instrução no formato "sempre que...". **Pausar** interrompe a verificação. Depois de **Retomar**, a rotina começa com as próximas mensagens recebidas.

## Modelos

Em **Modelos**, na parte de baixo de Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30. Limpeza de spam é executada a cada hora, Achados de usados a cada 3 horas, Ligar os pontos, O que mudou? e Descobertas uma vez por semana, e Assinaturas e testes uma vez por mês. O cartão mostra as instruções da rotina, como em qualquer outra, e **Editar** permite alterá-las ou mudar o nome.

Quando chegam muitas newsletters e Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), uma mensagem acima das tarefas informa quantas chegaram e o que a rotina faria, com as opções **Ativar** e **Não, obrigado**.

Limpeza de spam é oferecida da mesma forma quando 5 ou mais e-mails foram movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. **Não, obrigado** impede que ela seja oferecida novamente. Um modelo que você já teve nunca será oferecido de novo.

**Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do último dia. Cada uma tem as opções **Manter** e **Cancelar inscrição**. Para cancelar a inscrição, a rotina usa o link de cancelamento em um clique da lista ou envia um e-mail de cancelamento do seu endereço, se o envio estiver ativado. Caso contrário, The Machine cancela a inscrição na página da lista pelo próprio navegador. Você cuida de qualquer login, captcha ou escolha necessária. A linha informa o motivo e mostra **Abrir página de cancelamento**.

Se você só quer impedir que uma lista gere tarefas, mas quer continuar recebendo os e-mails, diga "Esta lista não precisa gerar tarefas" no chat de uma das mensagens.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails recebidos por um endereço de grupo, como um Grupo do Google, aparecem em nome de quem escreveu e nunca cancelam sua inscrição no grupo. Se o remetente não tiver uma opção de cancelamento, a linha mostrará **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Cada um tem as opções **Spam** e **Não é spam**. O Outlook move o spam para a pasta Lixo Eletrônico, e o Gmail o marca como spam. A rotina verifica os e-mails a cada hora, então o spam geralmente aparece antes de você chegar até ele. Mensagens novas de spam são adicionadas à mesma tarefa enquanto ela estiver aberta.

Quando o Gmail está conectado em modo somente leitura, como em uma Machine hospedada, não é possível mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcar a mensagem no Gmail, e The Machine memoriza o remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostrará **Conectar e-mail** em vez de **Adicionar**.

Um remetente é considerado desconhecido se você nunca escreveu para ele. Uma mensagem com "Re:" só conta como conversa se estiver em uma thread na qual você escreveu. E-mails recebidos por um endereço de grupo, como um Grupo do Google, são associados a quem escreveu, nunca ao grupo.

Não voltaremos a perguntar sobre um remetente que você marcou como **Não é spam** nessa caixa de entrada. Se uma mensagem de um remetente que você marcou como spam, na tarefa ou na sua caixa de entrada, chegar novamente nessa caixa, ela aparecerá na próxima tarefa como **Já marcado como spam**, com **Spam** selecionado. Basta tocar uma vez para confirmar.

**Spam** move apenas aquele e-mail, nunca o restante da conversa. E-mails recebidos por um grupo ou lista de e-mails são analisados do zero a cada vez. O que você mesmo moveu para spam também ajuda a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou dizer sim em [Conversa](talk-live.md). Toque no remetente para ler o e-mail primeiro: ele continuará não lido e nada mudará. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, imagens da web não carregam, para que o remetente não saiba que você abriu a mensagem.

Não voltaremos a perguntar sobre remetentes que você já avaliou. Se não houver newsletters ou spam em um dia, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Depois que você decidir sobre todos os remetentes, a tarefa indicará que foi concluída e mostrará **Marcar como concluída**.

**Resumo diário** seleciona, uma vez por dia, as poucas partes de newsletters que valem seu tempo e as reúne em uma tarefa. Cada uma explica em uma linha por que é relevante para você. Toque nela para ler o e-mail ou use **Abrir no seu e-mail**. A rotina considera apenas newsletters, nunca e-mails de pessoas, recibos ou remetentes cuja inscrição você cancelou, e nunca inclui algo que você já leu. Se nada se destacar, nenhuma tarefa será criada.

A rotina aprende o que interessa para você com base no que abre, marca com estrela ou arquiva sem ler, além das opções **Mais assim** e **Menos assim** em cada seleção. Os tópicos que ela seleciona aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um tópico com × ou adicione o seu. Os tópicos tracejados foram identificados pela rotina. Um novo resumo substitui o que estiver aberto, e nunca envia uma notificação.

A rotina lê apenas o remetente, o assunto e o começo de cada newsletter nova, e faz uma pergunta curta sobre elas à sua IA, com um limite diário para reduzir os custos. **Mudar quando** define o horário. Depois que você altera as instruções, a rotina passa a funcionar como qualquer outra, com base nas suas palavras.

**Aniversários** cria uma tarefa para cada pessoa próxima que faz aniversário hoje: pessoas para quem você mesmo escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de aniversário, preparada no lugar onde você costuma conversar com a pessoa, como o chat dela no WhatsApp ou sua conversa por e-mail, no idioma dela. A mensagem só é enviada quando você a envia. Se ninguém fizer aniversário naquele dia, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários (eventos de aniversário do Google e o calendário Aniversários, que é lido todas as manhãs mesmo quando não está sincronizado, e o calendário Aniversários do Outlook), dos seus contatos do Google em uma Machine hospedada por você e de um campo de data chamado Birthday em uma pessoa no Graph. Se ainda não houver nenhum aniversário nessas fontes, o resultado mostrará **Ainda não há informações de aniversário** e explicará como adicionar algumas.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferecerá a leitura da página de aniversários do Facebook. Toque em **Importar**. The Machine abrirá a página no próprio navegador, rolará até carregar todos os meses e lerá o nome e o aniversário de cada amigo. Ela mostrará quantos aniversários encontrou e quais pessoas correspondem a pessoas no seu Graph, comparando nome e sobrenome. Se mais de uma pessoa tiver o mesmo nome, ela será ignorada e listada.

Somente **Salvar** adiciona os dados à página de cada pessoa: o aniversário e a foto do perfil do Facebook, se a pessoa ainda não tiver uma foto. Os aniversários ou fotos adicionados por você não são alterados, e uma foto que a pessoa já tenha nunca é substituída. Nada é escrito no Facebook.

A rotina nunca importa aniversários de novo por conta própria. Para fazer isso, use **Importar de novo** na tarefa. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e faça login por lá. Depois que você entrar, a rotina lê a página automaticamente. The Machine nunca faz login por você.

A rotina também conta os amigos que não estão no seu Graph e mostra alguns nomes. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de tocar em Salvar. Cada pessoa é adicionada com nome e aniversário, sem compartilhar nada com um Fleet de Trabalho. Pessoas cujo nome já esteja no seu Graph, ou que você tenha excluído permanentemente, são ignoradas. Os lembretes de aniversário continuam sendo enviados apenas para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa. Ela mostra o preço de cada uma, a próxima data de cobrança e um aviso se um teste estiver acabando ou se o preço aumentar. A lista inclui apenas as assinaturas que a rotina consegue identificar com segurança. Se não encontrar nenhuma, não cria uma tarefa.

Escolha **Manter** ou **Cancelar** para cada assinatura. Uma assinatura mantida não será incluída novamente, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento, que só será enviado quando você enviar. Entre as execuções, a rotina verifica as assinaturas diariamente e cria uma tarefa quando um teste ou uma renovação tiver cobrança prevista para os próximos 7 dias.

Para concluir a ação no site da empresa, como mudar para um plano gratuito, peça isso no chat da tarefa. Seu pedido vale como autorização: The Machine faz a ação no próprio navegador, mas qualquer coisa além do que você pediu aguarda sua confirmação. Consulte [Fazer](do-it.md).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, mas só quando houver um motivo concreto. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você mesmo conversa, nos dois sentidos, há meses. Ou toque em **Outra pessoa** para procurar pelo nome ou endereço de qualquer pessoa no seu Graph. Pressione Enter para adicionar o principal resultado, ou Esc para fechar. Contatos de trabalho e colegas não aparecem. Remova alguém com ×.

A rotina só envia um lembrete quando faz muito mais tempo do que o normal desde a última conversa e há algo específico para dizer: uma novidade que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda pendente ou uma mensagem que você nunca respondeu.

Se a novidade tiver uma data futura, como uma mudança no próximo mês, a rotina verifica a situação novamente logo depois dessa data, usando as mensagens mais recentes. Ela cria uma tarefa com o motivo e uma mensagem curta preparada no lugar onde você costuma conversar com a pessoa, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana e um por pessoa por mês. Ela não envia lembretes para quem você contatou recentemente. Ao tocar em **Não precisa** em um lembrete, você aumenta o intervalo até o próximo lembrete para essa pessoa. O intervalo aumenta ainda mais a cada vez.

A rotina nunca envia notificações e permanece na área Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca usa conteúdo de trabalho como base (o que chegou às suas contas de trabalho ou uma promessa ou informação sobre o trabalho) e, quando possível, prepara a mensagem em uma conversa fora do trabalho.

**Achados de usados** monitora uma busca em um site de usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca no site com os filtros desejados, copie o endereço dos resultados e cole-o depois de tocar em **Adicionar**. Se quiser, acrescente filtros com suas próprias palavras, como “menos de 300, até 30 km, sem ‘para peças’”. Cada busca é uma rotina separada, então adicione outra rotina para a próxima busca.

A cada 3 horas, a rotina abre a busca no navegador da própria The Machine e procura anúncios que ainda não viu. Primeiro, ela verifica o preço, a distância e as palavras que você excluiu, usando código simples.

A rotina abre cada anúncio novo que passar pelos filtros. Sua IA avalia o estado do produto com base na foto e na descrição, e analisa o vendedor com base nas avaliações, na nota e no tempo de existência da conta. Os anúncios interessantes são reunidos em uma tarefa, cada um com foto, título, preço e uma avaliação em uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos achados são adicionados ao topo, o total aumenta e você recebe outra notificação, porque as boas ofertas acabam rápido. Marque a tarefa como concluída para que o próximo achado inicie uma nova. Se uma execução não encontrar nada interessante, nada muda.

A rotina é cuidadosa e econômica: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação é uma pergunta curta para sua IA, com uma foto. Na primeira execução, ela verifica os anúncios mais recentes e considera os demais já vistos. Assim, nas próximas execuções, mostra apenas o que for novo.

Se o site pedir para você entrar, mostrar uma verificação de robô ou impedir a leitura, uma tarefa avisará, com a opção **Abrir** para ver a página no navegador da The Machine. Entre ou conclua a verificação por conta própria. A próxima execução tentará ler a página de novo. The Machine nunca entra em uma conta nem resolve uma verificação por você. Ela também nunca entra em contato com vendedores, dá lances ou compra produtos.

**Alterar busca** no cartão da rotina permite inserir um novo endereço ou mudar os filtros. **Mudar quando** permite definir outro ritmo, como "a cada 6 horas".

**Recompras** lê as confirmações de pedidos de lojas online na sua caixa de e-mail e identifica o que você compra repetidamente, como café, ração ou vitaminas. Quando um produto provavelmente estiver perto de acabar, a rotina cria uma tarefa com o produto, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [o checkout da loja](shop.md) com o mesmo produto e a mesma quantidade, quando The Machine consegue confirmar que encontrou o produto certo. Se não conseguir, abrirá a página do produto. Confira o pedido e pague na página da loja. The Machine nunca compra nada por você.

A rotina precisa identificar pelo menos três pedidos do mesmo produto, feitos em intervalos regulares. Por isso, uma compra única ou um intervalo fora do comum não gera uma tarefa. No momento, ela lê lojas que usam Shopify. Sua IA lê apenas novos e-mails de pedido dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações. Quando você compra o produto de novo, a tarefa aberta é encerrada.

**Ligar os pontos** analisa lado a lado suas conversas recentes uma vez por semana e procura relações que só aparecem quando conversas diferentes são reunidas. Por exemplo, três clientes relatam o mesmo bug e outra conversa traz a solução, ou uma data de família coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana. Cada uma cita as mensagens relacionadas e inclui um rascunho ou plano pronto. Trabalho e Pessoal nunca são misturados. Se a relação for fraca, a data já tiver passado ou uma tarefa já cobrir o assunto, nenhuma tarefa será criada. Conversas que já foram relacionadas não serão relacionadas de novo. Se não encontrar nada relevante naquela semana, a rotina mostrará **Nada de novo**.

A rotina lê cada conversa uma vez e só volta a lê-la quando chega uma mensagem nova. Assim, o uso da sua IA fica limitado a algumas perguntas curtas por semana. **Rodar agora** executa a rotina na hora. **Testar** em **Editar** mostra o que ela criaria, sem criar tarefas.

**O que mudou?** compara mensagens novas com as antigas uma vez por semana, nos seus e-mails e chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e outros), inclusive entre serviços. Por exemplo, uma mensagem no WhatsApp pode mudar o sentido de algo que foi dito em um e-mail meses atrás. Trabalho e Pessoal nunca são comparados. A rotina ainda não está disponível para todo mundo: ela aparece em Modelos apenas nas Machines em que foi ativada.

Um recurso que você lançou pode eliminar uma objeção de um comprador, uma recomendação pode atender a uma nova necessidade ou uma decisão que você explicou pode se basear em uma suposição que já não vale.

Uma tarefa explica com clareza o que mudou e em relação a quê, por exemplo: "A Acme agora diz que a exportação está disponível. No e-mail de março, disse que ainda não estava" ou "sua mensagem de março no WhatsApp". Ela também mostra as duas mensagens e um rascunho ou comparação.

Nada é enviado automaticamente. Atualizações, aniversários, newsletters e notícias sem mudanças não geram tarefas. Ao tocar em **Não precisa**, você descarta aquela conversa anterior, mesmo que chegue outra atualização. A rotina analisa uma amostra e cria no máximo quatro tarefas por semana, então pode não encontrar todas as relações. **Parar** encerra as verificações.

**Descobertas** pesquisa na web uma vez por semana para encontrar algo que possa mudar o que você faz: um subsídio ou prazo relacionado ao seu trabalho, uma regra que afeta um projeto ou uma ferramenta melhor para resolver um problema nas suas tarefas. A rotina usa seus projetos, tarefas que continuam abertas por dias, o que aprendeu sobre você e seus interesses no resumo. É comum não encontrar nada. Nesse caso, nenhuma tarefa será criada.

Trabalho e Pessoal são analisados separadamente. Cada descoberta é uma tarefa discreta na área correspondente, com uma explicação curta e links para as fontes. A rotina nunca pesquisa a mesma coisa duas vezes na semana nem mostra a mesma página duas vezes. Ao tocar em **Não precisa** e explicar o motivo, você orienta a rotina. Duas descobertas sobre o mesmo tema fazem com que ela pare de pesquisar esse assunto. **Fazer** em uma descoberta serve apenas para ler e preparar um rascunho. Qualquer cadastro ou envio aguarda sua autorização.

As buscas usam apenas palavras em inglês simples, palavras dos tópicos do seu resumo e o ano atual ou o próximo, como “subsídio de inovação para pequena empresa de software”. Todas as outras palavras ficam de fora: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. Alterar as palavras muda o que a rotina procura, mas ela continua usando o próprio código, e essas alterações nunca mudam o que uma busca pode enviar.

As buscas usam o serviço de pesquisa na web que sua Machine já tem. Cada execução tem um limite de buscas e de uso da IA e para quando atinge esse limite.

Enquanto a rotina de um modelo mantiver as instruções do modelo, ela usará o próprio código, sem consumir seu plano de IA. Por exemplo, Limpeza de spam primeiro lista em código os novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra algum. Manter contato só pergunta sobre uma ou duas pessoas selecionadas. Se você mudar as instruções, a rotina passa a funcionar como qualquer outra, com base nas suas palavras.

Limpeza de newsletters e Limpeza de spam continuam criando uma tarefa com uma opção para cada e-mail. Se você editar Aniversários, o resultado incluirá no máximo um rascunho, em vez de uma tarefa por pessoa. **Voltar ao modelo** em **Editar** restaura as instruções originais.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e coloca o resultado na página Rotinas. Cada resultado indica **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma execução malsucedida, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam mensagens, respondem, publicam nem alteram nada. Elas abrem páginas encontradas no conteúdo que leram ou em uma busca, endereços de páginas comuns e sites conhecidos, nunca um endereço inventado para transportar o que leram. Somente um modelo altera e-mails, e apenas o que você confirmar na tarefa correspondente.

Quando o trabalho de uma rotina termina com uma publicação ou mensagem, ela executa tudo até essa etapa e mostra o rascunho, por exemplo, **Publicaria no X:**. Depois de uma execução real, o rascunho aparece em uma tarefa para você aprovar. Um teste mostra apenas o rascunho.

O nome indica o assunto e onde a rotina será executada. A opção **Da sua rotina**, logo abaixo, abre a rotina. O botão identifica a etapa, como **Preparar publicação**. Ele prepara a publicação, mas não publica nada. Você pode publicar pelo resultado. Se The Machine não puder publicar por você, o botão abrirá a página para você fazer isso.

A tarefa começa na área da conta pela qual será enviada, como Trabalho para a conta da sua empresa no X, então nunca será necessário pedir para movê-la.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, escolhidas de acordo com o que a rotina faz. Apenas as habilidades relevantes são lidas por inteiro. O resultado lista essas habilidades em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar nada.

Suas rotinas aparecem em **Suas rotinas**, abaixo das sugestões. Um resultado longo é recolhido em uma prévia curta. Toque nele ou em **Mostrar mais** para abri-lo.

Cada execução leva em conta o último resultado, então pode dizer o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para a parte da leitura que se repete, como quais e-mails ou alterações no GitHub verificar. Nas próximas execuções, essa parte é feita primeiro com código simples. A IA só seleciona o que importa e redige o resultado, usando menos tokens. A receita só lê. Se parar de funcionar, a rotina faz a leitura por conta própria e corrige a receita. Ela aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, as execuções perdidas não se acumulam. Apenas a mais recente é executada, uma vez. Cada data gera uma única execução, mesmo depois de uma reinicialização.

As rotinas são executadas uma por vez e aguardam quando o uso do seu plano de IA está baixo, como todo trabalho em segundo plano. **Rodar agora** executa a rotina na hora, antes das execuções agendadas. O resultado aparece no cartão quando estiver pronto. Se uma execução travar ou não puder começar naquele dia, ela será marcada como malsucedida e a próxima execução tentará de novo.

## Alterar ou parar uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** permite mudar o nome e o que ela faz. O horário e os resultados anteriores são mantidos. **Mudar quando** permite definir um novo ritmo com suas próprias palavras, como "todos os dias úteis às 8h". As duas opções têm **Salvar** e **Cancelar**. No computador, Esc ou um clique fora da janela também cancela.

Em **Editar**, **Testar** executa as novas instruções uma vez e mostra o resultado ali. A rotina continua como estava até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. As rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas. Nada que tenha deixado de ser executado durante a pausa será executado depois. **Parar** encerra a rotina de vez.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma rotina para adicionar outra.

Ao usar **Pedir mudanças** em uma tarefa da rotina ou escrever no chat dela, se o comentário for sobre todas as execuções, como "nunca use emojis", a tarefa oferecerá **Mudar também a rotina**, tanto na tarefa quanto no chat, abaixo da resposta. Ela mostra as alterações nas instruções da rotina, que só serão aplicadas quando você tocar em **Mudar**. **Deixar como está** mantém tudo igual. Se a correção for apenas para aquele rascunho, essa opção não será oferecida.

## Avançado: etapas de script

Não é necessário usar scripts: diga com suas próprias palavras o que a rotina deve fazer, e sua Machine cuida do resto.

Se você já tem experiência, também pode configurar uma rotina para executar seus próprios comandos na sua Machine. No menu ⋯, escolha **Avançado: etapas de script**. **Editar** só aparece quando a rotina já tem etapas. **Buscar dados** executa um comando primeiro, na pasta dele, ou na sua pasta pessoal se nenhuma pasta for definida, por até o número de segundos configurado. O resultado impresso é enviado para a rotina usar. Se você não incluir instruções, o resultado impresso será usado como resultado da rotina.

Depois de duas execuções malsucedidas pelo mesmo motivo, sua Machine verifica se uma habilidade está desativada, se falta um comando ou uma pasta, se eles estão inacessíveis ou se falta uma página de busca. Se encontrar um problema, avisa você uma vez e aguarda. Abra a rotina para corrigi-lo. As execuções automáticas são retomadas quando tudo estiver funcionando de novo. Uma rotina que você pausou continua pausada.

Indisponibilidades temporárias, limites de uso, tempos limite do navegador e resultados **Nada de novo** não pausam a rotina. **Testar** não conta para o limite de duas falhas.

**Verificação** recebe o resultado da execução como entrada. Se terminar com erro, a execução mostrará **Não funcionou** e o que a verificação informou. Se um comando de Buscar dados falhar, a execução mostrará a mesma coisa.

Cada comando deve estar em uma única linha e será executado sem shell: não use pipes nem variáveis. Os scripts são seus e ficam configurados apenas no seu painel. Os testes e **Testar** também executam Buscar dados e informam isso. Eles continuam sem enviar nem guardar nada. Uma rotina nunca envia nada, então uma etapa de script deve apenas ler.

## Dos seus jobs do OpenClaw

Se você já criou jobs agendados no OpenClaw, sua Machine os lê, mas nunca os altera, e oferece como rotinas, em **Sugerido**, os que forem compatíveis. Cada job foi executado uma vez, então você vê um resultado real.

A rotina preserva suas correções ao job e exclui o que ele enviou ou publicou. Um job que executou um script ou leu dados coletados por um script os inclui em Buscar dados. **Adicionar** cria uma rotina, e **Não, obrigado** impede que o job seja oferecido novamente. Um job que lembrava você de fazer algo aparece em Tarefas, como uma oferta de tarefa recorrente.

Antes de adicionar uma sugestão, você pode usar **Editar** e **Mudar quando** no menu ⋯ para alterá-la, como qualquer outra rotina. **Rodar de novo** executa a rotina na hora com as instruções atuais para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela só lê, é executada uma vez por toque e substitui o resultado anterior pelo novo.

Se o chat de uma tarefa já criou um job desse tipo para você, ele também aparecerá em **Sugerido**, com um link para a tarefa. Ao tocar em **Adicionar**, o job antigo é desativado na mesma ação, para que nada seja executado duas vezes.

No máximo três outras sugestões podem ficar aguardando ao mesmo tempo. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só será desativada se você tocar em **Desativar**. Você pode reativá-la no OpenClaw. **Manter** mantém as duas em execução.

## Com base no que você faz

Sua Machine também percebe atividades que você repete e as oferece como rotinas em **Sugerido**, mesmo que você não use OpenClaw. Ela procura:

- o mesmo pedido três vezes seguidas ou mais, como "resuma os chamados de suporte em aberto" toda segunda-feira;
- um e-mail enviado regularmente, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado no Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como e-mails da escola e do clube que você encaminha para sua parceira ou seu parceiro. Um resumo semanal para essa pessoa evita que você encaminhe cada e-mail;
- o mesmo pedido que você responde regularmente, como uma aprovação mensal para a mesma pessoa.

Cada sugestão diz o que a rotina percebeu, como "Pedido feito 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e inclui uma execução para você ver um resultado real. Pense em um resumo da equipe, uma pauta antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, uma visão geral dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere algo específico para você e que seja claramente útil: um resumo de notícias baseado apenas nas suas próprias newsletters, nunca um resumo genérico. Se nada for relevante, nenhuma sugestão será criada.

A rotina verifica no máximo uma vez por dia e adiciona no máximo uma sugestão por semana, sem enviar uma notificação. **Não, obrigado** impede que a mesma sugestão volte a aparecer. Os encaminhamentos e as respostas continuam associados à conta de onde foram enviados, para que Trabalho e Pessoal não se misturem. Tudo permanece na sua Machine. Uma tarefa que você conclui repetidamente é oferecida como tarefa recorrente.

## Rotinas e tarefas recorrentes

Tudo depende de quem faz o trabalho em cada execução. Se é você, uma [tarefa recorrente](recurring.md) aparece de novo. Se é sua Machine, é uma rotina, mesmo que você ainda aprove o que ela redigiu. Quando você pede isso no chat, a rotina escolhe a opção certa. Use uma tarefa recorrente para "pagar o aluguel no dia primeiro" e uma rotina para "toda sexta-feira, me diga quais oportunidades estão paradas".
