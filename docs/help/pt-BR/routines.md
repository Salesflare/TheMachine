---
title: Rotinas
area: cards
summary: Tarefas que sua Machine faz sozinha, em intervalos regulares, como um resumo das oportunidades em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 43aa386c76410362
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, resuma minhas oportunidades em aberto" ou "toda manhã de dia útil, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Se você não definir um horário, ela será executada às 8h, no horário da sua Machine. Na primeira execução, ela recebe um nome curto.

Primeiro, **Adicionar** faz um teste para você ver o resultado antes de manter a rotina. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina no intervalo definido, **Mudar** testa outras palavras ou um novo nome, e **Cancelar** exclui a rotina.

## Pedir uma rotina no chat

No chat de uma tarefa, no seu chat com a The Machine ou em [Talk](talk-live.md), é só pedir: "podemos repetir isso toda semana?", "fique de olho nisso", "faça isso toda primeira segunda-feira até 15 de junho". Ela começa na hora, sem teste, e o chat mostra o nome, o intervalo e a próxima execução, com **Abrir** e **Mudar**.

Uma rotina pedida em uma tarefa é criada com base nela: a cada execução, lê o resultado dessa tarefa e vê para quem você já escreveu, para ninguém receber a mesma mensagem duas vezes. A tarefa mostra "Repete toda quarta-feira", mesmo depois de concluída. Toque nela para abrir a rotina.

Quando uma execução tiver mensagens para escrever, até três delas virão em uma única tarefa, prontas para você revisar e **Enviar**. Nada é enviado automaticamente. Você recebe como notificação um resultado sem mensagem, e uma execução que não encontrar nada de novo não faz barulho.

Pergunte sobre as rotinas do mesmo jeito: "o que você faz por mim toda semana?", "mude para as 9h", "pause", "execute agora", "pare de repetir". Quando uma resposta disser que algo está agendado, está mesmo: antes de você ver a resposta, a The Machine confere se ela corresponde às suas rotinas.

## Quando algo acontece

Uma rotina também pode ser executada quando chega uma mensagem. Comece com "sempre que", diga o que acontece, acrescente uma vírgula e diga o que fazer: "sempre que um cliente relatar um bug, confira se já há relatos no GitHub e prepare um follow-up". Para adicionar uma condição, use "somente se": "sempre que chegar uma fatura, somente se for maior que 1.000, adicione-a à minha planilha".

O teste da rotina é **Testar com base no histórico**: ele lista quais mensagens dos últimos 14 dias teriam iniciado a rotina, sem executar nada. Em uma caixa de entrada movimentada, confere as últimas centenas de mensagens e informa até que data conseguiu verificar. Se suas mensagens começarem depois, como no caso de uma caixa de e-mail conectada recentemente, informa a data da primeira mensagem. **Testar com base no histórico** no cartão da rotina faz o teste de novo. No lugar de um intervalo, o cartão mostra **Quando** e o que acontece.

Depois, **Teste na mais recente** executa a rotina de verdade na mensagem mais recente encontrada e mostra o resultado, o que ela leu e o que deixou de fora. Nada é enviado nem salvo. **Experimente no próximo** usa outra mensagem.

Para executar uma habilidade desse jeito, selecione **Executar quando…** nela em Aprendizado > Habilidades. O cartão da rotina mostra o nome da habilidade.

A rotina verifica e-mails e chats, a menos que você especifique um serviço ("no Slack", "por e-mail") ou reuniões ("um convite para reunião"). Especifique um endereço ou domínio ("qualquer pessoa em acme.com") para monitorar somente essas mensagens. Especifique uma empresa, Trabalho ou Pessoal para restringir a rotina a essa área.

A rotina só verifica mensagens que chegam depois que você a adiciona ou retoma. Nunca é executada com base no histórico importado, no que uma conta recém-conectada traz na primeira sincronização, nas suas próprias mensagens ou em qualquer coisa criada pela The Machine, como um rascunho de rotina.

