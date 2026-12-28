---
title: Rotinas
area: cards
summary: Tarefas que sua Machine faz sozinha, em uma frequência definida, como um resumo das oportunidades em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: e1300bc2603b37e8
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, faça um resumo das minhas oportunidades em aberto" ou "toda manhã de dia útil, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Se você não definir um horário, ela será executada às 8h. O horário segue o relógio da sua Machine. Na primeira execução, ela recebe um nome curto.

Ao tocar em **Adicionar**, primeiro é feita uma execução de teste para você ver o resultado antes de manter a rotina. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina na frequência definida, **Mudar** permite testar outras palavras ou um novo nome, e **Cancelar** descarta a rotina.

## Pedir uma rotina no chat

No chat de uma tarefa, no chat com a The Machine ou em [Conversa](talk-live.md), é só pedir: "podemos repetir isso toda semana?", "fique de olho nisso", "faça isso toda primeira segunda-feira até 15 de junho". Ela é ativada na hora, sem execução de teste, e o chat mostra o nome, a frequência e o próximo horário, com **Abrir** e **Mudar**.

Uma rotina pedida em uma tarefa se baseia nela: a cada execução, ela lê o resultado dessa tarefa e vê para quem você já escreveu, para ninguém receber a mesma mensagem duas vezes. A tarefa mostra "Repete toda quarta-feira", mesmo depois de concluída. Toque nela para abrir a rotina.

Quando uma execução tem mensagens para escrever, até três delas aparecem em uma só tarefa, prontas para você revisar e **Enviar**. Nada é enviado automaticamente. Se o resultado não tiver uma mensagem, você recebe uma notificação. Se a execução não encontrar nada novo, ela não avisa.

Pergunte sobre as rotinas do mesmo jeito: "o que você faz por mim toda semana?", "mude para as 9h", "pause", "execute agora", "pare de repetir". Quando uma resposta disser que algo foi agendado, foi mesmo: antes de você ver a resposta, a The Machine confere se ela corresponde às suas rotinas.

## Quando algo acontece

Uma rotina também pode ser executada quando chega uma mensagem. Comece com "sempre que", depois diga o que acontece, uma vírgula e o que fazer: "sempre que um cliente relatar um bug, confira no GitHub se já existem relatos e prepare um follow-up". Você pode adicionar uma condição com "só se": "sempre que chegar uma fatura, só se ela passar de 1.000, adicione à minha planilha".

A execução de teste é uma **Testar com base no histórico**: ela lista quais mensagens dos últimos 14 dias teriam iniciado a rotina, sem executar nada. Em uma caixa de entrada movimentada, ela verifica as centenas de mensagens mais recentes e informa até que data conseguiu chegar. Se suas mensagens começarem depois, como em uma caixa de e-mail conectada recentemente, ela informa a partir de quando há mensagens. Toque em **Testar com base no histórico** no cartão para fazer o teste de novo. O cartão mostra **Quando** e o que acontece, no lugar de uma frequência.

Depois, **Teste na mais recente** executa a rotina de verdade na mensagem mais recente encontrada e mostra o resultado, incluindo o que foi lido e o que ficou de fora. Nada é enviado nem salvo. **Experimente no próximo** testa outra mensagem.

Para executar uma habilidade desse jeito, selecione **Executar quando…** nela em Aprendizado > Habilidades. O cartão mostra o nome da habilidade.

A rotina verifica e-mails e chats, a menos que você indique um serviço ("no Slack", "por e-mail") ou reuniões ("um convite para reunião"). Indique um endereço ou domínio ("qualquer pessoa de acme.com") para monitorar somente esses remetentes. Indique uma empresa, Trabalho ou Pessoal para limitar a rotina a essa área.

A rotina só verifica mensagens que chegam depois que você a adiciona ou retoma. Ela nunca é executada com base no histórico importado, no conteúdo recebido quando uma conta recém-conectada é sincronizada pela primeira vez, nas suas próprias mensagens ou em algo criado pela The Machine, como um rascunho de uma rotina.

Cada execução permanece na área das mensagens que a iniciaram: ela lê somente as mensagens dessa área e usa somente o que a The Machine aprendeu nela. Como acontece com qualquer rotina, os rascunhos ficam para você em uma tarefa.

