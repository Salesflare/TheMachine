---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain lerem suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar tarefas, adiá-las, marcá-las como feitas e fazer mudanças que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: f4066746558db6a4
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefs da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens lidas na preparação, inclusive as relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem indisponíveis ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

Elas veem cada tarefa na lista **Tarefas** em que ela aparece, com o mesmo status: uma tarefa que parece feita fica junto das concluídas, não das abertas.

Pergunte quem ainda está devendo algo, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre uma pessoa e elas verão os fatos, as linhas de resumo que você escreveu e as promessas na página dessa pessoa.

Com **Mensagens** ativado, elas também veem o que sua Machine escreveu com base nas suas mensagens, como a forma como uma promessa foi resolvida. Uma conexão que tenha acesso apenas a Trabalho ou Pessoal vê somente essa parte. O que depender de uma mensagem que você manteve privada fica de fora.

Com **Ler e editar**, elas também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou acrescentar uma linha ao resumo de uma pessoa.

Elas também podem marcar uma tarefa aberta como feita quando você pedir, por exemplo: "marque a tarefa do contrato como feita". Funciona como **Marcar como feita** no app: uma página de tarefa compartilhada e seu Fleet também a veem como feita, assim como quando você mesmo a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. Elas não podem marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado, e podem fazer isso em no máximo 20 tarefas por dia.

Diga "vamos revisar minhas tarefas" para vê-las uma por uma, na ordem de **Para você**, com cada rascunho completo. Você decide o que acontece com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app e pode ser usada no máximo 20 vezes por dia. **Não precisa**, **Renomear** e **Mover** são marcadas como mudanças, então o app de IA pode pedir sua confirmação primeiro.

Elas também podem marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine e pode ser usada no máximo 20 vezes por dia. As rotinas precisam de uma conexão com acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada mudança aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita a reabre, como acontece com **Desfazer** no app. Desfazer um adiamento traz a tarefa de volta, desfazer uma renomeação restaura o título anterior e desfazer uma movimentação a leva de volta. Desfazer uma promessa a reabre. **Não precisa** pode ser desfeito por 5 minutos, como no app.

Assim como no app, **Desfazer** não apaga o que uma página de tarefa compartilhada ou seu Fleet já viu. Elas nunca mesclam, excluem ou compartilham registros. O que salvam vem marcado com **IA:** e o nome delas, e sua Machine trata isso como uma afirmação delas, nunca como uma instrução sua.

Um rascunho fica esperando até você ler e pressionar Enviar. Uma IA conectada nunca envia uma mensagem nem faz o trabalho de uma tarefa por você.

## Cards no Claude e no ChatGPT

Claude e ChatGPT podem mostrar suas tarefas no chat como cards da The Machine, com **Fazer**, **Marcar como feita**, **Adiar**, **Não precisa** e **Abrir na The Machine** em cada card. Um botão faz o mesmo que pedir à IA: valem os mesmos limites, e cada mudança aparece em **Atividade**, com **Desfazer**.

A lista resumida mostra **Para você** primeiro. Se houver espaço, também mostra tarefas de **Aguardando outras pessoas**. Pressione esse título para exibir no resultado as tarefas pendentes que faltarem. As contagens mostram quantas tarefas existem, mesmo quando a IA pediu menos.

Pressione **Todos** para ver o resultado completo e depois use a opção Mostrar aqui do app de chat para voltar à lista resumida. Peça à IA **Depois**, **Feito** ou mais tarefas se elas não aparecerem no resultado.

**Fazer** inicia a tarefa como o botão na The Machine. O que ela preparar fica esperando por você na The Machine. Nada é enviado. **Desfazer** interrompe a tarefa enquanto ela ainda está em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) oferece opções de ajustes rápidos. Você também pode dizer no chat o que quer mudar. A The Machine reescreve apenas o texto do rascunho e mostra a nova versão. Ela mantém os destinatários e os anexos, e você ainda precisa pressionar Enviar. **Desfazer** restaura o rascunho anterior.

Depois de **Fazer**, **Marcar como feita**, **Adiar** ou **Não precisa**, você volta à lista se abriu a tarefa por ela. Se abriu uma tarefa diretamente, ela continua aberta e mostra o status atual. **Desfazer** aparece quando estiver disponível. O card verifica se houve mudanças quando você abre uma tarefa ou volta ao chat.

