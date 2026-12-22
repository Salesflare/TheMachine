---
title: Rotinas
area: cards
summary: O trabalho que sua Machine faz sozinha, de tempos em tempos, como um resumo das suas negociações em aberto às segundas-feiras. Ela só lê.
covers: tab:routines
code: routines.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, mail_cleanup.py, mail_cleanup_app.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 91889b84628bdffb
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga, em uma linha, o que ela deve fazer e quando: "toda segunda-feira às 9h, resuma minhas negociações em aberto" ou "todas as manhãs de dias úteis, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Se você não informar um horário, ela será executada às 8h. O horário segue o relógio da sua Machine. A primeira execução dá a ela um nome curto.

Ao tocar em **Adicionar**, primeiro é feita uma execução de teste, para você ver o resultado antes de manter a rotina. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina no ritmo definido, **Mudar** testa outras palavras ou um nome novo e **Cancelar** descarta a rotina.

## Quando algo acontece

Uma rotina também pode ser executada quando chega uma mensagem. Comece com "sempre que", depois diga o que acontece, uma vírgula e o que fazer: "sempre que um cliente relatar um bug, procure relatos existentes no GitHub e prepare um follow-up". Adicione uma condição com "somente se": "sempre que chegar uma fatura, somente se ela passar de 1.000, adicione-a à minha planilha".

A execução de teste é um **Testar com base no histórico**: ela lista quais mensagens dos últimos 14 dias teriam iniciado a rotina, sem executar nada. Em uma caixa de entrada movimentada, ela verifica as centenas de mensagens mais recentes e informa até quando conseguiu voltar. Se as mensagens começarem mais tarde, como no caso de uma caixa de e-mail conectada recentemente, ela informa onde começam. Toque em **Testar com base no histórico** no cartão da rotina para repetir o teste. O cartão mostra **Quando** e o que acontece, no lugar de um ritmo.

**Teste na mais recente** executa a rotina de verdade na mensagem mais recente encontrada e mostra o resultado, o que ela leu e o que deixou de fora. Nada é enviado nem salvo. **Experimente no próximo** usa outra mensagem.

Para executar uma habilidade dessa forma, selecione **Executar quando…** nela em Aprendizado > Habilidades. O cartão mostra o nome da habilidade.

A rotina verifica e-mails e chats, a menos que suas palavras indiquem um serviço ("no Slack", "por e-mail") ou reuniões ("um convite para reunião"). Informe um endereço ou domínio ("qualquer pessoa em acme.com") para monitorar apenas essas mensagens. Informe uma empresa, Trabalho ou Pessoal para manter a rotina nessa área.

Ela só verifica as mensagens que chegam depois que você adiciona ou retoma a rotina. Nunca é executada com base no histórico importado, no que uma conta recém-conectada traz na primeira sincronização, nas suas próprias mensagens ou em qualquer conteúdo criado pela The Machine, como o rascunho de uma rotina.

Cada execução permanece na área das mensagens que a iniciaram: ela só lê as mensagens dessa área e usa apenas o que a The Machine aprendeu nela. Os rascunhos ficam em uma tarefa para você, como acontece com qualquer rotina.

As verificações simples vêm primeiro: o tipo de mensagem, quem a enviou e a área a que pertence. Só quando suas palavras exigem uma avaliação, como "relata um bug", um pequeno modelo de IA lê as mensagens novas em lotes e com um limite diário, para manter o custo baixo.

Mensagens de uma mesma conversa iniciam uma única execução, e uma conversa que já iniciou uma execução não inicia outra por 12 horas. Uma mensagem direta do Slack conta como uma conversa; em um canal, cada thread conta como uma conversa. Uma nova resposta de um cliente em uma conversa do Intercom conta como uma nova mensagem, que será lida pelo modelo pequeno. Se uma execução ainda estiver aguardando, ela incluirá as novas mensagens.

O cartão informa quantas execuções a rotina inicia por dia: até 50, a menos que você escolha outro número. Em **Mudar quando**, a opção Execuções por dia permite escolher 20, 50, 100 ou Sem limite. Quando todas as execuções do dia forem usadas, o cartão mostrará Pausada por hoje e contará as mensagens que ficaram de fora. Aumentar o limite reativa a rotina na hora.