Primeiro vêm as verificações simples: o tipo de mensagem, quem enviou e a área. Só quando suas instruções exigem uma avaliação, como "relata um bug", um modelo pequeno de IA lê as mensagens novas em lotes e com um limite diário, para manter o custo baixo.

Mensagens da mesma conversa iniciam uma única execução, e uma conversa que já iniciou uma execução não inicia outra por 12 horas. Uma mensagem direta no Slack conta como uma conversa; em um canal, cada thread conta como uma conversa. Uma nova resposta de um cliente em uma conversa do Intercom conta como uma nova mensagem, e o modelo pequeno lê essa resposta.

Uma execução que ainda está aguardando inclui as novas mensagens da conversa. Quando chegam mensagens em várias conversas ao mesmo tempo, cada conversa recebe sua própria execução, uma após a outra.

O cartão mostra quantas execuções a rotina inicia por dia: até 50, a menos que você escolha outro número. Em **Mudar quando**, você pode definir Execuções por dia: 20, 50, 100 ou Sem limite. Quando o limite diário de execuções acaba, o cartão mostra Pausada por hoje e conta quantas mensagens ficaram de fora. Aumentar o limite retoma a rotina na hora.

Mesmo com Sem limite, continuam valendo o limite diário de mensagens que o modelo pequeno verifica e seu orçamento de uso. Também se aplica o orçamento diário de uso de cada rotina: quando ele acaba, a rotina é pausada até o dia seguinte.

**Mudar quando** alterna entre uma frequência e instruções do tipo "sempre que...". **Pausar** interrompe a verificação. Depois de **Retomar**, a rotina recomeça com as próximas mensagens que chegarem.

## Modelos

Em **Modelos**, na parte de baixo da página de Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez na hora e depois todas as manhãs às 7h30 (Limpeza de spam a cada hora, Achados de usados a cada 3 horas, Ligar os pontos, O que mudou? e Descobertas uma vez por semana, Assinaturas e testes uma vez por mês). O cartão mostra as instruções, como em qualquer rotina, e **Editar** permite alterá-las ou mudar o nome.

Em uma Machine nova, alguns desses modelos podem já estar ativados: Aniversários, Assinaturas e testes e Descobertas. Cada um é ativado automaticamente quando há algo para fazer: um aniversário conhecido, cobranças em e-mails antigos ou algo para pesquisar e uma IA que possa fazer buscas na web.

O cartão mostra **A The Machine ativou esta rotina para você**, e a primeira tarefa tem a opção **Desativar**. Uma rotina que você já teve, pausou ou interrompeu nunca é ativada novamente por conta própria.

Quando o GitHub ou o Stripe está conectado, a lista começa com exemplos de rotinas executadas quando algo acontece:

- “Sempre que uma verificação falhar na main no GitHub, diga o que deu errado e por quê”
- “Sempre que um pagamento do Stripe falhar, escreva um e-mail simpático para o cliente”

**Adicionar** primeiro mostra o teste com base no histórico. Toque em **Adicionar** nessa tela para manter a rotina. O resultado aparece no cartão e em uma notificação; um rascunho fica para você em uma tarefa. O exemplo desaparece depois que uma rotina sua é executada nesse serviço.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), uma mensagem acima das tarefas mostra quantas chegaram e o que a rotina faria, com **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida do mesmo jeito quando 5 ou mais e-mails foram movidos manualmente para o spam em uma semana. **Ativar** adiciona a rotina, como acontece com **Adicionar** aqui. **Não, obrigado** significa que ela não será oferecida novamente. Um modelo que você já teve também não será oferecido.

**Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do último dia. Cada uma tem as opções **Manter** ou **Cancelar inscrição**. Para cancelar a inscrição, a rotina usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento do seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela a inscrição na página da lista, usando o próprio navegador. O login, o captcha ou as opções nessa página ficam por sua conta: a linha explica o motivo e mostra **Abrir página de cancelamento**.

