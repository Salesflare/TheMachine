---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 348eef000b7ea857
---
**Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você entrou, por exemplo, com o ChatGPT. A linha de cada modelo indica para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um único modelo faz tudo.

As IAs com que você conversa, como Claude ou ChatGPT conectado à sua Machine, são separadas. Adicionar, trocar ou remover uma delas não muda nada aqui. Consulte [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e trocar de opção quando quiser. A IA incluída não exige login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra e todo o resto, GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. Enquanto a IA incluída estiver em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será redefinido.

A barra fica cheia quando o uso restante no mês não é suficiente para a próxima solicitação.

Com a IA incluída, menos tarefas são preparadas com antecedência, em um ritmo que evita esgotar o uso do mês.

**Sua própria IA** usa seu login do ChatGPT, Claude ou de outra IA. **Conecte seu próprio modelo** abre a seção Sua IA na sua conta, onde você faz login. Até conectar uma IA própria, a incluída continua funcionando. Quando o uso incluído do mês acabar, **Conecte seu próprio modelo** também aparece. Se você mudar para a IA incluída depois de atingir o limite do seu plano, o trabalho continua na hora: os limites do seu plano não afetam a IA incluída.

Sua IA só assume depois de responder a uma mensagem de teste. Se ela não responder, a IA incluída continua funcionando e **IA** explica o motivo, por exemplo: "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** solicita uma resposta da sua IA mais uma vez.

Se uma Machine hospedada ficar sem uma IA funcionando, por exemplo, depois de um login do ChatGPT ou Claude que não foi concluído, uma mensagem aparece no topo de **Tarefas**: **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: respostas mais rápidas que o GPT-6.1 Sol pelo mesmo preço.

Se o login do ChatGPT terminar, **Precisa de você** avisa. Durante o horário de trabalho, sua Machine também envia um aviso uma vez por notificação no celular, Telegram e e-mail, de acordo com suas configurações. Se você ainda estiver sem login três dias depois, receberá mais um e-mail com a quantidade de mensagens aguardando. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso se aplica aos logins de outros modelos.

Quando The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em andamento. Se a linha indicar que a renovação não está funcionando ou continuar falhando, seu login ainda funciona, e a equipe fica sabendo do problema.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele termina cerca de quatro semanas depois que você entrou. **Precisa de você** avisa com três dias de antecedência, e você recebe um e-mail. Quando o login termina, você recebe uma notificação e também o e-mail, caso ainda não tenha sido enviado. O trabalho em segundo plano aguarda até você entrar de novo. **Entrar de novo** resolve o problema em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinamento por padrão. **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Direto no ChatGPT

Em um computador seu, sua Machine pode oferecer **Continuar com o ChatGPT** em **Configurações**, **Modelo** (desativado por enquanto, `chatgpt_own_sign_in` em config.json). O que você pedir será enviado direto ao ChatGPT, para receber respostas mais rápido: respostas, perguntas na Busca e na Ajuda e alterações em um rascunho. Como antes, isso conta para o seu plano do ChatGPT.

Sua pergunta e as mensagens necessárias para respondê-la são enviadas à OpenAI. Uma pergunta feita por alguém da sua Família nunca usa esse login.

Entre pelo navegador no computador em que sua Machine está funcionando. Você faz isso na própria página do ChatGPT, e sua Machine mantém o login somente nesse computador.

Depois que você entrar, **Também para o trabalho que ela faz por conta própria** aparece como uma segunda opção, desativada até você ativá-la: para análises, resumos e rascunhos que ela prepara. Essas mensagens também são enviadas à OpenAI.

**Gerenciar uso** abre as configurações do ChatGPT, onde você vê o que seus apps usaram e pode definir um limite para cada um. Quando aparece **Limite de uso atingido**, essas respostas aguardam até o ChatGPT voltar a ter disponibilidade.

**Sair** encerra a sessão no ChatGPT e no seu computador. Seu outro login do ChatGPT continua como está.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para os chats de tarefas e a Ajuda. Você só verá os modelos e níveis disponíveis para o seu login.

Quando uma versão mais recente de um modelo que já está na sua lista for lançada, sua Machine poderá adicioná-la ao seletor. Ela verifica isso diariamente e após uma atualização ou login. O modelo atual continua selecionado, e um modelo removido continua fora da lista. A IA incluída mantém seus próprios modelos.

Mais raciocínio melhora as respostas para perguntas difíceis, mas é mais lento e consome mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A alteração vale a partir da mensagem seguinte.

Para alterar essa opção em apenas um chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Escolha novamente a opção de Configurações para usar as configurações gerais.

As verificações, seu perfil e os rascunhos preparados com antecedência continuam usando seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais dos planos ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será redefinido. Consultar essas informações não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando chega a cerca de 65% do limite de 5 horas. As verificações de novas mensagens continuam até cerca de 90% do limite semanal. O restante do trabalho consome cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

Se GPT Astra for seu modelo principal, o trabalho em segundo plano usa o modelo Sol mais recente da sua lista que atenda aos requisitos e seja do mesmo provedor. Se não houver nenhum modelo Sol na lista, sua Machine adiciona um quando encontra um modelo adequado. Até lá, ou se você remover o único Sol, o trabalho em segundo plano continua usando seu modelo principal. Astra não é usado como alternativa para o trabalho em segundo plano. Seus chats continuam usando o modelo que você escolheu.

Com um login do ChatGPT e uma versão do OpenClaw anterior a 2026.11.10, o trabalho em segundo plano usa GPT-6.1 Sol em vez de GPT-6.2 Sol, quando permitido. Nessa versão, GPT-6.2 Sol não reutiliza as instruções em cache e, por isso, consome mais do seu plano.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com ChatGPT, Haiku com Claude) separa newsletters, promoções e avisos de apps que claramente não precisam de atenção, para que as verificações consumam menos do seu plano. Essas mensagens continuam aparecendo na busca. Mensagens escritas por uma pessoa, contas, alertas de segurança e códigos de login sempre são verificados.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano do ChatGPT, **Tarefas** mostra uma mensagem curta quando o trabalho em segundo plano fica mais lento: ao atingir cerca de 65% do limite de 5 horas ou 90% do limite semanal. A mensagem informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirma. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições disponíveis, nada será exibido.

