---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 2ce0bdc7b0378a25
---
**Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você entrou, por exemplo, com o ChatGPT. A linha de cada modelo diz para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos** quando um único modelo faz tudo.

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e trocar de opção a qualquer momento. A IA incluída não precisa de login e usa modelos menores, adequados para o dia a dia: GPT-6.1 Terra faz os rascunhos e GPT-6 Luna faz todo o resto. Sua própria IA usa os modelos mais potentes do seu plano. Enquanto a IA incluída está em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será redefinido.

A barra fica cheia quando o que resta do mês não é suficiente para a próxima solicitação.

Com a IA incluída, menos tarefas são preparadas como rascunho com antecedência, em um ritmo que evita consumir todo o uso do mês.

**Sua própria IA** usa seu login do ChatGPT, Claude ou de outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA da sua conta, onde você entra. Até conectar um modelo seu, a IA incluída continua funcionando. Quando o uso da IA incluída no mês acabar, **Conecte seu próprio modelo** também será exibido. Se você mudar para a IA incluída depois de atingir o limite do seu plano, o trabalho pode continuar na hora: os limites do seu plano não afetam a IA incluída.

Sua própria IA só assume depois de responder a uma mensagem de teste. Se ela não responder, a IA incluída continua funcionando e **IA** informa o motivo, por exemplo: "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** tenta usar seu próprio modelo mais uma vez.

Se uma Machine hospedada ficar sem uma IA funcionando, por exemplo, depois de um login no ChatGPT ou Claude que não foi concluído, isso será indicado em **Precisa de você**: **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: ele responde mais rápido que GPT-6.1 Sol pelo mesmo preço.

Se sua sessão do ChatGPT terminar, **Precisa de você** informa. Durante o horário de trabalho, sua Machine também avisa uma vez por notificação no celular, Telegram e e-mail, de acordo com suas configurações. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso vale para os logins de outros modelos.

Quando a The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em execução. Se a linha indicar que a renovação não está funcionando ou continuar falhando, seu login ainda funciona e a equipe fica sabendo.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele termina cerca de quatro semanas depois de você entrar. Três dias antes, **Precisa de você** avisa, e você recebe um e-mail. Quando o login terminar, você recebe uma notificação, além do e-mail caso ainda não tenha sido enviado. Até entrar de novo, o trabalho em segundo plano fica pausado. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar seus chats para treinar os modelos por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para os chats de tarefas e para a Ajuda. Você só verá os modelos e níveis disponíveis no seu login.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas leva mais tempo e usa mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais do seu plano. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para mudar a configuração de um único chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Selecione novamente a opção de Configurações para seguir as configurações gerais.

As verificações, seu perfil e os rascunhos preparados com antecedência usam seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, a tela mostra quanto já foi usado e quando cada limite será redefinido. Só consultar a tela não usa seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele é pausado quando chega a cerca de 65% do limite de 5 horas. As verificações de mensagens novas continuam até cerca de 90% do limite semanal. Os outros trabalhos usam cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca é pausado.

O trabalho em segundo plano nunca usa GPT-6 Astra. Com um login do ChatGPT e uma versão do OpenClaw anterior à 2026.11.10, ele usa GPT-6.1 Sol, mesmo quando seu modelo principal é GPT-6.2 Sol: nessa versão, o GPT-6.2 não reutiliza as instruções em cache e, por isso, usa mais do seu plano. A partir do OpenClaw 2026.11.10, o trabalho em segundo plano volta a usar seu modelo principal. Seus chats continuam usando o modelo que você escolheu.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com o ChatGPT, Haiku com o Claude) separa newsletters, promoções e avisos de aplicativos que claramente não exigem atenção. Assim, as verificações usam menos do seu plano. Essas mensagens continuam aparecendo nas buscas. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificadas.

## Antes de atingir um limite

Se seu plano do ChatGPT tiver redefinições disponíveis, Tarefas mostra uma mensagem breve quando o trabalho em segundo plano fica mais lento: ao chegar a cerca de 65% do limite de 5 horas ou 90% do limite semanal. A mensagem informa quanto foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições disponíveis, nada novo será exibido.

Em uma Machine hospedada, sua Machine detecta e usa as redefinições assim que o Codex na sua Machine estiver conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

Na parte de cima do painel, aparece qual limite foi atingido e quando ele será redefinido. O trabalho fica pausado e depois continua de onde parou. Nada é perdido. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem o Codex conectado, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes de você conferir pela primeira vez, Tarefas informa isso, e a primeira verificação começa sozinha assim que o limite for redefinido. Se a conta de uma chave de API ficar sem créditos, adicione créditos pelo serviço. A primeira verificação começa sozinha em poucos minutos. Uma chave de API sem limites de uso disponíveis, como uma chave gratuita do Gemini, é considerada limitada se o serviço continuar recusando as solicitações. Nesse caso, o trabalho espera meia hora entre as tentativas.

Quando o limite é atingido em uma Machine hospedada que oferece IA incluída, você recebe esta pergunta: "Seu limite do ChatGPT foi atingido. Quer continuar com a IA incluída até a redefinição?" **Use a IA incluída** permite que seu trabalho continue na hora. A mesma mensagem aparece na etapa de IA da sua página de configuração.

Seu próprio modelo continua sendo o principal. A IA incluída só o substitui enquanto o limite estiver ativo, e o painel informa: "Usando a IA incluída até a redefinição do seu limite do ChatGPT às 18:30." Depois da redefinição, seu modelo volta a assumir automaticamente. Quando o uso da IA incluída no mês acabar, o trabalho volta a ficar pausado como antes.

Quando a IA incluída é seu modelo principal e o uso do mês acaba, o trabalho espera até o mês seguinte. A parte de cima do painel informa isso, por exemplo: "Limite de uso da IA incluída atingido. Redefinição em 1º de jan." Para continuar antes disso, troque para seu próprio modelo em Configurações, **Modelo**.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou serviço, ele assume quando um limite é atingido, e o trabalho não fica pausado. A parte de cima do painel informa: "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, o trabalho volta a ser pausado.

## Alterar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, altere-o na página de configuração, em Sua IA, ou use **Alterar login** em **IA**. No seu computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