Cada execução permanece na área das mensagens que a iniciaram: lê apenas as mensagens dessa área e usa somente o que a The Machine aprendeu nela. Os rascunhos ficam em uma tarefa, como em qualquer rotina.

As verificações simples vêm primeiro: o tipo de mensagem, quem enviou e a área. Só quando as suas instruções exigem uma avaliação, como "relata um bug", um modelo pequeno de IA lê as novas mensagens, em lotes e com um limite diário, para manter o custo baixo.

As mensagens de uma conversa iniciam uma única execução, e uma conversa que já iniciou uma execução não inicia outra por 12 horas. Uma mensagem direta do Slack conta como uma conversa; um canal é dividido pelas threads. A nova resposta de um cliente em uma conversa do Intercom conta como uma mensagem nova, e o modelo pequeno lê essa resposta.

Se uma execução ainda estiver aguardando, ela inclui as novas mensagens da conversa. Quando chegam mensagens de várias conversas ao mesmo tempo, cada uma tem sua própria execução, uma depois da outra.

O cartão informa quantas execuções a rotina inicia por dia: até 50, a menos que você escolha outro número. Em **Mudar quando**, você pode definir Execuções por dia: 20, 50, 100 ou Sem limite. Quando todas as execuções do dia forem usadas, o cartão mostra Pausada por hoje e conta quantas mensagens ficaram de fora. Aumente o limite para retomar a rotina na hora.

Mesmo com Sem limite, ainda valem o limite diário de mensagens verificadas pelo modelo pequeno, seu orçamento de uso e o orçamento diário de uso de cada rotina. Quando o orçamento de uma rotina acaba, ela fica pausada até amanhã.

**Mudar quando** alterna entre um intervalo regular e instruções do tipo "sempre que...". **Pausar** impede que a rotina verifique mensagens. Depois de **Retomar**, ela volta a funcionar com as próximas mensagens recebidas.

## Modelos

Em **Modelos**, no fim de Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez na hora e, depois, todas as manhãs às 7h30. Limpeza de spam é executada a cada hora, Achados de usados a cada 3 horas, Ligar os pontos, O que mudou? e Descobertas uma vez por semana, e Assinaturas e testes uma vez por mês. O cartão mostra as instruções, como o de qualquer rotina, e **Editar** permite mudá-las ou alterar o nome.

Com o GitHub ou Stripe conectado, a lista começa com um exemplo de rotina executada quando algo acontece:

- “Sempre que uma verificação falhar na branch main do GitHub, conte o que deu errado e por quê”
- “Sempre que um pagamento do Stripe falhar, escreva um rascunho de e-mail simpático para o cliente”

**Adicionar** primeiro mostra o teste com base no histórico. Toque em **Adicionar** ali para manter a rotina. O resultado aparece no cartão e em uma notificação; um rascunho fica em uma tarefa. O exemplo desaparece quando uma das suas rotinas é executada nesse serviço.

Quando chegam muitas newsletters e Limpeza de newsletters está desativada, uma linha acima das tarefas informa quantas chegaram e o que a rotina faria, com **Ativar** e **Não, obrigado**. Isso acontece quando chegam 25 ou mais newsletters por semana, de pelo menos 5 remetentes.

Limpeza de spam é oferecida do mesmo jeito quando 5 ou mais e-mails foram movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina como **Adicionar** faz aqui. **Não, obrigado** significa que ela não será oferecida de novo. Um modelo que você já recusou também não será oferecido novamente.

**Limpeza de newsletters** cria uma tarefa por área, trabalho e pessoal, com as newsletters do dia anterior. Cada uma tem a opção **Manter** ou **Cancelar inscrição**. Para cancelar a inscrição, a rotina usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento pelo seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela a inscrição na página da lista, usando o navegador dela. O login, o captcha e as opções da página ficam por sua conta. A linha informa o motivo e mostra **Abrir página de cancelamento**.