Se você só quer deixar de receber tarefas de uma lista, mas continuar recebendo os e-mails, diga "nenhum e-mail desta lista precisa virar uma tarefa" no chat de uma das mensagens.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails recebidos por um endereço de grupo, como um Google Group, são listados em nome de quem os escreveu e nunca cancelam sua inscrição no grupo. Se o remetente não tiver uma opção própria para cancelar a inscrição, a linha mostra **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Cada um tem as opções **Spam** e **Não é spam**. O Outlook move o spam para a pasta Lixo eletrônico e o Gmail marca a mensagem como spam. A rotina verifica os e-mails a cada hora, então o spam costuma ser identificado antes de você ver. Mensagens novas de spam são adicionadas à mesma tarefa enquanto ela estiver aberta.

Uma conta do Gmail conectada em modo somente leitura, como em uma Machine hospedada, não pode mover e-mails para o spam. Nesse caso, **Spam** mostra um link para marcar a mensagem no Gmail, e a The Machine memoriza o remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Um remetente é desconhecido se você nunca escreveu para ele. Uma resposta com “Re:” só conta como conversa em uma thread na qual você escreveu. E-mails recebidos por um endereço de grupo, como um Google Group, são associados a quem os escreveu, nunca ao grupo.

Você não recebe outra pergunta sobre um remetente que marcou como **Não é spam** nessa caixa de entrada. Se uma mensagem de um remetente que você marcou como spam, na tarefa ou na caixa de entrada, chegar de novo nessa caixa, ela aparecerá na próxima tarefa como **Já marcado como spam**, com **Spam** selecionado. Basta tocar uma vez para confirmar.

**Spam** move somente aquele e-mail, nunca o restante da conversa. E-mails recebidos por um grupo ou lista de distribuição são analisados novamente a cada vez. O que você mesmo moveu para o spam também ajuda a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou responder que sim em [Conversa](talk-live.md). Toque em um remetente para ler o e-mail antes: ele continua como não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da web não carregam, então o remetente não consegue saber que você abriu a mensagem.

Você não recebe outra pergunta sobre remetentes que já avaliou. Se não houver newsletters nem spam em um dia, nenhuma tarefa é criada. Essas tarefas nunca enviam notificações.

Quando todos os remetentes tiverem sido avaliados, a tarefa informa que foi concluída e mostra **Marcar como concluída**.

**Resumo diário** seleciona, uma vez por dia, as poucas notícias de newsletters que valem seu tempo e reúne tudo em uma tarefa. Cada item explica em uma linha por que é relevante para você. Toque nele para ler o e-mail ou use **Abrir no seu e-mail**. A rotina inclui somente newsletters, nunca e-mails de pessoas, recibos ou remetentes de quem você cancelou a inscrição, e nunca mensagens que você já leu. Se nada se destacar, nenhuma tarefa é criada.

A rotina aprende o que interessa para você com base no que abre, marca com estrela ou arquiva sem ler, e nas opções **Mais assim** e **Menos assim** de cada item. Os temas selecionados aparecem no cartão da rotina, em **Mais de** e **Menos de**. Toque em × para remover um tema ou adicione os seus. Os temas tracejados foram aprendidos pela rotina. Um novo resumo substitui o que estiver aberto e nunca envia uma notificação.

A rotina lê somente o remetente, o assunto e o início de cada newsletter nova. Depois, faz uma pergunta curta à sua IA sobre cada uma, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Depois que você altera as instruções, a rotina passa a ser executada com base nelas, como qualquer outra rotina.

**Aniversários** cria uma tarefa para cada pessoa próxima que faz aniversário hoje: pessoas para quem você escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma mensagem curta de felicitação, escrita no lugar onde você costuma conversar com essa pessoa, como o chat dela no WhatsApp ou sua conversa por e-mail, no idioma dela. A mensagem só é enviada quando você a envia. Se não houver aniversários em um dia, nenhuma tarefa é criada.

Os aniversários vêm dos seus calendários (eventos de aniversário e calendário de aniversários do Google, lidos todas as manhãs mesmo quando não estão sincronizados, e calendário de aniversários do Outlook), dos seus contatos do Google em uma Machine auto-hospedada e de um campo de data chamado Birthday em uma pessoa no Graph. Se ainda não houver nenhum aniversário nessas fontes, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar algumas.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferece a opção de ler a página de aniversários do Facebook. Toque em **Importar** e a The Machine abre a página no próprio navegador, rola até carregar todos os meses e lê o nome e o aniversário de cada amigo. Ela mostra quantos aniversários encontrou e quem corresponde a pessoas no seu Graph, com base no nome e no sobrenome. Nomes que correspondam a mais de uma pessoa são ignorados e listados.

