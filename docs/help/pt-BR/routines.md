---
title: Rotinas
area: cards
summary: Tarefas que sua Machine faz sozinha, em uma frequência definida, como um resumo das oportunidades em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: a4464241bbed8708
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga em uma linha o que ela deve fazer e quando: "toda segunda-feira às 9h, resuma minhas oportunidades em aberto" ou "toda manhã de dia útil, liste os e-mails que ainda preciso responder". Depois, **Adicionar**.

Se você não informar um horário, ela será executada às 8h. O horário segue o relógio da sua Machine. Na primeira execução, ela recebe um nome curto.

Primeiro, **Adicionar** faz um teste para você ver o resultado antes de manter a rotina. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina na frequência definida, **Mudar** testa outras palavras ou um novo nome e **Cancelar** a exclui.

## Quando algo acontece

Uma rotina também pode ser executada quando uma mensagem chega. Comece com "sempre que", depois diga o que acontece, uma vírgula e o que fazer: "sempre que um cliente relatar um bug, procure relatos existentes no GitHub e prepare um follow-up". Adicione uma condição com "somente se": "sempre que chegar uma fatura, somente se passar de 1.000, adicione-a à minha planilha".

O teste é **Testar com base no histórico**: ele lista quais mensagens dos últimos 14 dias teriam iniciado a rotina, sem executar nada. Em uma caixa de entrada movimentada, ele verifica as centenas de mensagens mais recentes e informa até quando conseguiu voltar. Se suas mensagens começarem depois, como em uma caixa de e-mail recém-conectada, ele informa a partir de quando. **Testar com base no histórico**, no cartão da rotina, faz o teste de novo. No cartão, aparecem **Quando** e o que acontece, no lugar da frequência.

A rotina analisa e-mails e chats, a menos que você indique um serviço ("no Slack", "por e-mail") ou reuniões ("um convite para reunião"). Indique um endereço ou domínio ("qualquer pessoa em acme.com") para monitorar apenas essas mensagens. Indique uma empresa, Trabalho ou Pessoal para manter a rotina nessa área.

Ela só analisa mensagens recebidas depois que você a adiciona ou retoma. Nunca é executada para o histórico importado, para o que chega primeiro de uma conta recém-conectada, para suas próprias mensagens ou para qualquer coisa criada pela The Machine, como o rascunho de uma rotina.

Cada execução permanece na área das mensagens que a iniciaram: a rotina lê apenas as mensagens dessa área e usa apenas o que a The Machine aprendeu nela. Os rascunhos ficam em uma tarefa para você, como acontece com qualquer rotina.

Primeiro, são feitas verificações simples: o tipo de mensagem, quem enviou e a área. Um pequeno modelo de IA só lê as mensagens novas quando suas instruções exigem uma avaliação, como "relatar um bug". Ele faz isso em lotes e com um limite diário, para manter o custo baixo.

Mensagens na mesma conversa iniciam uma única execução, e uma conversa que já iniciou uma execução não inicia outra por 12 horas. Uma mensagem direta no Slack conta como uma conversa; em um canal, cada thread conta como uma conversa. Uma nova resposta de um cliente em uma conversa do Intercom conta como uma nova mensagem, que o pequeno modelo lê. Se uma execução ainda estiver aguardando, ela inclui as novas mensagens.

O cartão informa quantas execuções a rotina inicia por dia: até 50, a menos que você escolha outro número. Em **Mudar quando**, defina Execuções por dia: 20, 50, 100 ou Sem limite. Quando o limite diário de execuções acabar, o cartão mostrará Pausada por hoje e contará as mensagens que ficaram de fora. Aumentar o limite retoma a rotina imediatamente.

Com Sem limite, ainda se aplicam o limite diário de mensagens verificadas pelo pequeno modelo e seu orçamento de uso. Cada rotina também tem seu próprio orçamento diário de uso. Quando ele acaba, a rotina é pausada até o dia seguinte.

