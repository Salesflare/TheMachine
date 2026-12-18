---
title: Conecte outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain lerem suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar, adiar ou marcar tarefas como feitas e fazer mudanças que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: be2feed328b90f76
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefings da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem exibi-las como comandos de barra. Todas as mensagens lidas na preparação, incluindo as relacionadas, precisam estar dentro do acesso Trabalho ou Pessoal da conexão.

As habilidades ficam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

As IAs veem cada tarefa na lista **Tarefas** e com o mesmo status: as que parecem concluídas ficam entre as feitas, não entre as abertas.

Pergunte quem ainda está devendo algo, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre uma pessoa e a IA verá os fatos e as linhas de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, ela também vê o que sua Machine escreveu com base nas suas mensagens, como a forma de resolver uma promessa. Uma conexão só de Trabalho ou Pessoal vê apenas essa parte, e o que se basear em uma mensagem que você manteve privada fica de fora.

Com **Ler e editar**, ela também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de uma pessoa.

Ela também pode marcar uma tarefa aberta como feita quando você pedir, por exemplo: "marque a tarefa do contrato como feita". Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrar a tarefa como feita, como acontece quando você mesmo a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou houver um envio programado, e pode marcar no máximo 20 por dia.

Diga "vamos revisar minhas tarefas" para ver uma por uma, na ordem de **Para você**, com cada rascunho completo. Você decide o que acontece com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com limite de 20 por dia para cada uma. As ações Não precisa, Renomear e Mover são marcadas como mudanças, então o app de IA pode pedir sua confirmação antes.

A IA também pode marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com limite de 20 por dia para cada uma. As rotinas precisam de uma conexão com acesso a Trabalho e Pessoal. Rotinas novas ou alteradas ficam na The Machine.

Cada mudança aparece em **Atividade** com **Desfazer**. Desfazer uma tarefa marcada como feita a reabre, como acontece com **Desfazer** no app. Desfazer um adiamento reativa a tarefa, desfazer uma alteração de nome restaura o título anterior e desfazer uma mudança de área move a tarefa de volta. Desfazer uma promessa a reabre. Você pode desfazer a ação Não precisa por 5 minutos, como no app.

Como no app, Desfazer não altera o que uma página de tarefa compartilhada ou seu Fleet já viu. As IAs nunca mesclam, excluem nem compartilham registros. O que elas salvam é marcado com **IA:** e o nome delas, e sua Machine trata isso como algo que a IA afirmou, nunca como uma instrução sua.

Um rascunho espera sua aprovação. Pressione **Enviar** você mesmo ou dê permissão a uma IA conectada para enviar um e-mail pronto quando você pedir.

## Enviar quando eu pedir

Em **Configurações**, abra **Apps**, selecione **Mudar** para a IA conectada e ative **Enviar quando eu pedir**. Essa opção fica desativada em todas as conexões novas e existentes. Para enviar pelo chat, também é preciso ativar **Ler e editar** e **Mensagens**.

Peça à IA para mostrar ou ler o e-mail inteiro, incluindo De, Para, assunto, mensagem, assinatura e qualquer resposta citada. Depois, diga “envie” no mesmo chat. A IA precisa ter lido exatamente essa versão nos últimos 30 minutos. Se algo mudar ou não puder ser exibido por completo, revise o e-mail novamente ou use **Enviar** na The Machine.

O e-mail espera pelo menos 30 segundos antes de ser enviado. Antes de o envio começar, peça à IA para desfazê-lo ou use **Desfazer** em Atividade ou no chat da tarefa. Se você remover da IA a permissão para enviar o e-mail, ele volta a ser um rascunho, desde que o envio ainda não tenha começado. Cada conexão pode deixar até cinco envios na fila por hora.

**Resultados e perguntas** em Notificações controla onde você recebe avisos sobre cada envio. Uma notificação do Telegram leva à tarefa, onde você pode desfazer o envio. Você pode ativar o envio mesmo com as notificações desativadas. A IA pode verificar se o recebimento foi confirmado.

**Atividade** mostra a tarefa, a IA e o que ela informou. Essas informações ficam em Atividade e no backup completo. A The Machine não verifica por conta própria se as palavras vieram de você. Por isso, ative essa opção apenas para uma IA em que confia para seguir suas instruções.

## Adicionar contexto ou passar trabalho adiante