Se você só não quiser tarefas de uma lista, mas quiser continuar recebendo os e-mails dela, diga "Esta lista não precisa gerar tarefas" no chat de uma das mensagens.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails recebidos por um endereço de grupo, como um Google Group, aparecem em nome de quem os escreveu e nunca cancelam sua inscrição no grupo. Se o remetente não tiver uma opção própria de cancelamento, a linha mostra **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Cada um tem as opções **Spam** ou **Não é spam**. O Outlook move o spam para a pasta Lixo eletrônico e o Gmail marca a mensagem como spam. A rotina verifica a cada hora, então o spam geralmente aparece antes de você chegar à caixa de entrada. Novas mensagens de spam entram na mesma tarefa enquanto ela estiver aberta.

Uma conta do Gmail conectada em modo somente leitura, como em uma Machine hospedada, não pode mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcar a mensagem no Gmail, e a The Machine memoriza o remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Um remetente é desconhecido se você nunca escreveu para ele. Uma mensagem com "Re:" só conta como conversa se estiver em uma thread em que você escreveu. E-mails recebidos por um endereço de grupo, como um Google Group, contam em nome de quem os escreveu, nunca do grupo.

Você não será consultado novamente sobre um remetente que marcou como **Não é spam** nessa caixa de entrada. Se uma mensagem de um remetente que você marcou como spam, na tarefa ou na caixa de entrada, chegar novamente, ela aparece na próxima tarefa como **Já marcado como spam**, com **Spam** selecionado. Um toque confirma a opção.

**Spam** move somente aquele e-mail, nunca o restante da conversa. E-mails recebidos por um grupo ou lista de e-mails são avaliados novamente a cada vez. O que você mesmo moveu para spam também ajuda a rotina a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou dizer sim em [Talk](talk-live.md). Toque no remetente para ler o e-mail primeiro: ele continua não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da internet não carregam, então o remetente não consegue saber que você abriu a mensagem.

Você não será consultado novamente sobre remetentes que já avaliou. Se passar um dia sem newsletters ou spam, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Depois que você decidir sobre todos os remetentes, a tarefa informa que foi concluída e mostra **Marcar como concluída**.

**Resumo diário** seleciona, uma vez por dia, as poucas matérias de newsletters que valem seu tempo e reúne tudo em uma tarefa. Cada uma explica em uma linha por que é relevante para você. Toque nela para ler o e-mail ou use **Abrir no seu e-mail**. A seleção inclui somente newsletters, nunca e-mails de pessoas, recibos ou remetentes cujas inscrições você cancelou, nem conteúdo que já leu. Se nada se destacar, nenhuma tarefa será criada.

A rotina aprende o que interessa para você com base no que abre, marca com estrela ou arquiva sem ler, além das opções **Mais assim** e **Menos assim** em cada seleção. Os temas usados para escolher as matérias aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um tema com × ou adicione o seu. Os temas com linhas tracejadas foram aprendidos pela rotina. Um novo resumo substitui o que estiver aberto, e a rotina nunca envia notificações.

A rotina lê somente o remetente, o assunto e o começo de cada newsletter nova. Depois, faz uma pergunta curta sobre elas à sua IA, com um limite diário, para manter o custo baixo. **Mudar quando** define o horário. Quando você altera as instruções, a rotina passa a funcionar com elas, como qualquer outra rotina.

**Aniversários** cria uma tarefa para cada pessoa próxima cujo aniversário é hoje: pessoas com quem você mesmo conversa, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma saudação curta, escrita no lugar em que você costuma conversar com a pessoa, como o chat do WhatsApp ou a thread de e-mail, no idioma dela. A mensagem só é enviada quando você a envia. Se ninguém fizer aniversário naquele dia, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários, incluindo os eventos de aniversário e o calendário Aniversários do Google, que são lidos todas as manhãs mesmo que não estejam sincronizados, e o calendário Aniversários do Outlook; dos seus contatos do Google em uma Machine auto-hospedada; e de um campo de data chamado Birthday em uma pessoa no Graph. Se nenhum deles tiver um aniversário, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar uma.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferece a opção de ler a página de aniversários do Facebook. Toque em **Importar** e a The Machine abre a página no navegador dela, rola até carregar todos os meses e lê o nome e o aniversário de cada amigo. Ela mostra quantos aniversários encontrou e quem correspondeu a pessoas no seu Graph pelo nome e sobrenome. Nomes que pertencem a mais de uma pessoa são ignorados e listados.

