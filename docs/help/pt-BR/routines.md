---
title: Rotinas
area: cards
summary: Trabalho que sua Machine faz sozinha, em uma frequência definida, como um resumo de negócios em aberto às segundas-feiras. Ela só lê.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: aa968314cfad718c
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, resuma meus negócios em aberto" ou "todas as manhãs dos dias úteis, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Se você não especificar um horário, ela será executada às 8h. O horário segue o relógio da sua Machine. Na primeira execução, ela recebe um nome curto.

Ao tocar em **Adicionar**, primeiro é feito um teste para você ver o resultado antes de manter a rotina. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina na frequência definida, **Mudar** testa outras palavras ou um novo nome, e **Cancelar** a exclui.

## Quando algo acontece

Uma rotina também pode ser executada quando uma mensagem chega. Comece com "sempre que", depois diga o que acontece, uma vírgula e o que fazer: "sempre que um cliente relatar um bug, procure relatos existentes no GitHub e prepare um follow-up". Adicione uma condição com "somente se": "sempre que chegar uma fatura, somente se for acima de 1.000, adicione-a à minha planilha".

O teste é feito com **Testar com base no histórico**: ele lista as mensagens dos últimos 14 dias que teriam iniciado a rotina, sem executar nada. Em uma caixa de entrada movimentada, ele verifica as centenas de mensagens mais recentes e informa até que data chegou. Se suas mensagens começarem depois, como no caso de uma caixa de e-mail recém-conectada, ele informa quando elas começam. **Testar com base no histórico** no cartão da rotina faz o teste de novo. No cartão, a rotina mostra **Quando** e o que acontece, em vez de uma frequência.

Ao tocar em **Teste na mais recente**, a rotina é executada de verdade para a mensagem mais recente encontrada e mostra o resultado, o que foi lido e o que ficou de fora. Nada é enviado nem salvo. **Experimente no próximo** usa outra mensagem.

Para executar uma habilidade dessa forma, selecione **Executar quando…** nela em Aprendizado > Habilidades. O cartão da rotina mostra o nome da habilidade.

A rotina verifica e-mails e chats, a menos que suas palavras indiquem um serviço ("no Slack", "por e-mail") ou reuniões ("um convite de reunião"). Indique um endereço ou domínio ("qualquer pessoa de acme.com") para monitorar somente essas mensagens. Indique uma empresa, Trabalho ou Pessoal para manter tudo nessa área.

Ela só verifica mensagens que chegam depois que você adiciona ou retoma a rotina. Nunca é executada para o histórico importado, para as mensagens que chegam inicialmente quando você conecta uma conta, para suas próprias mensagens nem para algo criado pela The Machine, como um rascunho de rotina.

Cada execução permanece na área das mensagens que a iniciaram: ela lê somente as mensagens daquela área e usa somente o que a The Machine aprendeu nela. Os rascunhos ficam para você em uma tarefa, como acontece com qualquer rotina.

Primeiro, são feitas verificações simples: o tipo de mensagem, quem a enviou e a área a que pertence. Só quando suas palavras exigem uma avaliação, como "relata um bug", um modelo pequeno de IA lê as novas mensagens, em lotes e com um limite diário, para manter o custo baixo.

Mensagens da mesma conversa iniciam uma única execução, e uma conversa que já iniciou uma execução não inicia outra por 12 horas. Uma mensagem direta no Slack conta como uma conversa; um canal é dividido por tópicos. Uma nova resposta de cliente em uma conversa do Intercom conta como uma nova mensagem, e o modelo pequeno lê essa resposta. Se uma execução ainda estiver aguardando, ela inclui as novas mensagens.

O cartão mostra quantas execuções a rotina inicia por dia: até 50, a menos que você escolha outro número. Em **Mudar quando**, há a opção Execuções por dia: 20, 50, 100 ou Sem limite. Quando o limite diário é atingido, o cartão mostra Pausada por hoje e contabiliza as mensagens que ficaram de fora. Aumentar o limite retoma a rotina na hora.