Mesmo com Sem limite, continuam valendo o limite diário de mensagens verificadas pelo modelo pequeno e seu orçamento de uso, além do orçamento diário de uso da própria rotina. Quando esse orçamento acabar, ela será pausada até o dia seguinte.

**Mudar quando** alterna entre um ritmo e as palavras "sempre que ...". **Pausar** impede a rotina de verificar mensagens. Depois de tocar em **Retomar**, ela começa a partir das próximas mensagens recebidas.

## Modelos

Em **Modelos**, na parte de baixo de Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez na hora e depois todas as manhãs às 7h30 (Limpeza de spam a cada hora, Achados de usados a cada 3 horas, Ligar os pontos, O que mudou? e Descobertas uma vez por semana, Assinaturas e testes uma vez por mês). O cartão mostra as palavras da rotina, como em qualquer outra, e **Editar** permite alterá-las ou mudar o nome.

Quando chegam muitas newsletters e Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), uma linha acima das tarefas informa quantas chegaram e o que a rotina faria, com as opções **Ativar** e **Não, obrigado**.

Limpeza de spam é oferecida da mesma forma quando 5 ou mais e-mails são movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. **Não, obrigado** significa que ela não será oferecida novamente. Isso também vale para um modelo que você já teve.

**Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do dia anterior. Cada uma tem as opções **Manter** ou **Cancelar inscrição**. Para cancelar a inscrição, a rotina usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento do seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela sua inscrição na página da lista, usando o próprio navegador. Você fica responsável por fazer login, passar pelo captcha ou escolher as opções da página. A linha informa o motivo e mostra **Abrir página de cancelamento**.

Se você só quer evitar tarefas de uma lista, mas quer continuar recebendo os e-mails, diga "Nenhuma mensagem desta lista precisa virar uma tarefa" no chat de uma delas.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails enviados por um endereço de grupo, como um Grupo do Google, aparecem em nome de quem os escreveu, e a rotina nunca cancela sua inscrição no grupo. Se o remetente não tiver um processo de cancelamento próprio, a linha mostrará **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Cada um tem as opções **Spam** e **Não é spam**. O Outlook move o spam para a pasta Lixo Eletrônico, e o Gmail marca como spam. A rotina verifica os e-mails a cada hora, então o spam geralmente já está lá quando você chega. Enquanto a tarefa estiver aberta, novas mensagens de spam serão adicionadas a ela.

Uma conta do Gmail conectada com acesso somente de leitura, como em uma Machine hospedada, não pode mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcá-lo no Gmail, e a The Machine memoriza o remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostrará **Conectar e-mail** no lugar de **Adicionar**.

Remetente desconhecido significa alguém para quem você nunca escreveu. Um "Re:" só conta como conversa em uma thread em que você escreveu. E-mails enviados por um endereço de grupo, como um Grupo do Google, são associados a quem os escreveu, nunca ao grupo.

A rotina não pergunta novamente sobre um remetente para o qual você escolheu **Não é spam** nessa caixa de e-mail. Se um remetente que você marcou como spam, na tarefa ou na caixa de entrada, voltar a enviar mensagens para essa caixa, ele aparecerá na próxima tarefa como **Já marcado como spam**, com **Spam** selecionado. Basta tocar uma vez para confirmar.

**Spam** move apenas aquele e-mail, nunca o restante da conversa. Cada mensagem enviada por um grupo ou lista de e-mails é analisada do zero. As mensagens que você mesmo moveu para spam também ajudam a rotina a identificar e-mails parecidos.

Nada muda até você confirmar na tarefa ou dizer que sim em [Conversa](talk-live.md). Toque em um remetente para ler o e-mail primeiro: ele continua como não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da internet não carregam, para que o remetente não saiba que o e-mail foi aberto.

A rotina não pergunta novamente sobre remetentes que você já avaliou. Se em um dia não houver newsletters ou spam, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Depois que você avaliar todos os remetentes, a tarefa informa que foi concluída e mostra **Marcar como concluído**.

