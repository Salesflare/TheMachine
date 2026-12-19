---
title: Rotinas
area: cards
summary: Trabalhos que sua Machine faz sozinha, em uma frequência definida, como um resumo das suas negociações em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 71506a80bed96b89
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, faça um resumo das minhas negociações em aberto" ou "todas as manhãs dos dias úteis, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Se você não definir um horário, ela será executada às 8h, no horário da sua Machine. Na primeira execução, ela recebe um nome curto.

Primeiro, **Adicionar** faz um teste para você ver o resultado antes de manter a rotina. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina na frequência definida, **Mudar** testa outras palavras ou um nome novo e **Cancelar** descarta a rotina.

## Quando algo acontece

Uma rotina também pode ser executada quando uma mensagem chega. Comece com "sempre que", depois diga o que acontece, coloque uma vírgula e diga o que fazer: "sempre que um cliente relatar um bug, confira no GitHub se já existem relatos e prepare um follow-up". Para adicionar uma condição, use "somente se": "sempre que chegar uma fatura, somente se for acima de 1.000, adicione-a à minha planilha".

O teste é um **Testar com base no histórico**: ele lista as mensagens dos últimos 14 dias que teriam iniciado a rotina, sem executar nada. Em uma caixa de entrada movimentada, ele verifica as últimas centenas de mensagens e informa até quando conseguiu voltar. Se suas mensagens começarem depois, por exemplo, porque você acabou de conectar uma caixa de e-mail, ele informa a partir de quando elas aparecem. **Testar com base no histórico** no cartão da rotina faz o teste novamente. No lugar da frequência, o cartão mostra **Quando** ela é executada e o que acontece.

**Teste na mais recente** executa a rotina de verdade na mensagem mais recente encontrada e mostra o resultado, o que foi lido e o que ficou de fora. Nada é enviado nem salvo. **Experimente no próximo** usa outra mensagem.

Para executar uma habilidade desse jeito, selecione **Executar quando…** nela, em Aprendizado > Habilidades. O cartão da rotina mostra o nome da habilidade.

A rotina verifica e-mails e chats, a menos que você indique um serviço ("no Slack", "por e-mail") ou reuniões ("um convite para reunião"). Indique um endereço ou domínio ("qualquer pessoa em acme.com") para acompanhar somente essas mensagens. Indique uma empresa, Work ou Personal para limitar a rotina a essa área.

A rotina só verifica as mensagens que chegam depois que você a adiciona ou retoma. Ela nunca é executada com base no histórico importado, no que uma conta recém-conectada recebe de início, nas suas próprias mensagens ou em qualquer conteúdo criado pela The Machine, como um rascunho de rotina.

Cada execução permanece na área das mensagens que a iniciaram: a rotina só lê as mensagens dessa área e só usa o que a The Machine aprendeu nela. Os rascunhos ficam para você em uma tarefa, como em qualquer rotina.

Primeiro, a rotina faz verificações simples: o tipo de mensagem, quem a enviou e a área a que pertence. Só quando suas instruções precisam de interpretação, como "relatar um bug", um modelo pequeno de IA lê as novas mensagens, em lotes e com um limite diário, para manter o custo baixo.

As mensagens de uma mesma conversa iniciam uma única execução, e uma conversa que já iniciou uma execução não inicia outra por 12 horas. Uma mensagem direta do Slack conta como uma conversa; em um canal, cada thread conta como uma conversa. Uma nova resposta de um cliente em uma conversa do Intercom conta como uma nova mensagem, que será lida pelo modelo pequeno. Se uma execução ainda estiver aguardando, ela inclui as novas mensagens.

O cartão mostra quantas execuções a rotina inicia por dia: até 50, a menos que você escolha outro número. Em **Mudar quando**, defina Execuções por dia: 20, 50, 100 ou Sem limite. Quando todas as execuções do dia forem usadas, o cartão mostra Pausada por hoje e contabiliza as mensagens que ficaram de fora. Aumentar o limite retoma a rotina na hora.

