---
title: Conectar outras IAs
area: connections
summary: Permita que Claude, ChatGPT, Cursor, Codex ou GBrain leiam suas tarefas e seu Graph. Com Ler e editar, elas também podem adicionar tarefas, adiá-las, marcá-las como feitas e fazer mudanças que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 701c4279b6e4eaa1
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefings da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens lidas durante a preparação, incluindo as relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem indisponíveis ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

As IAs veem cada tarefa na mesma lista de **Tarefas** em que ela aparece, com o mesmo status: uma tarefa que parece feita fica junto das feitas, não das abertas.

Pergunte quem ainda está devendo algo, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre uma pessoa para ver os fatos, as linhas de resumo que você escreveu e as promessas na página dessa pessoa.

Com **Mensagens** ativado, elas também veem o que sua Machine escreveu com base nas suas mensagens, como a forma como uma promessa foi cumprida. Uma conexão que acessa apenas Trabalho ou Pessoal vê só essa parte. O que estiver baseado em uma mensagem que você manteve privada não aparece.

Com **Ler e editar**, elas também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou incluir uma linha no resumo de alguém.

Se você pedir, elas também podem marcar uma tarefa aberta como feita, por exemplo: "marque como feita a tarefa do contrato". Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrar a tarefa como feita, assim como quando você mesmo a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. Elas não podem marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio programado. O limite é de 20 por dia.

Diga "vamos revisar minhas tarefas" para ver uma por uma, na ordem de **Para você**, com cada rascunho completo. Você decide o que fazer com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com um limite de 20 por dia para cada uma. As ações Não precisa, Renomear e Mover são marcadas como mudanças, então o app de IA pode pedir sua confirmação antes.

Elas também podem marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com um limite de 20 por dia para cada uma. As rotinas exigem uma conexão com acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada mudança aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita reabre a tarefa, como acontece com **Desfazer** no app. Desfazer um adiamento restaura a tarefa, desfazer uma renomeação restaura o título anterior e desfazer uma movimentação devolve a tarefa ao lugar de onde veio. Desfazer uma promessa a reabre. A opção Desfazer fica disponível por 5 minutos para Não precisa, como no app.

Como no app, Desfazer não altera o que uma página de tarefa compartilhada ou seu Fleet já viu. As IAs nunca mesclam, excluem ou compartilham registros. O que elas salvam vem marcado como **IA:** com o nome da IA, e sua Machine trata isso como uma informação fornecida por ela, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia uma mensagem nem faz o trabalho de uma tarefa por você.

## Cards no Claude e no ChatGPT

Claude e ChatGPT podem mostrar suas tarefas no chat em cards próprios da The Machine, com as opções **Fazer**, **Marcar como feito**, **Adiar** e **Não precisa** em cada card, além de **Abrir na The Machine**. Um botão faz o mesmo que pedir à IA: vale o mesmo limite, e cada mudança aparece em **Atividade**, com **Desfazer**.

A lista curta mostra **Para você** primeiro. Se houver espaço, também mostra tarefas de **Aguardando outras pessoas**. Pressione esse título para ver no resultado as tarefas restantes que estão aguardando. As contagens mostram quantas tarefas há, mesmo quando a IA pediu menos.

Pressione **Todos** para ver o resultado completo e use a opção Mostrar aqui do app de chat para voltar à lista curta. Peça à IA **Depois**, **Feito** ou mais tarefas se elas não aparecerem no resultado.

**Fazer** inicia a tarefa, como o botão na The Machine. O que ela preparar fica aguardando por você na The Machine. Nada é enviado. **Desfazer** interrompe a tarefa enquanto ela ainda estiver em andamento.

Em um rascunho de e-mail pronto para revisar, **Pedir mudanças** (em Mais) oferece opções rápidas. Você também pode dizer no chat o que quer mudar. A The Machine mantém os destinatários e os anexos. Se a descrição da tarefa não corresponder mais ao rascunho, ela também será atualizada. **Desfazer** restaura os dois.

O rascunho de e-mail mantém a despedida e seu primeiro nome. Sua assinatura configurada é adicionada separadamente quando o e-mail é enviado. Se você fornecer um texto exato, a The Machine o mantém como foi escrito. Você ainda precisa ler o novo rascunho e pressionar Enviar.