**Resumo diário** escolhe, uma vez por dia, os poucos trechos de newsletters que valem seu tempo e os reúne em uma tarefa. Cada trecho explica em uma linha por que é relevante para você. Toque nele para ler o e-mail ou use **Abrir no seu e-mail**. Só entram newsletters, nunca e-mails de pessoas, recibos ou remetentes dos quais você cancelou a inscrição, e nunca o que você já leu. Se nada se destacar, nenhuma tarefa será criada.

A rotina aprende do que você gosta com base no que abre, marca com estrela ou arquiva sem ler, além das opções **Mais assim** e **Menos assim** em cada seleção. Os temas usados ficam no cartão da rotina, em **Mais de** e **Menos de**. Remova um tema com × ou adicione o seu. Os temas tracejados foram aprendidos pela própria rotina. Um novo resumo substitui o que estiver aberto, e a rotina nunca envia notificações.

Ela só lê o remetente, o assunto e o começo de cada newsletter nova. Depois, faz uma pergunta curta à sua IA sobre cada uma, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Depois que você altera as palavras da rotina, ela passa a funcionar como qualquer outra rotina, com base nas suas palavras.

**Aniversários** cria uma tarefa para cada pessoa próxima que faz aniversário hoje: pessoas para quem você mesmo escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma saudação curta, preparada onde você costuma conversar com a pessoa, como no chat do WhatsApp ou na conversa por e-mail, no idioma dela. A mensagem só é enviada quando você a envia. Se ninguém fizer aniversário no dia, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários (eventos de aniversário do Google e o calendário Aniversários, lidos todas as manhãs mesmo quando não estão sincronizados, e o calendário Aniversários do Outlook), dos seus contatos do Google em uma Machine auto-hospedada e de um campo de data chamado Birthday no perfil de uma pessoa no Graph. Se nenhum deles tiver um aniversário, o resultado mostrará **Ainda não há informações de aniversário** e explicará como adicionar algumas.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferece a opção de ler a página de aniversários do Facebook. Toque em **Importar** e a The Machine abre a página no próprio navegador, rola até carregar todos os meses e lê o nome e o aniversário de cada amigo. Ela informa quantos encontrou e quais correspondem a pessoas no Graph pelo nome e sobrenome. Se mais de uma pessoa tiver o mesmo nome, ela não será incluída e aparecerá na lista.

Só **Salvar** adiciona os dados à página de cada pessoa: o aniversário e a foto do perfil do Facebook, se a pessoa ainda não tiver uma foto. Um aniversário ou uma foto que você definir na página permanece como está, e uma foto existente nunca é substituída. Nada é gravado no Facebook.

A rotina não lê os dados novamente por conta própria. Para fazer isso, toque em **Importar de novo** na tarefa. Você precisa estar conectado ao Facebook no navegador. Se não estiver, toque em **Entrar no Facebook** na tarefa e faça login. Depois que entrar, a rotina lê a página automaticamente. A The Machine nunca faz login por você.

A rotina conta os amigos que não correspondem a ninguém no Graph e mostra alguns nomes. **Adicionar … como contatos pessoais** adiciona todos de uma vez, também depois de tocar em Salvar. Cada pessoa é adicionada com nome e aniversário, nunca compartilhada com um Fleet de Trabalho. Nomes que já pertencem a alguém no Graph ou a alguém que você excluiu permanentemente são ignorados. Os lembretes de aniversário continuam sendo enviados apenas para pessoas para quem você escreve.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de tocar em **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa. Ela informa o custo, a próxima cobrança e se um período de teste está acabando ou se o preço vai aumentar. A lista inclui apenas as assinaturas que a rotina consegue identificar com certeza. Se nada for encontrado, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Uma assinatura mantida não aparece novamente, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento. A mensagem só é enviada quando você a envia. Entre uma execução e outra, a rotina verifica tudo diariamente e cria uma tarefa quando um período de teste ou uma renovação for cobrado nos próximos 7 dias.