Mesmo com Sem limite, ainda valem o limite diário de mensagens verificadas pelo modelo pequeno e seu orçamento de uso, além do orçamento diário de uso de cada rotina. Quando esse orçamento acaba, a rotina é pausada até amanhã.

**Mudar quando** alterna entre uma frequência definida e instruções com "sempre que...". **Pausar** interrompe as verificações. Depois de **Retomar**, a rotina começa a partir das próximas mensagens recebidas.

## Modelos

Em **Modelos**, no fim da página Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez logo de início e, depois, todas as manhãs às 7h30. Limpeza de spam é executada a cada hora; Achados de usados, a cada 3 horas; Ligar os pontos e Descobertas, uma vez por semana; e Assinaturas e testes, uma vez por mês. O cartão mostra as instruções da rotina, como em qualquer outra, e **Editar** permite mudar as instruções ou o nome.

Quando chega um grande volume de newsletters e a Limpeza de newsletters está desativada, ou seja, 25 ou mais em uma semana, de pelo menos 5 remetentes, aparece uma linha acima das tarefas informando quantas chegaram e o que a rotina faria, com as opções **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida da mesma forma quando 5 ou mais e-mails foram movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. **Não, obrigado** significa que ela não será oferecida de novo. Um modelo que você já usou nunca será oferecido novamente.

**Limpeza de newsletters** cria uma tarefa por área, de trabalho e pessoal, com as newsletters do último dia. Cada uma tem as opções **Manter** ou **Cancelar inscrição**. Para cancelar a inscrição, a rotina usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento pelo seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela sua inscrição na página da lista, usando o próprio navegador. Se for preciso fazer login, passar por um captcha ou escolher opções nessa página, você precisa fazer isso. A linha informa o motivo e mostra **Abrir página de cancelamento**.

Se você só quer evitar tarefas de uma lista e continuar recebendo os e-mails, diga "Nenhuma mensagem desta lista precisa de uma tarefa" no chat de uma das mensagens.

Recibos, pedidos e avisos de pagamento ficam de fora. Os e-mails que chegam por um endereço de grupo, como um Google Group, aparecem pelo nome de quem os escreveu. A rotina nunca cancela sua inscrição no grupo. Se o remetente não tiver uma opção própria para cancelar a inscrição, a linha mostra **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Cada um tem as opções **Spam** ou **Não é spam**. O Outlook move o spam para Lixo Eletrônico e o Gmail marca o e-mail como spam. A rotina verifica a cada hora, então o spam geralmente aparece antes de você. Novos e-mails de spam são adicionados à mesma tarefa enquanto ela estiver aberta.

Se o Gmail estiver conectado com acesso somente para leitura, como em uma Machine hospedada, não será possível mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcar a mensagem no Gmail, e a The Machine se lembra de que o remetente é spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Um remetente é desconhecido se você nunca escreveu para ele. Um assunto com “Re:” só conta como uma conversa em uma thread em que você escreveu. Os e-mails que chegam por um endereço de grupo, como um Google Group, são associados a quem os escreveu, nunca ao grupo.

A rotina não pergunta de novo sobre um remetente que você marcou como **Não é spam** nessa caixa de entrada. Se um remetente que você marcou como spam, na tarefa ou na sua caixa de entrada, voltar a enviar e-mails para ela, o e-mail aparecerá na próxima tarefa como **Já marcado como spam**, com **Spam** selecionado. Basta tocar uma vez para confirmar.

**Spam** move somente aquele e-mail, nunca o restante da conversa. Cada e-mail recebido por um grupo ou lista de e-mails é analisado do zero. O que você mesmo moveu para spam também ajuda a rotina a identificar e-mails parecidos.

Nada muda até você confirmar na tarefa ou dizer que sim em [Conversa](talk-live.md). Toque em um remetente para ler o e-mail antes: ele continua como não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da internet não carregam, então o remetente não consegue ver que você abriu o e-mail.