Só **Salvar** adiciona os dados à página de cada pessoa: o aniversário e a foto do perfil do Facebook, se ela ainda não tiver uma foto. Um aniversário ou uma foto que você definir ali permanece, e uma foto que a pessoa já tiver nunca é substituída. Nada é escrito no Facebook.

A rotina nunca lê a página novamente por conta própria. Para isso, toque em **Importar de novo** na tarefa. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e entre por lá. Depois que você entrar, a rotina lê a página automaticamente. A The Machine nunca entra na sua conta por você.

Os amigos que não estão no seu Graph são contados e alguns nomes são mostrados. **Adicionar … como contatos pessoais** adiciona todos de uma vez, também depois de salvar: cada contato fica com nome e aniversário, sem ser compartilhado com um Fleet de Trabalho. Um nome que já pertença a alguém no seu Graph, ou a alguém que você excluiu permanentemente, é ignorado. Os lembretes de aniversário continuam aparecendo somente para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: o custo de cada uma, a próxima cobrança e um aviso quando um teste termina ou o preço aumenta. A lista inclui somente assinaturas que a rotina identifica com segurança. Se não encontrar nenhuma, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Uma assinatura mantida não será consultada de novo, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento, que só é enviado quando você o envia. Entre as execuções, a rotina verifica tudo diariamente e cria uma tarefa quando uma cobrança de renovação ou o fim de um teste estiver a até 7 dias.

Para concluir a ação no site, como mudar para um plano gratuito, peça isso no chat da tarefa. O pedido vale como sua autorização: a The Machine realiza a ação no navegador dela, mas qualquer coisa além do que você pediu aguarda sua confirmação. Consulte [Fazer](do-it.md).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, somente quando houver um motivo real. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você conversa diretamente, nos dois sentidos, ao longo de meses. Ou toque em **Outra pessoa** para procurar pelo nome ou endereço qualquer pessoa no seu Graph. Pressione Enter para adicionar o primeiro resultado e Esc para fechar. Contatos de trabalho e colegas não aparecem. Remova alguém com ×.

O lembrete só aparece quando você não conversa com a pessoa há bem mais tempo do que o normal e há algo específico para dizer: novidades que ela compartilhou, inclusive no resumo da página dela, uma promessa ainda pendente ou uma mensagem que você nunca respondeu.

Uma novidade com uma data futura, como uma mudança no mês que vem, é verificada novamente logo depois dessa data, junto com as mensagens mais recentes da pessoa. Ela aparece em uma tarefa com o motivo e uma mensagem curta, escrita no lugar em que vocês costumam conversar, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana, um por pessoa por mês, e nenhum para alguém com quem você conversou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais tempo para falar daquela pessoa, e cada vez que você usar a opção, a espera aumenta.

A rotina nunca envia notificações e permanece na área Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca usa informações de trabalho, como o que chegou às suas contas de trabalho ou uma promessa ou fato sobre o trabalho, e cria o rascunho em uma conversa fora do trabalho, se houver uma.

**Achados de usados** monitora uma busca em um site de produtos usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca no site com os filtros que quiser, copie o endereço dos resultados e cole-o depois de tocar em **Adicionar**. Se quiser, acrescente filtros com suas próprias palavras, como “menos de 300, em até 30 km, sem ‘para peças’”. Cada busca tem sua própria rotina, então adicione outra para fazer uma nova busca.

A cada 3 horas, a The Machine abre a busca no próprio navegador e procura anúncios que ainda não viu. Primeiro, filtros de preço, distância e palavras excluídas são verificados com código simples.

