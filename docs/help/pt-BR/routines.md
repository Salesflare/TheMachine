---
title: Rotinas
area: cards
summary: Tarefas que sua Machine faz sozinha, em uma frequência definida, como um resumo das negociações em aberto toda segunda-feira. Ela só lê.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: 15a344985cbd3f80
---
## Criar uma rotina

Abra **Rotinas** na barra lateral e diga, em uma linha, o que ela deve fazer e quando: "toda segunda-feira às 9h, faça um resumo das minhas negociações em aberto" ou "todas as manhãs dos dias úteis, liste os e-mails que ainda preciso responder". Depois, toque em **Adicionar**.

Sem um horário, ela roda às 8h. O horário segue o relógio da sua Machine. Na primeira execução, ela recebe um nome curto.

Ao tocar em **Adicionar**, primeiro você testa a rotina e vê o resultado antes de mantê-la. Nada é enviado nem salvo. Depois, **Adicionar** mantém a rotina funcionando no ritmo definido, **Mudar** testa outras palavras ou um novo nome, e **Cancelar** exclui a rotina.

## Modelos

Em **Modelos**, no fim de Rotinas, **Adicionar** ativa uma rotina pronta. Ela roda uma vez na hora e depois todas as manhãs às 7h30 (Limpeza de spam roda a cada hora, Achados de usados a cada 3 horas e Assinaturas e testes uma vez por mês). O cartão mostra as palavras usadas, como em qualquer rotina, e **Editar** permite mudar o texto ou o nome.

Quando chegam muitas newsletters e a Limpeza de newsletters está desativada (25 ou mais em uma semana, de pelo menos 5 remetentes), uma mensagem acima das tarefas informa quantas chegaram e o que a rotina faria, com as opções **Ativar** e **Não, obrigado**.

A Limpeza de spam é oferecida da mesma forma quando você moveu manualmente 5 ou mais e-mails para spam em uma semana. **Ativar** adiciona a rotina, como **Adicionar** faz aqui. **Não, obrigado** significa que ela não será oferecida de novo, e isso também vale para um modelo que você já tinha.

**Limpeza de newsletters** cria uma tarefa por área (trabalho e pessoal) com as newsletters do último dia. Cada uma tem as opções **Manter** ou **Cancelar inscrição**. Para cancelar a inscrição, a rotina usa o link de cancelamento com um clique da lista ou envia uma mensagem de cancelamento do seu endereço, se o envio estiver ativado. Caso contrário, The Machine cancela a inscrição na página da lista, usando o próprio navegador. Você precisa fazer qualquer login, captcha ou seleção nessa página. A tarefa explica o motivo e mostra **Abrir página de cancelamento**.

Se você só quer evitar tarefas sobre uma lista, mas continuar recebendo os e-mails dela, diga "Nenhum e-mail desta lista precisa virar tarefa" no chat de um deles.

Recibos, pedidos e avisos de pagamento ficam de fora. E-mails recebidos por um endereço de grupo, como um Google Group, aparecem em nome de quem os enviou e nunca cancelam sua inscrição no grupo. Se o remetente não tiver uma opção própria para cancelar a inscrição, a tarefa mostra **Cancelar manualmente**.

**Limpeza de spam** cria uma tarefa por área com e-mails de remetentes desconhecidos que parecem spam. Cada um tem as opções **Spam** ou **Não é spam**. No Outlook, o spam é movido para a pasta Lixo eletrônico. No Gmail, é marcado como spam. A rotina verifica a cada hora, então geralmente o spam aparece antes de você chegar até ele. Enquanto a tarefa estiver aberta, novos e-mails de spam são adicionados a ela.

Uma conta do Gmail conectada com acesso somente para leitura, como em uma Machine hospedada, não pode mover e-mails para spam. Nesse caso, **Spam** mostra um link para marcar o e-mail no Gmail, e The Machine memoriza o remetente como spam. Se nenhuma conta de e-mail estiver conectada, o modelo mostra **Conectar e-mail** no lugar de **Adicionar**.

Um remetente é desconhecido se você nunca escreveu para ele. Um "Re:" só conta como conversa em uma conversa na qual você escreveu. E-mails recebidos por um endereço de grupo, como um Google Group, contam como sendo de quem os enviou, nunca do grupo.