Depois de **Fazer**, **Marcar como feito**, **Adiar** ou **Não precisa**, você volta à lista se tiver aberto a tarefa por lá. Se tiver aberto apenas uma tarefa, ela continua aberta e mostra o status atual. **Desfazer** aparece quando estiver disponível. O card verifica se houve mudanças quando você abre uma tarefa ou volta ao chat.

No ChatGPT, pressione **Enviar** em um rascunho de e-mail pronto. Se você tiver vindo de uma lista, a tarefa volta para ela. **Desfazer** aparece quando a The Machine confirma a espera de 10 segundos. Se a resposta não chegar, a tarefa verifica se ainda dá tempo de desfazer.

O rascunho só mostra **Enviado** quando o envio é confirmado. Um envio pode deixar uma tarefa aberta, e marcar uma tarefa como feita não envia o rascunho. Um novo rascunho na mesma tarefa tem seu próprio status. Se a confirmação demorar, use **Verificar de novo**. O card informa o motivo de uma falha de forma privada apenas na conexão que enviou o e-mail.

No Claude, **Revisar e enviar** abre o rascunho na The Machine. A própria IA não pode enviar.

## O que a IA aprende com você

Quando um chat começa, a IA recebe um breve resumo: quem você é, suas principais regras, promessas que estão para vencer e o que mudou desde a última vez. Depois que souber o que você pediu, ela pode receber um resumo apenas sobre esse assunto. Também pode consultar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal. Com **Mensagens** ativado, ela também pode consultar o que você escreveu para alguém recentemente, para que um rascunho para essa pessoa soe como você.

A IA pode procurar regras e fatos pelo significado ou por palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês resolverem no chat. Um fato é salvo na hora, e aparece com **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica aguardando em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado não aparece.

Um rascunho com algum campo ainda por preencher, um arquivo mencionado mas ausente ou apenas seu próprio endereço volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conectar uma IA

Abra **Configurações** e **Apps**. Abaixo de **Os apps da The Machine**, aparecem **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, estão o endereço único do app oficial para cada Machine, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, primeiro pressione **Configurar**, abaixo de **Criar seu endereço**. Uma página da sua conta será aberta: confira se o código é o mesmo, confirme e escolha um nome. Sua Machine faz o pareamento sozinha, sem reiniciar. As duas formas exigem essa etapa. Em um terminal, `assistant pair` faz o mesmo.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para usar o Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, uma pessoa proprietária precisa adicioná-lo em Organization settings.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens a primeira análise já leu e por volta de quando suas primeiras tarefas estarão disponíveis. Se a lista ainda estiver vazia, isso não significa que nada precise da sua atenção.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e informa onde fazer a conexão em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Quando os dois estiverem conectados, ou quando você dispensar essa etapa no painel, ela para de mencionar o assunto.

Pergunte à IA o que está na sua agenda e com quem você vai se encontrar, ou diga "leia meu resumo" para ouvir uma versão curta do resumo da manhã. Ela lê seu calendário, mas não pode adicionar nem alterar eventos.

Pergunte à IA quais fontes estão conectadas ou peça um link para adicionar uma. Ela também pode sugerir uma rotina ou uma mudança nas configurações. Você revisa e confirma qualquer mudança na The Machine.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro o resumo, depois suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. No Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

No computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o em um terminal e entre na sua conta pelo navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Install.

Para usar o ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o app primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre na sua conta da The Machine. Se tiver mais de uma Machine, escolha uma e aprove o acesso na página da própria Machine. É sua primeira vez? Na mesma página em que você inicia sua Machine, escolha o que Claude ou ChatGPT pode fazer. A IA não perguntará de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, na parte inferior de **Configurações**, em **Conta**, remove uma Machine do seu próprio computador da sua conta.

Em uma Machine no seu próprio computador, ao aprovar uma IA, a página do painel é aberta. Por isso, o navegador precisa estar na sua rede Tailscale. Para aprovar usando qualquer navegador, execute `assistant passkey` no computador em que sua Machine está rodando e adicione uma chave de acesso. Depois, **Conectar** solicitará essa chave. `assistant passkey reset` remove a chave. As IAs conectadas continuam conectadas. Ainda não foi testado em Mac nem Windows.

Sua Machine mostra qual IA está pedindo acesso. Se não conseguir identificá-la, mostra de onde veio a solicitação. Conecte apenas se você tiver acabado de iniciar a solicitação.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Caso contrário, ela terá acesso às duas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (o padrão). Pressione **Conectar** ou **Cancelar** para recusar sem compartilhar nada.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como descrito acima e ela usará a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato salvo por uma IA estará disponível para a próxima. Uma regra vale para todas depois que você aprová-la.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma nova IA não herda essas configurações de outra. O primeiro resumo dela considera os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam nesse app. Eles não são transferidos.

