---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain ler suas tarefas e seu Graph. Com Ler e editar, elas também podem adicionar tarefas, adiá-las ou marcá-las como feitas, além de fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 52594f2ed23b6ba5
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe e as pessoas e empresas do seu Graph.

Elas veem cada tarefa no lugar em que ela aparece na sua lista de **Tarefas**, com o mesmo status: uma tarefa que parece feita fica junto das feitas, não das abertas.

Com **Ler e editar**, elas também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de uma pessoa.

Elas também podem marcar uma tarefa aberta como feita quando você pedir, por exemplo, "marque a tarefa do contrato como feita". Funciona como **Marcar como feita** no app: uma página de tarefa compartilhada e seu Fleet também a veem como feita, assim como quando você mesmo a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. Elas não podem marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado, e podem marcar no máximo 20 por dia.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com um limite de 20 por dia para cada uma. As ações Não precisa, Renomear e Mover são marcadas como alterações, para que o app de IA possa pedir sua confirmação antes.

Elas também podem marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com um limite de 20 por dia para cada uma. As rotinas precisam de uma conexão que tenha acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada alteração aparece em **Atividade** com a opção **Desfazer**. Ao desfazer uma tarefa marcada como feita, ela volta a ficar aberta, assim como acontece ao usar **Desfazer** no app. Ao desfazer um adiamento, a tarefa volta; ao desfazer uma renomeação, o título antigo volta; e ao desfazer uma mudança, ela volta para o lugar anterior. Ao desfazer uma promessa, ela volta a ficar aberta. A opção Desfazer fica disponível por 5 minutos para Não precisa, como no app.

Assim como no app, Desfazer não reverte o que uma página de tarefa compartilhada ou seu Fleet já viu. Elas nunca mesclam, excluem nem compartilham registros. O que salvam vem marcado com **IA:** e o nome da IA, e sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia uma mensagem nem faz o trabalho de uma tarefa por você.

## O que ela aprende com você

Quando um chat começa, a IA recebe um resumo curto: quem você é, suas principais regras, as promessas que estão para vencer e o que mudou desde a última vez. Depois de entender o que você pediu, ela pode receber um resumo só sobre esse assunto. Ela também pode ler o que há em **Aprendizado**: suas regras, fatos gerais e seu jeito de escrever em cada canal. Assim, ela escreve como você.

Com **Ler e editar**, ela pode salvar o que vocês decidirem no chat. Um fato é salvo na hora, com a opção **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

Ela também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado continua fora do alcance.

Um rascunho com algo para preencher, um arquivo mencionado que não está anexado ou que tenha apenas seu próprio endereço volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você receberá apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine**, ficam **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, você encontra o endereço único do app oficial para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar**, abaixo de **Criar seu endereço**, primeiro. Uma página da sua conta será aberta: confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem reiniciar. Você precisa fazer isso nos dois casos.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para usar o Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Conectar. Nos planos Team e Enterprise, alguém responsável precisa adicioná-lo nas configurações da organização.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro o resumo, depois suas regras e seu estilo antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. No Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

Para usar o ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, um administrador talvez precise permitir o uso primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se tiver mais de uma Machine, escolha esta e depois aprove o acesso na página da sua Machine. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove da sua conta uma Machine que esteja no seu próprio computador.

Sua Machine mostra qual IA está fazendo o pedido. Se não conseguir identificá-la, mostra de onde veio o pedido: conecte-se apenas se você acabou de iniciar isso.

Escolha o que ela pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano**. Pressione **Conectar** ou **Cancelar** para voltar sem fazer nada.

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todos, e sua conta encontra sua Machine. Nossa nuvem encaminha os pedidos e nunca armazena o conteúdo deles.

Com seu endereço privado, tudo fica criptografado até chegar à sua Machine. A nuvem apenas encaminha os dados e não consegue lê-los.

De qualquer forma, quem decide é sua Machine. Só uma IA aprovada na página dela consegue entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece como **App oficial**.

## O que ela vê

Uma conexão só vê a área à qual tem acesso. Trabalho inclui as tarefas e promessas das suas contas de trabalho, pessoas do trabalho, empresas, projetos e o resumo da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, uma IA só vê as fontes de uma tarefa pelo remetente, assunto e data.

Os registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas no Slack, WhatsApp e outros chats. A opção fica desativada até você ativá-la na página de conexão ou depois em **Configurações**, **Apps**. A IA só lê: nunca envia, exclui nem marca nada.

Ela só lê mensagens da área à qual tem acesso. Algumas mensagens nunca são enviadas: códigos de uso único e links de entrada, mensagens de um quadro ou projeto marcado como **Só você**, conversas que a The Machine identificou como sensíveis (negócios, RH, assuntos jurídicos, saúde e dinheiro), conversas que você manteve privadas e mensagens excluídas.

Cada leitura aparece em **Atividade** com a quantidade de mensagens e as conversas acessadas, nunca com o texto. Sua Machine entrega o texto marcado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as alterações no Graph feitas por uma IA com **Ler e editar** aguardam sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não fica aguardando: essas ações não alteram nada no seu Graph e **Desfazer** reverte a ação.

## Eventos

**Eventos** permitem que uma IA, como o ChatGPT, comece a agir automaticamente quando algo acontece: uma nova tarefa, um resumo de reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma explicação breve, nada que já não pudesse ler, e nunca recebe informações anteriores ao evento.

Ela continua sem poder enviar nada, e as alterações aparecem em **Atividade** com a opção **Desfazer**. Ao desativar um evento ou a IA, ela para imediatamente.

## Em Configurações

Abra **Configurações**, **Apps** para ver cada IA que se conectou, com o acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou o período de validade. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente depois que você reativar o acesso. Uma chave volta a funcionar quando o acesso é reativado.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico permanece. **Remover** exclui a conexão e o histórico.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha resumida de cada solicitação fica salva para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso concedido. Ela não inclui nada que a IA leu ou escreveu.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se essa IA já estava conectada em algum lugar, continua conectada com o novo acesso, a menos que a aprovação anterior estivesse desativada, vencida ou permitisse menos acesso. Nesse caso, a sessão é encerrada. Uma IA que você usa continua conectada até a data de término. Se ficar 90 dias sem uso, ela pedirá que você entre novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e o período de validade e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão vencida ou desativada é recusada até você mudar as configurações. Sua Machine mantém apenas uma impressão digital de cada sessão, então uma cópia dos dados não dá acesso a nada.
