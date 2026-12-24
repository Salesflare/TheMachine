---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele se esforça para pensar e quanto do limite do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 8eaef1e8ef13437c
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você está conectado, por exemplo, com o ChatGPT. A linha de cada modelo indica para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um único modelo faz tudo.

As IAs com que você conversa, como Claude ou ChatGPT conectados à sua Machine, são independentes: adicionar, trocar ou remover uma delas não muda nada aqui. Veja [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## IA incluída ou sua própria IA

Quando sua conta hospedada oferece essa opção, **IA** permite escolher **Incluída** ou **Sua própria IA**, e trocar de opção quando quiser. A IA incluída não exige login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra, e todo o resto usa GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. Enquanto a IA incluída estiver ativa, uma barra mostra quanto do uso deste mês já foi consumido e quando o limite será redefinido.

A barra fica cheia quando o que resta do mês não é suficiente para a próxima solicitação.

Com a IA incluída, menos tarefas são preparadas como rascunhos, em um ritmo que evita consumir todo o limite do mês.

**Sua própria IA** usa seu login do ChatGPT, Claude ou de outra IA. **Conecte seu próprio modelo** abre a seção Sua IA da sua conta, onde você faz login. Até conectar uma IA própria, **IA** informa isso, e a IA incluída continua funcionando. Quando o uso incluído do mês acaba e você ainda não tem uma IA própria, **Conecte seu próprio modelo** também aparece ali.

Se você mudar para a IA incluída depois de atingir o limite do seu próprio plano, o trabalho continua na hora: os limites do seu plano não se aplicam à IA incluída.

Sua própria IA só assume quando responde a uma mensagem de teste. Se não responder, a IA incluída continua funcionando, e **IA** informa o motivo, como "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** tenta usar sua própria IA mais uma vez.

Se uma Machine hospedada não tiver uma IA funcionando, por exemplo, depois que um login do ChatGPT ou Claude não foi concluído, isso aparece no topo de **Tarefas**: **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: respostas mais rápidas que as do GPT-6.1 Sol pelo mesmo preço.

Se sua sessão do ChatGPT expirar, **Precisa de você** avisa. Durante o horário de trabalho, sua Machine também envia um aviso uma vez por notificação no celular, pelo Telegram e por e-mail, de acordo com suas configurações. Se você ainda estiver desconectado três dias depois, receberá mais um e-mail com o número de mensagens aguardando. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso se aplica a outros logins de modelos.

Quando a The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo estiver em execução. Se a linha disser que a renovação não está funcionando ou continuar falhando, seu login ainda funcionará, e a equipe será avisada.

Em uma Machine hospedada, um login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois do login. Três dias antes, **Precisa de você** avisa, e você recebe um e-mail. Quando o login expirar, você receberá uma notificação e também o e-mail, caso ainda não tenha sido enviado. O trabalho em segundo plano fica pausado até você entrar de novo. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinar modelos por padrão: **Desativar o treinamento com seus dados** abre essa configuração no provedor, e **Feito** oculta a linha.

## Direto no ChatGPT

Em um computador seu, sua Machine pode oferecer **Continuar com o ChatGPT** em **Configurações**, **Modelo** (desativado por enquanto, `chatgpt_own_sign_in` em config.json). Assim, o que você pedir vai direto para o ChatGPT, e as respostas chegam mais rápido: respostas, perguntas na Pesquisa e na Ajuda, alterações em um rascunho. Isso continua contando para o seu plano do ChatGPT, como antes.

Sua pergunta e as mensagens necessárias para respondê-la são enviadas à OpenAI. Uma pergunta feita por alguém da sua Família nunca usa esse login.

O login acontece na página do próprio ChatGPT. No app da The Machine, no celular ou computador, e no computador em que sua Machine funciona, a sessão é iniciada automaticamente quando você volta. Em outro navegador, você copia um endereço no fim do processo: depois que você confirma, aparece uma página que não abre. Copie o endereço dela e cole em **Configurações**, **Modelo**.

Sua Machine mantém o login apenas no computador dela. Depois de entrar, você pode ver a sessão e sair em qualquer dispositivo.

Um plano ChatGPT Business exige primeiro uma configuração: um administrador global abre [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e define **Use ChatGPT plan** como **Allowed**. Até lá, o ChatGPT informa que sua organização restringe o acesso. Não é o administrador? **Copiar uma mensagem para enviar** mostra o texto para encaminhar. Depois, pressione **Continuar com o ChatGPT** de novo.

Depois que você entrar, **Também para o trabalho que ela faz por conta própria** é uma segunda opção, desativada até você ativá-la. Ela abrange análises, resumos e rascunhos preparados pela sua Machine. As mensagens usadas para isso também são enviadas à OpenAI.

**Gerenciar uso** abre as configurações do ChatGPT, onde você vê o uso dos seus apps e pode definir um limite para cada um. Quando aparece **Limite de uso atingido**, essas respostas ficam aguardando até o ChatGPT voltar a ter capacidade.

**Sair** encerra a sessão no ChatGPT e no seu computador. Seu outro login do ChatGPT permanece como está.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para os chats das suas tarefas e para a Ajuda. Você só verá os modelos e níveis disponíveis no seu login.

Quando uma nova versão de um modelo que já está na sua lista for lançada, sua Machine poderá adicioná-la ao seletor. Ela verifica isso diariamente e depois de uma atualização ou de um login. O modelo atual continua selecionado, e um modelo que você remover continua removido. A IA incluída mantém os próprios modelos.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas é mais lento e consome mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais do seu plano. Uma nova Machine começa com **Raciocínio baixo**, que oferece bons resultados e consome bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para alterar essa configuração em apenas um chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Escolha novamente a opção de Configurações para seguir as configurações gerais.

As verificações, seu perfil e os rascunhos preparados com antecedência usam seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será redefinido. Só olhar não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando chega a cerca de 65% do limite de 5 horas. As verificações de novas mensagens continuam até cerca de 90% do limite semanal. O restante do trabalho usa aproximadamente um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca é pausado.

Se GPT Astra for seu modelo principal, o trabalho em segundo plano usa o modelo Sol mais recente e compatível da sua lista, do mesmo provedor. Se a lista não tiver um Sol, sua Machine adicionará um quando encontrar um modelo compatível. Até lá, ou se você remover o único Sol, o trabalho em segundo plano continua usando o modelo principal. Astra não é usado como alternativa para o trabalho em segundo plano. Seus chats continuam usando o modelo escolhido por você.

Com um login do ChatGPT e uma versão do OpenClaw anterior a 2026.11.10, o trabalho em segundo plano usa GPT-6.1 Sol no lugar do GPT-6.2 Sol quando permitido. Nessa versão, GPT-6.2 Sol não reutiliza as instruções armazenadas em cache, então consome mais do seu plano.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com ChatGPT, Haiku com Claude) separa newsletters, promoções e avisos de apps que claramente não exigem atenção, para que as verificações consumam menos do seu plano. Essas mensagens continuam disponíveis na busca. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificados.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano do ChatGPT, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano começa a desacelerar: por volta de 65% do limite de 5 horas ou de 90% do limite semanal. Ela informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições disponíveis, nada será exibido.

Em uma Machine hospedada, sua Machine detecta e usa as redefinições quando o Codex na sua Machine está conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

No topo do painel, aparece qual limite foi atingido e quando será redefinido. O trabalho fica aguardando e depois continua de onde parou. Nada é perdido. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login do Codex, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da primeira verificação, Tarefas avisa, e a primeira verificação começa automaticamente quando o limite for redefinido. Se a conta de uma chave de API ficar sem créditos, adicione créditos no provedor. A primeira verificação começará automaticamente em poucos minutos. Uma chave de API sem limites de uso disponíveis para consulta, como uma chave gratuita do Gemini, é considerada limitada quando o provedor continua recusando solicitações. Nesse caso, o trabalho aguarda meia hora entre as tentativas.

Os limites de uma chave gratuita são baixos demais para sua Machine, e esperar não resolve. Quando uma chave gratuita, ou uma chave do Gemini que não consegue fazer um teste curto, atinge o limite, **Precisa de você** mostra "Sua chave de IA continua atingindo os limites, como acontece com chaves gratuitas." Use uma chave com cobrança ativada. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** troca de opção com um toque.

Se sua IA não responder ao teste curto a tempo, ou se o OpenClaw ainda estiver iniciando, Tarefas mostra "Sua IA ainda não respondeu. Ela tentará de novo em alguns minutos." Você não precisa fazer nada: o teste será repetido automaticamente.

Se o provedor de IA recusar sua chave de API ou a cobrança antes da primeira verificação, por exemplo, porque a chave foi excluída, a primeira verificação fica aguardando. **Precisa de você** mostra "Sua chave de API parou de funcionar. Verifique os créditos, adicione uma nova chave ou use outra IA."

Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você cola uma nova chave, e **Use a IA incluída** troca de opção com um toque. Assim que a nova chave responder a um teste curto, a primeira verificação começa automaticamente.

Para outros limites, uma Machine hospedada que oferece a IA incluída pergunta uma vez quando o limite é atingido: "Seu limite do ChatGPT foi atingido. Quer continuar com a IA incluída até ele ser redefinido?" **Use a IA incluída** permite que seu trabalho continue na hora. A mesma mensagem aparece na etapa de IA da página de configuração.

Seu próprio modelo continua sendo o principal: a IA incluída só o substitui enquanto o limite durar, e o painel mostra "Usando a IA incluída até o limite do ChatGPT ser redefinido às 18:30." Depois da redefinição, seu próprio modelo assume de novo automaticamente. Quando o uso incluído do mês acabar, o trabalho aguardará como antes.

Quando o uso mensal da IA incluída acabar e você também estiver conectado ao ChatGPT ou Claude, esse outro modelo fará o trabalho até o início do novo mês. O topo do painel informa isso, por exemplo: "O uso da IA incluída acabou até 1º de jan. Seu ChatGPT fará o trabalho até lá." Depois, a IA incluída volta a funcionar automaticamente. Uma chave de API só assume se já tiver sido usada no modelo principal.

**Parar de usar o ChatGPT** encerra essa opção, e ela continua desativada nos meses seguintes. Ative-a novamente em Configurações, **Modelo**.

Se você não tiver uma IA própria, ou se ela também estiver no limite, o trabalho ficará aguardando. O topo do painel informa isso, por exemplo: "Limite de uso da IA incluída atingido. Redefinição em 1º de jan."

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido, e nada fica aguardando. O topo do painel mostra "Limite do ChatGPT atingido. Usando o modelo alternativo." Se o modelo alternativo parar de funcionar, o trabalho volta a ser pausado.

Se o serviço de IA de uma tarefa estiver sobrecarregado ou parar de responder por um instante, a tarefa continua com um modelo alternativo que você configurou e que esteja funcionando, mesmo que ela já tenha começado a usar ferramentas. Se não houver um modelo alternativo funcionando, ela aguardará e tentará de novo por até seis horas. Novas tarefas continuam começando com o modelo que você costuma usar.

## Alterar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, altere-o na página de configuração, em Sua IA, ou em **Alterar login**, em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