Mesmo com a opção Sem limite, ainda se aplicam o limite diário de mensagens verificadas pelo modelo pequeno e seu limite de uso. Também se aplica o limite diário de uso de cada rotina: quando ele acaba, a rotina é pausada até o dia seguinte.

**Mudar quando** alterna entre uma frequência e as instruções com "sempre que...". **Pausar** interrompe as verificações. Depois de tocar em **Retomar**, a rotina começa a partir das próximas mensagens que chegarem.

## Modelos

Em **Modelos**, no fim da página Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30 (Limpeza de spam, a cada hora; Achados de usados, a cada 3 horas; Ligar os pontos, O que mudou? e Descobertas, uma vez por semana; Assinaturas e testes, uma vez por mês). O cartão mostra as instruções da rotina, como acontece com qualquer outra, e **Editar** permite mudar as instruções ou o nome.

Quando chega um grande volume de newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), aparece uma mensagem acima das tarefas com a quantidade recebida e o que a rotina faria, além das opções **Ativar** e **Não, obrigado**.

A Limpeza de spam é sugerida da mesma forma quando 5 ou mais e-mails foram movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. **Não, obrigado** significa que ela não será sugerida novamente. Um modelo que você já tinha nunca será sugerido de novo.

**Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do último dia, cada uma com as opções **Manter** ou **Cancelar inscrição**. A opção para cancelar usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento pelo seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela a inscrição na página da lista, pelo próprio navegador. Você precisa cuidar de logins, captchas ou opções nessa página: a linha explica o motivo e mostra **Abrir página de cancelamento**.

Se você não quer tarefas de uma lista, mas quer continuar recebendo os e-mails dela, diga "Nenhuma mensagem desta lista precisa virar tarefa" no chat de uma delas.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails recebidos por um endereço de grupo, como um Google Group, são listados pelo nome de quem os escreveu e nunca cancelam sua inscrição no grupo. Se o remetente não tiver uma opção própria para cancelar a inscrição, a linha mostrará **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam, cada um com as opções **Spam** ou **Não é spam**. O Outlook move o spam para a pasta Lixo Eletrônico, e o Gmail marca a mensagem como spam. A rotina verifica os e-mails a cada hora, então o spam costuma aparecer antes de você chegar a ele. Novas mensagens de spam são adicionadas à mesma tarefa enquanto ela estiver aberta.

Uma conta do Gmail conectada somente para leitura, como em uma Machine hospedada, não pode mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcar a mensagem no Gmail, e a The Machine se lembra do remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostrará **Conectar e-mail** em vez de **Adicionar**.

Um remetente é considerado desconhecido se você nunca escreveu para ele. Uma mensagem com "Re:" só conta como conversa em um tópico no qual você escreveu. E-mails recebidos por um endereço de grupo, como um Google Group, são associados a quem os escreveu, nunca ao grupo.

Um remetente que você marcou como **Não é spam** não será perguntado novamente nessa caixa de e-mail. Se um remetente que você marcou como spam, na tarefa ou na caixa de e-mail, voltar a enviar uma mensagem para essa caixa, ela aparecerá na próxima tarefa como **Já marcado como spam**, com a opção **Spam** já selecionada. Um toque confirma.

**Spam** move somente aquele e-mail, nunca o restante da conversa. E-mails recebidos por um grupo ou lista de e-mails são analisados do zero cada vez. As mensagens que você mesmo moveu para spam também ajudam a identificar e-mails parecidos.

Nada muda até você confirmar na tarefa ou dizer que sim em [Conversa](talk-live.md). Toque em um remetente para ler o e-mail primeiro: ele continua como não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da internet não carregam, então o remetente não consegue saber que ela foi aberta.

Os remetentes para os quais você já decidiu não serão perguntados de novo. Se passar um dia sem newsletters ou spam, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Quando você decidir sobre todos os remetentes, a tarefa indicará que foi concluída e mostrará **Marcar como concluída**.

**Resumo diário** escolhe, uma vez por dia, os poucos artigos de newsletters que valem seu tempo e os reúne em uma tarefa. Cada um explica em uma linha por que é relevante para você. Toque para ler o e-mail ou use **Abrir no seu e-mail**. A rotina considera somente newsletters, nunca e-mails de pessoas, recibos ou remetentes dos quais você cancelou a inscrição, e nunca algo que já leu. Se nada se destacar, nenhuma tarefa será criada.