**Mudar quando** alterna entre uma frequência definida e instruções do tipo "sempre que...". **Pausar** interrompe a análise. Depois de **Retomar**, a rotina começa com as próximas mensagens recebidas.

## Modelos

Em **Modelos**, no fim de Rotinas, **Adicionar** ativa uma rotina pronta. Ela é executada uma vez imediatamente e, depois, todas as manhãs às 7h30. Limpeza de spam é executada a cada hora, Achados de usados a cada 3 horas, Ligar os pontos e Descobertas uma vez por semana, e Assinaturas e testes uma vez por mês. O cartão mostra as instruções, como em qualquer rotina, e **Editar** permite alterá-las ou mudar o nome.

Quando chegam muitas newsletters e Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), aparece uma linha acima das tarefas com a quantidade recebida e o que a rotina faria, além das opções **Ativar** e **Não, obrigado**.

Limpeza de spam é oferecida da mesma forma quando pelo menos 5 e-mails foram movidos manualmente para spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. Com **Não, obrigado**, ela não será oferecida de novo. Isso também vale para um modelo que você já tinha.

**Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do último dia. Cada uma tem as opções **Manter** e **Cancelar inscrição**. Para cancelar a inscrição, a rotina usa o link de cancelamento com um clique da lista ou envia um e-mail de cancelamento do seu endereço, se o envio estiver ativado. Caso contrário, a The Machine cancela sua inscrição na página da lista, no próprio navegador. Você cuida de qualquer login, captcha ou escolha na página. A linha informa o motivo e oferece **Abrir página de cancelamento**.

Se você só não quer tarefas de uma lista, mas quer continuar recebendo os e-mails dela, diga "Esta lista não precisa gerar tarefas" no chat de uma das mensagens.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails recebidos por um endereço de grupo, como um Google Group, aparecem com o nome de quem escreveu e nunca cancelam sua inscrição no grupo. Se o remetente não tiver uma opção própria de cancelamento, a linha mostrará **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Cada um tem as opções **Spam** e **Não é spam**. O Outlook move o spam para a pasta Lixo eletrônico, e o Gmail marca como spam. A rotina verifica a cada hora, então o spam geralmente aparece antes de você chegar até ele. Novas mensagens de spam são adicionadas à mesma tarefa enquanto ela estiver aberta.

Uma conta do Gmail conectada em modo somente leitura, como em uma Machine hospedada, não pode mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcar a mensagem no Gmail, e a The Machine memoriza o remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostrará **Conectar e-mail** no lugar de **Adicionar**.

Um remetente é desconhecido se você nunca escreveu para ele. Um "Re:" só conta como conversa em uma thread em que você escreveu. E-mails recebidos por um endereço de grupo, como um Google Group, são associados a quem escreveu, nunca ao grupo.

Você não receberá outra pergunta sobre um remetente que marcou como **Não é spam** nessa caixa de e-mail. Se uma mensagem de um remetente que você marcou como spam, na tarefa ou na caixa de entrada, chegar de novo nessa caixa, ela será incluída na próxima tarefa como **Já marcado como spam**, com **Spam** selecionado. Um toque confirma a ação.

**Spam** move apenas aquele e-mail, nunca o resto da conversa. E-mails recebidos por um grupo ou lista de e-mails são analisados do zero a cada vez. O que você mesmo moveu para spam também ajuda a identificar mensagens parecidas.

Nada muda até você confirmar na tarefa ou responder que sim em [Conversa](talk-live.md). Toque em um remetente para ler o e-mail primeiro: ele continua como não lido e nada muda. Você pode ler uma newsletter enquanto as imagens carregam. Na Limpeza de spam, as imagens da internet não carregam, então o remetente não consegue ver que você abriu a mensagem.

Você não receberá outra pergunta sobre remetentes cuja decisão já tomou. Se não houver newsletters ou spam em um dia, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Depois que você decidir sobre todos os remetentes, a tarefa indicará que foi concluída e mostrará **Marcar como concluída**.