Só **Salvar** importa os aniversários, na página de cada pessoa, junto com a foto de perfil do Facebook para quem ainda não tiver uma foto. Um aniversário ou uma foto que você definir ali será mantido, e uma foto que a pessoa já tiver nunca será substituída. Nada é escrito no Facebook.

A rotina não importa os aniversários novamente por conta própria. Para fazer isso, toque em **Importar de novo** na tarefa. É preciso ter uma sessão do Facebook aberta no navegador. Se não tiver, toque em **Entrar no Facebook** na tarefa e entre por lá. Depois que você entrar, a rotina lê a página automaticamente. A The Machine nunca entra na sua conta por você.

Os amigos que não estão no seu Graph são contabilizados, e alguns nomes são exibidos. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de tocar em Salvar: cada pessoa é adicionada com o nome e o aniversário, sem ser compartilhada com um Fleet de Trabalho. Nomes que já estejam no seu Graph, ou de pessoas que você excluiu permanentemente, são ignorados. Os lembretes de aniversário ainda só aparecem para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: quanto custa cada uma, a data da próxima cobrança e um aviso quando um período de teste termina ou o preço aumenta. A lista inclui somente assinaturas identificadas com segurança. Se nada for encontrado, nenhuma tarefa é criada.

Selecione **Manter** ou **Cancelar** para cada assinatura. Você não receberá outra pergunta sobre uma assinatura mantida, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento, que só é enviado quando você o envia. Entre uma execução e outra, a rotina verifica as assinaturas todos os dias e cria uma tarefa quando um período de teste termina ou uma renovação vence nos próximos 7 dias.

Para deixar que a The Machine faça isso no site, como mudar para um plano gratuito, peça no chat da tarefa. O pedido é sua autorização: a The Machine faz a alteração no próprio navegador, e qualquer coisa além do que você pediu aguarda sua confirmação (consulte [Fazer](do-it.md)).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, somente quando houver um motivo de verdade. No cartão da rotina, escolha as pessoas em uma lista curta de contatos com quem você mesmo troca mensagens nos dois sentidos ao longo de vários meses. Ou toque em **Outra pessoa** para encontrar qualquer outra pessoa no seu Graph pelo nome ou endereço. Pressione Enter para adicionar o primeiro resultado e Esc para fechar. Contatos de trabalho e colegas não aparecem. Toque em × para remover alguém.

O lembrete só aparece quando faz bem mais tempo que o normal que você não conversa com a pessoa e há algo específico para dizer: novidades que ela compartilhou, inclusive no resumo da página dela, uma promessa ainda pendente ou uma mensagem que você não respondeu.

Se as novidades mencionarem uma data futura, como uma mudança no mês que vem, a rotina verifica de novo logo depois dessa data, incluindo as mensagens mais recentes. Ela cria uma tarefa com o motivo e uma mensagem curta, escrita no lugar onde você costuma conversar com a pessoa e no idioma dela. A mensagem só é enviada quando você a envia. Se não houver algo a dizer, nenhuma tarefa é criada.

A rotina envia no máximo dois lembretes por semana e um por pessoa por mês. Ela não envia lembretes para quem você contatou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais tempo antes de lembrar você dessa pessoa. O intervalo aumenta a cada vez.

A rotina nunca envia notificações e fica na área Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca se baseia em trabalho (o que chegou às suas contas de Trabalho, ou uma promessa ou informação sobre trabalho) e, se houver uma conversa pessoal com a pessoa, escreve nela.

**Achados de usados** monitora uma busca em um site de produtos usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça a busca no site com os filtros desejados, copie o endereço dos resultados e cole-o depois de tocar em **Adicionar**. Se quiser, acrescente filtros com suas próprias palavras, como “menos de 300, a até 30 km, sem ‘para peças’”. Cada busca é uma rotina separada, então adicione outra para fazer uma nova busca.

A cada 3 horas, a rotina abre a busca no próprio navegador da The Machine e procura anúncios que ainda não viu. Primeiro, ela verifica o preço, a distância e as palavras que você excluiu, usando código simples.