Ela aprende o que interessa para você com base no que você abre, marca com estrela ou arquiva sem ler, além das opções **Mais assim** e **Menos assim** em cada seleção. Os tópicos usados na seleção aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um tópico com × ou adicione o seu. Os tópicos tracejados foram aprendidos pela própria rotina. Um novo resumo substitui o que estiver aberto e nunca envia uma notificação.

Ela lê somente o remetente, o assunto e o início de cada newsletter nova, e faz uma pergunta curta sobre elas à sua IA, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Quando você muda as instruções, a rotina passa a ser executada como qualquer outra, com base nas suas instruções.

**Aniversários** cria uma tarefa para cada contato próximo que faz aniversário hoje: pessoas para quem você mesmo escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de felicitação, preparada no lugar em que você costuma conversar com a pessoa, como o chat dela no WhatsApp ou a conversa por e-mail, no idioma dela. A mensagem só é enviada quando você a envia. Se ninguém fizer aniversário naquele dia, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários (eventos de aniversário e calendário de Aniversários do Google, lidos todas as manhãs mesmo quando não estão sincronizados, e calendário de Aniversários do Outlook), dos seus contatos do Google em uma Machine auto-hospedada e de um campo de data chamado Birthday para uma pessoa no Graph. Se ainda não houver um aniversário em nenhuma dessas fontes, o resultado mostrará **Nenhuma informação de aniversário ainda** e explicará como adicionar.

**Importar aniversários do Facebook**: quando Aniversários estiver ativado, uma tarefa oferecerá a opção de ler a página de aniversários do Facebook. Toque em **Importar** e a The Machine abrirá a página no próprio navegador, rolará até todos os meses carregarem e lerá o nome e a data de aniversário de cada amigo. Ela mostra quantos aniversários encontrou e quem corresponde a pessoas no seu Graph, com base no nome e sobrenome. Se mais de uma pessoa tiver o mesmo nome, ela será ignorada e listada.

Somente **Salvar** mantém os dados na página de cada pessoa: o aniversário e a foto de perfil do Facebook, se a pessoa ainda não tiver uma foto. Os aniversários e fotos definidos por você continuam como estão, e uma foto que a pessoa já tenha nunca é substituída. Nada é escrito no Facebook.

A rotina nunca lê a página de novo sozinha: **Importar de novo** na tarefa faz isso. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e entre por lá. Depois que você entrar, a rotina lê a página sozinha. A The Machine nunca entra na sua conta por você.

Amigos que não estão no seu Graph são contabilizados, junto com alguns nomes. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de tocar em Salvar: cada pessoa com nome e aniversário, sem compartilhar os dados com um Fleet de Trabalho. Uma pessoa com um nome que alguém no seu Graph já tem, ou que tenha sido excluída permanentemente, será ignorada. Você só recebe lembretes de aniversário de pessoas para quem escreve.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de tocar em **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: o custo de cada uma, a próxima cobrança e um aviso quando um teste terminar ou o preço aumentar. Só são listadas as assinaturas que a rotina consegue identificar com segurança. Se não encontrar nada, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Uma assinatura mantida não será apresentada de novo, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento. A mensagem só é enviada quando você a envia. Entre as execuções, a rotina verifica as assinaturas diariamente e cria uma tarefa quando um teste ou uma renovação será cobrado nos próximos 7 dias.

Para fazer o cancelamento no site, como mudar para um plano gratuito, peça isso no chat da tarefa. Seu pedido vale como autorização: a The Machine faz isso no navegador, mas qualquer ação além do que você pediu aguarda sua confirmação. Consulte [Fazer](do-it.md).

**Manter contato** lembra você de falar de vez em quando com alguém próximo, somente quando houver um motivo de verdade. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você mesmo troca mensagens, nos dois sentidos, há vários meses. Ou toque em **Outra pessoa** para encontrar pelo nome ou endereço qualquer pessoa no seu Graph. Pressione Enter para adicionar a primeira correspondência. Esc fecha a janela. Contatos de trabalho e colegas não aparecem nessa lista. Remova alguém com ×.

