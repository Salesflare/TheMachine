---
title: Conectar outras IAs
area: connections
summary: Permita que Claude, ChatGPT, Cursor, Codex ou GBrain leiam suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar, adiar ou marcar tarefas como feitas e fazer mudanças que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 70190d8851e51543
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, informes da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts do MCP também podem exibi-las como comandos de barra. Todas as mensagens que a preparação leu, inclusive as relacionadas, precisam estar dentro do acesso Trabalho ou Pessoal da conexão.

As habilidades ficam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se o tópico dela estiver vinculado a um projeto **Só você**.

A IA vê cada tarefa na lista **Tarefas** em que ela aparece, com o mesmo status: uma tarefa que parece feita aparece junto das feitas, não das abertas.

Pergunte quem ainda está devendo algo a você, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre alguém e a IA verá os fatos e as linhas de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, a IA também vê o que sua Machine escreveu com base nas suas mensagens, como a forma como uma promessa foi resolvida. Uma conexão que tenha acesso apenas a Trabalho ou Pessoal vê somente essa parte, e tudo que estiver relacionado a uma mensagem que você manteve privada fica de fora.

Com **Ler e editar**, a IA também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de uma pessoa.

A IA também pode marcar uma tarefa aberta como feita quando você pedir, por exemplo: “marque a tarefa do contrato como feita”. Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrar a tarefa como feita, assim como quando você a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado, e pode marcar no máximo 20 por dia.

Diga “vamos revisar minhas tarefas” para analisá-las uma por uma, na ordem de **Para você**, com cada rascunho completo. Você decide o que acontece com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: “adie a tarefa da fatura até segunda-feira”. Cada ação funciona como o botão correspondente no app, até 20 vezes por dia. **Não precisa**, **Renomear** e **Mover** aparecem como mudanças, para que seu app de IA possa pedir sua confirmação antes.

A IA também pode marcar uma promessa como feita ou como não necessária, mudar a data dela, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, até 20 vezes por dia. Rotinas exigem uma conexão com acesso a Trabalho e Pessoal. Rotinas novas ou alteradas ficam na The Machine.

Cada mudança aparece em **Atividade**, com **Desfazer**. Ao desfazer uma tarefa marcada como feita, ela volta a ficar aberta, como acontece ao usar **Desfazer** no app. Desfazer uma tarefa adiada faz com que ela volte; desfazer uma renomeação restaura o título anterior; e desfazer uma mudança de área a move de volta. Desfazer uma promessa faz com que ela volte a ficar aberta. **Não precisa** pode ser desfeito por 5 minutos, assim como no app.

Assim como no app, **Desfazer** não apaga o que uma página de tarefa compartilhada ou seu Fleet já viu. A IA nunca combina, exclui ou compartilha registros. O que ela salva aparece como **IA:**, com o nome dela, e sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho espera sua aprovação. Pressione **Enviar** ou permita que uma IA conectada envie um e-mail pronto quando você pedir.

## Enviar quando eu pedir

Em **Configurações**, abra **Apps**, pressione **Mudar** para a IA conectada e ative **Enviar quando eu pedir**. Essa opção fica desativada em todas as conexões novas e existentes. Para enviar pelo chat, também é preciso ativar **Ler e editar** e **Mensagens**.

Peça à IA para mostrar ou ler o e-mail completo, incluindo De, Para, assunto, mensagem, assinatura e qualquer resposta citada. Depois, diga “envie” no mesmo chat. A IA precisa ter lido exatamente essa versão nos últimos 30 minutos. Se algo mudar ou não puder ser mostrado por inteiro, revise de novo ou use **Enviar** na The Machine.

Se sua Machine já respondeu a esse e-mail exato, usando a mesma conta e os mesmos destinatários, a IA pode informar quando isso aconteceu e criar um link para a tarefa anterior, se puder lê-la. Você ainda pode enviar um follow-up.

O e-mail aguarda pelo menos 30 segundos. Antes do início do envio, peça à IA para desfazê-lo ou use **Desfazer** em Atividade ou no chat da tarefa. Se você retirar o acesso da IA para enviar o e-mail, ele volta a ser um rascunho, desde que o envio ainda não tenha começado. Cada conexão pode deixar até cinco envios na fila por hora.

**Resultados e perguntas**, em Notificações, controla onde você recebe avisos sobre cada envio. Uma notificação do Telegram inclui um link para a tarefa, onde você pode desfazer o envio. Você pode ativar o envio mesmo com as notificações desativadas. A IA pode verificar se o envio foi confirmado.