Cada anúncio novo que passar por esses filtros é aberto. Sua IA avalia o estado do item com base na foto e na descrição, e o vendedor com base nas avaliações, na classificação e no tempo de atividade da conta. Os bons resultados aparecem em uma tarefa, com foto, título, preço e uma avaliação de uma linha. Toque em um deles para abrir o anúncio no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos achados aparecem no topo, o total aumenta e você recebe outra notificação, já que as boas ofertas podem acabar rápido. Marque a tarefa como concluída para que o próximo achado inicie uma nova. Uma execução sem bons resultados não muda nada.

A rotina é cuidadosa e mantém os custos baixos: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução com uma pausa entre eles e verifica no máximo 40 anúncios por dia em todas as suas buscas. Para cada anúncio, ela faz uma pergunta curta à sua IA, com uma foto. Na primeira execução, verifica os anúncios mais recentes e considera os demais já vistos. Assim, as próximas execuções mostram somente o que há de novo.

Se o site pedir que você entre, mostrar uma verificação contra robôs ou impedir a leitura, uma tarefa explica o problema e mostra **Abrir** para visualizar a página no navegador da The Machine. Entre ou conclua a verificação por conta própria. A próxima execução fará uma nova leitura. A The Machine nunca entra na sua conta nem resolve verificações por você, e nunca entra em contato com vendedores, dá lances ou compra.

**Alterar busca** no cartão da rotina permite usar um novo endereço ou outros filtros. **Mudar quando** permite escolher outra frequência, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas online no seu e-mail e identifica o que você compra repetidamente, como café, ração para animais ou vitaminas. Quando provavelmente estiver na hora de comprar um item de novo, a rotina cria uma tarefa com o item, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [a finalização da compra na loja](shop.md) com o mesmo item e a mesma quantidade, quando a The Machine consegue confirmar que encontrou o item certo. Caso contrário, ela abre a página do item na loja. Revise o pedido e pague no site da loja. A The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo item em intervalos regulares. Por isso, uma compra única ou um intervalo fora do padrão não cria uma tarefa. No momento, ela lê pedidos de lojas que usam Shopify. Sua IA lê somente e-mails novos de pedidos dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações. Quando você pede o item de novo, a tarefa aberta é encerrada.

**Ligar os pontos** lê lado a lado as conversas recentes, uma vez por semana, para encontrar algo que só aparece quando conversas separadas são analisadas em conjunto. Por exemplo, três clientes relatam o mesmo bug e outra conversa tem a solução, ou uma data em família coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana. Cada uma cita as mensagens relacionadas e inclui um rascunho ou plano pronto. Trabalho e Pessoal nunca são combinados. Se a relação entre as mensagens não for clara, a data já tiver passado ou uma tarefa já abordar o assunto, nenhuma tarefa é criada. Conversas relacionadas uma vez não são relacionadas de novo. Se não houver nada claro durante a semana, a rotina mostra **Nada de novo**.

A rotina lê cada conversa uma vez e volta a lê-la somente quando chega uma nova mensagem, então uma semana custa apenas algumas perguntas curtas à sua IA. **Rodar agora** verifica tudo na hora. **Testar** em **Editar** mostra o que a rotina criaria, sem criar tarefas.

**O que mudou?** compara mensagens novas com as antigas uma vez por semana, nos seus e-mails e chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom e outros), inclusive entre serviços: uma mensagem no WhatsApp pode mudar o sentido do que um e-mail dizia meses atrás. Trabalho e Pessoal nunca são comparados. A rotina ainda não está disponível para todo mundo. Ela só aparece em Modelos nas Machines em que foi ativada.

Um recurso que você lançou pode eliminar a objeção de um comprador, uma recomendação pode atender a uma necessidade nova ou uma decisão que você explicou pode se basear em uma suposição que não vale mais.

A tarefa explica claramente o que mudou e em relação a quê, como “A Acme agora diz que a exportação está disponível; no e-mail de março, dizia que estava faltando” ou “sua mensagem no WhatsApp de março”, e mostra as duas mensagens e um rascunho ou comparação.