O lembrete só aparece quando faz muito mais tempo que o habitual desde a última conversa e há algo específico para dizer: uma novidade que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda em aberto ou uma mensagem que você nunca respondeu.

Uma novidade com uma data futura, como uma mudança no mês seguinte, é analisada de novo logo depois dessa data, junto com as mensagens mais recentes da pessoa. É criada uma tarefa com o motivo e uma mensagem curta, preparada no lugar em que você costuma conversar com ela, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana, um por pessoa por mês, e não envia nenhum para alguém com quem você tenha conversado recentemente. A opção **Não precisa** em um lembrete faz com que a rotina espere mais antes de lembrar você sobre aquela pessoa, e o intervalo aumenta a cada vez.

A rotina nunca envia notificações e fica sempre na área Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca se baseia em trabalho (o que chegou às suas contas de trabalho, ou uma promessa ou fato relacionado ao trabalho) e, quando possível, prepara a mensagem em uma conversa fora do trabalho.

**Achados de usados** monitora uma busca em um site de produtos usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca no site com os filtros que quiser, copie o endereço dos resultados e cole-o depois de tocar em **Adicionar**. Se quiser, adicione filtros com suas próprias palavras, como “menos de 300, num raio de 30 km, sem ‘para peças’”. Cada busca é uma rotina separada, então adicione outra para fazer uma nova busca.

A cada 3 horas, a rotina abre a busca no próprio navegador da The Machine e procura anúncios que ainda não viu. Preço, distância e palavras que você excluiu são verificados primeiro, com código simples.

Cada anúncio novo que passar pelos filtros é aberto, e sua IA avalia o estado do produto com base na foto e na descrição, e o vendedor com base nas avaliações, na classificação e no tempo de existência da conta. Os anúncios que parecem bons são reunidos em uma tarefa, cada um com foto, título, preço e uma avaliação de uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos anúncios são adicionados no início, o total aumenta e você recebe outra notificação, porque boas ofertas desaparecem rápido. Quando você marca a tarefa como concluída, o próximo anúncio inicia uma nova tarefa. Uma execução sem bons anúncios não muda nada.

A rotina é cuidadosa e mantém os custos baixos: uma leitura da busca por execução, no máximo 6 anúncios abertos por execução, com uma pausa entre eles, e no máximo 40 anúncios verificados por dia em todas as suas buscas. Cada verificação é uma pergunta curta à sua IA e inclui uma foto. Na primeira execução, são verificados os anúncios mais recentes, e os demais são marcados como vistos. Assim, as próximas execuções mostram somente novidades.

Se o site pedir que você entre, mostrar uma verificação de robô ou bloquear a leitura, uma tarefa avisará você e mostrará **Abrir** para ver a página no navegador da The Machine. Entre ou faça a verificação você mesmo. Na próxima execução, a rotina tentará ler a página de novo. A The Machine nunca entra na sua conta nem resolve verificações por você, e nunca entra em contato com vendedores, faz ofertas ou compra.

**Alterar busca** no cartão da rotina permite inserir outro endereço ou mudar os filtros. **Mudar quando** permite escolher outra frequência, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas on-line no seu e-mail e identifica o que você compra repetidamente, como café, ração ou vitaminas. Quando um produto provavelmente estiver perto de acabar, a rotina cria uma tarefa com o produto, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [a finalização da compra da loja](shop.md) com o mesmo produto e a mesma quantidade, quando a The Machine consegue confirmar a correspondência. Se não conseguir, abre a página do produto na loja. Confira o pedido e pague na página da loja. A The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo produto em intervalos regulares. Por isso, uma compra única ou um intervalo fora do comum não cria uma tarefa. Por enquanto, ela lê lojas que usam Shopify. Sua IA lê somente novos e-mails de pedido dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações. Quando você compra o produto de novo, a tarefa aberta é encerrada.