**Resumo diário** seleciona, uma vez por dia e em uma única tarefa, algumas partes de newsletters que valem seu tempo. Cada uma explica em uma linha por que é importante para você. Toque para ler o e-mail ou use **Abrir no seu e-mail**. Só entram newsletters: nunca e-mails de pessoas, recibos, mensagens de remetentes cuja inscrição você cancelou ou algo que você já leu. Se nada se destacar, nenhuma tarefa será criada.

A rotina aprende o que interessa a você com base no que abre, marca com estrela ou arquiva sem ler, além das opções **Mais assim** e **Menos assim** em cada seleção. Os tópicos usados para fazer as escolhas aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um tópico com × ou adicione o seu. Os tópicos com linha tracejada foram aprendidos pela rotina. Um novo resumo substitui o que estiver aberto, e a rotina nunca envia notificações.

A rotina lê apenas o remetente, o assunto e o início de cada newsletter nova, e faz uma pergunta curta à sua IA sobre elas, com um limite diário para manter o custo baixo. **Mudar quando** define o horário. Depois que você mudar as instruções, ela será executada como qualquer rotina, com base no que você escreveu.

**Aniversários** cria uma tarefa para cada pessoa próxima que faz aniversário hoje: pessoas para quem você escreve, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma saudação curta, preparada no lugar onde você costuma conversar com a pessoa, como o chat dela no WhatsApp ou a conversa por e-mail, no idioma dela. A mensagem só é enviada quando você a envia. Se ninguém fizer aniversário naquele dia, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários (eventos de aniversário do Google e o calendário Birthdays, lidos todas as manhãs mesmo quando não estão sincronizados, e o calendário Birthdays do Outlook), dos seus contatos do Google em uma Machine auto-hospedada e de um campo de data chamado Birthday em uma pessoa no Graph. Se ainda não houver nenhum aniversário, o resultado mostrará **Ainda não há informações de aniversário** e explicará como adicionar os dados.

**Importar aniversários do Facebook**: depois que Aniversários estiver ativado, uma tarefa oferecerá a opção de ler a página de aniversários do Facebook. Toque em **Importar**. A The Machine abrirá a página no navegador, rolará até carregar todos os meses e lerá o nome e o aniversário de cada amigo. Ela mostrará quantas pessoas encontrou e quem corresponde a pessoas no seu Graph pelo nome e sobrenome. Nomes que pertencem a mais de uma pessoa são ignorados e listados.

Só **Salvar** guarda as informações na página de cada pessoa: o aniversário e a foto de perfil do Facebook, caso ela ainda não tenha uma foto. Um aniversário ou uma foto que você definir ali serão mantidos, e uma foto que a pessoa já tenha nunca será substituída. Nada é escrito no Facebook.

A rotina nunca importa os dados de novo por conta própria. Para isso, use **Importar de novo** na tarefa. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e entre na sua conta. Depois que você entrar, a rotina lerá a página automaticamente. A The Machine nunca entra na sua conta por você.

A tarefa contabiliza amigos que não estão no seu Graph e mostra alguns nomes. **Adicionar … como contatos pessoais** adiciona todos de uma vez, inclusive depois de usar Salvar: cada pessoa é adicionada com o nome e o aniversário, e nunca é compartilhada com um Fleet de Trabalho. Nomes de pessoas que já estão no seu Graph ou que pertenciam a alguém que você excluiu permanentemente são ignorados. Os lembretes de aniversário continuam sendo criados apenas para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de usar **Importar de novo**.

**Assinaturas e testes** analisa seus recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: o custo de cada uma, a próxima cobrança e um aviso quando um período de teste termina ou o preço aumenta. Só são listadas as assinaturas identificadas com segurança. Se nada for encontrado, nenhuma tarefa será criada.

Escolha **Manter** ou **Cancelar** para cada assinatura. Você não receberá outra pergunta sobre uma assinatura mantida, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou um rascunho pedindo o cancelamento. Ele só é enviado quando você envia. Entre uma execução e outra, a rotina verifica tudo diariamente e cria uma tarefa quando um teste ou uma renovação será cobrado nos próximos 7 dias.