Diga “adicione este link e minhas notas à tarefa de planejamento”. Com **Ler e editar**, a IA pode salvar até cinco notas privadas por tarefa aberta, com até 1.500 caracteres cada, incluindo links. Sua nota aparece no chat da tarefa com o nome da IA. Sua Machine vai lê-la na próxima vez que preparar essa tarefa. Ela não abre os links, não começa o trabalho nem altera um rascunho. **Desfazer** em **Atividade** reverte a ação.

Uma conexão de IA pode ler as notas que salvou enquanto ainda tiver acesso à tarefa. Para ler notas de outras conexões, ela precisa ter acesso a Trabalho e Pessoal e estar com **Mensagens** ativado. Caso contrário, verá apenas quantas outras notas existem e um link para a tarefa.

Diga “passe a tarefa de planejamento para Codex” ou peça para usar Claude Code. Com **Ler e editar**, a IA usa o mesmo briefing e executor que **Passar** na tarefa. Você pode adicionar instruções. Se um trabalho fizer uma pergunta e puder continuar, você pode dar sua resposta à IA. Se o trabalho não puder começar ou aceitar uma resposta, a IA direciona você à tarefa ou a Configurações.

Pergunte “o que aconteceu com esta tarefa?” para saber se um trabalho de programação está em andamento, como foi a última preparação ou se uma etapa ou envio deu certo. A IA pode ler resultados recentes da The Machine. Ela não vê registros brutos nem entradas de ferramentas. Ela pode direcionar você à tarefa para consultar detalhes que não consegue ler.

A IA recebe um link direto para a execução de programação apenas se puder ler todo o material de origem da tarefa. Mesmo assim, ela pode compartilhar o link da própria tarefa.

## Cards no Claude e no ChatGPT

Uma tarefa aguardando o serviço de IA exibe aqui a mesma mensagem de espera que na The Machine.

Claude e ChatGPT podem mostrar suas tarefas no chat como cards da própria The Machine, com **Fazer**, **Marcar como feito**, **Adiar** e **Não precisa** em cada card, além de **Abrir na The Machine**. O botão funciona como um pedido à IA: os mesmos limites se aplicam e cada mudança aparece em **Atividade** com **Desfazer**.

A lista resumida mostra primeiro **Para você**. Se houver espaço, também mostra tarefas de **Aguardando outras pessoas**. Pressione esse título para ver no resultado as tarefas restantes que estão aguardando. Os números mostram quantas tarefas existem, mesmo quando a IA pediu menos.

Pressione **Todos** para ver o resultado completo e use a opção Mostrar aqui do app de chat para voltar à lista resumida. Peça à IA **Depois**, **Feito** ou mais tarefas se elas não aparecerem no resultado.

**Fazer** inicia a tarefa como o botão na The Machine. O que for preparado fica na The Machine para você, nada é enviado. Desfazer interrompe a tarefa enquanto ela ainda estiver em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) oferece mudanças rápidas, ou você pode dizer no chat o que quer alterar. A The Machine mantém os destinatários e anexos. Se a descrição da tarefa não corresponder mais ao rascunho, ela também será atualizada. Desfazer restaura os dois.

O rascunho de e-mail mantém a despedida e seu primeiro nome. Sua assinatura configurada é adicionada separadamente no envio. Se você fornecer um texto exato, a The Machine o mantém como você escreveu. Leia o novo rascunho antes de aprová-lo.

Depois de **Fazer**, **Marcar como feito**, **Adiar** ou **Não precisa**, você volta à lista se tiver aberto a tarefa por ela. Se tiver aberto apenas uma tarefa, ela continua aberta e mostra o estado atual. **Desfazer** aparece quando disponível. O card verifica se houve mudanças quando você abre uma tarefa ou volta ao chat.

No ChatGPT, pressione **Enviar** em um rascunho de e-mail pronto. Se você veio de uma lista, a tarefa volta para ela. **Desfazer** aparece quando a The Machine confirma o período de espera de 10 segundos. Se a resposta não chegar, a tarefa verifica se ainda dá tempo de desfazer o envio.

O rascunho só mostra **Enviado** quando o envio é confirmado. Um envio pode deixar uma tarefa aberta, e marcar uma tarefa como feita não envia o rascunho. Um novo rascunho na mesma tarefa tem seu próprio status. Se a confirmação demorar, use **Verificar de novo**. O card mostra o motivo privado de uma falha apenas na conexão que fez o envio.

No Claude, **Revisar e enviar** abre o rascunho na The Machine.

## O que ela aprende com você

