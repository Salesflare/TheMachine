---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele se dedica ao raciocínio e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 6a43257c9456ca0c
---
**Configurações**, **Modelo** mostra quais modelos de IA fazem o trabalho e como você está conectado, por exemplo, pelo ChatGPT. A linha de cada modelo informa para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um único modelo faz tudo.

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher entre **Incluída** e **Sua própria IA**, e trocar de opção quando quiser. A IA incluída não precisa de login e usa modelos menores, que dão conta do uso diário: os rascunhos usam GPT-6.1 Terra, e todo o resto, GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. A barra mostra quanto do uso incluído deste mês já foi consumido e quando ele é renovado.

Com a IA incluída, menos tarefas são preparadas como rascunho com antecedência, em um ritmo que não consome todo o uso do mês.

**Sua própria IA** usa seu login do ChatGPT, Claude ou outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA na sua conta, onde você pode entrar. Até conectar um modelo próprio, a IA incluída continua funcionando. Quando o uso incluído do mês acabar, **Conecte seu próprio modelo** também aparece ali. Se você mudar para a IA incluída depois de atingir o limite do seu plano, o trabalho continua na hora: os limites do seu plano não afetam a IA incluída.

Se uma Machine hospedada estiver sem uma IA funcionando, por exemplo, porque o login do ChatGPT ou Claude não foi concluído, isso aparece em **Precisa de você**. **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: ele responde mais rápido que o GPT-6.1 Sol pelo mesmo preço.

Quando a The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em execução. Se a linha indicar que a renovação não está funcionando ou falhar repetidamente, seu login ainda funciona, e a equipe fica sabendo do problema. Se o ChatGPT encerrar sua sessão, **Precisa de você** informa isso.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele termina cerca de quatro semanas depois que você entra. Três dias antes, **Precisa de você** avisa, e você recebe um e-mail. Quando o login terminar, você recebe uma notificação e, se o e-mail ainda não tiver sido enviado, também recebe esse e-mail. Até entrar de novo, o trabalho em segundo plano fica pausado. **Entrar de novo** resolve o problema em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinar os modelos por padrão. **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para seus chats de tarefas e para a Ajuda. Você só vê os modelos e níveis disponíveis no seu login.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas demora mais e usa mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais do seu plano. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para alterar a configuração de um único chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Selecione novamente a opção das Configurações para seguir essa configuração.

As verificações, seu perfil e os rascunhos preparados com antecedência usam cada um seu próprio modelo.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais dos planos do ChatGPT ou Claude, você verá quanto já usou e quando cada limite é renovado. Consultar não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando você usa cerca de 65% do limite de 5 horas. As verificações de novas mensagens continuam até você usar cerca de 90% do limite semanal. As outras tarefas consomem cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

O trabalho em segundo plano nunca usa GPT-6 Astra. Com um login do ChatGPT e uma versão do OpenClaw anterior à 2026.11.10, ele usa GPT-6.1 Sol, mesmo quando seu modelo principal é GPT-6.2 Sol. Nesse caso, o GPT-6.2 não reutiliza as instruções armazenadas em cache, então consome mais do seu plano. A partir do OpenClaw 2026.11.10, o trabalho em segundo plano volta a usar seu modelo principal. Seus chats continuam usando o modelo que você escolheu.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com o ChatGPT, Haiku com o Claude) separa newsletters, promoções e avisos de aplicativos que claramente não precisam de atenção, para que as verificações consumam menos do seu plano. Essas mensagens continuam aparecendo nas buscas. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificados.

## Antes de atingir um limite

Se seu plano do ChatGPT ainda tiver redefinições disponíveis, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano fica mais lento: quando você usa cerca de 65% do limite de 5 horas ou 90% do limite semanal. A mensagem informa quanto você usou e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser renovado. Se você não tiver redefinições, nada de novo aparece.

Em uma Machine hospedada, sua Machine detecta e usa as redefinições quando o Codex na sua Machine está conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. A opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

Na parte de cima do painel, aparece qual limite foi atingido e quando ele será renovado. O trabalho fica em espera e depois continua de onde parou. Nada se perde. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem o Codex conectado, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da sua primeira consulta, Tarefas avisa, e a primeira consulta começa automaticamente quando o limite for renovado. Se a conta associada a uma chave de API estiver sem créditos, adicione créditos pelo serviço. A primeira consulta começa automaticamente em alguns minutos. Uma chave de API sem limites de uso disponíveis, como uma chave gratuita do Gemini, passa a ser considerada limitada quando o serviço continua recusando as solicitações. Nesse caso, o trabalho fica em espera por meia hora entre as tentativas.

Quando uma Machine hospedada oferece IA incluída, ao atingir o limite ela pergunta: "Seu limite do ChatGPT foi atingido. Quer continuar com a IA incluída até ele ser renovado?" **Use a IA incluída** permite que o trabalho continue na hora. A mesma mensagem aparece na etapa de IA da página de configuração.

Seu próprio modelo continua sendo o principal: a IA incluída só o substitui enquanto o limite estiver valendo, e o painel mostra "Usando a IA incluída até seu limite do ChatGPT ser renovado às 18:30." Depois da renovação, seu próprio modelo volta a ser usado automaticamente. Quando o uso incluído do mês acabar, o limite volta a pausar o trabalho como antes.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou serviço, ele assume quando um limite é atingido, sem pausar o trabalho. Na parte de cima do painel, aparece "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, o trabalho volta a ser pausado.

## Alterar o modelo principal

O modelo principal é usado no resto da The Machine. Em uma Machine hospedada, altere-o na página de configuração, em Sua IA, ou usando **Alterar login**, em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