A rotina não pergunta de novo sobre remetentes para os quais você já decidiu. Se não houver newsletters ou spam em um dia, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Quando você decidir sobre todos os remetentes, a tarefa informa que foi concluída e mostra **Marcar como feito**.

**Resumo diário** escolhe, uma vez por dia, as poucas notícias de newsletters que valem seu tempo e reúne tudo em uma tarefa. Cada item explica em uma linha por que é relevante para você. Toque nele para ler o e-mail ou use **Abrir no seu e-mail**. A rotina inclui somente newsletters, nunca e-mails de pessoas, recibos ou remetentes cuja inscrição você cancelou. Ela também não inclui o que você já leu. Se nada se destacar, nenhuma tarefa será criada.

A rotina aprende o que interessa para você com base no que abre, marca com estrela ou arquiva sem ler, além das opções **Mais assim** e **Menos assim** em cada item. Os assuntos que ela seleciona aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um assunto com × ou adicione o seu. Os assuntos tracejados foram aprendidos pela rotina. Um novo resumo substitui o que estiver aberto, e a rotina nunca envia uma notificação.

Ela lê somente o remetente, o assunto e o início de cada nova newsletter, e faz uma pergunta curta à sua IA sobre cada uma, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Quando você muda as instruções, a rotina passa a funcionar como qualquer outra rotina, com base nelas.

**Aniversários** cria uma tarefa para cada contato próximo que faz aniversário hoje: pessoas para quem você escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de felicitações, preparada no lugar em que você costuma conversar com a pessoa, como no chat dela no WhatsApp ou na sua conversa por e-mail, no idioma dela. A mensagem só é enviada quando você envia. Se ninguém fizer aniversário naquele dia, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários: eventos de aniversário do Google e o calendário Aniversários, que são lidos todas as manhãs mesmo quando não estão sincronizados, e o calendário Aniversários do Outlook. Também podem vir dos seus contatos do Google em uma Machine hospedada por você e de um campo de data chamado Birthday de uma pessoa no Graph. Se nenhuma dessas fontes tiver um aniversário, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar algumas.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferece a opção de ler a página de aniversários do Facebook. Toque em **Importar** e a The Machine abre a página no próprio navegador, rola até carregar todos os meses e lê o nome e a data de aniversário de cada amizade. Ela mostra quantos aniversários encontrou e quais correspondem a pessoas no seu Graph, com base no nome e no sobrenome. Se mais de uma pessoa tiver o mesmo nome, a rotina ignora o nome e o lista.

Só **Salvar** mantém os dados, na página de cada pessoa: a data de aniversário e a foto de perfil do Facebook, se a pessoa ainda não tiver uma foto. A data ou a foto que você definir ali permanece, e uma foto que a pessoa já tenha nunca é substituída. Nada é escrito no Facebook.

A rotina não importa os dados novamente sozinha. Para isso, use **Importar de novo** na tarefa. O navegador precisa estar conectado ao Facebook. Caso não esteja, toque em **Entrar no Facebook** na tarefa e faça login. Depois que você entrar, a rotina lê a página automaticamente. A The Machine nunca faz login por você.

A rotina contabiliza as amizades que ainda não correspondem a ninguém no seu Graph e mostra alguns nomes. **Adicionar … como contatos pessoais** adiciona todas de uma vez, inclusive depois de tocar em Salvar: cada pessoa é adicionada com nome e aniversário, sem compartilhar os dados com um Fleet de Trabalho. A rotina ignora nomes que já pertençam a alguém no seu Graph ou a alguém que você tenha excluído permanentemente. Os lembretes de aniversário continuam aparecendo somente para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas, mesmo depois de **Importar de novo**.

**Assinaturas e testes** lê seus recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: o preço de cada uma, a próxima data de cobrança e um aviso quando um período de teste estiver acabando ou o preço aumentar. A rotina lista somente as assinaturas que consegue identificar com segurança. Se não encontrar nenhuma, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Se você mantiver uma assinatura, a rotina não perguntará de novo, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento. O rascunho só será enviado quando você enviar. Entre uma execução e outra, a rotina verifica tudo diariamente e cria uma tarefa quando uma renovação ou um período de teste estiver a até 7 dias da cobrança.

