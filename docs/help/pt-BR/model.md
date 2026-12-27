---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 46f7ee2cb87c6b50
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você entrou na conta, por exemplo, com o ChatGPT. A linha de cada modelo informa para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um único modelo faz tudo.

As IAs com que você conversa, como Claude ou ChatGPT conectado à sua Machine, são separadas: adicionar, trocar ou remover uma delas não muda nada aqui. Veja [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA**, e trocar de opção quando quiser. A IA incluída não exige login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra, e todo o resto usa GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. **IA** mostra qual delas está fazendo o trabalho. Enquanto a IA incluída estiver em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será renovado.

A barra fica cheia quando o que resta do mês não é suficiente para a próxima solicitação.

Com a IA incluída, menos tarefas são preparadas com antecedência, em um ritmo que evita que o uso do mês acabe.

**Sua própria IA** usa seu login do ChatGPT, Claude ou de outra IA. **Conecte seu próprio modelo** abre a seção Sua IA da sua conta, onde você pode entrar. Até conectar uma IA sua, **IA** informa isso e a IA incluída continua funcionando. Quando o uso incluído do mês acabar e você ainda não tiver uma IA própria, **Conecte seu próprio modelo** também aparece.

Ao mudar para a IA incluída depois de atingir o limite do seu plano, o trabalho continua na hora: os limites do seu plano não afetam a IA incluída.

Sua própria IA só assume quando responde a uma mensagem de teste. Se não responder, a IA incluída continua funcionando e **IA** informa o motivo, como "Sua IA não respondeu a tempo." ou "Sua IA atingiu o limite de uso." **Tentar de novo** tenta usar sua própria IA mais uma vez.

Se uma Machine hospedada ficar sem uma IA funcionando, por exemplo, depois de um login do ChatGPT ou Claude que não foi concluído, uma mensagem aparece no topo de **Tarefas**: **Entrar de novo** faz o login ali mesmo, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: ele responde mais rápido que GPT-6.1 Sol pelo mesmo preço.

Se seu login do ChatGPT expirar, **Precisa de você** avisa. Se você já usou a IA incluída nesta Machine, ela continua fazendo o trabalho até você entrar de novo.

Durante o horário de trabalho, sua Machine também avisa uma vez por notificação no celular, Telegram e e-mail, de acordo com suas configurações. Se você ainda não tiver entrado na conta três dias depois, recebe mais um e-mail com a quantidade de mensagens aguardando. **Entrar de novo** abre o painel com o login pronto e retoma o trabalho em segundo plano. O mesmo aviso vale para os logins de outros modelos.

Quando The Machine renova seu login do ChatGPT por conta própria, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em execução. Se a linha informar que a renovação não está funcionando ou continuar falhando, seu login continua válido e a equipe fica sabendo.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois de você entrar. Três dias antes, **Precisa de você** avisa e você recebe um e-mail. Depois que o login expirar, você recebe uma notificação e também esse e-mail, caso ainda não tenha sido enviado. Até você entrar de novo, o trabalho em segundo plano fica pausado.

**Entrar de novo** mostra uma etapa por vez: **Abrir o Claude** e, em seguida, colar o código exibido. Sua Machine faz uma pergunta curta ao Claude e informa se está funcionando. Se você parar no meio do processo ou o código for recusado, o login anterior continua como estava.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinar modelos por padrão: **Desativar o treinamento com seus dados** abre essa configuração no site do provedor, e **Feito** oculta a linha.

## Direto no ChatGPT

Com um plano do ChatGPT, você pode entrar na conta usada pela The Machine em **Configurações**, **Modelo**. Assim, o que você pedir vai direto para o ChatGPT, e as respostas chegam mais rápido: respostas, perguntas em Busca e Ajuda, alterações em um rascunho. O uso é contabilizado no seu plano do ChatGPT, como antes. Disponível apenas nos planos ChatGPT Go, Plus, Pro ou Business, não no plano gratuito.

Se sua Machine já funciona com seu plano do ChatGPT, um cartão em **Tarefas** pode pedir que você entre mais uma vez. Até lá, tudo continua funcionando como agora. **Depois** oculta o cartão por uma semana. Isso pode acontecer algumas vezes, e o botão continua em **Configurações**, **Modelo**.

Depois que você entrar, sua Machine muda para essa opção automaticamente. Se o seu plano não incluir o modelo escolhido ou se alguém da sua família fizer perguntas à sua Machine, ela continua como estava, e **Configurações**, **Modelo** informa o motivo.

Se o login do ChatGPT expirar, sua Machine volta a funcionar como antes e pede que você entre de novo.

Em **Também para o trabalho que ela faz por conta própria**, você escolhe se as revisões, os resumos e os rascunhos também devem usar esse login.

Sua pergunta e as mensagens necessárias para respondê-la são enviadas à OpenAI. Se essa opção estiver ativada, também são enviados os conteúdos que ela lê para fazer revisões, resumos e rascunhos. As perguntas feitas por alguém da sua Família nunca usam esse login.

O login é feito na página do ChatGPT. No app da The Machine, no celular ou computador, e no computador em que sua Machine está, você volta já conectado. Em outro navegador, copie um endereço no final: depois que você confirmar, aparece uma página que não abre. Copie o endereço dela e cole na janela que está aguardando. Fechou a janela? **Mostrar**, em **Configurações**, **Modelo**, abre de novo.

O login fica salvo apenas no computador ou servidor em que sua Machine está, e em nenhum outro lugar. Depois que você entrar, poderá ver o login e sair da conta em qualquer dispositivo.

Um plano ChatGPT Business precisa de uma configuração antes: um administrador global precisa abrir [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e definir **Usar plano do ChatGPT** como **Permitido**. Até lá, o ChatGPT informa que sua organização restringe o acesso. Não é administrador? **Copiar uma mensagem para enviar** mostra o texto. Depois, entre de novo.

Depois que você entrar, **Também para o trabalho que ela faz por conta própria** será uma segunda opção, desativada até você ativá-la: para revisões, resumos e rascunhos que sua Machine prepara. As mensagens necessárias para isso também são enviadas à OpenAI.

**Gerenciar uso** abre as configurações do ChatGPT, onde você pode ver o que seus apps usaram e definir um limite para cada um. Quando aparecer **Limite de uso atingido**, as respostas ficam aguardando até que o ChatGPT tenha disponibilidade novamente.

**Sair** encerra a sessão no ChatGPT e no seu computador. Seu outro login do ChatGPT continua como estava.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para os chats das suas tarefas e para a Ajuda. Você só vê os modelos e níveis disponíveis no seu login.

Quando uma nova versão de um modelo da sua lista é lançada, sua Machine pode adicioná-la ao seletor. Ela verifica isso todos os dias e depois de uma atualização ou login. O modelo selecionado continua selecionado, e um modelo removido continua removido. A IA incluída mantém seus próprios modelos.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas é mais lento e consome mais do seu plano. **Raciocínio máximo** usa modelos auxiliares para as perguntas mais difíceis e consome mais. Uma Machine nova começa com **Pouco raciocínio**: bons resultados com bem menos uso do seu plano. A alteração vale a partir da próxima mensagem.

Para mudar a configuração em apenas um chat, toque no modelo ou nível de raciocínio abaixo da caixa de mensagem. Escolha novamente a opção das Configurações para seguir as configurações gerais.

As verificações, seu perfil e os rascunhos preparados com antecedência mantêm seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanal de um plano ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será renovado. Consultar essas informações não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando o limite de 5 horas chega a cerca de 65%. As verificações de novas mensagens continuam até o limite semanal chegar a cerca de 90%. O restante do trabalho usa cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

Se GPT Astra for seu modelo principal, o trabalho em segundo plano usa o modelo Sol elegível mais recente da sua lista, do mesmo provedor. Se não houver nenhum modelo Sol na lista, sua Machine adiciona um quando encontra um modelo elegível. Até lá, ou se você remover o único modelo Sol, o trabalho em segundo plano continua usando seu modelo principal. Astra não é usado como alternativa para o trabalho em segundo plano. Seus chats continuam usando o modelo escolhido.

Com um login do ChatGPT e uma versão do OpenClaw anterior a 2026.11.10, o trabalho em segundo plano usa GPT-6.1 Sol em vez de GPT-6.2 Sol, quando permitido. Nessa versão, GPT-6.2 Sol não reutiliza as instruções em cache, então consome mais do seu plano.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com ChatGPT, Haiku com Claude) separa newsletters, promoções e avisos de apps que claramente não exigem nenhuma ação, para que as verificações consumam menos do seu plano. Eles continuam disponíveis na busca. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificados.

## Antes de atingir um limite

Se seu plano do ChatGPT tiver redefinições disponíveis, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano fica mais lento: quando o limite de 5 horas chega a cerca de 65% ou o limite semanal chega a cerca de 90%. A mensagem informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até a redefinição daquele limite. Se não houver redefinições disponíveis, nada aparece.

Em uma Machine hospedada, sua Machine detecta e usa as redefinições assim que o Codex na sua Machine está conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção conecta você ao Codex com um código, como no login do ChatGPT.

## Quando um limite é atingido

No topo do painel, aparece qual limite foi atingido e quando será renovado. O trabalho aguarda e depois continua de onde parou. Nada se perde. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login do Codex, **Ativar redefinições** conecta você ao Codex primeiro. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da sua primeira consulta, Tarefas informa isso, e a primeira consulta começa sozinha assim que o limite for renovado. Se a conta de uma chave de API ficar sem créditos, adicione créditos no provedor. A primeira consulta começa sozinha em poucos minutos. Uma chave de API sem limites de uso disponíveis, como uma chave gratuita do Gemini, é considerada limitada quando o provedor continua recusando as solicitações. Nesse caso, o trabalho aguarda meia hora entre as tentativas.

Os limites de uma chave de nível gratuito são baixos demais para sua Machine, e esperar não resolve isso. Quando uma chave de nível gratuito, ou uma chave do Gemini que não consegue concluir um teste curto, atinge o limite, **Precisa de você** informa: "Sua chave de IA continua atingindo os limites, como acontece com chaves de nível gratuito." Use uma chave com cobrança ativada. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** troca de opção com um toque.

Se sua IA não responder ao teste curto a tempo ou ainda estiver iniciando, Tarefas informa: "Sua IA ainda não respondeu. Ela vai tentar de novo em alguns minutos." Você não precisa fazer nada: o teste será repetido automaticamente.

Se o provedor da sua IA recusar sua chave de API ou a cobrança antes da primeira consulta, por exemplo, porque a chave foi excluída, a primeira consulta fica aguardando. **Precisa de você** informa: "Sua chave de API parou de funcionar. Confira seus créditos, adicione uma chave nova ou use outra IA."

Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você pode colar uma chave nova, e **Use a IA incluída** troca de opção com um toque. Assim que a chave nova responder a um teste curto, a primeira consulta começa sozinha.

Para outros limites, quando o limite é atingido, uma Machine hospedada que oferece a IA incluída pergunta: "Seu limite do ChatGPT foi atingido. Quer continuar usando a IA incluída até a renovação?" **Use a IA incluída** retoma o trabalho na hora. Em **IA**, você também verá: "Seu login está funcionando. O limite será renovado às 16:30." Não é necessário entrar de novo por causa de um limite.

Depois que você entrar de novo no ChatGPT ou Claude, **IA** testa o login com uma pergunta curta. A mensagem informa "Está funcionando" ou explica o problema. Depois do login do ChatGPT, sua Machine reinicia primeiro, o que leva cerca de um minuto.

Sua própria IA continua sendo a principal: a IA incluída só a substitui enquanto durar o limite, e o painel informa: "Usando a IA incluída até seu limite do ChatGPT ser renovado às 18:30." Depois da renovação, sua própria IA assume de novo automaticamente. Quando o uso incluído do mês acabar, o limite volta a valer como antes.

Quando o uso mensal da IA incluída acabar e você também estiver conectado ao ChatGPT ou Claude, essa IA fará o trabalho até o início do próximo mês. No topo do painel, aparecerá algo como: "O uso da IA incluída acabou até 1º de jan. Seu ChatGPT está fazendo o trabalho até lá." Depois, a IA incluída volta a funcionar automaticamente. Uma chave de API só assume se já estiver usando seu modelo principal.

**Parar de usar o ChatGPT** encerra essa opção, inclusive nos meses seguintes. Ative-a de novo em Configurações, **Modelo**.

Se você não tiver uma IA própria ou se ela também atingir o limite, o trabalho aguarda. No topo do painel, aparecerá algo como: "O limite de uso da IA incluída foi atingido. Será renovado em 1º de jan." A mensagem pode demorar um ou dois minutos para aparecer.

## Com uma alternativa

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido, sem deixar nada aguardando. No topo do painel, aparecerá: "Limite do ChatGPT atingido. Usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, o trabalho volta a pausar.

Se o serviço de IA de uma tarefa estiver sobrecarregado ou parar de responder por um tempo, a tarefa continua com uma alternativa que você configurou, mesmo que já tenha começado a usar ferramentas. Sem uma alternativa funcionando, ela aguarda e tenta de novo por até seis horas. Novas tarefas continuam usando seu modelo habitual.

## Trocar o modelo principal

O modelo principal é o que o restante da The Machine usa. Em uma Machine hospedada, troque-o na página de configuração, em Sua IA, ou usando **Trocar sua IA** abaixo do modelo. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
