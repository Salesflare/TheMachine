---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele se esforça para pensar e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: e5c778af4a0f6674
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você está conectado, por exemplo, pelo ChatGPT. A linha de cada modelo indica para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um único modelo faz tudo.

## IA incluída ou sua própria IA

Quando sua conta hospedada oferece essa opção, **IA** permite escolher **Incluída** ou **Sua própria IA** e trocar de opção quando quiser. A IA incluída não precisa de login e usa modelos menores, bons para o dia a dia: os rascunhos usam GPT-6.1 Terra, e todo o resto usa GPT-6 Luna. Sua própria IA usa os modelos mais poderosos do seu plano. A barra mostra quanto do uso incluído deste mês já foi consumido e quando ele é renovado.

**Sua própria IA** usa seu login do ChatGPT, Claude ou outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA da sua conta, onde você faz login. Até conectar um modelo seu, a IA incluída continua funcionando. Quando o uso incluído do mês acabar, **Conecte seu próprio modelo** também aparece ali. Ao mudar para a IA incluída depois que o limite do seu próprio plano for atingido, o trabalho pode continuar na hora: os limites do seu plano não se aplicam à IA incluída.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: respostas mais rápidas que as do GPT-6.1 Sol pelo mesmo preço.

Quando a The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em execução. Se a linha indicar que a renovação não está funcionando ou continuar falhando, seu login ainda funciona e a equipe fica sabendo. Se o ChatGPT encerrar sua sessão, **Precisa de você** avisa.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele termina cerca de quatro semanas depois que você fez login. Três dias antes, **Precisa de você** avisa, e você recebe um e-mail. Quando o login termina, você recebe uma notificação e também esse e-mail, caso ainda não tenha sido enviado. Até você entrar de novo, o trabalho em segundo plano fica pausado. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar seus chats para treinar os modelos por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para seus chats de tarefas e para a Ajuda. Você só vê os modelos e níveis disponíveis no seu login.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas é mais lento e consome mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A mudança vale a partir da próxima mensagem.

Para mudar isso em apenas um chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Escolha novamente a opção de Configurações para seguir as Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência usam cada um seu próprio modelo.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será renovado. Só olhar não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando o limite de 5 horas chega a cerca de 65%. As verificações de novas mensagens continuam até o limite semanal chegar a cerca de 90%; as outras tarefas usam cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

O trabalho em segundo plano nunca é executado no GPT-6 Astra. Com um login do ChatGPT e uma versão do OpenClaw anterior à 2026.11.10, ele usa GPT-6.1 Sol, mesmo quando seu modelo principal é GPT-6.2 Sol: nesse caso, o 6.2 não reutiliza as instruções em cache e consome mais do seu plano. A partir do OpenClaw 2026.11.10, o trabalho em segundo plano volta a usar seu modelo principal. Seus chats continuam usando o modelo que você escolheu.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com ChatGPT, Haiku com Claude) separa newsletters, promoções e avisos de aplicativos que claramente não exigem nenhuma ação. Assim, as verificações consomem menos do seu plano. Esses itens continuam aparecendo na busca. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificados.

## Antes de atingir um limite

Se ainda houver redefinições no seu plano do ChatGPT, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano fica mais lento: quando o limite de 5 horas chega a cerca de 65% ou o limite semanal chega a 90%. A mensagem informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser renovado. Se não houver redefinições, nada novo aparece.

Em uma Machine hospedada, sua Machine detecta e usa as redefinições quando o Codex na sua Machine está conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

No topo do painel, aparece qual limite foi atingido e quando será renovado. O trabalho fica pausado e depois continua de onde parou. Nada é perdido. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem o Codex conectado, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da sua primeira verificação, Tarefas avisa, e a primeira verificação começa automaticamente assim que o limite for renovado. Se a conta de uma chave de API ficar sem créditos, adicione créditos pelo serviço. A primeira verificação começa automaticamente em alguns minutos.

Uma Machine hospedada que oferece IA incluída pergunta quando o limite é atingido: "Seu limite do ChatGPT foi atingido. Quer continuar usando a IA incluída até ele ser renovado?" **Use a IA incluída** permite que seu trabalho continue na hora. A mesma mensagem aparece na etapa IA da sua página de configuração.

Seu próprio modelo continua sendo o principal: a IA incluída só o substitui enquanto o limite durar, e o painel mostra "Usando a IA incluída até seu limite do ChatGPT ser renovado às 18:30." Depois da renovação, seu próprio modelo volta a ser usado automaticamente. Quando o uso incluído do mês acabar, o limite volta a pausar o trabalho como antes.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou serviço, ele assume quando um limite é atingido, sem pausar o trabalho. No topo do painel, aparece "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, o trabalho volta a ser pausado.

## Mudar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, mude-o na página de configuração, em Sua IA, ou com **Alterar login**, em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