Cada novo anúncio que passar pela filtragem é aberto. Sua IA avalia o estado do produto com base na foto e na descrição, e o vendedor com base nas avaliações, na nota e no tempo de uso da conta. Os anúncios interessantes são reunidos em uma tarefa, cada um com foto, título, preço e uma avaliação curta. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos achados são adicionados no topo, o número aumenta e você recebe outra notificação, porque boas ofertas acabam rápido. Quando você marca a tarefa como concluída, o próximo achado inicia uma nova. Se uma execução não encontrar nada interessante, nada muda.

A rotina é cuidadosa e mantém os custos baixos: faz uma leitura da busca por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação é uma pergunta curta à sua IA, com uma foto. Na primeira execução, ela verifica os anúncios mais recentes e marca os demais como vistos. Assim, as execuções seguintes trazem somente novidades.

Se o site pedir para você entrar na conta, mostrar uma verificação de robô ou impedir a leitura, uma tarefa informa isso e mostra **Abrir** para você conferir no navegador da The Machine. Entre na conta ou passe pela verificação por conta própria. Na próxima execução, a rotina tentará ler a página de novo. A The Machine nunca entra na sua conta nem resolve verificações por você, e nunca entra em contato com vendedores, faz ofertas ou compra produtos.

**Alterar busca** no cartão da rotina permite inserir outro endereço ou filtros. **Mudar quando** permite escolher outro intervalo, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas on-line no seu e-mail e identifica o que você compra repetidamente, como café, ração para animais ou vitaminas. Quando estiver perto da hora de comprar um produto de novo, cria uma tarefa com o produto, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [o checkout da loja](shop.md) com o mesmo produto e a mesma quantidade, quando a The Machine consegue confirmar que encontrou o produto certo. Caso contrário, abre a página do produto. Confira o pedido e pague na página da loja. A The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo produto, em intervalos regulares. Por isso, uma compra isolada ou um intervalo fora do normal não gera tarefa. Por enquanto, ela lê pedidos de lojas que usam Shopify. Sua IA lê somente e-mails novos de pedidos dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações, e comprar o produto novamente fecha a tarefa aberta.

**Ligar os pontos** compara lado a lado suas conversas recentes uma vez por semana, procurando trabalho que só aparece quando diferentes conversas são analisadas em conjunto. Por exemplo, três clientes relatam o mesmo bug e outra conversa contém a solução, ou uma data de família coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana. Cada uma cita as mensagens relacionadas e inclui um rascunho ou plano pronto. Trabalho e Pessoal nunca são misturados. Se a relação entre as mensagens for fraca, a data já tiver passado ou o assunto já estiver coberto por uma tarefa, nenhuma tarefa será criada. Conversas relacionadas anteriormente não serão relacionadas de novo. Se não houver nada claro na semana, a rotina mostra **Nada de novo**.

A rotina lê cada conversa uma vez e só a lê novamente quando chega uma mensagem nova. Assim, uma semana custa apenas algumas perguntas curtas à sua IA. **Rodar agora** faz uma verificação na hora. **Testar** em **Editar** mostra o que a rotina criaria, sem criar tarefas.

**O que mudou?** compara semanalmente as mensagens novas com as antigas, nos seus e-mails e chats, incluindo Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e outros. Também compara mensagens entre serviços: uma mensagem do WhatsApp pode mudar o sentido de um e-mail enviado meses atrás. Trabalho e Pessoal nunca são comparados. A rotina ainda não está disponível para todos: só aparece em Modelos nas Machines em que foi ativada.

Um recurso que você lançou pode remover uma objeção de um comprador, uma recomendação pode atender a uma nova necessidade ou uma decisão que você explicou pode se basear em uma suposição que já não vale.

Uma tarefa explica com clareza o que mudou e em relação a quê, como "A Acme agora diz que a exportação está disponível; no e-mail de março, disse que estava faltando" ou "sua mensagem de WhatsApp de março", e mostra as duas mensagens e um rascunho ou uma comparação.

Nada é enviado automaticamente. Conversas de acompanhamento, aniversários de datas importantes, newsletters e notícias sem mudanças não geram tarefas. **Não precisa** descarta a conversa anterior, mesmo que chegue outra atualização. A rotina analisa uma amostra e cria no máximo quatro tarefas por semana, então pode deixar passar alguma correspondência. **Parar** encerra as verificações.

