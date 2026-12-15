---
title: Conectar outras IAs
area: connections
summary: Permita que Claude, ChatGPT, Cursor, Codex ou GBrain leiam suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar, adiar ou marcar tarefas como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 3e251d3116fe8174
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefings da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens lidas na preparação, incluindo mensagens relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

As IAs veem cada tarefa na mesma lista em que ela aparece em **Tarefas**, com o mesmo status. As que parecem feitas aparecem junto das concluídas, não das abertas.

Pergunte quem ainda está devendo algo, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre alguém para ver os fatos e as linhas de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, elas também veem o que sua Machine escreveu com base nas suas mensagens, como a forma como uma promessa foi resolvida. Uma conexão limitada a Trabalho ou Pessoal vê apenas essa parte. O que depender de uma mensagem que você manteve privada fica de fora.

Com **Ler e editar**, elas também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de alguém.

Elas também podem marcar uma tarefa aberta como feita quando você pedir, por exemplo: "marque a tarefa do contrato como feita". Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrar a tarefa como feita, assim como acontece quando você mesmo a marca como feita. A tarefa indica qual IA a marcou, para você saber que não foi você. Elas não podem marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado, e podem marcar no máximo 20 por dia.

Diga "vamos revisar minhas tarefas" para analisar uma de cada vez, começando pela mais urgente e mostrando o rascunho completo. Você decide o que fazer com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, até 20 vezes por dia. **Não precisa**, **Renomear** e **Mover** são marcadas como alterações, então o app de IA pode pedir sua confirmação antes.

Elas também podem marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, até 20 vezes por dia. As rotinas precisam de uma conexão com acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita a reabre, assim como **Desfazer** no app. Desfazer uma tarefa adiada faz com que ela volte, desfazer uma renomeação restaura o título anterior e desfazer uma mudança de lista move a tarefa de volta. Desfazer uma promessa a reabre. A opção **Desfazer** fica disponível por 5 minutos para **Não precisa**, como no app.

Assim como no app, **Desfazer** não altera o que uma página de tarefa compartilhada ou seu Fleet já viu. As IAs nunca mesclam, excluem nem compartilham registros. O que salvam vem marcado como **IA:** com o nome delas, e sua Machine trata isso como uma informação fornecida por elas, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia uma mensagem nem faz o trabalho de uma tarefa por você.

## O que ela aprende com você

Quando um chat começa, a IA recebe um breve resumo: quem você é, suas principais regras, promessas que estão para vencer e o que mudou desde a última vez. Depois de entender o que você pediu, ela pode receber um resumo só sobre esse assunto. Também pode buscar regras e fatos relevantes em **Aprendizado** e consultar seu jeito de escrever em cada canal.

A IA pode buscar regras e fatos pelo significado ou pelas palavras exatas, inclusive termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que você decidir no chat. Um fato é salvo na hora e aparece em **Atividade**, com a opção **Desfazer**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado fica de fora.