Para cancelar a assinatura no site, por exemplo, para mudar para um plano gratuito, peça isso no chat da tarefa. Seu pedido vale como autorização: a The Machine faz isso no próprio navegador, e qualquer ação além do que você pediu aguarda sua confirmação. Consulte [Fazer](do-it.md).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, mas só quando houver um motivo de verdade. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você troca mensagens há meses. Toque em **Outra pessoa** para procurar no Graph qualquer outra pessoa pelo nome ou endereço. Pressione Enter para adicionar o primeiro resultado, ou Esc para fechar. Contatos de trabalho e colegas não aparecem nessa lista. Remova alguém com ×.

A rotina só cria um lembrete quando faz muito mais tempo do que o habitual que vocês não conversam e há algo específico a dizer: uma novidade que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda pendente ou uma mensagem que você nunca respondeu.

Se uma novidade tiver uma data futura, como uma mudança no mês que vem, a rotina volta a verificá-la logo depois dessa data, considerando as mensagens mais recentes da pessoa. Ela cria uma tarefa com o motivo e uma mensagem curta, preparada onde você costuma conversar com a pessoa, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana e um por pessoa por mês. Ela não envia um lembrete para alguém com quem você falou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais tempo antes de voltar a perguntar sobre essa pessoa, e esse intervalo aumenta a cada vez.

A rotina nunca envia notificações e permanece na área Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca usa informações de trabalho (o que chegou às suas contas de trabalho ou uma promessa ou fato sobre o trabalho) e prepara a mensagem em uma conversa fora do trabalho, quando houver uma.

**Achados de usados** monitora uma busca em um site de usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça a busca no site com os filtros desejados, copie o endereço dos resultados e cole-o depois de tocar em **Adicionar**. Se quiser, acrescente filtros com suas próprias palavras, como “até 300, num raio de 30 km, sem ‘para peças’”. Cada busca é uma rotina separada, então adicione outra para a próxima busca.

A cada 3 horas, a rotina abre a busca no navegador da própria The Machine e procura anúncios que ainda não viu. O preço, a distância e as palavras que você excluiu são verificados primeiro, com código simples.

A rotina abre cada anúncio novo que passar pela verificação. Sua IA avalia o estado do item com base na foto e na descrição, e avalia o vendedor com base nas avaliações, na classificação e no tempo de existência da conta. Os anúncios promissores aparecem em uma tarefa, cada um com foto, título, preço e uma avaliação de uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novas descobertas são adicionadas no topo, o número de resultados aumenta e você recebe outra notificação, porque boas ofertas acabam rápido. Quando você marca a tarefa como concluída, a próxima descoberta começa uma nova tarefa. Uma execução sem bons resultados não muda nada.

A rotina é cuidadosa e mantém os custos baixos: faz uma leitura da busca por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação é uma pergunta curta à sua IA, com uma foto. Na primeira execução, ela verifica os anúncios mais recentes e marca os demais como vistos. Assim, as execuções seguintes mostram apenas o que é novo.

Se o site pedir para você entrar, mostrar um teste para confirmar que você não é um robô ou impedir a leitura, uma tarefa informa isso e mostra **Abrir** para você ver a página no navegador da The Machine. Faça login ou passe pelo teste no próprio site. A próxima execução fará uma nova leitura. A The Machine nunca entra na sua conta nem resolve testes por você, e nunca entra em contato com vendedores, faz ofertas ou compra.

**Alterar busca** no cartão da rotina permite inserir um novo endereço ou mudar os filtros. **Mudar quando** permite escolher outro ritmo, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas on-line no seu e-mail e identifica o que você compra repetidamente, como café, ração ou vitaminas. Quando estiver perto da hora de comprar um item de novo, a rotina cria uma tarefa com o item, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [a finalização da compra da loja](shop.md) com o mesmo item e a mesma quantidade, quando a The Machine consegue confirmar que encontrou o item correto. Caso contrário, abre a página do item na loja. Confira o pedido e pague no site da loja. A The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo item feitos em intervalos regulares. Uma compra única ou um intervalo fora do comum não cria uma tarefa. Por enquanto, ela verifica lojas que usam Shopify. Sua IA lê apenas novos e-mails de pedido dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações. Fazer outro pedido do item encerra a tarefa que estiver aberta.