A IA com quem você conversa e a IA que sua Machine executa são coisas diferentes. O trabalho em segundo plano usa o modelo em **Configurações**, **Modelo**, então continua mesmo que você remova uma IA em **Configurações**, **Apps**. Se cancelar o plano usado pelo modelo, o trabalho em segundo plano será pausado até você entrar em outra conta. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todo mundo, e sua conta encontra sua Machine. Nosso serviço na nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha as solicitações e não consegue lê-las.

Nos dois casos, sua Machine decide. Só uma IA que você aprovou na página dela pode entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece com o rótulo **App oficial**.

## O que a IA pode ver

Uma conexão vê apenas a área a que tem acesso. Trabalho inclui tarefas e promessas das suas contas de trabalho, pessoas, empresas e projetos de trabalho, além do resumo da equipe do seu Fleet de Trabalho. Pessoal inclui todo o restante. O texto das mensagens continua na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê as fontes de uma tarefa apenas pelo remetente, assunto e data.

Os registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas no Slack, WhatsApp e outros chats, suas notas de reunião e os documentos que sua Machine guarda (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Em um documento ou em um PDF ou arquivo do Office anexado a um e-mail, a IA recebe os trechos que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IA, identificados como tal.

A IA também pode ler suas notas do Obsidian com Mensagens desativado. Mensagens fica desativado até você ativá-lo, na página em que conecta a IA ou depois em **Configurações**, **Apps**. A IA só pode ler: nunca envia, exclui ou marca nada.

A IA pode encontrar uma mensagem pelo significado, mesmo que a busca use outras palavras. Ela busca por palavras-chave quando a busca por significado não está disponível ou demora demais.

As notas de reunião incluem as que você adicionou a uma reunião, as que a The Machine escreveu e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você adicionar em **Notas** também conta como nota. Uma transcrição nunca é enviada, nem as notas de uma reunião que a IA não pode ver.

A IA lê apenas as mensagens da área a que tem acesso. Algumas mensagens nunca são enviadas: códigos de uso único e links de login; conversas vinculadas a um quadro ou projeto **Só você**; conversas que a The Machine considerou confidenciais (negócios, RH, jurídico, saúde ou dinheiro); conversas que você manteve privadas; e mensagens excluídas. Um documento excluído ou que não esteja mais compartilhado com você também deixa de estar disponível.

Cada leitura aparece em **Atividade** com a quantidade de mensagens e as conversas acessadas, nunca com o texto. Sua Machine entrega o texto identificado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as mudanças no Graph feitas por uma IA com **Ler e editar** ficam aguardando sua aprovação. Pressione **Aplicar** ou **Descartar** na mudança em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não fica aguardando: não muda nada no seu Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permitem que uma IA como o ChatGPT comece a trabalhar sozinha quando algo acontece: uma nova tarefa, o resumo de uma reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação do motivo, nada que já não pudesse ler e nunca informações anteriores ao evento.

A IA continua sem poder enviar nada, e as mudanças aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a IA a interrompe na hora.

## Em Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, uma única vez, com seu acesso, área, data de término e último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou por quanto tempo ele dura. A próxima solicitação já usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente quando você reativá-lo. Uma chave volta a funcionar quando o acesso é reativado.

Se uma busca estiver aguardando resultados por significado ou se a IA tiver pedido várias coisas ao mesmo tempo, sua Machine verifica as novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações continuam na sua Machine.

**Atividade** mostra todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico continua. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha resumida de cada solicitação fica guardada para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso concedido. Ela não inclui nada que a IA tenha lido ou escrito.

Quando você entrar novamente na mesma IA, a nova aprovação substitui a anterior. Se a IA já estiver conectada, continuará conectada com o novo acesso, a menos que a aprovação anterior estivesse desativada, vencida ou permitisse menos acesso. Nesse caso, a sessão será encerrada. Uma IA que você usa continua conectada até a data de término. Se ficar 90 dias sem uso, ela pedirá que você entre novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e por quanto tempo ela será válida (1 ano, a menos que você escolha um prazo menor) e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão vencida ou desativada é recusada até você mudar as configurações. Sua Machine guarda apenas uma impressão digital de cada sessão, então uma cópia dos dados não dá acesso a nada.