Se você marcou um remetente como **Não é spam**, a rotina não pergunta de novo sobre ele nessa caixa de entrada. Quando um remetente que você marcou como spam, na tarefa ou na caixa de entrada, consegue enviar outro e-mail para essa caixa, ele aparece na próxima tarefa como **Já marcado como spam**, com **Spam** selecionado. Basta tocar uma vez para confirmar.

**Spam** move apenas aquele e-mail, nunca o restante da conversa. E-mails de grupos ou listas de e-mails são avaliados do zero a cada vez. Os e-mails que você mesmo moveu para spam também ajudam a rotina a encontrar mensagens parecidas.

Nada muda até você confirmar na tarefa. Toque no remetente para ler o e-mail antes: ele continua como não lido, e nada muda. Na Limpeza de spam, as imagens da web não carregam, então o remetente não consegue ver que o e-mail foi aberto. A rotina não pergunta de novo sobre remetentes que você já avaliou. Se não houver newsletters ou spam em um dia, nenhuma tarefa será criada. Essas tarefas nunca enviam notificações.

Quando você tiver decidido sobre todos os remetentes, a tarefa informa que foi concluída e mostra **Marcar como feita**.

**Resumo diário** seleciona, uma vez por dia, os poucos conteúdos de newsletters que valem seu tempo e reúne tudo em uma tarefa. Cada item explica em uma linha por que é relevante para você. Toque nele para ler o e-mail ou use **Abrir no seu e-mail**. A rotina inclui apenas newsletters, nunca e-mails de pessoas, recibos ou remetentes dos quais você cancelou a inscrição, e nunca conteúdo que você já leu. Se nada chamar a atenção, nenhuma tarefa será criada.

A rotina aprende o que importa para você com base no que abre, marca com estrela ou arquiva sem ler, e nas opções **Mais assim** e **Menos assim** de cada sugestão. Os assuntos selecionados aparecem no cartão da rotina, em **Mais de** e **Menos de**. Remova um assunto com × ou adicione o seu. Os assuntos tracejados foram aprendidos pela rotina. Um novo resumo substitui o que estiver aberto e nunca envia uma notificação.

A rotina lê apenas o remetente, o assunto e o começo de cada newsletter nova, e faz uma pergunta curta sobre elas à sua IA, com um limite diário para manter o custo baixo. **Mudar quando** altera o horário. Depois que você muda o texto, ela roda como qualquer rotina, com base no que você escreveu.

**Aniversários** cria uma tarefa para cada pessoa próxima cujo aniversário é hoje: pessoas com quem você mesmo conversa, como amigos, familiares e contatos frequentes. Cada tarefa inclui uma saudação curta, preparada no canal em que vocês costumam conversar, como o chat de WhatsApp ou uma conversa por e-mail, no idioma da pessoa. Ela só é enviada quando você a envia. Se não houver aniversários em um dia, nenhuma tarefa será criada.

Os aniversários vêm dos seus calendários (eventos de aniversário e o calendário Birthdays do Google, lidos todas as manhãs mesmo quando não estão sincronizados, e o calendário Birthdays do Outlook), dos contatos do Google em uma Machine auto-hospedada e de um campo de data chamado Birthday para uma pessoa no Graph. Se nenhuma dessas fontes tiver um aniversário, o resultado mostra **Ainda não há informações de aniversário** e explica como adicionar algumas.

**Importar aniversários do Facebook**: quando Aniversários estiver ativada, uma tarefa oferecerá a leitura da página de aniversários do Facebook. Toque em **Importar** e The Machine abrirá a página no próprio navegador, rolará até carregar todos os meses e lerá o nome e o aniversário de cada amizade. Ela informa quantos encontrou e quais correspondem a pessoas do seu Graph pelo nome e sobrenome. Nomes que pertencem a mais de uma pessoa são ignorados e listados.

Só **Salvar** mantém as informações, na página de cada pessoa: o aniversário e a foto de perfil do Facebook, caso ela ainda não tenha uma foto. Um aniversário ou uma foto que você definir nessa página serão mantidos, e uma foto que a pessoa já tenha nunca será substituída. Nada é escrito no Facebook.