Um rascunho com algo ainda por preencher, um arquivo mencionado que a IA não tem ou um e-mail que tenha apenas seu próprio endereço volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine**, aparecem **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, você encontra um endereço do app oficial para cada Machine, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta. Confira se o código exibido é o mesmo, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem precisar reiniciar. As duas formas exigem essa etapa. No terminal, `assistant pair` faz a mesma coisa.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca híbrida de chaves pós-quântica (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, um proprietário precisa adicioná-lo nas configurações da organização.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens já foram lidas na primeira busca e quando suas primeiras tarefas devem aparecer. Se a lista estiver vazia nesse momento, isso não significa que nada precise da sua atenção.

A habilidade da The Machine indica ao Claude quando usar sua Machine: primeiro o resumo, depois suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. No Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

Para ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o uso primeiro.

O app oficial se conecta a uma Machine hospedada e a uma Machine no seu próprio computador depois que ela tem um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se tiver mais de uma Machine, escolha esta e aprove o acesso na página dela. É sua primeira vez? Você escolhe o que Claude ou ChatGPT pode fazer na mesma página em que inicia sua Machine. A IA não perguntará de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove do vínculo com sua conta uma Machine que esteja no seu próprio computador.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificar, ela mostra de onde veio a solicitação. Conecte-se apenas se você acabou de iniciar essa ação.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (o padrão). Pressione **Conectar** ou **Cancelar** para voltar sem fazer nada.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou passe para outra: conecte-a como explicado acima para que ela use a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato salvo por uma IA fica disponível para a próxima. Uma regra passa a valer para todas depois que você a aprova.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca herda essas configurações de outra. O primeiro resumo dela considera os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam nesses apps. Eles não são transferidos.

A IA com que você conversa e a IA que sua Machine usa são coisas diferentes. O trabalho em segundo plano é feito pelo modelo em **Configurações**, **Modelo**, então continua mesmo quando você remove uma IA em **Configurações**, **Apps**. Se cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outro. Veja [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todos, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o que elas dizem.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem só encaminha os dados e não consegue lê-los.

Nos dois casos, quem decide é sua Machine. Só uma IA aprovada na página dela pode entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece como **App oficial**.

## O que ela vê

Uma conexão só vê a área correspondente. Trabalho inclui tarefas e promessas das suas contas de trabalho, contatos profissionais, empresas, projetos e o briefing da equipe do seu Fleet de Trabalho. Pessoal inclui todo o resto. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, uma IA vê apenas o remetente, o assunto e a data das fontes de uma tarefa.

Os registros do Graph da equipe dos seus colegas nunca são enviados a uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, mensagens do Slack, WhatsApp e outros chats, além dos documentos guardados pela sua Machine (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

No caso de um documento ou de um PDF ou arquivo do Office anexado a um e-mail, ela recebe os trechos que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IAs, identificados como tal.

A IA também pode ler suas notas do Obsidian com **Mensagens** desativado. **Mensagens** fica desativado até você ativá-lo, na página de conexão ou depois em **Configurações**, **Apps**. A IA só lê: nunca envia, exclui ou marca nada.

A IA pode encontrar uma mensagem pelo significado, mesmo que a busca use palavras diferentes. Ela busca por palavras-chave quando a busca por significado não está disponível ou demora demais.

A IA lê apenas mensagens da área dela. Algumas nunca são enviadas: códigos de uso único e links de acesso, conversas vinculadas a um quadro ou projeto **Só você**, conversas que a The Machine identificou como sensíveis (negócios, RH, questões jurídicas, saúde e dinheiro), conversas que você manteve privadas e mensagens excluídas. Um documento excluído ou que deixou de ser compartilhado com você também não fica disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e quais conversas foram lidas, nunca com o texto. Sua Machine entrega o texto identificado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto **Mensagens** estiver ativado, as alterações no Graph feitas por uma IA com **Ler e editar** ficam aguardando sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não exige aprovação: nada disso altera seu Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permitem que uma IA, como ChatGPT, comece a trabalhar sozinha quando algo acontecer: uma nova tarefa, um briefing de reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. Então, a IA recebe o título e um breve motivo, nada que ela já não pudesse ler e nunca informações anteriores ao evento.

A IA continua sem poder enviar nada, e as alterações aparecem em **Atividade**, com a opção **Desfazer**. Se você desativar um evento ou a IA, ele para na hora.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA que se conectou, com o acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou por quanto tempo ele dura. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente depois que você o reativar. Uma chave continua funcionando quando o acesso é reativado.

Se uma busca estiver aguardando resultados por significado ou se a IA tiver pedido várias coisas ao mesmo tempo, sua Machine verifica as novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações permanecem na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico permanece. **Remover** exclui a IA e seu histórico.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha simples por solicitação fica para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso disponível. Ela não contém nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se essa IA já estiver conectada em outro lugar, ela continua conectada com o novo acesso, a menos que o acesso anterior estivesse desativado, vencido ou fosse mais limitado. Nesses casos, a sessão é encerrada. Uma IA que você usa continua conectada até a data de término. Se ficar 90 dias sem uso, ela pedirá que você entre novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e por quanto tempo ela vale (1 ano, a menos que você escolha um período menor) e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha sua conta segura

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão vencida ou desativada é recusada até você alterar as configurações. Sua Machine guarda apenas uma impressão digital de cada acesso, então uma cópia dos dados não dá acesso a nada.
