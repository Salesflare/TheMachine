---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain lerem suas tarefas e seu Graph. Com Ler e editar, elas também podem adicionar, adiar ou marcar tarefas como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 625607db0a95d039
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefings da equipe e as pessoas e empresas no seu Graph.

Elas veem cada tarefa na mesma seção da lista **Tarefas**, com o mesmo status: uma que aparece como feita fica entre as concluídas, não entre as abertas.

Com **Ler e editar**, elas também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar uma informação, corrigir detalhes, campos e etiquetas ou adicionar uma linha ao resumo de uma pessoa.

Elas também podem marcar uma tarefa aberta como feita quando você pedir, por exemplo: "marque a tarefa do contrato como feita". Funciona como **Marcar como feita** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrar a tarefa como feita, assim como acontece quando você mesmo a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. Elas não podem marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado, e podem fazer isso no máximo 20 vezes por dia.

O mesmo vale para **Adiar**, **Não precisa** e **Renomear**, quando você pedir: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app e pode ser usada no máximo 20 vezes por dia. As ações Não precisa e Renomear são identificadas como alterações, então seu app de IA pode pedir sua confirmação antes.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Ao desfazer uma tarefa marcada como feita, ela volta a ficar aberta, assim como acontece com **Desfazer** no app. Ao desfazer um adiamento, a tarefa volta ao estado anterior. Ao desfazer uma renomeação, ela recupera o título antigo. A opção Não precisa pode ser desfeita por 5 minutos, como no app.

Assim como no app, Desfazer não apaga o que uma página de tarefa compartilhada ou seu Fleet já viu. As IAs nunca mesclam, excluem ou compartilham registros. O que elas salvam fica marcado com **IA:** e o nome delas, e sua Machine trata isso como uma informação fornecida por elas, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia uma mensagem nem realiza o trabalho de uma tarefa por você.

## O que ela aprende com você

Quando um chat começa, a IA recebe um breve resumo: quem você é, suas principais regras, promessas próximas do vencimento e o que mudou desde a última vez que ela esteve aqui. Depois de saber o que você pediu, ela pode receber um resumo sobre aquele assunto. Também pode ler o que há em **Aprendizado**: suas regras, informações gerais e como você escreve em cada canal. Assim, ela escreve do seu jeito.

Com **Ler e editar**, ela pode salvar o que vocês definirem no chat. Uma informação é salva na hora, com a opção **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

Ela também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado fica de fora.

Um rascunho com algo para preencher, um arquivo mencionado que não foi anexado ou apenas seu próprio endereço como destinatário volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você receberá apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine**, aparecem **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, você encontra um endereço oficial do app para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, ambos com a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar**, abaixo de **Criar seu endereço**, primeiro. Uma página da sua conta será aberta: confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem reiniciar. Esse processo é necessário das duas formas.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para usar Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, o proprietário precisa adicioná-lo nas configurações da organização.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro, o resumo; depois, suas regras e seu estilo antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. Depois, no Claude, abra Customize, Skills e envie o arquivo.

Para usar um endereço no Claude, em vez disso, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

Para usar ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, um administrador talvez precise permitir o uso primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir o uso de servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se tiver mais de uma Machine, escolha esta e aprove a conexão na página da sua Machine. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove da sua conta uma Machine que esteja no seu próprio computador.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra de onde veio a solicitação: conecte somente se você acabou de iniciar essa ação.

Escolha o que ela pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano**. Pressione **Conectar** ou **Cancelar** para voltar sem conectar.

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todos, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha as solicitações e não consegue ler o conteúdo.

Nos dois casos, quem decide é sua Machine. Só uma IA aprovada na página dela pode entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece como **App oficial**.

## O que ela vê

Uma conexão só vê a área correspondente. Trabalho inclui tarefas e promessas das suas contas de trabalho, pessoas, empresas, projetos e o briefing da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, uma IA vê apenas o remetente, o assunto e a data das fontes de uma tarefa.

Os registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, mensagens do Slack, WhatsApp e outros chats. A opção fica desativada até você ativá-la, na página em que conecta a IA ou depois em **Configurações**, **Apps**. Ela só lê: nunca envia, exclui nem marca nada.

Ela lê apenas as mensagens da área correspondente. Algumas mensagens nunca são enviadas: códigos de uso único e links de login, mensagens de um quadro ou projeto **Só você**, conversas que a The Machine identificou como sensíveis (negócios, RH, assuntos jurídicos, saúde e dinheiro), conversas que você manteve privadas e mensagens excluídas.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas, mas nunca o texto. Sua Machine entrega o texto marcado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as alterações no Graph feitas por uma IA com **Ler e editar** ficam aguardando sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como Não precisa não fica aguardando: isso não altera seu Graph, e a opção **Desfazer** reverte a ação.

## Eventos

**Eventos** permitem que uma IA, como ChatGPT, comece a agir sozinha quando algo acontece: uma nova tarefa, um briefing de reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação do motivo, sem nada que já não pudesse ler e sem informações anteriores ao evento.

Ela ainda não pode enviar nada, e as alterações aparecem em **Atividade**, com a opção **Desfazer**. Desativar um evento ou a IA interrompe a ação na hora.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA que se conectou, com o acesso, a área, a data de término e o último uso. **Mensagens** pode ser ativado ou desativado ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou por quanto tempo ele dura. As próximas solicitações usarão as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente depois que você reativar o acesso. Uma chave continua funcionando quando o acesso é reativado.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa o acesso: todas as sessões são encerradas, mas o histórico permanece. **Remover** exclui a conexão e o histórico.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha simples por solicitação fica para sempre, mesmo depois de **Remover**: quando ocorreu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso disponível. Ela não contém nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se essa IA já estava conectada, ela continua conectada com o novo acesso, a menos que a aprovação anterior estivesse desativada, vencida ou permitisse menos acesso. Nesse caso, a sessão é encerrada. Uma IA que você usa continua conectada até a data de término. Se ficar 90 dias sem uso, ela pedirá que você entre novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e por quanto tempo ele dura e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão vencida ou desativada é recusada até você alterar as configurações. Sua Machine guarda apenas uma impressão digital de cada sessão, então uma cópia dos dados dela não dá acesso a nada.
