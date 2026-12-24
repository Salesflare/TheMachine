---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 7bedea13f4bd5d01
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você está conectado, por exemplo, pelo ChatGPT. A linha de cada modelo indica para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um único modelo faz tudo.

As IAs com que você conversa, como Claude ou ChatGPT conectado à sua Machine, são independentes: adicionar, trocar ou remover uma delas não altera nada aqui. Consulte [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e trocar de opção quando quiser. A opção incluída não exige login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra e todo o resto usa GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. Enquanto a IA incluída estiver em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será redefinido.

A barra aparece cheia quando o que resta do mês não é suficiente para a próxima solicitação.

Com a IA incluída, menos tarefas são preparadas como rascunho com antecedência, num ritmo que evita que o limite mensal seja atingido.

**Sua própria IA** usa seu login do ChatGPT, Claude ou de outra IA. **Conecte seu próprio modelo** abre a seção Sua IA na sua conta, onde você faz login. Até conectar uma IA sua, **IA** informa isso e a opção incluída continua funcionando. Quando o uso incluído do mês acabar e você ainda não tiver uma IA própria, **Conecte seu próprio modelo** também aparece ali.

Ao mudar para a IA incluída depois de atingir o limite do seu plano, o trabalho pode continuar na hora: os limites do seu plano não se aplicam à IA incluída.

Sua própria IA só assume quando responde a uma mensagem de teste. Se ela não responder, a IA incluída continua funcionando e **IA** informa o motivo, por exemplo: "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** faz uma nova tentativa com sua própria IA.

Se uma Machine hospedada estiver sem uma IA funcionando, por exemplo, porque o login do ChatGPT ou Claude não foi concluído, isso aparece no topo de **Tarefas**: **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: respostas mais rápidas que com GPT-6.1 Sol pelo mesmo preço.

Se o login do ChatGPT expirar, **Precisa de você** informa isso. Durante o horário de trabalho, sua Machine também avisa uma vez por notificação no celular, Telegram e e-mail, de acordo com suas configurações. Se você ainda estiver desconectado três dias depois, receberá mais um e-mail informando quantas mensagens estão esperando. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso vale para logins de outros modelos.

Quando The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, e nunca enquanto algo estiver em andamento. Se a linha indicar que a renovação não está funcionando ou continuar falhando, seu login ainda funciona e a equipe fica sabendo.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois do login. Três dias antes, **Precisa de você** informa isso e você recebe um e-mail. Quando o login expirar, você receberá uma notificação e também aquele e-mail, caso ainda não tenha sido enviado. Até você entrar de novo, o trabalho em segundo plano fica em espera. **Entrar de novo** resolve isso em uma etapa e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinar modelos por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Direto no ChatGPT

Em um computador seu, sua Machine pode mostrar **Continuar com o ChatGPT** em **Configurações**, **Modelo** (desativado por enquanto, `chatgpt_own_sign_in` em config.json). O que você pedir vai direto para o ChatGPT, para receber respostas mais rápidas: respostas, perguntas em Buscar e Ajuda e alterações em um rascunho. Como antes, isso conta para o seu plano do ChatGPT.

Sua pergunta e as mensagens necessárias para respondê-la são enviadas à OpenAI. Uma pergunta feita por alguém da sua Família nunca usa esse login.

O login é feito na página do próprio ChatGPT. No app da The Machine, no celular ou computador, e no computador em que sua Machine está rodando, o login é retomado automaticamente. Em outro navegador, você copia um endereço no final: depois de confirmar, aparece uma página que não abre. Copie o endereço dela e cole em **Configurações**, **Modelo**.

Sua Machine mantém o login apenas no próprio computador. Depois de entrar, você pode ver essa sessão e sair dela em qualquer dispositivo.

Um plano ChatGPT Business precisa de uma configuração primeiro: um administrador global acessa [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e define **Use ChatGPT plan** como **Allowed**. Até lá, o ChatGPT informa que sua organização restringe o acesso. Você não é o administrador? **Copiar uma mensagem para enviar** mostra o texto para encaminhar. Depois, pressione **Continuar com o ChatGPT** de novo.

Depois de entrar, **Também para o trabalho que ela faz por conta própria** é uma segunda opção, desativada até você ativá-la: ela vale para análises, resumos e rascunhos preparados pela The Machine. Essas mensagens também são enviadas à OpenAI.

**Gerenciar uso** abre as configurações do ChatGPT, onde você pode ver o uso dos seus apps e definir um limite para cada um. Quando aparece **Limite de uso atingido**, essas respostas ficam em espera até o ChatGPT ter disponibilidade novamente.

**Sair** encerra a sessão ali e no seu computador. Seu outro login do ChatGPT continua como está.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para seus chats de tarefas e para a Ajuda. Você só verá os modelos e níveis oferecidos pelo seu login.

Quando uma versão mais recente de um modelo que já está na sua lista é lançada, sua Machine pode adicioná-la ao seletor. A verificação acontece diariamente e depois de uma atualização ou de um login. O modelo selecionado continua selecionado, e um modelo removido continua removido. A IA incluída mantém seus próprios modelos.

Mais raciocínio ajuda a responder melhor perguntas difíceis, mas demora mais e consome mais do seu plano. **Raciocínio ultra** usa assistentes para as perguntas mais difíceis e consome mais ainda. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para mudar a configuração de um único chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Selecione a opção de Configurações novamente para seguir as configurações gerais.

As verificações, seu perfil e os rascunhos preparados com antecedência usam seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, a página mostra quanto foi usado e quando cada limite será redefinido. Consultar essas informações não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando o limite de 5 horas chega a cerca de 65%. As verificações de novas mensagens continuam até o limite semanal chegar a cerca de 90%; os outros trabalhos consomem cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca é pausado.

Se GPT Astra for seu modelo principal, o trabalho em segundo plano usa o modelo Sol mais recente disponível na sua lista do mesmo provedor. Se a lista não tiver um Sol, sua Machine adiciona um quando encontra um modelo disponível. Até lá, ou se você remover o único Sol, o trabalho em segundo plano continua usando seu modelo principal. Astra não é usado como alternativa para o trabalho em segundo plano. Seus chats continuam usando o modelo escolhido.

Com um login do ChatGPT e uma versão do OpenClaw anterior a 2026.11.10, o trabalho em segundo plano usa GPT-6.1 Sol no lugar de GPT-6.2 Sol, quando permitido. Nessa versão, GPT-6.2 Sol não reutiliza as instruções armazenadas em cache e, por isso, consome mais do seu plano.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com ChatGPT, Haiku com Claude) separa newsletters, promoções e avisos de apps que claramente não exigem nenhuma ação, para que as verificações consumam menos do seu plano. Essas mensagens continuam disponíveis na busca. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificados.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano do ChatGPT, Tarefas mostra uma mensagem breve quando o trabalho em segundo plano fica mais lento: quando o limite de 5 horas chega a cerca de 65% ou o limite semanal chega a 90%. A mensagem informa quanto foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até que o limite seja redefinido. Se não houver redefinições, nada novo aparece.

Em uma Machine hospedada, sua Machine detecta e usa as redefinições depois que o Codex na sua Machine estiver conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

O topo do painel informa qual limite foi atingido e quando será redefinido. O trabalho fica em espera e depois continua de onde parou. Nada é perdido. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login no Codex, **Ativar redefinições** abre a página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da sua primeira consulta, Tarefas informa isso, e a primeira consulta começa automaticamente quando o limite for redefinido. Se a conta de uma chave de API estiver sem créditos, adicione créditos pelo provedor; a primeira consulta começa automaticamente em alguns minutos. Uma chave de API sem limites de uso disponíveis para consulta, como uma chave gratuita do Gemini, é tratada como limitada quando o provedor continua recusando as solicitações: o trabalho fica em espera por meia hora entre as tentativas.

Os limites de uma chave gratuita são baixos demais para sua Machine, e esperar não resolve. Quando uma chave gratuita, ou uma chave do Gemini que não consegue concluir um teste curto, atinge o limite, **Precisa de você** informa: "Sua chave de IA continua atingindo os limites, como acontece com chaves gratuitas." Use uma chave com faturamento ativado. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** permite trocar com um toque.

Se sua IA não responder ao teste curto a tempo ou ainda estiver iniciando, Tarefas informa: "Sua IA ainda não respondeu. Vamos tentar de novo em alguns minutos." Você não precisa fazer nada: o teste é repetido automaticamente.

Se o provedor de IA recusar sua chave de API ou o faturamento antes da sua primeira consulta, por exemplo, porque a chave foi excluída, a consulta fica em espera. **Precisa de você** informa: "Sua chave de API parou de funcionar. Verifique seus créditos, adicione uma nova chave ou use outra IA."

Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você cola uma nova chave, e **Use a IA incluída** permite trocar com um toque. Quando a nova chave responde a um teste curto, a primeira consulta começa automaticamente.

Para outros limites, uma Machine hospedada que oferece IA incluída pergunta, quando o limite é atingido: "Seu limite do ChatGPT foi atingido. Quer continuar com a IA incluída até ele ser redefinido?" **Use a IA incluída** permite que seu trabalho continue na hora. A mesma mensagem aparece na etapa de IA da página de configuração.

Seu modelo continua sendo o principal: a IA incluída só o substitui enquanto o limite estiver valendo, e o painel informa: "Usando a IA incluída até o limite do ChatGPT ser redefinido às 18:30." Depois da redefinição, seu próprio modelo assume de novo automaticamente. Quando o uso incluído do mês acabar, o trabalho fica em espera como antes.

Quando o uso mensal da IA incluída acabar e você também estiver conectado ao ChatGPT ou Claude, esse serviço faz o trabalho até o início do próximo mês. O topo do painel informa, por exemplo: "O uso da IA incluída acabou até 1º de jan. Seu ChatGPT está fazendo o trabalho até lá." Depois, a IA incluída volta automaticamente. Uma chave de API só assume se já era usada pelo modelo principal.

**Parar de usar o ChatGPT** encerra essa opção, inclusive nos meses seguintes. Ative-a de novo em Configurações, **Modelo**.

Se você não tiver uma IA própria, ou se ela também tiver atingido o limite, o trabalho fica em espera. O topo do painel informa, por exemplo: "Limite de uso da IA incluída atingido. Redefinição em 1º de jan."

## Com uma alternativa

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido e nada fica em espera. O topo do painel informa: "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se a alternativa parar de funcionar, as pausas voltam.

Se o serviço de IA de uma tarefa estiver sobrecarregado ou parar de responder por pouco tempo, a tarefa continua com uma alternativa funcionando que você configurou, mesmo que já tenha começado a usar ferramentas. Sem uma alternativa funcionando, ela fica em espera e tenta de novo por até seis horas. Novas tarefas continuam começando com seu modelo habitual.

## Trocar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, troque-o na página de configuração, em Sua IA, ou com **Alterar login** em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
