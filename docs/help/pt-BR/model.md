---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5c77c64bb09123d6
---
**Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você entrou, por exemplo, com o ChatGPT. A linha de cada modelo indica para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um modelo faz tudo.

As IAs com que você conversa, como Claude ou ChatGPT conectado à sua Machine, são independentes: adicionar, trocar ou remover uma delas não muda nada aqui. Veja [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## IA incluída ou sua própria IA

Quando sua conta hospedada oferece essa opção, **IA** permite escolher **Incluída** ou **Sua própria IA**, e trocar de opção quando quiser. A opção incluída não exige login e usa modelos menores, suficientes para o dia a dia: os rascunhos usam GPT-6.1 Terra e todo o resto usa GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. Enquanto a opção incluída está em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será redefinido.

A barra fica cheia quando o que resta do mês é insuficiente para a próxima solicitação.

Com a opção incluída, menos tarefas são preparadas como rascunho com antecedência, em um ritmo que garante que o uso do mês não se esgote.

**Sua própria IA** usa seu login do ChatGPT, Claude ou outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA da sua conta, onde você faz login. Até conectar um modelo seu, a opção incluída continua funcionando. Quando o uso incluído do mês acabar, **Conecte seu próprio modelo** também aparece. Se você mudar para a opção incluída depois de atingir o limite do seu plano, o trabalho pode continuar na hora: os limites do seu plano não afetam a opção incluída.

Sua própria IA só passa a ser usada depois de responder a uma mensagem de teste. Se não responder, a opção incluída continua funcionando e **IA** explica o motivo, por exemplo, "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** envia outra solicitação para sua própria IA.

Se uma Machine hospedada não tiver uma IA funcionando, por exemplo, depois de um login do ChatGPT ou Claude que não foi concluído, isso aparece no topo de **Tarefas**: **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: ele responde mais rápido que GPT-6.1 Sol pelo mesmo preço.

Se o login do ChatGPT expirar, **Precisa de você** avisa. Durante o horário de trabalho, sua Machine também envia uma notificação para o celular, pelo Telegram e por e-mail, de acordo com suas configurações. Se você ainda estiver desconectado três dias depois, receberá mais um e-mail com a quantidade de mensagens aguardando. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso vale para o login em outros modelos.

Quando a The Machine mantém seu login do ChatGPT renovado, a linha mostra **Sessão mantida pela The Machine**. Ela renova o login com antecedência, em um momento tranquilo, nunca enquanto algo está em andamento. Se a linha indicar que a renovação não está funcionando ou continua falhando, seu login ainda funciona e a equipe fica sabendo.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois do login. Três dias antes, **Precisa de você** avisa e você recebe um e-mail. Quando o login expirar, você receberá uma notificação e também esse e-mail, se ele ainda não tiver sido enviado. O trabalho em segundo plano fica pausado até você entrar de novo. **Entrar de novo** resolve o problema em uma etapa, e o trabalho é retomado na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinamento por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Direto no ChatGPT

Em um computador seu, sua Machine pode mostrar **Continuar com o ChatGPT** em **Configurações**, **Modelo** (desativado por enquanto, `chatgpt_own_sign_in` em config.json). O que você perguntar será enviado diretamente ao ChatGPT, então as respostas chegam mais rápido: respostas, perguntas em Buscar e Ajuda e alterações em um rascunho. Como antes, isso conta para o limite do seu plano do ChatGPT.

Sua pergunta e as mensagens necessárias para respondê-la são enviadas à OpenAI. Uma pergunta feita por alguém da sua Família nunca usa esse login.

O login acontece na página do próprio ChatGPT, em um navegador no computador onde sua Machine está rodando. O botão aparece apenas nesse computador, não no celular nem em outro computador, e sua Machine mantém o login apenas nele. Depois de entrar, você verá a opção e poderá sair de qualquer dispositivo.

Um plano ChatGPT Business exige uma configuração primeiro: um administrador global precisa abrir [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e definir **Use ChatGPT plan** como **Allowed**. Até lá, o ChatGPT informa que sua organização restringe o acesso. Não é o administrador? **Copiar uma nota para seu admin** mostra o texto para enviar. Depois, pressione **Continuar com o ChatGPT** novamente.

Depois de entrar, **Também para o trabalho que ela faz por conta própria** é uma segunda opção, desativada até você ativá-la: para revisões, briefings e rascunhos preparados pela sua Machine. Essas mensagens também são enviadas à OpenAI.

**Gerenciar uso** abre as configurações do ChatGPT, onde você pode ver o que seus aplicativos usaram e definir um limite para cada um. Quando aparecer **Limite de uso atingido**, as respostas ficam aguardando até que o ChatGPT tenha capacidade novamente.

**Sair** encerra a sessão no ChatGPT e no seu computador. Seu outro login do ChatGPT continua como está.

## Modelo e raciocínio para chats

Em **Chats**, escolha o modelo e o nível de raciocínio para os chats de tarefas e a Ajuda. Você só verá os modelos e níveis disponíveis no seu login.

Quando uma versão mais recente de um modelo da sua lista é lançada, sua Machine pode adicioná-la ao seletor. Ela verifica todos os dias e depois de uma atualização ou login. Seu modelo atual continua selecionado, e um modelo removido continua removido. A IA incluída mantém seus próprios modelos.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas é mais lento e usa mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais recursos. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A mudança vale a partir da próxima mensagem.

Para mudar o modelo ou o nível de raciocínio em apenas um chat, toque nele abaixo da caixa de mensagem. Escolha novamente a opção de Configurações para seguir as configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência continuam usando seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano ChatGPT ou Claude, a tela mostra quanto já foi usado e quando cada limite será redefinido. Só consultar não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando o limite de 5 horas chega a cerca de 65%. As verificações de novas mensagens continuam até o limite semanal chegar a cerca de 90%; os outros trabalhos usam cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

Se GPT Astra for seu modelo principal, o trabalho em segundo plano usa o modelo Sol mais recente e compatível da sua lista, do mesmo provedor. Se não houver nenhum modelo Sol na lista, sua Machine adiciona um quando encontra um modelo compatível. Até lá, ou se você remover o único modelo Sol, o trabalho em segundo plano continua usando seu modelo principal. Astra não é usado como alternativa para o trabalho em segundo plano. Seus chats continuam usando o modelo escolhido.

Com um login do ChatGPT e uma versão do OpenClaw anterior a 2026.11.10, o trabalho em segundo plano usa GPT-6.1 Sol no lugar de GPT-6.2 Sol, quando permitido. Nessa versão, GPT-6.2 Sol não reutiliza as instruções em cache e, por isso, usa mais do seu plano.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com ChatGPT, Haiku com Claude) separa newsletters, promoções e avisos de aplicativos que claramente não exigem atenção, para reduzir o uso do seu plano nas verificações. Eles continuam disponíveis na busca. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificados.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano ChatGPT, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano desacelera: por volta de 65% do limite de 5 horas ou 90% do limite semanal. A mensagem informa quanto foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até que o limite seja redefinido. Se não houver redefinições, nada será exibido.

Em uma Machine hospedada, sua Machine encontra e usa as redefinições assim que o Codex na sua Machine estiver conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

O topo do painel informa qual limite foi atingido e quando será redefinido. O trabalho fica aguardando e depois continua de onde parou. Nada se perde. Se seu plano ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login no Codex, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da sua primeira consulta, Tarefas informa isso, e a primeira consulta começa automaticamente quando o limite for redefinido. Se a conta de uma chave de API estiver sem créditos, adicione créditos pelo provedor; a primeira consulta começa automaticamente em poucos minutos. Uma chave de API sem limites de uso disponíveis para consulta, como uma chave gratuita do Gemini, é considerada limitada quando o provedor continua recusando as solicitações: nesse caso, o trabalho aguarda meia hora entre as tentativas.

Os limites de uma chave gratuita são baixos demais para sua Machine, e esperar não resolve. Quando uma chave gratuita, ou uma chave do Gemini que não consegue realizar um teste rápido, atinge o limite, **Precisa de você** mostra "Sua chave de IA continua atingindo os limites, como acontece com as chaves gratuitas." Use uma chave com cobrança ativada. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** permite trocar com um toque.

Se sua IA não responder ao teste rápido a tempo, ou se o OpenClaw ainda estiver iniciando, Tarefas mostra "Sua IA ainda não respondeu. Vamos tentar de novo em alguns minutos." Você não precisa fazer nada: o teste é executado novamente por conta própria.

Se o provedor de IA recusar sua chave de API ou a cobrança antes da sua primeira consulta, por exemplo, porque a chave foi excluída, a consulta fica aguardando. **Precisa de você** mostra "Sua chave de API parou de funcionar. Confira os créditos, adicione uma nova chave ou use outra IA."

Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você pode colar uma nova chave, e **Use a IA incluída** permite trocar com um toque. Assim que a nova chave responder a um teste rápido, a primeira consulta começa automaticamente.

Para outros limites, quando o limite é atingido, uma Machine hospedada que oferece IA incluída pergunta: "Seu limite do ChatGPT foi atingido. Quer continuar usando a IA incluída até ele ser redefinido?" **Use a IA incluída** permite que seu trabalho continue na hora. A mesma mensagem aparece na etapa de IA da sua página de configuração.

Seu próprio modelo continua sendo o principal: a IA incluída só o substitui enquanto o limite estiver ativo, e o painel informa "Usando a IA incluída até o limite do ChatGPT ser redefinido às 18:30." Depois da redefinição, seu próprio modelo volta a ser usado automaticamente. Quando o uso incluído do mês acabar, o trabalho fica aguardando como antes.

Quando a IA incluída é seu modelo principal e o uso do mês acaba, o trabalho fica aguardando até o mês seguinte, e o topo do painel informa isso, por exemplo: "Limite de uso da IA incluída atingido. Será redefinido em 1º de janeiro." Para continuar antes disso, troque para seu próprio modelo em Configurações, **Modelo**.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido e nada fica aguardando. O topo do painel mostra "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, as pausas voltam.

Se o serviço de IA de uma tarefa estiver sobrecarregado ou parar de responder por um tempo, a tarefa continua com um modelo alternativo configurado por você que esteja funcionando, mesmo que já tenha começado a usar ferramentas. Sem um modelo alternativo funcionando, ela aguarda e tenta novamente por até seis horas. Novas tarefas continuam sendo iniciadas com seu modelo habitual.

## Alterar o modelo principal

O modelo principal é usado no restante da The Machine. Em uma Machine hospedada, altere-o na página de configuração, em Sua IA, ou usando **Alterar login** em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