Para concluir a ação no site, como mudar para um plano gratuito, peça isso no chat da tarefa. O pedido serve como sua autorização: a The Machine faz a ação no navegador, e qualquer coisa além do que você pediu aguarda sua confirmação. Consulte [Fazer](do-it.md).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, apenas quando houver um motivo concreto. No cartão, escolha quem incluir em uma lista curta de pessoas com quem você conversa por conta própria, nos dois sentidos, há meses. Ou toque em **Outra pessoa** para encontrar qualquer pessoa no Graph pelo nome ou endereço. Pressione Enter para adicionar o melhor resultado ou Esc para fechar. Contatos de trabalho e colegas não aparecem. Remova alguém com ×.

Você só recebe um lembrete quando faz muito mais tempo do que o normal que vocês não conversam e há algo específico para dizer: notícias que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda em aberto ou uma mensagem que você nunca respondeu.

Notícias com uma data futura, como uma mudança no mês que vem, são verificadas de novo logo depois dessa data, com as mensagens mais recentes da pessoa. A rotina cria uma tarefa com o motivo e uma mensagem curta preparada onde vocês costumam conversar, no idioma da pessoa. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana e um por pessoa por mês. Você não recebe um lembrete sobre alguém com quem conversou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais tempo antes de voltar a lembrar você dessa pessoa, e a espera aumenta a cada vez.

A rotina nunca envia notificações e permanece na área Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca usa informações de trabalho (o que chegou às suas contas de trabalho ou uma promessa ou um fato sobre trabalho) e prepara mensagens em uma conversa fora do trabalho, se houver uma.

**Achados de usados** monitora uma busca em um site de itens usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca no site com os filtros que quiser, copie o endereço dos resultados e cole-o depois de tocar em **Adicionar**. Se quiser, inclua filtros com suas próprias palavras, como “abaixo de 300, até 30 km, sem ‘para peças’”. Cada busca é uma rotina separada, então adicione outra para a próxima busca.

A cada 3 horas, a The Machine abre a busca no próprio navegador e procura anúncios que ainda não viu. Primeiro, o preço, a distância e os termos que você excluiu são verificados com código simples.

Cada anúncio novo que passar pela verificação é aberto. Sua IA avalia o estado do item pela foto e pela descrição, e o vendedor pelas avaliações, pela classificação e pelo tempo de existência da conta. Os bons resultados são reunidos em uma tarefa, cada um com foto, título, preço e uma avaliação de uma linha. Toque em um deles para abrir o anúncio no navegador da The Machine.

Enquanto a tarefa estiver aberta, novas descobertas são adicionadas no topo, o número de resultados aumenta e você recebe outra notificação, porque as boas ofertas acabam rápido. Marque a tarefa como concluída para que a próxima descoberta comece uma nova. Uma execução sem bons resultados não muda nada.

A rotina é cuidadosa e econômica: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação é uma pergunta curta à sua IA, com uma foto. Na primeira execução, a rotina verifica os anúncios mais recentes e marca os demais como vistos. Assim, as execuções seguintes mostram apenas as novidades.

Se o site pedir para você entrar, mostrar uma verificação de robô ou impedir a leitura, uma tarefa avisará você e mostrará **Abrir** para ver a página no navegador da The Machine. Entre ou passe pela verificação por conta própria. A próxima execução fará uma nova leitura. A The Machine nunca entra na sua conta nem resolve uma verificação por você, e nunca entra em contato com vendedores, dá lances ou compra itens.

**Alterar busca**, no cartão da rotina, permite usar um novo endereço ou mudar os filtros. **Mudar quando** permite escolher outra frequência, como “a cada 6 horas”.

**Recompras** lê as confirmações de pedidos de lojas online no seu e-mail e identifica o que você compra repetidamente, como café, ração ou vitaminas. Quando estiver na hora provável de comprar de novo, a rotina cria uma tarefa com o item, a loja, o último preço e a data da última compra.

