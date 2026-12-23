---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele se esforça para pensar e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: fe618d84acdbdb10
---
**Configurações**, **Modelo** mostra quais modelos de IA fazem o trabalho e como você entrou, por exemplo, com o ChatGPT. A linha de cada modelo indica para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos** quando um único modelo faz tudo.

As IAs com que você conversa, como Claude ou ChatGPT conectados à sua Machine, são independentes: adicionar, trocar ou remover uma delas não muda nada aqui. Consulte [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e mudar de opção quando quiser. A IA incluída não exige login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra, e todo o resto usa GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. Enquanto a IA incluída está em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será redefinido.

A barra fica cheia quando o uso restante no mês não é suficiente para a próxima solicitação.

Com a IA incluída, menos tarefas são preparadas com antecedência, em um ritmo que evita consumir todo o uso do mês.

**Sua própria IA** usa seu login do ChatGPT, Claude ou outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA na sua conta, onde você faz login. Até conectar um modelo próprio, a IA incluída continua funcionando. Quando o uso mensal da IA incluída acaba e você ainda não tem uma IA própria, **Conecte seu próprio modelo** também aparece.

Se você mudar para a IA incluída depois de atingir o limite do seu próprio plano, o trabalho pode continuar na hora: os limites do seu plano não se aplicam à IA incluída.

Sua própria IA só assume depois de responder a uma mensagem de teste. Se ela não responder, a IA incluída continua funcionando, e **IA** explica o motivo, por exemplo: "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** faz uma nova tentativa com sua própria IA.

Se uma Machine hospedada não tiver uma IA funcionando, por exemplo, depois de um login do ChatGPT ou Claude que não foi concluído, isso aparece no topo de **Tarefas**: **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: ele responde mais rápido que GPT-6.1 Sol pelo mesmo preço.

Se o login do ChatGPT expirar, **Precisa de você** avisa. Durante o horário de trabalho, sua Machine também envia um aviso uma vez, por notificação no celular, Telegram e e-mail, de acordo com suas Configurações. Se você ainda estiver sem login três dias depois, receberá mais um e-mail informando quantas mensagens estão aguardando. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso se aplica aos logins de outros modelos.

Quando The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em execução. Se a linha indicar que a renovação não está funcionando ou falha repetidamente, seu login continua funcionando, e a equipe fica sabendo.

Em uma Machine hospedada, um login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois do login. Três dias antes, **Precisa de você** avisa, e você recebe um e-mail. Depois que o login expira, você recebe uma notificação e também aquele e-mail, caso ainda não tenha sido enviado. O trabalho em segundo plano fica aguardando até você entrar de novo. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça imediatamente.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinar modelos por padrão: **Desativar o treinamento com seus dados** abre essa Configuração no serviço, e **Feito** oculta a linha.

## Direto para o ChatGPT

Em um computador seu, sua Machine pode oferecer **Continuar com o ChatGPT** em **Configurações**, **Modelo** (desativado por enquanto, `chatgpt_own_sign_in` em config.json). O que você pedir vai direto para o ChatGPT, então as respostas chegam mais rápido: respostas, perguntas na Busca e na Ajuda e alterações em um rascunho. Como antes, isso conta para o seu plano do ChatGPT.

Sua pergunta e as mensagens necessárias para respondê-la são enviadas à OpenAI. Uma pergunta feita por alguém da sua Família nunca usa esse login.

O login acontece na página do próprio ChatGPT. Você volta com o login já feito automaticamente no app da The Machine, no celular ou computador, e no computador em que sua Machine funciona. Em outro navegador, basta copiar um endereço no final: depois que você confirma, aparece uma página que não abre. Copie o endereço dela e cole em **Configurações**, **Modelo**.

Sua Machine mantém o login apenas no próprio computador. Depois de entrar, você pode ver o login e sair de qualquer dispositivo.

Um plano ChatGPT Business precisa de uma Configuração antes: um administrador global acessa [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e define **Usar plano do ChatGPT** como **Permitido**. Até lá, o ChatGPT informa que sua organização restringe o acesso. Você não é o administrador? **Copiar uma mensagem para enviar** mostra o texto para enviar. Depois, pressione **Continuar com o ChatGPT** novamente.

Depois que você entra, **Também para o trabalho que ela faz por conta própria** é uma segunda opção, desativada até você ativá-la: ela vale para análises, resumos e rascunhos preparados pela sua Machine. Essas mensagens também são enviadas à OpenAI.

**Gerenciar uso** abre as Configurações do ChatGPT, onde você pode ver o que seus apps usaram e definir um limite para cada um. Quando aparece **Limite de uso atingido**, as respostas aguardam até que o ChatGPT tenha uso disponível novamente.

**Sair** encerra a sessão no ChatGPT e no seu computador. Seu outro login do ChatGPT continua como está.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para seus chats de tarefas e para a Ajuda. Você só verá os modelos e níveis disponíveis para o seu login.

Quando uma versão mais recente de um modelo que já está na sua lista for lançada, sua Machine poderá adicioná-la ao seletor. Ela verifica isso diariamente e após uma atualização ou login. O modelo atual continua selecionado, e um modelo removido continua removido. A IA incluída mantém seus próprios modelos.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas é mais lento e consome mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para mudar essa opção em apenas um chat, toque no modelo ou nível de raciocínio abaixo da caixa de mensagem. Escolha novamente a opção Configurações para seguir as Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência usam seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será redefinido. Só consultar não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando o limite de 5 horas chega a cerca de 65%. As verificações de novas mensagens continuam até o limite semanal chegar a cerca de 90%; o restante do trabalho usa aproximadamente um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

Se GPT Astra for seu modelo principal, o trabalho em segundo plano usa o Sol elegível mais recente da sua lista, do mesmo provedor. Se não houver nenhum Sol na lista, sua Machine adiciona um quando encontra um modelo elegível. Até lá, ou se você remover o único Sol, o trabalho em segundo plano continua usando seu modelo principal. Astra não é usado como modelo alternativo para o trabalho em segundo plano. Seus chats continuam usando o modelo escolhido.

Com um login do ChatGPT e uma versão do OpenClaw anterior à 2026.11.10, o trabalho em segundo plano usa GPT-6.1 Sol no lugar de GPT-6.2 Sol, quando permitido. Nessa versão, GPT-6.2 Sol não reutiliza as instruções armazenadas em cache, então consome mais do seu plano.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com o ChatGPT, Haiku com o Claude) separa newsletters, promoções e avisos de apps que claramente não exigem atenção, para que as verificações consumam menos do seu plano. Essas mensagens continuam aparecendo nas buscas. Mensagens de pessoas, cobranças, alertas de segurança e códigos de login sempre são verificadas.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano ChatGPT, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano desacelera: por volta de 65% do limite de 5 horas ou 90% do limite semanal. Ela informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirma. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições disponíveis, nada aparece.

Em uma Machine hospedada, sua Machine detecta e usa as redefinições depois que o Codex na sua Machine está conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

No topo do painel, aparece qual limite foi atingido e quando será redefinido. O trabalho aguarda e depois continua de onde parou. Nada se perde. Se seu plano ChatGPT tiver redefinições disponíveis, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem o Codex conectado, **Ativar redefinições** abre a página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da primeira verificação, Tarefas avisa, e a primeira verificação começa automaticamente quando o limite for redefinido. Se a conta da chave de API estiver sem créditos, adicione créditos pelo provedor; a primeira verificação começará automaticamente em alguns minutos. Uma chave de API sem limites de uso que possam ser consultados, como uma chave gratuita do Gemini, é considerada limitada se o provedor continuar recusando as solicitações: nesse caso, o trabalho aguarda meia hora entre as tentativas.

Os limites de uma chave gratuita são baixos demais para sua Machine, e esperar não resolve. Quando uma chave gratuita, ou uma chave do Gemini que não consegue fazer um teste curto, atinge o limite, **Precisa de você** informa: "Sua chave de IA está atingindo os limites repetidamente, como acontece com chaves gratuitas." Use uma chave com cobrança ativada. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** muda para ela com um toque.

Se sua IA não responder ao teste curto a tempo, ou se o OpenClaw ainda estiver iniciando, Tarefas informa: "Sua IA ainda não respondeu. Vamos tentar de novo em alguns minutos." Você não precisa fazer nada: o teste será repetido automaticamente.

Se o provedor da sua IA recusar sua chave de API ou a cobrança antes da primeira verificação, por exemplo, porque a chave foi excluída, a primeira verificação aguardará. **Precisa de você** informa: "Sua chave de API parou de funcionar. Verifique os créditos, adicione uma nova chave ou use outra IA."

Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você pode colar uma nova chave, e **Use a IA incluída** muda para ela com um toque. Quando a nova chave responde a um teste curto, a primeira verificação começa automaticamente.

Para outros limites, uma Machine hospedada que oferece IA incluída pergunta uma vez, quando o limite é atingido: "Seu limite do ChatGPT foi atingido. Quer continuar com a IA incluída até ele ser redefinido?" **Use a IA incluída** permite que o trabalho continue na hora. A mesma mensagem aparece na etapa de IA da página de configuração.

Seu modelo continua sendo o principal: a IA incluída só o substitui enquanto o limite estiver em vigor, e o painel informa: "Usando a IA incluída até o limite do ChatGPT ser redefinido às 18:30." Depois da redefinição, seu modelo volta a assumir automaticamente. Quando o uso mensal da IA incluída acaba, o limite volta a pausar o trabalho, como antes.

Quando o uso mensal da IA incluída acaba e você também tem uma sessão iniciada no ChatGPT ou Claude, esse serviço faz o trabalho até o início do próximo mês. No topo do painel, aparece uma mensagem como: "O uso da IA incluída acabou até 1º de jan. Seu ChatGPT fará o trabalho até lá." Depois, a IA incluída volta automaticamente. Uma chave de API só assume se já estava usando seu modelo principal.

**Parar de usar o ChatGPT** encerra essa opção, e ela continua desativada nos meses seguintes. Ative-a novamente em **Configurações**, **Modelo**.

Se você não tiver uma IA própria, ou se ela também tiver atingido o limite, o trabalho aguardará. No topo do painel, aparece uma mensagem como: "O limite de uso da IA incluída foi atingido. Será redefinido em 1º de jan."

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido, e nada fica aguardando. No topo do painel, aparece: "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, o trabalho volta a pausar.

Se o serviço de IA de uma tarefa estiver sobrecarregado ou parar de responder por um tempo, a tarefa continua com um modelo alternativo configurado que esteja funcionando, mesmo que já tenha começado a usar ferramentas. Se não houver um modelo alternativo funcionando, ela aguarda e tenta novamente por até seis horas. Novas tarefas continuam começando no modelo que você costuma usar.

## Alterar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, altere-o na página de configuração, em Sua IA, ou com **Alterar login** em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
