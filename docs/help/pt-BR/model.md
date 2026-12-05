---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto raciocínio ele usa e quanto dos limites do seu plano já foi consumido.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 6e7088e0ae28dd37
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você entrou, por exemplo, com o ChatGPT. A linha de cada modelo indica para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um único modelo faz tudo.

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e alternar entre elas quando quiser. A opção Incluída não exige login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra, e todo o resto, GPT-6 Luna. Sua própria IA usa os modelos mais potentes do seu plano. A barra mostra quanto do uso incluído deste mês já foi consumido e quando ele é redefinido.

Com a opção Incluída, menos tarefas são preparadas com antecedência, em um ritmo que evita consumir todo o uso do mês.

**Sua própria IA** usa seu login do ChatGPT, Claude ou outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA na sua conta, onde você faz login. Até conectar um modelo seu, a opção Incluída continua funcionando. Quando o uso incluído do mês acabar, **Conecte seu próprio modelo** também aparecerá ali. Ao mudar para a opção Incluída depois de atingir o limite do seu próprio plano, o trabalho pode continuar na hora: os limites do seu plano não afetam a opção Incluída.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: respostas mais rápidas que as do GPT-6.1 Sol, pelo mesmo preço.

Quando a The Machine renova seu login do ChatGPT, a linha informa **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em execução. Se a linha informar que a renovação não está funcionando ou falhar repetidamente, seu login continua funcionando e a equipe fica sabendo. Se o ChatGPT desconectar você, **Precisa de você** avisará.

Em uma Machine hospedada, um login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois do login. Três dias antes, **Precisa de você** avisará, e você receberá um e-mail. Quando o login expirar, você receberá uma notificação e também um e-mail, caso ainda não tenha recebido. Até você entrar de novo, o trabalho em segundo plano fica pausado. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar seus chats para treinar modelos por padrão. **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para seus chats de tarefas e para a Ajuda. Você só verá os modelos e níveis disponíveis para o seu login.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas leva mais tempo e usa mais do seu plano. **Raciocínio ultra** usa assistentes auxiliares para as perguntas mais difíceis e consome mais do seu plano. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para mudar isso em apenas um chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Escolha de novo a opção de Configurações para seguir as Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência usam modelos próprios.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será redefinido. A leitura nunca usa seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando você usa cerca de 65% do limite de 5 horas. As verificações de novas mensagens continuam até você usar cerca de 90% do limite semanal; as outras tarefas consomem cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

O trabalho em segundo plano nunca é executado no GPT-6 Astra. Com um login do ChatGPT e uma versão do OpenClaw anterior à 2026.11.10, ele usa GPT-6.1 Sol, mesmo quando seu modelo principal é GPT-6.2 Sol: nesse caso, a versão 6.2 não reutiliza as instruções em cache e consome mais do seu plano. A partir do OpenClaw 2026.11.10, o trabalho em segundo plano volta a usar seu modelo principal. Seus chats continuam usando o modelo escolhido por você.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com o ChatGPT, Haiku com o Claude) separa newsletters, promoções e avisos de apps que claramente não exigem atenção, para que as verificações usem menos do seu plano. Eles continuam aparecendo nas buscas. Mensagens de pessoas, cobranças, alertas de segurança e códigos de login sempre são verificados.

## Antes de atingir um limite

Se seu plano do ChatGPT tiver redefinições disponíveis, Tarefas mostrará uma mensagem curta quando o trabalho em segundo plano diminuir o ritmo: quando você usar cerca de 65% do limite de 5 horas ou 90% do limite semanal. A mensagem informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser redefinido. Se você não tiver redefinições disponíveis, nada será exibido.

Em uma Machine hospedada, sua Machine verá e usará as redefinições depois que o Codex na sua Machine estiver conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostrarão **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

Na parte superior do painel, você verá qual limite foi atingido e quando será redefinido. O trabalho fica aguardando e depois continua de onde parou. Nada é perdido. Se seu plano do ChatGPT tiver redefinições disponíveis, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem o Codex conectado, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da sua primeira leitura, Tarefas avisará, e a primeira leitura começará automaticamente quando o limite for redefinido. Se a conta associada a uma chave de API ficar sem créditos, adicione créditos pelo seu provedor. A primeira leitura começará automaticamente em alguns minutos.

Quando um limite é atingido em uma Machine hospedada que oferece IA incluída, aparece uma pergunta: "Seu limite do ChatGPT foi atingido. Quer continuar com a IA incluída até a redefinição do limite?" **Use a IA incluída** permite que seu trabalho continue na hora. A mesma mensagem aparece na etapa de IA da sua página de configuração.

Seu próprio modelo continua sendo o principal. A IA incluída só fica no lugar dele enquanto durar o limite, e o painel informa: "Usando a IA incluída até o limite do ChatGPT ser redefinido às 18:30." Depois da redefinição, seu próprio modelo volta a ser usado automaticamente. Quando o uso incluído do mês acabar, o trabalho volta a aguardar, como antes.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido, sem interromper o trabalho. Na parte superior do painel, você verá: "Limite do ChatGPT atingido, usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, as pausas voltarão.

## Mudar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, mude-o na página de configuração, em Sua IA, ou com **Alterar login** em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
