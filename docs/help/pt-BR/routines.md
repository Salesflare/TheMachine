---
title: Rotinas
area: cards
summary: Tarefas que sua Machine faz sozinha, em uma frequência definida, como um resumo das suas negociações em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: routines.py, machine/app/routines.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, machine/app/birthdays.py, birthdays_facebook.py, machine/app/birthdays_facebook.py, reading_digest.py, machine/app/reading_digest.py, subscriptions.py, machine/app/subscriptions.py, stay_in_touch.py, machine/app/stay_in_touch.py, secondhand.py, machine/app/secondhand.py, reorder.py, machine/app/reorder.py, discoveries.py, machine/app/discoveries.py, opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 4ffb1efd4f537bf3
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, resuma minhas negociações em aberto" ou "todas as manhãs dos dias úteis, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Se você não definir um horário, a rotina será executada às 8h, de acordo com o relógio da sua Machine. Na primeira execução, ela recebe um nome curto.

Ao tocar em **Adicionar**, a rotina é executada para você ver o resultado antes de mantê-la. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina na frequência definida, **Mudar** testa outras palavras ou um novo nome, e **Cancelar** descarta a rotina.

## Quando algo acontece

Uma rotina também pode ser executada quando uma mensagem chega. Comece com "sempre que", diga o que acontece, coloque uma vírgula e diga o que fazer: "sempre que um cliente relatar um bug, procure relatos existentes no GitHub e prepare um follow-up". Para adicionar uma condição, use "só se": "sempre que chegar uma fatura, só se ela passar de 1.000, adicione-a à minha planilha".

O teste da rotina usa **Testar com base no histórico**: ele lista as mensagens dos últimos 14 dias que teriam iniciado a rotina, sem executar nada. Em uma caixa de entrada movimentada, a rotina verifica as poucas centenas de mensagens mais recentes e informa até quando conseguiu voltar. Se suas mensagens começarem mais tarde, como no caso de uma caixa de e-mail conectada há pouco, ela informa onde começam. Toque em **Testar com base no histórico** no cartão para fazer o teste de novo. No cartão, a rotina mostra **Quando** e o que acontece, em vez de uma frequência.

**Teste na mais recente** executa a rotina de verdade na mensagem mais recente que ela encontrou e mostra o resultado, incluindo o que leu e o que deixou de fora. Nada é enviado nem salvo. **Experimente no próximo** usa outra mensagem.

Para executar uma habilidade desse jeito, escolha **Executar quando…** na habilidade em Aprendizado > Habilidades. O cartão da rotina mostra o nome da habilidade.

A rotina verifica e-mails e chats, a menos que suas instruções indiquem um serviço ("no Slack", "por e-mail") ou reuniões ("um convite de reunião"). Para acompanhar apenas mensagens específicas, indique um endereço ou domínio ("qualquer pessoa da acme.com"). Indique uma empresa, Trabalho ou Pessoal para manter a rotina nessa área.

A rotina só verifica mensagens que chegam depois que você a adiciona ou retoma. Ela nunca é executada com base no histórico importado, no que uma conta recém-conectada traz na primeira sincronização, nas suas próprias mensagens ou em qualquer conteúdo criado pela The Machine, como um rascunho de outra rotina.

Cada execução permanece na área das mensagens que a iniciaram: a rotina só lê as mensagens dessa área e usa apenas o que a The Machine aprendeu nela. Os rascunhos ficam em uma tarefa para você, como os de qualquer rotina.

As verificações simples vêm primeiro: o tipo de mensagem, quem a enviou e a área. Só quando suas instruções exigem uma avaliação, como "relata um bug", um modelo pequeno de IA lê as novas mensagens em lotes, com um limite diário, para manter o custo baixo.

Mensagens da mesma conversa iniciam uma execução, e uma conversa que já iniciou uma execução não inicia outra por 12 horas. Uma mensagem direta do Slack conta como uma conversa; um canal é contado pelas conversas em tópicos. Uma nova resposta do cliente em uma conversa do Intercom conta como uma nova mensagem, e o modelo pequeno lê essa resposta. Se uma execução ainda estiver aguardando, ela incluirá as novas mensagens.

