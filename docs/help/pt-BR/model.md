---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 35f8614d48350083
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você entrou na conta, por exemplo, com o ChatGPT. A linha de cada modelo informa para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um modelo faz tudo.

As IAs com que você conversa, como Claude ou ChatGPT conectados à sua Machine, são separadas. Adicionar, trocar ou remover uma delas não muda nada aqui. Veja [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## IA incluída ou sua própria IA

Quando sua conta hospedada oferece essa opção, **IA** permite escolher **Incluída** ou **Sua própria IA** e trocar de opção quando quiser. A IA incluída não precisa de login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra, e todo o resto usa GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. Enquanto a IA incluída está em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será redefinido.

A barra fica cheia quando o que resta do mês não é suficiente para a próxima solicitação.

Com a IA incluída, menos tarefas são preparadas como rascunhos com antecedência, em um ritmo que evita consumir todo o uso do mês.

**Sua própria IA** usa seu login do ChatGPT, Claude ou de outra IA. **Conecte seu próprio modelo** abre a seção Sua IA da sua conta, onde você entra. Até conectar uma IA própria, a IA incluída continua funcionando. Quando o uso incluído do mês acabar, **Conecte seu próprio modelo** também aparece ali. Se você mudar para a IA incluída depois de atingir o limite do seu plano próprio, o trabalho pode continuar na hora: os limites do seu plano não se aplicam à IA incluída.

Sua própria IA só assume depois de responder a uma mensagem de teste. Se ela não responder, a IA incluída continua funcionando e **IA** informa o motivo, por exemplo: "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** tenta usar sua própria IA mais uma vez.

Se uma Machine hospedada não tiver uma IA funcionando, por exemplo, depois de um login incompleto no ChatGPT ou Claude, isso aparece em **Precisa de você**: **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é o GPT-6.2 Sol: ele responde mais rápido que o GPT-6.1 Sol pelo mesmo preço.

Se seu login do ChatGPT expirar, **Precisa de você** avisa. Durante o horário de trabalho, sua Machine também envia um aviso uma vez por notificação no celular, Telegram e e-mail, conforme suas configurações. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso se aplica a outros logins de modelo.

Quando The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em execução. Se a linha disser que a renovação não está funcionando ou continuar falhando, seu login ainda funciona e a equipe fica sabendo.

Em uma Machine hospedada, um login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois de você entrar. Três dias antes, **Precisa de você** avisa e você recebe um e-mail. Quando o login expirar, você recebe uma notificação e, caso ainda não tenha recebido, aquele e-mail. Até entrar de novo, o trabalho em segundo plano fica pausado. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinamento por padrão: **Desativar o treinamento com seus dados** abre essa configuração no provedor, e **Feito** oculta a linha.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para os chats de tarefas e a Ajuda. Você só vê os modelos e níveis disponíveis no seu login.

Quando uma versão mais recente de um modelo que já está na sua lista é lançada, sua Machine pode adicioná-la ao seletor. Ela verifica diariamente e após uma atualização ou login. O modelo atual continua selecionado, e um modelo removido continua removido. A IA incluída mantém seus próprios modelos.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas é mais lento e usa mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A mudança vale a partir da próxima mensagem.

Para mudar essa opção só em um chat, toque no modelo ou nível de raciocínio abaixo da caixa de mensagem. Selecione novamente a opção de Configurações para seguir as Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência mantêm o próprio modelo.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será redefinido. Só consultar essa informação não usa seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando o limite de 5 horas chega a cerca de 65%. As verificações de novas mensagens continuam até o limite semanal chegar a cerca de 90%; os outros trabalhos usam cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca é pausado.

Se GPT Astra for seu modelo principal, o trabalho em segundo plano usa o Sol elegível mais recente da sua lista que seja do mesmo provedor. Se a lista não tiver um Sol, sua Machine adiciona um quando encontra um modelo elegível. Até isso acontecer, ou se você remover o único Sol, o trabalho em segundo plano continua usando seu modelo principal. Astra não é usado como alternativa para o trabalho em segundo plano. Seus chats continuam usando o modelo escolhido.

Com um login do ChatGPT e uma versão do OpenClaw anterior à 2026.11.10, o trabalho em segundo plano usa GPT-6.1 Sol no lugar do GPT-6.2 Sol, quando permitido. Nessa versão, o GPT-6.2 Sol não reutiliza as instruções em cache e, por isso, usa mais do seu plano.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com ChatGPT, Haiku com Claude) separa newsletters, promoções e avisos de apps que claramente não precisam de atenção, para que as verificações usem menos do seu plano. Eles continuam disponíveis na busca. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificados.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano do ChatGPT, a seção Tarefas mostra uma mensagem curta quando o trabalho em segundo plano desacelera: quando o limite de 5 horas chega a cerca de 65% ou o limite semanal chega a cerca de 90%. Ela informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirma. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições, nada novo aparece.

