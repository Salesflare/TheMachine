---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: c357b2e294980c62
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem o seu trabalho e como você entrou na conta, por exemplo, com o ChatGPT. A linha de cada modelo informa para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um só modelo faz tudo. Se o modelo escolhido não estiver incluído no seu plano do ChatGPT ou Claude, o próximo modelo mais simples disponível no seu plano faz o trabalho, e a linha informa qual é.

O Claude Opus 5.6 exige que a Anthropic retenha seus dados por [pelo menos 30 dias](https://support.claude.com/en/articles/15425695). Se sua organização não permite isso, o Claude Opus 5.5 faz o trabalho.

As IAs com que você conversa, como o Claude ou o ChatGPT conectado à sua Machine, são independentes: adicionar, trocar ou remover uma delas não muda nada aqui. Consulte [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## Escolha sua IA

Em uma Machine hospedada, você escolhe sua IA em uma única janela. **Escolha sua IA**, **Trocar sua IA** e **Conecte seu próprio modelo** abrem essa janela.

- **IA incluída**: modelos menores, sem precisar entrar em uma conta. Toque em **Usar**.
- **ChatGPT** ou **Claude**: toque em **Entrar** e siga as etapas. Já entrou na conta? Toque em **Usar**.
- **Usar uma chave de API**: escolha o serviço, cole a chave e toque em **Conectar**.

Sua Machine faz uma pergunta rápida à nova IA primeiro. A IA atual continua funcionando até a nova responder. Se ela não responder, nada muda, e a janela informa o motivo. Você pode fechar a janela enquanto isso: a troca acontece automaticamente.

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria** e trocar de opção quando quiser. A IA incluída não exige que você entre em uma conta e usa modelos menores, adequados para o dia a dia: os rascunhos usam o GPT-6.1 Terra e todo o resto, o GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. **IA** mostra qual delas está fazendo o trabalho. Enquanto a IA incluída estiver em uso, uma barra indica quanto do uso deste mês já foi consumido e quando o limite será redefinido.

A barra fica cheia quando o que resta do mês não é suficiente para a próxima solicitação.

Com a IA incluída, menos tarefas ficam preparadas com antecedência, em um ritmo que evita que o limite do mês acabe.

**Sua própria** usa o acesso à sua conta do ChatGPT, Claude ou de outra IA. **Conecte seu próprio modelo** permite entrar na conta ali mesmo ou colar uma chave de API. Até conectar uma IA própria, **IA** informa isso e a IA incluída continua funcionando. Quando o uso mensal da IA incluída acabar e você ainda não tiver uma IA própria, **Conecte seu próprio modelo** também aparecerá ali.

Se você mudar para a IA incluída depois de atingir o limite do seu plano, o trabalho continua na hora: os limites do seu plano não se aplicam à IA incluída.

Sua IA própria só assume o trabalho depois de responder a uma mensagem de teste. Se ela não responder, a IA incluída continua funcionando, e **IA** informa o motivo, por exemplo: "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** pede que sua IA própria tente mais uma vez.

Se uma Machine hospedada ficar sem uma IA funcionando, por exemplo, porque você não concluiu o acesso ao ChatGPT ou Claude, uma mensagem aparece no topo de **Tarefas**: **Entrar de novo** permite entrar ali mesmo, e **Usar a IA incluída** coloca o trabalho em andamento com um toque.

Em uma Machine hospedada com acesso ao ChatGPT, o modelo principal é o GPT-6.2 Sol: ele responde mais rápido que o GPT-6.1 Sol pelo mesmo preço.

Se o acesso ao ChatGPT expirar, **Precisa de você** informa isso. Se você já tiver usado a IA incluída nesta Machine, ela fará o trabalho até você entrar de novo.

Durante o horário de trabalho, sua Machine também avisa você uma vez por notificação no celular, pelo Telegram e por e-mail, de acordo com suas configurações. Se você continuar sem entrar três dias depois, receberá mais um e-mail informando quantas mensagens estão aguardando. **Entrar de novo** abre o painel com o acesso pronto para você, e retoma o trabalho em segundo plano. O mesmo aviso vale para o acesso a outros modelos.

Quando a The Machine renova por conta própria seu acesso ao ChatGPT, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em andamento. Se a linha informar que a renovação não está funcionando ou continuar falhando, seu acesso continua válido e a equipe fica sabendo.

Em uma Machine hospedada, o acesso ao Claude dura cerca de um ano. Com `claude auth login`, ele termina cerca de quatro semanas depois de você entrar. Três dias antes, **Precisa de você** informa isso, e você recebe um e-mail. Quando o acesso expirar, você receberá uma notificação e também o e-mail, caso ele ainda não tenha sido enviado. Até você entrar de novo, o trabalho em segundo plano fica pausado.

**Entrar de novo** mostra uma etapa de cada vez: **Abrir o Claude** e, em seguida, colar o código exibido. Sua Machine faz uma pergunta rápida ao Claude e informa se deu certo. Se você parar no meio do processo ou o código for recusado, seu acesso anterior continua como estava.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinar modelos por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Quando o OpenClaw faz parte do trabalho

Isso está em fase de teste em algumas Machines que as pessoas mantêm por conta própria, então talvez a sua ainda não faça isso. Com o OpenClaw ativado, a The Machine faz o próprio trabalho e o OpenClaw ajuda. Quando um tipo de trabalho, como rotinas ou leitura de mensagens novas, falha duas vezes seguidas, o OpenClaw assume por um dia. **Configurações**, **Modelo** informa qual trabalho está sendo feito pelo OpenClaw e quando a The Machine tentará fazê-lo por conta própria novamente: depois de um dia ou na próxima atualização.

Atingir um limite de uso, perder o acesso, ficar sem internet ou você tocar em **Parar** não conta como falha. Se você ativou ou desativou `own_loop` por conta própria em `config.json`, essa configuração continua como você definiu. Consulte [Trabalhar sem o OpenClaw](without-openclaw.md).

## Direto no ChatGPT

Com um plano do ChatGPT, você pode entrar na conta da própria The Machine em **Configurações**, **Modelo**. O que você pedir vai direto para o ChatGPT, então as respostas chegam mais rápido: respostas, perguntas na Busca e na Ajuda e alterações em um rascunho. Isso continua contando para o seu plano do ChatGPT. Esse recurso está disponível nos planos ChatGPT Go, Plus, Pro ou Business, mas não no plano gratuito.

Se sua Machine já usa seu plano do ChatGPT, um cartão em **Tarefas** pode pedir que você entre mais uma vez. Até você fazer isso, tudo continua funcionando como antes. **Depois** oculta o cartão por uma semana, algumas vezes; o botão continua em **Configurações**, **Modelo**.

Depois que você entrar, sua Machine muda para esse acesso automaticamente. Se o seu plano não incluir um modelo escolhido ou se alguém da sua família fizer perguntas à sua Machine, ela continua como estava, e **Configurações**, **Modelo** informa o motivo.

Se o acesso ao ChatGPT expirar, sua Machine volta a funcionar como antes e pede que você entre de novo.

Sua pergunta e as mensagens necessárias para respondê-la são enviadas à OpenAI. O mesmo acontece com o conteúdo que ela lê para revisões, resumos e rascunhos quando **Também para o trabalho que ela faz por conta própria** está ativado. Uma pergunta feita à sua Machine por alguém da sua família nunca usa esse acesso.

A entrada na conta acontece na própria página do ChatGPT. No app da The Machine, no celular ou computador, e no computador em que sua Machine funciona, você volta com a sessão iniciada automaticamente.

Em outro navegador, clique em **Abrir no app da The Machine** e entre por lá. Sem o app, entre ali mesmo: depois de confirmar, aparece uma página que não abre. Copie o endereço dela e cole na janela que está aguardando, em até 30 minutos. Depois disso, entre novamente para receber um novo link. Se o app não abrir, a própria janela mostra estas etapas.

Fechou a janela? **Mostrar**, em **Configurações**, **Modelo**, abre ela de novo.

O acesso fica salvo somente no computador ou servidor em que sua Machine funciona. Depois que você entrar, poderá ver esse acesso e sair da conta em qualquer dispositivo.

Um plano ChatGPT Business exige primeiro uma configuração: um administrador global abre [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e define **Use ChatGPT plan** como **Allowed**. Até isso acontecer, o ChatGPT informa que sua organização restringe o acesso. Você não é o administrador? **Copiar uma mensagem para enviar** mostra o texto para encaminhar. Depois, entre de novo.

Depois que você entrar, **Também para o trabalho que ela faz por conta própria** será uma segunda opção, desativada até você ativá-la: ela vale para revisões, resumos e rascunhos que sua Machine prepara. As mensagens desse trabalho também são enviadas à OpenAI.

**Gerenciar uso** abre as configurações do ChatGPT, onde você vê o uso dos seus apps e pode definir um limite para cada um. Quando aparecer **Limite de uso atingido**, as respostas aguardam até que o ChatGPT tenha limite disponível de novo.

**Sair** encerra o acesso ali e no seu computador. Seu outro acesso ao ChatGPT continua como estava.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para os chats das suas tarefas e para a Ajuda. Você só verá os modelos e níveis disponíveis para o seu acesso.

Quando sair uma versão mais nova de um modelo que já está na sua lista, sua Machine poderá adicioná-la ao seletor. Ela verifica isso todos os dias e após uma atualização ou novo acesso. O modelo atual continua selecionado, e um modelo removido por você continua removido. A IA incluída mantém seus próprios modelos.

Um nível de raciocínio maior dá respostas melhores para perguntas difíceis, mas demora mais e usa mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para mudar o modelo ou o nível de raciocínio só em um chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Selecione a opção de Configurações para seguir as configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência usam modelos próprios.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais dos planos ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será redefinido. Só de consultar essa informação, você não usa seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando o limite de 5 horas chega a cerca de 65%. As verificações de novas mensagens continuam até o limite semanal chegar a cerca de 90%; outros trabalhos usam cerca de um sétimo do limite semanal por dia. Um acesso sem limites, como uma chave de API, nunca é pausado.

Se o GPT Astra for seu modelo principal, o trabalho em segundo plano usa o modelo Sol elegível mais recente da sua lista, do mesmo provedor. Se a lista não tiver nenhum Sol, sua Machine adiciona um quando encontra um modelo elegível. Até lá, ou se você remover o único Sol, o trabalho em segundo plano continua usando seu modelo principal. O Astra não é usado como alternativa para tarefas em segundo plano. Seus chats continuam usando o modelo escolhido.

Com um acesso ao ChatGPT e uma versão do OpenClaw anterior à 2026.11.10, o trabalho em segundo plano usa o GPT-6.1 Sol no lugar do GPT-6.2 Sol, quando permitido. Nessa versão, o GPT-6.2 Sol não reutiliza as instruções salvas em cache, então usa mais do seu plano.

Antes de uma verificação, um modelo menor (GPT-6 Luna com o ChatGPT, Haiku com o Claude) separa newsletters, promoções e avisos de apps que claramente não exigem atenção, para que as verificações usem menos do seu plano. Essas mensagens continuam aparecendo na busca. Mensagens de pessoas, contas, alertas de segurança e códigos de acesso sempre são verificados.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano do ChatGPT, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano começa a desacelerar: quando o limite de 5 horas chega a cerca de 65% ou o semanal chega a 90%. A mensagem informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições disponíveis, nada aparece.

Em uma Machine hospedada, sua Machine consegue ver e usar as redefinições depois que você entra no Codex da sua Machine com a mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção permite entrar no Codex com um código, como no acesso ao ChatGPT.

## Quando um limite é atingido

O topo do painel informa qual limite foi atingido e quando será redefinido. O trabalho aguarda e depois continua de onde parou. Nada se perde. Se seu plano do ChatGPT tiver redefinições disponíveis, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem acesso ao Codex, **Ativar redefinições** permite entrar no Codex primeiro. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da sua primeira consulta, Tarefas informa isso, e a primeira consulta começa automaticamente quando o limite for redefinido. Se a conta de uma chave de API ficar sem créditos, adicione créditos pelo provedor; a primeira consulta começa automaticamente em alguns minutos. Uma chave de API sem limites de uso disponíveis para consulta, como uma chave gratuita do Gemini, é considerada limitada quando o provedor continua recusando as solicitações: nesse caso, o trabalho aguarda meia hora entre as tentativas.

Os limites de uma chave do plano grátis são baixos demais para sua Machine, e esperar não resolve. Quando uma chave do plano grátis, ou uma chave do Gemini que não consegue passar em um teste rápido, atinge o limite, **Precisa de você** informa: "Sua chave de IA está atingindo os limites repetidamente, como acontece com chaves do plano grátis." Use uma chave com a cobrança ativada. Em uma Machine hospedada, **Escolha sua IA** permite escolher outra, e **Usar a IA incluída** troca de opção com um toque.

Se sua IA não responder ao teste rápido a tempo ou ainda estiver iniciando, Tarefas informa: "Sua IA ainda não respondeu. Ela vai tentar de novo em alguns minutos." Você não precisa fazer nada: o teste será repetido automaticamente.

Se o provedor da sua IA recusar sua chave de API ou a cobrança antes da sua primeira consulta, por exemplo, porque a chave foi excluída, a primeira consulta fica aguardando. **Precisa de você** informa: "Sua chave de API parou de funcionar. Confira seus créditos, adicione uma chave nova ou use outra IA."

Se sua chave funcionar, mas não puder usar o modelo principal, a The Machine tenta primeiro outro modelo disponível para ela, e a primeira consulta começa com esse modelo. Se não houver nenhum, **Precisa de você** informa qual modelo precisa ser autorizado, por exemplo: “Sua chave da OpenAI não pode usar o GPT-6.1 Sol. Autorize o acesso no seu projeto da OpenAI ou use outra IA.”

Em uma Machine hospedada, **Escolha sua IA** permite colar uma nova chave, e **Usar a IA incluída** troca de opção com um toque. Quando a nova chave responder a um teste rápido, a primeira análise começa automaticamente.

Para outros limites, uma Machine hospedada que oferece IA incluída pergunta uma vez quando o limite é atingido: "Seu limite do ChatGPT foi atingido. Quer continuar usando a IA incluída até ele ser redefinido?" **Usar a IA incluída** permite que o trabalho continue na hora. Em **IA**, você também verá: "Seu acesso está funcionando. O limite será redefinido às 16:30." Não é preciso entrar de novo por causa de um limite.

Depois que você entrar de novo no ChatGPT ou Claude, **IA** faz um teste com uma pergunta rápida. Se funcionar, a janela fecha sozinha e uma mensagem curta informa qual IA está fazendo o trabalho agora. Se não funcionar, a janela continua aberta e informa o motivo. Depois que você entrar no ChatGPT, sua Machine reinicia primeiro, o que leva cerca de um minuto.

Seu modelo próprio continua sendo o principal: a IA incluída só o substitui enquanto o limite estiver em vigor, e o painel informa: "Usando a IA incluída até o limite do ChatGPT ser redefinido às 18:30." Depois da redefinição, seu modelo próprio assume novamente de forma automática. Quando o uso incluído do mês acabar, o limite volta a funcionar como antes.

Quando o uso mensal da IA incluída acabar e você também tiver entrado no ChatGPT ou Claude, esse serviço fará o trabalho até o próximo mês. O topo do painel informa isso, por exemplo: "O uso da IA incluída acabou até 1º de janeiro. Seu ChatGPT está fazendo o trabalho até lá." Depois, a IA incluída volta automaticamente. Uma chave de API só assume se já estiver sendo usada pelo modelo principal.

**Parar de usar o ChatGPT** encerra esse uso e mantém a opção desativada nos meses seguintes. Ative-a de novo em Configurações, **Modelo**.

Se você não tiver uma IA própria ou se ela também tiver atingido o limite, o trabalho aguardará. O topo do painel informa isso, por exemplo: "Limite de uso da IA incluída atingido. Redefinição em 1º de janeiro." A mensagem pode aparecer com um ou dois minutos de atraso.

O ChatGPT não informa sua Machine quando seu plano volta a ter limite disponível, então a mensagem não mostra um horário. Seu pedido continua ativo: a tarefa informa "Sua IA chegou ao limite. Vou continuar quando houver capacidade." Sua Machine verifica de novo a cada meia hora, aproximadamente, e continua automaticamente.

Quer liberar espaço antes? Toque em **Fazer** em uma tarefa ou escreva no chat dela: essa tarefa será tentada na hora, no máximo uma vez por minuto. Quando der certo, o restante também continua.

Se o acesso ao ChatGPT ou Claude expirar, uma tarefa aguardará da mesma forma e informará, por exemplo: "ChatGPT saiu da conta. Entre novamente e vou continuar." Nada do que você pediu será descartado.

## Com uma alternativa

Se sua Machine tiver um modelo alternativo de outro plano ou provedor, ele assume quando um limite é atingido, sem deixar nada aguardando. O topo do painel informa: "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, as pausas voltam.

Se o serviço de IA de uma tarefa estiver sobrecarregado ou parar de responder por pouco tempo, a tarefa continua com um modelo alternativo que você configurou e que esteja funcionando, mesmo que já tenha começado a usar ferramentas. Se não houver um modelo alternativo funcionando, ela aguardará e tentará de novo por até seis horas. As novas tarefas continuam começando com o modelo que você costuma usar.

## Trocar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, **Trocar sua IA**, abaixo do modelo, permite escolher outra IA. Para escolher outro modelo da mesma IA na sua página de configuração, acesse **Sua IA**. No seu computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