A rotina nunca lê os aniversários de novo por conta própria. Para isso, toque em **Importar de novo** na tarefa. O navegador precisa estar conectado ao Facebook. Se não estiver, toque em **Entrar no Facebook** na tarefa e entre por lá. Depois que você entrar, a rotina lerá a página automaticamente. The Machine nunca entra na sua conta por você.

As amizades que não correspondem a ninguém do seu Graph são contabilizadas, com alguns nomes. **Adicionar … como contatos pessoais** adiciona todas de uma vez, inclusive depois de tocar em Salvar. Cada contato é criado com nome e aniversário, e nunca é compartilhado com um Fleet de Trabalho. Um nome que alguém no seu Graph já tem, ou que alguém que você excluiu permanentemente tinha, é ignorado. Os lembretes de aniversário continuam sendo criados apenas para pessoas com quem você conversa.

**Desfazer** na tarefa remove exatamente essas pessoas, inclusive depois de tocar em **Importar de novo**.

**Assinaturas e testes** lê recibos, faturas e avisos de renovação uma vez por mês e reúne suas assinaturas em uma tarefa: o custo de cada uma, a próxima data de cobrança e um aviso quando um teste termina ou o preço aumenta. A rotina só lista assinaturas que identificou com certeza. Se não encontrar nenhuma, não cria uma tarefa.

Escolha **Manter** ou **Cancelar** para cada assinatura. A rotina não pergunta de novo sobre as que você mantiver, a menos que o preço mude. **Cancelar** mostra a página de cancelamento ou prepara uma mensagem pedindo o cancelamento. A mensagem só é enviada quando você a envia. Entre as execuções mensais, a rotina verifica tudo diariamente e cria uma tarefa quando um teste termina ou uma renovação é cobrada nos próximos 7 dias.

Para concluir uma ação no site, como mudar para um plano gratuito, peça isso no chat da tarefa. Seu pedido vale como autorização: The Machine faz a alteração no próprio navegador, e qualquer coisa além do que você pediu aguarda sua confirmação (veja [Fazer](do-it.md)).

**Manter contato** lembra você de vez em quando de falar com alguém próximo, mas só quando há um motivo real. No cartão da rotina, escolha quem incluir em uma lista curta de pessoas com quem você mesmo conversa há meses, nos dois sentidos. Remova alguém com ×.

O lembrete só aparece quando faz muito mais tempo que o normal desde a última conversa e há algo específico para dizer: uma notícia que a pessoa compartilhou, inclusive no resumo da página dela, uma promessa ainda em aberto ou uma mensagem que você nunca respondeu.

Se uma notícia tiver uma data futura, como uma mudança no mês que vem, a rotina verifica de novo logo depois desse dia, junto com as mensagens mais recentes da pessoa. Ela cria uma tarefa com o motivo e uma mensagem curta, preparada no canal em que vocês costumam conversar, no idioma da pessoa. A mensagem só é enviada quando você a envia. Se não houver nada a dizer, nenhuma tarefa será criada.

A rotina envia no máximo dois lembretes por semana e um por pessoa por mês, e não envia nenhum para alguém com quem você conversou recentemente. **Não precisa** em um lembrete faz a rotina esperar mais tempo antes de lembrar você daquela pessoa. A cada vez, a espera aumenta.

A rotina nunca envia notificações e continua sendo Pessoal: nunca é compartilhada com um Fleet de Trabalho, nunca se baseia em informações de trabalho (o que chegou às suas contas de trabalho ou uma promessa ou fato sobre o trabalho) e, quando possível, prepara a mensagem em uma conversa fora do trabalho.

**Achados de usados** monitora uma busca em um site de produtos usados, como Marktplaats, Vinted, eBay ou Facebook Marketplace. Faça uma busca com os filtros desejados, copie o endereço dos resultados e cole-o depois de tocar em **Adicionar**. Se quiser, inclua filtros com suas próprias palavras, como "até 300, a menos de 30 km, sem ‘para peças’". Cada busca é uma rotina separada, então adicione outra para fazer uma nova busca.

A cada 3 horas, a rotina abre a busca no próprio navegador da The Machine e procura anúncios que ainda não viu. Primeiro, ela verifica o preço, a distância e os termos que você excluiu, usando código simples.

