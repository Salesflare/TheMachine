---
title: Modelo
area: settings
summary: Qual modelo de IA responde por você, quanto ele raciocina e quanto dos limites do seu plano já foi usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5c2289071402c44b
---
Em **Configurações**, **Modelo** mostra quais modelos de IA fazem seu trabalho e como você entrou na conta, por exemplo, com ChatGPT. Cada linha de modelo diz para que ele é usado: **Leitura e tarefas**, **Rascunhos** ou **Leitura, tarefas e rascunhos**, quando um modelo faz tudo.

## IA incluída ou sua própria IA

Quando essa opção estiver disponível na sua conta hospedada, **IA** permite escolher **Incluída** ou **Sua própria IA** e trocar de opção quando quiser. A opção incluída não exige login e usa modelos menores, bons para o uso diário: os rascunhos usam GPT-6.1 Terra e todo o resto, GPT-6 Luna. Sua própria IA usa os modelos mais avançados do seu plano. A barra mostra quanto do uso incluído deste mês já foi usado e quando ele será redefinido.

**Sua própria IA** usa sua conta do ChatGPT, Claude ou outro serviço de IA. **Conecte seu próprio modelo** abre a seção Sua IA da sua conta, onde você entra. Enquanto nenhum modelo seu estiver conectado, a opção incluída continua funcionando. Quando todo o uso incluído do mês acabar, **Conecte seu próprio modelo** também aparece ali.

Em uma Machine hospedada com login do ChatGPT, o modelo principal é GPT-6.2 Sol: ele responde mais rápido que GPT-6.1 Sol pelo mesmo preço.

Quando a The Machine renova seu login do ChatGPT automaticamente, a linha mostra **Sessão mantida pela The Machine**. A renovação acontece com antecedência, em um momento tranquilo, nunca enquanto algo está em execução. Se a linha disser que a renovação não está funcionando ou falhar repetidamente, seu login continua funcionando e a equipe fica sabendo. Se o ChatGPT encerrar sua sessão, **Precisa de você** avisa.

Em uma Machine hospedada, o login do Claude dura cerca de um ano. Com `claude auth login`, ele termina cerca de quatro semanas depois que você entrou. Três dias antes, **Precisa de você** avisa e você recebe um e-mail. Quando o login terminar, você recebe uma notificação e, se ainda não tiver recebido, aquele e-mail. Até entrar de novo, o trabalho em segundo plano fica aguardando. **Entrar de novo** resolve isso em uma etapa, e o trabalho recomeça na hora.

Um plano pessoal do ChatGPT ou Claude pode usar suas conversas para treinamento por padrão. **Desativar o treinamento com seus dados** abre essa configuração no serviço, e **Feito** oculta a linha.

## Modelo e raciocínio nos chats

Em **Chats**, escolha o modelo e o nível de raciocínio para seus chats de tarefas e para a Ajuda. Você só vê os modelos e níveis disponíveis no seu login.

Mais raciocínio ajuda a responder melhor perguntas difíceis, mas é mais lento e usa mais do seu plano. **Raciocínio ultra** usa modelos auxiliares para as perguntas mais difíceis e consome mais. Uma Machine nova começa com **Raciocínio baixo**: bons resultados usando bem menos do seu plano. A alteração vale a partir da próxima mensagem.

Para mudar a configuração em apenas um chat, toque no modelo ou no nível de raciocínio abaixo da caixa de mensagem. Selecione de novo a opção de Configurações para seguir as Configurações.

As verificações, seu perfil e os rascunhos preparados com antecedência usam cada um seu próprio modelo.

## Limites

Se seu plano tiver limites de uso, como os limites de 5 horas e semanais de um plano do ChatGPT ou Claude, a tela mostra quanto já foi usado e quando cada limite será redefinido. Só consultar não consome seu plano.

## Espaço para seus próprios chats

O trabalho em segundo plano deixa espaço para seus próprios chats. Ele pausa quando o limite de 5 horas chega a cerca de 65%. A verificação de novas mensagens continua até o limite semanal chegar a cerca de 90%; as outras tarefas usam cerca de um sétimo do limite semanal por dia. Um login sem limites, como uma chave de API, nunca pausa.

O trabalho em segundo plano nunca usa GPT-6 Astra. Com um login do ChatGPT e uma versão do OpenClaw anterior a 2026.11.10, ele usa GPT-6.1 Sol, mesmo que seu modelo principal seja GPT-6.2 Sol: nesse caso, o 6.2 não reutiliza as instruções em cache e consome mais do seu plano. A partir do OpenClaw 2026.11.10, o trabalho em segundo plano volta a usar seu modelo principal. Seus chats continuam usando o modelo que você escolheu.

Antes de uma verificação, um modelo pequeno (GPT-6 Luna com ChatGPT, Haiku com Claude) separa newsletters, promoções e avisos de apps que claramente não precisam de atenção, para que as verificações usem menos do seu plano. Essas mensagens continuam aparecendo nas buscas. Mensagens de pessoas, contas, alertas de segurança e códigos de login sempre são verificadas.

## Antes de atingir um limite

Se ainda houver redefinições no seu plano do ChatGPT, Tarefas mostra uma mensagem curta quando o trabalho em segundo plano começa a ficar mais lento: quando o limite de 5 horas chega a cerca de 65% ou o limite semanal, a cerca de 90%. A mensagem diz quanto já foi usado e quantas redefinições restam. **Usar uma redefinição** reinicia os limites depois que você confirma. × oculta a mensagem até o limite ser redefinido. Se não houver redefinições, nada novo aparece.

Em uma Machine hospedada, sua Machine vê e usa as redefinições quando o Codex na sua Machine está conectado à mesma conta do ChatGPT. Até lá, Tarefas e Configurações mostram **Ativar redefinições**. Essa opção abre a etapa do Codex na página de configuração, onde você entra com um código, como no login do ChatGPT.

## Quando um limite é atingido

No topo do painel, você vê qual limite foi atingido e quando ele será redefinido. O trabalho aguarda e depois continua de onde parou. Nada se perde. Se seu plano do ChatGPT tiver redefinições, **Usar uma redefinição** reinicia os limites. Em uma Machine hospedada sem login do Codex, **Ativar redefinições** abre a página de configuração. Caso contrário, **Ver redefinições no ChatGPT** abre a página do ChatGPT.

Se o limite for atingido antes de você olhar pela primeira vez, Tarefas avisa, e a primeira verificação começa sozinha quando o limite for redefinido. Se a conta de uma chave de API ficar sem créditos, adicione créditos pelo seu provedor. A primeira verificação começa sozinha em poucos minutos.

## Com um modelo alternativo

Se sua Machine tiver um modelo alternativo em outro plano ou serviço, ele assume quando um limite é atingido, e nada fica aguardando. No topo do painel, aparece "Limite do ChatGPT atingido, usando seu modelo alternativo". Se o modelo alternativo parar de funcionar, as pausas voltam.

## Alterar o modelo principal

O modelo principal é usado no restante da The Machine. Em uma Machine hospedada, altere-o na página de configuração, em Sua IA, ou com **Alterar login**, em **IA**. No seu próprio computador, consulte [ChatGPT](chatgpt.md), [Mistral](mistral.md) e o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
