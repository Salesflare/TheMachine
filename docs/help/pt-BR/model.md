---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto do limite do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 56e0b18fb398fe3f
---
**Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você entrou, por exemplo, com o ChatGPT. A linha de cada modelo indica para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um único modelo faz tudo.

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e alternar entre elas quando quiser. A IA incluída não exige login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra, e todo o resto, GPT-6 Luna. Sua própria IA usa os modelos mais potentes do seu plano. Enquanto a IA incluída está em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será redefinido.

A barra fica cheia quando o que resta do mês não é suficiente para a próxima solicitação.

Com a IA incluída, menos tarefas são preparadas com antecedência, em um ritmo que evita consumir todo o uso do mês.

**Sua própria IA** usa seu login do ChatGPT, Claude ou outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA na sua conta, onde você faz login. Até conectar um modelo seu, a IA incluída continua funcionando. Quando o uso incluído no mês acabar, **Conecte seu próprio modelo** também aparece ali. Se você mudar para a IA incluída depois de atingir o limite do seu plano, o trabalho continua na hora: os limites do seu plano não se aplicam à IA incluída.

Sua própria IA só assume depois de responder a uma mensagem de teste. Se não responder, a IA incluída continua funcionando, e **IA** informa o motivo, como "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** faz outra tentativa com sua própria IA.

Se uma Machine hospedada ficar sem uma IA funcionando, por exemplo, porque o login do ChatGPT ou Claude não foi concluído, isso aparece em **Precisa de você**: **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol, que responde mais rápido que o GPT-6.1 Sol pelo mesmo preço.

Se seu login do ChatGPT expirar, **Precisa de você** informa. Durante o horário de trabalho, sua Machine também avisa uma vez por notificação no celular, Telegram e e-mail, de acordo com suas configurações. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso vale para logins de outros modelos.

Quando a The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em execução. Se a linha informar que a renovação não está funcionando ou que continua falhando, seu login ainda funciona, e a equipe fica sabendo.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois do login. Três dias antes, **Precisa de você** avisa, e você recebe um e-mail. Quando o login expira, você recebe uma notificação, além do e-mail, caso ele ainda não tenha sido enviado. Até entrar de novo, o trabalho em segundo plano fica pausado. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinar modelos por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para seus chats de tarefas e para a Ajuda. Você só vê os modelos e níveis disponíveis no seu login.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas é mais lento e consome mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais do que qualquer outro nível. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A mudança vale a partir da próxima mensagem.

Para mudar o modelo ou o nível de raciocínio só em um chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Escolha novamente a opção de Configurações para seguir as Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência usam modelos próprios.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será redefinido. Consultar não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando você chega a cerca de 65% do limite de 5 horas. As verificações de mensagens novas continuam até cerca de 90% do limite semanal; os outros trabalhos usam cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

O trabalho em segundo plano nunca usa GPT-6 Astra. Com um login do ChatGPT e uma versão do OpenClaw anterior a 2026.11.10, ele usa GPT-6.1 Sol, mesmo quando seu modelo principal é GPT-6.2 Sol: nessa versão, o 6.2 não reutiliza as instruções em cache e, por isso, consome mais do seu plano. A partir do OpenClaw 2026.11.10, o trabalho em segundo plano volta a usar seu modelo principal. Seus chats continuam usando o modelo escolhido.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna no ChatGPT, Haiku no Claude) separa newsletters, promoções e avisos de aplicativos que claramente não exigem atenção, para que as verificações consumam menos do seu plano. Eles continuam aparecendo nas buscas. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificados.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano do ChatGPT, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano fica mais lento: em cerca de 65% do limite de 5 horas ou 90% do limite semanal. A mensagem informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições disponíveis, nada aparece.

Em uma Machine hospedada, sua Machine identifica e usa as redefinições assim que o Codex na sua Machine está conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

Na parte de cima do painel, aparece qual limite foi atingido e quando será redefinido. O trabalho fica pausado e depois continua de onde parou. Nada se perde. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem o Codex conectado, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da sua primeira leitura, Tarefas informa, e a primeira leitura começa automaticamente assim que o limite for redefinido. Se a conta associada a uma chave de API estiver sem créditos, adicione créditos pelo serviço usado; a primeira leitura começará automaticamente em alguns minutos. Uma chave de API sem limites de uso disponíveis, como uma chave gratuita do Gemini, é considerada limitada quando o serviço continua recusando as solicitações: nesse caso, o trabalho espera meia hora entre as tentativas.

Os limites de uma chave do nível gratuito são baixos demais para sua Machine, e esperar não resolve. Quando uma chave do nível gratuito, ou uma chave do Gemini que não consegue fazer um teste curto, atinge o limite, **Precisa de você** informa: "Sua chave de IA continua atingindo os limites, como acontece com chaves do nível gratuito." Use uma chave com cobrança ativada. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** muda para ela com um toque.

Se seu serviço de IA recusar sua chave de API antes da primeira leitura, por exemplo, porque a chave foi excluída, a primeira leitura fica pausada. **Precisa de você** informa: "Sua chave de API parou de funcionar. Adicione uma nova chave ou use outra IA." Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você cola uma nova chave, e **Use a IA incluída** muda para ela com um toque. Assim que a nova chave responder a um teste curto, a primeira leitura começa automaticamente.

Para outros limites, uma Machine hospedada que oferece IA incluída pergunta uma vez quando o limite é atingido: "Seu limite do ChatGPT foi atingido. Quer continuar usando a IA incluída até a redefinição?" **Use a IA incluída** permite que seu trabalho continue na hora. A mesma mensagem aparece na etapa de IA da sua página de configuração.

Seu próprio modelo continua sendo o principal: a IA incluída só o substitui enquanto o limite estiver valendo, e o painel informa: "Usando a IA incluída até a redefinição do limite do ChatGPT às 18:30." Depois da redefinição, seu próprio modelo volta a assumir automaticamente. Quando o uso incluído no mês acabar, o limite pausa o trabalho como antes.

Quando a IA incluída é seu modelo principal e o uso do mês acaba, o trabalho fica pausado até o novo mês. A parte de cima do painel informa, por exemplo: "O limite de uso da IA incluída foi atingido. Será redefinido em 1º de janeiro." Para continuar antes disso, mude para seu próprio modelo em Configurações, **Modelo**.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou serviço, ele assume quando um limite é atingido, sem pausar o trabalho. A parte de cima do painel informa: "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, o trabalho volta a ser pausado.

## Mudar o modelo principal

O modelo principal é usado no restante da The Machine. Em uma Machine hospedada, mude-o na página de configuração, em Sua IA, ou em **Alterar login**, em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
