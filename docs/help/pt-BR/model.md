---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 9cff4d9ebc0e5d1a
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem o trabalho e como você está conectado, por exemplo, pelo ChatGPT. A descrição de cada modelo informa para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um modelo faz tudo.

As IAs com que você conversa, como Claude ou ChatGPT conectado à sua Machine, são independentes. Adicionar, trocar ou remover uma delas não muda nada aqui. Veja [Trocar ou adicionar uma IA](ai-connections.md#switch-or-add-an-ai).

## IA incluída ou sua própria IA

Quando sua conta hospedada oferece essa opção, **IA** permite escolher **Incluída** ou **Sua própria IA** e trocar de opção quando quiser. A opção Incluída não exige login e usa modelos menores, adequados para o uso diário: os rascunhos usam GPT-6.1 Terra, e todo o resto, GPT-6 Luna. A opção Sua própria IA usa os modelos mais avançados do seu plano. Enquanto a opção Incluída estiver em uso, uma barra mostra quanto do uso deste mês já foi consumido e quando ele será redefinido.

A barra fica cheia quando o que resta do mês não é suficiente para a próxima solicitação.

Com a opção Incluída, menos tarefas são preparadas com antecedência, em um ritmo que garante que o limite do mês nunca seja consumido.

**Sua própria IA** usa seu login do ChatGPT, Claude ou de outra IA. **Conecte seu próprio modelo** abre a seção Sua IA da sua conta, onde você faz login. Até conectar um modelo seu, a opção Incluída continua funcionando. Quando o uso incluído do mês acabar, **Conecte seu próprio modelo** também aparece. Se você mudar para a opção Incluída depois de atingir o limite do seu plano, o trabalho continua na hora: os limites do seu plano não se aplicam à opção Incluída.

Seu modelo só assume depois de responder a uma mensagem de teste. Se não responder, a opção Incluída continua funcionando, e **IA** informa o motivo, como “Sua IA não respondeu a tempo.” ou “Sua IA atingiu o limite de uso.” **Tentar de novo** solicita mais uma vez que seu modelo responda.

Uma Machine hospedada sem uma IA funcionando, por exemplo, depois que o login do ChatGPT ou Claude não foi concluído, informa isso no topo de **Tarefas**. **Entrar de novo** abre a seção Sua IA, e **Use a IA incluída** retoma o trabalho com um toque.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: respostas mais rápidas que as do GPT-6.1 Sol, pelo mesmo preço.

Se o login do ChatGPT expirar, **Precisa de você** informa isso. Durante o horário de trabalho, sua Machine também avisa uma vez por notificação no celular, Telegram e e-mail, de acordo com suas configurações. **Entrar de novo** retoma o trabalho em segundo plano. O mesmo aviso vale para o login de outros modelos.

Quando The Machine renova seu login do ChatGPT automaticamente, a descrição mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em andamento. Se a descrição disser que a renovação não está funcionando ou continuar falhando, seu login continuará funcionando, e a equipe será avisada.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois que você faz login. Três dias antes, **Precisa de você** informa isso, e você recebe um e-mail. Quando o login expirar, você receberá uma notificação, além daquele e-mail, caso ainda não tenha sido enviado. O trabalho em segundo plano fica pausado até você entrar de novo. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinamento por padrão. **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a mensagem.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para os chats das suas tarefas e para a Ajuda. Você só verá os modelos e níveis oferecidos pelo seu login.

Quando uma versão mais recente de um modelo que já está na sua lista for lançada, sua Machine poderá adicioná-la ao seletor. Ela verifica isso diariamente e depois de uma atualização ou login. O modelo atual continuará selecionado, e um modelo que você remover continuará removido. A IA incluída mantém seus próprios modelos.

Mais raciocínio melhora as respostas para perguntas difíceis, mas é mais lento e consome mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais do que qualquer outro nível. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para mudar o modelo ou o nível de raciocínio em apenas um chat, toque nele abaixo da caixa de mensagem. Escolha novamente a opção de Configurações para seguir as Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência mantêm seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, a tela mostrará quanto foi usado e quando cada limite será redefinido. Só consultar não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando o limite de 5 horas chega a cerca de 65%. As verificações de novas mensagens continuam até o limite semanal chegar a cerca de 90%. O restante do trabalho usa cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

Se GPT Astra for seu modelo principal, o trabalho em segundo plano usará o modelo Sol mais recente e elegível da sua lista, do mesmo provedor. Se a lista não tiver nenhum modelo Sol, sua Machine adicionará um quando encontrar um modelo elegível. Até lá, ou se você remover o único modelo Sol, o trabalho em segundo plano continuará usando seu modelo principal. Astra não será usado como alternativa para o trabalho em segundo plano. Seus chats continuam usando o modelo escolhido por você.

Com um login do ChatGPT e uma versão do OpenClaw anterior a 2026.11.10, o trabalho em segundo plano usa GPT-6.1 Sol no lugar de GPT-6.2 Sol, quando permitido. Nessa versão, GPT-6.2 Sol não reutiliza as instruções em cache e, por isso, consome mais do seu plano.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com ChatGPT, Haiku com Claude) separa newsletters, promoções e avisos de aplicativos que claramente não exigem atenção, para que as verificações consumam menos do seu plano. Essas mensagens continuam disponíveis na busca. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificados.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano do ChatGPT, Tarefas mostrará uma mensagem curta quando o trabalho em segundo plano diminuir o ritmo: quando o limite de 5 horas chegar a cerca de 65% ou o limite semanal chegar a cerca de 90%. A mensagem informa quanto foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições, nada será exibido.

