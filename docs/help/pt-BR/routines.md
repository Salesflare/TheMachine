---
title: Rotinas
area: cards
summary: Trabalho que sua Machine faz sozinha, em uma frequência, como um resumo das negociações em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/routines/spam_auto.py, machine/app/mail_cleanup.py, machine/routines/inbox_cleanup.py, machine/app/inbox_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-inbox-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: a0bfbfc12bd48814
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, resuma minhas negociações em aberto" ou "toda manhã nos dias úteis, liste os e-mails que ainda preciso responder". Depois, **Adicionar**.

Se você não indicar um horário, ela será executada às 8h. O horário segue o relógio da sua Machine. A primeira execução dá a ela um nome curto.

**Adicionar** primeiro faz um teste para você ver o resultado antes de manter a rotina. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina na frequência definida, **Mudar** testa outras palavras ou um nome novo, e **Cancelar** descarta a rotina.

## Pedir uma rotina no chat

No chat de uma tarefa, no seu chat com a The Machine ou em [Falar](talk-live.md), é só pedir: "podemos repetir isso toda semana?", "fique de olho nisso", "faça isso toda primeira segunda-feira até 15 de junho". Ela começa na hora, sem teste, e o chat mostra o nome, a frequência e o próximo horário, com **Abrir** e **Mudar**.

Uma rotina pedida em uma tarefa se baseia nela: cada execução lê o resultado daquela tarefa e para quem você já escreveu, para ninguém receber a mesma mensagem duas vezes. A tarefa mostra "Repete toda quarta-feira", mesmo depois de concluída. Toque nela para abrir a rotina.

Quando uma execução tiver mensagens para escrever, até três chegam em uma única tarefa, prontas para você ler e **Enviar**. Nada é enviado automaticamente. Um resultado sem mensagem chega como notificação, e uma execução que não encontra nada novo não avisa.

Pergunte sobre elas do mesmo jeito: "o que você faz por mim toda semana?", "mude para as 9h", "pause", "execute agora", "pare de repetir". Quando uma resposta diz que algo está agendado, está mesmo: antes de você ver a resposta, a The Machine confere se ela corresponde às suas rotinas.

## Quando algo acontece

Uma rotina também pode ser executada quando chega uma mensagem. Comece com "sempre que", depois diga o que acontece, uma vírgula e o que fazer: "sempre que um cliente relatar um bug, procure relatos existentes no GitHub e prepare um follow-up". Adicione uma condição com "só se": "sempre que chegar uma fatura, só se for acima de 1.000, adicione à minha planilha".

O teste é um **Testar com base no histórico**: ele lista quais mensagens dos últimos 14 dias teriam iniciado a rotina, sem executar nada. Em uma caixa de entrada movimentada, ele confere as últimas centenas de mensagens e informa até quando conseguiu voltar. Se suas mensagens começarem mais tarde, como em uma caixa de e-mail conectada recentemente, ele informa a partir de quando. **Testar com base no histórico** no cartão da rotina faz a verificação novamente. No cartão, aparecem **Quando** e o que acontece, em vez de uma frequência.

**Teste na mais recente** executa a rotina de verdade na mensagem mais recente encontrada e mostra o resultado, o que ela leu e o que deixou de fora. Nada é enviado nem salvo. **Experimente no próximo** usa outra mensagem.

Para executar uma habilidade desse jeito, escolha **Executar quando…** nela, em Aprendizado > Habilidades. O cartão mostra o nome da habilidade.

Ela olha e-mails e chats, a menos que suas palavras indiquem um serviço ("no Slack", "por e-mail") ou reuniões ("um convite de reunião"). Indique um endereço ou domínio ("qualquer pessoa em acme.com") para monitorar só essas mensagens. Indique uma empresa, Trabalho ou Pessoal para manter a rotina naquela área.

Ela só verifica mensagens que chegam depois que você adiciona ou retoma a rotina. Nunca é executada com base no histórico importado, no que uma conta recém-conectada traz na primeira sincronização, nas suas próprias mensagens ou em qualquer coisa criada pela The Machine, como um rascunho de rotina.

Cada execução fica na área das mensagens que a iniciaram: ela lê somente as mensagens daquela área e usa apenas o que a The Machine aprendeu nela. Os rascunhos ficam para você em uma tarefa, como em qualquer rotina.

Primeiro, são feitas verificações simples: tipo de mensagem, remetente e área. Só quando suas palavras exigem uma avaliação, como "relata um bug", um modelo pequeno de IA lê as novas mensagens, em lotes e com um limite diário, para manter o custo baixo.

Mensagens de uma conversa iniciam uma única execução, e uma conversa que já iniciou uma execução não inicia outra por 12 horas. Uma mensagem direta do Slack conta como uma conversa; em um canal, cada conversa segue os tópicos. Uma nova resposta de cliente em uma conversa do Intercom conta como uma nova mensagem, e o modelo pequeno lê essa resposta.