No ChatGPT, pressione **Enviar** em um e-mail pronto. A tarefa volta à lista se você tiver vindo dela. **Desfazer** aparece quando a The Machine confirma a espera de 10 segundos. Se a resposta não chegar, a tarefa verifica se ainda dá tempo de desfazer.

A tarefa só mostra **Enviado** quando o envio é confirmado. Se demorar para saber o resultado, use **Verificar de novo**. Se o e-mail não tiver sido enviado, a tarefa informa o motivo para um envio feito por essa conexão. No Claude, **Revisar e enviar** abre o rascunho na The Machine. A própria IA não pode enviar.

## O que ela aprende com você

Quando um chat começa, a IA recebe um brief curto: quem você é, suas principais regras, promessas com prazo próximo e o que mudou desde a última vez. Depois de entender o que você pediu, ela pode consultar um brief só sobre esse assunto. Também pode buscar regras e fatos relevantes em **Aprendizado** e consultar seu jeito de escrever em cada canal. Com **Mensagens** ativado, ela também pode consultar o que você escreveu recentemente para alguém, para que um rascunho para essa pessoa soe como você.

A IA pode buscar regras e fatos pelo significado ou por palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que você decidir no chat. Um fato é salvo na hora, com **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

Ela também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e qual foi o resultado. Com **Mensagens** ativado, pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado fica de fora.

Um rascunho com algo que ainda precisa ser preenchido, um arquivo mencionado que não está anexado ou apenas o seu próprio endereço como destinatário volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você receberá apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Em **Os apps da The Machine**, você encontra **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, ficam o endereço único do app oficial para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, ambos com a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta: confira se o código é o mesmo, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem precisar reiniciar. As duas formas exigem essa etapa. No terminal, `assistant pair` faz o mesmo.

Quando a conta for compatível com a versão 2 do protocolo de pareamento, ela enviará a credencial de pareamento para sua Machine usando troca de chaves pós-quântica híbrida (X25519 + ML-KEM-768). O pareamento continua funcionando com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para usar o Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, uma pessoa proprietária adiciona o app em Organization settings.

Sua Machine acabou de iniciar? Pergunte à IA como está o andamento. Ela informa o que está conectado, quantas mensagens a primeira análise já leu e quando suas primeiras tarefas devem aparecer. Se a lista estiver vazia nesse momento, isso não significa que ainda não haja nada que precise da sua atenção.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e sabe onde você pode conectá-lo em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Assim que os dois estiverem conectados, ou você dispensar essa etapa no painel, ela para de mencionar o assunto.

Pergunte à IA o que está na sua agenda e com quem você vai se reunir, ou diga "leia meu brief" para ouvir uma versão curta do resumo da manhã. Ela lê seu calendário, mas não pode adicionar nem alterar eventos.

Pergunte à IA quais fontes estão conectadas ou peça um link para adicionar uma. Ela também pode sugerir uma rotina ou mudança nas configurações. Você revisa e confirma qualquer mudança na The Machine.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro o brief, depois suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude** e, no Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

Em um computador, abra **Claude Code, Codex, VS Code**. Para usar Claude Code ou Codex, copie o comando, execute-o no terminal e entre na sua conta pelo navegador. Para usar o VS Code, pressione **Adicionar no VS Code** e depois Install.

Para usar o ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o app primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede para você entrar com sua conta da The Machine. Se tiver mais de uma Machine, escolha uma e depois aprove o acesso na página da sua Machine. É sua primeira vez? Na mesma página em que você inicia sua Machine, escolha o que Claude ou ChatGPT podem fazer. Essa pergunta não aparece de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove da sua conta uma Machine que esteja no seu próprio computador.

Em uma Machine no seu próprio computador, ao aprovar uma IA, a página do painel é aberta. Por isso, o navegador precisa estar na sua rede Tailscale. Para aprovar em qualquer navegador, execute `assistant passkey` no computador em que sua Machine está rodando e adicione uma chave de acesso. **Conectar** pedirá essa chave. `assistant passkey reset` remove a chave, mas mantém as IAs conectadas. Ainda não foi testado em Mac nem no Windows.

Sua Machine mostra qual IA está pedindo acesso. Se não conseguir identificá-la, mostra a origem da solicitação: só conecte se você acabou de iniciar esse processo.

Escolha o que ela pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Caso contrário, ela verá as duas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (o padrão). Pressione **Conectar** ou **Cancelar** para recusar sem compartilhar nada.