Para fazer algo no site da assinatura, como mudar para um plano gratuito, peça isso no chat da tarefa. Seu pedido é a autorização da The Machine: ela faz a ação no próprio navegador e aguarda sua confirmação para qualquer coisa além do que você pediu. Consulte [Fazer](do-it.md).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, somente quando houver um motivo real. No cartão da rotina, escolha as pessoas em uma lista curta de quem conversa diretamente com você, nos dois sentidos, ao longo de vários meses. Ou toque em **Outra pessoa** para encontrar qualquer outra pessoa no seu Graph pelo nome ou endereço. Pressione Enter para adicionar o resultado principal ou Esc para fechar. Contatos de trabalho e colegas não aparecem. Remova alguém com ×.

A rotina só envia um lembrete quando faz muito mais tempo que o normal desde a última conversa e há algo específico para dizer: novidades que a pessoa compartilhou, inclusive as do resumo na página dela, uma promessa ainda pendente ou uma mensagem que você nunca respondeu.

Se uma novidade tiver uma data futura, como uma mudança no próximo mês, a rotina verifica novamente logo depois dessa data, considerando as mensagens mais recentes. Ela cria uma tarefa com o motivo e uma mensagem curta preparada no lugar em que você costuma conversar com a pessoa, no idioma dela. A mensagem só é enviada quando você envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana e um por pessoa por mês. Ela não envia lembretes para quem você contatou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais para falar com aquela pessoa. A cada vez, ela espera um pouco mais.

A rotina nunca envia notificações e permanece em Personal: nunca é compartilhada com um Fleet de Trabalho, nunca usa informações de trabalho, ou seja, o que chegou às suas contas de trabalho ou uma promessa ou fato sobre o trabalho, e prepara a mensagem em uma conversa fora do trabalho, se você tiver uma.

**Achados de usados** acompanha uma busca em um site de usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça a busca no site com os filtros que quiser, copie o endereço dos resultados e cole-o depois de tocar em **Adicionar**. Se quiser, acrescente filtros com suas próprias palavras, como “abaixo de 300, até 30 km, sem ‘para peças’”. Cada busca é uma rotina diferente, então adicione outra para cada nova busca.

A cada 3 horas, a The Machine abre a busca no próprio navegador e procura anúncios que ainda não viu. Primeiro, ela confere o preço, a distância e as palavras que você quer excluir, usando código simples.

Cada novo anúncio que passa pelos filtros é aberto. Sua IA avalia o estado do produto com base na foto e na descrição, e o vendedor com base nas avaliações, na nota e no tempo de existência da conta. Os anúncios interessantes são reunidos em uma tarefa, cada um com foto, título, preço e uma avaliação em uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos anúncios serão adicionados no início. O número de anúncios aumenta e você recebe outra notificação, porque boas ofertas acabam rápido. Marque a tarefa como concluída para que uma nova descoberta inicie outra tarefa. Se uma execução não encontrar nada de interessante, nada muda.

A rotina é cuidadosa e econômica: faz uma leitura da busca por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação é uma pergunta curta à sua IA sobre uma foto. Na primeira execução, a rotina verifica os anúncios mais recentes e marca os demais como vistos. Assim, as execuções seguintes mostram somente as novidades.

Se o site pedir para você entrar, mostrar um teste para identificar robôs ou impedir a leitura, a tarefa avisa e mostra **Abrir** para você ver a página no navegador da The Machine. Entre ou faça o teste no site. A próxima execução tentará ler a página novamente. A The Machine nunca faz login nem resolve o teste por você, e nunca entra em contato com vendedores, faz ofertas ou compra.