Uma execução que ainda está aguardando inclui as novas mensagens da conversa. Quando chegam mensagens de várias conversas ao mesmo tempo, cada uma tem sua própria execução, uma após a outra.

O cartão informa quantas execuções a rotina inicia por dia: até 50, a menos que você escolha outro número. **Mudar quando** inclui Execuções por dia: 20, 50, 100 ou Sem limite. Quando o limite diário é atingido, o cartão mostra Pausada por hoje e conta as mensagens que ficaram de fora. Aumente o limite para retomar a rotina na hora.

Mesmo com Sem limite, continuam valendo o limite diário de mensagens verificadas pelo modelo pequeno, o limite de uso e o limite diário de uso de cada rotina. Quando esse último limite é atingido, a rotina é pausada até o dia seguinte.

**Mudar quando** alterna entre uma frequência e palavras como "sempre que...". **Pausar** impede a rotina de verificar mensagens. Depois de **Retomar**, ela começa pelas próximas mensagens que chegarem.

## Modelos

Em **Modelos**, no fim da página Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez na hora e, depois, toda manhã às 7h30 (Limpeza de spam a cada hora, Achados de usados a cada 3 horas, Ligar os pontos, O que mudou? e Descobertas uma vez por semana, Assinaturas e testes uma vez por mês). O cartão mostra as palavras da rotina, como em qualquer outra, e **Editar** permite mudar essas palavras ou o nome.

Em uma Machine nova, Aniversários, Assinaturas e testes e Descobertas já podem estar ativados. Cada uma é ativada automaticamente quando há algo para ela fazer: um aniversário que ela conhece, cobranças em e-mails antigos ou algo para pesquisar e uma IA que possa pesquisar na web.

O cartão de uma rotina ativada automaticamente diz **A The Machine ativou isso para você**, e a primeira tarefa tem a opção **Desativar**. Uma rotina que você já teve, pausou ou encerrou nunca é ativada novamente por conta própria.

Com GitHub ou Stripe conectados, a lista começa com exemplos de rotinas que são executadas quando algo acontece:

- “Sempre que uma verificação falhar na branch main do GitHub, diga o que deu errado e por quê”
- “Sempre que um pagamento do Stripe falhar, escreva um rascunho de e-mail cordial para o cliente”

**Adicionar** primeiro mostra o resultado do teste com base no histórico. Selecione **Adicionar** ali para manter a rotina. O resultado aparece no cartão e em uma notificação; um rascunho fica para você em uma tarefa. O exemplo desaparece quando uma rotina sua é executada nesse serviço.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), aparece uma linha acima das tarefas com a quantidade recebida e o que a rotina faria, além de **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida do mesmo jeito quando pelo menos 5 e-mails foram movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. **Não, obrigado** significa que ela não será oferecida de novo. Um modelo que você já teve também nunca será oferecido novamente.

**Limpeza de newsletters** cria uma tarefa por área (Trabalho e Pessoal) com as newsletters do último dia. Cada uma tem as opções **Manter** e **Cancelar inscrição**. A opção Cancelar inscrição usa o link de cancelamento com um clique da lista ou o e-mail de cancelamento enviado do seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela a inscrição na página da lista, usando o próprio navegador. Você cuida de qualquer login, verificação captcha ou escolha nessa página: a linha explica o motivo e mostra **Abrir página de cancelamento**.

Quer apenas impedir que uma lista gere tarefas, sem deixar de receber os e-mails? Diga "nenhuma mensagem desta lista precisa gerar uma tarefa" no chat de uma delas.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails recebidos por um endereço de grupo, como um Grupo do Google, aparecem com o nome de quem os escreveu e nunca cancelam sua inscrição no grupo. Se o remetente não tiver uma opção própria para cancelar a inscrição, a linha mostra **Cancelar manualmente**.

**Limpeza de spam** verifica a cada hora se algum e-mail de remetentes desconhecidos passou pelo filtro de spam. O que parecer spam fica em uma tarefa. Escolha **Spam** ou **Não é spam**: o Outlook move o spam para Lixo Eletrônico, e o Gmail marca como spam. Novos e-mails entram na mesma tarefa enquanto ela estiver aberta. Para um remetente que você já marcou como spam, **Spam** já vem selecionado.

A movimentação automática de spam está em fase de testes, então talvez ainda não esteja disponível para você. Quando estiver, mensagens claramente indesejadas serão movidas para a pasta de spam sem perguntar (Lixo Eletrônico no Outlook): propaganda enviada para todo mundo, golpes, phishing, faturas falsas e mensagens de remetentes que você já marcou como spam naquela caixa de e-mail. Nada é excluído. Mensagens de pessoas que você conhece nunca são movidas, nem as que chegam por uma lista ou grupo.