A rotina abre cada novo anúncio que passou pelos filtros. Sua IA avalia o estado do produto pela foto e pela descrição, e o vendedor pelas avaliações, nota e tempo de existência da conta. Os anúncios que parecem bons aparecem em uma tarefa, cada um com foto, título, preço e uma avaliação em uma linha. Toque em um anúncio para abri-lo no navegador da The Machine.

Enquanto a tarefa estiver aberta, novos achados são adicionados no topo, o número de itens aumenta e você recebe outra notificação, porque boas ofertas acabam rápido. Marque a tarefa como feita e o próximo achado começará uma nova. Uma execução sem bons resultados não altera nada.

A rotina é cuidadosa e econômica: lê a busca uma vez por execução, abre no máximo 6 anúncios por execução, com uma pausa entre eles, e verifica no máximo 40 anúncios por dia em todas as suas buscas. Cada verificação é uma pergunta curta à sua IA, com uma foto. Na primeira execução, a rotina verifica alguns dos anúncios mais recentes e marca os demais como vistos. Assim, nas próximas execuções, ela mostra apenas as novidades.

Se o site pedir que você entre na sua conta, mostrar um teste para confirmar que você é uma pessoa ou impedir a leitura, uma tarefa explicará o que aconteceu e mostrará **Abrir** para ver a página no navegador da The Machine. Entre na sua conta ou resolva o teste por lá. Na próxima execução, a rotina tentará ler a página de novo. The Machine nunca entra na sua conta nem resolve testes por você, e nunca contata vendedores, dá lances ou compra.

**Alterar busca** no cartão da rotina permite inserir outro endereço ou filtros. **Mudar quando** permite escolher outra frequência, como "a cada 6 horas".

**Recompras** lê as confirmações de pedidos de lojas on-line que chegam por e-mail e identifica o que você compra com frequência, como café, ração ou vitaminas. Quando é provável que você precise comprar o item de novo, a rotina cria uma tarefa com o item, a loja, o último preço e a data da última compra. **Abrir na loja** leva você à página do produto para comprá-lo. Nada é comprado por você.

A rotina precisa encontrar pelo menos três pedidos do mesmo item em intervalos regulares. Por isso, uma compra isolada ou um intervalo fora do comum não cria uma tarefa. Por enquanto, ela lê e-mails de lojas que usam Shopify. Sua IA lê apenas novos e-mails de pedido dessas lojas, com uma pergunta curta por execução. Essas tarefas nunca enviam notificações, e fazer outro pedido do item fecha a tarefa aberta.

Enquanto uma rotina de modelo mantiver o texto original, ela roda com o próprio código, sem usar seu plano de IA. A Limpeza de spam, por exemplo, primeiro lista em código novos e-mails de remetentes desconhecidos e só faz uma pergunta curta à sua IA quando encontra algum. Manter contato só pergunta sobre uma ou duas pessoas selecionadas. Um novo nome não muda isso. Depois que você muda o texto, a rotina roda como qualquer outra, com base no que você escreveu.

A Limpeza de newsletters e a Limpeza de spam continuam criando a mesma tarefa, com uma opção para cada e-mail. Uma rotina de Aniversários editada mostra o resultado e no máximo um rascunho, em vez de criar uma tarefa por pessoa. **Voltar ao modelo**, em **Editar**, restaura o texto original.

## O que uma rotina faz

No horário definido, sua Machine lê o que precisa, como suas mensagens, reuniões e o Graph, e mostra o resultado na página Rotinas. Cada resultado informa **Para revisar**, **Nada de novo** (com o motivo) ou **Não funcionou** (com o motivo). Uma execução que termina sem resultado conta como uma execução que não funcionou, nunca como concluída.

As rotinas só leem: suas mensagens, páginas da web, GitHub e sites como o X no navegador. Elas não enviam mensagens, respondem, publicam nem alteram nada. Elas abrem páginas encontradas no conteúdo lido ou em uma busca, endereços simples de páginas e sites conhecidos. Nunca abrem um endereço inventado para transmitir o que leram. Só um modelo altera e-mails, e apenas o que você confirmar na tarefa.

