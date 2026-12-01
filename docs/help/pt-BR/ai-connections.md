---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain ler suas tarefas e seu Graph. Com Ler e editar, elas também podem fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 535c8d1629b98d66
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefs da equipe e as pessoas e empresas do seu Graph.

Elas veem cada tarefa na mesma parte da lista **Tarefas** em que ela aparece, com o mesmo status: uma tarefa que parece concluída aparece entre as concluídas, não entre as abertas.

Com **Ler e editar**, elas também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de alguém.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Elas nunca mesclam, excluem ou compartilham registros. O que salvam é marcado como **IA:** com o nome delas, e sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia nada nem age em seu nome.

## O que ela aprende com você

Quando um chat começa, a IA recebe um resumo breve: quem você é, suas principais regras e o que mudou desde a última vez. Ela também pode ler o que está em **Aprendizado**: suas regras, informações gerais e seu jeito de escrever em cada canal. Assim, ela escreve como você.

Com **Ler e editar**, ela pode salvar o que você definir no chat. Um fato é salvo na hora, e você pode usar **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

Ela também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado continua fora do alcance.

Um rascunho com algo que ainda precisa ser preenchido, um arquivo mencionado que ela não tem ou apenas seu próprio endereço volta para a IA corrigir antes. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conectar uma IA

Abra **Configurações** e **Apps**. Abaixo de **Os apps da The Machine**, você encontra **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, estão o endereço do app oficial, que é o mesmo para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`. Cada um tem a opção **Copiar**.

Em uma Machine instalada no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta: confira se o código é o mesmo, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem reiniciar. As duas formas precisam disso.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, alguém responsável precisa adicioná-la nas configurações da organização.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro, o resumo; depois, suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. No Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

Para ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o acesso primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine instalada no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

No app oficial, a IA pede para você entrar com sua conta da The Machine. Se você tiver mais de uma Machine, escolha esta e depois aprove o acesso na página da sua Machine. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. A opção **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove do seu perfil uma Machine instalada no seu próprio computador.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra de onde veio a solicitação. Só conecte se você acabou de iniciar esse processo.

Escolha o que ela pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano**. Pressione **Conectar** ou **Cancelar** para voltar sem conectar.

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todos, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha as solicitações e não consegue lê-las.

De qualquer forma, é sua Machine que decide. Só uma IA aprovada na página dela consegue entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece como **App oficial**.

## O que ela pode ver

Uma conexão só vê a área correspondente. Trabalho inclui as tarefas e promessas das suas contas de trabalho, pessoas, empresas e projetos de trabalho, além do resumo da equipe da sua Fleet de Trabalho. Pessoal inclui o restante. O conteúdo das mensagens permanece na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê apenas o remetente, o assunto e a data das mensagens que deram origem a uma tarefa.

Registros do Team Graph dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, mensagens do Slack, WhatsApp e outros chats. A opção fica desativada até você ativá-la, na página de conexão ou depois em **Configurações**, **Apps**. Ela só lê: nunca envia, exclui nem marca nada.

Ela lê apenas as mensagens da área correspondente. Algumas nunca são enviadas: códigos de uso único e links de acesso, mensagens de um quadro ou projeto **Só você**, conversas que a The Machine identificou como confidenciais (negociações, RH, questões jurídicas, saúde e dinheiro), conversas que você manteve privadas e mensagens excluídas.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas, nunca o conteúdo. Sua Machine entrega o conteúdo marcado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as alterações no Graph feitas por uma IA com **Ler e editar** ficam aguardando sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**.

## Eventos

**Eventos** permite que uma IA, como o ChatGPT, comece a agir sozinha quando algo acontece: uma nova tarefa, um briefing para uma reunião de amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação do motivo, nada que ela já não pudesse ler e nunca informações anteriores ao evento.

Ela ainda não pode enviar nada, e as alterações aparecem em **Atividade**, com a opção **Desfazer**. Ao desativar um evento ou a IA, a execução para na hora.

## Em Configurações

Abra **Configurações** e **Apps** para ver cada IA conectada, com o acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou o prazo. A próxima solicitação usará as novas configurações. **Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico permanece. **Remover** exclui a conexão e o histórico.

**Atividade** guarda os detalhes de cada solicitação por 90 dias. Uma linha resumida de cada solicitação é mantida para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso concedido. Ela não contém nada que a IA leu ou escreveu.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se essa IA já estava conectada em algum lugar, continua conectada com o novo acesso. Uma IA que você usa permanece conectada até a data de término. Se ficar 90 dias sem uso, será necessário entrar novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e o prazo e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você mudar essa configuração. Sua Machine guarda apenas uma impressão digital de cada acesso, então uma cópia dos dados não permite entrar.
