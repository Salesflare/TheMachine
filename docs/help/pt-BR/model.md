---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele se dedica ao raciocínio e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: add3e117906dbbbe
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você entrou, por exemplo, com o ChatGPT. A linha de cada modelo indica para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um único modelo faz tudo.

## IA incluída ou sua própria IA

Quando essa opção está disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e alternar entre elas quando quiser. A IA incluída não exige login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra, e todo o resto usa GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. Enquanto a IA incluída estiver em uso, uma barra mostra quanto da cota deste mês já foi usado e quando ela será renovada.

Com a IA incluída, menos tarefas são preparadas como rascunho com antecedência, em um ritmo que evita consumir a cota mensal.

**Sua própria IA** usa seu login do ChatGPT, Claude ou outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA da sua conta, onde você entra. Até conectar um modelo seu, a IA incluída continua funcionando. Quando a cota mensal da IA incluída acabar, **Conecte seu próprio modelo** também será exibido. Se você mudar para a IA incluída depois de atingir o limite do seu plano, o trabalho pode continuar na hora: os limites do seu plano não se aplicam à IA incluída.

Sua própria IA só assume quando responde a uma mensagem de teste. Se não responder, a IA incluída continua funcionando e **IA** informa o motivo, como "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** solicita mais uma resposta do seu modelo.

Se uma Machine hospedada ficar sem uma IA funcional, por exemplo, depois de um login no ChatGPT ou Claude que não foi concluído, isso será informado em **Precisa de você**. **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é o GPT-6.2 Sol: ele responde mais rápido que o GPT-6.1 Sol pelo mesmo preço.

Quando a The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, e nunca enquanto algo está em execução. Se a linha indicar que a renovação não está funcionando ou que continua falhando, seu login ainda funciona e a equipe será avisada. Se o ChatGPT desconectar você, **Precisa de você** avisará.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele termina cerca de quatro semanas depois de você entrar. Três dias antes, **Precisa de você** avisará, e você receberá um e-mail. Quando o login expirar, você receberá uma notificação e também um e-mail, se ele ainda não tiver sido enviado. Até entrar de novo, o trabalho em segundo plano ficará pausado. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar seus chats para treinamento por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para seus chats de tarefas e para a Ajuda. Você só verá os modelos e níveis disponíveis no seu login.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas demora mais e consome mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais que os outros níveis. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para mudar a configuração em apenas um chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Escolha de novo a opção de Configurações para seguir as Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência usam modelos próprios.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será renovado. Consultar essas informações não usa seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando chega a cerca de 65% do limite de 5 horas. As verificações de mensagens novas continuam até cerca de 90% do limite semanal; os outros trabalhos usam cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

O trabalho em segundo plano nunca usa o GPT-6 Astra. Com um login do ChatGPT e uma versão do OpenClaw anterior à 2026.11.10, ele usa o GPT-6.1 Sol, mesmo que seu modelo principal seja o GPT-6.2 Sol: nesse caso, o 6.2 não reutiliza as instruções em cache e consome mais do seu plano. A partir do OpenClaw 2026.11.10, o trabalho em segundo plano volta a usar seu modelo principal. Seus chats continuam usando o modelo que você escolheu.

Antes de uma verificação, um modelo menor (GPT-6 Luna com ChatGPT, Haiku com Claude) separa newsletters, promoções e avisos de apps que claramente não exigem atenção. Assim, as verificações consomem menos do seu plano. Essas mensagens continuam aparecendo nas buscas. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificados.

## Antes de atingir um limite

Se seu plano do ChatGPT tiver redefinições disponíveis, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano fica mais lento: ao chegar a cerca de 65% do limite de 5 horas ou a 90% do limite semanal. A mensagem informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser renovado. Se não houver redefinições, nada será exibido.

Em uma Machine hospedada, sua Machine reconhece e usa as redefinições quando o Codex na sua Machine está conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

Na parte superior do painel, aparece qual limite foi atingido e quando será renovado. O trabalho fica pausado e depois continua de onde parou. Nada é perdido. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login no Codex, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da sua primeira consulta, Tarefas avisará, e a primeira consulta começará automaticamente quando o limite for renovado. Se a conta da chave de API estiver sem créditos, adicione créditos no serviço. A primeira consulta começará automaticamente em poucos minutos. Uma chave de API sem limites de uso conhecidos, como uma chave gratuita do Gemini, é considerada limitada quando o serviço continua recusando as solicitações. Nesse caso, o trabalho espera meia hora entre as tentativas.

Quando uma Machine hospedada oferece IA incluída, ao atingir o limite ela pergunta uma vez: "Seu limite do ChatGPT foi atingido. Quer continuar com a IA incluída até a renovação?" **Use a IA incluída** permite que seu trabalho continue na hora. A mesma mensagem aparece na etapa de IA da página de configuração.

Seu modelo continua sendo o principal. A IA incluída só o substitui enquanto o limite durar, e o painel mostra: "Usando a IA incluída até a renovação do seu limite do ChatGPT às 18:30." Depois da renovação, seu próprio modelo assume de novo automaticamente. Quando a cota mensal da IA incluída acabar, o limite será aplicado como antes.

Quando a IA incluída for seu modelo principal e a cota mensal acabar, o trabalho aguardará até o início do novo mês. A parte superior do painel avisará, por exemplo: "O limite de uso da IA incluída foi atingido. A cota será renovada em 1º de jan." Para continuar antes disso, mude para seu próprio modelo em **Configurações**, **Modelo**.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou serviço, ele assume quando um limite é atingido, e nada fica pausado. Na parte superior do painel, aparece: "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, as pausas voltam.

## Mudar o modelo principal

O modelo principal é usado no restante da The Machine. Em uma Machine hospedada, mude-o na página de configuração, em Sua IA, ou com **Alterar login** em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
