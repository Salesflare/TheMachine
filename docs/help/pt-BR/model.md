---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele se esforça para pensar e quanto do limite do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: de5e77a04b52f393
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem o trabalho e como você entrou, por exemplo, com o ChatGPT. A linha de cada modelo diz para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um único modelo faz tudo.

As IAs com que você conversa, como Claude ou ChatGPT conectado à sua Machine, são independentes: adicionar, trocar ou remover uma delas não muda nada aqui. Consulte [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e voltar atrás quando quiser. A opção Incluída não precisa de login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra e todo o resto, GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. Enquanto a opção Incluída estiver ativa, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será redefinido.

A barra fica cheia quando o que resta do mês não é suficiente para a próxima solicitação.

Com a opção Incluída, menos tarefas são preparadas com antecedência, num ritmo que evita consumir todo o uso do mês.

**Sua própria IA** usa seu login do ChatGPT, Claude ou outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA da sua conta, onde você faz login. Até conectar um modelo seu, a opção Incluída continua funcionando. Quando o uso incluído do mês acabar, **Conecte seu próprio modelo** também vai aparecer. Ao trocar para a opção Incluída depois de atingir o limite do seu plano, o trabalho pode continuar na hora: os limites do seu plano não se aplicam à opção Incluída.

Seu modelo só assume depois de responder a uma mensagem de teste. Se não responder, a opção Incluída continua funcionando e **IA** informa o motivo, como "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** faz uma nova tentativa com seu modelo.

Se uma Machine hospedada ficar sem uma IA funcionando, por exemplo, porque o login do ChatGPT ou Claude não foi concluído, isso será indicado em **Precisa de você**: **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: respostas mais rápidas que as do GPT-6.1 Sol pelo mesmo preço.

Se o login do ChatGPT expirar, **Precisa de você** informa isso. Durante seu horário de trabalho, sua Machine também avisa você uma vez por notificação no celular, Telegram e e-mail, de acordo com suas configurações. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso vale para os logins de outros modelos.

Quando The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em andamento. Se a linha indicar que a renovação não está funcionando ou continuar falhando, seu login ainda funciona e a equipe fica sabendo.

Em uma Machine hospedada, um login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois que você faz login. Três dias antes, **Precisa de você** informa isso e você recebe um e-mail. Quando o login expirar, você recebe uma notificação e, se ainda não tiver recebido, também aquele e-mail. Até você entrar de novo, o trabalho em segundo plano fica pausado. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinamento por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para os chats de tarefas e a Ajuda. Você só vê os modelos e níveis disponíveis no seu login.

Quando uma versão mais recente de um modelo que já está na sua lista é lançada, sua Machine pode adicioná-la ao seletor. Ela verifica isso diariamente e também depois de uma atualização ou de um login. O modelo atual continua selecionado, e um modelo que você remover continua removido. A IA incluída mantém os próprios modelos.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas é mais lento e usa mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A mudança vale a partir da próxima mensagem.

Para mudar o nível só em um chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Selecione novamente a opção de Configurações para seguir as Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência mantêm o próprio modelo.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será redefinido. Consultar essa informação não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando o limite de 5 horas chega a cerca de 65%. As verificações de novas mensagens continuam até o limite semanal chegar a cerca de 90%; os outros trabalhos usam cerca de um sétimo da semana por dia. Um login sem limites, como uma chave de API, nunca é pausado.

Se GPT Astra for seu modelo principal, o trabalho em segundo plano usa o Sol elegível mais recente da sua lista, do mesmo provedor. Se não houver nenhum Sol na lista, sua Machine adiciona um quando encontra um modelo elegível. Até lá, ou se você remover o único Sol, o trabalho em segundo plano continua usando seu modelo principal. Astra não é usado como alternativa para o trabalho em segundo plano. Seus chats continuam usando o modelo que você escolheu.

Com um login do ChatGPT e uma versão do OpenClaw anterior a 2026.11.10, o trabalho em segundo plano usa GPT-6.1 Sol no lugar de GPT-6.2 Sol, quando permitido. Nessa versão, GPT-6.2 Sol não reutiliza as instruções em cache e, por isso, consome mais do seu plano.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com ChatGPT, Haiku com Claude) separa newsletters, promoções e avisos de aplicativos que claramente não exigem nenhuma ação, para que as verificações consumam menos do seu plano. Essas mensagens continuam podendo ser encontradas na busca. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificados.