**Ligar os pontos** compara seus tópicos recentes lado a lado uma vez por semana, procurando algo que só aparece quando tópicos separados são analisados em conjunto. Por exemplo, três clientes relatam o mesmo bug e outro tópico tem a solução, ou uma data da família coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana. Cada uma inclui citações das mensagens relacionadas e um rascunho ou plano pronto. Trabalho e Pessoal nunca são misturados. Uma relação fraca, uma data que já passou ou algo que uma tarefa já cobre não cria uma tarefa. Tópicos relacionados uma vez não são relacionados de novo. Se nada ficar claro na semana, a rotina mostrará **Nada de novo**.

Ela lê cada tópico uma vez, e só o lê de novo quando chega uma nova mensagem, então uma semana usa apenas algumas perguntas curtas à sua IA. **Rodar agora** verifica na hora. **Testar** em **Editar** mostra o que a rotina criaria, sem criar tarefas.

**O que mudou?** compara mensagens novas com mensagens antigas uma vez por semana, nos seus e-mails e chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e outros), inclusive entre serviços: uma mensagem no WhatsApp pode mudar o sentido de algo que alguém disse por e-mail meses atrás. Trabalho e Pessoal nunca são comparados. A rotina ainda não está disponível para todo mundo: ela só aparece em Modelos nas Machines em que foi ativada.

Um recurso que você lançou pode eliminar uma objeção de um comprador, uma recomendação pode atender a uma nova necessidade ou uma decisão que você explicou pode se basear em uma suposição que já não é válida.

Uma tarefa explica com clareza o que mudou e em relação a quê, como "a Acme agora diz que a exportação está disponível; no e-mail de março, dizia que ainda faltava" ou "sua mensagem de março no WhatsApp", e mostra as duas mensagens e um rascunho ou uma comparação.

Nada é enviado automaticamente. Check-ins, aniversários, newsletters e notícias sem nenhuma mudança não criam tarefas. **Não precisa** descarta o tópico anterior, mesmo que chegue outra atualização. A rotina verifica uma amostra e cria no máximo quatro tarefas por semana, então pode deixar passar alguma correspondência. **Parar** encerra as verificações.

**Descobertas** pesquisa na internet uma vez por semana o que pode mudar o que você faz: uma bolsa ou um prazo que se aplique ao seu trabalho, uma regra que afete um projeto, uma ferramenta melhor para resolver um problema nas suas tarefas. A pesquisa usa seus projetos, as tarefas que continuam abertas há dias, o que a rotina aprendeu sobre você e seus interesses no resumo diário. É comum não encontrar nada. Nesse caso, nenhuma tarefa será criada.

Trabalho e Pessoal são analisados separadamente, e cada descoberta vira uma tarefa discreta naquela área, com uma explicação curta e links para as fontes. A rotina nunca pesquisa a mesma coisa duas vezes em uma semana nem mostra a mesma página duas vezes. **Não precisa**, com um motivo, orienta a rotina, e duas descobertas sobre o mesmo assunto fazem com que ela pare. **Fazer** em uma descoberta apenas lê e prepara rascunhos. Para se inscrever ou enviar algo, ela precisa da sua autorização.

As pesquisas usam somente palavras simples em inglês, palavras dos tópicos do seu resumo e este ano ou o próximo, como “bolsa para inovação de pequenas empresas de software”. Todas as outras palavras ficam de fora: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. As palavras que você mudar orientam o que a rotina pesquisa, mas ela continua usando seu próprio código, e essas palavras nunca mudam o que uma pesquisa pode enviar.

As pesquisas usam o serviço de busca na internet que sua Machine já tem. Cada execução tem um limite de pesquisas e de uso de IA e para quando esse limite é atingido.

Enquanto a rotina de um modelo mantiver as instruções do modelo, ela será executada com seu próprio código, sem usar seu plano de IA. Por exemplo, a Limpeza de spam lista primeiro em código as novas mensagens de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra alguma. Manter contato pergunta somente sobre as uma ou duas pessoas que selecionou. Um novo nome mantém esse comportamento. Quando você muda as instruções, a rotina passa a ser executada como qualquer outra, com base nas suas palavras.