Quando a rotina termina em uma publicação ou mensagem, ela faz tudo até essa etapa e mostra o rascunho, como **Publicaria no X:**. Depois de uma execução real, o rascunho vira uma tarefa para você aprovar. Uma execução de teste apenas o mostra.

O nome da tarefa diz do que se trata e para onde vai. **Da sua rotina**, logo abaixo, abre a rotina. O botão indica a etapa, como **Preparar publicação**: isso deixa a publicação pronta, mas não publica nada. Você publica a partir do resultado. Se The Machine não puder publicar por você, o botão abre a página em que você pode fazer isso.

A tarefa começa na área da conta de onde será enviada, como Trabalho para a conta da sua empresa no X. Assim, ela nunca pede que você a mova.

Uma execução pode seguir suas [habilidades](skills.md) ativadas, selecionadas de acordo com o que a rotina faz. Apenas as que se aplicam são lidas por completo. O resultado lista essas habilidades em **Usadas:**. Uma habilidade nunca faz uma rotina enviar ou alterar nada.

Suas rotinas ficam em **Suas rotinas**, abaixo das sugestões, se houver. Resultados longos são recolhidos e mostram uma prévia curta. Toque em **Mostrar mais** ou no resultado para abri-lo.

Cada execução conhece o resultado anterior e pode dizer o que mudou desde então.

Depois de uma execução bem-sucedida, sua Machine pode criar uma receita para fazer a mesma leitura toda vez, como verificar certos e-mails ou mudanças no GitHub. Nas próximas execuções, ela faz essas leituras primeiro, usando código simples. Depois, a IA seleciona o que importa e escreve o resultado, com menos tokens. A receita só lê. Se parar de funcionar, a rotina faz a leitura por conta própria e corrige a receita. Ela aparece em **Avançado: etapas de script**, no menu ⋯.

## Dias perdidos

Se sua Machine estiver desligada ou ocupada, uma execução perdida não fica acumulada. A rotina roda apenas a mais recente, uma vez. Cada data tem no máximo uma execução, mesmo depois de uma reinicialização.

As rotinas rodam uma de cada vez e aguardam quando o uso do seu plano de IA está baixo, como todo trabalho em segundo plano. **Rodar agora** inicia a rotina imediatamente. Quando o resultado estiver pronto, ele aparecerá no cartão.

## Alterar ou parar uma rotina

Essas opções ficam no menu ⋯ da rotina. **Editar** altera o nome e o que ela faz. O horário e os resultados anteriores são mantidos. **Mudar quando** define outra frequência com suas próprias palavras, como "todos os dias úteis às 8h". As duas opções têm **Salvar** e **Cancelar**. No computador, Esc ou um clique fora também cancela.

Em **Editar**, **Testar** executa uma vez com o novo texto e mostra o resultado ali. A rotina permanece como estava até você tocar em **Salvar**.

**Pausar** interrompe as execuções até você tocar em **Retomar** no cartão da rotina. Rotinas pausadas ficam em **Pausado**, abaixo das suas rotinas, e nada do que deixou de ser executado durante a pausa roda depois. **Parar** encerra uma rotina de vez.

Você pode ter até 20 rotinas, incluindo as pausadas. Pare uma rotina para adicionar outra.

Quando você usa **Pedir mudanças** em uma tarefa da rotina ou escreve no chat dela, e sua observação vale para todas as execuções, como "nunca use emoji", a tarefa oferece **Mudar também a rotina**. A opção aparece na tarefa e no chat, abaixo da resposta. Ela mostra o que mudaria no texto da rotina, que só é alterado quando você toca em **Mudar**. **Deixar como está** mantém tudo igual. Uma correção que vale apenas para aquele rascunho não oferece essa opção.

## Avançado: etapas de script

Você não precisa de scripts: diga com suas próprias palavras o que a rotina deve fazer e sua Machine cuida do resto.

Para quem tem mais experiência, uma rotina também pode executar comandos próprios na sua Machine. No menu ⋯, selecione **Avançado: etapas de script**. **Editar** só mostra as etapas quando a rotina já tem alguma. **Buscar dados** executa primeiro um comando, na pasta definida (sua pasta pessoal, se o campo estiver vazio), por até o número de segundos indicado. O que o comando exibe é enviado à execução para ser usado. Se você não escrever instruções, o que ele exibir será o resultado.