O que talvez valha a pena conferir fica em uma tarefa, com uma breve explicação: algo da sua área, da imprensa, um evento ou uma mensagem escrita por alguém de verdade para você.

As mensagens movidas aparecem no cartão da rotina, em **Movido para spam**, das mais recentes para as mais antigas, por 30 dias: quem enviou, o assunto e o motivo. **Não é spam** devolve a mensagem à caixa de entrada e impede que as mensagens desse remetente sejam movidas novamente. Tirar a mensagem do spam na sua caixa de e-mail tem o mesmo efeito. Depois de marcar **Não é spam**, a rotina volta a perguntar sobre esse tipo de mensagem por uma semana.

A rotina move no máximo 25 e-mails por dia e coloca o restante na tarefa. Não há notificação: o resumo da manhã informa em uma linha quantos e-mails foram movidos.

Uma conta do Gmail conectada com acesso somente para leitura, como em uma Machine hospedada, não pode mover e-mails para spam. Nesse caso, as mensagens ficam na tarefa: **Spam** mostra um link para marcá-las no Gmail, e a The Machine não pergunta novamente sobre esse remetente. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** em vez de **Adicionar**.

Desconhecido significa que você nunca escreveu para o remetente. Um "Re:" só conta como conversa em um tópico no qual você escreveu. E-mails recebidos por um endereço de grupo, como um Grupo do Google, são considerados como enviados por quem os escreveu, nunca pelo grupo.

A rotina não pergunta novamente nem move mensagens de um remetente que você marcou como **Não é spam**. As mensagens que você mesmo moveu para spam também ajudam a identificar outras semelhantes.

**Spam** move apenas aquele e-mail, nunca o restante da conversa. Cada mensagem recebida por um grupo ou lista de e-mails é avaliada do zero.

Nada muda nas tarefas de limpeza até você confirmar ali ou dizer que sim em [Falar](talk-live.md). Toque no remetente para ler o e-mail antes: ele continua não lido e nada muda. Ao abrir uma newsletter, as imagens são carregadas. Na Limpeza de spam, as imagens da web ficam desativadas, então o remetente não consegue saber que você abriu o e-mail.

A rotina não pergunta novamente sobre remetentes que você já decidiu como tratar. Se em um dia não houver newsletters ou spam, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

### Limpeza da caixa de entrada

Está em fase de testes, então talvez você ainda não veja. Ela substitui a Limpeza de newsletters e a Limpeza de spam: uma rotina e uma tarefa para todas as suas caixas de e-mail. A tarefa fica em Pessoal, e cada linha indica **Trabalho** ou **Pessoal**.

O cartão tem quatro opções: **Marcar spam**, **Cancelar inscrição em newsletters**, **Arquivar o que não precisa de atenção** e **Ler, resumir e depois arquivar**. Ao adicionar a rotina, todas ficam ativadas, menos a última. Em uma caixa de e-mail somente para leitura, a opção informa isso: você marca o spam por conta própria, e nada é arquivado.

Todas as linhas entram na limpeza, a menos que você pressione **Manter**. Cada uma explica por que está ali, como “Nunca aberto, 12 neste mês”. Se você costuma abrir uma newsletter, **Manter** já vem selecionado. Toque em uma linha para ler o e-mail. As imagens da web ficam desativadas para spam.

Com **Marcar spam** ativado, mensagens claramente indesejadas podem ser movidas para a pasta de spam automaticamente, como na Limpeza de spam. O cartão lista cada uma por 30 dias e oferece **Não é spam** para restaurá-la. Só o spam que não for identificado com segurança fica na tarefa.

Os outros e-mails ficam aguardando até você pressionar **Limpar**. **Desfazer** restaura tudo por um dia, exceto os cancelamentos de inscrição, que são definitivos. Novos itens encontrados entram na mesma tarefa enquanto ela estiver aberta. Ela mostra até 25 linhas; os demais aparecem depois.

**Arquivar o que não precisa de atenção** sugere newsletters e e-mails automáticos que você deixou sem ler por 3 dias, de remetentes cujas mensagens quase nunca abre. Nunca inclui mensagens de alguém que você conhece ou que tenham uma estrela. Também deixa de fora qualquer mensagem que pareça ser uma fatura, um aviso de segurança, uma reserva ou uma pergunta.

**Ler, resumir e depois arquivar** serve para newsletters que você costuma ler, mas ainda não conseguiu abrir: no máximo 8 por dia, cada uma resumida em duas linhas na tarefa.

Uma conversa com algo pendente fica na caixa de entrada: outra tarefa, uma promessa, uma resposta que ainda precisa ser enviada ou uma mensagem mais recente que você não viu. A rotina verifica isso novamente logo antes de arquivar. Nesse caso, a linha informa que a conversa ficou na caixa de entrada.

Pressionar **Manter** em uma mensagem de spam ou newsletter impede que esse remetente seja sugerido novamente. No caso de arquivamento, isso acontece depois de três vezes.