**Alterar busca** no cartão da rotina permite inserir um novo endereço ou mudar os filtros. **Mudar quando** permite escolher outra frequência, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas on-line que chegam por e-mail e identifica o que você compra repetidamente, como café, ração para animais ou vitaminas. Quando for provável que você precise comprar algo de novo, a rotina cria uma tarefa com o produto, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [a finalização da compra na loja](shop.md) com o mesmo produto e a mesma quantidade, se a The Machine conseguir confirmar que encontrou o produto certo. Se não conseguir, ela abre a página do produto. Confira o pedido e pague na página da loja. A The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo produto, em intervalos regulares. Por isso, uma compra única ou um intervalo fora do comum não gera uma tarefa. Por enquanto, ela lê lojas que usam o Shopify. Sua IA lê somente os novos e-mails de pedido dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações. Quando você pede o produto de novo, a tarefa aberta é encerrada.

**Ligar os pontos** analisa lado a lado suas conversas recentes uma vez por semana, em busca de algo que só fica claro quando diferentes conversas são combinadas. Por exemplo, três clientes relatam o mesmo bug e outra conversa contém a solução, ou uma data em família coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana. Cada tarefa cita as mensagens relacionadas e inclui um rascunho ou plano pronto. Conteúdos de trabalho e pessoais nunca são combinados. Se a relação entre as conversas for fraca, a data já tiver passado ou uma tarefa já cobrir o assunto, nenhuma tarefa será criada. A rotina não volta a combinar conversas que já relacionou. Se não encontrar nada relevante em uma semana, ela mostra **Nada de novo**.

A rotina lê cada conversa uma vez e volta a lê-la somente quando chega uma nova mensagem. Assim, uma semana custa apenas algumas perguntas curtas à sua IA. **Rodar agora** executa a rotina na hora. **Testar** em **Editar** mostra o que ela criaria, sem criar tarefas.

**Descobertas** faz uma busca na web uma vez por semana por novidades que possam mudar o que você faz: uma bolsa ou um prazo que se encaixe no seu trabalho, uma regra que afete um projeto ou uma ferramenta melhor para um problema nas suas tarefas. A rotina usa seus projetos, as tarefas que continuam abertas há dias, o que aprendeu sobre você e os assuntos de interesse do seu resumo. É comum não encontrar nada. Nesse caso, nenhuma tarefa será criada.

A rotina analisa Work e Personal separadamente. Cada descoberta gera uma tarefa discreta na área correspondente, com uma breve explicação e links para as fontes. Ela nunca pesquisa o mesmo assunto duas vezes em uma semana nem mostra a mesma página duas vezes. A opção **Não precisa**, com um motivo, ajuda a orientar a rotina. Duas descobertas sobre o mesmo assunto fazem com que ela pare de procurá-lo. **Fazer** em uma descoberta só lê e prepara um rascunho. Para se inscrever ou enviar algo, a rotina aguarda sua autorização.

Uma busca envia somente palavras simples em inglês, palavras dos assuntos do seu resumo e o ano atual ou o próximo, como “small software firm innovation grant”. Todas as outras palavras ficam de fora: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. Mudar as instruções orienta o que a rotina procura, mas ela continua usando seu próprio código. As instruções nunca mudam o que uma busca pode enviar.

As buscas usam o serviço de busca na web que sua Machine já tem. Cada execução tem um limite de buscas e de uso da IA, e para quando atinge esse limite.

Enquanto a rotina de um modelo mantiver as instruções do modelo, ela será executada com código próprio, sem usar seu plano de IA. Por exemplo, a Limpeza de spam lista primeiro, usando código, os novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra algum. Manter contato pergunta somente sobre uma ou duas pessoas que selecionou. Um nome novo mantém esse funcionamento. Quando você muda as instruções, a rotina passa a funcionar como qualquer outra rotina, com base nelas.

A Limpeza de newsletters e a Limpeza de spam continuam criando uma única tarefa com uma opção para cada e-mail. Uma rotina de Aniversários editada mostra o resultado e, no máximo, um rascunho, não uma tarefa por pessoa. **Voltar ao modelo** em **Editar** restaura as instruções originais.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e mostra o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo**, com o motivo, ou **Não funcionou**, também com o motivo. Se uma execução termina sem resultado, ela conta como uma execução que não funcionou, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam mensagens, respondem, publicam nem alteram nada. Elas abrem páginas encontradas no conteúdo que leram ou em uma busca, endereços de páginas comuns e sites conhecidos, nunca um endereço inventado para carregar o conteúdo lido. Somente um modelo altera e-mails, e somente o que você confirma na tarefa dele.

