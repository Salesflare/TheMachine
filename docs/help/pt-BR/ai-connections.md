---
title: Conectar outras IAs
area: connections
summary: Permita que Claude, ChatGPT, Cursor, Codex ou GBrain leiam suas tarefas e seu Graph. Com Ler e editar, elas também podem adicionar tarefas, adiá-las, marcá-las como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 9c92f2cdab739aad
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefings da equipe, habilidades ativas e as pessoas e empresas no seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps compatíveis com prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens lidas durante a preparação, incluindo as mensagens relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

As IAs veem cada tarefa no mesmo lugar em que ela aparece na sua lista de **Tarefas**, com o mesmo status: as que parecem feitas ficam junto das feitas, não das abertas.

Pergunte quem ainda está devendo algo, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre uma pessoa e a IA verá os fatos e as frases de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, as IAs também veem o que sua Machine escreveu com base nas suas mensagens, como a forma como uma promessa foi resolvida. Uma conexão com acesso apenas a Trabalho ou Pessoal vê somente essa parte. O que estiver relacionado a uma mensagem que você manteve privada não aparece.

Com **Ler e editar**, as IAs também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, corrigir detalhes, campos e tags ou adicionar uma frase ao resumo de uma pessoa.

As IAs também podem marcar uma tarefa aberta como feita quando você pedir, por exemplo, "marque a tarefa do contrato como feita". Funciona como **Marcar como feita** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrá-la como feita, assim como quando você mesmo a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. As IAs não podem marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado. O limite é de 20 por dia.

Diga "vamos revisar minhas tarefas" para ver uma por uma, começando pela mais urgente, com o rascunho completo. Você decide o que fazer com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com limite de 20 por dia para cada uma. Não precisa, Renomear e Mover aparecem como alterações, para que o app de IA possa pedir sua confirmação antes.

As IAs também podem marcar uma promessa como feita ou como não necessária, mudar a data dela, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com limite de 20 por dia para cada uma. As rotinas exigem uma conexão com acesso a Trabalho e Pessoal. As rotinas novas ou alteradas continuam na The Machine.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita reabre a tarefa, assim como **Desfazer** no app. Desfazer uma tarefa adiada traz ela de volta; desfazer uma renomeação restaura o título anterior; e desfazer uma mudança de área move a tarefa de volta. Desfazer uma promessa a reabre. A opção Desfazer fica disponível por 5 minutos para Não precisa, assim como no app.

Assim como no app, Desfazer não altera o que uma página de tarefa compartilhada ou seu Fleet já viu. As IAs nunca mesclam, excluem ou compartilham registros. O que elas salvam aparece marcado como **IA:** com o nome da IA, e sua Machine trata isso como uma informação fornecida por ela, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia uma mensagem nem faz o trabalho de uma tarefa por você.

## Cartões no Claude e no ChatGPT

Claude e ChatGPT podem mostrar suas tarefas no chat em cartões próprios da The Machine, com **Fazer**, **Marcar como feita**, **Adiar** e **Não precisa** em cada um, além de **Abrir na The Machine**. Um botão faz o mesmo que pedir à IA: os mesmos limites, e cada alteração aparece em **Atividade**, com **Desfazer**.

**Fazer** inicia a tarefa como o botão da The Machine. O que for preparado fica aguardando na The Machine. Nada é enviado. Desfazer interrompe o processo enquanto ele ainda estiver em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) oferece mudanças rápidas. Você também pode dizer no chat o que quer mudar. A The Machine reescreve apenas o texto do rascunho e mostra a nova versão. Os destinatários e anexos continuam iguais, e você ainda precisa pressionar Enviar. Desfazer restaura o rascunho anterior.

Depois de pressionar um botão, o cartão mostra o que aconteceu e exibe **Desfazer**. Os botões que você pressiona no cartão não contam para o limite diário da IA.

No ChatGPT, um rascunho de e-mail pronto aparece no cartão com **Enviar**. Ele só é enviado quando você pressiona o botão, e você tem alguns segundos para **Desfazer**. A própria IA não pode enviar. No Claude, **Revisar e enviar** abre o rascunho na The Machine.

Este recurso está em fase de testes: `ai_apps` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) ativa o recurso.

## O que aprende com você

Quando uma conversa começa, a IA recebe um breve resumo: quem você é, suas principais regras, promessas que estão para vencer e o que mudou desde a última vez. Depois que ela entende o que você pediu, pode receber um resumo apenas sobre esse assunto. Ela também pode consultar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal.

A IA pode procurar regras e fatos pelo significado ou por palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, a IA pode salvar o que você decidir no chat. Um fato é salvo na hora, com **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica aguardando em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda a forma como você escreve.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado não aparece.

Um rascunho com algo que ainda precisa ser preenchido, um arquivo mencionado mas não anexado ou apenas seu próprio endereço como destinatário volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine**, aparecem **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, ficam o endereço do app oficial, igual para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine instalada no seu próprio computador, pressione **Configurar**, abaixo de **Criar seu endereço**, primeiro. Uma página da sua conta será aberta. Confira se o código exibido é o mesmo, confirme e escolha um nome. Sua Machine fará o pareamento automaticamente, sem reiniciar. As duas formas precisam disso. No terminal, `assistant pair` faz o mesmo.

Quando a conta for compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca híbrida de chaves pós-quântica (X25519 + ML-KEM-768). O pareamento continua funcionando com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

No Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, uma pessoa responsável precisa adicioná-lo nas configurações da organização.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens a primeira análise já leu e mais ou menos quando suas primeiras tarefas estarão disponíveis. Se a lista estiver vazia, isso não significa que ainda não haja nada para você fazer.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e informa onde conectá-lo em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Quando os dois estiverem conectados, ou você dispensar essa etapa no painel, ela para de mencionar o assunto.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro, o resumo; depois, suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. No Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

Em um computador, abra **Claude Code, Codex, VS Code**. No Claude Code ou no Codex, copie o comando, execute-o no terminal e entre na sua conta pelo navegador. No VS Code, pressione **Adicionar no VS Code** e depois Instalar.

No ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, uma pessoa administradora talvez precise permitir o acesso primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se tiver mais de uma Machine, escolha qual usar e aprove o acesso na página da sua Machine. Se esta for sua primeira vez, escolha o que Claude ou ChatGPT poderá fazer na mesma página em que você inicia sua Machine. A IA não perguntará de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove uma Machine do seu computador da sua conta.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra de onde veio a solicitação: conecte-se apenas se tiver acabado de iniciar esse processo.

Escolha o que ela pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (o padrão). Pressione **Conectar** ou **Cancelar** para voltar sem conectar.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima e ela usará a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato que você salvar com uma IA estará disponível para a próxima. Uma regra vale para todas elas depois que você aprová-la.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca herda essas configurações de outra. O primeiro resumo dela inclui os últimos 7 dias.

Suas conversas no Claude ou no ChatGPT continuam nesses apps. Elas não são transferidas.

A IA com que você conversa e a IA que sua Machine usa são duas coisas diferentes. O trabalho em segundo plano é executado pelo modelo em **Configurações**, **Modelo**, então continua mesmo que você remova uma IA em **Configurações**, **Apps**. Se cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outra conta. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todo mundo, e sua conta encontra sua Machine. Nosso serviço na nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha o conteúdo e não consegue lê-lo.

De qualquer forma, é sua Machine que decide. Só uma IA aprovada na página dela pode entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece como **App oficial**.

## O que ela vê

Uma conexão vê apenas a área a que tem acesso. Trabalho inclui tarefas e promessas das suas contas de trabalho, contatos de trabalho, empresas, projetos e o briefing da equipe do seu Fleet de Trabalho. Pessoal inclui todo o resto. O texto das mensagens permanece na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê apenas o remetente, o assunto e a data das fontes de uma tarefa.

Os registros do Graph da equipe dos colegas nunca são enviados a uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, mensagens do Slack, WhatsApp e outros chats, além dos documentos que sua Machine mantém (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Em um documento ou em um PDF ou arquivo do Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IAs, identificados como tal.

A IA também pode ler suas notas do Obsidian com Mensagens desativado. Mensagens fica desativado até você ativá-lo, na página em que conecta a IA ou depois em **Configurações**, **Apps**. O acesso é somente para leitura: a IA nunca envia, exclui ou marca nada.

A IA pode encontrar uma mensagem pelo significado, mesmo que a busca use outras palavras. Ela pesquisa por palavras-chave quando a busca por significado não está disponível ou demora demais.

A IA lê apenas mensagens da área a que tem acesso. Algumas nunca são enviadas: códigos de uso único e links de acesso; conversas vinculadas a um quadro ou projeto **Só você**; conversas que a The Machine identificou como confidenciais (negócios, RH, questões jurídicas, saúde, dinheiro); conversas que você manteve privadas; e mensagens excluídas. Um documento excluído ou que não esteja mais compartilhado com você também deixa de estar disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas acessadas, nunca com o texto. Sua Machine envia o texto identificado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as alterações no Graph feitas por uma IA com **Ler e editar** ficam aguardando sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não exige aprovação: essas ações não alteram nada no Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permitem que uma IA, como o ChatGPT, comece a trabalhar sozinha quando algo acontece: surge uma nova tarefa, há um briefing de reunião para amanhã ou uma promessa vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação, nada que ela já não pudesse ler, e nunca recebe informações anteriores ao evento.

Ela ainda não pode enviar nada, e as alterações aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a IA interrompe a ação na hora.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, uma vez, com o acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou o prazo. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente quando você reativá-lo. Uma chave volta a funcionar quando for reativada.

Se uma busca estiver aguardando resultados por significado, ou se a IA tiver pedido várias coisas de uma vez, sua Machine verificará as novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações continuarão na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa o acesso: todas as sessões são encerradas, mas o histórico é mantido. **Remover** exclui a IA e seu histórico.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha simples por solicitação é mantida para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso concedido. Ela não inclui nada que a IA tenha lido ou escrito.

Quando você entrar novamente na mesma IA, a nova aprovação substituirá a anterior. Se essa IA já estiver conectada em outro lugar, ela continuará conectada com o novo acesso, a menos que a conexão anterior estivesse desativada, expirada ou tivesse menos acesso. Nesses casos, a sessão será encerrada. Uma IA que você usa continua conectada até a data de término. Se ficar 90 dias sem uso, será necessário entrar novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e o prazo (1 ano, a menos que você escolha um período menor) e pressione **Criar chave**. Copie a chave na hora: ela aparece apenas uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterá-la. Sua Machine mantém apenas uma impressão digital de cada sessão, então uma cópia dos dados não dá acesso a nada.