**Atividade** mostra a tarefa, a IA e o que ela informou. Esse texto fica em Atividade e no backup completo. A The Machine não verifica por conta própria se o texto veio de você, então só ative essa opção para uma IA em que confia para seguir suas instruções.

## Adicionar contexto ou passar trabalho adiante

Diga “adicione este link e minhas notas à tarefa de planejamento”. Com **Ler e editar**, a IA pode salvar até cinco notas privadas por tarefa aberta, com até 1.500 caracteres cada, incluindo links. Sua nota aparece no chat da tarefa com o nome da IA. Na próxima vez que preparar essa tarefa, a The Machine vai lê-la. A nota não abre os links, inicia o trabalho nem altera um rascunho. **Desfazer**, em **Atividade**, desfaz essa ação.

Uma conexão de IA pode ler as notas que salvou enquanto ainda tiver acesso à tarefa. Para ler notas de outras conexões, ela precisa ter acesso a Trabalho e Pessoal e **Mensagens** ativado. Caso contrário, verá apenas quantas outras notas existem e um link para a tarefa.

Diga “passe a tarefa de planejamento para Codex” ou peça para usar Claude Code. Com **Ler e editar**, a IA usa o mesmo resumo e executor de **Passar** na tarefa. Você pode adicionar instruções. Se um trabalho fizer uma pergunta e puder continuar, você pode dar sua resposta à IA. Se o trabalho não puder começar ou receber uma resposta, a IA vai direcionar você à tarefa ou às Configurações.

Pergunte “o que aconteceu com esta tarefa?” para saber se um trabalho de programação está em andamento, como foi a última preparação ou se uma etapa ou envio deu certo. A IA pode ler resultados recentes da The Machine. Ela não vê registros brutos nem entradas de ferramentas. Talvez direcione você à tarefa para ver detalhes que não consegue ler.

A IA só recebe um link direto para a execução de programação se puder ler todo o material de origem da tarefa. Ainda assim, ela pode criar um link para a própria tarefa.

## Cards no Claude e no ChatGPT

Uma tarefa aguardando o serviço de IA dela mostra a mesma mensagem de espera aqui e na The Machine.

Claude e ChatGPT podem mostrar suas tarefas como cards próprios da The Machine no chat, cada um com **Fazer**, **Marcar como feito**, **Adiar**, **Não precisa** e **Abrir na The Machine**. Um botão faz o mesmo que pedir à IA: aplica os mesmos limites, e cada mudança aparece em **Atividade**, com **Desfazer**.

A lista resumida mostra **Para você** primeiro. Se houver espaço, também mostra tarefas de **Aguardando outras pessoas**. Pressione esse título para exibir no resultado as demais tarefas aguardando. Os números mostram quantas tarefas existem, mesmo que a IA tenha pedido menos.

Pressione **Todos** para ver o resultado completo e use a opção Mostrar aqui do seu app de chat para voltar à lista resumida. Peça à IA **Depois**, **Feito** ou mais tarefas se elas não aparecerem no resultado.

**Fazer** inicia a tarefa, assim como o botão na The Machine. O que for preparado fica aguardando você na The Machine. Nada é enviado. **Desfazer** interrompe a tarefa enquanto ela ainda estiver em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças**, em Mais, oferece mudanças rápidas. Você também pode dizer no chat o que quer alterar. A The Machine mantém os destinatários e anexos. Se a descrição da tarefa não corresponder mais ao rascunho, ela também será atualizada. **Desfazer** restaura os dois.

O rascunho do e-mail mantém a despedida e seu primeiro nome. Sua assinatura configurada é adicionada separadamente no envio. Se você fornecer o texto exato, a The Machine o mantém como foi escrito. Leia o novo rascunho antes de aprová-lo.

Depois de **Fazer**, **Marcar como feito**, **Adiar** ou **Não precisa**, você volta à lista se tiver aberto a tarefa por lá. Se tiver aberto apenas uma tarefa, ela continua aberta e mostra o status atual. **Desfazer** aparece quando está disponível. O card verifica se houve mudanças quando você abre uma tarefa ou volta ao chat.

No ChatGPT, pressione **Enviar** para enviar um e-mail pronto. Se você veio de uma lista, a tarefa volta para ela. **Desfazer** aparece quando a The Machine confirma a espera de 10 segundos. Se a resposta não chegar, a tarefa verifica se ainda é possível desfazer o envio.