Em uma Machine hospedada, sua Machine detecta e usa as redefinições quando o Codex na sua Machine está conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você faz login com um código, como no login do ChatGPT.

## Quando um limite é atingido

No topo do painel, aparece qual limite foi atingido e quando será redefinido. O trabalho fica pausado e depois continua de onde parou. Nada é perdido. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login do Codex, **Ativar redefinições** abre a página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da primeira verificação, Tarefas informa isso, e a primeira verificação começa automaticamente quando o limite for redefinido. Se a conta de uma chave de API ficar sem créditos, adicione créditos pelo provedor. A primeira verificação começará automaticamente em alguns minutos. Uma chave de API sem limites de uso para consultar, como uma chave gratuita do Gemini, será considerada limitada se o provedor continuar recusando as solicitações. Nesse caso, o trabalho aguardará meia hora entre as tentativas.

Os limites de uma chave gratuita são baixos demais para sua Machine, e esperar não resolve. Quando uma chave gratuita, ou uma chave do Gemini que não consegue realizar um teste curto, atingir o limite, **Precisa de você** informa: “Sua chave de IA está atingindo os limites continuamente, como acontece com chaves gratuitas.” Use uma chave com faturamento ativado. Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, e **Use a IA incluída** muda para essa opção com um toque.

Se sua IA não responder ao teste curto a tempo, ou se o OpenClaw ainda estiver iniciando, Tarefas informa: “Sua IA ainda não respondeu. Vamos tentar de novo em alguns minutos.” Você não precisa fazer nada: o teste será repetido automaticamente.

Se o provedor da sua IA recusar sua chave de API ou o faturamento antes da primeira verificação, por exemplo, porque a chave foi excluída, a primeira verificação ficará pausada. **Precisa de você** informa: “Sua chave de API parou de funcionar. Confira seus créditos, adicione uma nova chave ou use outra IA.”

Em uma Machine hospedada, **Escolha sua IA** abre a seção Sua IA, onde você cola uma nova chave, e **Use a IA incluída** muda para essa opção com um toque. Quando a nova chave responder a um teste curto, a primeira verificação começará automaticamente.

Para outros limites, uma Machine hospedada que oferece IA incluída pergunta quando o limite é atingido: “Seu limite do ChatGPT foi atingido. Quer continuar usando a IA incluída até ele ser redefinido?” **Use a IA incluída** permite retomar o trabalho na hora. A mesma mensagem aparece na etapa de IA da página de configuração.

Seu modelo continua sendo o principal: a IA incluída só o substitui enquanto o limite durar, e o painel informa: “Usando a IA incluída até o limite do ChatGPT ser redefinido às 18:30.” Depois que o limite for redefinido, seu modelo volta a assumir automaticamente. Quando o uso incluído do mês acabar, o limite volta a pausar o trabalho como antes.

Quando a IA incluída for seu modelo principal e o uso do mês acabar, o trabalho ficará pausado até o início do próximo mês. O topo do painel informa isso, por exemplo: “O limite de uso da IA incluída foi atingido. Será redefinido em 1º de jan.” Para continuar antes disso, troque para seu próprio modelo em **Configurações**, **Modelo**.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido, sem pausar o trabalho. O topo do painel informa: “Limite do ChatGPT atingido. Usando seu modelo alternativo.” Se o modelo alternativo parar de funcionar, o trabalho volta a ser pausado.

Se o serviço de IA de uma tarefa estiver sobrecarregado ou parar de responder por um breve período, a tarefa continua usando um modelo alternativo configurado por você que esteja funcionando, mesmo que já tenha começado a usar ferramentas. Se não houver um modelo alternativo funcionando, ela aguardará e tentará de novo por até seis horas. Novas tarefas continuarão começando com o modelo que você usa normalmente.

## Alterar o modelo principal

O modelo principal é usado no restante da The Machine. Em uma Machine hospedada, altere-o na página de configuração, em Sua IA, ou com **Alterar login** em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