**Finalize a compra na loja** abre [o checkout da loja](shop.md) com o mesmo item e a mesma quantidade, quando a The Machine consegue confirmar que encontrou o item certo. Caso contrário, ela abre a página do item. Confira os dados e pague na página da loja. A The Machine nunca compra nada por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo item, em intervalos regulares. Por isso, uma compra isolada ou um intervalo incomum não gera uma tarefa. Por enquanto, ela lê lojas que usam Shopify. Sua IA lê apenas novos e-mails de pedido dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações, e comprar o item de novo fecha a tarefa aberta.

**Ligar os pontos** analisa lado a lado suas conversas recentes, uma vez por semana, em busca de coisas que só ficam claras quando conversas separadas são consideradas juntas. Por exemplo, três clientes relatam o mesmo bug e outra conversa traz a solução, ou uma data da família coincide com uma reserva.

A rotina cria no máximo quatro tarefas por semana. Cada uma cita as mensagens que relaciona e inclui um rascunho ou plano pronto. Trabalho e Pessoal nunca são misturados. Se a ligação entre as conversas for fraca, a data já tiver passado ou uma tarefa já cobrir o assunto, nenhuma tarefa será criada. Conversas relacionadas uma vez não serão relacionadas de novo. Se não houver nada claro naquela semana, a rotina mostrará **Nada de novo**.

A rotina lê cada conversa uma vez e só volta a lê-la quando chega uma mensagem nova. Assim, cada semana usa algumas perguntas curtas da sua IA. **Rodar agora** faz uma verificação imediatamente. **Testar** em **Editar** mostra o que a rotina criaria, sem criar tarefas.

**Descobertas** pesquisa na web uma vez por semana algo que possa mudar suas ações: um subsídio ou prazo adequado ao seu trabalho, uma regra que afete um projeto ou uma ferramenta melhor para resolver um problema nas suas tarefas. A rotina usa informações dos seus projetos, das tarefas que ficaram abertas por dias, do que aprendeu sobre você e dos seus interesses no resumo. É comum não encontrar nada. Nesse caso, nenhuma tarefa é criada.

Trabalho e Pessoal são analisados separadamente. Cada descoberta vira uma tarefa discreta nessa área, com uma breve explicação e links para as fontes. A rotina nunca pesquisa a mesma coisa duas vezes na mesma semana nem mostra a mesma página duas vezes. **Não precisa**, com um motivo, ajuda a orientar a rotina. Duas descobertas sobre o mesmo assunto fazem com que ela pare de buscá-lo. **Fazer** em uma descoberta apenas lê e prepara um rascunho. Para se inscrever ou enviar algo, ela espera sua autorização.

As buscas enviam apenas palavras simples em inglês, palavras dos tópicos do seu resumo e o ano atual ou o próximo, como “small software firm innovation grant”. Todo o resto é omitido: nomes de pessoas, empresas, projetos e lugares, domínios de e-mail, números e endereços. As instruções alteradas orientam o que a rotina pesquisa, mas ela continua usando o próprio código. Essas instruções nunca mudam o que uma busca pode enviar.

As buscas usam o serviço de pesquisa na web que sua Machine já tem. Cada execução tem um limite de buscas e de uso da IA e para quando o atinge.

Enquanto a rotina de um modelo mantiver as instruções do modelo, ela será executada com o próprio código, sem usar seu plano de IA. Limpeza de spam primeiro lista em código os novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra algum. Manter contato pergunta apenas sobre uma ou duas pessoas selecionadas. Um novo nome mantém esse comportamento. Depois que você mudar as instruções, a rotina será executada como qualquer outra, com base no que você escreveu.

