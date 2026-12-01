---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: b1f7b648785beeff
---
Em **Configurações**, **Modelo** mostra qual modelo de IA realiza seu **Trabalho em segundo plano** e como você está conectado, por exemplo, com o ChatGPT.

Em uma Machine hospedada com uma conta do ChatGPT conectada, o modelo principal é GPT-6.2 Sol: respostas mais rápidas que as do GPT-6.1 Sol pelo mesmo preço.

Quando a The Machine renova sua conexão com o ChatGPT automaticamente, aparece **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em execução. Se aparecer que a renovação não está em execução ou continua falhando, sua conexão ainda funciona e a equipe fica sabendo. Se o ChatGPT desconectar você, **Precisa de você** avisa.

Em uma Machine hospedada, uma conexão com o Claude dura cerca de um ano. Com `claude auth login`, ela termina cerca de quatro semanas depois que você se conectou. Três dias antes, **Precisa de você** avisa e você recebe um e-mail. Quando a conexão terminar, você recebe uma notificação e, se ainda não tiver recebido, aquele e-mail. Até você se conectar de novo, o trabalho em segundo plano fica pausado. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou do Claude pode usar seus chats para treinamento por padrão: **Desativar o treinamento com seus dados** abre essa configuração no provedor, e **Feito** oculta a linha.

## Modelo e raciocínio para chats

Em **Chats**, escolha o modelo e o nível de raciocínio para seus chats de tarefas e para a Ajuda. Você só vê os modelos e níveis disponíveis na sua conta.

Mais raciocínio ajuda a responder melhor perguntas difíceis, mas é mais lento e usa mais do seu plano. **Raciocínio ultra** usa assistentes para as perguntas mais difíceis e consome mais. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A mudança vale a partir da próxima mensagem.

Para mudar o modelo ou o nível de raciocínio de apenas um chat, toque nessa opção abaixo da caixa de mensagem. Escolha novamente a opção de Configurações para seguir as configurações gerais.

As verificações, seu perfil e os rascunhos preparados com antecedência têm seus próprios modelos.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou do Claude, você verá quanto já foi usado e quando cada limite será redefinido. Consultar essas informações não usa seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando o limite de 5 horas chega a cerca de 65%. As verificações de novas mensagens continuam até o limite semanal chegar a cerca de 90%. Outros trabalhos usam cerca de um sétimo do limite semanal por dia. Uma conexão sem limites, como uma chave de API, nunca pausa.

O trabalho em segundo plano nunca usa GPT-6 Astra. Com uma conta do ChatGPT conectada e uma versão do OpenClaw anterior à 2026.11.10, ele usa GPT-6.1 Sol, mesmo que seu modelo principal seja GPT-6.2 Sol. Nesse caso, o GPT-6.2 não reutiliza as instruções armazenadas em cache, então usa mais do seu plano. A partir do OpenClaw 2026.11.10, o trabalho em segundo plano volta a usar seu modelo principal. Seus chats continuam usando o modelo que você escolheu.

Antes de uma verificação, um modelo menor (GPT-6 Luna com o ChatGPT, Haiku com o Claude) separa newsletters, promoções e avisos de apps que claramente não precisam de atenção, para que as verificações usem menos do seu plano. Eles continuam aparecendo nas buscas. Mensagens de uma pessoa, contas, alertas de segurança e códigos de acesso sempre são verificados.

## Antes de atingir um limite

Se ainda houver redefinições disponíveis no seu plano do ChatGPT, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano fica mais lento: quando o limite de 5 horas chega a cerca de 65% ou o limite semanal chega a cerca de 90%. A mensagem informa quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirmar. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições disponíveis, nada será exibido.

Em uma Machine hospedada, sua Machine reconhece e usa as redefinições assim que o Codex na sua Machine estiver conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você se conecta com um código, como na sua conta do ChatGPT.

## Quando um limite é atingido

No topo do painel, aparece qual limite foi atingido e quando será redefinido. O trabalho fica pausado e depois continua de onde parou. Nada se perde. Se seu plano do ChatGPT tiver redefinições disponíveis, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem o Codex conectado, **Ativar redefinições** abre sua página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes da sua primeira consulta, Tarefas avisa, e a primeira consulta começa automaticamente assim que o limite for redefinido. Se a conta associada a uma chave de API ficar sem créditos, adicione créditos pelo provedor. A primeira consulta começa automaticamente em poucos minutos.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou provedor, ele assume quando um limite é atingido, sem pausar o trabalho. No topo do painel, aparece "Limite do ChatGPT atingido, usando seu modelo alternativo." Se o modelo alternativo parar de funcionar, o trabalho volta a pausar.

## Mudar o modelo principal

O modelo principal é usado pelo restante da The Machine. Em uma Machine hospedada, mude-o na página de configuração, em Your AI. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