Quando o trabalho de uma rotina termina com uma publicação ou mensagem, ela executa tudo até essa etapa e mostra o rascunho, como em **Publicaria no X:**. Depois de uma execução real, o rascunho aparece como uma tarefa para você aprovar. Um teste mostra somente o rascunho.

O nome da tarefa indica o assunto e o destino. **Da sua rotina**, logo abaixo, abre a rotina. O botão indica a etapa, como **Preparar publicação**. Ele prepara o conteúdo, mas não publica nada. Você publica pelo resultado. Se a The Machine não puder publicar por você, o botão abre a página em que você pode fazer isso.

A tarefa começa na área da conta pela qual será enviada, como Work para a conta da empresa no X, então nunca pede para você movê-la.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, escolhidas com base no que a rotina faz. A rotina lê por inteiro somente as habilidades relevantes. O resultado lista as habilidades em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar algo.

Suas rotinas aparecem em **Suas rotinas**, abaixo das sugestões, se houver. Um resultado longo é recolhido em uma prévia curta. **Mostrar mais** ou tocar no resultado abre o texto completo.

Cada execução conhece o resultado anterior para poder dizer o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para as etapas de leitura que se repetem, como quais e-mails ou alterações do GitHub verificar. Nas próximas execuções, a rotina começa por essas etapas, usando código simples. A IA só seleciona o que importa e escreve o resultado, usando menos tokens. Uma receita só lê. Se ela deixar de funcionar, a rotina faz a leitura sem a receita e corrige o problema. A receita aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estava desligada ou ocupada, as execuções perdidas não se acumulam. Somente a mais recente é executada, uma vez. Cada data é executada uma única vez, inclusive depois de uma reinicialização.

As rotinas são executadas uma de cada vez e aguardam quando o uso do seu plano de IA está baixo, como acontece com todo trabalho em segundo plano. **Rodar agora** executa a rotina imediatamente, antes das execuções programadas. O resultado aparece no cartão quando estiver pronto. Se uma execução travar ou não puder começar naquele dia, ela aparece como não concluída e a próxima execução tentará de novo.

## Alterar ou parar uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** permite mudar o nome e o que a rotina faz. A programação e os resultados anteriores são mantidos. **Mudar quando** permite definir uma nova frequência com suas próprias palavras, como "todos os dias úteis às 8h". As duas opções têm **Salvar** e **Cancelar**. No computador, Esc ou um clique fora da janela também cancela.

Em **Editar**, **Testar** executa as novas instruções uma vez e mostra o resultado ali. A rotina continua como estava até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. As rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas, e as execuções perdidas durante a pausa não são feitas depois. **Parar** encerra a rotina de vez.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma rotina para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e a instrução vale para todas as execuções, como "nunca use emojis", a tarefa mostra **Mudar também a rotina**, na própria tarefa e no chat, abaixo da resposta. Ela mostra o que será alterado nas instruções da rotina, que só mudam quando você toca em **Mudar**. **Deixar como está** mantém as instruções atuais. Se a correção servir somente para aquele rascunho, essa opção não aparece.

## Avançado: etapas de script

Não é preciso escrever um script. Diga com suas próprias palavras o que a rotina deve fazer e sua Machine cuida do resto.

Para quem tem mais experiência, uma rotina também pode executar comandos próprios na sua Machine. No menu ⋯, selecione **Avançado: etapas de script**. **Editar** mostra os comandos somente quando a rotina já tem algum. **Buscar dados** executa um comando primeiro, na pasta indicada, ou na sua pasta pessoal se o campo estiver vazio, por até o número de segundos definido. O que o comando exibir será enviado à rotina para ela usar. Se não houver instruções, o resultado será o que o comando exibir.