Limpeza de newsletters e Limpeza de spam continuam criando a mesma tarefa, com uma opção por e-mail. Uma rotina Aniversários editada mostra o resultado e, no máximo, um rascunho, em vez de uma tarefa por pessoa. **Voltar ao modelo**, em **Editar**, restaura as instruções do modelo.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e coloca o resultado na página Rotinas. Cada resultado mostra **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma execução que não funcionou, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como X no navegador. Elas não enviam, respondem, publicam nem alteram nada. Abrem páginas encontradas no que leram ou em uma busca, endereços simples de páginas e sites conhecidos, nunca um endereço inventado para transportar o que leram. Só um modelo altera e-mails, e apenas o que você confirmar na tarefa correspondente.

Quando o trabalho de uma rotina termina com uma publicação ou mensagem, ela faz tudo até essa etapa e mostra o rascunho, como **Publicaria no X:**. Depois de uma execução real, o resultado aparece em uma tarefa para você aprovar. Um teste mostra apenas o resultado.

O nome da rotina indica o assunto e onde o resultado será publicado. **Da sua rotina**, abaixo do nome, abre a rotina. O botão descreve a etapa, como **Preparar publicação**: isso prepara o conteúdo, mas não publica nada. Você publica a partir do resultado. Se a The Machine não puder publicar por você, o botão abre a página onde você pode fazer isso.

A tarefa começa na área da conta usada para enviá-la, como Trabalho para a conta da sua empresa no X. Assim, ela nunca pede para mudar de área.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, escolhidas de acordo com o que a rotina faz. Só as habilidades pertinentes são lidas por inteiro. O resultado lista as habilidades em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar nada.

Suas rotinas ficam em **Suas rotinas**, abaixo de qualquer sugestão. Resultados longos são recolhidos e exibidos como uma prévia curta. **Mostrar mais** ou um toque no resultado abre o texto completo.

Cada execução conhece o resultado anterior e pode indicar o que mudou desde então.

Depois de uma boa execução, sua Machine pode criar uma receita para si mesma para repetir leituras que sejam iguais toda vez, como quais e-mails ou alterações do GitHub verificar. Nas próximas execuções, ela lê esses dados primeiro, usando código simples. A IA seleciona apenas o que importa e escreve o resultado, com menos tokens. Uma receita só lê. Se parar de funcionar, a execução faz a leitura por conta própria e a corrige. A receita aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias sem execução

Se sua Machine estiver desligada ou ocupada, as execuções perdidas não se acumulam: apenas a mais recente é executada, uma vez. Cada data gera uma única execução, mesmo depois de reiniciar.

As rotinas são executadas uma por vez e aguardam quando há pouco uso disponível no seu plano de IA, como qualquer tarefa em segundo plano. **Rodar agora** inicia a rotina imediatamente, antes das execuções agendadas. O resultado aparece no cartão quando estiver pronto. Se uma execução travar ou não puder começar naquele dia, ela aparecerá como não concluída, e a próxima execução tentará de novo.

## Alterar ou parar uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** permite mudar o nome e o que ela faz. O horário de execução e os resultados anteriores são mantidos. **Mudar quando** permite definir uma nova frequência com suas próprias palavras, como "todos os dias úteis às 8h". Ambas as opções têm **Salvar** e **Cancelar**. No computador, Esc ou um clique fora também cancela.

Em **Editar**, **Testar** executa uma vez as novas instruções e mostra o resultado ali. A rotina permanece como está até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas. O que deixaram de fazer durante a pausa não será executado depois. **Parar** encerra a rotina permanentemente.

É possível ter até 20 rotinas, incluindo as pausadas. Pare uma rotina para adicionar outra.

Quando você usa **Pedir mudanças** na tarefa de uma rotina ou escreve no chat dela, e sua observação vale para todas as execuções, como "nunca use emojis", a tarefa oferece **Mudar também a rotina**, na própria tarefa e no chat, abaixo da resposta. A opção mostra o que será alterado nas instruções da rotina, que só muda quando você toca em **Mudar**. **Deixar como está** mantém tudo. Se o ajuste for apenas para aquele rascunho, a opção não aparece.

## Avançado: etapas de script

Não precisa de script: diga com suas próprias palavras o que uma rotina deve fazer e sua Machine cuida do resto.