**Descobertas** pesquisa na web uma vez por semana o que pode mudar a forma como você trabalha: uma bolsa ou um prazo relacionado ao seu trabalho, uma regra que afeta um projeto ou uma ferramenta melhor para resolver um problema das suas tarefas. A pesquisa usa seus projetos, as tarefas que permanecem abertas por dias, o que aprendeu sobre você e seus interesses no resumo. É comum não encontrar nada. Nesse caso, nenhuma tarefa será criada.

Trabalho e Pessoal são analisados separadamente. Cada descoberta aparece como uma tarefa discreta na área correspondente, com uma explicação curta e links para as fontes. A rotina nunca pesquisa o mesmo assunto duas vezes na mesma semana nem mostra a mesma página duas vezes. **Não precisa**, com um motivo, ajuda a orientar as próximas pesquisas, e duas descobertas sobre o mesmo assunto fazem a rotina parar de procurá-lo. **Fazer** em uma descoberta serve somente para ler e criar rascunhos. Para se inscrever ou enviar algo, a rotina espera sua autorização.

O que uma pesquisa envia são somente palavras simples em inglês, palavras dos temas do seu resumo e o ano atual ou o próximo, como “small software firm innovation grant”. Todas as outras palavras ficam de fora: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. As palavras que você mudar ajudam a orientar a pesquisa, mas a rotina continua usando o próprio código, e essas palavras nunca alteram o que uma pesquisa pode enviar.

As pesquisas usam a busca na web que sua Machine já tem. Cada execução tem um limite de pesquisas e de uso de IA e para quando o atinge.

Enquanto a rotina de um modelo mantiver as instruções originais, ela usa o próprio código, sem usar seu plano de IA. Limpeza de spam, por exemplo, primeiro lista por código os novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra algum. Manter contato só pergunta sobre uma ou duas pessoas escolhidas. Quando você altera as instruções, a rotina passa a funcionar com elas, como qualquer outra rotina.

Limpeza de newsletters e Limpeza de spam continuam criando a mesma tarefa, com uma opção para cada e-mail. Uma rotina Aniversários editada mostra o resultado e no máximo um rascunho, em vez de criar uma tarefa por pessoa. **Voltar ao modelo** em **Editar** restaura as instruções originais.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e mostra o resultado na página Rotinas. Cada resultado indica **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma falha, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como o X no navegador. Elas não enviam, respondem, publicam nem alteram nada. Abrem páginas encontradas no que leram ou em uma pesquisa, endereços de páginas simples e sites conhecidos, nunca um endereço criado para transportar o que leram. Só um modelo altera e-mails, e somente o que você confirmar na tarefa correspondente.

Quando o trabalho de uma rotina termina em uma publicação ou mensagem, ela faz tudo até essa etapa e mostra o rascunho, como **Publicaria no X:**. Depois de uma execução real, o rascunho aparece em uma tarefa para você aprovar. Um teste só o mostra.

O nome da rotina informa o assunto e onde ela será usada. Toque em **Da sua rotina**, abaixo do nome, para abrir a rotina. O botão identifica a etapa, como **Preparar publicação**: ele deixa tudo pronto, mas não publica nada. Você publica a partir do resultado. Se a The Machine não puder publicar por você, o botão abre a página em que você pode fazer isso.

A tarefa começa na área da conta usada para enviar a mensagem, como Trabalho para a conta do X da sua empresa. Assim, nunca é necessário pedir para mudar a tarefa de área.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, escolhidas de acordo com o que a rotina faz. Só as habilidades relevantes são lidas por completo. O resultado lista as habilidades em **Usado:**. Uma habilidade nunca faz uma rotina enviar ou alterar algo.

Suas rotinas aparecem em **Suas rotinas**, abaixo das sugestões, se houver. Resultados longos são recolhidos em uma prévia curta. Toque em **Mostrar mais** ou no resultado para abri-lo.