O cartão informa quantas execuções a rotina inicia por dia: até 50, a menos que você escolha outro número. Em Mudar quando, a opção Execuções por dia permite definir 20, 50, 100 ou Sem limite. Quando o limite diário é atingido, o cartão mostra **Pausado** por hoje e contabiliza as mensagens que ficaram de fora. Aumentar o limite reinicia a rotina na hora.

Mesmo com a opção Sem limite, ainda valem o limite diário de mensagens que o modelo pequeno verifica e o limite de uso do seu plano. Também vale o limite diário de uso de cada rotina: quando ele é atingido, a rotina fica pausada até amanhã.

**Mudar quando** alterna entre uma frequência definida e instruções como "sempre que ...". **Pausar** interrompe as verificações. Depois de tocar em **Retomar**, a rotina recomeça com as próximas mensagens que chegarem.

## Modelos

Em **Modelos**, na parte de baixo de Rotinas, toque em **Adicionar** para ativar uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30. Limpeza de spam é executada a cada hora; Achados de usados, a cada 3 horas; Ligar os pontos, O que mudou? e Descobertas, uma vez por semana; Assinaturas e testes, uma vez por mês. O cartão mostra as instruções, como em qualquer rotina, e **Editar** permite mudar as instruções ou o nome.

Quando chegam muitas newsletters e Limpeza de newsletters está desativada (25 ou mais por semana, de pelo menos 5 remetentes), uma mensagem acima das suas tarefas informa quantas chegaram e o que a rotina faria, com as opções **Ativar** e **Não, obrigado**.

Limpeza de spam é sugerida do mesmo jeito quando, em uma semana, você move manualmente 5 ou mais e-mails para spam. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. Ao tocar em **Não, obrigado**, ela não será sugerida de novo. O mesmo vale para um modelo que você já teve.

**Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do dia anterior. Cada newsletter tem as opções **Manter** e **Cancelar inscrição**. A opção de cancelamento usa o link de um clique da lista ou envia uma mensagem de cancelamento pelo seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela sua inscrição na página da lista, usando o próprio navegador. Você cuida de qualquer login, captcha ou escolha nessa página. A tarefa explica o motivo e mostra **Abrir página de cancelamento**.

Se você só quer evitar tarefas de uma lista, mas continuar recebendo os e-mails, diga "Nenhuma mensagem desta lista precisa virar tarefa" no chat de uma das mensagens.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails recebidos por um endereço de grupo, como um Google Group, aparecem em nome de quem os escreveu. A rotina nunca cancela sua inscrição no grupo. Se o remetente não tiver uma opção própria de cancelamento, a tarefa mostra **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails que parecem spam e vêm de remetentes desconhecidos. Cada e-mail tem as opções **Spam** e **Não é spam**. O Outlook move o spam para Lixo eletrônico, e o Gmail marca a mensagem como spam. A rotina verifica os e-mails a cada hora, então o spam costuma aparecer antes de você. Novas mensagens de spam são adicionadas à mesma tarefa enquanto ela estiver aberta.

Uma conta do Gmail conectada somente para leitura, como em uma Machine hospedada, não pode mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcar a mensagem no Gmail, e a The Machine guarda o remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Um remetente é desconhecido se você nunca escreveu para ele. Uma mensagem com "Re:" só conta como conversa se estiver em um tópico em que você escreveu. E-mails recebidos por um endereço de grupo, como um Google Group, são contabilizados em nome de quem os escreveu, nunca do grupo.

A rotina não pergunta de novo sobre um remetente que você marcou como **Não é spam** nessa caixa de entrada. Se um remetente que você marcou como spam, na tarefa ou na caixa de entrada, conseguir enviar outra mensagem para essa caixa, ela aparecerá na próxima tarefa como **Já marcado como spam**, com **Spam** selecionado. Basta tocar uma vez para confirmar.

**Spam** move apenas aquele e-mail, nunca o restante da conversa. Mensagens recebidas por um grupo ou lista de e-mails são analisadas do zero toda vez. As mensagens que você mesmo moveu para spam também ajudam a rotina a identificar e-mails parecidos.

Nada muda até você confirmar na tarefa ou dizer que sim em [Conversa](talk-live.md). Toque em um remetente para ler o e-mail antes: ele continuará como não lido e nada vai mudar. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da internet não carregam, para que o remetente não saiba que você abriu a mensagem.

