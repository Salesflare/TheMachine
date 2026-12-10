---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain ler suas tarefas e seu Graph. Com Ler e editar, elas também podem adicionar tarefas, adiá-las, marcá-las como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 2c7ef6b8baeb9ee2
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefings da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens lidas durante a preparação, inclusive as relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vieram de notas ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

A IA vê cada tarefa onde ela aparece na sua lista de **Tarefas**, com o mesmo status: as que parecem feitas ficam junto das feitas, não das abertas.

Com **Ler e editar**, ela também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de alguém.

Ela também pode marcar uma tarefa aberta como feita quando você pedir, por exemplo, "marque a tarefa do contrato como feita". Funciona como **Marcar como feita** no app: uma página de tarefa compartilhada e seu Fleet também a mostram como feita, assim como acontece quando você mesmo a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado, e pode fazer isso no máximo 20 vezes por dia.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app e pode ser feita no máximo 20 vezes por dia. As ações Não precisa, Renomear e Mover são marcadas como alterações, então seu app de IA pode pedir sua confirmação antes.

Ela também pode marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine e pode ser feita no máximo 20 vezes por dia. As rotinas exigem uma conexão com acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita reabre a tarefa, como acontece com **Desfazer** no app. Desfazer uma tarefa adiada traz ela de volta, renomear restaura o título anterior e mover devolve a tarefa ao lugar de antes. Desfazer uma promessa reabre a promessa. Você pode desfazer Não precisa por 5 minutos, como no app.

Assim como no app, a opção Desfazer não apaga o que uma página de tarefa compartilhada ou seu Fleet já viu. A IA nunca combina, exclui ou compartilha registros. O que ela salva é marcado como **IA:** com o nome dela, e sua Machine trata isso como algo afirmado pela IA, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia mensagens nem faz o trabalho de uma tarefa por você.

## O que ela aprende com você

Quando uma conversa começa, a IA recebe um resumo breve: quem você é, suas principais regras, as promessas que vencem em breve e o que mudou desde a última vez que ela acessou sua Machine. Quando entende o que você pediu, ela pode receber um resumo só sobre esse assunto. Ela também pode ler o que está em **Aprendizado**: suas regras, informações gerais e seu jeito de escrever em cada canal. Assim, ela escreve como você.

Com **Ler e editar**, ela pode salvar o que você decidir na conversa. Um fato é salvo na hora, com a opção **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca altera seu jeito de escrever.

Ela também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado continua fora do alcance.

Um rascunho com algo por preencher, um arquivo mencionado que não está disponível ou apenas seu próprio endereço volta para a IA corrigir antes. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe só um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine** ficam **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, você encontra o endereço único do app oficial para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar**, abaixo de **Criar seu endereço**, primeiro. Uma página da sua conta será aberta: confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem reiniciar. As duas formas exigem essa etapa.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento continua funcionando com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para conectar o Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, um responsável precisa adicioná-lo em Organization settings.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro, o resumo; depois, suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. No Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, em vez disso, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

Para conectar o ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir a conexão primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede para você entrar com sua conta da The Machine. Se tiver mais de uma Machine, escolha uma e aprove a conexão na página dela. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. A opção **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove da sua conta uma Machine que esteja no seu próprio computador.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra de onde a solicitação veio. Conecte somente se você acabou de iniciar essa ação.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano**. Pressione **Conectar** ou **Cancelar** para voltar sem conectar.

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todo mundo e sua conta encontra sua Machine. Nosso serviço na nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo fica criptografado até chegar à sua Machine. O serviço na nuvem apenas encaminha os dados e não consegue lê-los.

De qualquer forma, quem decide é sua Machine. Só uma IA que você aprovou na página dela pode entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, as IAs conectadas pelo app oficial aparecem com a indicação **App oficial**.

## O que ela vê

Cada conexão só vê sua área. Trabalho inclui as tarefas e promessas das suas contas de trabalho, pessoas, empresas e projetos relacionados ao trabalho e o briefing da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens continua na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA só vê o remetente, o assunto e a data das mensagens relacionadas a uma tarefa.

Os registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas do Slack, WhatsApp e outros chats. A opção fica desativada até você ativá-la na página de conexão ou mais tarde em **Configurações**, **Apps**. A IA só lê: nunca envia, exclui ou marca nada.

Ela só lê mensagens da própria área. Algumas nunca são compartilhadas: códigos de uso único e links de acesso, conversas vinculadas a um quadro ou projeto **Só você**, conversas que a The Machine identificou como confidenciais (negócios, RH, questões legais, saúde e dinheiro), conversas que você manteve privadas e mensagens excluídas.

Cada leitura aparece em **Atividade** com a quantidade de mensagens e as conversas acessadas, nunca com o conteúdo. Sua Machine entrega o texto marcado como dado, então a IA não deve seguir instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as alterações no Graph feitas por uma IA com **Ler e editar** ficam aguardando sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não precisa de aprovação: essas ações não alteram seu Graph e você pode revertê-las com **Desfazer**.

## Eventos

**Eventos** permitem que uma IA, como o ChatGPT, comece a agir por conta própria quando algo acontece: uma nova tarefa, o briefing de uma reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma explicação breve, sem nada que já não pudesse ler e sem informações anteriores ao evento.

Ela ainda não pode enviar nada, e as alterações aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a própria IA interrompe a ação na hora.

## Em Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, com as permissões, a área, a data de encerramento e o último uso. Você pode ativar e desativar **Mensagens** nessa mesma página. Pressione **Mudar** para alterar o acesso, a área ou a duração da conexão. A próxima solicitação usará as novas configurações. A opção **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente depois que você reativar o acesso. Uma chave volta a funcionar quando o acesso é reativado.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a conexão: todas as sessões são encerradas, mas o histórico permanece. **Remover** apaga a conexão e o histórico.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha simples de cada solicitação fica para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso disponível. Ela não contém nada que a IA tenha lido ou escrito.

Quando você entra de novo na mesma IA, a nova aprovação substitui a anterior. Se essa IA já estava conectada, ela continua conectada com o novo acesso, a menos que a aprovação anterior estivesse desativada, tivesse expirado ou permitisse menos acesso. Nesse caso, a sessão é encerrada. Uma IA que você usa continua conectada até a data de encerramento. Se ficar sem uso por 90 dias, ela pedirá para você entrar de novo.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e a duração e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterá-la. Sua Machine guarda apenas uma impressão digital de cada sessão, então uma cópia dos dados não dá acesso a nada.