Depois de duas execuções que falharem da mesma forma, sua Machine verifica se uma habilidade está desativada, se falta um comando ou uma pasta, se não é possível acessá-los ou se uma página de busca não está disponível. Se encontrar um desses problemas, ela avisa você uma vez e aguarda. Abra a rotina para corrigir o problema. As execuções automáticas serão retomadas quando a configuração voltar a funcionar. Uma rotina que você pausou permanece pausada.

Indisponibilidades temporárias, limites de uso, tempo limite do navegador e **Nada de novo** não pausam uma rotina. **Testar** não conta para o limite de duas falhas.

**Verificação** recebe o resultado como entrada depois da execução. Se terminar com erro, a execução mostra **Não funcionou** e a mensagem da verificação. Se um comando de Buscar dados falhar, a execução mostra o mesmo aviso.

Um comando deve estar em uma única linha e é executado sem shell: não use pipes nem variáveis. As etapas de script são suas e só são configuradas no seu painel. Uma execução de teste e uma execução de **Testar** também executam Buscar dados e informam isso. Mesmo assim, nada é enviado ou mantido. Uma rotina nunca envia nada, então uma etapa de script deve apenas ler.

## Dos seus jobs do OpenClaw

Se você já criou jobs programados no OpenClaw, sua Machine os lê, mas nunca os altera, e sugere como rotinas os que forem compatíveis, em **Sugerido**. Cada job foi executado uma vez para que você veja um resultado real.

A rotina mantém as correções que você fez no job e exclui o que ele enviou ou publicou. Se um job executava um script ou lia dados coletados por um job de script, a rotina inclui essa etapa como Buscar dados. **Adicionar** transforma o job em rotina. **Não, obrigado** faz com que a rotina não pergunte novamente sobre esse job. Um job que lembrava você de fazer algo aparece em Tarefas como uma sugestão de tarefa recorrente.

Antes de adicionar uma sugestão, **Editar** e **Mudar quando**, no menu ⋯ dela, permitem fazer alterações como em qualquer rotina. **Rodar de novo** executa a rotina agora com as instruções atuais para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela só lê, é executada uma vez por toque e substitui o resultado anterior pelo novo.

Você pode ter até três sugestões aguardando ao mesmo tempo. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só será desativada quando você tocar em **Desativar**. Você pode ativá-la novamente no OpenClaw. **Manter** deixa os dois em execução.

## Com base no que você faz

Sua Machine também percebe trabalhos que você faz com frequência e os sugere como rotinas em **Sugerido**, mesmo sem usar OpenClaw. Ela procura:

- o mesmo pedido, três vezes seguidas ou mais, como "faça um resumo dos chamados de suporte em aberto" toda segunda-feira;
- um e-mail que você envia com frequência, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal do Slack movimentado em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como mensagens da escola ou de um clube para sua parceria. Um resumo semanal evita que você precise encaminhar cada um;
- o mesmo pedido que você responde com frequência, como uma aprovação mensal para a mesma pessoa.

Cada sugestão explica o que a rotina identificou, como "Pedido 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e já foi executada uma vez para que você veja um resultado real. Pense em um resumo da equipe, um briefing antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um panorama dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere algo específico para você e claramente útil, como um resumo de notícias com base somente nas suas próprias newsletters, nunca um resumo genérico. Se nada se encaixar, nenhuma sugestão será criada.

A rotina verifica isso no máximo uma vez por dia e apresenta no máximo uma sugestão nova por semana, sem enviar uma notificação. **Não, obrigado** impede que a mesma sugestão volte a aparecer. Encaminhamentos e respostas permanecem na conta de onde foram enviados, então Work e Personal não se misturam. Tudo permanece na sua Machine. Uma tarefa que você conclui com frequência aparece como uma sugestão de tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é um trabalho que sua Machine faz sozinha e mostra para você. Use uma tarefa recorrente para "pagar o aluguel no dia primeiro" e uma rotina para "toda sexta-feira, me avise quais negociações esfriaram".
