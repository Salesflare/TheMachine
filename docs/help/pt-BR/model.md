---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 3207943318029064
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você está conectado, por exemplo, com o ChatGPT. A linha de cada modelo indica para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um modelo faz tudo.

As IAs com que você conversa, como Claude ou ChatGPT conectados à sua Machine, são separadas. Adicionar, trocar ou remover uma delas não muda nada aqui. Veja [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e trocar de opção quando quiser. A IA incluída não exige login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra e todo o resto usa GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. Enquanto a IA incluída está em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será redefinido.

A barra fica cheia quando o que resta do mês não é suficiente para a próxima solicitação.

Com a IA incluída, menos tarefas são preparadas como rascunhos com antecedência, num ritmo que evita consumir todo o uso do mês.

**Sua própria IA** usa seu login do ChatGPT, Claude ou outra IA. **Conecte seu próprio modelo** abre a seção Sua IA da sua conta, onde você faz login. Até conectar uma IA própria, a IA incluída continua funcionando. Quando o uso incluído do mês acabar, **Conecte seu próprio modelo** também aparece ali. Se você trocar para a IA incluída depois de atingir o limite do seu próprio plano, o trabalho pode continuar na hora: os limites do seu plano não afetam a IA incluída.

Sua própria IA só assume depois de responder a uma mensagem de teste. Se ela não responder, a IA incluída continua funcionando e **IA** informa o motivo, como "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** faz uma nova tentativa com sua própria IA.

Se uma Machine hospedada ficar sem uma IA funcionando, por exemplo, porque o login do ChatGPT ou Claude não foi concluído, isso aparece em **Precisa de você**: **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: ele responde mais rápido que GPT-6.1 Sol pelo mesmo preço.

Se seu login do ChatGPT expirar, **Precisa de você** informa. Durante seu horário de trabalho, sua Machine também avisa uma vez por notificação no celular, Telegram e e-mail, de acordo com suas configurações. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso vale para os logins de outros modelos.

Quando The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em execução. Se a linha indicar que a renovação não está funcionando ou que continua falhando, seu login continua funcionando e a equipe fica sabendo.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois do login. Três dias antes, **Precisa de você** informa e você recebe um e-mail. Quando o login expirar, você recebe uma notificação e aquele e-mail, caso ainda não tenha sido enviado. O trabalho em segundo plano fica pausado até você entrar de novo. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinar modelos por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a mensagem.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para seus chats de tarefas e a Ajuda. Você só verá os modelos e níveis oferecidos pelo seu login.

Quando uma nova versão de um modelo que já está na sua lista for lançada, sua Machine poderá adicioná-la ao seletor. Ela verifica isso diariamente e depois de uma atualização ou login. O modelo atual continua selecionado, e um modelo removido por você continua removido. A IA incluída mantém seus próprios modelos.

Mais raciocínio melhora as respostas para perguntas difíceis, mas é mais lento e consome mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para mudar essa opção só em um chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Escolha novamente a opção de Configurações para seguir as Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência mantêm seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será redefinido. Só consultar essa informação não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando o uso chega a cerca de 65% do limite de 5 horas. As verificações de novas mensagens continuam até cerca de 90% do limite semanal; as outras tarefas usam cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca é pausado.

Se GPT Astra for seu modelo principal, o trabalho em segundo plano usa o modelo Sol elegível mais recente da sua lista, do mesmo provedor. Se não houver nenhum modelo Sol na lista, sua Machine adiciona um quando encontra um modelo elegível. Até lá, ou se você remover o único Sol, o trabalho em segundo plano continua usando seu modelo principal. Astra não é usado como modelo alternativo para o trabalho em segundo plano. Seus chats continuam usando o modelo escolhido por você.

Com um login do ChatGPT e uma versão do OpenClaw anterior a 2026.11.10, o trabalho em segundo plano usa GPT-6.1 Sol em vez de GPT-6.2 Sol, quando permitido. Nessa versão, GPT-6.2 Sol não reutiliza as instruções em cache e, por isso, consome mais do seu plano.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com ChatGPT, Haiku com Claude) separa newsletters, promoções e avisos de apps que claramente não exigem atenção, para que as verificações consumam menos do seu plano. Essas mensagens continuam aparecendo nas buscas. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificadas.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano do ChatGPT, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano fica mais lento: ao chegar a cerca de 65% do limite de 5 horas ou 90% do limite semanal. A mensagem informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até a redefinição daquele limite. Se não houver redefinições disponíveis, nada será exibido.

Em uma Machine hospedada, sua Machine detecta e usa redefinições quando o Codex na sua Machine está conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

Na parte superior do painel, aparece qual limite foi atingido e quando será redefinido. O trabalho fica aguardando e depois continua de onde parou. Nada é perdido. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login do Codex, **Ativar redefinições** abre a página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da primeira verificação, Tarefas informa isso, e a primeira verificação começa automaticamente quando o limite for redefinido. Se a conta da chave de API ficar sem créditos, adicione créditos no serviço. A primeira verificação começa automaticamente em alguns minutos. Uma chave de API sem limites de uso disponíveis para consulta, como uma chave gratuita do Gemini, é considerada limitada se o provedor continuar recusando as solicitações: nesse caso, o trabalho aguarda meia hora entre as tentativas.

Os limites de uma chave gratuita são baixos demais para sua Machine, e esperar não resolve. Quando uma chave gratuita, ou uma chave do Gemini que não aceita um teste curto, atinge o limite, **Precisa de você** informa: "Sua chave de IA continua atingindo os limites, como acontece com chaves gratuitas." Use uma chave com cobrança ativada. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** permite trocar na hora.

Se o provedor de IA recusar sua chave de API antes da primeira verificação, por exemplo, porque a chave foi excluída, a primeira verificação fica aguardando. **Precisa de você** informa: "Sua chave de API parou de funcionar. Adicione uma nova chave ou use outra IA." Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você cola uma nova chave, e **Use a IA incluída** permite trocar na hora. Assim que a nova chave responder a um teste curto, a primeira verificação começa automaticamente.

Para outros limites, uma Machine hospedada que oferece IA incluída pergunta quando o limite é atingido: "Seu limite do ChatGPT foi atingido. Quer continuar com a IA incluída até ele ser redefinido?" **Use a IA incluída** permite que o trabalho continue na hora. A mesma mensagem aparece na etapa de IA da sua página de configuração.

Seu próprio modelo continua sendo o principal: a IA incluída só o substitui enquanto o limite durar, e o painel informa: "Usando a IA incluída até seu limite do ChatGPT ser redefinido às 18:30." Depois da redefinição, seu próprio modelo volta a assumir automaticamente. Quando o uso incluído do mês acabar, o trabalho fica aguardando como antes.

Quando a IA incluída é seu modelo principal e o uso do mês acaba, o trabalho fica aguardando até o mês seguinte. Na parte superior do painel, aparece uma mensagem, como "Limite de uso da IA incluída atingido. Redefinição em 1º de janeiro." Para continuar antes disso, troque para seu próprio modelo em **Configurações**, **Modelo**.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido, e nada fica aguardando. Na parte superior do painel, aparece: "Limite do ChatGPT atingido, usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, o trabalho volta a ser pausado.

## Alterar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, altere-o na página de configuração, em Sua IA, ou usando **Alterar login** em **IA**. No seu próprio computador, veja [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
