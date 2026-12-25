---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele se empenha no raciocínio e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: ae98b017b8d10fd6
---
**Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você está conectado, por exemplo, pelo ChatGPT. A linha de cada modelo informa para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um único modelo faz tudo.

As IAs com que você conversa, como Claude ou ChatGPT conectados à sua Machine, são separadas: adicionar, trocar ou remover uma delas não muda nada aqui. Veja [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e trocar de opção quando quiser. A IA incluída não exige login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra e todo o resto, GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. Enquanto a IA incluída estiver em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será renovado.

A barra fica cheia quando o uso restante no mês não é suficiente para a próxima solicitação.

Com a IA incluída, menos tarefas são preparadas com antecedência, em um ritmo que evita consumir todo o uso do mês.

**Sua própria IA** usa seu login do ChatGPT, Claude ou outra IA. **Conecte seu próprio modelo** abre a seção Sua IA da sua conta, onde você faz login. Enquanto você não conectar uma IA própria, **IA** informa isso e a IA incluída continua funcionando. Quando o uso incluído do mês acabar e você ainda não tiver uma IA própria, **Conecte seu próprio modelo** também aparecerá ali.

Ao mudar para a IA incluída depois de atingir o limite do seu plano, o trabalho pode continuar na hora: os limites do seu plano não se aplicam à IA incluída.

Sua IA própria só assume depois de responder a uma mensagem de teste. Se ela não responder, a IA incluída continua funcionando e **IA** explica o motivo, por exemplo: "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** tenta usar sua IA própria mais uma vez.

Se uma Machine hospedada estiver sem uma IA funcionando, por exemplo, porque o login do ChatGPT ou do Claude não foi concluído, uma mensagem aparecerá no topo de **Tarefas**: **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: respostas mais rápidas que as do GPT-6.1 Sol pelo mesmo preço.

Se seu login do ChatGPT expirar, **Precisa de você** informa isso. Se você já tiver usado a IA incluída nesta Machine, ela continuará fazendo o trabalho até você entrar de novo.

Durante o horário de trabalho, sua Machine também avisa você uma vez por notificação no celular, Telegram e e-mail, de acordo com suas configurações. Se você ainda estiver desconectado três dias depois, receberá mais um e-mail informando quantas mensagens estão aguardando. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso se aplica aos logins de outros modelos.

Quando a The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. Ela renova o login com antecedência, em um momento tranquilo, nunca enquanto algo estiver em execução. Se a linha informar que a renovação não está funcionando ou continuar falhando, seu login continua funcionando e a equipe fica sabendo.

Em uma Machine hospedada, um login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois que você entra. Três dias antes, **Precisa de você** avisa, e você recebe um e-mail. Quando o login expirar, você receberá uma notificação e também o e-mail, caso ele ainda não tenha sido enviado. Até você entrar de novo, o trabalho em segundo plano fica pausado. **Entrar de novo** resolve isso em uma etapa e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou do Claude pode usar suas conversas para treinar modelos por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Direto no ChatGPT

Com um plano do ChatGPT, você pode entrar para usar a própria The Machine em **Configurações**, **Modelo**. O que você pedir será enviado diretamente ao ChatGPT, para receber respostas mais rápido: respostas, perguntas em Buscar e Ajuda e alterações em um rascunho. O uso continua contando para o seu plano do ChatGPT, como antes. Disponível apenas nos planos ChatGPT Go, Plus, Pro ou Business.

Se sua Machine já estiver usando seu plano do ChatGPT, um cartão em **Tarefas** poderá pedir que você entre mais uma vez. Até lá, tudo continua funcionando como antes. **Depois** oculta o cartão por uma semana. Você pode fazer isso algumas vezes. O botão continua disponível em **Configurações**, **Modelo**.

Depois que você entrar, sua Machine muda para essa opção automaticamente. Se seu plano não tiver o modelo escolhido ou se alguém da sua família fizer perguntas à sua Machine, ela continua funcionando como antes, e **Configurações**, **Modelo** explica o motivo.

Se o ChatGPT encerrar sua sessão, sua Machine voltará a funcionar como antes e pedirá que você entre de novo.

Em **Também para o trabalho que ela faz por conta própria**, você escolhe se essa sessão também será usada para análises, resumos e rascunhos.

Sua pergunta e as mensagens necessárias para respondê-la serão enviadas à OpenAI. Quando essa opção estiver ativada, também serão enviados os dados que ela lê para fazer análises, resumos e rascunhos. As perguntas feitas por alguém da sua Família nunca usam essa sessão.

O login acontece na página do ChatGPT. No app da The Machine, no celular ou computador, e no computador em que sua Machine está em execução, você voltará a entrar automaticamente. Em outro navegador, copie um endereço no final do processo: depois que você confirmar, uma página será exibida, mas não abrirá. Copie o endereço dela e cole em **Configurações**, **Modelo**.

O login fica salvo no computador ou servidor em que sua Machine está em execução, e em nenhum outro lugar. Depois que você entrar, poderá ver a sessão e sair dela em qualquer dispositivo.

Um plano ChatGPT Business exige primeiro uma configuração: um administrador global precisa abrir [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e definir **Use ChatGPT plan** como **Allowed**. Até lá, o ChatGPT informa que sua organização restringe o acesso. Você não é o administrador? **Copiar uma mensagem para enviar** traz o texto para enviar a ele. Depois, entre de novo.

Depois que você entrar, **Também para o trabalho que ela faz por conta própria** será uma segunda opção, desativada até você ativá-la. Ela se aplica às análises, aos resumos e aos rascunhos que sua Machine prepara. As mensagens usadas para isso também são enviadas à OpenAI.

**Gerenciar uso** abre as configurações do ChatGPT, onde você pode ver o uso dos seus apps e definir um limite para cada um. Quando aparecer **Limite de uso atingido**, as respostas ficarão aguardando até o ChatGPT ter disponibilidade novamente.

**Sair** encerra a sessão no ChatGPT e no seu computador. Seu outro login do ChatGPT continua como está.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para os chats das suas tarefas e para a Ajuda. Você só verá os modelos e níveis disponíveis no seu login.

Quando uma nova versão de um modelo da sua lista for lançada, sua Machine poderá adicioná-la ao seletor. Ela verifica isso diariamente e também depois de uma atualização ou de um login. O modelo atual continua selecionado, e os modelos que você remover continuam removidos. A IA incluída mantém seus próprios modelos.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas é mais lento e consome mais do seu plano. **Raciocínio ultra** usa assistentes para as perguntas mais difíceis e consome mais do que os outros níveis. Uma nova Machine começa com **Raciocínio baixo**, que oferece bons resultados consumindo bem menos do seu plano. Uma alteração passa a valer a partir da mensagem seguinte.

Para mudar o modelo ou o nível de raciocínio de apenas um chat, toque nele abaixo da caixa de mensagem. Escolha novamente a opção das Configurações para voltar a seguir as Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência continuam usando seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais dos planos ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será renovado. Só consultar essa informação não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando você usa cerca de 65% do limite de 5 horas. As verificações de novas mensagens continuam até cerca de 90% do limite semanal. As outras tarefas usam cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

Se GPT Astra for seu modelo principal, o trabalho em segundo plano usará o modelo Sol elegível mais recente da sua lista, do mesmo provedor. Se não houver um modelo Sol na lista, sua Machine adicionará um quando encontrar um modelo elegível. Até lá, ou se você remover o único modelo Sol, o trabalho em segundo plano continuará usando seu modelo principal. Astra não é usado como alternativa para o trabalho em segundo plano. Seus chats continuam usando o modelo escolhido por você.

Com um login do ChatGPT e uma versão do OpenClaw anterior a 2026.11.10, o trabalho em segundo plano usa GPT-6.1 Sol no lugar de GPT-6.2 Sol, quando permitido. Nessa versão, GPT-6.2 Sol não reutiliza as instruções armazenadas em cache e, por isso, consome mais do seu plano.

Antes de uma verificação, um modelo pequeno, GPT-6 Luna com ChatGPT ou Haiku com Claude, separa newsletters, promoções e avisos de apps que claramente não exigem atenção. Assim, as verificações consomem menos do seu plano. Essas mensagens continuam disponíveis na busca. Mensagens escritas por pessoas, contas, alertas de segurança e códigos de login sempre são verificadas.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano do ChatGPT, Tarefas mostrará uma mensagem curta quando o trabalho em segundo plano diminuir o ritmo: ao atingir cerca de 65% do limite de 5 horas ou 90% do limite semanal. Ela informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até a renovação desse limite. Se não houver redefinições disponíveis, nada será exibido.

Em uma Machine hospedada, sua Machine encontra e usa redefinições quando o Codex na sua Machine está conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Isso abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

No topo do painel, você verá qual limite foi atingido e quando será renovado. O trabalho fica aguardando e depois continua de onde parou. Nada é perdido. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login do Codex, **Ativar redefinições** abre a página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da sua primeira conferência, Tarefas avisará, e a primeira conferência começará automaticamente quando o limite for renovado. Se a conta de uma chave de API estiver sem créditos, adicione créditos no serviço do provedor. A primeira conferência começará automaticamente em alguns minutos. Uma chave de API sem limites de uso disponíveis para consulta, como uma chave Gemini gratuita, será considerada limitada quando o provedor continuar recusando as solicitações. Nesse caso, o trabalho aguardará meia hora entre as tentativas.

Os limites das chaves gratuitas são baixos demais para sua Machine, e esperar não resolve o problema. Quando uma chave gratuita ou uma chave Gemini que não consegue realizar um teste curto atinge o limite, **Precisa de você** informa: "Sua chave de IA continua atingindo os limites, como acontece com chaves gratuitas." Use uma chave com faturamento ativado. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** muda para essa opção com um toque.

Se sua IA não responder ao teste curto a tempo ou ainda estiver iniciando, Tarefas mostrará: "Sua IA ainda não respondeu. Ela tentará de novo em alguns minutos." Você não precisa fazer nada: o teste será executado novamente automaticamente.

Se o provedor da sua IA recusar sua chave de API ou o faturamento antes da primeira conferência, por exemplo, porque a chave foi excluída, a conferência ficará aguardando. **Precisa de você** informa: "Sua chave de API parou de funcionar. Confira seus créditos, adicione uma nova chave ou use outra IA."

Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você pode colar uma nova chave, e **Use a IA incluída** muda para essa opção com um toque. Quando a nova chave responder a um teste curto, a primeira conferência começará automaticamente.

Para outros limites, uma Machine hospedada que oferece IA incluída perguntará quando o limite for atingido: "Seu limite do ChatGPT foi atingido. Quer continuar usando a IA incluída até ele ser renovado?" **Use a IA incluída** permite que seu trabalho continue na hora. A mesma mensagem aparece na etapa de IA da página de configuração.

Seu modelo próprio continua sendo o principal: a IA incluída só o substitui enquanto durar o limite, e o painel informa: "Usando a IA incluída até seu limite do ChatGPT ser renovado às 18:30." Depois da renovação, seu modelo próprio assume automaticamente. Quando o uso incluído do mês acabar, o trabalho voltará a aguardar, como antes.

Quando o uso mensal da IA incluída acabar e você também estiver conectado ao ChatGPT ou ao Claude, esse serviço fará o trabalho até o mês seguinte. No topo do painel, você verá uma mensagem como: "O uso da IA incluída acabou até 1º de jan. O ChatGPT está fazendo o trabalho até lá." Depois, a IA incluída volta a funcionar automaticamente. Uma chave de API só assume se já estiver sendo usada pelo seu modelo principal.

**Parar de usar o ChatGPT** encerra essa opção e ela continuará desativada nos meses seguintes. Ative-a novamente em Configurações, **Modelo**.

Se você não tiver uma IA própria ou se ela também tiver atingido o limite, o trabalho ficará aguardando. No topo do painel, você verá uma mensagem como: "O limite de uso da IA incluída foi atingido. Será renovado em 1º de jan."

## Com uma alternativa

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido, sem deixar o trabalho aguardando. No topo do painel, você verá: "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, o trabalho voltará a pausar.

Se o serviço de IA de uma tarefa estiver sobrecarregado ou parar de responder por pouco tempo, a tarefa continuará usando um modelo alternativo que esteja funcionando e que você tenha configurado, mesmo que ela já tenha começado a usar ferramentas. Sem um modelo alternativo funcionando, ela aguardará e tentará de novo por até seis horas. As novas tarefas continuam começando com seu modelo de sempre.

## Alterar o modelo principal

O modelo principal é usado no restante da The Machine. Em uma Machine hospedada, altere-o na página de configuração, em Sua IA, ou com **Alterar login** em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