A rotina não pergunta de novo sobre remetentes que você já avaliou. Se não houver newsletters ou spam em um dia, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Depois que você avaliar todos os remetentes, a tarefa informa que foi concluída e mostra **Marcar como feito**.

**Resumo diário** escolhe, uma vez por dia, algumas matérias de newsletters que valem seu tempo e as reúne em uma tarefa. Cada matéria traz uma linha explicando por que ela pode interessar a você. Toque nela para ler o e-mail ou use **Abrir no seu e-mail**. A rotina só inclui newsletters, nunca mensagens de pessoas, recibos ou remetentes dos quais você cancelou a inscrição. Também não inclui mensagens que você já leu. Se nada se destacar, nenhuma tarefa será criada.

A rotina aprende o que interessa a você com base no que abre, marca com estrela ou arquiva sem ler, e nas opções **Mais assim** e **Menos assim** em cada escolha. Os assuntos usados para selecionar matérias aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um assunto tocando em × ou adicione o seu. Os assuntos com linhas tracejadas foram aprendidos pela rotina. Um novo resumo substitui o anterior, se ele ainda estiver aberto, e nunca envia uma notificação.

A rotina lê apenas o remetente, o assunto e o começo de cada nova newsletter, e faz uma pergunta curta sobre eles para sua IA, com um limite diário, para manter o custo baixo. **Mudar quando** define o horário. Depois que você altera as instruções, a rotina passa a funcionar como qualquer outra, com base no que você escreveu.

**Aniversários** cria uma tarefa para cada contato próximo que faz aniversário hoje: pessoas para quem você mesmo escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de felicitações, preparada no lugar em que você costuma conversar com a pessoa, como no chat do WhatsApp ou na conversa por e-mail, no idioma dela. A mensagem só é enviada quando você a envia. Se ninguém fizer aniversário naquele dia, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários (eventos de aniversário e o calendário Aniversários do Google, consultados todas as manhãs mesmo quando não estão sincronizados, e o calendário Aniversários do Outlook), dos seus contatos do Google em uma Machine auto-hospedada e de um campo de data chamado Birthday em uma pessoa no Graph. Se ainda não houver nenhum aniversário, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar uma.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferece a opção de ler a página de aniversários do Facebook. Toque em **Importar** e a The Machine abre a página no próprio navegador, rola até carregar todos os meses e lê o nome e a data de aniversário de cada amigo. A rotina informa quantas pessoas encontrou e quem correspondeu a alguém no seu Graph pelo nome e sobrenome. Se mais de uma pessoa tiver o mesmo nome, ela será ignorada e listada.

Só **Salvar** adiciona as informações à página de cada pessoa: a data de aniversário e a foto do perfil do Facebook, se a pessoa ainda não tiver uma foto. Uma data de aniversário ou foto que você definir ali será mantida, e uma foto existente nunca será substituída. Nada é escrito no Facebook.

A rotina não importa de novo sozinha. Para fazer isso, use **Importar de novo** na tarefa. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e entre por lá. Depois que você entrar, a rotina lê a página automaticamente. A The Machine nunca entra na sua conta por você.

A rotina contabiliza os amigos que não estão no seu Graph e mostra alguns nomes. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de tocar em Salvar. Cada pessoa é adicionada com seu nome e aniversário, sem compartilhar essas informações com um Fleet de Trabalho. Um nome que já pertença a alguém no seu Graph ou a alguém que você excluiu permanentemente será ignorado. Você só recebe lembretes de aniversário de pessoas para quem escreve.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de **Importar de novo**.

**Assinaturas e testes** lê seus recibos, faturas e avisos de renovação uma vez por mês e reúne as assinaturas em uma tarefa. Ela mostra o preço de cada uma, a próxima data de cobrança e um aviso quando um período de teste termina ou o preço aumenta. A rotina só lista as assinaturas que consegue identificar com certeza. Se não encontrar nenhuma, não cria uma tarefa.

Escolha **Manter** ou **Cancelar** para cada assinatura. A rotina não pergunta de novo sobre uma assinatura mantida, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento. O pedido só é enviado quando você o envia. Entre uma execução e outra, a rotina verifica as assinaturas diariamente e cria uma tarefa quando um período de teste ou uma renovação for cobrado nos próximos 7 dias.

