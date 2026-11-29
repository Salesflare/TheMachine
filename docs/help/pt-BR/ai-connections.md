---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain lerem suas tarefas e seu Graph. Com **Ler e editar**, elas também podem fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: b4c59a0202e04857
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe e as pessoas e empresas no seu Graph.

Com **Ler e editar**, elas também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de alguém.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Elas nunca mesclam, excluem nem compartilham registros. O que salvam vem marcado como **AI:**, seguido do nome delas, e sua Machine trata isso como uma afirmação delas, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e tocar em Enviar. Uma IA conectada nunca envia nada nem age em seu nome.

## O que ela aprende com você

Quando um chat começa, a IA recebe um resumo curto: quem você é, suas principais regras e o que mudou desde a última vez que ela esteve aqui. Ela também pode ler o que há em **Aprendizado**: suas regras, fatos gerais e como você escreve em cada canal. Assim, ela escreve do jeito que você escreveria.

Com **Ler e editar**, ela pode salvar o que vocês definirem no chat. Um fato é salvo na hora, com a opção **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, por isso fica em **Aprendizado** até você tocar em **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

Um rascunho com algo que falta preencher, um arquivo mencionado que a IA não tem ou apenas seu próprio endereço volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine** ficam **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, você encontra o endereço único do app oficial para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, toque primeiro em **Configurar**, abaixo de **Criar seu endereço**. Uma página da sua conta será aberta. Confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine faz o pareamento sozinha, sem reiniciar. As duas formas precisam disso.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para Claude, toque em **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e toque em Conectar. Nos planos Team e Enterprise, alguém com perfil de proprietário adiciona o app nas configurações da organização.

A habilidade da The Machine diz ao Claude quando usar sua Machine: primeiro, o resumo; depois, suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Toque em **Baixar** ao lado de **habilidade do Claude**. Depois, no Claude, abra Customize, Skills e envie o arquivo.

Para usar um endereço no Claude, em vez disso, abra Customize, Connectors, toque em + Add e depois em Add custom connector. Dê o nome The Machine, cole o endereço, toque em Continue e depois em Add.

Para ChatGPT, toque em **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e toque em Install plugin. Nos planos Business e Enterprise, talvez seja necessário que alguém com perfil de administrador permita o uso primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, toque em + e depois em Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e toque em Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

No app oficial, a IA pede que você entre com sua conta da The Machine. Se tiver mais de uma Machine, escolha esta e aprove o acesso na página da sua Machine. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove do seu conta uma Machine no seu próprio computador.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra de onde veio a solicitação. Conecte somente se você acabou de iniciar o processo.

Escolha o que ela pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano**. Toque em **Conectar** ou em **Cancelar** para recusar sem fazer nada.

## App oficial ou endereço privado

O app oficial é o jeito mais fácil: um endereço para todo mundo, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha o conteúdo e não consegue lê-lo.

De qualquer forma, quem decide é sua Machine. Só uma IA que você aprovou na página dela consegue entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece como **App oficial**.

## O que ela pode ver

Uma conexão só acessa a área escolhida. Trabalho inclui tarefas e promessas das suas contas de trabalho, pessoas do trabalho, empresas, projetos e o resumo da equipe do seu Fleet de Trabalho. Pessoal inclui todo o resto. O conteúdo das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA só vê o remetente, o assunto e a data das mensagens relacionadas a uma tarefa.

Os registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, mensagens do Slack, WhatsApp e outros chats. A opção fica desativada até você ativá-la na página de conexão ou depois em **Configurações**, **Apps**. A IA só pode ler: nunca envia nem exclui mensagens, nem as marca como lidas.

Ela só lê mensagens da área escolhida. Algumas nunca são compartilhadas: códigos de uso único e links de acesso, mensagens de um quadro ou projeto **Só você**, conversas que a The Machine identificou como sensíveis (negócios, RH, assuntos jurídicos, saúde, dinheiro), conversas que você manteve privadas e mensagens excluídas.

Cada leitura aparece em **Atividade**, com o número de mensagens e as conversas acessadas, nunca o conteúdo. Sua Machine entrega o conteúdo marcado como dado, por isso a IA não deve seguir instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as alterações no Graph feitas por uma IA com **Ler e editar** aguardam sua aprovação. Toque em **Aplicar** ou **Descartar** na alteração em **Atividade**.

## Eventos

**Eventos** permitem que uma IA, como o ChatGPT, inicie uma ação automaticamente quando algo acontece: uma nova tarefa, um resumo de reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título do evento e uma breve explicação do motivo, nada que ela já não pudesse ler e nunca informações anteriores à ativação.

Ela ainda não pode enviar nada, e as alterações aparecem em **Atividade**, com a opção **Desfazer**. Desativar um evento ou a IA interrompe a ação imediatamente.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, com o nível de acesso, a área, a data de término e quando foi usada pela última vez. Você pode ativar ou desativar **Mensagens** ali mesmo. Toque em **Mudar** para alterar o acesso, a área ou por quanto tempo ele vale. A próxima solicitação usará as novas configurações. **Atividade** mostra todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico permanece. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha simples de cada solicitação permanece para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso concedido. Ela não guarda nada que a IA tenha lido ou escrito.

Quando você entrar de novo na mesma IA, a nova aprovação substitui a anterior. Se essa IA já estiver conectada em outro lugar, ela continuará conectada com o novo nível de acesso. Uma IA que você usa permanece conectada até a data de término. Se ficar 90 dias sem uso, ela pedirá que você entre novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome à chave, escolha o nível de acesso e a duração, e toque em **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterá-la. Sua Machine guarda apenas uma impressão digital de cada acesso, então uma cópia dos dados não dá acesso a nada.
