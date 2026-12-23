---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: bb980f6589511ca1
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você entrou, por exemplo, com o ChatGPT. A linha de cada modelo informa para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um único modelo faz tudo.

As IAs com que você conversa, como Claude ou ChatGPT conectados à sua Machine, são separadas: adicionar, trocar ou remover uma delas não muda nada aqui. Veja [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## IA incluída ou sua própria IA

Quando sua conta hospedada oferece essa opção, **IA** permite escolher **Incluída** ou **Sua própria IA** e trocar de opção quando quiser. A IA incluída não precisa de login e usa modelos menores, bons para o dia a dia: os rascunhos usam GPT-6.1 Terra, e todo o resto usa GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. Enquanto a IA incluída estiver em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será redefinido.

A barra fica cheia quando o que resta do mês não é suficiente para a próxima solicitação.

Com a IA incluída, menos tarefas são preparadas como rascunho com antecedência, num ritmo que evita consumir todo o uso do mês.

**Sua própria IA** usa seu login do ChatGPT, Claude ou outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA na sua conta, onde você faz login. Até conectar um modelo próprio, a IA incluída continua funcionando. Quando o uso incluído do mês acabar, **Conecte seu próprio modelo** também será exibido. Se você mudar para a IA incluída depois de atingir o limite do seu próprio plano, o trabalho continua na hora: os limites do seu plano não afetam a IA incluída.

Sua própria IA só assume depois de responder a uma mensagem de teste. Se isso não acontecer, a IA incluída continua funcionando e **IA** informa o motivo, como "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** faz uma nova tentativa com sua própria IA.

Se uma Machine hospedada não tiver uma IA funcionando, por exemplo, porque o login do ChatGPT ou Claude não foi concluído, isso será informado no topo de **Tarefas**: **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: respostas mais rápidas que as do GPT-6.1 Sol pelo mesmo preço.

Se o login do ChatGPT expirar, **Precisa de você** informa isso. Durante o horário de trabalho, sua Machine também avisa uma vez por notificação no celular, Telegram e e-mail, de acordo com suas configurações. Se você ainda não tiver entrado de novo três dias depois, receberá mais um e-mail com a quantidade de mensagens aguardando. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso se aplica a outros logins de modelo.

Quando a The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo estiver em execução. Se a linha indicar que a renovação não está funcionando ou continuar falhando, seu login continua válido e a equipe fica sabendo.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois que você entra. Três dias antes, **Precisa de você** avisa, e você recebe um e-mail. Quando o login expirar, você receberá uma notificação e, se ainda não tiver recebido, aquele e-mail. Até entrar de novo, o trabalho em segundo plano fica pausado. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinar modelos por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Direto para o ChatGPT

Em um computador seu, sua Machine pode oferecer **Continuar com o ChatGPT** em **Configurações**, **Modelo** (desativado por enquanto, `chatgpt_own_sign_in` em config.json). O que você pedir será enviado direto ao ChatGPT, então as respostas chegam mais rápido: respostas, perguntas na Busca e na Ajuda, alterações em um rascunho. Como antes, isso conta para o seu plano do ChatGPT.

Sua pergunta e as mensagens necessárias para respondê-la são enviadas à OpenAI. Uma pergunta feita por alguém da sua Família nunca usa esse login.

O login é feito na página do próprio ChatGPT. No app da The Machine, no celular ou computador, e no computador em que sua Machine está rodando, você volta com o login já feito. Em outro navegador, copie um endereço no final: depois que você confirmar, uma página será exibida, mas não abrirá. Copie o endereço e cole em **Configurações**, **Modelo**.

Sua Machine mantém o login somente no computador dela. Depois de entrar, você pode ver isso e sair de qualquer dispositivo.

Para usar um plano ChatGPT Business, um administrador global precisa primeiro alterar uma configuração: acessar [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e definir **Use ChatGPT plan** como **Allowed**. Até lá, o ChatGPT informa que sua organização restringe o acesso. Não é você quem administra? **Copiar uma mensagem para enviar** inclui o texto para encaminhar. Depois, pressione **Continuar com o ChatGPT** de novo.

Depois que você entrar, **Também para o trabalho que ela faz por conta própria** é uma segunda opção, desativada até você ativá-la: ela inclui revisões, resumos e rascunhos preparados pela sua Machine. Essas mensagens também são enviadas à OpenAI.

**Gerenciar uso** abre as configurações do ChatGPT, onde você vê o uso dos seus apps e pode definir um limite para cada um. Quando aparecer **Limite de uso atingido**, essas respostas ficam aguardando até que o ChatGPT possa atendê-las novamente.

**Sair** encerra a sessão no ChatGPT e no seu computador. Seu outro login do ChatGPT continua como está.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para os chats das suas tarefas e para a Ajuda. Você só verá os modelos e níveis disponíveis no seu login.

Quando uma versão mais recente de um modelo que já está na sua lista for lançada, sua Machine poderá adicioná-la ao seletor. Ela verifica todos os dias e depois de uma atualização ou de um login. O modelo selecionado continua selecionado, e um modelo removido continua removido. A IA incluída tem seus próprios modelos.

Mais raciocínio ajuda a responder melhor perguntas difíceis, mas é mais lento e consome mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para mudar essa opção só em um chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Escolha de novo a opção de Configurações para seguir as Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência mantêm seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, você verá quanto já usou e quando cada limite será redefinido. Só consultar essa informação não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando o limite de 5 horas chega a cerca de 65%. As verificações de novas mensagens continuam até o limite semanal chegar a cerca de 90%; os outros trabalhos usam cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

Se GPT Astra for seu modelo principal, o trabalho em segundo plano usa o Sol elegível mais recente da sua lista, do mesmo provedor. Se não houver um Sol na lista, sua Machine adiciona um quando encontra um modelo elegível. Até lá, ou se você remover o único Sol, o trabalho em segundo plano continua usando seu modelo principal. Astra não é usado como alternativa para o trabalho em segundo plano. Seus chats continuam usando o modelo que você escolheu.

Com um login do ChatGPT e uma versão do OpenClaw anterior à 2026.11.10, o trabalho em segundo plano usa GPT-6.1 Sol no lugar de GPT-6.2 Sol, quando permitido. Nessa versão, GPT-6.2 Sol não reutiliza as instruções em cache, então consome mais do seu plano.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com o ChatGPT, Haiku com o Claude) separa newsletters, promoções e avisos de apps que claramente não precisam de atenção, para que as verificações consumam menos do seu plano. Essas mensagens continuam disponíveis na busca. Mensagens escritas por uma pessoa, uma fatura, um alerta de segurança ou um código de login sempre são verificadas.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano do ChatGPT, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano desacelera: quando o limite de 5 horas chega a cerca de 65% ou o limite semanal chega a 90%. Ela informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições disponíveis, nada será exibido.

Em uma Machine hospedada, sua Machine detecta e usa as redefinições quando o Codex na sua Machine está conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. A opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

No topo do painel, aparece qual limite foi atingido e quando será redefinido. O trabalho fica aguardando e depois continua de onde parou. Nada é perdido. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login no Codex, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da primeira consulta, Tarefas informa isso, e a primeira consulta começa automaticamente quando o limite for redefinido. Se a conta da chave de API estiver sem créditos, adicione créditos no serviço: a primeira consulta começa automaticamente em poucos minutos. Uma chave de API sem limites de uso disponíveis para consulta, como uma chave gratuita do Gemini, é considerada limitada quando o serviço continua recusando solicitações: nesse caso, o trabalho aguarda meia hora entre as tentativas.

Os limites de uma chave gratuita são baixos demais para sua Machine, e esperar não resolve. Quando uma chave gratuita, ou uma chave do Gemini que não consegue fazer um teste curto, atinge o limite, **Precisa de você** informa: "Sua chave de IA continua atingindo os limites, como acontece com chaves gratuitas." Use uma chave com a cobrança ativada. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** muda de opção com um toque.

Se sua IA não responder ao teste curto a tempo ou o OpenClaw ainda estiver iniciando, Tarefas informa: "Sua IA ainda não respondeu. Vamos tentar de novo em alguns minutos." Você não precisa fazer nada: o teste será executado de novo automaticamente.

Se o provedor de IA recusar sua chave de API ou a cobrança antes da primeira consulta, por exemplo, porque a chave foi excluída, a primeira consulta ficará aguardando. **Precisa de você** informa: "Sua chave de API parou de funcionar. Confira os créditos, adicione uma chave nova ou use outra IA."

Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você cola uma chave nova, e **Use a IA incluída** muda de opção com um toque. Quando a chave nova responder a um teste curto, a primeira consulta começa automaticamente.

Para outros limites, uma Machine hospedada que oferece IA incluída pergunta, quando o limite é atingido: "Seu limite do ChatGPT foi atingido. Quer continuar com a IA incluída até ele ser redefinido?" **Use a IA incluída** permite retomar o trabalho na hora. A mesma mensagem aparece na etapa de IA da sua página de configuração.

Seu próprio modelo continua sendo o principal: a IA incluída só é usada enquanto o limite durar, e o painel informa: "Usando a IA incluída até o limite do ChatGPT ser redefinido às 18:30." Depois da redefinição, seu próprio modelo assume de novo automaticamente. Quando o uso incluído do mês acabar, o limite volta a pausar o trabalho como antes.

Quando a IA incluída for seu modelo principal e o uso do mês acabar, o trabalho aguardará até o mês seguinte, e o topo do painel informa isso, por exemplo: "Limite de uso da IA incluída atingido. Redefinição em 1º de janeiro." Para continuar antes disso, mude para seu próprio modelo em Configurações, **Modelo**.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido, e nada fica aguardando. O topo do painel informa: "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, as pausas voltam.

Se o serviço de IA de uma tarefa estiver sobrecarregado ou parar de responder por um curto período, a tarefa continua com um modelo alternativo funcionando que você configurou, mesmo que já tenha começado a usar ferramentas. Sem um modelo alternativo funcionando, ela aguarda e tenta de novo por até seis horas. Novas tarefas continuam começando com o modelo que você costuma usar.

## Alterar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, altere-o na página de configuração, em Sua IA, ou em **Alterar login**, em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
