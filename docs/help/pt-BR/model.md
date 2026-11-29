---
title: Modelo
area: settings
summary: Qual modelo de IA responde para você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: 1ea849d773157d19
---
**Configurações**, **Modelo** mostra qual modelo de IA faz seu **Trabalho em segundo plano** e como você fez login, por exemplo, no ChatGPT.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: respostas mais rápidas que as do GPT-6.1 Sol pelo mesmo preço.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele expira cerca de quatro semanas depois que você faz login. Três dias antes, **Precisa de você** avisa, e você recebe um e-mail. Quando o login expira, você recebe uma notificação e também aquele e-mail, caso ainda não tenha sido enviado. Até você entrar de novo, as verificações de novas mensagens ficam pausadas. **Entrar de novo** resolve isso em uma etapa, e as verificações recomeçam na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinamento por padrão: **Desativar o treinamento com seus dados** abre essa configuração no provedor, e **Feito** oculta a linha.

## Modelo e raciocínio para chats

Em **Chats**, escolha o modelo e o nível de raciocínio para seus chats de tarefas e para a Ajuda. Você só vê os modelos e níveis disponíveis no seu login.

Mais raciocínio ajuda a responder melhor a perguntas difíceis, mas deixa as respostas mais lentas e usa mais do seu plano. **Raciocínio ultra** usa assistentes para as perguntas mais difíceis e consome mais do seu plano. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A mudança vale a partir da próxima mensagem.

Para mudar isso em apenas um chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Escolha novamente a opção de Configurações para seguir as Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência usam cada um seu próprio modelo.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, você verá quanto já foi usado e quando cada limite será redefinido. Só consultar não usa seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando você usa cerca de 65% do limite de 5 horas. As verificações de novas mensagens continuam até você usar cerca de 90% do limite semanal. Outros trabalhos usam cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

O trabalho em segundo plano nunca é executado no GPT-6 Astra. Com um login do ChatGPT e uma versão do OpenClaw anterior à 2026.11.10, ele usa o GPT-6.1 Sol, mesmo quando seu modelo principal é o GPT-6.2 Sol: nesse caso, o 6.2 não reutiliza as instruções em cache, então usa mais do seu plano. A partir do OpenClaw 2026.11.10, o trabalho em segundo plano volta a usar seu modelo principal. Seus chats continuam usando o modelo que você escolheu.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com o ChatGPT, Haiku com o Claude) separa newsletters, promoções e avisos de aplicativos que claramente não exigem nenhuma ação, para que as verificações usem menos do seu plano. Eles continuam disponíveis na busca. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificados.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano do ChatGPT, a seção Tarefas mostra uma linha curta quando o trabalho em segundo plano diminui: ao atingir cerca de 65% do limite de 5 horas ou 90% do limite semanal. Ela informa quanto foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirma. × oculta a linha até o limite ser redefinido. Se não houver redefinições disponíveis, nada novo aparece.

Em uma Machine hospedada, sua Machine vê e usa as redefinições quando o Codex na sua Machine está conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

Na parte superior do painel, aparece qual limite foi atingido e quando ele será redefinido. O trabalho fica pausado e depois continua de onde parou. Nada é perdido. Se seu plano do ChatGPT tiver redefinições disponíveis, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login no Codex, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido, e nada fica pausado. Na parte superior do painel, aparece "Limite do ChatGPT atingido, usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, as pausas voltam.

## Mudar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, mude-o na página de configuração, em Sua IA. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
