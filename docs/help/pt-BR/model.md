---
title: Modelo
area: settings
summary: Saiba qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: b57673949ff04127
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem o trabalho e como você está conectado, por exemplo, pelo ChatGPT. A linha de cada modelo indica para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um só modelo faz tudo.

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e alternar entre elas quando quiser. A opção Incluída não exige login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra, e todo o resto usa GPT-6 Luna. Sua própria IA usa os modelos mais potentes do seu plano. A barra mostra quanto do uso incluído deste mês já foi consumido e quando ele será redefinido.

Com a opção Incluída, menos tarefas são preparadas com antecedência, para que o uso não acabe antes do fim do mês.

**Sua própria IA** usa seu login do ChatGPT, Claude ou de outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA na sua conta, onde você faz login. Até conectar um modelo próprio, a opção Incluída continua funcionando. Quando o uso incluído do mês acabar, **Conecte seu próprio modelo** também aparece ali. Ao mudar para a opção Incluída depois que o limite do seu plano próprio for atingido, o trabalho continua na hora: os limites do seu plano não se aplicam à opção Incluída.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: respostas mais rápidas que as do GPT-6.1 Sol pelo mesmo preço.

Quando a The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece antes do vencimento, em um momento tranquilo, nunca enquanto algo está em execução. Se a linha indicar que a renovação não está funcionando ou falha repetidamente, seu login continua funcionando e a equipe fica sabendo. Se o ChatGPT desconectar sua conta, **Precisa de você** avisa.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois que você fez login. Três dias antes, **Precisa de você** avisa e você recebe um e-mail. Quando o login expirar, você recebe uma notificação e, se ainda não tiver recebido, aquele e-mail. Até fazer login de novo, o trabalho em segundo plano fica aguardando. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinar modelos por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para seus chats de tarefas e para a Ajuda. Você só vê os modelos e níveis disponíveis no seu login.

Mais raciocínio ajuda a responder melhor às perguntas difíceis, mas é mais lento e consome mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais recursos. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A mudança vale a partir da próxima mensagem.

Para mudar o modelo ou o nível de raciocínio em apenas um chat, toque nessa opção abaixo da caixa de mensagem. Escolha Configurações novamente para usar as configurações gerais.

As verificações, seu perfil e os rascunhos preparados com antecedência usam seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanal de um plano do ChatGPT ou Claude, você verá quanto já usou e quando cada limite será redefinido. Só olhar nunca consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando o uso chega a cerca de 65% do limite de 5 horas. As verificações de mensagens novas continuam até cerca de 90% do limite semanal; outros trabalhos consomem cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

O trabalho em segundo plano nunca usa GPT-6 Astra. Com um login do ChatGPT e uma versão do OpenClaw anterior à 2026.11.10, ele usa GPT-6.1 Sol, mesmo que seu modelo principal seja GPT-6.2 Sol: nessa versão, o 6.2 não reutiliza as instruções em cache, então consome mais do seu plano. A partir do OpenClaw 2026.11.10, o trabalho em segundo plano volta a usar seu modelo principal. Seus chats continuam usando o modelo que você escolheu.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com o ChatGPT, Haiku com o Claude) separa newsletters, promoções e avisos de aplicativos que claramente não exigem atenção, para que as verificações consumam menos do seu plano. Essas mensagens continuam aparecendo nas buscas. Mensagens escritas por pessoas, cobranças, alertas de segurança e códigos de login sempre são verificadas.

## Antes de atingir um limite

Se ainda houver redefinições no seu plano do ChatGPT, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano fica mais lento: ao chegar a cerca de 65% do limite de 5 horas ou 90% do limite semanal. A mensagem mostra quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições disponíveis, nada novo aparece.

Em uma Machine hospedada, sua Machine detecta e usa as redefinições assim que o Codex na sua Machine estiver conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você faz login com um código, como no login do ChatGPT.

## Quando um limite é atingido

Na parte de cima do painel, aparece qual limite foi atingido e quando será redefinido. O trabalho fica aguardando e depois continua de onde parou. Nada se perde. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login do Codex, **Ativar redefinições** abre a página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da primeira verificação, Tarefas avisa, e a primeira verificação começa automaticamente quando o limite for redefinido. Se a conta de uma chave de API estiver sem créditos, adicione créditos no serviço: a primeira verificação começa automaticamente em alguns minutos. Uma chave de API sem limites de uso conhecidos, como uma chave gratuita do Gemini, é tratada como limitada se o serviço continuar recusando-a: nesse caso, o trabalho aguarda meia hora entre as tentativas.

Em uma Machine hospedada que oferece IA incluída, quando o limite é atingido, aparece esta pergunta: "Seu limite do ChatGPT foi atingido. Quer continuar com a IA incluída até o limite ser redefinido?" **Use a IA incluída** permite que o trabalho continue na hora. A mesma mensagem aparece na etapa de IA da página de configuração.

Seu modelo continua sendo o principal: a IA incluída só é usada enquanto o limite durar, e o painel mostra "Usando a IA incluída até o limite do ChatGPT ser redefinido às 18:30." Depois da redefinição, seu modelo volta a ser usado automaticamente. Quando o uso incluído do mês acabar, o trabalho fica aguardando como antes.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou serviço, ele assume quando um limite é atingido, sem interromper o trabalho. Na parte de cima do painel, aparece "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, as pausas voltam.

## Mudar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, mude-o na página de configuração, em Sua IA, ou em **Alterar login**, em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