Nada é enviado automaticamente. Conversas para saber como alguém está, aniversários, newsletters e notícias sem mudanças não criam tarefas. **Não precisa** descarta a conversa anterior, mesmo que chegue outra atualização. A rotina analisa uma amostra e cria no máximo quatro tarefas por semana, então pode deixar de encontrar alguma relação. **Parar** encerra as verificações.

**Descobertas** pesquisa na web uma vez por semana algo que possa mudar suas decisões: uma bolsa ou um prazo relacionado ao seu trabalho, uma regra que afeta um projeto ou uma ferramenta melhor para resolver um problema das suas tarefas. A rotina considera seus projetos, tarefas que ficaram abertas por vários dias, o que aprendeu sobre você e seus interesses no resumo. É comum não encontrar nada. Nesse caso, nenhuma tarefa é criada.

Trabalho e Pessoal são analisados separadamente. Cada descoberta aparece como uma tarefa discreta na área correspondente, com uma breve explicação e links para as fontes. A rotina nunca pesquisa a mesma coisa duas vezes em uma semana nem mostra a mesma página duas vezes. **Não precisa**, junto com um motivo, ajuda a orientar a rotina. Se duas descobertas forem sobre o mesmo assunto, elas são descartadas. **Fazer** em uma descoberta só permite ler e criar rascunhos. Para se inscrever ou enviar algo, a rotina precisa da sua autorização.

As buscas enviam somente palavras comuns em inglês, palavras dos temas do seu resumo e este ou o próximo ano, como “bolsa de inovação para pequenas empresas de software”. Todas as outras palavras ficam de fora: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. Alterar as instruções muda o que a rotina procura, mas ela continua usando o próprio código, e as instruções nunca mudam o que uma busca pode enviar.

As buscas usam o serviço de pesquisa na web que sua Machine já tem: sua própria sessão no ChatGPT ou Claude, ou um provedor de pesquisa que você configurou no OpenClaw, se tiver um. Cada execução tem um limite de buscas e de uso de IA e para quando atinge esse limite.

A IA incluída e uma chave de API não conseguem fazer buscas. Nesse caso, nada é pesquisado, nenhuma IA é usada e o resultado explica como ativar a busca.

Enquanto a rotina de um modelo mantiver as instruções originais, ela será executada com o próprio código do modelo, sem usar seu plano de IA. (A Limpeza de spam primeiro lista em código os novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra algum. Manter contato só pergunta sobre uma ou duas pessoas selecionadas.) Se você der um novo nome, as instruções originais são mantidas. Depois que você altera as instruções, a rotina passa a ser executada com base nelas, como qualquer outra rotina.

A Limpeza de newsletters e a Limpeza de spam continuam criando a mesma tarefa, com uma opção para cada e-mail. Uma rotina Aniversários editada mostra o resultado e no máximo um rascunho, não uma tarefa por pessoa. **Voltar ao modelo** em **Editar** restaura as instruções originais.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e coloca o resultado na página de Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (e o motivo) ou **Não funcionou** (e o motivo). Uma execução que termina sem resultado conta como uma execução que não funcionou, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam mensagens, respondem, publicam nem alteram nada. Elas abrem páginas encontradas no conteúdo lido ou em uma busca, endereços de páginas comuns e sites conhecidos, nunca um endereço criado para transportar o conteúdo lido. Somente um modelo pode alterar e-mails, e somente o que você confirmar na tarefa correspondente.

Quando uma rotina tem como objetivo publicar uma postagem ou enviar uma mensagem, ela faz tudo até essa etapa e mostra o rascunho, como **Publicaria no X:**. Depois de uma execução real, o rascunho aparece como uma tarefa para você aprovar. Uma execução de teste apenas o mostra.

O nome da tarefa indica o assunto e onde ela será publicada. A opção **Da sua rotina** abaixo abre a rotina. O botão indica a etapa, como **Preparar publicação**: ele deixa tudo pronto, mas não publica nada. Você publica pelo resultado. Se a The Machine não puder publicar por você, o botão abre a página onde você pode fazer isso.

A tarefa começa na área da conta de onde será enviada, como Trabalho para a conta da sua empresa no X. Assim, você nunca precisa pedir para movê-la.

