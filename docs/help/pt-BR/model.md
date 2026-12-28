---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: db27d315713fcd0d
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você entrou, por exemplo, com o ChatGPT. A linha de cada modelo diz para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um único modelo faz tudo. Se o modelo escolhido não estiver disponível no seu plano do ChatGPT ou do Claude, o próximo modelo mais simples incluído no plano faz o trabalho, e a linha informa qual é.

As IAs com que você conversa, como o Claude ou o ChatGPT conectados à sua Machine, são independentes: adicionar, trocar ou remover uma delas não muda nada aqui. Veja [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e trocar de opção quando quiser. A opção incluída não exige que você entre em uma conta e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra, e todo o resto usa GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. **IA** mostra qual está fazendo o trabalho. Enquanto a opção incluída estiver em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será redefinido.

A barra fica cheia quando o que resta do mês é insuficiente para a próxima solicitação.

Com a opção incluída, menos tarefas são preparadas como rascunho com antecedência, em um ritmo que evita consumir todo o uso do mês.

**Sua própria IA** usa sua conta do ChatGPT, Claude ou outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA na sua conta, onde você entra. Até conectar um modelo seu, **IA** informa isso, e a opção incluída continua funcionando. Quando o uso incluído do mês acabar e você ainda não tiver uma IA própria, **Conecte seu próprio modelo** também será exibido.

Trocar para a opção incluída depois de atingir o limite do seu plano permite que o trabalho continue imediatamente: os limites do seu plano não se aplicam à opção incluída.

Sua IA só assume depois de responder a uma mensagem de teste. Se ela não responder, a opção incluída continua funcionando e **IA** explica o motivo, por exemplo: "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** solicita mais uma vez que sua IA responda.

Se uma Machine hospedada ficar sem uma IA funcionando, por exemplo, depois que você não terminar de entrar no ChatGPT ou no Claude, isso será informado no topo de **Tarefas**: **Entrar de novo** permite entrar ali mesmo, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com uma conta do ChatGPT conectada, o modelo principal é GPT-6.2 Sol: ele responde mais rápido que o GPT-6.1 Sol pelo mesmo preço.

Se sua conta do ChatGPT for desconectada, **Precisa de você** avisa. Se você já tiver usado a IA incluída nesta Machine, ela continuará fazendo o trabalho até você entrar de novo.

Durante o horário de trabalho, sua Machine também avisa uma vez por notificação no celular, Telegram e e-mail, de acordo com suas configurações. Ainda está desconectada três dias depois? Você recebe mais um e-mail com a quantidade de mensagens aguardando. **Entrar de novo** abre o painel com a opção de entrar pronta e retoma o trabalho em segundo plano. O mesmo aviso se aplica às contas de outros modelos.

Quando The Machine renova sua conta do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo estiver em andamento. Se a linha disser que a renovação não está funcionando ou continuar falhando, sua conta continuará funcionando, e a equipe será avisada.

Em uma Machine hospedada, a sessão do Claude dura cerca de um ano. Com `claude auth login`, ela termina cerca de quatro semanas depois que você entrou. Três dias antes, **Precisa de você** avisa, e você recebe um e-mail. Depois que a sessão terminar, você recebe uma notificação e também o e-mail, caso ele ainda não tenha sido enviado. O trabalho em segundo plano fica pausado até você entrar de novo.

**Entrar de novo** mostra uma etapa por vez: **Abrir o Claude**, depois cole o código exibido. Sua Machine faz uma pergunta breve ao Claude e informa se está tudo certo. Se você parar no meio do processo ou o código for recusado, sua sessão anterior continua como estava.

Um plano pessoal do ChatGPT ou do Claude pode usar suas conversas para treinar modelos por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Quando o OpenClaw faz parte do trabalho

Em uma Machine que você mesmo executa, com o OpenClaw ativado, The Machine faz o próprio trabalho e o OpenClaw ajuda. Quando um tipo de trabalho, como rotinas ou a leitura de novas mensagens, falha duas vezes seguidas, o OpenClaw assume por um dia. Em **Configurações**, **Modelo** informa qual trabalho foi afetado e quando The Machine tentará fazê-lo novamente: depois de um dia ou na próxima atualização.

Atingir um limite de uso, ter uma sessão encerrada, ficar sem internet ou você tocar em **Parar** não conta como falha. Se você ativou ou desativou `own_loop` manualmente em `config.json`, essa configuração continua como você definiu. Veja [Trabalhar sem o OpenClaw](without-openclaw.md).

## Direto no ChatGPT

Com um plano do ChatGPT, você pode entrar na conta para usar com a própria The Machine, em **Configurações**, **Modelo**. O que você pedir será enviado diretamente ao ChatGPT, para receber respostas mais rápido: respostas, perguntas na Busca e na Ajuda e alterações em um rascunho. Isso continua sendo contabilizado no seu plano do ChatGPT. Disponível apenas nos planos ChatGPT Go, Plus, Pro ou Business, não no plano gratuito.

Se sua Machine já estiver usando seu plano do ChatGPT, um cartão em **Tarefas** pode pedir que você entre de novo. Até você fazer isso, tudo continua funcionando como antes. **Depois** oculta o aviso por uma semana, algumas vezes; o botão continua em **Configurações**, **Modelo**.

Depois que você entrar, sua Machine fará a troca automaticamente. Se o modelo escolhido não estiver incluído no seu plano ou se alguém da sua família fizer perguntas à sua Machine, ela continuará como estava, e **Configurações**, **Modelo** explicará o motivo.

Se o ChatGPT encerrar sua sessão, sua Machine voltará a funcionar como antes e pedirá que você entre de novo.

Em **Também para o trabalho que ela faz por conta própria**, você escolhe se as revisões, os informes e os rascunhos também devem usar essa conta.

Sua pergunta e as mensagens necessárias para respondê-la serão enviadas à OpenAI. Se essa opção estiver ativada, também serão enviados os conteúdos que ela ler para preparar revisões, informes e rascunhos. Uma pergunta feita por alguém da sua Família nunca usa essa conta.

Você entra pela própria página do ChatGPT. No aplicativo da The Machine, no celular ou computador, e no computador em que sua Machine é executada, a sessão será iniciada automaticamente. Em outro navegador, você copia um endereço no final: depois que você confirmar, será exibida uma página que não abre. Copie o endereço dela e cole na janela que está aguardando. Fechou a janela? **Mostrar**, em **Configurações**, **Modelo**, abre de novo.

A sessão fica salva apenas no computador ou servidor em que sua Machine é executada. Depois que você entrar, poderá ver a sessão e sair dela em qualquer dispositivo.

Um plano ChatGPT Business precisa de uma configuração antes: um administrador global abre [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e define **Use ChatGPT plan** como **Allowed**. Até lá, o ChatGPT informa que sua organização restringe o acesso. Não é o administrador? **Copiar uma mensagem para enviar** mostra o texto para você encaminhar. Depois, entre de novo.

Depois que você entrar, **Também para o trabalho que ela faz por conta própria** será uma segunda opção, desativada até você ativá-la: ela controla as revisões, os informes e os rascunhos que sua Machine prepara. As mensagens necessárias para isso também serão enviadas à OpenAI.

**Gerenciar uso** abre as configurações do ChatGPT, onde você pode ver o que seus aplicativos usaram e definir um limite para cada um. Quando aparecer **Limite de uso atingido**, essas respostas ficam aguardando até que o ChatGPT volte a ter disponibilidade.

**Sair** encerra a sessão no ChatGPT e no seu computador. Sua outra sessão do ChatGPT continua como está.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para os chats de tarefas e a Ajuda. Você só verá os modelos e níveis disponíveis na sua conta.

Quando uma versão mais recente de um modelo da sua lista for lançada, sua Machine poderá adicioná-la ao seletor. Ela verifica isso diariamente e depois de uma atualização ou de você entrar na conta. O modelo atual continua selecionado, e um modelo que você remover continuará removido. A IA incluída mantém os próprios modelos.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas é mais lento e usa mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais do seu plano. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para mudar essa opção em apenas um chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Selecione novamente a opção de Configurações para seguir as configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência usam modelos próprios.

## Limites

Se o seu plano tiver limites de uso, como os limites de 5 horas e semanais dos planos do ChatGPT ou do Claude, você verá quanto já usou e quando cada limite será redefinido. Consultar essa informação não usa seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando você usa cerca de 65% do limite de 5 horas. As verificações de novas mensagens continuam até você usar cerca de 90% do limite semanal; as outras tarefas usam cerca de um sétimo do limite semanal por dia. Uma conta sem limites, como uma chave de API, nunca pausa.

Se GPT Astra for seu modelo principal, o trabalho em segundo plano usa o modelo Sol mais recente e disponível na sua lista, do mesmo provedor. Se não houver um Sol na lista, sua Machine adicionará um quando encontrar um modelo disponível. Até lá, ou se você remover o único Sol, o trabalho em segundo plano continuará usando seu modelo principal. Astra não é usado como alternativa para o trabalho em segundo plano. Seus chats continuam usando o modelo escolhido.

Se você estiver conectado ao ChatGPT e usar uma versão do OpenClaw anterior à 2026.11.10, o trabalho em segundo plano usará GPT-6.1 Sol em vez do GPT-6.2 Sol, quando permitido. Nessa versão, GPT-6.2 Sol não reutiliza as instruções armazenadas em cache e, por isso, usa mais do seu plano.

Antes de uma verificação, um modelo menor (GPT-6 Luna com o ChatGPT, Haiku com o Claude) separa newsletters, promoções e avisos de aplicativos que claramente não exigem atenção, para que as verificações usem menos do seu plano. Essas mensagens continuam disponíveis na busca. Mensagens escritas por pessoas, cobranças, alertas de segurança e códigos de acesso sempre são verificados.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano do ChatGPT, em Tarefas aparecerá uma mensagem breve quando o trabalho em segundo plano ficar mais lento: ao atingir cerca de 65% do limite de 5 horas ou 90% do limite semanal. Ela informa quanto foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições disponíveis, nada será exibido.

Em uma Machine hospedada, sua Machine pode ver e usar as redefinições quando o Codex na sua Machine estiver conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostrarão **Ativar redefinições**. Essa opção conecta você ao Codex usando um código, como na conexão com o ChatGPT.

## Quando um limite é atingido

No topo do painel, você verá qual limite foi atingido e quando será redefinido. O trabalho fica aguardando e depois continua de onde parou. Nada se perde. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem o Codex conectado, **Ativar redefinições** conecta você ao Codex primeiro. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da sua primeira consulta, Tarefas avisará, e a primeira consulta começará automaticamente quando o limite for redefinido. Se a conta associada a uma chave de API estiver sem créditos, adicione créditos no provedor; a primeira consulta começará automaticamente em alguns minutos. Uma chave de API sem limites de uso disponíveis, como uma chave gratuita do Gemini, será considerada limitada quando o provedor continuar recusando as solicitações. Nesse caso, o trabalho aguardará meia hora entre as tentativas.

Os limites de uma chave gratuita são baixos demais para sua Machine, e esperar não resolve isso. Quando uma chave gratuita, ou uma chave do Gemini que não consegue passar em um teste breve, atinge o limite, **Precisa de você** informa: "Sua chave de IA está atingindo os limites repetidamente, como acontece com chaves gratuitas." Use uma chave com cobrança ativada. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** faz a troca com um toque.

Se sua IA não responder a tempo ao teste breve ou ainda estiver iniciando, Tarefas informará: "Sua IA ainda não respondeu. Ela vai tentar de novo em alguns minutos." Não é necessário fazer nada: o teste será executado novamente automaticamente.

Se o provedor da sua IA recusar sua chave de API ou a cobrança antes da sua primeira consulta, por exemplo, porque a chave foi excluída, a consulta ficará aguardando. **Precisa de você** informa: "Sua chave de API parou de funcionar. Verifique seus créditos, adicione uma nova chave ou use outra IA."

Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você pode colar uma nova chave, e **Use a IA incluída** faz a troca com um toque. Assim que a nova chave responder a um teste breve, a primeira consulta começará automaticamente.

Para outros limites, uma Machine hospedada que oferece IA incluída perguntará, quando o limite for atingido: "Seu limite do ChatGPT foi atingido. Quer continuar com a IA incluída até ele ser redefinido?" **Use a IA incluída** permite que o trabalho continue imediatamente. Em **IA**, você também verá: "Sua conta está funcionando. O limite será redefinido às 16:30." Não é necessário entrar de novo por causa de um limite.

Depois que você entrar de novo no ChatGPT ou no Claude, **IA** fará um teste com uma pergunta breve. Ela dirá "Está funcionando" ou explicará o problema. Depois que você entrar no ChatGPT, sua Machine precisará reiniciar primeiro, o que leva cerca de um minuto.

Seu modelo continua sendo o principal: a IA incluída só o substitui enquanto o limite estiver valendo, e o painel informa: "Usando a IA incluída até seu limite do ChatGPT ser redefinido às 18:30." Depois que o limite for redefinido, seu modelo voltará a assumir automaticamente. Quando o uso incluído do mês acabar, o limite voltará a pausar o trabalho como antes.

Quando o uso da IA incluída acabar no mês e você também estiver conectado ao ChatGPT ou ao Claude, esse serviço fará o trabalho até o início do novo mês. No topo do painel, você verá algo como: "O uso da IA incluída acabou até 1º de jan. O ChatGPT está fazendo o trabalho até lá." Depois, a IA incluída voltará a funcionar automaticamente. Uma chave de API só assumirá se já tiver sido usada pelo seu modelo principal.

**Parar de usar o ChatGPT** encerra essa opção, e ela continuará desativada nos meses seguintes. Ative-a de novo em Configurações, **Modelo**.

Se você não tiver uma IA própria ou se a sua também tiver atingido o limite, o trabalho ficará aguardando. No topo do painel, você verá algo como: "Limite de uso da IA incluída atingido. Será redefinido em 1º de jan." A mensagem pode aparecer com um ou dois minutos de atraso.

O ChatGPT não avisa sua Machine quando seu plano volta a ter disponibilidade, então a mensagem não informa um horário. O que você pediu continua registrado: a tarefa informa: "Sua IA atingiu o limite. Vou continuar quando houver disponibilidade." Sua Machine verifica de novo a cada meia hora, mais ou menos, e continua automaticamente.

Quando sua sessão do ChatGPT ou do Claude terminar, uma tarefa ficará aguardando da mesma forma e informará, por exemplo: "Você saiu do ChatGPT. Entre de novo para eu continuar." Nada do que você pediu será descartado.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assumirá quando um limite for atingido, e nada ficará aguardando. No topo do painel, você verá: "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, o trabalho voltará a pausar.

Se o serviço de IA de uma tarefa estiver sobrecarregado ou parar de responder por um curto período, a tarefa continuará usando um modelo alternativo funcionando que você configurou, mesmo que já tenha começado a usar ferramentas. Se não houver um modelo alternativo funcionando, ela aguardará e tentará de novo por até seis horas. As novas tarefas continuarão começando no modelo que você costuma usar.

## Trocar o modelo principal

O modelo principal é usado no restante da The Machine. Em uma Machine hospedada, troque o modelo na página de configuração, em Sua IA, ou use **Trocar sua IA**, abaixo do modelo. No seu próprio computador, veja [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
