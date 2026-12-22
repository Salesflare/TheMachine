---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: a7f5958c8b2930d4
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você está conectado, por exemplo, com o ChatGPT. A linha de cada modelo informa para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um único modelo faz tudo.

As IAs com que você conversa, como Claude ou ChatGPT conectado à sua Machine, são independentes: adicionar, trocar ou remover uma delas não muda nada aqui. Veja [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## IA incluída ou sua própria IA

Quando sua conta hospedada oferece essa opção, **IA** permite escolher **Incluída** ou **Sua própria IA** e trocar de opção quando quiser. A IA incluída não exige login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra, e todo o resto usa GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. Enquanto a IA incluída está em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será redefinido.

A barra aparece cheia quando o que resta do mês não é suficiente para a próxima solicitação.

Com a IA incluída, menos tarefas são preparadas como rascunho com antecedência, em um ritmo que evita consumir todo o uso do mês.

**Sua própria IA** usa seu login do ChatGPT, Claude ou outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA da sua conta, onde você faz login. Até conectar uma IA própria, a IA incluída continua funcionando. Quando o uso incluído do mês acabar, **Conecte seu próprio modelo** também aparecerá. Se você mudar para a IA incluída depois de atingir o limite do seu plano, o trabalho poderá continuar na hora: os limites do seu plano não se aplicam à IA incluída.

Sua própria IA só assume depois de responder a uma mensagem de teste. Se isso não acontecer, a IA incluída continua funcionando e **IA** informa o motivo, por exemplo, "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** faz uma nova tentativa com sua própria IA.

Se uma Machine hospedada ficar sem uma IA funcionando, por exemplo, porque o login do ChatGPT ou Claude não foi concluído, isso será informado no topo de **Tarefas**: **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** coloca o trabalho em andamento com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: ele responde mais rápido que GPT-6.1 Sol pelo mesmo preço.

Se sua sessão do ChatGPT terminar, **Precisa de você** informa isso. Durante o horário de trabalho, sua Machine também avisa uma vez por notificação no celular, Telegram e e-mail, de acordo com suas configurações. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso vale para o login de outros modelos.

Quando The Machine renova seu login do ChatGPT automaticamente, a linha informa **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em execução. Se a linha informar que a renovação não está funcionando ou continuar falhando, seu login ainda funciona e a equipe fica sabendo.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele termina cerca de quatro semanas depois do login. Três dias antes, **Precisa de você** informa isso, e você recebe um e-mail. Quando o login terminar, você receberá uma notificação, além do e-mail caso ainda não tenha sido enviado. Até entrar de novo, o trabalho em segundo plano fica aguardando. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinamento por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Direto no ChatGPT

Em um computador seu, sua Machine pode oferecer **Continuar com o ChatGPT** em **Configurações**, **Modelo** (desativado por enquanto, `chatgpt_own_sign_in` em config.json). O que você pedir vai direto para o ChatGPT, então as respostas chegam mais rápido: respostas, perguntas na Busca e na Ajuda e alterações em um rascunho. Como antes, isso conta para o limite do seu plano do ChatGPT.

Faça login pelo navegador no computador onde sua Machine está em execução. O login é feito na página do ChatGPT, e sua Machine mantém a sessão apenas nesse computador.

Depois de entrar, **Também para o trabalho que ela faz por conta própria** é uma segunda opção, desativada até você ativá-la: para revisões, briefings e rascunhos que sua Machine prepara.

**Gerenciar uso** abre as configurações do ChatGPT, onde você pode ver o que seus apps usaram e definir um limite para cada um. Quando aparece **Limite de uso atingido**, essas respostas ficam aguardando até o ChatGPT liberar mais uso.

**Sair** encerra a sessão no ChatGPT e no seu computador. Sua outra sessão do ChatGPT continua como está.

## Modelo e raciocínio para chats

Em **Chats**, escolha o modelo e o nível de raciocínio para seus chats de tarefas e para a Ajuda. Você só verá os modelos e níveis disponíveis no seu login.

Quando uma nova versão de um modelo que já está na sua lista for lançada, sua Machine poderá adicioná-la ao seletor. A lista é verificada diariamente e depois de uma atualização ou de um login. O modelo atual continua selecionado, e um modelo removido não volta a aparecer. A IA incluída mantém seus próprios modelos.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas é mais lento e usa mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para mudar essa opção em apenas um chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Escolha novamente a opção de Configurações para seguir as configurações gerais.

As verificações, seu perfil e os rascunhos preparados com antecedência mantêm seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais dos planos do ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será redefinido. Só consultar essas informações não usa seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando chega a cerca de 65% do limite de 5 horas. A verificação de mensagens novas continua até cerca de 90% do limite semanal; os outros trabalhos usam cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

Se GPT Astra for seu modelo principal, o trabalho em segundo plano usa o modelo Sol elegível mais recente da sua lista, do mesmo provedor. Se a lista não tiver nenhum Sol, sua Machine adicionará um quando encontrar um modelo elegível. Até lá, ou se você remover o único Sol, o trabalho em segundo plano continuará usando o modelo principal. Astra não é usado como alternativa para o trabalho em segundo plano. Seus chats continuam usando o modelo que você escolheu.

Com um login do ChatGPT e uma versão do OpenClaw anterior a 2026.11.10, o trabalho em segundo plano usa GPT-6.1 Sol no lugar de GPT-6.2 Sol, quando permitido. Nessa versão, GPT-6.2 Sol não reutiliza as instruções armazenadas em cache, então consome mais do seu plano.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com ChatGPT, Haiku com Claude) separa newsletters, promoções e avisos de apps que claramente não exigem atenção, para que as verificações consumam menos do seu plano. Essas mensagens continuam disponíveis na busca. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificadas.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano do ChatGPT, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano começa a desacelerar: quando chega a cerca de 65% do limite de 5 horas ou a 90% do limite semanal. A mensagem mostra quanto foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirma. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições disponíveis, nada novo aparecerá.

