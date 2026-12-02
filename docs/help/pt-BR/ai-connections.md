---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain lerem suas tarefas e seu Graph. Com **Ler e editar**, elas também podem fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: cf81ddf599c72107
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefings da equipe e as pessoas e empresas do seu Graph.

Elas veem cada tarefa onde ela aparece na sua lista de **Tarefas**, com o mesmo status: uma tarefa que parece concluída fica junto das concluídas, não das abertas.

Com **Ler e editar**, elas também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de alguém.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Elas nunca mesclam, excluem ou compartilham registros. O que salvam vem marcado com **IA:** e o nome delas, e sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e tocar em Enviar. Uma IA conectada nunca envia nada nem age em seu nome.

## O que ela aprende com você

Quando um chat começa, a IA recebe um breve resumo: quem você é, suas principais regras e o que mudou desde a última vez que ela acessou sua Machine. Ela também pode ler o que está em **Aprendizado**: suas regras, fatos gerais e seu jeito de escrever em cada canal. Assim, ela escreve como você.

Com **Ler e editar**, ela pode salvar o que vocês definirem no chat. Um fato é salvo na hora, e você pode **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você tocar em **Aprovar** ou **Descartar**. Ela nunca altera seu jeito de escrever.

Ela também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado continua privado.

Um rascunho com algo por preencher, um arquivo mencionado que a IA não tem ou apenas seu próprio endereço é enviado de volta para a IA corrigir primeiro. Quando uma IA pede a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conectar uma IA

Abra **Configurações** e **Apps**. Abaixo de **Os apps da The Machine**, ficam **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, ficam o endereço do app oficial, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, toque primeiro em **Configurar**, abaixo de **Criar seu endereço**. Uma página da sua conta será aberta: confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem reiniciar. Isso é necessário das duas formas.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

No Claude, toque em **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e toque em Conectar. Nos planos Team e Enterprise, um proprietário precisa adicioná-lo nas configurações da organização.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro o briefing, depois suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Toque em **Baixar**, ao lado de **habilidade do Claude**. No Claude, abra Customize, Skills e faça o upload do arquivo.

Para usar um endereço no Claude, abra Customize, Connectors, toque em + Add e depois em Add custom connector. Dê o nome The Machine, cole o endereço, toque em Continue e depois em Add.

No ChatGPT, toque em **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e toque em Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o uso antes.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, toque em + e depois em Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e toque em Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre na sua conta da The Machine. Se tiver mais de uma Machine, escolha qual usar e aprove o acesso na página da própria Machine. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove do seu perfil uma Machine que esteja no seu próprio computador.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra de onde veio a solicitação: só conecte se você acabou de iniciar esse processo.

Escolha o que ela pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano**. Toque em **Conectar** ou em **Cancelar** para voltar sem conectar.

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todo mundo, e sua conta encontra sua Machine. Nosso serviço na nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. O serviço na nuvem apenas encaminha os dados e não consegue lê-los.

Nos dois casos, quem decide é sua Machine. Só uma IA que você aprovou na página dela pode entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA que se conectou pelo app oficial aparece como **App oficial**.

## O que ela pode ver

Uma conexão só acessa a área correspondente. Trabalho inclui tarefas e promessas das suas contas de trabalho, pessoas, empresas e projetos de trabalho, além do briefing da equipe do seu Fleet de Trabalho. Pessoal inclui todo o resto. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, uma IA só vê o remetente, o assunto e a data das mensagens relacionadas a uma tarefa.

Os registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, mensagens do Slack, WhatsApp e outros chats. A opção fica desativada até você ativá-la, na página de conexão ou depois em **Configurações**, **Apps**. A IA só lê: nunca envia, exclui nem marca nada.

Ela só lê mensagens da área correspondente. Algumas mensagens nunca são enviadas: códigos de uso único e links de acesso, mensagens de um quadro ou projeto **Só você**, conversas que a The Machine identificou como confidenciais (negócios, RH, jurídico, saúde, dinheiro), conversas que você manteve privadas e mensagens excluídas.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas acessadas, nunca com o texto. Sua Machine entrega o texto marcado como dado, então a IA não deve seguir instruções escritas em uma mensagem.

Enquanto **Mensagens** estiver ativado, as alterações no Graph feitas por uma IA com **Ler e editar** aguardam sua aprovação. Toque em **Aplicar** ou **Descartar** na alteração, em **Atividade**.

## Eventos

**Eventos** permite que uma IA, como o ChatGPT, comece a agir por conta própria quando algo acontece: uma nova tarefa, um briefing de reunião para amanhã ou uma promessa com vencimento amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve justificativa, nada que já não pudesse ler e nunca informações anteriores à ativação.

Ela ainda não pode enviar nada, e as alterações aparecem em **Atividade**, com a opção **Desfazer**. Desativar um evento ou a própria IA interrompe a atividade na hora.

## Nas Configurações

Abra **Configurações** e **Apps** para ver cada IA conectada, com o acesso, a área, a data de encerramento e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Toque em **Mudar** para alterar o acesso, a área ou por quanto tempo ele vale. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisará entrar novamente quando você reativá-lo. Uma chave volta a funcionar quando é reativada.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico continua disponível. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Um registro resumido de cada solicitação fica salvo permanentemente, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso concedido. Ele não inclui nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se essa IA já tiver uma sessão iniciada em outro lugar, ela continuará conectada com o novo acesso, a menos que o acesso anterior estivesse desativado, expirado ou fosse mais limitado. Nesse caso, a sessão será encerrada. Uma IA que você usa continua conectada até a data de encerramento. Se não for usada por 90 dias, será preciso entrar novamente.

Uma IA que não consiga entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e por quanto tempo ele vale e toque em **Criar chave**. Copie a chave imediatamente: ela só aparece uma vez. A IA envia a chave como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterá-la. Sua Machine guarda apenas uma impressão digital de cada sessão, então uma cópia dos dados não permite acesso.
