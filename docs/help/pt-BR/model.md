---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 8cea10f01bcb6bb8
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você entrou na conta, por exemplo, com o ChatGPT. A linha de cada modelo informa para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um único modelo faz tudo.

As IAs com que você conversa, como Claude ou ChatGPT conectados à sua Machine, são independentes: adicionar, trocar ou remover uma delas não muda nada aqui. Veja [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e trocar de opção quando quiser. A IA incluída não precisa de login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra, e todo o resto usa GPT-6 Luna. Sua própria IA usa modelos mais avançados do seu plano. **IA** mostra qual está fazendo o trabalho. Enquanto a IA incluída estiver em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será renovado.

A barra fica cheia quando o uso restante do mês não é suficiente para a próxima solicitação.

Com a IA incluída, menos tarefas são preparadas com antecedência, em um ritmo que evita consumir todo o uso do mês.

**Sua própria IA** usa seu login do ChatGPT, Claude ou outra IA. **Conecte seu próprio modelo** abre a seção Sua IA na sua conta, onde você entra. Até conectar uma IA sua, **IA** informa isso, e a IA incluída continua funcionando. Quando o uso incluído do mês acabar e você ainda não tiver uma IA própria, **Conecte seu próprio modelo** também aparecerá.

Se você mudar para a IA incluída depois de atingir o limite do seu próprio plano, o trabalho continua na hora: os limites do seu plano não se aplicam à IA incluída.

Sua própria IA só assume quando responde a uma mensagem de teste. Se ela não responder, a IA incluída continua funcionando, e **IA** informa o motivo, como "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** tenta usar sua própria IA mais uma vez.

Se uma Machine hospedada estiver sem uma IA funcionando, por exemplo, porque o login do ChatGPT ou Claude não foi concluído, uma mensagem aparecerá no topo de **Tarefas**: **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: responde mais rápido que GPT-6.1 Sol pelo mesmo preço.

Se o login do ChatGPT expirar, **Precisa de você** avisa. Se você já usou a IA incluída nesta Machine, ela continua fazendo o trabalho até você entrar de novo.

Durante o horário de trabalho, sua Machine também avisa uma vez por notificação no celular, Telegram e e-mail, de acordo com suas configurações. Se três dias depois você ainda não tiver entrado, receberá mais um e-mail informando quantas mensagens estão aguardando. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso vale para o login de outros modelos.

Quando a The Machine renova seu login do ChatGPT automaticamente, a linha informa **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em andamento. Se a linha disser que a renovação não está funcionando ou continuar falhando, seu login ainda funciona, e a equipe fica sabendo.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois que você entrou. Três dias antes, **Precisa de você** avisa, e você recebe um e-mail. Quando o login expirar, você receberá uma notificação, além do e-mail caso ele ainda não tenha sido enviado. Até entrar de novo, o trabalho em segundo plano fica aguardando. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Por padrão, um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinar modelos: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a mensagem.

## Ir direto para o ChatGPT

Com um plano do ChatGPT, você pode entrar na conta usada pela própria The Machine, em **Configurações**, **Modelo**. O que você pedir vai direto para o ChatGPT, então as respostas chegam mais rápido: respostas, perguntas na Busca e na Ajuda, alterações em um rascunho. Como antes, isso conta para o limite do seu plano do ChatGPT. Só funciona com ChatGPT Go, Plus, Pro ou Business, não com um plano gratuito.

Se sua Machine já funciona com seu plano do ChatGPT, um cartão em **Tarefas** pode pedir que você entre de novo. Até fazer isso, tudo continua funcionando como agora. **Depois** oculta o cartão por uma semana, algumas vezes. O botão continua em **Configurações**, **Modelo**.

Depois que você entrar, sua Machine muda para o novo modo automaticamente. Se seu plano não tiver um modelo que você escolheu, ou se alguém da sua família fizer perguntas à sua Machine, ela continua como antes, e **Configurações**, **Modelo** informa o motivo.

Se o login do ChatGPT expirar, sua Machine volta a funcionar como antes e pede que você entre de novo.

Em **Também para o trabalho que ela faz por conta própria**, você escolhe se as revisões, os resumos e os rascunhos também usam esse login.

Sua pergunta e as mensagens necessárias para respondê-la são enviadas à OpenAI. Quando essa opção está ativada, também são enviados os conteúdos que a The Machine lê para preparar revisões, resumos e rascunhos. As perguntas feitas por alguém da sua Família nunca usam esse login.

O login é feito na página do próprio ChatGPT. No app da The Machine, no celular ou computador, e no computador onde sua Machine está rodando, você volta para o app já com a sessão iniciada. Em outro navegador, você copia um endereço no final: depois que você confirma, aparece uma página que não abre. Copie o endereço dela e cole em **Configurações**, **Modelo**.

O login fica armazenado apenas no computador ou servidor onde sua Machine está rodando. Depois de entrar, você pode conferir e sair da conta em qualquer dispositivo.

Um plano ChatGPT Business precisa de uma configuração antes: um administrador global deve abrir [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e definir **Use ChatGPT plan** como **Allowed**. Até lá, o ChatGPT informa que sua organização restringe o acesso. Você não é o administrador? **Copiar uma mensagem para enviar** mostra um texto para enviar a ele. Depois, entre de novo.

Depois que você entrar, **Também para o trabalho que ela faz por conta própria** será uma segunda opção, desativada até você ativá-la: ela controla as revisões, os resumos e os rascunhos preparados pela The Machine. As mensagens usadas para isso também são enviadas à OpenAI.

**Gerenciar uso** abre as configurações do ChatGPT, onde você confere o que seus apps usaram e pode definir um limite para cada um. Quando aparecer **Limite de uso atingido**, as respostas ficam aguardando até que haja uso disponível no ChatGPT.

**Sair** encerra a sessão no ChatGPT e no seu computador. Seu outro login do ChatGPT continua como está.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para os chats de tarefas e a Ajuda. Você só verá os modelos e níveis disponíveis no seu login.

Quando uma versão mais recente de um modelo que já está na sua lista for lançada, sua Machine poderá adicioná-la ao seletor. Ela verifica isso diariamente e depois de uma atualização ou login. O modelo atual continua selecionado, e um modelo removido continua fora da lista. A IA incluída tem seus próprios modelos.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas demora mais e consome mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome ainda mais. Uma nova Machine começa com **Raciocínio baixo**: bons resultados consumindo bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para alterar o modelo ou o nível de raciocínio em apenas um chat, toque na opção abaixo da caixa de mensagem. Selecione de novo a opção das Configurações para seguir as configurações gerais.

As verificações, seu perfil e os rascunhos preparados com antecedência continuam usando seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de cinco horas e semanais de um plano do ChatGPT ou Claude, a tela mostra quanto foi usado e quando cada limite será renovado. Só de consultar, você não usa o plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando o limite de cinco horas chega a cerca de 65%. As verificações de novas mensagens continuam até o limite semanal chegar a cerca de 90%; os outros trabalhos usam cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

Se GPT Astra for seu modelo principal, o trabalho em segundo plano usará o modelo Sol mais recente e disponível na sua lista, do mesmo provedor. Se a lista não tiver um Sol, sua Machine adicionará um quando encontrar um modelo disponível. Até lá, ou se você remover o único Sol, o trabalho em segundo plano continuará usando seu modelo principal. Astra não será usado como alternativa para o trabalho em segundo plano. Seus chats continuam usando o modelo que você escolheu.

Com um login do ChatGPT e uma versão do OpenClaw anterior a 2026.11.10, o trabalho em segundo plano usa GPT-6.1 Sol no lugar de GPT-6.2 Sol, quando permitido. Nessa versão, GPT-6.2 Sol não reutiliza as instruções em cache e, por isso, consome mais do seu plano.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com o ChatGPT, Haiku com o Claude) separa newsletters, promoções e avisos de apps que claramente não exigem atenção, para que as verificações consumam menos do seu plano. Essas mensagens continuam aparecendo nas buscas. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificados.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano do ChatGPT, **Tarefas** mostrará uma mensagem curta quando o trabalho em segundo plano diminuir: quando o limite de cinco horas chegar a cerca de 65% ou o limite semanal chegar a cerca de 90%. A mensagem informa quanto foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser renovado. Se não houver redefinições, nada será exibido.

Em uma Machine hospedada, sua Machine vê e usa as redefinições assim que o Codex na sua Machine estiver conectado à mesma conta do ChatGPT. Até lá, **Tarefas** e **Configurações** mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

No topo do painel, aparece qual limite foi atingido e quando será renovado. O trabalho fica aguardando e depois continua de onde parou. Nada se perde. Se houver redefinições no seu plano do ChatGPT, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login do Codex, **Ativar redefinições** abre a página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da primeira análise, **Tarefas** avisa, e a primeira análise começa automaticamente quando o limite for renovado. Se a conta de uma chave de API estiver sem créditos, adicione créditos com o provedor. A primeira análise começará automaticamente em alguns minutos. Uma chave de API sem limites de uso para consultar, como uma chave gratuita do Gemini, é considerada limitada quando o provedor continua recusando as solicitações. Nesse caso, o trabalho espera meia hora entre as tentativas.

Os limites de uma chave gratuita são baixos demais para sua Machine, e esperar não resolve. Quando uma chave gratuita, ou uma chave do Gemini que não consegue concluir um teste curto, atinge o limite, **Precisa de você** informa: "Sua chave de IA está atingindo os limites repetidamente, como acontece com chaves gratuitas." Use uma chave com cobrança ativada. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** muda para ela com um toque.

Se sua IA não responder ao teste curto a tempo ou ainda estiver iniciando, **Tarefas** informa: "Sua IA ainda não respondeu. Ela tentará de novo em alguns minutos." Você não precisa fazer nada: o teste será executado de novo automaticamente.

Se o provedor de IA recusar sua chave de API ou a cobrança antes da primeira análise, por exemplo, porque a chave foi excluída, a primeira análise fica aguardando. **Precisa de você** informa: "Sua chave de API parou de funcionar. Confira seus créditos, adicione uma nova chave ou use outra IA."

Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você pode colar uma nova chave, e **Use a IA incluída** muda para ela com um toque. Quando a nova chave responder a um teste curto, a primeira análise começará automaticamente.

Para outros limites, uma Machine hospedada que oferece IA incluída faz uma pergunta quando o limite é atingido: "Seu limite do ChatGPT foi atingido. Quer continuar usando a IA incluída até a renovação?" **Use a IA incluída** permite que o trabalho continue na hora. Em **IA**, você também verá "Seu login está funcionando. O limite será renovado às 16:30." Não é necessário entrar de novo por causa de um limite.

Depois que você entrar de novo no ChatGPT ou Claude, **IA** testa a conexão com uma pergunta curta. Ela informa "Está funcionando" ou explica o problema. Depois do login no ChatGPT, sua Machine precisa iniciar novamente, o que leva cerca de um minuto.

Seu próprio modelo continua sendo o principal: a IA incluída só o substitui enquanto o limite estiver em vigor, e o painel informa: "Usando a IA incluída até que seu limite do ChatGPT seja renovado às 18:30." Depois da renovação, seu próprio modelo assume de novo automaticamente. Quando o uso incluído do mês acabar, o limite volta a interromper o trabalho, como antes.

Quando o uso mensal da IA incluída acaba e você também está conectado ao ChatGPT ou Claude, essa IA assume o trabalho até o mês seguinte. No topo do painel, aparece uma mensagem como: "O uso da IA incluída acabou até 1º de janeiro. Seu ChatGPT está fazendo o trabalho até lá." Depois, a IA incluída volta a funcionar automaticamente. Uma chave de API só assume se já tiver sido usada pelo seu modelo principal.

**Parar de usar o ChatGPT** desativa essa opção, inclusive nos meses seguintes. Para ativá-la de novo, acesse **Modelo** em **Configurações**.

Se você não tiver uma IA própria ou se ela também tiver atingido o limite, o trabalho ficará aguardando. No topo do painel, aparecerá uma mensagem como: "O limite de uso da IA incluída foi atingido. Será renovado em 1º de janeiro." A mensagem pode demorar um ou dois minutos para aparecer.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo de outro plano ou provedor, ele assume quando um limite é atingido, e o trabalho não fica aguardando. No topo do painel, aparecerá: "Limite do ChatGPT atingido. Usando o modelo alternativo." Se o modelo alternativo parar de funcionar, o trabalho voltará a pausar.

Se o serviço de IA de uma tarefa estiver sobrecarregado ou parar de responder por um tempo, a tarefa continua com um modelo alternativo configurado que esteja funcionando, mesmo que já tenha começado a usar ferramentas. Sem um modelo alternativo funcionando, ela aguarda e tenta de novo por até seis horas. Novas tarefas continuam começando com o modelo que você costuma usar.

## Trocar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, troque-o na página de configuração, em Sua IA, ou em **Trocar sua IA**, abaixo do modelo. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