Cada execução conhece o resultado anterior e pode informar o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para as partes da leitura que se repetem, como quais e-mails ou mudanças no GitHub verificar. Nas próximas execuções, ela verifica esses itens primeiro, usando código simples. A IA só seleciona o que importa e escreve o resultado, com menos tokens. A receita só lê. Se parar de funcionar, a rotina volta a fazer a leitura por conta própria e corrige a receita. Ela aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, uma execução perdida não fica acumulada: somente a mais recente é executada, uma vez. Cada data tem uma única execução, mesmo depois de uma reinicialização.

Uma rotina começa a ser executada cerca de um minuto depois do horário marcado. Se duas estiverem marcadas para o mesmo horário, elas serão executadas uma depois da outra. Todas aguardam quando o uso do seu plano de IA estiver baixo, como qualquer trabalho em segundo plano.

Em um computador pequeno com OpenClaw, uma rotina pode aguardar até meia hora para que termine a verificação das suas mensagens.

**Rodar agora** executa a rotina na hora, antes das execuções programadas. Quando o resultado estiver pronto, ele aparecerá no cartão. Se uma execução travar ou não puder começar naquele dia, ela aparecerá como falha e será tentada novamente na próxima execução.

Se uma execução for interrompida por uma reinicialização, perda de conexão ou sobrecarga de um serviço de IA, sua Machine tentará executá-la de novo no mesmo dia: depois de 1, 10, 30 e 120 minutos e, quando houver espaço, assim que o limite do seu plano de IA permitir. O cartão informa o horário. Ainda será a única execução daquela data, então você nunca receberá dois resultados. Não quer esperar? Toque em **Rodar agora**.

Se a execução continuar falhando ou o dia terminar, o cartão informa o motivo. **Rodar agora** executa a rotina mais uma vez. Para uma rotina executada quando algo acontece, use **Rodar de novo**.

## Alterar ou parar uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** altera o nome e o que ela faz, mas mantém o horário de execução e os resultados anteriores. **Mudar quando** define outro intervalo com suas próprias palavras, como "todos os dias úteis às 8h". As duas opções incluem **Salvar** e **Cancelar**. No computador, você também pode cancelar com Esc ou clicando fora.

Em **Editar**, **Testar** executa uma vez as novas instruções e mostra o resultado ali. A rotina permanece como estava até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas, e as execuções perdidas durante a pausa não são feitas depois. **Parar** encerra a rotina permanentemente.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e a observação vale para todas as execuções, como "nunca use emojis", a tarefa oferece **Mudar também a rotina**, na própria tarefa e no chat, abaixo da resposta. Ela mostra o que será alterado nas instruções da rotina. A rotina só muda quando você toca em **Mudar**. **Deixar como está** mantém tudo igual. Uma correção que vale apenas para aquele rascunho não oferece essa opção.

## Avançado: etapas de script

Não precisa criar um script. Diga com suas próprias palavras o que a rotina deve fazer, e sua Machine cuida do resto.

Para quem tem mais experiência, uma rotina também pode executar seus próprios comandos na sua Machine. Escolha **Avançado: etapas de script** no menu ⋯. **Editar** só aparece quando a rotina já tem etapas. **Buscar dados** executa um comando primeiro, na pasta dele, ou na sua pasta pessoal se nenhuma for indicada, por no máximo o tempo definido em segundos. O que o comando imprimir é enviado para a execução usar. Se você não incluir instruções, o que ele imprimir será o resultado.

Depois de duas execuções falharem do mesmo jeito, sua Machine verifica se uma habilidade está desativada, se um comando ou uma pasta está ausente ou inacessível, ou se uma página de busca não existe mais. Se encontrar um desses problemas, avisa você uma vez e aguarda. Abra a rotina para corrigir o problema. As execuções automáticas voltam quando tudo estiver funcionando de novo. Uma rotina pausada continua pausada.

Indisponibilidade temporária, limites de uso, tempo limite do navegador e **Nada de novo** não pausam uma rotina. **Testar** não conta entre as duas falhas.