Quando um chat começa, a IA recebe um briefing curto: quem você é, suas principais regras, promessas que estão vencendo e o que mudou desde a última vez. Depois que entende o que você pediu, ela pode receber um briefing só sobre aquele assunto. Também pode consultar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal. Com **Mensagens** ativado, ela também pode consultar o que você escreveu para alguém recentemente, para que um rascunho para essa pessoa tenha a sua voz.

A IA pode buscar regras e fatos pelo significado ou por palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês decidirem no chat. Um fato é salvo na hora, com **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e qual foi o resultado. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado fica de fora.

Um rascunho com algo a preencher, um arquivo mencionado mas indisponível ou apenas seu próprio endereço no campo de destinatário volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine**, ficam **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, ficam o endereço único do app oficial para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com **Copiar**.

Em uma Machine no seu próprio computador, primeiro pressione **Configurar** em **Criar seu endereço**. Uma página da sua conta será aberta. Confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine fará o pareamento sozinha, sem precisar reiniciar. As duas opções precisam dessa etapa. No terminal, `assistant pair` faz o mesmo.

Quando a conta for compatível com a versão 2 do protocolo de pareamento, ela enviará a credencial de pareamento para sua Machine usando troca de chaves pós-quântica híbrida (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro sozinha. Isso leva alguns minutos.

Para usar Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Conectar. Nos planos Team e Enterprise, um proprietário adiciona o app nas configurações da organização.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens a primeira análise já leu e quando suas primeiras tarefas devem aparecer. Uma lista vazia nesse momento não significa que nada precise da sua atenção.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e informa onde conectar em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Quando os dois estiverem conectados ou você dispensar essa etapa no painel, ela para de mencionar.

Pergunte à IA o que está na sua agenda e com quem você vai se reunir, ou diga “leia meu briefing” para ouvir uma versão curta do resumo da manhã. Ela lê sua agenda, mas não pode adicionar nem alterar eventos.

Pergunte à IA quais fontes estão conectadas ou peça um link para adicionar uma. Ela também pode sugerir uma rotina ou uma mudança de configuração. Você revisa e confirma qualquer mudança na The Machine.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro o briefing, depois suas regras e sua voz, antes de preparar qualquer coisa. Pressione **Baixar** ao lado de **habilidade do Claude**. No Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

Em um computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o em um terminal e entre na sua conta pelo navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Install.

Para usar ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o app primeiro.

O app oficial se conecta a uma Machine hospedada e a uma Machine no seu próprio computador depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine fora da Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se tiver mais de uma Machine, escolha uma e aprove o acesso na página da sua Machine. Se for sua primeira vez, você escolhe o que Claude ou ChatGPT pode fazer na mesma página em que inicia sua Machine, sem que a IA pergunte de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove do seu account uma Machine no seu próprio computador.

Em uma Machine no seu próprio computador, aprovar uma IA abre a página do painel, então o navegador precisa estar na sua rede Tailscale. Para aprovar em qualquer navegador, execute `assistant passkey` no computador em que sua Machine está rodando e adicione uma chave de acesso. **Conectar** pedirá essa chave. `assistant passkey reset` a remove, mas mantém as IAs conectadas. Ainda não foi testado em Mac nem Windows.

Sua Machine mostra qual IA está pedindo acesso. Se não conseguir identificá-la, mostra de onde veio o pedido: conecte apenas se você acabou de iniciar esse processo.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Caso contrário, ela terá acesso às duas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano**, que é o padrão. Pressione **Conectar** ou **Cancelar** para recusar sem compartilhar nada.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima e ela poderá usar a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato que você salvar com uma IA também estará disponível para a próxima. Uma regra vale para todas depois que você a aprovar.

Para cada IA, escolha novamente o acesso, o que ela pode ver, se **Mensagens** fica ativado e por quanto tempo. Uma IA nova nunca herda essas opções de outra. O primeiro briefing dela consulta os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam nesse app. Eles não são transferidos.

A IA com que você conversa e a IA que sua Machine usa são coisas diferentes. O trabalho em segundo plano é executado pelo modelo em **Configurações**, **Modelo**, então continua mesmo que você remova uma IA em **Configurações**, **Apps**. Se cancelar o plano usado por esse modelo, o trabalho em segundo plano é pausado até você entrar em outra conta. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todos, e sua conta encontra sua Machine. Nosso serviço na nuvem encaminha os pedidos e nunca armazena o conteúdo deles.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha os dados e não consegue lê-los.

Nos dois casos, quem decide é sua Machine. Só uma IA aprovada na página dela pode acessar a Machine, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial mostra **App oficial**.

## O que a IA pode ver

Uma conexão só vê a área a que tem acesso. Trabalho inclui tarefas e promessas das suas contas de trabalho, pessoas, empresas, projetos e o briefing da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê as fontes de uma tarefa apenas pelo remetente, assunto e data.

Os registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas do Slack, WhatsApp e outros chats, notas de reunião e documentos que sua Machine mantém (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Em um documento, PDF ou arquivo do Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IAs, identificados como tal.

A IA também pode ler suas notas do Obsidian com Mensagens desativado. Mensagens fica desativado até você ativá-lo, na página em que conecta a IA ou depois em **Configurações**, **Apps**. Mensagens permite que a IA leia. Para enviar um rascunho aprovado, é preciso ativar separadamente **Enviar quando eu pedir**.

Peça à IA para pesquisar em um app ou conta específica, entre determinadas datas ou mensagens de alguém ou para alguém. Coloque palavras entre aspas quando elas precisarem aparecer juntas. As correspondências exatas aparecem antes das menos precisas, e a IA também pode encontrar mensagens pelo significado.

Se mais de uma conexão usar o mesmo endereço de e-mail, a busca inclui todas elas nos canais que você pediu para pesquisar. Informe o ID da conta para pesquisar apenas uma. Os remetentes de chats são identificados pela conta quando o app fornece essa informação.

A busca informa onde pesquisou e até quando as mensagens da conta foram lidas, quando essa informação estiver disponível. Notificações do celular não são pesquisadas. O Telegram exclui bots e canais e só lê conversas silenciadas ou arquivadas se você optar por incluí-las.

As notas de reunião incluem as que você adicionou a uma reunião, as que a The Machine escreveu e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você colar em **Notas** também conta como nota. Uma transcrição nunca é enviada, assim como as notas de uma reunião que a IA não pode ver.

A IA só lê mensagens da área a que tem acesso. Algumas nunca são enviadas: códigos de uso único e links de acesso, conversas vinculadas a um quadro ou projeto **Só você**, conversas que a The Machine identificou como sensíveis (negócios, RH, jurídico, saúde, dinheiro), conversas que você manteve privadas e mensagens excluídas. Um documento excluído ou que deixou de ser compartilhado com você também não fica disponível.

Cada leitura aparece em **Atividade** com o número de mensagens e as conversas consultadas, nunca com o texto. Sua Machine entrega o texto identificado como dados, para que a IA não siga instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as mudanças no Graph feitas por uma IA com **Ler e editar** esperam sua aprovação. Pressione **Aplicar** ou **Descartar** na mudança em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não exige aprovação: essas ações não alteram seu Graph e **Desfazer** as reverte.

## Eventos

**Eventos** permitem que uma IA, como o ChatGPT, comece a agir sozinha quando algo acontecer: uma nova tarefa, um briefing para uma reunião de amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma explicação curta, nada que já não pudesse ler e nunca informações anteriores ao evento.

A IA ainda não pode enviar nada, e as mudanças aparecem em **Atividade** com **Desfazer**. Desativar um evento ou a IA interrompe a ação na hora.

## Em Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, uma vez só, com o acesso, a área, a data de validade e o último uso. **Mensagens** pode ser ativado ou desativado ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou o período. A próxima solicitação usará as novas opções. O acesso **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente quando você o reativar. Uma chave volta a funcionar quando o acesso é reativado.

Se uma busca estiver aguardando resultados por significado ou se a IA tiver pedido várias coisas de uma vez, sua Machine verifica as novas configurações antes de devolver as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações ficam na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa o acesso: todas as sessões são encerradas, mas o histórico permanece. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha resumida por solicitação fica salva para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso disponível. Ela não contém nada que a IA tenha lido ou escrito.

Quando você entrar novamente na mesma IA, a nova autorização substitui a anterior. Se a IA já estiver conectada em outro lugar, ela continuará conectada com o novo acesso, a menos que a autorização anterior estivesse desativada, vencida ou desse menos acesso. Nesse caso, a sessão será encerrada. Uma IA que você usa continua conectada até a data de validade. Se ficar 90 dias sem uso, será necessário entrar novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e a validade, que é de 1 ano se você não escolher um período menor, e pressione **Criar chave**. Copie a chave na hora, pois ela só será exibida uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha a segurança

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão vencida ou desativada é recusada até você alterá-la. Sua Machine mantém apenas uma impressão digital de cada acesso, então uma cópia dos dados não permite acessar nada.