Para fazer algo no site, como mudar para um plano gratuito, peça no chat da tarefa. Seu pedido é a sua autorização: a The Machine faz isso no próprio navegador, e qualquer coisa além do que você pediu aguarda sua confirmação. Consulte [Fazer](do-it.md).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, apenas quando há um motivo real. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você troca mensagens há meses. Para encontrar qualquer outra pessoa no seu Graph pelo nome ou endereço, toque em **Outra pessoa**. Pressione Enter para adicionar o melhor resultado ou Esc para fechar. Contatos de trabalho e colegas não aparecem nessa lista. Remova alguém tocando em ×.

A rotina só envia um lembrete quando faz muito mais tempo do que o normal desde a última conversa e existe algo específico para dizer: uma novidade que a pessoa compartilhou, também no resumo da página dela, uma promessa ainda pendente ou uma mensagem que você nunca respondeu.

Novidades com uma data futura, como uma mudança no próximo mês, são verificadas de novo logo depois dessa data, junto com as mensagens mais recentes da pessoa. A rotina cria uma tarefa com o motivo e uma mensagem curta, preparada no lugar em que você costuma conversar com ela, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver nada para dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana e um por pessoa por mês. Também não envia lembretes para alguém com quem você conversou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais tempo para falar com aquela pessoa. O intervalo aumenta a cada vez.

A rotina nunca envia notificações e permanece na área Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca se baseia em assuntos de trabalho (o que chegou às suas contas de trabalho, ou uma promessa ou fato sobre o trabalho) e, quando possível, prepara a mensagem em uma conversa fora do trabalho.

**Achados de usados** acompanha uma busca em um site de usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça a busca no site com os filtros que quiser, copie o endereço dos resultados e cole-o depois de tocar em **Adicionar**. Se quiser, inclua filtros com suas próprias palavras, como “abaixo de 300, em até 30 km, sem ‘para peças’”. Cada busca é uma rotina própria. Para fazer outra busca, adicione outra rotina.

A cada 3 horas, a rotina abre a busca no próprio navegador da The Machine e procura anúncios que ainda não viu. Primeiro, verifica o preço, a distância e as palavras que você excluiu, usando código simples.

A rotina abre cada anúncio novo que passar pelos filtros. Sua IA avalia o estado do item com base na foto e na descrição, e o vendedor com base nas avaliações, na nota e no tempo de existência da conta. Os bons anúncios aparecem em uma tarefa com foto, título, preço e uma avaliação de uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos achados são adicionados no topo, o total aumenta e a rotina envia outra notificação, porque bons negócios não duram muito. Marque a tarefa como feita para que o próximo achado inicie uma nova tarefa. Uma execução sem bons resultados não muda nada.

A rotina evita sobrecarregar os sites e manter os custos baixos: faz uma leitura da busca por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia, somando todas as suas buscas. Cada verificação é uma pergunta curta para sua IA, com uma foto. Na primeira execução, ela verifica os anúncios mais recentes e considera os demais já vistos. Assim, as execuções seguintes mostram apenas o que há de novo.

Se o site pedir que você entre na conta, mostrar um teste para confirmar que você é uma pessoa ou impedir a leitura, uma tarefa informa isso e mostra **Abrir** para você ver a página no navegador da The Machine. Entre na conta ou faça o teste você mesmo. Na próxima execução, a rotina tentará ler a página de novo. A The Machine nunca entra na sua conta nem resolve testes por você, e nunca entra em contato com vendedores, faz lances ou compra.

**Alterar busca** no cartão da rotina permite inserir um novo endereço ou filtros. **Mudar quando** permite escolher outra frequência, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas online no seu e-mail e identifica produtos que você compra repetidamente, como café, ração ou vitaminas. Quando parece estar na hora de comprar de novo, a rotina cria uma tarefa com o produto, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [a finalização da compra na loja](shop.md) com o mesmo produto e quantidade, quando a The Machine consegue confirmar que encontrou o item certo. Caso contrário, abre a página do produto. Confira o pedido e pague na página da loja. A The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo produto em intervalos regulares. Por isso, uma compra única ou um intervalo fora do comum não cria uma tarefa. No momento, ela lê lojas que usam Shopify. Sua IA lê apenas novos e-mails de pedido dessas lojas, fazendo uma pergunta curta por execução. Essas tarefas nunca enviam notificações. Quando você pede o produto de novo, a tarefa aberta é encerrada.