**Verificação** recebe o resultado como entrada depois da execução. Se terminar com erro, a execução mostra **Não funcionou** e o que a verificação informou. Se um comando de Buscar dados falhar, a execução mostra o mesmo resultado.

Um comando deve estar em uma única linha e é executado sem um shell: não use pipes nem variáveis. As etapas de script são definidas por você somente no seu painel. Um teste ou **Testar** também executa Buscar dados e informa isso, mas não envia nem salva nada. Uma rotina nunca envia nada, então uma etapa de script deve apenas ler.

## Das tarefas do OpenClaw

Se você já criou tarefas agendadas no OpenClaw, sua Machine as lê, sem alterá-las, e oferece as que se encaixam como rotinas em **Sugerido**. Cada uma foi executada uma vez, então você pode ver um resultado real.

A rotina mantém as correções que você fez na tarefa e ignora o que ela enviou ou publicou. Uma tarefa que executou um script ou leu o que um script coletou traz esse script como etapa de Buscar dados. **Adicionar** transforma a tarefa em uma rotina. **Não, obrigado** impede que a tarefa seja oferecida novamente. Se uma tarefa lembrava você de fazer algo, ela aparece em To-dos como uma oferta de tarefa recorrente.

Antes de adicionar uma sugestão, use **Editar** e **Mudar quando** no menu ⋯ para alterá-la, como qualquer rotina. **Rodar de novo** executa a rotina na hora com as instruções atuais para mostrar resultados mais recentes, por exemplo, depois de um fim de semana sem atividade. Ela só lê, é executada uma vez por toque e substitui o resultado anterior pelo novo.

Se o chat de uma tarefa criou uma tarefa agendada como essa para você, ela também aparece em **Sugerido**, com um link para a tarefa. Ao tocar em **Adicionar**, a tarefa antiga é desativada na mesma ação, para que nada seja executado duas vezes.

Você pode ter até três outras sugestões aguardando ao mesmo tempo. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só é desativada quando você toca em **Desativar**. Você pode ativá-la novamente no OpenClaw. **Manter** deixa as duas em execução.

## Com base no que você faz

Sua Machine também percebe tarefas que você faz com frequência e as oferece como rotinas em **Sugerido**, mesmo sem OpenClaw. Ela procura:

- o mesmo pedido feito três vezes seguidas ou mais, como "resuma os tickets de suporte em aberto" toda segunda-feira;
- um e-mail enviado com frequência, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como mensagens da escola e do clube para seu companheiro ou sua companheira. Um resumo semanal poupa você de encaminhá-los;
- o mesmo pedido respondido com frequência, como uma aprovação mensal para a mesma pessoa.

Cada sugestão explica o que encontrou, como "Pedido feito 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e foi executada uma vez para você ver um resultado real. Pense em um resumo da equipe, um briefing antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um acompanhamento dos seus números ou um resumo das newsletters que recebe.

A rotina só sugere tarefas específicas para você e claramente úteis. Um resumo de notícias, por exemplo, incluirá somente suas próprias newsletters, nunca um resumo genérico. Se nada se encaixar, nenhuma sugestão será criada.

A rotina faz no máximo uma verificação por dia e apresenta no máximo uma nova sugestão por semana, sem enviar notificação. **Não, obrigado** impede que a mesma sugestão apareça novamente. Os encaminhamentos e as respostas ficam na conta de onde foram enviados, então Trabalho e Pessoal não se misturam. Tudo permanece na sua Machine. Uma tarefa que você conclui com frequência aparece como uma oferta de tarefa recorrente.

## Rotinas e tarefas recorrentes

A escolha depende de quem faz o trabalho a cada vez. Se for você, uma [tarefa recorrente](recurring.md) traz a tarefa de volta. Se for sua Machine, use uma rotina, mesmo que você ainda precise aprovar o rascunho. Quando você pedir algo no chat, a The Machine escolhe a opção certa. Use uma tarefa recorrente para "pagar o aluguel no dia primeiro" e uma rotina para "toda sexta-feira, diga quais oportunidades ficaram paradas".
