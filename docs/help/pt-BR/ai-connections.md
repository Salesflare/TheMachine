---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain ler suas tarefas e seu Graph. Com Ler e editar, também podem adicionar tarefas, marcá-las como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 8e6102f03d24eac0
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe e as pessoas e empresas do seu Graph.

Elas veem cada tarefa onde ela aparece na sua lista de **Tarefas**, com o mesmo status: uma tarefa que parece feita fica junto das concluídas, não das abertas.

Com **Ler e editar**, também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar uma informação, corrigir detalhes, campos e etiquetas ou adicionar uma linha ao resumo de alguém.

Elas também podem marcar uma tarefa aberta como feita quando você pedir, por exemplo: "marque a tarefa do contrato como feita". Funciona como **Marcar como feita** no app: uma página de tarefa compartilhada e o Fleet também a veem como feita, assim como quando você mesmo a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. Elas não podem marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado. Também podem fazer isso no máximo 20 vezes por dia.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita a reabre, assim como **Desfazer** no app. Como acontece no app, isso não desfaz o que uma página de tarefa compartilhada ou o Fleet já viu. Elas nunca mesclam, excluem nem compartilham registros. O que salvam fica marcado como **IA:** com o nome delas, e sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e tocar em Enviar. Uma IA conectada nunca envia uma mensagem nem faz o trabalho de uma tarefa por você.

## O que ela aprende com você

Quando um chat começa, a IA recebe um resumo breve: quem você é, suas principais regras e o que mudou desde a última vez que ela acessou sua Machine. Ela também pode ler o que há em **Aprendizado**: suas regras, informações gerais e seu jeito de escrever em cada canal. Assim, ela escreve como você.

Com **Ler e editar**, ela pode salvar o que você decidir no chat. Uma informação é salva na hora, com **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você tocar em **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

Ela também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve em privado continua fora do alcance.

Um rascunho com algo para preencher, um arquivo mencionado que não está disponível ou apenas seu próprio endereço como destinatário volta para a IA corrigir antes. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você receberá apenas um.

## Conectar uma IA

Abra **Configurações** e **Apps**. Em **Os apps da The Machine**, você encontra **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, aparecem o endereço único do app oficial para cada Machine, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, toque primeiro em **Configurar**, em **Criar seu endereço**. Uma página da sua conta será aberta: confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem precisar reiniciar. As duas formas precisam disso.

Sua Machine configura o próprio endereço seguro. Isso leva alguns minutos.

Para usar o Claude, toque em **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e toque em Connect. Nos planos Team e Enterprise, um proprietário precisa adicionar o app em Organization settings.

A habilidade do Claude da The Machine informa ao Claude quando usar sua Machine: primeiro, o resumo; depois, suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Toque em **Baixar**, ao lado de **habilidade do Claude**. Depois, no Claude, abra Customize, Skills e envie o arquivo.

Para usar um endereço no Claude, em vez disso, abra Customize, Connectors, toque em + Add e depois em Add custom connector. Dê o nome The Machine, cole o endereço, toque em Continue e depois em Add.

Para usar o ChatGPT, toque em **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e toque em Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o app primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, toque em + e depois em Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e toque em Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre na sua conta da The Machine. Se tiver mais de uma Machine, escolha esta e aprove o acesso na página da sua Machine. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, em **Conta**, remove uma Machine do seu próprio computador da sua conta.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra de onde veio a solicitação. Conecte apenas se você acabou de iniciar esse processo.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano**. Toque em **Conectar** ou em **Cancelar** para encerrar sem conectar.

## App oficial ou endereço privado

O app oficial é a opção mais fácil: um único endereço para todos, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o que elas contêm.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha as informações e não consegue lê-las.

De qualquer forma, quem decide é sua Machine. Só uma IA que você aprovou na página dela consegue acessar sua Machine, e apenas com o acesso escolhido. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece com o rótulo **App oficial**.

## O que ela vê

Cada conexão acessa apenas a própria área. Trabalho inclui as tarefas e promessas das suas contas de trabalho, pessoas, empresas, projetos e o resumo da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, uma IA vê apenas o remetente, o assunto e a data das mensagens que serviram de origem para uma tarefa.

Os registros do Graph da equipe dos colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, mensagens do Slack, WhatsApp e outros chats. A opção fica desativada até você ativá-la, na página de conexão ou depois em **Configurações**, **Apps**. A IA só pode ler: nunca envia, exclui nem marca nada.

Ela só lê mensagens da própria área. Algumas nunca são enviadas para fora: códigos de uso único e links de login, mensagens de um quadro ou projeto **Só você**, conversas que a The Machine considerou sensíveis (negócios, RH, questões jurídicas, saúde, dinheiro), conversas que você manteve em privado e mensagens excluídas.

Cada leitura aparece em **Atividade**, com o número de mensagens e as conversas acessadas, nunca o texto. Sua Machine entrega o texto marcado como dados, então a IA não deve seguir instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as alterações no Graph feitas por uma IA com **Ler e editar** aguardam sua aprovação. Toque em **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita não precisa de aprovação: isso não altera nada no seu Graph, e **Desfazer** reabre a tarefa.

## Eventos

**Eventos** permite que uma IA como o ChatGPT inicie uma ação automaticamente quando algo acontecer: uma nova tarefa, o resumo de uma reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação do motivo, nada que ela já não pudesse ler e nunca informações anteriores ao evento.

Ela continua sem poder enviar nada, e as alterações aparecem em **Atividade** com a opção **Desfazer**. Desativar um evento ou a IA interrompe a ação na hora.

## Em Configurações

Abra **Configurações** e **Apps** para ver cada IA conectada, uma vez, com o acesso, a área, a data de término e a última utilização. **Mensagens** pode ser ativado ou desativado nessa mesma página. Toque em **Mudar** para alterar o acesso, a área ou a duração. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todos os logins. Quando você ativá-lo novamente, a IA precisará entrar de novo. Uma chave volta a funcionar quando o acesso é reativado.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa o acesso: todos os logins são encerrados, mas o histórico permanece. **Remover** exclui a IA e o histórico dela.

**Atividade** guarda os detalhes de cada solicitação por 90 dias. Uma linha simples por solicitação permanece para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o nível de acesso. Ela não guarda nada que a IA leu ou escreveu.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se essa IA já estava conectada, ela continua conectada com o novo acesso, a menos que o acesso anterior estivesse desativado, expirado ou fosse mais limitado. Nesse caso, o login é encerrado. Uma IA que você usa continua conectada até a data de término. Se não for usada por 90 dias, será necessário entrar novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e a duração e toque em **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterar as configurações. Sua Machine guarda apenas uma impressão digital de cada login, então uma cópia dos dados não permite acessar nada.