**Ligar os pontos** lê lado a lado as conversas recentes, uma vez por semana, em busca de algo que só aparece quando conversas distintas são comparadas. Por exemplo, três clientes relatam o mesmo bug e outra conversa traz a solução, ou uma data em família entra em conflito com uma reserva.

A rotina cria no máximo quatro tarefas por semana. Cada uma cita as mensagens relacionadas e inclui um rascunho ou plano pronto. Trabalho e Pessoal nunca são misturados. Se a relação entre as mensagens for fraca, a data já tiver passado ou uma tarefa já cobrir o assunto, nenhuma tarefa será criada. Conversas que já foram relacionadas não serão comparadas de novo. Se nada relevante aparecer durante a semana, a rotina mostra **Nada de novo**.

A rotina lê cada conversa uma vez e só volta a lê-la quando chega uma nova mensagem. Assim, uma semana de uso custa apenas algumas perguntas curtas para sua IA. **Rodar agora** executa a rotina na hora. **Testar** em **Editar** mostra o que ela criaria, sem criar tarefas.

**O que mudou?** compara mensagens novas com mensagens antigas uma vez por semana, no seu e-mail e nos seus chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e outros), inclusive entre serviços. Uma mensagem do WhatsApp, por exemplo, pode mudar o sentido de um e-mail de meses atrás. Trabalho e Pessoal nunca são comparados. A rotina ainda não está disponível para todas as pessoas. Ela só aparece em Modelos nas Machines em que foi ativada.

Uma função que você lançou pode acabar com a dúvida de um comprador, uma recomendação pode atender a uma nova necessidade ou uma decisão que você explicou pode se basear em uma suposição que já não vale.

A tarefa explica com clareza o que mudou e em relação a quê, como "A Acme agora diz que a exportação está disponível; no e-mail de março, dizia que ainda não estava" ou "sua mensagem de março no WhatsApp", e inclui as duas mensagens e um rascunho ou uma comparação.

Nada é enviado automaticamente. Mensagens de acompanhamento, aniversários, newsletters e notícias sem mudanças não criam tarefas. **Não precisa** descarta aquela conversa anterior, mesmo que chegue outra atualização. A rotina verifica uma amostra e cria no máximo quatro tarefas por semana, então pode não encontrar algumas correspondências. **Parar** encerra as verificações.

**Descobertas** procura na internet, uma vez por semana, algo que possa mudar o que você faz: um subsídio ou prazo relacionado ao seu trabalho, uma regra que afete um projeto ou uma ferramenta melhor para resolver um problema das suas tarefas. A rotina usa informações sobre seus projetos, tarefas que continuam abertas por dias, o que aprendeu sobre você e seus interesses no resumo. É comum não encontrar nada. Nesse caso, nenhuma tarefa será criada.

Trabalho e Pessoal são analisados separadamente, e cada descoberta vira uma tarefa discreta na área correspondente, com uma explicação curta e links para as fontes. A rotina nunca procura a mesma coisa duas vezes na mesma semana nem mostra a mesma página mais de uma vez. **Não precisa** com um motivo ajuda a direcionar a rotina, e duas descobertas sobre o mesmo assunto fazem com que ela pare de procurá-lo. **Fazer** em uma descoberta apenas lê e prepara rascunhos. Inscrições e envios aguardam sua autorização.

As buscas enviam somente palavras simples em inglês, palavras dos assuntos do seu resumo e o ano atual ou o próximo, como “small software firm innovation grant”. Todo o resto fica de fora: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. As palavras que você alterar orientam o que a rotina procura, mas ela continua usando o próprio código, e essas palavras nunca mudam o que uma busca pode enviar.

As buscas usam a pesquisa na internet que sua Machine já tem. Cada execução tem um limite de buscas e de uso de IA, e para quando atinge esse limite.

Enquanto a rotina de um modelo mantiver as instruções originais, ela usará o próprio código, sem consumir o plano de IA. Por exemplo, Limpeza de spam lista primeiro, usando código, novas mensagens de remetentes desconhecidos e só faz uma pergunta curta para sua IA quando encontra alguma. Manter contato só pergunta sobre uma ou duas pessoas que selecionou. Depois que você altera as instruções, a rotina passa a funcionar como qualquer outra, com base no que você escreveu.

