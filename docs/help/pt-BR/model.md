---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele se esforça para raciocinar e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5d858ea7e6019ec2
---
**Configurações**, **Modelo** mostra quais modelos de IA fazem o seu trabalho e como você está conectado, por exemplo, pelo ChatGPT. A linha de cada modelo informa para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um único modelo faz tudo.

As IAs com que você conversa, como Claude ou ChatGPT conectados à sua Machine, são separadas. Adicionar, trocar ou remover uma delas não muda nada aqui. Veja [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e trocar de opção quando quiser. A IA incluída não exige login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra, e todo o resto usa GPT-6 Luna. Sua própria IA usa os modelos mais potentes do seu plano. **IA** mostra qual delas está fazendo o trabalho. Enquanto a IA incluída estiver em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será redefinido.

A barra fica cheia quando o que resta do mês é insuficiente para a próxima solicitação.

Com a IA incluída, menos tarefas são preparadas com antecedência, em um ritmo que evita que o limite do mês seja atingido.

**Sua própria IA** usa seu login do ChatGPT, Claude ou de outra IA. **Conecte seu próprio modelo** abre a seção Sua IA na sua conta, onde você faz login. Até conectar uma IA própria, **IA** informa isso e a IA incluída continua funcionando. Quando todo o uso incluído do mês acabar e você ainda não tiver uma IA própria, **Conecte seu próprio modelo** também será exibido.

Ao trocar para a IA incluída depois de atingir o limite do seu plano, o trabalho continua na hora: os limites do seu plano não se aplicam à IA incluída.

Sua própria IA só assume o trabalho depois de responder a uma mensagem de teste. Se ela não responder, a IA incluída continua funcionando e **IA** informa o motivo, como "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** tenta usar sua IA própria mais uma vez.

Se uma Machine hospedada estiver sem uma IA funcionando, por exemplo, porque o login no ChatGPT ou Claude não foi concluído, isso aparece no topo de **Tarefas**: **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: respostas mais rápidas que as do GPT-6.1 Sol pelo mesmo preço.

Se o login do ChatGPT expirar, **Precisa de você** informa isso. Se você já usou a IA incluída nesta Machine, ela fará o trabalho até você entrar de novo.

Durante o horário de trabalho, sua Machine também avisa você uma vez por notificação no celular, Telegram e e-mail, de acordo com suas configurações. Ainda está desconectado três dias depois? Você recebe mais um e-mail, com a quantidade de mensagens aguardando. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso vale para os logins de outros modelos.

Quando a The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em execução. Se a linha indicar que a renovação não está funcionando ou que continua falhando, seu login ainda funciona e a equipe fica sabendo.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois do login. Três dias antes, **Precisa de você** informa isso e você recebe um e-mail. Quando o login expirar, você recebe uma notificação e também o e-mail, caso ele ainda não tenha sido enviado. O trabalho em segundo plano fica aguardando até você entrar de novo. **Entrar de novo** resolve o problema em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinamento por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Direto no ChatGPT

Com um plano do ChatGPT, você pode entrar para usar a própria The Machine em **Configurações**, **Modelo**. O que você pedir será enviado diretamente ao ChatGPT, então as respostas chegam mais rápido: respostas, perguntas na Busca e na Ajuda, alterações em um rascunho. Isso é contabilizado no seu plano do ChatGPT, como antes. Disponível apenas nos planos ChatGPT Go, Plus, Pro ou Business.

Se sua Machine já estiver usando seu plano do ChatGPT, um cartão em **Tarefas** pode pedir que você entre de novo. Até isso acontecer, tudo continua funcionando como agora. **Depois** oculta o cartão por uma semana, por algumas vezes. O botão continua em **Configurações**, **Modelo**.

Depois que você entrar, sua Machine muda para essa opção automaticamente. Se o seu plano não incluir o modelo escolhido ou se alguém da sua família fizer perguntas à sua Machine, ela continua como estava, e **Configurações**, **Modelo** informa o motivo.

Se o ChatGPT encerrar o login, sua Machine volta a funcionar como antes e pede que você entre de novo.

Em **Também para o trabalho que ela faz por conta própria**, você escolhe se revisões, briefings e rascunhos também usam esse login.

Sua pergunta e as mensagens necessárias para respondê-la são enviadas à OpenAI, assim como o conteúdo que ela lê para fazer revisões, briefings e rascunhos, se essa opção estiver ativada. Uma pergunta feita por alguém da sua Família nunca usa esse login.

O login acontece na página do próprio ChatGPT. No app da The Machine, no celular ou computador, e no computador em que sua Machine funciona, o login é feito automaticamente quando você volta. Em outro navegador, você copia um endereço no final: depois de confirmar, aparece uma página que não abre. Copie o endereço dela e cole em **Configurações**, **Modelo**.

O login fica salvo no computador ou servidor em que sua Machine funciona, e em nenhum outro lugar. Depois que você entrar, poderá ver o login e sair da conta em qualquer dispositivo.

Um plano ChatGPT Business exige primeiro uma configuração: um administrador global abre [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e define **Use ChatGPT plan** como **Allowed**. Até isso acontecer, o ChatGPT informa que sua organização restringe o acesso. Não é você quem administra? **Copiar uma mensagem para enviar** mostra o texto para você encaminhar. Depois, entre de novo.

Depois que você entrar, **Também para o trabalho que ela faz por conta própria** será uma segunda opção, desativada até você ativá-la: para revisões, briefings e rascunhos que ela preparar. As mensagens relacionadas também serão enviadas à OpenAI.

**Gerenciar uso** abre as configurações do ChatGPT, onde você vê o que seus apps usaram e pode definir um limite para cada um. Quando aparecer **Limite de uso atingido**, as respostas ficam aguardando até o ChatGPT ter limite disponível de novo.

**Sair** encerra a sessão no ChatGPT e no seu computador. Seu outro login do ChatGPT continua como está.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para os chats das suas tarefas e para a Ajuda. Você só verá os modelos e níveis disponíveis no seu login.

Quando uma nova versão de um modelo da sua lista for lançada, sua Machine poderá adicioná-la ao seletor. Ela verifica isso diariamente e depois de uma atualização ou de um login. O modelo atual continua selecionado, e um modelo removido continua removido. A IA incluída mantém seus próprios modelos.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas é mais lento e usa mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para mudar o modelo ou o nível de raciocínio em apenas um chat, toque nele abaixo da caixa de mensagem. Escolha novamente a opção das Configurações para seguir as Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência usam seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, a tela mostra quanto foi usado e quando cada limite será redefinido. Só olhar não usa seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando chega a cerca de 65% do limite de 5 horas. As verificações de novas mensagens continuam até cerca de 90% do limite semanal. As outras tarefas usam cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

Se GPT Astra for seu modelo principal, o trabalho em segundo plano usa o modelo Sol mais recente e elegível da sua lista, do mesmo provedor. Se não houver nenhum Sol na lista, sua Machine adiciona um quando encontra um modelo elegível. Até lá, ou se você remover o único Sol, o trabalho em segundo plano continua usando seu modelo principal. Astra não é usado como alternativa para o trabalho em segundo plano. Seus chats continuam usando o modelo escolhido.

Com um login do ChatGPT e uma versão do OpenClaw anterior à 2026.11.10, o trabalho em segundo plano usa GPT-6.1 Sol no lugar de GPT-6.2 Sol, quando permitido. Nessa versão, GPT-6.2 Sol não reutiliza as instruções em cache e, por isso, usa mais do seu plano.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com ChatGPT, Haiku com Claude) separa newsletters, promoções e avisos de apps que claramente não exigem atenção, para que as verificações usem menos do seu plano. Essas mensagens continuam aparecendo nas buscas. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificados.

## Antes de atingir um limite

Se seu plano do ChatGPT ainda tiver redefinições disponíveis, **Tarefas** mostra uma mensagem curta quando o trabalho em segundo plano diminui: por volta de 65% do limite de 5 horas ou 90% do limite semanal. A mensagem informa quanto foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições, nada novo será exibido.

Em uma Machine hospedada, sua Machine identifica e usa as redefinições depois que você entra no Codex com a mesma conta do ChatGPT. Até lá, **Tarefas** e **Configurações** mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na sua página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

O topo do painel informa qual limite foi atingido e quando ele será redefinido. O trabalho fica aguardando e depois continua de onde parou. Nada se perde. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login no Codex, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da primeira verificação, **Tarefas** informa isso, e a primeira verificação começa automaticamente quando o limite for redefinido. Se a conta de uma chave de API ficar sem créditos, adicione créditos pelo provedor. A primeira verificação começará automaticamente em poucos minutos. Uma chave de API sem limites de uso disponíveis para consulta, como uma chave gratuita do Gemini, é considerada limitada quando o provedor continua recusando as solicitações. Nesse caso, o trabalho aguarda meia hora entre as tentativas.

Os limites de uma chave gratuita são baixos demais para sua Machine, e esperar não resolve. Quando uma chave gratuita, ou uma chave do Gemini que não consegue fazer um teste curto, atinge o limite, **Precisa de você** informa: "Sua chave de IA está atingindo os limites repetidamente, como acontece com chaves gratuitas." Use uma chave com cobrança ativada. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** troca para ela com um toque.

Se sua IA não responder ao teste curto a tempo ou ainda estiver iniciando, **Tarefas** informa: "Sua IA ainda não respondeu. Vamos tentar de novo em alguns minutos." Você não precisa fazer nada: o teste será repetido automaticamente.

Se o provedor da sua IA recusar sua chave de API ou a cobrança antes da primeira verificação, por exemplo, porque a chave foi excluída, a primeira verificação fica aguardando. **Precisa de você** informa: "Sua chave de API parou de funcionar. Confira seus créditos, adicione uma chave ou use outra IA."

Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você cola uma nova chave, e **Use a IA incluída** troca para ela com um toque. Quando a nova chave responder a um teste curto, a primeira verificação começa automaticamente.

Para outros limites, uma Machine hospedada que oferece IA incluída pergunta uma vez quando o limite é atingido: "Seu limite do ChatGPT foi atingido. Quer continuar usando a IA incluída até ele ser redefinido?" **Use a IA incluída** permite que seu trabalho continue na hora. Em **IA**, você também verá "Seu login está funcionando. O limite será redefinido às 16:30." Não é necessário entrar de novo por causa de um limite.

Depois que você entrar de novo no ChatGPT ou Claude, **IA** fará um teste com uma pergunta curta. Ela informa "Está funcionando" ou o que deu errado. Depois de um login no ChatGPT, sua Machine precisa reiniciar primeiro, o que leva cerca de um minuto.

Seu modelo próprio continua sendo o principal: a IA incluída só o substitui enquanto o limite durar, e o painel informa: "Usando a IA incluída até o limite do ChatGPT ser redefinido às 18:30." Depois da redefinição, seu modelo próprio assume automaticamente. Quando todo o uso incluído do mês acabar, o limite volta a impedir o trabalho como antes.

Quando todo o uso mensal da IA incluída acabar e você também tiver um login do ChatGPT ou Claude, essa IA fará o trabalho até o novo mês. O topo do painel informa isso, por exemplo: "O uso da IA incluída acabou até 1º de janeiro. Seu ChatGPT está fazendo o trabalho até lá." Depois, a IA incluída volta automaticamente. Uma chave de API só assume se já era usada pelo seu modelo principal.

**Stop using ChatGPT** encerra essa opção, e ela continua desativada nos meses seguintes. Ative-a de novo em **Configurações**, **Modelo**.

Se você não tiver uma IA própria, ou se ela também estiver no limite, o trabalho fica aguardando. O topo do painel informa isso, por exemplo: "O limite de uso da IA incluída foi atingido. Será redefinido em 1º de janeiro."

## Com uma alternativa

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido, e nada fica aguardando. O topo do painel informa: "Limite do ChatGPT atingido. Usando sua alternativa." Se a alternativa parar de funcionar, as pausas voltam.

Se o serviço de IA de uma tarefa estiver sobrecarregado ou parar de responder por um curto período, a tarefa continua usando uma alternativa funcionando que você configurou, mesmo que já tenha começado a usar ferramentas. Se não houver uma alternativa funcionando, a tarefa fica aguardando e tenta de novo por até seis horas. As novas tarefas continuam começando no modelo de sempre.

## Trocar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, troque o modelo na página de configuração, em Sua IA, ou use **Trocar sua IA** abaixo do modelo. No seu próprio computador, veja [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
