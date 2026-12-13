---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 3ae29b050dcdb1f1
---
**Configurações**, **Modelo** mostra quais modelos de IA fazem o trabalho e como você entrou, por exemplo, com o ChatGPT. A linha de cada modelo informa para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um só modelo faz tudo.

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e alternar entre elas quando quiser. A IA incluída não exige login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra, e todo o resto, GPT-6 Luna. Sua própria IA usa os modelos mais potentes do seu plano. Enquanto a IA incluída estiver em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será redefinido.

A barra aparece cheia quando o que resta do mês é pouco demais para a próxima solicitação.

Com a IA incluída, menos tarefas são preparadas como rascunho com antecedência, num ritmo que evita consumir todo o uso do mês.

**Sua própria IA** usa o login da sua conta do ChatGPT, Claude ou outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA na sua conta, onde você faz login. Até conectar um modelo seu, a IA incluída continua funcionando. Quando o uso incluído no mês acabar, **Conecte seu próprio modelo** também aparece ali. Se você mudar para a IA incluída depois de atingir o limite do seu plano, o trabalho pode continuar na hora: os limites do seu plano não afetam a IA incluída.

Sua própria IA só assume o trabalho depois de responder a uma mensagem de teste. Se ela não responder, a IA incluída continua funcionando, e **IA** informa o motivo, como "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** faz uma nova tentativa com sua própria IA.

Se uma Machine hospedada ficar sem uma IA funcionando, por exemplo, porque o login do ChatGPT ou Claude não foi concluído, isso aparece em **Precisa de você**. **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: ele responde mais rápido que GPT-6.1 Sol pelo mesmo preço.

Se o login do ChatGPT expirar, **Precisa de você** avisa. Durante o horário de trabalho, sua Machine também envia um aviso uma vez por notificação no celular, Telegram e e-mail, conforme suas configurações. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso se aplica aos logins de outros modelos.

Quando a The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação é feita antes do vencimento, em um momento tranquilo, nunca enquanto algo estiver em andamento. Se a linha informar que a renovação não está ativa ou continuar falhando, seu login ainda funciona, e a equipe fica sabendo do problema.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois do login. **Precisa de você** avisa com três dias de antecedência, e você recebe um e-mail. Quando o login expirar, você recebe uma notificação e, se ainda não tiver recebido, o e-mail. O trabalho em segundo plano fica pausado até você entrar de novo. **Entrar de novo** resolve o problema em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinar modelos por padrão. **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para os chats de tarefas e para a Ajuda. Você só verá os modelos e níveis disponíveis no seu login.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas é mais lento e consome mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais. Uma Machine nova começa com **Raciocínio baixo**: bons resultados com um consumo bem menor do seu plano. A mudança vale a partir da próxima mensagem.

Para alterar a configuração de apenas um chat, toque no modelo ou nível de raciocínio abaixo da caixa de mensagem. Escolha novamente a opção Configurações para seguir as configurações gerais.

As verificações, seu perfil e os rascunhos preparados com antecedência usam cada um seu próprio modelo.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será redefinido. Consultar essas informações não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando o limite de 5 horas chega a cerca de 65%. As verificações de mensagens novas continuam até o limite semanal chegar a cerca de 90%; os outros trabalhos usam cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca é pausado.

O trabalho em segundo plano nunca é executado no GPT-6 Astra. Com um login do ChatGPT e uma versão do OpenClaw anterior à 2026.11.10, ele usa GPT-6.1 Sol, mesmo quando seu modelo principal é GPT-6.2 Sol: nesse caso, o 6.2 não reutiliza as instruções em cache e consome mais do seu plano. A partir do OpenClaw 2026.11.10, o trabalho em segundo plano volta a usar seu modelo principal. Seus chats continuam usando o modelo escolhido por você.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com o ChatGPT, Haiku com o Claude) separa newsletters, promoções e avisos de apps que claramente não exigem ação, para que as verificações consumam menos do seu plano. Essas mensagens continuam aparecendo nas buscas. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificadas.

## Antes de atingir um limite

Se seu plano do ChatGPT ainda tiver redefinições disponíveis, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano começa a ficar mais lento: quando o limite de 5 horas chega a cerca de 65% ou o semanal chega a cerca de 90%. A mensagem informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições disponíveis, nada será exibido.

Em uma Machine hospedada, sua Machine detecta e usa as redefinições quando o Codex na sua Machine está conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

No topo do painel, aparece qual limite foi atingido e quando será redefinido. O trabalho fica pausado e depois continua de onde parou. Nada é perdido. Se seu plano do ChatGPT tiver redefinições disponíveis, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login no Codex, **Ativar redefinições** abre a página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da sua primeira consulta, Tarefas avisa, e a primeira consulta começa automaticamente quando o limite for redefinido. Se a conta da chave de API estiver sem créditos, adicione créditos no serviço. A primeira consulta começará automaticamente em alguns minutos. Uma chave de API sem limites de uso disponíveis para consulta, como uma chave gratuita do Gemini, é considerada limitada quando o serviço continua recusando solicitações: nesse caso, o trabalho espera meia hora entre as tentativas.

Os limites de uma chave gratuita são baixos demais para sua Machine, e esperar não resolve. Quando uma chave gratuita, ou uma chave do Gemini que não consegue executar um teste curto, atinge o limite, **Precisa de você** mostra "Sua chave de IA está atingindo os limites repetidamente, como acontece com chaves gratuitas." Use uma chave com cobrança ativada. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** muda para ela com um toque.

Para outros limites, uma Machine hospedada que oferece IA incluída pergunta quando o limite é atingido: "Seu limite do ChatGPT foi atingido. Quer continuar usando a IA incluída até o limite ser redefinido?" **Use a IA incluída** permite que seu trabalho continue na hora. A mesma mensagem aparece na etapa de IA da página de configuração.

Seu próprio modelo continua sendo o principal: a IA incluída só assume enquanto durar o limite, e o painel mostra "Usando a IA incluída até seu limite do ChatGPT ser redefinido às 18:30." Quando o limite for redefinido, seu próprio modelo volta a assumir automaticamente. Quando o uso da IA incluída no mês acabar, o trabalho fica pausado como antes.

Quando a IA incluída é seu modelo principal e o uso do mês acaba, o trabalho espera até o início do novo mês, e o topo do painel avisa, por exemplo: "O limite de uso da IA incluída foi atingido. Será redefinido em 1º de janeiro." Mude para seu próprio modelo em Configurações, **Modelo**, para continuar antes disso.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou serviço, ele assume quando um limite é atingido, e o trabalho não fica pausado. O topo do painel mostra "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, as pausas voltam.

## Alterar o modelo principal

O modelo principal é usado no restante da The Machine. Em uma Machine hospedada, altere-o na página de configuração, em Sua IA, ou em **Alterar login**, em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
