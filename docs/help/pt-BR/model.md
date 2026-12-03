---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele se dedica ao raciocínio e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: f04021c2e028f26a
---
**Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você está conectado, por exemplo, pelo ChatGPT. A linha de cada modelo diz para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um modelo faz tudo.

## IA incluída ou sua própria IA

Quando sua conta hospedada oferece essa opção, **IA** permite escolher **Incluída** ou **Sua própria IA**, e trocar de opção quando quiser. A IA incluída não exige login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra, e todo o resto, GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. A barra mostra quanto do uso incluído deste mês já foi consumido e quando ele é redefinido.

**Sua própria IA** usa seu login do ChatGPT, Claude ou outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA na sua conta, onde você faz login. Até conectar um modelo seu, a IA incluída continua funcionando. Quando o uso incluído do mês acabar, **Conecte seu próprio modelo** também vai aparecer ali. Ao mudar para a IA incluída depois de atingir o limite do seu plano, o trabalho pode continuar na hora: os limites do seu plano não se aplicam à IA incluída.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: ele responde mais rápido que o GPT-6.1 Sol pelo mesmo preço.

Quando The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação é antecipada e acontece em um momento tranquilo, nunca enquanto algo está em execução. Se a linha disser que a renovação não está funcionando ou falhar várias vezes, seu login ainda funciona, e a equipe fica sabendo. Se o ChatGPT desconectar você, **Precisa de você** avisa.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele termina cerca de quatro semanas depois que você faz login. Três dias antes, **Precisa de você** avisa, e você recebe um e-mail. Quando o login termina, você recebe uma notificação e, se ainda não tiver recebido, também recebe aquele e-mail. Até fazer login de novo, o trabalho em segundo plano fica aguardando. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinar modelos por padrão. **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para seus chats de tarefas e para a Ajuda. Você só vê os modelos e níveis disponíveis no seu login.

Mais raciocínio ajuda a responder melhor perguntas difíceis, mas é mais lento e usa mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais do seu plano. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para mudar essa configuração em apenas um chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Escolha novamente a opção de Configurações para seguir as Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência usam seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais dos planos do ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite é redefinido. Só consultar não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando você usa cerca de 65% do limite de 5 horas. As verificações de novas mensagens continuam até você usar cerca de 90% do limite semanal. Os outros trabalhos consomem cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

O trabalho em segundo plano nunca usa GPT-6 Astra. Com um login do ChatGPT e uma versão do OpenClaw anterior à 2026.11.10, ele usa GPT-6.1 Sol, mesmo quando seu modelo principal é GPT-6.2 Sol. Nesse caso, o GPT-6.2 não reutiliza as instruções em cache e, por isso, usa mais do seu plano. A partir do OpenClaw 2026.11.10, o trabalho em segundo plano volta a usar seu modelo principal. Seus chats continuam usando o modelo escolhido por você.

Antes de uma verificação, um modelo menor, GPT-6 Luna no ChatGPT ou Haiku no Claude, separa newsletters, promoções e avisos de aplicativos que claramente não exigem atenção, para que as verificações usem menos do seu plano. Eles continuam aparecendo nas buscas. Mensagens de pessoas, contas, alertas de segurança e códigos de login são sempre verificados.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano do ChatGPT, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano fica mais lento: quando você usa cerca de 65% do limite de 5 horas ou 90% do limite semanal. A mensagem informa quanto foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições disponíveis, nada será exibido.

Em uma Machine hospedada, sua Machine detecta e usa as redefinições quando o Codex na sua Machine está conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você faz login com um código, como no login do ChatGPT.

## Quando um limite é atingido

Na parte de cima do painel, aparece qual limite foi atingido e quando será redefinido. O trabalho fica aguardando e depois continua de onde parou. Nada é perdido. Se seu plano do ChatGPT tiver redefinições disponíveis, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login do Codex, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes de você consultar pela primeira vez, Tarefas avisa, e a primeira consulta começa automaticamente quando o limite for redefinido. Se a conta da chave de API estiver sem créditos, adicione créditos pelo serviço. A primeira consulta começa automaticamente em poucos minutos.

Durante a configuração, até você ter suas primeiras tarefas, uma Machine hospedada que oferece IA incluída pergunta quando o limite é atingido: "Seu limite do ChatGPT foi atingido. Quer continuar usando a IA incluída até ele ser redefinido?" **Use a IA incluída** permite continuar a configuração na hora. A mesma mensagem aparece na etapa de IA da página de configuração.

Seu modelo continua sendo o principal. A IA incluída só o substitui enquanto o limite estiver valendo, e o painel mostra "Usando a IA incluída até seu limite do ChatGPT ser redefinido às 18:30." Depois da redefinição, seu próprio modelo volta a ser usado automaticamente. Quando o uso incluído do mês acabar, o limite volta a interromper o trabalho como antes.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou serviço, ele assume quando um limite é atingido, sem interromper o trabalho. Na parte de cima do painel, aparece "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, o trabalho volta a pausar.

## Alterar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, você pode alterá-lo na página de configuração, em Sua IA, ou em **Alterar login**, em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