Uma execução pode seguir as suas [habilidades](skills.md) ativadas, selecionadas com base no que a rotina faz. Só as habilidades relevantes são lidas por completo. O resultado as lista em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar algo.

Suas rotinas aparecem em **Suas rotinas**, abaixo das sugestões. Um resultado longo é recolhido e mostra uma prévia curta. Toque em **Mostrar mais** ou no próprio resultado para abri-lo.

Cada execução considera o resultado anterior para dizer o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita própria para as etapas de leitura que se repetem, como quais e-mails ou alterações no GitHub verificar. Nas próximas execuções, essas etapas são feitas primeiro com código simples. A IA seleciona o que importa e escreve o resultado usando menos tokens. Uma receita só lê. Se parar de funcionar, a rotina volta a ler por conta própria e a corrige. Ela aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, as execuções perdidas não se acumulam: somente a mais recente é executada, uma vez. Cada data tem uma execução, mesmo depois de uma reinicialização.

A rotina começa a ser executada cerca de um minuto depois do horário definido. Se duas rotinas tiverem o mesmo horário, elas serão executadas uma após a outra. Como todo trabalho em segundo plano, todas aguardam quando há pouco uso disponível no seu plano de IA.

Em um computador pequeno com OpenClaw, uma rotina pode esperar até meia hora para que a verificação das suas mensagens termine.

**Rodar agora** executa a rotina na hora, antes das execuções agendadas. O resultado aparece no cartão quando estiver pronto. Se uma execução travar ou não puder começar naquele dia, ela será marcada como não concluída e a próxima execução tentará de novo.

Se uma execução for interrompida por uma reinicialização, perda de conexão ou serviço de IA ocupado demais, sua Machine tenta executá-la de novo no mesmo dia: depois de 1, 10, 30 e 120 minutos e, quando houver espaço, assim que o plano de IA permitir. O cartão mostra quando. Ainda é a única execução daquela data, então você nunca recebe dois resultados. Não quer esperar? Pressione **Rodar agora**.

Se a rotina ainda não funcionar ou o dia já tiver terminado, o cartão explica o motivo. **Rodar agora** executa a rotina mais uma vez. Para uma rotina que é executada quando algo acontece, use **Rodar de novo**.

## Alterar ou interromper uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** altera o nome e o que ela faz. O horário de execução e os resultados anteriores são mantidos. **Mudar quando** permite definir uma nova frequência com suas próprias palavras, como “todos os dias úteis às 8h”. Ambas as opções têm **Salvar** e **Cancelar**. No computador, você também pode cancelar com Esc ou clicando fora da janela.

Em **Editar**, **Testar** executa as novas instruções uma vez e mostra o resultado. Até você tocar em **Salvar**, a rotina continua como estava.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas. Nada do que deixou de ser executado durante a pausa será executado depois. **Parar** encerra a rotina definitivamente.

Você pode ter até 20 rotinas, incluindo as pausadas. Interrompa uma para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e sua observação vale para todas as execuções, como “nunca use emoji”, a tarefa mostra **Mudar também a rotina**, tanto nela quanto no chat, abaixo da resposta. A opção mostra as alterações nas instruções da rotina, que só mudam quando você toca em **Mudar**. **Deixar como está** mantém a rotina sem alterações. Se a correção for somente para aquele rascunho, essa opção não aparece.

## Avançado: etapas de script

Não é preciso escrever scripts: diga com suas próprias palavras o que uma rotina deve fazer e sua Machine cuida do resto.

Para usuários avançados, uma rotina também pode executar seus próprios comandos na sua Machine. No menu ⋯, selecione **Avançado: etapas de script**. **Editar** mostra as etapas somente quando a rotina já tem alguma. **Buscar dados** executa um comando primeiro, na pasta indicada (na sua pasta pessoal, se o campo estiver vazio), por no máximo o número de segundos definido. O que o comando exibe fica disponível para a execução usar. Se você não incluir instruções, o resultado será o que o comando exibir.

Depois de duas execuções que falharem do mesmo jeito, sua Machine verifica se uma habilidade está desativada, se falta um comando ou uma pasta, se algo está inacessível ou se uma página de busca está indisponível. Se encontrar algum desses problemas, ela avisa uma vez e aguarda. Abra a rotina para corrigir o problema. As execuções automáticas são retomadas quando tudo estiver funcionando novamente. Uma rotina pausada por você continua pausada.