Se você usava a Limpeza de newsletters ou a Limpeza de spam, elas são transferidas automaticamente, com apenas as opções que já tinham ativadas. As decisões sobre remetentes são mantidas, e uma rotina pausada continua pausada. Se você mudou as palavras de uma rotina, ela permanece como está, com **Mover para lá** no cartão.

Quando você decidir o que fazer com todos os remetentes, a tarefa indica que foi concluída e mostra **Marcar como concluída**.

**Resumo diário** escolhe, uma vez por dia, as poucas partes de newsletters que valem seu tempo e reúne tudo em uma tarefa. Cada item explica em uma linha por que é relevante para você. Toque para ler o e-mail ou use **Abrir no seu e-mail**. Só newsletters: nunca e-mails de pessoas, recibos ou remetentes cuja inscrição você cancelou, e nunca algo que você já leu. Se nada se destacar, nenhuma tarefa é criada.

A rotina aprende o que interessa para você com o que abre, marca com estrela ou arquiva sem ler, e com as opções **Mais assim** e **Menos assim** em cada sugestão. Os temas escolhidos aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um tema com × ou adicione o seu. Os temas tracejados foram aprendidos pela própria rotina. Um novo resumo substitui o que ainda estiver aberto, e nunca envia uma notificação.

A rotina lê apenas o remetente, o assunto e o início de cada newsletter nova e faz uma pergunta curta à sua IA sobre elas, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Depois que você mudar as palavras da rotina, ela funciona como qualquer outra rotina, seguindo essas palavras.

**Aniversários** cria uma tarefa para cada pessoa próxima cujo aniversário é hoje: pessoas com quem você conversa diretamente, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de felicitações, pronta para enviar onde vocês costumam conversar, como na conversa do WhatsApp ou em uma conversa de e-mail, no idioma da pessoa. A mensagem só é enviada quando você a envia. Não é criada uma tarefa para quem você já desejou feliz aniversário naquele dia.

Os aniversários vêm dos seus calendários (eventos de aniversário do Google e o calendário Aniversários, consultados toda manhã mesmo quando não estão sincronizados, e o calendário Aniversários do Outlook), dos seus contatos do Google em uma Machine auto-hospedada e de um campo de data chamado Birthday no perfil de uma pessoa no Graph. Se ainda não houver nenhum aniversário nessas fontes, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar algumas.

**Importar aniversários do Facebook**: quando Aniversários estiver ativado, uma tarefa oferece a opção de consultar a página de aniversários do Facebook. Toque em **Importar** e a The Machine abre a página no próprio navegador, rola até que todos os meses sejam carregados e lê o nome e o aniversário de cada amigo. Ela informa quantos aniversários encontrou e quais pessoas correspondem a alguém no seu Graph pelo nome e sobrenome. Se mais de uma pessoa tiver o mesmo nome, ela será ignorada e listada.

Só **Salvar** importa as informações, na página de cada pessoa: a data de aniversário e a foto de perfil do Facebook, se a pessoa ainda não tiver foto. Uma data de aniversário ou foto definida ali é mantida, e uma foto que a pessoa já tiver nunca é substituída. Nada é publicado no Facebook.

A rotina nunca consulta a página de novo por conta própria: **Importar de novo** na tarefa faz isso. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e faça login ali. Depois que entrar, a rotina consulta a página automaticamente. A The Machine nunca faz login por você.

Amigos que não estão no seu Graph são contados e alguns nomes são mostrados. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de salvar: cada pessoa com nome e aniversário, nunca compartilhados com um Fleet de Trabalho. Pessoas com nomes que já existem no seu Graph ou que você excluiu permanentemente são ignoradas. Os lembretes de aniversário continuam sendo enviados apenas para pessoas com quem você escreve.

**Desfazer** na tarefa remove exatamente essas pessoas, mesmo depois de **Importar de novo**.

**Assinaturas e testes** lê seus recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: o preço de cada uma, a próxima data de cobrança e um aviso quando um teste terminar ou o preço aumentar. A lista inclui apenas as assinaturas que a The Machine identifica com segurança. Se nenhuma for encontrada, não há tarefa. Se a [Papelada](admin.md) estiver ativada, as assinaturas também aparecem na lista dela.

Escolha **Manter** ou **Encerrar** para cada assinatura. A rotina não pergunta novamente sobre uma assinatura mantida, a menos que o preço mude. **Encerrar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento, que só é enviado quando você o envia. Entre uma execução e outra, a rotina verifica as assinaturas diariamente e cria uma tarefa quando um teste ou uma renovação estiver a até 7 dias de ser cobrado.