Limpeza de newsletters e Limpeza de spam continuam criando a mesma tarefa, com uma escolha para cada e-mail. Uma rotina de Aniversários editada mostra o resultado e no máximo um rascunho, em vez de criar uma tarefa por pessoa. Toque em **Voltar ao modelo** em **Editar** para restaurar as instruções originais.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e mostra o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma falha, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam nem respondem a mensagens, não publicam nada nem fazem alterações. Elas abrem páginas encontradas no que leram ou em uma busca, endereços simples de páginas e sites conhecidos. Nunca abrem um endereço criado para transmitir o que leram. Apenas um modelo pode alterar e-mails, e somente o que você confirmar na tarefa dele.

Quando uma rotina precisa terminar com uma publicação ou mensagem, ela faz tudo até essa etapa e mostra o rascunho, como **Publicaria no X:**. Depois de uma execução real, o rascunho vira uma tarefa para você aprovar. Um teste só mostra o rascunho.

O nome da rotina informa o assunto e onde ela será usada. Toque em **Criado pela sua rotina** abaixo do nome para abrir a rotina. O botão indica a etapa, como **Preparar publicação**. Ele prepara a publicação, mas não publica nada. Você publica pelo resultado. Se a The Machine não puder publicar por você, o botão abre a página em que você pode fazer isso.

A tarefa começa na área da conta de onde será enviada, como Trabalho para a conta do X da sua empresa. Assim, a rotina nunca pede que você a mova.

Uma rotina pode seguir suas [habilidades](skills.md) ativadas, escolhidas de acordo com o que ela faz. O conteúdo completo das habilidades só é lido quando elas são pertinentes. O resultado lista as habilidades em **Usou:**. Uma habilidade nunca faz uma rotina enviar ou alterar nada.

Suas rotinas ficam em **Suas rotinas**, abaixo de todas as sugestões. Resultados longos são recolhidos em uma prévia curta. Toque no resultado ou em **Mostrar mais** para abri-lo.

Cada execução conhece o resultado anterior, então pode informar o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para as etapas de leitura que se repetem, como quais e-mails ou alterações do GitHub verificar. Nas próximas execuções, essas etapas são feitas primeiro, usando código simples. A IA só seleciona o que importa e escreve o resultado, usando menos tokens. A receita só lê. Se deixar de funcionar, a rotina lê por conta própria e corrige a receita. Ela aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, as execuções perdidas não se acumulam: apenas a mais recente é executada, uma vez. Cada data é processada uma vez, mesmo depois de uma reinicialização.

As rotinas são executadas uma de cada vez e aguardam quando o limite de uso do seu plano de IA está baixo, como todo trabalho em segundo plano. **Rodar agora** executa a rotina na hora, antes das execuções programadas. O resultado aparece no cartão quando estiver pronto. Se uma execução travar ou não puder começar naquele dia, ela aparecerá como uma falha, e a próxima execução tentará de novo.

## Alterar ou interromper uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** permite mudar o nome e as instruções. A frequência e os resultados anteriores são mantidos. **Mudar quando** permite escolher outra frequência com suas próprias palavras, como "todos os dias úteis às 8h". As duas opções têm **Salvar** e **Cancelar**. No computador, pressionar Esc ou clicar fora também cancela.

Em **Editar**, **Testar** executa uma vez com as novas instruções e mostra o resultado. A rotina permanece como estava até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas, e nada do que deixou de ser executado durante a pausa será executado depois. **Parar** encerra a rotina de vez.

Você pode ter até 20 rotinas, incluindo as pausadas. Para adicionar outra, pare uma delas.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e sua observação vale para todas as execuções, como "nunca use emojis", a tarefa oferece **Mudar também a rotina**. A opção aparece na tarefa e no chat, abaixo da resposta. A rotina mostra as alterações nas instruções e só muda quando você toca em **Mudar**. **Deixar como está** mantém tudo igual. Uma correção que vale apenas para aquele rascunho não mostra essa opção.

## Avançado: etapas de script

Não é necessário escrever scripts: diga com suas próprias palavras o que a rotina deve fazer, e sua Machine cuida do resto.

