---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: fe4a1b1c61842c82
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você entrou na sua conta, por exemplo, com o ChatGPT. A linha de cada modelo informa para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um modelo faz tudo.

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e trocar de opção quando quiser. A IA incluída não precisa de login e usa modelos menores, que dão conta do uso diário: os rascunhos usam GPT-6.1 Terra, e todo o resto usa GPT-6 Luna. Sua própria IA usa os modelos mais potentes do seu plano. Enquanto a IA incluída estiver em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele é redefinido.

A barra fica cheia quando o uso restante no mês não é suficiente para a próxima solicitação.

Com a IA incluída, menos tarefas são preparadas com antecedência, em um ritmo que evita que o uso do mês acabe.

**Sua própria IA** usa seu login do ChatGPT, Claude ou outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA na sua conta, onde você faz login. Até você conectar um modelo próprio, a IA incluída continua funcionando. Quando o uso incluído do mês acabar, **Conecte seu próprio modelo** também será exibido. Se você mudar para a IA incluída depois de atingir o limite do seu plano, o trabalho continua na mesma hora: os limites do seu plano não se aplicam à IA incluída.

Seu próprio modelo só começa a ser usado depois de responder a uma mensagem de teste. Se não responder, a IA incluída continua funcionando, e **IA** informa o motivo, por exemplo: "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** faz outra tentativa com seu próprio modelo.

Se uma Machine hospedada estiver sem uma IA funcionando, por exemplo, porque o login no ChatGPT ou Claude não foi concluído, isso será indicado em **Precisa de você**: **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: respostas mais rápidas que as do GPT-6.1 Sol, pelo mesmo preço.

Quando a The Machine renova seu login do ChatGPT automaticamente, a linha informa **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, e nunca enquanto algo está em execução. Se a linha informar que a renovação não está funcionando ou continuar falhando, seu login ainda funcionará e a equipe será avisada. Se o ChatGPT encerrar sua sessão, **Precisa de você** informa isso.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele termina cerca de quatro semanas depois que você faz login. Três dias antes, **Precisa de você** informa isso, e você recebe um e-mail. Quando o login terminar, você receberá uma notificação e também um e-mail, caso ainda não tenha recebido. Até você entrar de novo, o trabalho em segundo plano fica aguardando. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na mesma hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinar modelos por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para os chats de tarefas e a Ajuda. Você só verá os modelos e níveis disponíveis no seu login.

Um raciocínio mais aprofundado ajuda a responder melhor a perguntas difíceis, mas é mais lento e usa mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais do seu plano. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para alterar o modelo ou o nível de raciocínio em apenas um chat, toque na opção exibida abaixo da caixa de mensagem. Escolha de novo a opção de Configurações para seguir as configurações gerais.

Verificações, seu perfil e os rascunhos preparados com antecedência usam seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será redefinido. Consultar não usa seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando você usa cerca de 65% do limite de 5 horas. As verificações de novas mensagens continuam até você usar cerca de 90% do limite semanal; o restante do trabalho usa cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

O trabalho em segundo plano nunca usa GPT-6 Astra. Com um login do ChatGPT e uma versão do OpenClaw anterior à 2026.11.10, ele usa GPT-6.1 Sol, mesmo quando seu modelo principal é GPT-6.2 Sol: nesse caso, o GPT-6.2 não reutiliza as instruções armazenadas em cache, então consome mais do seu plano. A partir do OpenClaw 2026.11.10, o trabalho em segundo plano volta a usar seu modelo principal. Seus chats continuam usando o modelo que você escolheu.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com o ChatGPT, Haiku com o Claude) separa newsletters, promoções e avisos de aplicativos que claramente não precisam de atenção. Assim, as verificações usam menos do seu plano. Essas mensagens continuam aparecendo nas buscas. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificadas.

## Antes de atingir um limite

Se seu plano do ChatGPT tiver redefinições disponíveis, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano diminui: quando você usa cerca de 65% do limite de 5 horas ou 90% do limite semanal. A mensagem informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser redefinido. Se você não tiver redefinições disponíveis, nada novo será exibido.

Em uma Machine hospedada, sua Machine detecta e usa as redefinições assim que o Codex na sua Machine estiver conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

No topo do painel, você verá qual limite foi atingido e quando será redefinido. O trabalho fica aguardando e depois continua de onde parou. Nada se perde. Se seu plano do ChatGPT tiver redefinições disponíveis, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem o Codex conectado, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da sua primeira leitura, Tarefas informa isso, e a primeira leitura começa automaticamente assim que o limite for redefinido. Se a conta da sua chave de API ficar sem créditos, adicione créditos pelo seu provedor. A primeira leitura começará automaticamente em alguns minutos. Uma chave de API sem limites de uso consultáveis, como uma chave gratuita do Gemini, é considerada limitada quando o provedor continua recusando as solicitações: nesse caso, o trabalho aguarda meia hora entre as tentativas.

Quando o limite é atingido, uma Machine hospedada que oferece IA incluída pergunta uma vez: "Seu limite do ChatGPT foi atingido. Quer continuar com a IA incluída até ele ser redefinido?" **Use a IA incluída** permite que o trabalho continue na mesma hora. A mesma mensagem aparece na etapa de IA da página de configuração.

Seu próprio modelo continua sendo o principal: a IA incluída só o substitui enquanto o limite estiver ativo, e o painel informa: "Usando a IA incluída até que seu limite do ChatGPT seja redefinido às 18:30." Depois da redefinição, seu próprio modelo volta a ser usado automaticamente. Quando o uso incluído do mês acabar, o trabalho ficará aguardando como antes.

Quando a IA incluída for seu modelo principal e o uso do mês acabar, o trabalho aguardará até o início do novo mês. O topo do painel informa isso, por exemplo: "O limite de uso da IA incluída foi atingido. Será redefinido em 1º de jan." Para continuar antes disso, mude para seu próprio modelo em **Configurações**, **Modelo**.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assumirá quando um limite for atingido, sem deixar o trabalho aguardando. O topo do painel informa: "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, as pausas voltarão.

## Alterar o modelo principal

O modelo principal é usado no restante da The Machine. Em uma Machine hospedada, altere-o na página de configuração, em Sua IA, ou em **Alterar login**, em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