## Antes de atingir um limite

Se seu plano do ChatGPT ainda tiver redefinições disponíveis, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano fica mais lento: quando o limite de 5 horas chega a cerca de 65% ou o limite semanal chega a 90%. A mensagem informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até que o limite seja redefinido. Se não houver redefinições disponíveis, nada será exibido.

Em uma Machine hospedada, sua Machine detecta e usa as redefinições assim que o Codex na sua Machine estiver conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

Na parte de cima do painel, aparece qual limite foi atingido e quando ele será redefinido. O trabalho aguarda e depois continua de onde parou. Nada se perde. Se seu plano do ChatGPT tiver redefinições disponíveis, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login do Codex, **Ativar redefinições** abre a página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da sua primeira consulta, Tarefas informa isso, e a primeira consulta começa automaticamente assim que o limite for redefinido. Se a conta de uma chave de API estiver sem créditos, adicione créditos pelo provedor; a primeira consulta começa automaticamente em poucos minutos. Uma chave de API sem limites de uso disponíveis para consulta, como uma chave gratuita do Gemini, é considerada limitada quando o provedor continua recusando as solicitações: nesse caso, o trabalho aguarda meia hora entre as tentativas.

Os limites de uma chave gratuita são baixos demais para sua Machine, e esperar não resolve. Quando uma chave gratuita, ou uma chave do Gemini que não consegue fazer um teste curto, atinge o limite, **Precisa de você** mostra "Sua chave de IA está atingindo os limites continuamente, como acontece com chaves gratuitas." Use uma chave com cobrança ativada. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** troca de opção com um toque.

Se sua IA não responder ao teste curto a tempo ou se o OpenClaw ainda estiver iniciando, Tarefas mostra "Sua IA ainda não respondeu. Uma nova tentativa será feita em alguns minutos." Você não precisa fazer nada: o teste será executado de novo automaticamente.

Se o provedor de IA recusar sua chave de API ou a cobrança antes da sua primeira consulta, por exemplo, porque a chave foi excluída, a primeira consulta fica aguardando. **Precisa de você** mostra "Sua chave de API parou de funcionar. Confira os créditos, adicione uma nova chave ou use outra IA."

Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você cola uma nova chave, e **Use a IA incluída** troca de opção com um toque. Quando a nova chave responder a um teste curto, a primeira consulta começa automaticamente.

Para outros limites, uma Machine hospedada que oferece IA incluída pergunta uma vez quando o limite é atingido: "Seu limite do ChatGPT foi atingido. Quer continuar com a IA incluída até ele ser redefinido?" **Use a IA incluída** permite que o trabalho continue na hora. A mesma mensagem aparece na etapa de IA da página de configuração.

Seu modelo continua sendo o principal: a IA incluída só o substitui enquanto o limite estiver valendo, e o painel mostra "Usando a IA incluída até que seu limite do ChatGPT seja redefinido às 18:30." Depois da redefinição, seu modelo volta a assumir automaticamente. Quando o uso incluído do mês acabar, o trabalho ficará aguardando como antes.

Quando a IA incluída for seu modelo principal e o uso do mês acabar, o trabalho aguardará o início do novo mês, e a parte de cima do painel informará isso, por exemplo: "O limite de uso da IA incluída foi atingido. Será redefinido em 1º de janeiro." Troque para seu próprio modelo em **Configurações**, **Modelo** para continuar antes disso.

## Com uma alternativa

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido e nada fica aguardando. Na parte de cima do painel, aparece "Limite do ChatGPT atingido, usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, as pausas voltam.

Se o serviço de IA de uma tarefa estiver sobrecarregado ou parar de responder por um instante, a tarefa continua com um modelo alternativo que você configurou e que esteja funcionando, mesmo que já tenha começado a usar ferramentas. Se não houver um modelo alternativo funcionando, ela aguarda e tenta de novo por até seis horas. As novas tarefas continuam começando com o modelo que você costuma usar.

## Mudar o modelo principal

O modelo principal é usado no restante da The Machine. Em uma Machine hospedada, mude-o na página de configuração, em Sua IA, ou com **Alterar login** em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