Em uma Machine hospedada, sua Machine detecta e usa as redefinições quando o Codex na sua Machine está conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

No topo do painel, aparece qual limite foi atingido e quando será redefinido. O trabalho fica pausado e depois continua de onde parou. Nada é perdido. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login do Codex, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da primeira verificação, Tarefas avisa, e a primeira verificação começa automaticamente assim que o limite for redefinido. Se a conta de uma chave de API estiver sem créditos, adicione créditos no provedor. A primeira verificação começa automaticamente em poucos minutos. Uma chave de API sem limites de uso disponíveis para consulta, como uma chave gratuita do Gemini, é considerada limitada quando o provedor continua recusando solicitações: nesse caso, o trabalho espera meia hora entre as tentativas.

Os limites de uma chave gratuita são baixos demais para sua Machine, e esperar não resolve. Quando uma chave gratuita, ou uma chave do Gemini que não consegue fazer um teste curto, atinge o limite, **Precisa de você** mostra "Sua chave de IA continua atingindo os limites, como acontece com chaves gratuitas." Use uma chave com cobrança ativada. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** troca de opção com um toque.

Se seu provedor de IA recusar sua chave de API antes da primeira verificação, por exemplo, porque ela foi excluída, a primeira verificação fica pausada. **Precisa de você** mostra "Sua chave de API parou de funcionar. Adicione uma nova chave ou use outra IA." Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você pode colar uma nova chave, e **Use a IA incluída** troca de opção com um toque. Assim que a nova chave responder a um teste curto, a primeira verificação começa automaticamente.

Para outros limites, uma Machine hospedada que oferece IA incluída pergunta uma vez quando o limite é atingido: "Seu limite do ChatGPT foi atingido. Quer continuar com a IA incluída até ele ser redefinido?" **Use a IA incluída** permite que o trabalho continue na hora. A mesma mensagem aparece na etapa de IA da sua página de configuração.

Seu modelo continua sendo o principal: a IA incluída só assume enquanto durar o limite, e o painel mostra "Usando a IA incluída até o limite do ChatGPT ser redefinido às 18:30." Depois da redefinição, seu próprio modelo assume novamente, de forma automática. Quando o uso incluído do mês acabar, o trabalho fica pausado como antes.

Quando a IA incluída é seu modelo principal e o uso do mês acaba, o trabalho espera até o mês seguinte, e o topo do painel avisa, por exemplo: "O limite de uso da IA incluída foi atingido. Será redefinido em 1º de janeiro." Para continuar antes disso, mude para seu próprio modelo em **Configurações**, **Modelo**.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido, e nada fica pausado. O topo do painel mostra "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, as pausas voltam.

Se o serviço de IA de uma tarefa estiver sobrecarregado ou parar de responder por pouco tempo, a tarefa continua usando um modelo alternativo configurado que esteja funcionando, mesmo que já tenha começado a usar ferramentas. Sem um modelo alternativo funcionando, ela espera e tenta de novo por até seis horas. Novas tarefas ainda começam com seu modelo habitual.

## Alterar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, mude-o na página de configuração, em Sua IA, ou em **Alterar login**, em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