**Ligar os pontos** analisa lado a lado suas conversas recentes uma vez por semana, procurando tarefas que só ficam claras quando várias conversas são consideradas juntas. Por exemplo, três clientes relatam o mesmo bug e uma outra conversa traz a solução, ou uma data da família coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana. Cada uma cita as mensagens relacionadas e inclui um rascunho ou plano pronto. Trabalho e Pessoal nunca são misturados. Uma relação fraca, uma data que já passou ou algo que uma tarefa já cobre não cria uma nova tarefa. A rotina também não relaciona de novo conversas que já juntou. Se não houver nada claro naquela semana, ela mostrará **Nada de novo**.

A rotina lê cada conversa uma vez e só volta a lê-la quando chega uma mensagem nova, então uma semana usa algumas perguntas curtas da sua IA. **Rodar agora** executa a rotina imediatamente. **Testar** em **Editar** mostra o que ela criaria, sem criar tarefas.

**O que mudou?** compara mensagens novas com mensagens antigas uma vez por semana, nos seus e-mails e chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e outros), inclusive entre serviços. Uma mensagem do WhatsApp pode mudar o sentido de algo que um e-mail disse meses atrás. Trabalho e Pessoal nunca são comparados. A rotina ainda não está disponível para todo mundo: ela só aparece em Modelos nas Machines em que foi ativada.

Uma funcionalidade que você lançou pode eliminar uma objeção de um comprador, uma recomendação pode atender a uma nova necessidade ou uma decisão que você explicou pode se basear em uma suposição que não é mais válida.

Uma tarefa explica com clareza o que mudou e em relação a quê, por exemplo, "Agora a Acme diz que a exportação está disponível; no e-mail de março, dizia que ainda não estava" ou "sua mensagem de março no WhatsApp". Ela inclui as duas mensagens e um rascunho ou uma comparação.

Nada é enviado automaticamente. Check-ins, aniversários, newsletters e notícias sem mudanças não criam tarefas. **Não precisa** descarta aquela conversa anterior, mesmo que chegue outra atualização. A rotina analisa uma amostra e cria no máximo quatro tarefas por semana, então pode deixar passar alguma correspondência. **Parar** encerra as verificações.

**Descobertas** pesquisa na internet uma vez por semana novidades que podem mudar o que você faz: um subsídio ou prazo relacionado ao seu trabalho, uma regra que afeta um projeto ou uma ferramenta melhor para resolver um problema nas suas tarefas. A rotina considera seus projetos, tarefas que estão abertas há dias, o que aprendeu sobre você e seus interesses no resumo. É comum não encontrar nada. Nesse caso, nenhuma tarefa será criada.

Trabalho e Pessoal são analisados separadamente, e cada descoberta vira uma tarefa discreta na área correspondente, com uma explicação curta e links para as fontes. A rotina nunca pesquisa a mesma coisa duas vezes em uma semana nem mostra a mesma página duas vezes. **Não precisa**, junto com um motivo, ajuda a orientar as próximas buscas. Se duas descobertas tratarem do mesmo assunto, a rotina interrompe a busca. **Fazer** em uma descoberta apenas lê e prepara um rascunho. Inscrições ou envios aguardam sua autorização.

A busca envia apenas palavras simples em inglês, palavras dos temas do seu resumo e o ano atual ou o próximo, como “small software firm innovation grant”. Todas as outras palavras ficam de fora: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. As palavras que você alterar orientam a busca, mas a rotina continua usando o próprio código. Essas alterações nunca mudam o que uma busca pode enviar.

As buscas usam o serviço de pesquisa na internet que sua Machine já tem. Cada execução tem um limite de buscas e de uso de IA, e para quando chega a esse limite.

Enquanto a rotina de um modelo mantiver as palavras do modelo, ela será executada com código próprio, sem usar seu plano de IA. Por exemplo, Limpeza de spam primeiro lista com código as novas mensagens de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando há mensagens. Manter contato pergunta apenas sobre a uma ou duas pessoas que selecionou. Um nome novo mantém esse comportamento. Depois que você altera as palavras da rotina, ela passa a funcionar como qualquer outra rotina, com base nas suas palavras.