Em uma Machine hospedada, sua Machine vê e usa as redefinições quando o Codex está conectado na sua Machine à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

O topo do painel informa qual limite foi atingido e quando será redefinido. O trabalho fica aguardando e depois continua de onde parou. Nada é perdido. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login no Codex, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da sua primeira consulta, Tarefas informa isso, e a primeira consulta começa automaticamente quando o limite for redefinido. Se a conta de uma chave de API estiver sem créditos, adicione créditos pelo provedor. A primeira consulta começará automaticamente em alguns minutos. Uma chave de API sem limites de uso que possam ser consultados, como uma chave gratuita do Gemini, é considerada limitada quando o provedor continua recusando-a: nesse caso, o trabalho aguarda meia hora entre as tentativas.

Os limites de uma chave de nível gratuito são baixos demais para sua Machine, e esperar não resolve. Quando uma chave de nível gratuito, ou uma chave do Gemini que não consegue concluir um teste curto, atinge o limite, **Precisa de você** informa: "Sua chave de IA continua atingindo os limites, como acontece com chaves de nível gratuito." Use uma chave com cobrança ativada. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** troca de opção com um toque.

Se sua IA não responder ao teste curto a tempo ou se o OpenClaw ainda estiver iniciando, Tarefas informa: "Sua IA ainda não respondeu. Ela tentará de novo em alguns minutos." Você não precisa fazer nada: o teste será repetido automaticamente.

Se o provedor de IA recusar sua chave de API ou a cobrança antes da sua primeira consulta, por exemplo, porque a chave foi excluída, a primeira consulta fica aguardando. **Precisa de você** informa: "Sua chave de API parou de funcionar. Confira os créditos, adicione uma chave nova ou use outra IA."

Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você cola uma chave nova, e **Use a IA incluída** troca de opção com um toque. Quando a chave nova responder a um teste curto, a primeira consulta começará automaticamente.

Para outros limites, uma Machine hospedada que oferece IA incluída pergunta uma vez quando o limite é atingido: "Seu limite do ChatGPT foi atingido. Quer continuar com a IA incluída até o limite ser redefinido?" **Use a IA incluída** permite que seu trabalho continue na hora. A mesma mensagem aparece na etapa de IA da sua página de configuração.

Seu modelo continua sendo o principal: a IA incluída só assume enquanto o limite estiver valendo, e o painel informa: "Usando a IA incluída até o limite do ChatGPT ser redefinido às 18:30." Depois da redefinição, seu modelo assume de novo automaticamente. Quando o uso incluído do mês acabar, o trabalho ficará aguardando como antes.

Quando a IA incluída for seu modelo principal e o uso do mês acabar, o trabalho aguardará até o novo mês. O topo do painel informará isso, por exemplo: "Limite de uso da IA incluída atingido. Redefinição em 1º de jan." Para continuar antes disso, troque para seu próprio modelo em **Configurações**, **Modelo**.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido, e nada fica aguardando. O topo do painel informa: "Limite do ChatGPT atingido, usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, as pausas voltarão.

Se o serviço de IA de uma tarefa estiver sobrecarregado ou parar de responder por um tempo, a tarefa continua com um modelo alternativo funcionando que você configurou, mesmo que já tenha começado a usar ferramentas. Sem um modelo alternativo funcionando, ela aguarda e tenta de novo por até seis horas. Novas tarefas continuam começando com seu modelo habitual.

## Trocar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, troque-o na página de configuração, em Sua IA, ou com **Alterar login** em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
