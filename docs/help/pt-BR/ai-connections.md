---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain ler suas tarefas e seu Graph. Com Ler e editar, elas também podem adicionar tarefas, marcá-las como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 4b66213f942bb116
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe e as pessoas e empresas do seu Graph.

Elas veem cada tarefa no mesmo lugar em que ela aparece na sua lista de **Tarefas**, com o mesmo status: uma tarefa que parece feita fica junto das feitas, não das abertas.

Com **Ler e editar**, elas também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de alguém.

Elas também podem marcar uma tarefa aberta como feita quando você pedir, por exemplo: "marque a tarefa do contrato como feita". Funciona como **Marcar como feita** no app: uma página de tarefa compartilhada e sua Fleet também passam a mostrar a tarefa como feita, assim como acontece quando você mesmo a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. Elas não podem marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio programado, e podem marcar no máximo 20 por dia.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Ao desfazer uma tarefa marcada como feita, ela volta a ficar aberta, como acontece ao usar **Desfazer** no app. Assim como no app, isso não desfaz o que uma página de tarefa compartilhada ou sua Fleet já viu. Elas nunca mesclam, excluem ou compartilham registros. O que elas salvam fica marcado como **IA:**, com o nome delas, e sua Machine trata isso como uma informação fornecida por elas, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e tocar em Enviar. Uma IA conectada nunca envia mensagens nem faz o trabalho de uma tarefa por você.

## O que ela aprende com você

Quando um chat começa, a IA recebe um breve resumo: quem você é, suas principais regras, as promessas que estão para vencer e o que mudou desde a última vez que ela acessou sua Machine. Depois de entender o que você pediu, ela pode receber um resumo só sobre esse assunto. Ela também pode ler o que há em **Aprendizado**: suas regras, informações gerais e seu jeito de escrever em cada canal. Assim, ela escreve como você.

Com **Ler e editar**, ela pode salvar o que você decidir no chat. Um fato é salvo na hora, com a opção **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você tocar em **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

Ela também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve em privado continua privado.

Um rascunho que ainda precisa ser preenchido, um arquivo mencionado que a IA não tem ou um rascunho que só contém seu próprio endereço volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conectar uma IA

Abra **Configurações** e **Apps**. Em **Os apps da The Machine**, você encontra **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, ficam o endereço do app oficial, `https://mcp.themachine.computer/mcp`, que é o mesmo para todas as Machines, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, toque primeiro em **Configurar**, em **Criar seu endereço**. Uma página da sua conta será aberta: confira se o código exibido é o mesmo, confirme e escolha um nome. Sua Machine faz o pareamento sozinha, sem reiniciar. Você precisa fazer isso dos dois jeitos.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

No Claude, toque em **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e toque em Connect. Nos planos Team e Enterprise, uma pessoa proprietária precisa adicioná-lo nas configurações da organização.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro, o resumo; depois, suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Toque em **Baixar** ao lado de **habilidade do Claude**. No Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, toque em + Add e depois em Add custom connector. Dê o nome The Machine, cole o endereço, toque em Continue e depois em Add.

No ChatGPT, toque em **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e toque em Install plugin. Nos planos Business e Enterprise, talvez uma pessoa administradora precise permitir o acesso primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, toque em + e depois em Add custom MCP server. Dê o nome The Machine, cole o endereço e selecione OAuth. Confirme o aviso e toque em Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se você tiver mais de uma Machine, escolha esta e aprove o acesso na página da sua Machine. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. A opção **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove da sua conta uma Machine que esteja no seu próprio computador.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra a origem da solicitação. Conecte-se somente se você acabou de iniciar esse processo.

Escolha o que ela pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano**. Toque em **Conectar** ou em **Cancelar** para voltar sem conectar.

## App oficial ou endereço privado

O app oficial é a opção mais fácil: um único endereço para todo mundo, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo fica criptografado até chegar à sua Machine. A nuvem apenas encaminha as solicitações e não consegue ler o conteúdo.

De qualquer forma, quem decide é sua Machine. Só uma IA que você aprovou na página dela pode entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece com o rótulo **App oficial**.

## O que ela pode ver

Uma conexão só acessa a área dela. Trabalho inclui as tarefas e promessas das suas contas de trabalho, pessoas, empresas, projetos e o resumo da equipe da sua Fleet de Trabalho. Pessoal inclui o restante. O conteúdo das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA só vê o remetente, o assunto e a data das mensagens que deram origem a uma tarefa.

Os registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, mensagens do Slack, WhatsApp e outros chats. A opção fica desativada até você ativá-la, na página de conexão ou depois em **Configurações**, **Apps**. A IA só pode ler: nunca envia, exclui ou marca nada.

Ela só lê mensagens da área dela. Algumas mensagens nunca são compartilhadas: códigos de uso único e links de acesso; mensagens de um quadro ou projeto **Só você**; conversas que a The Machine identificou como confidenciais, como negócios, RH, questões jurídicas, saúde e dinheiro; conversas que você manteve em privado; e mensagens excluídas.

Cada leitura aparece em **Atividade**, com o número de mensagens e as conversas acessadas, mas nunca com o conteúdo delas. Sua Machine entrega o conteúdo marcado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto **Mensagens** estiver ativado, alterações no Graph feitas por uma IA com **Ler e editar** ficam aguardando sua aprovação. Toque em **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita não precisa de aprovação: isso não altera nada no seu Graph, e **Desfazer** reabre a tarefa.

## Eventos

**Eventos** permitem que uma IA, como ChatGPT, comece a trabalhar sozinha quando algo acontecer: uma nova tarefa, um resumo para uma reunião de amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação do motivo, nada que ela já não pudesse ler e nunca informações anteriores ao evento.

Ela continua sem poder enviar nada, e as alterações aparecem em **Atividade**, com a opção **Desfazer**. Desativar um evento ou a IA interrompe a atividade na hora.

## Em Configurações

Abra **Configurações** e **Apps** para ver cada IA conectada, uma única vez, com o acesso, a área, a data de término e a última utilização. Você pode ativar e desativar **Mensagens** ali mesmo. Toque em **Mudar** para alterar o acesso, a área ou o período de validade. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente depois que você reativá-lo. Uma chave volta a funcionar quando o acesso é reativado.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa o acesso: todas as sessões são encerradas, mas o histórico continua disponível. **Remover** exclui a conexão e o histórico dela.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha básica de cada solicitação fica salva permanentemente, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso concedido. Ela não guarda nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se essa IA já estava conectada, continua conectada com o novo acesso, a menos que o acesso anterior estivesse desativado, expirado ou permitisse menos: nesse caso, a sessão é encerrada. Uma IA que você usa continua conectada até a data de término. Se você não a usar por 90 dias, será necessário entrar novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e o período de validade e toque em **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você mudar as configurações. Sua Machine guarda apenas uma impressão digital de cada sessão, então uma cópia dos dados não dá acesso a nada.