O rascunho só mostra **Enviado** depois que o envio é confirmado. Um envio pode deixar uma tarefa aberta, e marcar uma tarefa como feita não envia o rascunho dela. Um novo rascunho na mesma tarefa tem seu próprio status. Se a confirmação demorar, use **Verificar de novo**. O card só informa o motivo privado de uma falha na conexão que enviou o e-mail.

No Claude, **Revisar e enviar** abre o rascunho na The Machine.

## O que a IA aprende com você

Quando um chat começa, a IA recebe um resumo breve: quem você é, suas principais regras, promessas com vencimento próximo e o que mudou desde a última vez que ela acessou sua Machine. Depois de entender o que você pediu, ela pode receber um resumo apenas sobre aquele assunto. Também pode consultar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal. Com **Mensagens** ativado, ela também pode ver o que você escreveu a alguém recentemente, para que um rascunho para essa pessoa soe como você.

A IA pode encontrar regras e fatos por significado ou por palavras exatas, inclusive termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês decidirem no chat. Um fato é salvo na hora, e pode ser desfeito em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda a forma como você escreve.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e qual foi o resultado. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado fica de fora.

Um rascunho com algo a preencher, um arquivo mencionado que não está disponível ou apenas seu próprio endereço de e-mail volta para a IA fazer correções. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine**, aparecem **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, você encontra o endereço do app oficial, `https://mcp.themachine.computer/mcp`, que é o mesmo para todas as Machines, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta: confira se o código exibido é o mesmo, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem reiniciar. As duas formas exigem isso. Em um terminal, `assistant pair` faz o mesmo.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca de chaves pós-quântica híbrida (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para usar Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, alguém com perfil de proprietário adiciona o app em Organization settings.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens a primeira análise já leu e mais ou menos quando suas primeiras tarefas estarão disponíveis. Se a lista estiver vazia, isso não significa que você ainda não tenha tarefas.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e informa onde conectá-lo, em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Quando os dois estiverem conectados ou você dispensar essa etapa no painel, ela para de mencionar o assunto.

Pergunte à IA o que está na sua agenda e com quem você vai se reunir, ou diga “leia meu resumo” para ouvir uma versão breve do resumo da manhã. A IA lê seu calendário, mas não pode adicionar nem alterar eventos.

Peça à IA para informar quais fontes estão conectadas ou enviar um link para adicionar uma. Ela também pode sugerir uma rotina ou mudança de configuração. Você revisa e confirma qualquer mudança na The Machine.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro o resumo, depois suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. Depois, no Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e, em seguida, Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

No computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o em um terminal e entre na sua conta pelo navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Install.

Para usar ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o app primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, desde que ela já tenha um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e selecione OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se você tiver mais de uma Machine, escolha uma e depois aprove o acesso na página da própria Machine. Se for sua primeira vez, escolha o que Claude ou ChatGPT pode fazer na mesma página em que você inicia sua Machine. A IA não perguntará de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove uma Machine do seu próprio computador da sua conta.

Em uma Machine no seu próprio computador, para aprovar uma IA, a página do painel será aberta. Portanto, o navegador precisa estar na sua rede Tailscale. Para aprovar o acesso em qualquer navegador, execute `assistant passkey` no computador em que sua Machine está rodando e adicione uma chave de acesso. **Conectar** pedirá essa chave. `assistant passkey reset` a remove, mas mantém as IAs conectadas. Ainda não foi testado em Mac nem Windows.

Sua Machine mostra qual IA está pedindo acesso. Se não conseguir identificá-la, mostra de onde veio a solicitação. Conecte-se somente se você tiver iniciado o processo.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Caso contrário, ela terá acesso às duas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano**, a opção padrão. Pressione **Conectar** ou **Cancelar** para recusar sem conceder acesso.

## Trocar ou adicionar uma IA

Você pode trocar de IA, mas sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima e ela usará a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato salvo por uma IA fica disponível para a próxima. Uma regra vale para todas elas depois que você a aprova.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca herda essas permissões de outra. O primeiro resumo dela considera os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam no app correspondente. Eles não são transferidos.

A IA com que você conversa e a IA que sua Machine usa são coisas diferentes. O trabalho em segundo plano usa o modelo selecionado em **Configurações**, **Modelo**, então continua mesmo se você remover uma IA em **Configurações**, **Apps**. Se você cancelar o plano desse modelo, o trabalho em segundo plano será pausado até você entrar em outro. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais fácil: um endereço para todos, e sua conta encontra sua Machine. Nosso serviço na nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. O serviço na nuvem apenas encaminha os dados e não consegue lê-los.

De qualquer forma, quem decide é sua Machine. Só uma IA aprovada na página dela pode se conectar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece como **App oficial**.

## O que a IA pode ver

Uma conexão só vê a área a que tem acesso. Trabalho inclui tarefas e promessas das suas contas de trabalho, pessoas, empresas, projetos e o informe da equipe do seu Fleet de Trabalho. Pessoal inclui todo o resto. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA só vê o remetente, o assunto e a data das fontes de uma tarefa.

Os registros do Team Graph dos colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas no Slack, WhatsApp e outros chats, suas notas de reunião e os documentos guardados pela sua Machine (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Em um documento ou arquivo PDF ou Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IA, identificados como tal.

A IA também pode ler suas notas do Obsidian com **Mensagens** desativado. **Mensagens** fica desativado até você ativá-lo na página de conexão ou mais tarde em **Configurações**, **Apps**. **Mensagens** permite que a IA leia. Para enviar um rascunho aprovado, é preciso ativar separadamente **Enviar quando eu pedir**.

Peça à IA para pesquisar em um app ou conta específica, entre determinadas datas ou mensagens de alguém ou para alguém. Coloque entre aspas as palavras que precisam aparecer juntas. Os resultados exatos aparecem primeiro, antes dos menos precisos. A IA também pode encontrar mensagens pelo significado.

Se mais de uma conexão usar o mesmo endereço de e-mail, a pesquisa inclui todas elas nos canais que você pediu. Informe o ID da conta para pesquisar em apenas uma. Os remetentes de chat são identificados pela conta quando o app fornece essa informação.

A pesquisa informa onde procurou e até que data a conta foi lida, quando essa informação está disponível. Notificações do celular não são pesquisadas. O Telegram não inclui bots nem canais e só lê chats silenciados ou arquivados se você tiver permitido.

As notas de reunião incluem as que você adicionou a uma reunião, as que a The Machine escreveu e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você cola em **Notas** também conta como nota. Uma transcrição nunca é enviada, nem as notas de uma reunião que a IA não pode ver.

A IA só lê mensagens da área a que tem acesso. Algumas nunca são enviadas: códigos de uso único e links de acesso; conversas vinculadas a um quadro ou projeto **Só você**; conversas que a The Machine identificou como sensíveis (negócios, RH, questões jurídicas, saúde ou dinheiro); conversas que você manteve privadas; e mensagens excluídas. Um documento excluído ou que não esteja mais compartilhado com você também não fica disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas incluídas, nunca com o texto delas. Sua Machine entrega o texto identificado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto **Mensagens** estiver ativado, as mudanças no Graph feitas por uma IA com **Ler e editar** aguardam sua aprovação. Pressione **Aplicar** ou **Descartar** na mudança em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como **Não precisa** não exige aprovação: isso não muda nada no seu Graph e **Desfazer** reverte a ação.

## Eventos

**Eventos** permite que uma IA, como o ChatGPT, comece a trabalhar automaticamente quando algo acontece: uma nova tarefa, um resumo de reunião para o dia seguinte ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação, nada que já não pudesse ler e nunca algo anterior ao evento.

A IA ainda não pode enviar nada, e as mudanças aparecem em **Atividade**, com **Desfazer**. Se você desativar um evento ou a IA, ele para imediatamente.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, uma única vez, com o acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou por quanto tempo ele dura. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente depois que você reativá-lo. Uma chave volta a funcionar quando o acesso é reativado.

Se uma pesquisa estiver aguardando resultados por significado ou se a IA tiver pedido várias coisas de uma vez, sua Machine verifica as novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas de acordo com as novas configurações continuarão na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico é mantido. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha simples por solicitação é mantida para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso concedido. Ela não contém nada que a IA tenha lido ou escrito.

Quando você entra na mesma IA novamente, a nova aprovação substitui a anterior. Se essa IA já estiver conectada em outro lugar, continuará conectada com o novo acesso, a menos que a aprovação anterior estivesse desativada, expirada ou permitisse menos acesso. Nesse caso, a sessão será encerrada. Uma IA que você usa continua conectada até a data de término. Uma IA que não for usada por 90 dias pedirá que você entre novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e por quanto tempo ela vale (1 ano, a menos que você escolha um período menor) e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterar as configurações. Sua Machine guarda apenas uma impressão digital de cada sessão, então uma cópia dos dados não dá acesso a nada.