Limpeza de newsletters e Limpeza de spam continuam criando uma única tarefa, com uma opção para cada e-mail. Uma rotina Aniversários editada mostra o resultado e no máximo um rascunho, em vez de criar uma tarefa para cada pessoa. **Voltar ao modelo** em **Editar** restaura as palavras do modelo.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e exibe o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma execução que não funcionou, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da internet, GitHub e sites como X no navegador. Elas não enviam, respondem, publicam nem alteram nada. Elas abrem páginas encontradas no conteúdo que leram ou em uma busca, endereços simples de páginas e sites conhecidos, nunca um endereço inventado para transportar o que leram. Só um modelo altera e-mails, e apenas o que você confirmar na tarefa correspondente.

Quando o trabalho de uma rotina termina com uma publicação ou mensagem, ela executa tudo até essa etapa e mostra o rascunho, como **Publicaria no X:**. Depois de uma execução de verdade, o rascunho vira uma tarefa para você aprovar. Uma execução de teste apenas mostra o rascunho.

O nome da rotina indica o assunto e onde o resultado será usado. **Da sua rotina**, logo abaixo do nome, abre a rotina. O botão indica a etapa, como **Preparar publicação**: ele prepara o conteúdo, mas não publica nada. Você publica pelo resultado. Se a The Machine não puder publicar por você, o botão abre a página onde você pode fazer isso.

A tarefa começa na área da conta usada para enviar o conteúdo, como Trabalho para a conta da empresa no X, então nunca é preciso pedir para movê-la.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, escolhidas de acordo com o que a rotina faz. Apenas as habilidades relevantes são lidas por completo. O resultado lista as habilidades em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar nada.

Suas rotinas ficam em **Suas rotinas**, abaixo de qualquer sugestão. Resultados longos são recolhidos e exibidos em uma prévia curta. **Mostrar mais** ou tocar no resultado abre o texto completo.

Cada execução considera o último resultado para informar o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para repetir a leitura que sempre acontece da mesma forma, como identificar quais e-mails ou mudanças no GitHub verificar. Nas próximas execuções, ela começa lendo esses dados com código simples. Depois, a IA escolhe o que importa e escreve o resultado usando menos tokens. Uma receita só lê. Se deixar de funcionar, a rotina lê por conta própria e corrige o problema. A receita aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estava desligada ou ocupada, as execuções perdidas não se acumulam: apenas a mais recente é executada, uma vez. Cada data é processada uma única vez, inclusive depois de uma reinicialização.

As rotinas são executadas uma de cada vez e aguardam quando há pouco saldo de uso no seu plano de IA, como qualquer trabalho em segundo plano. **Rodar agora** executa a rotina na hora, antes das execuções agendadas. O resultado aparece no cartão quando estiver pronto. Se uma execução travar ou não puder começar naquele dia, ela aparecerá como não concluída, e a próxima execução tentará novamente.

## Alterar ou parar uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** altera o nome e o que ela faz. O horário das execuções e os resultados anteriores são mantidos. **Mudar quando** permite definir um novo ritmo com suas próprias palavras, como "todos os dias úteis às 8h". As duas opções têm **Salvar** e **Cancelar**. No computador, pressionar Esc ou clicar fora também cancela.

Em **Editar**, **Testar** executa as novas instruções uma vez e mostra o resultado ali. A rotina continua como estava até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas. Nada do que deixou de ser executado durante a pausa será executado depois. **Parar** encerra uma rotina de vez.

Você pode ter até 20 rotinas, incluindo as pausadas. Encerre uma para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e a observação vale para todas as execuções, como "nunca use emojis", a tarefa oferece **Mudar também a rotina**, tanto na própria tarefa quanto no chat, abaixo da resposta. A opção mostra o que será alterado nas instruções da rotina, que só muda quando você toca em **Mudar**. **Deixar como está** mantém tudo como está. Uma correção apenas para aquele rascunho não oferece essa opção.

## Avançado: etapas de script

Não é preciso escrever um script: diga com suas próprias palavras o que uma rotina deve fazer, e sua Machine cuida do resto.

Usuários avançados também podem executar comandos próprios na sua Machine. No menu ⋯, escolha **Avançado: etapas de script**. **Editar** mostra as etapas apenas depois que a rotina tiver alguma. **Buscar dados** executa um comando primeiro, na pasta indicada (ou na sua pasta pessoal, se nenhuma pasta for informada) e pelo tempo máximo definido em segundos. O que o comando imprimir é enviado à execução para ser usado. Se não houver instruções, o resultado será o que o comando imprimir.