Indisponibilidades temporárias, limites de uso, tempos limite do navegador e **Nada de novo** não pausam uma rotina. **Testar** não conta entre as duas falhas.

**Verificação** usa o resultado como entrada depois da execução. Se o comando terminar com um erro, a execução mostra **Não funcionou** e o que a verificação informou. Um erro em um comando de Buscar dados também aparece desse jeito.

Um comando deve ser escrito em uma única linha e é executado sem um shell: não use pipes nem variáveis. Os scripts são seus e só podem ser definidos no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e informam isso. Mesmo assim, nada é enviado nem salvo. Uma rotina nunca envia nada, então uma etapa de script só deve ler.

## Usar jobs do OpenClaw

Se você já criou jobs agendados no OpenClaw, sua Machine os lê, sem alterá-los, e oferece como rotinas em **Sugerido** aqueles que funcionam. Cada job foi executado uma vez, então você vê um resultado real.

A rotina mantém as correções feitas por você no job e exclui o que ele enviou ou publicou. Um job que executou um script ou leu o que um job de script coletou traz essa etapa como Buscar dados. **Adicionar** transforma o job em uma rotina. **Não, obrigado** faz com que o job não seja oferecido novamente. Um job que lembrava você de fazer algo aparece como uma oferta de tarefa recorrente em Tarefas.

Antes de adicionar uma sugestão, **Editar** e **Mudar quando**, no menu ⋯, permitem alterá-la como qualquer rotina. **Rodar de novo** executa o job na hora com as instruções atuais para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. O job só lê, é executado uma vez por toque e o novo resultado substitui o anterior.

Se o chat de uma tarefa criou um job desse tipo para você, ele também aparece em **Sugerido**, com um link para a tarefa. Ao tocar em **Adicionar**, o job antigo é desativado ao mesmo tempo, para que nada seja executado duas vezes.

No máximo três outras sugestões ficam disponíveis de cada vez. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só desativa o job se você tocar em **Desativar**. Você pode ativá-lo novamente no OpenClaw. **Manter** deixa os dois ativos.

## Com base no que você faz

Sua Machine também identifica tarefas que você executa com frequência e oferece uma rotina em **Sugerido**, mesmo sem o OpenClaw. Ela procura:

- o mesmo pedido três vezes ou mais seguidas, como “resuma os chamados de suporte em aberto” toda segunda-feira;
- um e-mail que você envia com frequência, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um a um para a mesma pessoa, como mensagens da escola e de clubes para sua pessoa parceira. Um resumo semanal para ela evita que você precise encaminhá-los;
- o mesmo pedido que você atende com frequência, como uma aprovação mensal para a mesma pessoa.

Cada sugestão explica o que a rotina identificou, como “Pedido feito 4 vezes seguidas” ou “6 e-mails encaminhados para Sam em 3 semanas”. Ela já foi executada uma vez, então você vê um resultado real. Considere um resumo da equipe, uma preparação para uma reunião semanal, um resumo de suporte ou desenvolvimento, um panorama dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere algo que seja específico para você e claramente útil: um resumo de notícias somente das suas próprias newsletters, nunca um genérico. Se nada for adequado, nenhuma sugestão será exibida.

A rotina verifica isso no máximo uma vez por dia e mostra no máximo uma nova sugestão por semana, sem enviar notificações. **Não, obrigado** impede que aquela sugestão apareça novamente. Mensagens encaminhadas e respostas ficam na conta de origem, para que Trabalho e Pessoal não se misturem. Tudo permanece na sua Machine. Uma tarefa que você conclui com frequência aparece como uma oferta de tarefa recorrente.

## Rotinas e tarefas recorrentes

A escolha depende de quem faz o trabalho a cada vez. Se for você, uma [tarefa recorrente](recurring.md) aparece novamente. Se for sua Machine, crie uma rotina, mesmo que você ainda aprove os rascunhos dela. Quando você pedir no chat, a rotina escolhe a opção certa. Use uma tarefa recorrente para “pagar o aluguel no primeiro dia do mês” e uma rotina para “toda sexta-feira, diga quais oportunidades ficaram paradas”.