A Limpeza de newsletters e a Limpeza de spam continuam gerando a mesma tarefa, com uma opção para cada e-mail. Uma rotina de Aniversários editada mostra o resultado e, no máximo, um rascunho, em vez de uma tarefa por pessoa. **Voltar ao modelo** em **Editar** restaura as instruções do modelo.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e mostra o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma falha, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam mensagens, respondem, publicam nem mudam nada. Elas abrem páginas encontradas no que leram ou em uma busca, endereços de páginas simples e sites conhecidos, nunca um endereço inventado para carregar o que foi lido. Somente um modelo pode alterar e-mails, e apenas o que você confirmar na tarefa correspondente.

Quando o trabalho de uma rotina termina com uma publicação ou mensagem, ela faz tudo até essa etapa e mostra o rascunho, como **Publicaria no X:**. Depois de uma execução real, o rascunho aparece em uma tarefa para você aprovar. Um teste só o mostra.

O nome da rotina diz do que ela trata e onde o resultado aparece. **Da sua rotina**, logo abaixo, abre a rotina. O botão indica a etapa, como **Preparar publicação**: isso prepara o conteúdo, mas não publica nada. Você publica a partir do resultado. Se a The Machine não puder publicar por você, o botão abre a página em que você pode fazer isso.

A tarefa começa na área da conta de onde o conteúdo será enviado, como Trabalho para a conta X da sua empresa, para que você nunca precise mudar a área.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, escolhidas de acordo com o que a rotina faz. Somente as habilidades adequadas são lidas por inteiro. O resultado lista essas habilidades em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou mudar algo.

Suas rotinas aparecem em **Suas rotinas**, abaixo das sugestões. Um resultado longo é recolhido e mostra uma prévia curta. **Mostrar mais**, ou tocar no resultado, abre o texto completo.

Cada execução conhece o resultado anterior, então pode dizer o que mudou desde a última vez.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para fazer a leitura que se repete toda vez, como quais e-mails ou mudanças no GitHub verificar. Nas próximas execuções, ela começa lendo esses dados com código simples. Depois, a IA escolhe o que importa e escreve o resultado usando menos tokens. Uma receita só lê. Se parar de funcionar, a execução faz a leitura sozinha e corrige o problema. A receita aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, as execuções perdidas não se acumulam: somente a mais recente é executada, uma vez. Cada data é processada uma vez, mesmo depois de uma reinicialização.

As rotinas são executadas uma de cada vez e aguardam quando o uso do seu plano de IA está baixo, como todo trabalho em segundo plano. **Rodar agora** executa a rotina na hora, antes das execuções programadas. O resultado aparece no cartão quando estiver pronto. Se uma execução travar ou não puder começar naquele dia, será marcada como malsucedida, e a próxima execução tentará de novo.

## Alterar ou parar a rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** muda o nome e o que ela faz. A frequência e os resultados anteriores são mantidos. **Mudar quando** permite definir uma nova frequência com suas próprias palavras, como "todos os dias úteis às 8h". As duas opções têm **Salvar** e **Cancelar**. No computador, pressionar Esc ou clicar fora também cancela.

Em **Editar**, **Testar** executa as novas instruções uma vez e mostra o resultado ali. A rotina continua como estava até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas, e nada do período pausado é executado depois. **Parar** encerra a rotina de vez.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma rotina para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina, ou escreve no chat dela, e a observação vale para todas as execuções, como "nunca use emojis", a tarefa oferece **Mudar também a rotina**, tanto na tarefa quanto no chat, abaixo da resposta. A opção mostra o que será alterado nas instruções da rotina, que só muda quando você toca em **Mudar**. **Deixar como está** mantém tudo como estava. Uma correção que vale somente para aquele rascunho não oferece essa opção.

## Avançado: etapas de script

Não é preciso escrever scripts: diga com suas próprias palavras o que a rotina deve fazer, e sua Machine cuida do resto.

Para usuários avançados, uma rotina também pode executar seus próprios comandos na sua Machine. No menu ⋯, selecione **Avançado: etapas de script**. **Editar** só mostra os comandos quando a rotina já tem algum. **Buscar dados** executa primeiro um comando, na pasta definida (ou na sua pasta pessoal, se estiver vazia), por no máximo o tempo especificado em segundos. O que o comando exibe é enviado à execução para ser processado. Se não houver instruções, o resultado será o que o comando exibir.