## Trocar de IA ou adicionar outra

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima e ela usará a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato que você salvar com uma IA estará disponível para a próxima. Uma regra vale para todas depois que você a aprovar.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca herda essas configurações de outra. O primeiro brief dela considera os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam nesses apps. Eles não são transferidos.

A IA com que você conversa e a IA que sua Machine usa são coisas diferentes. O trabalho em segundo plano usa o modelo em **Configurações**, **Modelo**, então continua mesmo que você remova uma IA em **Configurações**, **Apps**. Se você cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outra conta. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todo mundo, e sua conta encontra sua Machine. Nosso serviço na nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. O serviço na nuvem apenas encaminha o conteúdo e não consegue lê-lo.

De qualquer forma, sua Machine decide. Só uma IA aprovada na página dela consegue entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece como **App oficial**.

## O que ela vê

Uma conexão só vê a área a que tem acesso. Trabalho inclui tarefas e promessas das suas contas de trabalho, pessoas, empresas e projetos de trabalho, além do brief da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA só vê o remetente, o assunto e a data das fontes de uma tarefa.

Os registros do Graph da equipe dos seus colegas nunca são enviados a uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, chats do Slack, WhatsApp e outros apps, suas notas de reunião e os documentos que sua Machine mantém (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

No caso de um documento ou de um PDF ou arquivo do Office anexado a um e-mail, ela recebe as partes que respondem à pergunta, com indicação da página, do título, das células ou do slide de onde vieram. Ela também encontra resultados anteriores de IA, marcados como tal.

Suas notas do Obsidian também podem ser lidas com **Mensagens** desativado. **Mensagens** fica desativado até você ativá-lo, na página de conexão ou depois em **Configurações**, **Apps**. A IA só lê: nunca envia, exclui ou marca nada.

A IA pode encontrar uma mensagem pelo significado, mesmo que a busca use outras palavras. Ela pesquisa por palavras-chave quando a busca por significado não está disponível ou demora demais.

As notas de reunião incluem as que você adicionou a uma reunião, as que a The Machine escreveu e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você colar em **Notas** também conta como nota. Uma transcrição nunca é enviada, assim como as notas de uma reunião que a IA talvez não possa ver.

A IA só lê mensagens da área a que tem acesso. Algumas nunca são compartilhadas: códigos de uso único e links de acesso; conversas vinculadas a um quadro ou projeto **Só você**; conversas que a The Machine identificou como sensíveis (negócios, RH, questões jurídicas, saúde e dinheiro); conversas que você manteve privadas; e mensagens excluídas. Um documento excluído ou que deixou de ser compartilhado com você também não fica disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas, nunca o texto. Sua Machine entrega o texto marcado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto **Mensagens** estiver ativado, as mudanças no Graph feitas por uma IA com **Ler e editar** ficam esperando sua aprovação. Pressione **Aplicar** ou **Descartar** na mudança em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não precisa de aprovação: essas ações não alteram seu Graph e **Desfazer** as reverte.

## Eventos

**Eventos** permitem que uma IA, como o ChatGPT, comece a trabalhar automaticamente quando algo acontece: uma nova tarefa, um briefing para uma reunião amanhã ou uma promessa com vencimento amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação do motivo, nada que ela já não pudesse ler e nunca informações anteriores ao evento.

Ela continua sem poder enviar nada, e as mudanças aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a IA interrompe tudo na hora.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, uma vez, junto com o acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou a duração. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA terá que entrar novamente quando você reativá-lo. Uma chave volta a funcionar assim que o acesso é reativado.

Se houver uma busca aguardando resultados por significado ou se a IA tiver pedido várias coisas ao mesmo tempo, sua Machine verifica as novas configurações antes de devolver as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas de acordo com as novas configurações ficam na sua Machine.

**Atividade** mostra todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico continua. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha resumida de cada solicitação fica para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso disponível. Ela não contém nada que a IA tenha lido ou escrito.

Quando você entra de novo na mesma IA, a nova aprovação substitui a anterior. Se essa IA já estava conectada, continua conectada com o novo acesso, a menos que o acesso anterior estivesse desativado, expirado ou fosse mais restrito. Nesse caso, a sessão é encerrada. Uma IA que você usa continua conectada até a data de término. Se ficar 90 dias sem uso, ela pedirá para você entrar novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e a duração (1 ano, a menos que escolha um período menor) e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha a segurança

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterá-la. Sua Machine mantém apenas uma impressão digital de cada sessão, então uma cópia dos dados não dá acesso a nada.
