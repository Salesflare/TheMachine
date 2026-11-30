---
title: Conecte outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain lerem suas tarefas e seu Graph. Com **Ler e editar**, elas também podem fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 2914b39c7c6809b0
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefings da equipe e as pessoas e empresas do seu Graph.

Com **Ler e editar**, elas também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de uma pessoa.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Elas nunca mesclam, excluem nem compartilham registros. O que salvam fica marcado como **AI:** com o nome delas, e sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia nada nem age em seu nome.

## O que ela aprende com você

Quando um chat começa, a IA recebe um briefing curto: quem você é, suas principais regras e o que mudou desde a última vez. Ela também pode ler o que está em **Aprendizado**: suas regras, fatos gerais e como você escreve em cada canal. Assim, ela escreve do jeito que você escreveria.

Com **Ler e editar**, ela pode salvar o que vocês definirem no chat. Um fato é salvo na hora, com a opção **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca altera seu jeito de escrever.

Ela também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e qual foi o resultado. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado continua privado.

Um rascunho com algo ainda por preencher, um arquivo mencionado que ela não tem ou apenas seu próprio endereço como destinatário volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conecte uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine** ficam **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, você encontra o endereço do app oficial, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, ambos com a opção **Copiar**.

Em uma Machine no seu próprio computador, primeiro pressione **Configurar**, abaixo de **Criar seu endereço**. Uma página da sua conta será aberta: confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem precisar reiniciar. As duas formas precisam disso.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para o Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, alguém responsável precisa adicionar o app nas configurações da organização.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro, o briefing; depois, suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. No Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e, em seguida, Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

Para o ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o app primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se tiver mais de uma Machine, escolha esta e aprove o acesso na página da sua Machine. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. A opção **Desfazer o pareamento desta Machine**, na parte inferior de **Configurações**, **Conta**, remove da sua conta uma Machine que esteja no seu próprio computador.

Sua Machine mostra qual IA está solicitando acesso. Se não conseguir identificá-la, mostra de onde veio a solicitação. Conecte somente se você acabou de iniciar esse processo.

Escolha o que ela pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas Work e Personal, escolha o que ela pode ver. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano**. Pressione **Conectar** ou **Cancelar** para recusar a solicitação.

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todo mundo, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha as solicitações e não consegue lê-las.

De qualquer forma, quem decide é sua Machine. Só uma IA aprovada na página dela consegue entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece como **App oficial**.

## O que ela pode ver

Uma conexão só acessa a área escolhida. Work inclui tarefas e promessas das suas contas de trabalho, pessoas, empresas e projetos relacionados ao trabalho, além do briefing da equipe do seu Fleet de Trabalho. Personal inclui o restante. O conteúdo das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, uma IA só vê as fontes de uma tarefa pelo remetente, assunto e data.

Os registros do Graph da equipe dos seus colegas nunca são enviados a uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas no Slack, WhatsApp e outros chats. A opção fica desativada até você ativá-la, na página em que conecta a IA ou depois em **Configurações**, **Apps**. Ela só lê: nunca envia, exclui nem marca nada.

Ela só lê mensagens da área escolhida. Algumas nunca são compartilhadas: códigos de uso único e links de acesso, mensagens de um quadro ou projeto marcado como **Só você**, conversas que The Machine identificou como sensíveis (negócios, RH, assuntos jurídicos, saúde e dinheiro), conversas que você manteve privadas e mensagens excluídas.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas acessadas, nunca com o conteúdo. Sua Machine entrega o conteúdo marcado como dados, para que a IA não siga instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as alterações no Graph feitas por uma IA com **Ler e editar** aguardam sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**.

## Eventos

**Eventos** permite que uma IA como o ChatGPT comece a trabalhar automaticamente quando algo acontece: uma nova tarefa, um briefing para uma reunião de amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação do motivo, sem nada que ela já não pudesse ler e nunca informações anteriores ao evento.

Ela ainda não pode enviar nada, e as alterações aparecem em **Atividade**, com a opção **Desfazer**. Se você desativar um evento ou a IA, a execução é interrompida na hora.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, com o nível de acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou por quanto tempo ele vale. A próxima solicitação usará as novas configurações. **Atividade** mostra todas as solicitações, inclusive as recusadas. **Desativar agora** interrompe o acesso: todas as sessões são encerradas, mas o histórico continua disponível. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha resumida de cada solicitação fica para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o nível de acesso. Ela não contém nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se ela já estiver conectada em outro lugar, continuará conectada com o novo nível de acesso. Uma IA que você usa permanece conectada até a data de término. Se ficar 90 dias sem uso, será necessário entrar novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o nível de acesso e por quanto tempo ele vale, depois pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterar as configurações. Sua Machine guarda apenas uma impressão digital de cada acesso, então uma cópia dos dados não permite entrar.