Depois de duas execuções que falharem da mesma forma, sua Machine verifica se uma habilidade está desativada, se falta um comando ou uma pasta, se não há acesso a eles ou se uma página de busca está indisponível. Se encontrar um desses problemas, ela avisa você uma vez e aguarda. Abra a rotina para corrigir o problema. As execuções automáticas voltam quando a configuração estiver funcionando. Uma rotina que você pausou continua pausada.

Interrupções temporárias, limites de uso, tempo limite do navegador e **Nada de novo** não pausam uma rotina. **Testar** não conta para o limite de duas falhas.

**Verificação** recebe o resultado como entrada depois da execução. Se terminar com um erro, a execução mostrará **Não funcionou** e o que a verificação informou. Um comando de Buscar dados que falhar também será exibido dessa forma.

Cada comando deve ocupar uma linha e é executado sem shell: não use pipes nem variáveis. As etapas de script são suas e só podem ser definidas no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e informam isso, mas continuam sem enviar nem guardar nada. Uma rotina nunca envia nada, então as etapas de script devem apenas ler.

## Dos seus jobs do OpenClaw

Se você já criou jobs agendados no OpenClaw, sua Machine os lê (nunca os altera) e sugere como rotinas, em **Sugerido**, os que forem adequados. Cada um foi executado uma vez, então você pode ver um resultado real.

A rotina mantém as correções que você fez no job e deixa de fora o que ele enviou ou publicou. Se o job executava um script ou lia dados coletados por um job com script, essa etapa é incluída como Buscar dados. **Adicionar** transforma o job em uma rotina. **Não, obrigado** impede que a rotina volte a perguntar sobre esse job. Um job que lembrava você de fazer algo aparece em Tarefas como uma sugestão de tarefa recorrente.

Antes de adicionar uma sugestão, use **Editar** e **Mudar quando** no menu ⋯ para alterá-la, como faria com qualquer rotina. **Rodar de novo** executa a rotina agora com as instruções atuais, para ver resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela só lê, é executada uma vez por toque e substitui o resultado anterior pelo novo.

No máximo três sugestões podem ficar aguardando ao mesmo tempo. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só será desativada se você tocar em **Desativar**. Você pode ativá-la novamente no OpenClaw. **Manter** deixa os dois em execução.

## Com base no que você faz

Sua Machine também percebe tarefas que você faz com frequência e as sugere como rotinas em **Sugerido**, mesmo que você não use o OpenClaw. Ela procura:

- o mesmo pedido feito três vezes ou mais seguidas, como "resuma os chamados de suporte em aberto" toda segunda-feira;
- um e-mail que você envia com frequência, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como e-mails da escola ou do clube para sua parceira ou seu parceiro. Um resumo semanal poupa você de encaminhá-los;
- o mesmo pedido ao qual você responde com frequência, como uma aprovação mensal para a mesma pessoa.

Cada sugestão informa o que a rotina observou, como "Pedido 4 vezes seguidas" ou "Encaminhou 6 e-mails para Sam em 3 semanas", e inclui uma execução para você ver um resultado real. Pense em um resumo da equipe, um briefing antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um acompanhamento dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere coisas específicas para você e que sejam claramente úteis: um resumo de notícias só com base nas suas newsletters, nunca um genérico. Se nada se encaixar, nenhuma sugestão será criada.

Ela verifica os dados no máximo uma vez por dia e apresenta no máximo uma sugestão nova por semana, sem enviar notificações. **Não, obrigado** impede que a sugestão apareça de novo. Encaminhamentos e respostas permanecem na conta de onde foram enviados, então Trabalho e Pessoal não se misturam. Tudo fica na sua Machine. Uma tarefa que você conclui com frequência aparece como sugestão de tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é um trabalho que sua Machine faz sozinha e mostra para você. Use uma tarefa recorrente para "pagar o aluguel no dia primeiro" e uma rotina para "toda sexta-feira, me diga quais negociações esfriaram".