Em uma Machine hospedada, sua Machine detecta e usa as redefinições assim que o Codex na sua Machine estiver conectado à mesma conta do ChatGPT. Até lá, **Tarefas** e **Configurações** mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

O topo do painel informa qual limite foi atingido e quando será redefinido. O trabalho aguarda e depois continua de onde parou. Nada é perdido. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login do Codex, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da primeira verificação, **Tarefas** informa isso, e a primeira verificação começa automaticamente quando o limite for redefinido. Se a conta associada a uma chave de API ficar sem créditos, adicione créditos pelo provedor. A primeira verificação começa automaticamente em alguns minutos. Uma chave de API sem limites de uso disponíveis para consulta, como uma chave gratuita do Gemini, é considerada limitada se o provedor continuar recusando as solicitações. Nesse caso, o trabalho aguarda meia hora entre as tentativas.

Os limites de uma chave gratuita são baixos demais para sua Machine, e esperar não resolve o problema. Se uma chave gratuita, ou uma chave do Gemini que não passa em um teste rápido, atingir o limite, **Precisa de você** informa: "Sua chave de IA está atingindo os limites, como acontece com chaves gratuitas." Use uma chave com cobrança ativada. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** troca de opção com um toque.

Se sua IA não responder ao teste rápido a tempo ou o OpenClaw ainda estiver iniciando, **Tarefas** informa: "Sua IA ainda não respondeu. Ela tentará de novo em alguns minutos." Você não precisa fazer nada: o teste será repetido automaticamente.

Se o provedor da sua IA recusar sua chave de API ou a cobrança antes da primeira verificação, por exemplo, porque a chave foi excluída, a primeira verificação aguardará. **Precisa de você** informa: "Sua chave de API parou de funcionar. Verifique seus créditos, adicione uma chave nova ou use outra IA."

Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você cola uma chave nova, e **Use a IA incluída** troca de opção com um toque. Quando a chave nova responder a um teste rápido, a primeira verificação começará automaticamente.

Para outros limites, uma Machine hospedada que oferece IA incluída pergunta quando o limite é atingido: "Você atingiu o limite do ChatGPT. Quer continuar com a IA incluída até o limite ser redefinido?" **Use a IA incluída** permite retomar o trabalho na hora. A mesma mensagem aparece na etapa de IA da sua página de configuração.

Seu próprio modelo continua sendo o principal. A IA incluída só assume enquanto durar o limite, e o painel informa: "Usando a IA incluída até o limite do ChatGPT ser redefinido às 18:30." Depois da redefinição, seu próprio modelo volta a assumir automaticamente. Quando o uso incluído do mês acabar, o trabalho aguardará como antes.

Quando a IA incluída for seu modelo principal e o uso do mês acabar, o trabalho aguardará até o mês seguinte, e o topo do painel avisará, por exemplo: "Limite de uso da IA incluída atingido. Será redefinido em 1º de janeiro." Para continuar antes disso, troque para seu próprio modelo em **Configurações**, **Modelo**.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido, sem interromper o trabalho. O topo do painel informa: "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, as pausas voltam.

Se o serviço de IA de uma tarefa estiver sobrecarregado ou parar de responder por um instante, a tarefa continua com um modelo alternativo que esteja funcionando e que você tenha configurado, mesmo que já tenha começado a usar ferramentas. Sem um modelo alternativo funcionando, ela aguarda e tenta de novo por até seis horas. As tarefas novas continuam usando seu modelo habitual.

## Alterar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, altere-o na sua página de configuração, em Sua IA, ou em **Alterar login**, na seção **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
