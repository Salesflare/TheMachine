---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, qual é o nível de raciocínio e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: 03987b180b9f0964
---
**Configurações**, **Modelo** mostra qual modelo de IA realiza seu **Trabalho em segundo plano** e como você fez login, por exemplo, pelo ChatGPT.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é o GPT-6.2 Sol: respostas mais rápidas que as do GPT-6.1 Sol pelo mesmo preço.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, o prazo acaba cerca de quatro semanas depois do login. Três dias antes, **Precisa de você** avisa, e você recebe um e-mail. Quando o prazo termina, você recebe uma notificação e também um e-mail, caso ele ainda não tenha sido enviado. Até você entrar de novo, o trabalho em segundo plano fica pausado. **Entrar de novo** resolve o problema em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar seus chats para treinamento por padrão: **Desativar o treinamento com seus dados** abre essa configuração no provedor, e **Feito** oculta a linha.

## Modelo e raciocínio para chats

Em **Chats**, escolha o modelo e o nível de raciocínio para seus chats de tarefas e para a Ajuda. Você só vê os modelos e níveis disponíveis no seu login.

Um raciocínio mais profundo ajuda a responder melhor a perguntas difíceis, mas demora mais e consome mais do seu plano. **Raciocínio ultra** usa assistentes para as perguntas mais difíceis e consome mais que os outros níveis. Uma Machine nova começa com **Raciocínio baixo**: bons resultados por uma fração do seu plano. A alteração vale a partir da próxima mensagem.

Para alterar o modelo ou o raciocínio em apenas um chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Selecione novamente a opção de Configurações para usar as escolhas de Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência usam modelos próprios.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será redefinido. Consultar essas informações não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele é pausado quando o limite de 5 horas chega a cerca de 65%. As verificações de novas mensagens continuam até o limite semanal chegar a cerca de 90%. Outros trabalhos consomem cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca é pausado.

O trabalho em segundo plano nunca é executado no GPT-6 Astra. Com um login do ChatGPT e uma versão do OpenClaw anterior a 2026.11.10, ele usa o GPT-6.1 Sol, mesmo quando o modelo principal é o GPT-6.2 Sol: nesse caso, a versão 6.2 não reutiliza as instruções em cache e consome mais do seu plano. A partir do OpenClaw 2026.11.10, o trabalho em segundo plano volta a usar o modelo principal. Seus chats continuam usando o modelo escolhido.

Antes de uma verificação, um modelo menor (GPT-6 Luna com o ChatGPT, Haiku com o Claude) separa newsletters, promoções e avisos de apps que claramente não exigem atenção. Assim, as verificações consomem menos do seu plano. Essas mensagens continuam aparecendo nas buscas. Mensagens escritas por pessoas, contas, alertas de segurança e códigos de login sempre passam pela verificação.

## Antes de atingir um limite

Se seu plano do ChatGPT ainda tiver redefinições disponíveis, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano desacelera: quando o limite de 5 horas chega a cerca de 65% ou o limite semanal chega a cerca de 90%. A mensagem informa quanto foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até que o limite seja redefinido. Se não houver redefinições disponíveis, nada de novo será exibido.

Em uma Machine hospedada, sua Machine vê e usa as redefinições depois que o Codex na sua Machine entra na mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

No topo do painel, você vê qual limite foi atingido e quando ele será redefinido. O trabalho aguarda e depois continua de onde parou. Nada é perdido. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login no Codex, **Ativar redefinições** abre a página de configuração. Nos outros casos, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido, e nada fica esperando. No topo do painel, aparece: “Limite do ChatGPT atingido, usando seu modelo alternativo.” Se o modelo alternativo parar de funcionar, as pausas voltam.

## Alterar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, altere-o na página de configuração, em Sua IA. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