Para fazer a alteração no site, como mudar para um plano gratuito, peça no chat da tarefa. Seu pedido vale como autorização: a The Machine faz isso no próprio navegador, e qualquer coisa além do que você pediu aguarda sua confirmação (consulte [Fazer](do-it.md)).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, apenas quando houver um motivo real. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você mesmo troca mensagens nos dois sentidos há meses, ou toque em **Outra pessoa** para encontrar qualquer outra pessoa no seu Graph pelo nome ou endereço. Enter adiciona o primeiro resultado; Esc fecha. Contatos de trabalho e colegas não aparecem ali. Remova alguém com ×.

O lembrete só aparece quando faz muito mais tempo do que o normal que vocês não conversam e há algo específico para dizer: novidades que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda pendente ou uma mensagem que você nunca respondeu.

Novidades com uma data futura, como uma mudança no mês que vem, são verificadas novamente logo depois dessa data, junto com as mensagens mais recentes da pessoa. A novidade vira uma tarefa com o motivo e uma mensagem curta escrita no canal em que você costuma conversar com ela, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa é criada.

A rotina envia no máximo dois lembretes por semana e um por pessoa por mês, e não envia nenhum para alguém com quem você conversou recentemente. **Não precisa** em um lembrete faz com que a rotina espere mais antes de enviar outro para aquela pessoa, e esse intervalo aumenta a cada vez.

A rotina nunca envia notificações e fica na área Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca se baseia em trabalho (o que chegou às suas contas de Trabalho ou uma promessa ou informação sobre trabalho) e, quando possível, cria o rascunho em uma conversa fora do trabalho.

**Achados de usados** monitora uma busca em um site de produtos usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca no site com os filtros desejados, copie o endereço dos resultados e cole depois de **Adicionar**. Se quiser, escreva filtros com suas próprias palavras, como “abaixo de 300, em até 30 km, sem ‘para peças’”. Cada busca é uma rotina própria, então adicione outra para a próxima busca.

A cada 3 horas, a rotina abre a busca no navegador da The Machine e procura anúncios que ainda não viu. Primeiro, filtros de preço, distância e palavras a excluir são verificados com código simples.

Cada anúncio novo que passar é aberto, e sua IA avalia o estado do produto com base na foto e na descrição, e o vendedor com base nas avaliações, na classificação e no tempo de existência da conta. Os anúncios interessantes aparecem em uma tarefa, cada um com foto, título, preço e uma avaliação de uma linha. Toque em um deles para abrir o anúncio no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos achados são adicionados no topo, a quantidade aumenta e você recebe outra notificação, porque as boas ofertas acabam rápido. Marque a tarefa como concluída e um novo achado inicia outra. Uma execução sem bons resultados não altera nada.

A rotina é cuidadosa e econômica: uma consulta à busca por execução, no máximo 6 anúncios abertos por execução, com uma pausa entre eles, e no máximo 40 anúncios verificados por dia em todas as suas buscas. Cada verificação faz uma pergunta curta à sua IA e inclui uma foto. Na primeira execução, ela verifica os anúncios mais recentes e marca o restante como visto. Assim, nas próximas execuções, só aparecem as novidades.

Se o site pedir para você entrar, mostrar uma verificação de robô ou impedir a consulta, uma tarefa avisa e mostra **Abrir** para acessar a página no navegador da The Machine. Entre ou resolva a verificação por conta própria. Na próxima execução, a rotina tenta consultar a página de novo. A The Machine nunca faz login nem resolve verificações por você e nunca entra em contato com vendedores, dá lances ou compra.

**Alterar busca** no cartão da rotina permite usar um novo endereço ou filtros. **Mudar quando** permite escolher outra frequência, como “a cada 6 horas”.

**Recompras** lê confirmações de pedidos de lojas online nos seus e-mails e identifica o que você compra repetidamente, como café, ração ou vitaminas. Quando for provável que você precise comprar um produto de novo, ela cria uma tarefa com o produto, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [a página de finalização da compra da loja](shop.md) com o mesmo produto e a mesma quantidade, quando a The Machine consegue confirmar que encontrou o produto certo. Caso contrário, ela abre a página do produto. Confira os dados e pague no site da loja. A The Machine nunca compra nada por você.

São necessários pelo menos três pedidos do mesmo produto, feitos em intervalos regulares, para que uma tarefa seja criada. Por isso, uma compra isolada ou um intervalo fora do comum não gera uma tarefa. Por enquanto, a rotina lê e-mails de lojas que usam Shopify. Sua IA lê apenas novos e-mails de pedido dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações, e comprar o produto novamente fecha a tarefa aberta.

**Ligar os pontos** compara seus tópicos recentes uma vez por semana para encontrar situações de trabalho que só aparecem quando se juntam tópicos separados. Por exemplo, três clientes relatam o mesmo bug e outro tópico tem a solução, ou uma data de família coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana, cada uma citando as mensagens que relaciona e incluindo um rascunho ou plano pronto. Trabalho e Pessoal nunca se misturam. Uma conexão fraca, uma data que já passou ou algo que uma tarefa já abrange não gera uma tarefa, e tópicos que já foram relacionados uma vez não são relacionados novamente. Se não encontrar nada claro naquela semana, ela mostra **Nada de novo**.

