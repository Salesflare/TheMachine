---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain ler suas tarefas e seu Graph. Com Ler e editar, elas também podem adicionar tarefas, adiá-las, marcá-las como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 41653e248bd5f7cc
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe e as pessoas e empresas no seu Graph.

Elas veem cada tarefa na mesma lista de **Tarefas** que você, com o mesmo status: as que parecem feitas ficam com as concluídas, não com as em aberto.

Com **Ler e editar**, elas também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, corrigir detalhes, campos e etiquetas ou adicionar uma frase ao resumo de alguém.

Elas também podem marcar uma tarefa em aberto como feita quando você pedir, por exemplo: "marque a tarefa do contrato como feita". Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrar que ela foi feita, assim como acontece quando você mesmo a marca como feita. A tarefa indica qual IA a marcou, para você saber que não foi você. Elas não podem marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado. Além disso, podem marcar no máximo 20 por dia.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com no máximo 20 de cada por dia. As ações Não precisa, Renomear e Mover são marcadas como alterações, para que o app de IA possa pedir sua confirmação antes.

Elas também podem marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com no máximo 20 de cada por dia. As rotinas precisam de uma conexão que tenha acesso a Trabalho e Pessoal. As rotinas novas ou alteradas continuam na The Machine.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita abre a tarefa novamente, como acontece ao usar **Desfazer** no app. Desfazer um adiamento traz a tarefa de volta, desfazer uma renomeação restaura o título anterior e desfazer uma mudança de local coloca a tarefa de volta onde estava. Desfazer uma promessa abre a promessa novamente. A opção Desfazer fica disponível por 5 minutos para Não precisa, assim como no app.

Assim como no app, Desfazer não altera o que uma página de tarefa compartilhada ou seu Fleet já viu. Elas nunca mesclam, excluem nem compartilham registros. Tudo o que salvam aparece marcado como **IA:** seguido do nome, e sua Machine trata isso como uma afirmação delas, nunca como uma instrução sua.

Um rascunho fica esperando até você ler e pressionar Enviar. Uma IA conectada nunca envia uma mensagem nem executa uma tarefa por você.

## O que ela aprende com você

Quando um chat começa, a IA recebe um resumo curto: quem você é, suas principais regras, promessas que estão para vencer e o que mudou desde a última vez. Depois de entender o que você pediu, ela pode receber um resumo só sobre esse assunto. Também pode ler o que há em **Aprendizado**: suas regras, fatos gerais e como você escreve em cada canal. Assim, ela escreve como você.

Com **Ler e editar**, ela pode salvar o que você decidir no chat. Um fato é salvo na hora, com a opção **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, por isso fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

Ela também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado fica de fora.

Um rascunho com algo ainda por preencher, um arquivo mencionado que não está disponível ou apenas seu próprio endereço como destinatário volta para a IA corrigir. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Em **Os apps da The Machine**, você encontra **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, ficam o endereço oficial do app, `https://mcp.themachine.computer/mcp`, que serve para todas as Machines, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta: confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem reiniciar. As duas formas exigem essa etapa.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Conectar. Nos planos Team e Enterprise, um administrador precisa adicionar o app nas configurações da organização.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro o resumo, depois suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. No Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, em vez disso, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

Para ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o app primeiro.

O app oficial se conecta a uma Machine hospedada e a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço, escolha OAuth, confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se tiver mais de uma Machine, escolha esta e depois aprove o acesso na página da própria Machine. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel, seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove da sua conta uma Machine que esteja no seu próprio computador.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra de onde a solicitação veio: conecte apenas se você acabou de iniciar essa ação.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se tiver contas de Trabalho e Pessoal, escolha a quais ela pode acessar. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano**. Pressione **Conectar** ou **Cancelar** para voltar sem conectar.

## App oficial ou endereço privado

O app oficial é a opção mais simples: um único endereço para todos, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo fica criptografado até chegar à sua Machine. A nuvem apenas encaminha as solicitações e não consegue lê-las.

De qualquer forma, quem decide é sua Machine. Só uma IA que você aprovou na página dela consegue acessar, com as permissões que você escolheu. Em **Configurações**, **Apps**, uma IA que se conectou pelo app oficial aparece como **App oficial**.

## O que ela vê

Uma conexão só vê o conteúdo da área que você escolheu. Trabalho inclui tarefas e promessas das suas contas de trabalho, contatos de trabalho, empresas, projetos e o resumo da equipe do seu Fleet de Trabalho. Pessoal inclui todo o resto. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, uma IA vê as fontes de uma tarefa apenas pelo remetente, assunto e data.

Os registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, mensagens do Slack, WhatsApp e outros chats. A opção fica desativada até você ativá-la, na página em que faz a conexão ou depois em **Configurações**, **Apps**. A IA só pode ler: nunca envia, exclui nem marca nada.

Ela só lê mensagens da área que você escolheu. Algumas nunca são enviadas: códigos de uso único e links de login, mensagens de um quadro ou projeto marcado como **Só você**, conversas que a The Machine identificou como confidenciais (negócios, RH, jurídico, saúde, dinheiro), conversas que você manteve privadas e mensagens excluídas.

Cada leitura aparece em **Atividade** com a quantidade de mensagens e as conversas acessadas, nunca com o texto. Sua Machine entrega o texto marcado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as alterações no Graph feitas por uma IA com **Ler e editar** ficam aguardando sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não fica pendente: isso não altera nada no seu Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permitem que uma IA, como o ChatGPT, comece a agir sozinha quando algo acontece: uma nova tarefa, um resumo de reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação do motivo, nada que ela já não pudesse ler e nunca informações anteriores ao evento.

Ela continua sem poder enviar nada, e as alterações aparecem em **Atividade**, com a opção **Desfazer**. Se você desativar um evento ou a IA, ele será interrompido na hora.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA que se conectou, uma única vez, com as permissões, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** nessa mesma tela. Pressione **Mudar** para alterar as permissões, a área ou por quanto tempo elas valem. A próxima solicitação já usará as novas configurações. A opção **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente depois que você reativá-la. Uma chave continua funcionando depois de ser reativada.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico permanece. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha simples de cada solicitação permanece para sempre, mesmo depois de **Remover**: quando ocorreu, qual conexão foi usada, que tipo de solicitação foi feita, o resultado e quais permissões ela tinha. Essa linha não contém nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se essa IA já estava conectada, ela continua conectada com as novas permissões, a menos que as anteriores estivessem desativadas, expiradas ou permitissem menos acesso. Nesses casos, a sessão é encerrada. Uma IA que você usa permanece conectada até a data de término. Se ficar 90 dias sem ser usada, ela pedirá que você entre novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha as permissões e por quanto tempo elas valem e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha sua conta segura

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você mudar as configurações. Sua Machine guarda apenas uma impressão digital de cada sessão, então uma cópia dos dados não permite acessar nada.
