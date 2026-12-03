---
title: Modelo
area: settings
summary: Qual modelo de IA responde para você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 19e90604f49b0503
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem o trabalho e como você está conectado, por exemplo, ao ChatGPT. A linha de cada modelo informa para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um modelo faz tudo.

## IA incluída ou sua própria IA

Quando disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e alternar entre elas quando quiser. A opção Incluída não exige login e usa modelos menores, adequados para o dia a dia: os rascunhos usam GPT-6.1 Terra e todo o resto, GPT-6 Luna. A opção Sua própria IA usa os modelos mais potentes do seu plano. A barra mostra quanto do uso incluído deste mês já foi consumido e quando ele é renovado.

**Sua própria IA** usa seu login do ChatGPT, Claude ou outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA na sua conta, onde você faz login. Até conectar um modelo seu, a opção Incluída continua funcionando. Quando o uso incluído do mês acabar, **Conecte seu próprio modelo** também aparece ali. Ao voltar para a opção Incluída depois de atingir o limite do seu plano, o trabalho pode continuar na hora: os limites do seu plano não afetam a opção Incluída.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: ele responde mais rápido que o GPT-6.1 Sol pelo mesmo preço.

Quando a The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em execução. Se a linha indicar que a renovação não está funcionando ou continuar falhando, seu login ainda funciona e a equipe fica sabendo. Se o ChatGPT desconectar você, **Precisa de você** avisa.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele vence cerca de quatro semanas depois do login. Três dias antes, **Precisa de você** avisa, e você recebe um e-mail. Quando o login vencer, você recebe uma notificação e também esse e-mail, caso ainda não tenha sido enviado. Até você entrar de novo, o trabalho em segundo plano fica pausado. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinamento por padrão: **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Modelo e raciocínio para chats

Em **Chats**, escolha o modelo e o nível de raciocínio para os chats de tarefas e a Ajuda. Você só vê os modelos e níveis disponíveis para o seu login.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas é mais lento e consome mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais do seu plano. Uma nova Machine começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A mudança vale a partir da próxima mensagem.

Para mudar isso em apenas um chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Escolha de novo a opção das Configurações para seguir as Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência usam seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, a tela mostra quanto foi usado e quando cada limite é renovado. Só olhar não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando chega a cerca de 65% do limite de 5 horas. A verificação de novas mensagens continua até cerca de 90% do limite semanal; os outros trabalhos usam cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

O trabalho em segundo plano nunca usa GPT-6 Astra. Com um login do ChatGPT e uma versão do OpenClaw anterior à 2026.11.10, ele usa GPT-6.1 Sol, mesmo quando o modelo principal é GPT-6.2 Sol: nesse caso, o 6.2 não reutiliza as instruções em cache e, por isso, consome mais do seu plano. A partir do OpenClaw 2026.11.10, o trabalho em segundo plano volta a usar o modelo principal. Seus chats continuam usando o modelo escolhido.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com ChatGPT, Haiku com Claude) separa newsletters, promoções e avisos de apps que claramente não precisam de atenção. Assim, as verificações consomem menos do seu plano. Essas mensagens continuam aparecendo na busca. Mensagens de uma pessoa, uma fatura, um alerta de segurança ou um código de login sempre são verificadas.

## Antes de atingir um limite

Se ainda houver redefinições no seu plano do ChatGPT, a seção Tarefas mostra uma mensagem curta quando o trabalho em segundo plano fica mais lento: em cerca de 65% do limite de 5 horas ou 90% do limite semanal. A mensagem mostra quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser renovado. Se não houver redefinições, nada novo aparece.

Em uma Machine hospedada, sua Machine vê e usa as redefinições assim que o Codex na sua Machine entra na mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

No topo do painel, aparece qual limite foi atingido e quando ele será renovado. O trabalho fica pausado e depois continua de onde parou. Nada se perde. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login no Codex, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da primeira verificação, Tarefas avisa, e a primeira verificação começa automaticamente assim que o limite for renovado. Se a conta associada a uma chave de API ficar sem créditos, adicione créditos pelo seu provedor. A primeira verificação começa automaticamente em poucos minutos.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido, sem pausas. No topo do painel, aparece "Limite do ChatGPT atingido, usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, as pausas voltam.

## Alterar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, altere-o na página de configuração, em Sua IA, ou em **Alterar login**, em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