**Verificação** recebe o resultado como entrada depois da execução. Se terminar com um erro, a execução mostra **Não funcionou** e o que a verificação informou. Um comando de Buscar dados que falhar também mostra essa mensagem.

Cada comando deve estar em uma linha e é executado sem um shell: não use pipes nem variáveis. As etapas de script são suas e só podem ser configuradas no seu painel. Uma execução de teste e **Testar** também executam Buscar dados e avisam você. Elas continuam sem enviar nem guardar nada. Uma rotina nunca envia nada, então uma etapa de script só deve ler.

## De jobs do OpenClaw

Se você criou jobs agendados no OpenClaw, sua Machine os lê, mas nunca os altera, e oferece como rotinas, em **Sugerido**, os que se encaixam. Cada sugestão já foi executada uma vez, então você vê um resultado real.

A rotina mantém as correções que você fez no job e exclui o que ele enviou ou publicou. Se o job executava um script ou lia informações coletadas por um job de script, essas informações são incluídas como Buscar dados. **Adicionar** cria uma rotina. **Não, obrigado** significa que a rotina não perguntará de novo sobre aquele job. Um job que lembrava você de fazer algo aparece em Tarefas como uma sugestão de tarefa recorrente.

Antes de adicionar uma sugestão, use **Editar** e **Mudar quando**, no menu ⋯, para alterá-la como qualquer rotina. **Rodar de novo** executa a rotina agora com o texto atual, para mostrar resultados mais recentes, por exemplo, depois de um fim de semana tranquilo. Ela só lê, roda uma vez por toque e substitui o resultado anterior pelo novo.

No máximo três sugestões podem ficar pendentes ao mesmo tempo. Depois de uma semana de execuções bem-sucedidas, a rotina pergunta **Desativar o antigo job do OpenClaw?**. O job só é desativado quando você toca em **Desativar**. Você pode ativá-lo de novo no OpenClaw. **Manter** mantém os dois em execução.

## Com base no que você faz

Sua Machine também percebe tarefas que você faz com frequência e oferece sugestões de rotinas em **Sugerido**, mesmo sem OpenClaw. Ela procura por:

- o mesmo pedido três vezes seguidas ou mais, como "faça um resumo dos chamados de suporte em aberto" toda segunda-feira;
- um e-mail enviado com frequência, como um relatório semanal para sua equipe;
- newsletters e e-mails de atualização que chegam toda semana;
- um canal movimentado do Slack em que outras pessoas escrevem toda semana;
- e-mails que você encaminha um por um para a mesma pessoa, como mensagens da escola e do clube encaminhadas para seu par: um resumo semanal poupa o trabalho de encaminhá-las;
- o mesmo pedido ao qual você responde com frequência, como uma aprovação mensal para a mesma pessoa.

Cada sugestão explica o que a rotina identificou, como "Pedido 4 vezes seguidas" ou "6 e-mails encaminhados para Sam em 3 semanas", e já foi executada uma vez para você ver um resultado real. Pense em um resumo da equipe, um briefing antes de uma reunião semanal, um resumo de suporte ou desenvolvimento, um acompanhamento dos seus números ou um resumo das newsletters que você recebe.

A rotina só sugere algo específico para você e claramente útil. Por exemplo, um resumo de notícias inclui apenas suas próprias newsletters, nunca um resumo genérico. Se nada se encaixar, nenhuma sugestão será criada.

A rotina verifica isso no máximo uma vez por dia e traz no máximo uma nova sugestão por semana, sem enviar notificações. **Não, obrigado** impede que a mesma sugestão apareça de novo. Encaminhamentos e respostas continuam na conta de onde foram enviados, então Trabalho e Pessoal não se misturam. Tudo fica na sua Machine. Uma tarefa que você conclui com frequência aparece como sugestão de tarefa recorrente.

## Rotinas e tarefas recorrentes

Uma [tarefa recorrente](recurring.md) lembra você de fazer algo. Uma rotina é um trabalho que sua Machine faz e mostra para você. Use uma tarefa recorrente para "pagar o aluguel no dia primeiro" e uma rotina para "toda sexta-feira, me avisar quais negociações esfriaram".