Se você já tem experiência, também pode fazer uma rotina executar seus próprios comandos na sua Machine. No menu ⋯, escolha **Avançado: etapas de script**. **Editar** só mostra os comandos quando a rotina já tem algum. **Buscar dados** executa um comando primeiro, na pasta definida, ou na sua pasta pessoal se você não definir uma. O comando pode levar até o limite de segundos definido para essa etapa. O que ele exibe é enviado para a rotina processar. Se você não escrever instruções, o que o comando exibir será o resultado.

Depois de duas execuções com a mesma falha, sua Machine verifica se uma habilidade está desativada, se falta um comando ou uma pasta, se algo não está acessível ou se uma página de busca não existe. Se encontrar um desses problemas, ela avisa uma vez e aguarda. Abra a rotina para corrigir o problema. As execuções automáticas voltam quando tudo estiver funcionando de novo. Uma rotina que você pausou continua pausada.

Indisponibilidade temporária, limites de uso, tempo limite do navegador e **Nada de novo** não colocam a rotina em espera. **Testar** não conta como uma das duas falhas.

**Verificação** usa o resultado como entrada depois da execução. Se terminar com um erro, a execução mostra **Não funcionou** e a mensagem da verificação. Se um comando de Buscar dados falhar, o resultado será o mesmo.

Um comando deve estar em uma única linha e é executado sem um shell: não pode usar pipes nem variáveis. Os scripts são seus e ficam definidos apenas no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e avisam que fizeram isso. Mesmo assim, não enviam nem salvam nada. Uma rotina nunca envia nada, então uma etapa de script deve apenas ler.

## Das suas tarefas do OpenClaw

Se você já criou tarefas programadas no OpenClaw, sua Machine as lê, mas nunca as altera, e sugere as que podem virar rotinas em **Sugerido**. Cada tarefa foi executada uma vez, então você pode ver um resultado real.

A rotina mantém as correções que você fez na tarefa e exclui o que ela enviou ou publicou. Se a tarefa executava um script ou lia o que um script coletava, ela inclui isso como Buscar dados. **Adicionar** cria uma rotina, e **Não, obrigado** impede que a rotina pergunte de novo sobre aquela tarefa. Uma tarefa que lembrava você de fazer algo aparece como uma sugestão de tarefa recorrente em Tarefas.

Antes de adicionar uma sugestão, use **Editar** e **Mudar quando** no menu ⋯ para alterá-la, como faria com qualquer rotina. **Rodar de novo** executa a rotina na hora com as instruções atuais para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela só lê, é executada uma vez por toque e substitui o resultado anterior pelo novo.

No máximo três sugestões ficam aguardando ao mesmo tempo. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só será desativada se você tocar em **Desativar**. Você pode ativá-la de novo no OpenClaw. **Manter** deixa as duas em execução.

## Com base no que você faz

Sua Machine também identifica tarefas que você faz com frequência e sugere transformá-las em rotinas em **Sugerido**, mesmo sem o OpenClaw. Ela procura:

- o mesmo pedido três ou mais vezes seguidas, como "resuma os chamados de suporte em aberto" toda segunda-feira;
- um e-mail que você envia com frequência, como um relatório semanal para a equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como mensagens da escola e do clube para seu parceiro ou sua parceira. Um resumo semanal evita que você tenha de encaminhá-las;
- o mesmo pedido que você responde com frequência, como uma aprovação mensal para a mesma pessoa.

Cada sugestão explica o que a rotina identificou, como "Pedido 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e inclui uma execução para você ver um resultado real. Pense em um resumo da equipe, um briefing antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um acompanhamento dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere algo que seja específico para você e claramente útil: um resumo de notícias baseado apenas nas suas próprias newsletters, nunca um resumo genérico. Se nada se encaixar, nenhuma sugestão será criada.

A rotina procura no máximo uma vez por dia e apresenta no máximo uma nova sugestão por semana, sem enviar notificações. **Não, obrigado** impede que aquela sugestão apareça de novo. Encaminhamentos e respostas permanecem na conta de onde foram enviados, então Trabalho e Pessoal não se misturam. Tudo fica na sua Machine. Uma tarefa que você conclui com frequência aparece como sugestão de tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é um trabalho que sua Machine faz sozinha e mostra para você. Use uma tarefa recorrente para "pagar o aluguel no dia primeiro" e uma rotina para "toda sexta-feira, me diga quais negociações ficaram paradas".