A rotina lê cada tópico uma vez e só volta a lê-lo quando chega uma mensagem nova. Assim, uma semana custa apenas algumas perguntas curtas para sua IA. **Rodar agora** faz a verificação na hora. **Testar** em **Editar** mostra o que a rotina criaria, sem criar tarefas.

**O que mudou?** compara mensagens novas com as antigas uma vez por semana, nos seus e-mails e chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e outros), inclusive entre serviços: uma mensagem do WhatsApp pode mudar o sentido de algo que um e-mail disse meses atrás. Trabalho e Pessoal nunca são comparados. A rotina ainda não está disponível para todo mundo: só aparece em Modelos nas Machines em que foi ativada.

Um recurso que você lançou pode ter eliminado a objeção de um comprador, uma recomendação pode atender a uma nova necessidade ou uma decisão que você explicou pode se basear em uma suposição que já não vale.

Uma tarefa explica claramente o que mudou e em relação a quê, como "agora a Acme diz que a exportação está disponível; no e-mail de março, dizia que faltava" ou "sua mensagem de WhatsApp de março", e inclui as duas mensagens e um rascunho ou comparação.

Um novo emprego de alguém também conta quando o LinkedIn informa que a pessoa foi para outra empresa e algo que ela mesma disse antes dá um motivo para entrar em contato agora, como “meu gerente não aprovou o orçamento”. São no máximo um por semana, com uma mensagem curta pronta. Uma mudança de emprego, por si só, não cria uma tarefa, e isso só funciona onde o Catch up do [LinkedIn](linkedin.md#job-changes-and-birthdays) é lido.

Nada é enviado automaticamente. Atualizações de rotina, aniversários, newsletters e notícias sem mudanças não geram tarefas. **Não precisa** descarta aquele tópico anterior, mesmo que chegue outra atualização. A rotina verifica uma amostra e cria no máximo quatro tarefas por semana, então pode não encontrar uma correspondência. **Parar** encerra as verificações.

**Descobertas** pesquisa na web uma vez por semana para encontrar coisas que podem mudar o que você faz: um incentivo ou prazo relacionado ao seu trabalho, uma regra que afeta um projeto ou uma ferramenta melhor para um problema nas suas tarefas. A rotina usa seus projetos, tarefas que ficaram abertas por dias, o que aprendeu sobre você e seus interesses no resumo diário. É comum não encontrar nada. Nesse caso, nenhuma tarefa é criada.

Trabalho e Pessoal são analisados separadamente. Cada descoberta vira uma tarefa discreta naquela área, com uma explicação curta e links para as fontes. A rotina nunca pesquisa a mesma coisa duas vezes na mesma semana nem mostra a mesma página duas vezes. **Não precisa** e um motivo ajudam a orientar as próximas buscas. Se houver duas descobertas sobre o mesmo tema, a rotina para de procurá-lo. **Fazer** em uma descoberta só consulta informações e cria rascunhos. Para se inscrever ou enviar algo, ela aguarda sua autorização.

O que uma busca envia são apenas palavras simples em inglês, palavras dos temas do seu resumo diário e este ano ou o próximo, como “small software firm innovation grant”. Todas as outras palavras são omitidas: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. Alterar as palavras orienta o que a rotina procura, mas ela continua usando o próprio código. Essas palavras nunca alteram o que uma busca pode enviar.

Quando não consegue pesquisar, o cartão informa isso e o que você precisa ativar: uma IA que possa pesquisar na web ou **Buscar contatos de trabalho** em **Configurações**, em Segurança. Essa opção fica desativada com [Cuidadoso](security-levels.md).

As buscas usam a pesquisa na web já configurada na sua Machine: seu login pessoal do ChatGPT ou Claude, ou um provedor de busca configurado no OpenClaw, se você tiver um. Cada execução tem um limite de buscas e de uso de IA e para quando chega a esse limite.

A IA incluída e uma chave de API não conseguem fazer buscas por conta própria. Nesse caso, nada é pesquisado, nenhuma IA é usada e o resultado explica o que ativaria a busca.

Enquanto a rotina de um modelo mantiver as palavras do modelo, ela usa o próprio código, sem o plano de IA (a Limpeza de spam primeiro lista por código os novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra algum; Manter contato só pergunta sobre uma ou duas pessoas selecionadas). Um nome novo não altera isso. Depois que você mudar as palavras da rotina, ela funciona como qualquer outra rotina, seguindo essas palavras.

A Limpeza de newsletters e a Limpeza de spam continuam criando a mesma tarefa, com uma opção para cada e-mail. Uma Limpeza de spam editada não move nada automaticamente. Uma rotina de Aniversários editada mostra o resultado e, no máximo, um rascunho, em vez de criar uma tarefa por pessoa. **Voltar ao modelo** em **Editar** restaura as palavras originais.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como mensagens, reuniões e o Graph, e coloca o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma execução que não funcionou, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, o GitHub e sites como o X no navegador. Elas não enviam mensagens, respondem, publicam nem alteram nada. Abrem páginas encontradas no que leram ou em uma busca, com endereços simples ou de sites conhecidos, nunca com um endereço criado para transportar o que leram. Só um modelo altera e-mails: o que você confirma na tarefa e o spam óbvio quando a movimentação automática está ativada.

Quando uma rotina termina com uma publicação ou mensagem, ela faz tudo até essa etapa e mostra o rascunho, como **Publicaria no X:**. Depois de uma execução real, o rascunho aparece em uma tarefa para você aprovar. Uma execução de teste apenas o mostra.

O nome da tarefa diz do que ela trata e onde será publicada, e **Da sua rotina**, logo abaixo, abre a rotina. O botão dá nome à etapa, como **Preparar publicação**: essa opção prepara o conteúdo, sem publicá-lo. Você publica a partir do resultado. Se a The Machine não puder publicar por você, o botão abre a página em que você pode fazer isso.

A tarefa começa na área da conta pela qual será enviada, como Trabalho para a conta da empresa no X. Assim, ela nunca pede para mudar de área.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, selecionadas com base no que a rotina faz: só as que forem relevantes são lidas por completo. O resultado as lista em **Usado:**. Uma habilidade nunca faz uma rotina enviar ou alterar nada.

Suas rotinas aparecem em **Suas rotinas**, abaixo de todas as sugestões. Um resultado longo é recolhido em uma prévia curta. **Mostrar mais** ou tocar no resultado abre o texto completo.

Cada execução conhece o resultado anterior e, assim, pode dizer o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para as etapas de leitura que se repetem, como quais e-mails ou alterações do GitHub conferir. Nas próximas execuções, essas etapas são feitas primeiro, com código simples, e a IA só escolhe o que importa e escreve sobre isso, usando menos tokens. Uma receita só lê. Se parar de funcionar, a rotina volta a fazer a leitura por conta própria e a corrige. A receita aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estava desligada ou ocupada, as execuções perdidas não se acumulam: apenas a mais recente é executada, uma vez. Cada data tem uma única execução, mesmo depois de reiniciar.

Uma rotina começa a ser executada cerca de um minuto depois do horário definido. Se duas estiverem agendadas para o mesmo horário, elas serão executadas uma após a outra. Todas aguardam quando há pouco uso disponível no seu plano de IA, como qualquer tarefa em segundo plano.

Em um computador pequeno com OpenClaw, uma rotina pode esperar até meia hora para que a verificação das mensagens termine.

**Rodar agora** executa a rotina na hora, antes das próximas execuções agendadas. Quando estiver pronto, o resultado aparece no cartão. Uma execução travada ou que não consiga começar naquele dia aparece como uma falha, e a próxima execução tentará novamente.

Se uma execução for interrompida por uma reinicialização, perda de conexão ou serviço de IA ocupado demais, sua Machine tentará executá-la de novo no mesmo dia: depois de 1, 10, 30 e 120 minutos, e quando houver espaço no limite do seu plano de IA. O cartão informa o horário. Ainda é a única execução daquela data, então você nunca recebe dois resultados. Não quer esperar? Pressione **Rodar agora**.

Se a rotina continuar sem funcionar ou o dia terminar, o cartão informa o motivo. **Rodar agora** (em uma rotina acionada por acontecimentos: **Rodar de novo**) executa a rotina mais uma vez.

## Alterar ou parar

Essas opções ficam no menu ⋯ da rotina. **Editar** permite mudar o nome e o que ela faz. O horário de execução e os resultados anteriores são mantidos. **Mudar quando** aceita uma nova frequência em suas próprias palavras, como "todos os dias úteis às 8h". As duas opções têm **Salvar** e **Cancelar**. No computador, Esc ou um clique fora da janela também cancela.

Em **Editar**, **Testar** executa as novas instruções uma vez e mostra o resultado ali. A rotina continua igual até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. As rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas, e nada do que deixou de ser executado durante a pausa é executado depois. **Parar** encerra a rotina de vez.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e sua observação deve valer para todas as execuções, como "nunca use emoji", a tarefa oferece **Mudar também a rotina**, na própria tarefa e no chat dela, abaixo da resposta. A opção mostra o que mudaria nas instruções da rotina. Ela só muda quando você toca em **Mudar**. **Deixar como está** mantém tudo igual. Uma correção que vale só para aquele rascunho não oferece essa opção.

## Avançado: etapas de script

Não precisa de script: diga com suas próprias palavras o que a rotina deve fazer, e sua Machine cuida do resto.

Para quem precisa de mais controle, uma rotina também pode executar comandos próprios na sua Machine: no menu ⋯, escolha **Avançado: etapas de script**. **Editar** só mostra as etapas quando a rotina já tiver alguma. **Buscar dados** executa primeiro um comando, na pasta indicada (na sua pasta pessoal, se não houver outra) e por no máximo o tempo definido em segundos. O resultado impresso pelo comando fica disponível para a rotina. Se você não escrever nenhuma instrução, o resultado impresso será o resultado da rotina.

Depois de duas execuções que falharem do mesmo jeito, sua Machine verifica se alguma habilidade está desativada, se um comando ou pasta está ausente ou inacessível ou se uma página de busca não existe. Se encontrar um problema, avisa você uma vez e aguarda. Abra a rotina para corrigir. As execuções automáticas são retomadas quando tudo estiver funcionando. Uma rotina que você pausou continua pausada.

Indisponibilidades temporárias, limites de uso, tempo limite do navegador e **Nada de novo** não pausam uma rotina. **Testar** não conta para o limite de duas falhas.

**Verificação** recebe o resultado como entrada depois da execução. Se terminar com um erro, a execução mostra **Não funcionou** com a mensagem da verificação. Um comando de Buscar dados que falhar também mostra o mesmo resultado.

Um comando deve estar em uma única linha e é executado sem um shell: não use pipes nem variáveis. As etapas de script são suas e ficam configuradas apenas no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e avisam você. Mesmo assim, elas não enviam nem guardam nada. Uma rotina nunca envia mensagens, então uma etapa de script deve apenas ler.

## Dos seus jobs do OpenClaw

Se você criou jobs agendados no OpenClaw, sua Machine os lê (sem nunca alterá-los) e oferece como rotinas, em **Sugerido**, os que forem adequados. Cada um foi executado uma vez, então você vê um resultado real.

A rotina mantém suas correções ao job e ignora o que ele enviou ou publicou. Um job que executou um script ou leu informações coletadas por um job de script inclui essas informações como Buscar dados. **Adicionar** transforma o job em uma rotina; **Não, obrigado** impede que o job seja oferecido novamente. Um job que lembrava você de fazer algo aparece em Tarefas como uma sugestão de tarefa recorrente.

Antes de adicionar uma sugestão, **Editar** e **Mudar quando** no menu ⋯ permitem alterá-la como qualquer rotina. **Rodar de novo** executa a rotina com as instruções atuais para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela só lê, é executada uma vez a cada toque e o novo resultado substitui o anterior.

Se o chat de uma tarefa tiver criado um job desse tipo para você, ele também aparece em **Sugerido**, com um link para a tarefa. Nesse caso, **Adicionar** desativa o job antigo na mesma ação, para nada ser executado duas vezes.

No máximo três outras sugestões ficam disponíveis ao mesmo tempo. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só é desativada quando você toca em **Desativar**. Você pode ativá-la novamente no OpenClaw. **Manter** deixa os dois jobs em execução.

## Com base no que você faz

Sua Machine também percebe tarefas que você faz com regularidade e as oferece como rotinas em **Sugerido**, mesmo sem OpenClaw. Ela procura:

- o mesmo pedido três vezes seguidas ou mais, como "resuma os chamados de suporte em aberto" toda segunda-feira;
- um e-mail que você envia com regularidade, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um a um para a mesma pessoa, como mensagens da escola e de clubes para seu parceiro ou parceira: um resumo semanal evita encaminhar cada mensagem;
- o mesmo pedido que você atende regularmente, como uma aprovação mensal para a mesma pessoa.

Cada sugestão informa o que encontrou, como "Pedido feito 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e já foi executada uma vez, para você ver um resultado real. Pense em um resumo da equipe, um briefing antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um panorama dos seus números ou um resumo das newsletters que você recebe.

Ela só sugere o que for específico para você e claramente útil: um resumo de notícias apenas com suas newsletters, nunca um resumo genérico. Se nada for adequado, nenhuma sugestão é criada.

Ela verifica no máximo uma vez por dia e apresenta no máximo uma nova sugestão por semana, sem enviar notificações. **Não, obrigado** impede que aquela sugestão apareça novamente. Encaminhamentos e respostas ficam na conta de onde foram enviados, para que Trabalho e Pessoal não se misturem. Tudo fica na sua Machine. Uma tarefa que você conclui com regularidade aparece como uma sugestão de tarefa recorrente.

## Rotinas e tarefas recorrentes

Depende de quem faz o trabalho a cada vez. Se é você, uma [tarefa recorrente](recurring.md) volta a aparecer. Se é sua Machine, é uma rotina, mesmo que você ainda aprove o que ela escreveu. Se você pedir no chat, ela escolhe a opção certa. Use uma tarefa recorrente para "pagar o aluguel no primeiro dia do mês" e uma rotina para "toda sexta-feira, me diga quais negociações esfriaram".
