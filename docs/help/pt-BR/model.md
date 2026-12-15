---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: c88f881ec6ca5322
---
**Configurações**, **Modelo** mostra quais modelos de IA fazem o trabalho e como você entrou, por exemplo, com o ChatGPT. A linha de cada modelo informa para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um modelo faz tudo.

As IAs com que você conversa, como Claude ou ChatGPT conectados à sua Machine, são separadas. Adicionar, trocar ou remover uma delas não muda nada aqui. Veja [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## IA incluída ou sua própria IA

Quando sua conta hospedada oferece essa opção, **IA** permite escolher **Incluída** ou **Sua própria IA** e trocar de opção quando quiser. A IA incluída não precisa de login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra e todo o resto, GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. Enquanto a IA incluída estiver em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será redefinido.

A barra fica cheia quando o que resta do mês já não é suficiente para a próxima solicitação.

Com a IA incluída, menos tarefas são preparadas com antecedência, num ritmo que evita consumir todo o uso do mês.

**Sua própria IA** usa seu login do ChatGPT, Claude ou outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA da sua conta, onde você entra. Até conectar uma IA sua, a IA incluída continua funcionando. Quando o uso incluído do mês acabar, **Conecte seu próprio modelo** também será exibido ali. Se você trocar para a IA incluída depois de atingir o limite do seu plano, o trabalho continua na hora: os limites do seu plano não se aplicam à IA incluída.

Sua IA só assume quando responde a uma mensagem de teste. Se não responder, a IA incluída continua funcionando e **IA** informa o motivo, por exemplo, "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** solicita mais uma vez uma resposta da sua IA.

Se uma Machine hospedada estiver sem uma IA funcionando, por exemplo, porque o login do ChatGPT ou Claude não foi concluído, isso aparece em **Precisa de você**. **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: respostas mais rápidas que com GPT-6.1 Sol pelo mesmo preço.

Se o login do ChatGPT expirar, **Precisa de você** avisa. Durante o horário de trabalho, sua Machine também envia um aviso uma vez por notificação no celular, Telegram e e-mail, de acordo com suas configurações. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso se aplica a outros logins de modelos.

Quando a The Machine renova seu login do ChatGPT, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em execução. Se a linha informar que a renovação não está funcionando ou que continua falhando, seu login ainda funciona e a equipe fica sabendo do problema.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois que você entra. Três dias antes, **Precisa de você** avisa e você recebe um e-mail. Quando o login expirar, você recebe uma notificação e, se ainda não tiver recebido, aquele e-mail. Até entrar de novo, o trabalho em segundo plano fica aguardando. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinar modelos por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para seus chats de tarefas e para a Ajuda. Você só verá os modelos e níveis disponíveis no seu login.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas é mais lento e consome mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais recursos. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A mudança vale a partir da próxima mensagem.

Para mudar essa opção em apenas um chat, toque no modelo ou nível de raciocínio abaixo da caixa de mensagem. Selecione novamente a opção de Configurações para seguir as Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência usam cada um seu próprio modelo.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será redefinido. Só consultar as informações não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando o limite de 5 horas chega a cerca de 65%. As verificações de novas mensagens continuam até o limite semanal chegar a cerca de 90%. O restante do trabalho usa cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

O trabalho em segundo plano nunca é executado no GPT-6 Astra. Com um login do ChatGPT e uma versão do OpenClaw anterior à 2026.11.10, ele usa GPT-6.1 Sol, mesmo quando o modelo principal é GPT-6.2 Sol. Nesse caso, o GPT-6.2 não reutiliza as instruções em cache, então consome mais do seu plano. A partir do OpenClaw 2026.11.10, o trabalho em segundo plano volta a usar seu modelo principal. Seus chats continuam usando o modelo que você escolheu.

Antes de uma verificação, um modelo menor (GPT-6 Luna com ChatGPT, Haiku com Claude) separa newsletters, promoções e avisos de apps que claramente não precisam de atenção, para que as verificações usem menos do seu plano. Eles continuam aparecendo na busca. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificados.

## Antes de atingir um limite

Se seu plano do ChatGPT ainda tiver redefinições disponíveis, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano começa a ficar mais lento: quando o limite de 5 horas chega a cerca de 65% ou o limite semanal chega a cerca de 90%. A mensagem informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições disponíveis, nada novo será exibido.

Em uma Machine hospedada, sua Machine detecta e usa as redefinições quando o Codex na sua Machine está conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na sua página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

Na parte de cima do painel, aparece qual limite foi atingido e quando ele será redefinido. O trabalho aguarda e depois continua de onde parou. Nada se perde. Se seu plano do ChatGPT tiver redefinições disponíveis, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login no Codex, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da sua primeira consulta, Tarefas avisa, e a primeira consulta começa automaticamente assim que o limite for redefinido. Se a conta de uma chave de API estiver sem créditos, adicione créditos pelo serviço. A primeira consulta começa automaticamente em alguns minutos. Uma chave de API sem limites de uso disponíveis para consulta, como uma chave gratuita do Gemini, é considerada limitada quando o serviço continua recusando-a. Nesse caso, o trabalho aguarda meia hora entre as tentativas.

Os limites de uma chave gratuita são baixos demais para sua Machine, e esperar não resolve o problema. Quando uma chave gratuita, ou uma chave do Gemini que não consegue concluir um teste curto, atinge o limite, **Precisa de você** informa: "Sua chave de IA está atingindo os limites repetidamente, como acontece com chaves gratuitas." Use uma chave com cobrança ativada. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** troca de opção com um toque.

Se o serviço de IA recusar sua chave de API antes da primeira consulta, por exemplo, porque a chave foi excluída, a primeira consulta fica aguardando. **Precisa de você** informa: "Sua chave de API parou de funcionar. Adicione uma nova chave ou use outra IA." Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você pode colar uma nova chave, e **Use a IA incluída** troca de opção com um toque. Assim que a nova chave responder a um teste curto, a primeira consulta começa automaticamente.

Para outros limites, uma Machine hospedada que oferece a IA incluída pergunta quando o limite é atingido: "O limite do ChatGPT foi atingido. Quer continuar com a IA incluída até ele ser redefinido?" **Use a IA incluída** permite que o trabalho continue na hora. A mesma mensagem aparece na etapa de IA da sua página de configuração.

Seu modelo continua sendo o principal: a IA incluída só o substitui enquanto o limite estiver ativo, e o painel informa: "Usando a IA incluída até o limite do ChatGPT ser redefinido às 18:30." Depois da redefinição, seu modelo volta a assumir automaticamente. Quando o uso incluído do mês acabar, o trabalho volta a aguardar como antes.

Quando a IA incluída for seu modelo principal e o uso do mês acabar, o trabalho aguarda até o próximo mês, e a parte de cima do painel informa isso, por exemplo: "O limite de uso da IA incluída foi atingido. Será redefinido em 1º de janeiro." Para continuar antes disso, troque para seu próprio modelo em **Configurações**, **Modelo**.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou serviço, ele assume quando um limite é atingido, e nada fica aguardando. Na parte de cima do painel, aparece: "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, as pausas voltam.

## Trocar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, troque o modelo na sua página de configuração, em Sua IA, ou em **Alterar login**, em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