Usuários experientes também podem executar comandos próprios na sua Machine: no menu ⋯, escolha **Avançado: etapas de script**. **Editar** só mostra os comandos depois que a rotina tiver algum. **Buscar dados** executa um comando primeiro, na pasta dele (sua pasta pessoal, se o campo estiver vazio), pelo tempo definido, até o limite de segundos. O resultado impresso é enviado à execução para ser processado. Se você não escrever nenhuma instrução, o resultado impresso será o próprio resultado da rotina.

**Verificação** recebe o resultado como entrada depois da execução. Se o comando terminar com erro, a execução mostrará **Não funcionou** e a mensagem da verificação. Se um comando Buscar dados falhar, o resultado será o mesmo.

Cada comando deve estar em uma única linha e é executado sem um shell: não use pipes nem variáveis. As etapas de script são suas e só podem ser configuradas no seu painel. Um teste ou uma execução de **Testar** também executa Buscar dados e informa isso. Mesmo assim, nada é enviado nem salvo. Uma rotina nunca envia nada, então as etapas de script devem apenas ler.

## Dos seus jobs do OpenClaw

Se você já criou jobs agendados no OpenClaw, sua Machine os lê, sem alterá-los, e oferece os que podem virar rotinas em **Sugerido**. Cada job foi executado uma vez para que você veja um resultado real.

A rotina mantém as correções feitas no job e remove o que ele enviou ou publicou. Se o job executou um script ou leu dados coletados por um script, esses dados são incluídos em Buscar dados. **Adicionar** transforma o job em uma rotina. **Não, obrigado** impede que você receba outra oferta sobre esse job. Se o job lembrava você de fazer algo, ele aparece em Tarefas como uma oferta de tarefa recorrente.

Antes de adicionar uma sugestão, use **Editar** e **Mudar quando**, no menu ⋯, para alterá-la como qualquer rotina. **Rodar de novo** executa o job agora, com as instruções atuais, para ver resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. A rotina só lê, é executada uma vez por toque e substitui o resultado anterior pelo novo.

Você pode ter no máximo três sugestões aguardando ao mesmo tempo. Depois de uma semana de boas execuções, a rotina pergunta **Desativar o antigo job do OpenClaw?**. Ela só desativa o job quando você toca em **Desativar**. Você pode reativá-lo no OpenClaw. **Manter** deixa os dois em execução.

## Com base no que você faz

Sua Machine também identifica tarefas que você faz com frequência e as oferece como rotinas em **Sugerido**, mesmo sem OpenClaw. Ela procura:

- o mesmo pedido três vezes ou mais seguidas, como "resuma os chamados de suporte em aberto" toda segunda-feira;
- um e-mail que você envia com frequência, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um a um para a mesma pessoa, como e-mails da escola e de atividades para seu parceiro ou parceira. Um resumo semanal poupa você de encaminhar cada um;
- a mesma solicitação à qual você responde com frequência, como uma aprovação mensal para a mesma pessoa.

Cada sugestão explica o que identificou, como "Solicitado 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e é executada uma vez para você ver um resultado real. Pense em um resumo da equipe, uma preparação antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um panorama dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere o que é específico para você e claramente útil: um resumo de notícias apenas das suas próprias newsletters, nunca um genérico. Se nada se encaixar, nenhuma sugestão será criada.

Ela verifica no máximo uma vez por dia e adiciona no máximo uma nova sugestão por semana, sem enviar notificações. **Não, obrigado** impede que aquela sugestão apareça novamente. Os encaminhamentos e as respostas permanecem na conta de onde foram enviados, então Trabalho e Pessoal não se misturam. Tudo permanece na sua Machine. Uma tarefa que você conclui com frequência aparece como uma oferta de tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é um trabalho que sua Machine faz sozinha e mostra para você. Use uma tarefa recorrente para "pagar o aluguel no dia primeiro" e uma rotina para "toda sexta-feira, me diga quais oportunidades pararam de avançar".