Depois de duas execuções que falharem da mesma forma, sua Machine verifica se uma habilidade está desativada, se um comando ou uma pasta está ausente ou inacessível ou se uma página de busca está faltando. Se encontrar algum desses problemas, ela avisa você uma vez e aguarda. Abra a rotina para corrigir o problema. As execuções automáticas voltam quando tudo estiver funcionando de novo. Uma rotina que você pausou continua pausada.

Indisponibilidades temporárias, limites de uso, tempos limite do navegador e **Nada de novo** não pausam uma rotina. **Testar** não conta como uma das duas falhas.

**Verificação** recebe o resultado como entrada após a execução. Se terminar com um erro, a execução mostrará **Não funcionou** e a mensagem da verificação. Um comando de Buscar dados que falhar também mostrará a mesma coisa.

Um comando deve estar em uma única linha e é executado sem um shell: não use pipes nem variáveis. As etapas de script são definidas por você somente no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e avisam que isso foi feito. Ainda assim, nada é enviado nem mantido. Uma rotina nunca envia nada, então uma etapa de script só deve ler.

## Das suas tarefas do OpenClaw

Se você já criou tarefas programadas no OpenClaw, sua Machine as lê, mas nunca as altera, e oferece como rotinas, em **Sugerido**, aquelas que se encaixam. Cada uma foi executada uma vez, então você vê um resultado real.

A rotina mantém as correções que você fez na tarefa e ignora o que ela enviou ou publicou. Uma tarefa que executou um script, ou leu o que uma tarefa de script coletou, inclui esse script como Buscar dados. **Adicionar** cria uma rotina, e **Não, obrigado** impede que essa tarefa seja sugerida novamente. Uma tarefa que lembrava você de fazer algo aparece em Tarefas como uma sugestão de tarefa recorrente.

Antes de adicionar uma sugestão, **Editar** e **Mudar quando**, no menu ⋯, permitem alterá-la como qualquer rotina. **Rodar de novo** a executa na hora com as instruções atuais, para ver resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. A rotina só lê, é executada uma vez por toque e substitui o resultado anterior pelo novo.

Você pode ter até três sugestões aguardando ao mesmo tempo. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só será desativada quando você tocar em **Desativar**. Você pode ativá-la de novo no OpenClaw. **Manter** deixa as duas em execução.

## Com base no que você faz

Sua Machine também percebe tarefas que você faz com frequência e as oferece como rotinas em **Sugerido**, mesmo sem o OpenClaw. Ela procura:

- o mesmo pedido três vezes seguidas ou mais, como "resuma os chamados de suporte em aberto" toda segunda-feira;
- um e-mail que você envia com frequência, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como e-mails da escola e de clubes para seu parceiro: um resumo semanal poupa você de encaminhá-los;
- o mesmo pedido que você responde com frequência, como uma aprovação mensal para a mesma pessoa.

Cada sugestão diz o que a rotina percebeu, como "Pedido feito 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e já foi executada uma vez para você ver um resultado real. Pense em um resumo da equipe, um briefing antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um panorama dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere algo que seja específico para você e claramente útil: um resumo de notícias baseado somente nas suas próprias newsletters, nunca um resumo genérico. Se nada se encaixar, nenhuma sugestão será criada.

Ela verifica no máximo uma vez por dia e traz no máximo uma nova sugestão por semana, sem enviar notificações. **Não, obrigado** impede que aquela sugestão apareça de novo. Os encaminhamentos e as respostas continuam na conta de onde foram enviados, então Trabalho e Pessoal não se misturam. Tudo fica na sua Machine. Uma tarefa que você conclui com frequência aparece como uma sugestão de tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é um trabalho que sua Machine faz sozinha e mostra para você. Use uma tarefa recorrente para "pagar o aluguel no dia primeiro" e uma rotina para "todas as sextas-feiras, me diga quais negócios ficaram sem novidades".
