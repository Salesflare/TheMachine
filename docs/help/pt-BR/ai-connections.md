---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain lerem suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar tarefas, adiá-las ou marcá-las como feitas, além de fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: c03d0a13cbe97c08
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefings da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem exibi-las como comandos de barra. Todas as mensagens lidas na preparação, incluindo as relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades ficam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem indisponíveis ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

A IA vê cada tarefa no mesmo lugar em que ela aparece na sua lista de **Tarefas**, com o mesmo status: uma tarefa que parece concluída fica junto das concluídas, não das abertas.

Pergunte quem ainda está devendo algo, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre alguém e a IA verá os fatos e as frases de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, a IA também vê o que sua Machine escreveu com base nas suas mensagens, como a forma como uma promessa foi cumprida. Uma conexão limitada a Trabalho ou Pessoal vê apenas essa parte, e não tem acesso ao que estiver relacionado a uma mensagem que você manteve privada.

Com **Ler e editar**, ela também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou adicionar uma frase ao resumo de alguém.

Ela também pode marcar uma tarefa aberta como feita quando você pedir, por exemplo, "marque como feita a tarefa do contrato". Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrá-la como feita, assim como quando você mesmo a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado, e pode fazer isso com no máximo 20 tarefas por dia.

Diga "vamos revisar minhas tarefas" para ver uma por uma, na ordem de **Para você**, com cada rascunho completo. Você decide o que fazer com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com no máximo 20 de cada por dia. **Não precisa**, **Renomear** e **Mover** aparecem como alterações, para que seu app de IA possa pedir sua confirmação antes.

A IA também pode marcar uma promessa como feita ou como não necessária, alterar a data dela, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com no máximo 20 de cada por dia. As rotinas exigem uma conexão com acesso a Trabalho e Pessoal. Rotinas novas ou alteradas ficam na The Machine.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita abre a tarefa novamente, como acontece com **Desfazer** no app. Desfazer um adiamento restaura a tarefa, desfazer uma renomeação restaura o título anterior e desfazer uma mudança de área leva a tarefa de volta. Desfazer uma promessa a abre novamente. A opção **Desfazer** fica disponível por 5 minutos para **Não precisa**, como no app.

Assim como no app, a opção **Desfazer** não altera o que uma página de tarefa compartilhada ou seu Fleet já viu. A IA nunca mescla, exclui nem compartilha registros. O que ela salva é identificado como **IA:**, seguido do nome dela, e sua Machine trata esse conteúdo como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia uma mensagem nem faz o trabalho de uma tarefa por você.

## Cartões no Claude e no ChatGPT

Uma tarefa que está aguardando o serviço de IA exibe aqui a mesma mensagem de espera que aparece na The Machine.

Claude e ChatGPT podem exibir suas tarefas como cartões da The Machine no chat, com **Fazer**, **Marcar como feito**, **Adiar** e **Não precisa** em cada cartão, além de **Abrir na The Machine**. Um botão faz o mesmo que pedir à IA: valem os mesmos limites, e cada alteração aparece em **Atividade**, com **Desfazer**.

A lista resumida mostra **Para você** primeiro. Se houver espaço, ela também mostra tarefas de **Aguardando outras pessoas**. Pressione esse título para mostrar no resultado as tarefas restantes que estão aguardando. As contagens mostram quantas tarefas existem, mesmo quando a IA pediu menos.

Pressione **Todos** para ver o resultado completo e, em seguida, use a opção Mostrar aqui do seu app de chat para voltar à lista resumida. Peça à IA **Depois**, **Feito** ou mais tarefas se elas não aparecerem no resultado.

**Fazer** inicia a tarefa como o botão na The Machine. O que ela preparar fica aguardando na The Machine. Nada é enviado. **Desfazer** interrompe a tarefa enquanto ela ainda estiver em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) oferece opções de alterações rápidas, ou você pode dizer no chat o que quer mudar. A The Machine mantém os destinatários e anexos. Se a descrição da tarefa não corresponder mais ao rascunho, ela também será atualizada. **Desfazer** restaura os dois.

O rascunho de e-mail mantém a despedida e seu primeiro nome. Sua assinatura configurada é adicionada separadamente quando o e-mail é enviado. Se você fornecer o texto exato, a The Machine o mantém como você escreveu. Você ainda precisa ler o novo rascunho e pressionar Enviar.

Depois de pressionar **Fazer**, **Marcar como feito**, **Adiar** ou **Não precisa**, você volta à lista se tiver aberto a tarefa por lá. Se tiver aberto apenas uma tarefa, ela continua aberta e mostra o status atual. **Desfazer** aparece quando estiver disponível. O cartão verifica se houve alterações quando você abre uma tarefa ou volta ao chat.

No ChatGPT, pressione **Enviar** em um rascunho de e-mail pronto. A tarefa volta à lista se você tiver vindo de lá. **Desfazer** aparece quando a The Machine confirma a espera de 10 segundos. Se a resposta não chegar, a tarefa verifica se ainda dá tempo de desfazer.

O rascunho só mostra **Enviado** depois que o envio é confirmado. O envio pode deixar uma tarefa aberta, e marcar uma tarefa como feita não envia o rascunho. Um novo rascunho na mesma tarefa tem status próprio. Se a confirmação demorar, use **Verificar de novo**. Só a conexão que fez o envio vê o motivo particular de uma falha.

No Claude, **Revisar e enviar** abre o rascunho na The Machine. A própria IA não pode enviar.

## O que a IA aprende com você

Quando um chat começa, a IA recebe um resumo breve: quem você é, suas principais regras, promessas que vencem em breve e o que mudou desde a última visita. Depois de saber o que você pediu, ela pode consultar um resumo apenas sobre esse assunto. Também pode buscar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal. Com **Mensagens** ativado, ela também pode consultar o que você escreveu para alguém recentemente, para que um rascunho para essa pessoa soe como você.

A IA pode buscar regras e fatos pelo significado ou por palavras exatas, inclusive termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês decidirem no chat. Um fato é salvo na hora, com a opção **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda a sua forma de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu com ela. Com **Mensagens** ativado, pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado continua fora do alcance.

Um rascunho com algo ainda por preencher, um arquivo mencionado que não esteja disponível ou apenas o seu próprio endereço como destinatário volta para a IA corrigir primeiro. Quando uma IA pede a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas uma cópia.

## Conectar uma IA

Abra **Configurações** e **Apps**. Abaixo de **Os apps da The Machine**, aparecem **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, ficam o endereço único do app oficial para cada Machine, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta: confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem precisar reiniciar. As duas opções exigem essa etapa. Em um terminal, `assistant pair` faz o mesmo.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca de chaves pós-quântica híbrida (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para usar o Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Conectar. Nos planos Team e Enterprise, um proprietário precisa adicioná-la nas configurações da organização.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens a primeira análise já leu e quando suas primeiras tarefas devem aparecer. Se a lista estiver vazia, isso não significa que nada precise da sua atenção ainda.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e informa onde conectá-lo em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Depois que os dois estiverem conectados ou você dispensar essa etapa no painel, ela para de mencionar o assunto.

Pergunte à IA o que está na sua agenda e com quem você vai se reunir, ou diga "leia meu resumo" para ouvir uma versão curta do resumo da manhã. Ela lê seu calendário, mas não pode adicionar nem alterar eventos.

Pergunte à IA quais fontes estão conectadas ou peça um link para adicionar uma. Ela também pode sugerir uma rotina ou uma alteração nas configurações. Você revisa e confirma qualquer alteração na The Machine.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro o resumo, depois suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. No Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

No computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o em um terminal e entre na sua conta pelo navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Install.

Para usar o ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez seja preciso que um administrador permita o uso primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

No app oficial, a IA pede para você entrar com sua conta da The Machine. Se tiver mais de uma Machine, escolha qual quer usar e aprove o acesso na página da sua Machine. É sua primeira vez? Você escolhe o que o Claude ou o ChatGPT pode fazer na mesma página em que inicia sua Machine, e essa pergunta não aparece novamente. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. A opção **Desfazer o pareamento desta Machine**, na parte de baixo de **Configurações**, **Conta**, remove do seu conta uma Machine que esteja no seu próprio computador.

Em uma Machine no seu próprio computador, aprovar uma IA abre a página do painel, então o navegador precisa estar na sua rede Tailscale. Para aprovar em qualquer navegador, execute `assistant passkey` no computador em que sua Machine está rodando e adicione uma chave de acesso. Depois, **Conectar** pedirá essa chave. `assistant passkey reset` a remove. As IAs conectadas continuam conectadas. Ainda não foi testado em Mac ou Windows.

Sua Machine mostra qual IA está fazendo o pedido. Se não conseguir identificar, mostra de onde o pedido veio. Conecte apenas se você acabou de iniciar essa ação.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Caso contrário, ela verá as duas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (o padrão). Pressione **Conectar** ou **Cancelar** para recusar sem enviar nada.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima e ela usará a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato salvo por uma IA também estará disponível para a próxima. Depois que você aprovar uma regra, ela valerá para todas.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma nova IA nunca herda essas configurações de outra. O primeiro resumo da nova IA considera os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam nesse app. Eles não são transferidos.

A IA com quem você conversa e a IA que sua Machine usa são coisas diferentes. O trabalho em segundo plano usa o modelo em **Configurações**, **Modelo**, então continua mesmo que você remova uma IA em **Configurações**, **Apps**. Se você cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outro. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todo mundo, e sua conta encontra sua Machine. Nossa nuvem encaminha os pedidos e nunca armazena o conteúdo deles.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha os dados e não consegue lê-los.

De qualquer forma, quem decide é sua Machine. Só uma IA aprovada na página dela consegue entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial mostra **App oficial**.

## O que a IA pode ver

Uma conexão só vê a área dela. Trabalho inclui tarefas e promessas das suas contas de trabalho, pessoas, empresas, projetos e o briefing da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA só vê o remetente, o assunto e a data das fontes de uma tarefa.

Os registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas no Slack, WhatsApp e outros chats, notas de reunião e documentos que sua Machine mantém (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Para um documento ou um PDF ou arquivo do Office anexado a um e-mail, ela recebe as partes que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores da IA, identificados como tal.

A IA também pode ler suas notas do Obsidian com **Mensagens** desativado. **Mensagens** fica desativado até você ativá-lo, na página em que conecta a IA ou depois em **Configurações**, **Apps**. A IA só lê: nunca envia, exclui nem marca nada.

Peça à IA para pesquisar em um app ou conta específica, entre determinadas datas ou por mensagens de alguém ou enviadas para alguém. Coloque palavras entre aspas quando elas precisarem aparecer juntas. As correspondências exatas aparecem antes das menos precisas, e a IA também pode encontrar mensagens pelo significado.

Se mais de uma conexão usar o mesmo endereço de e-mail, a pesquisa inclui todas elas nos canais que você pediu. Informe o ID da conta para pesquisar em apenas uma. Os remetentes de chats são identificados pela conta quando o app fornece essa informação.

A pesquisa informa onde procurou e até que data a conta foi lida, quando essa informação estiver disponível. Notificações do celular não são pesquisadas. No Telegram, bots e canais ficam de fora. Chats silenciados ou arquivados só são lidos se você permitir.

As notas de reunião incluem as que você adicionou a uma reunião, as que a The Machine escreveu e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você adicionar em **Notas** conta como nota. Uma transcrição nunca é compartilhada, assim como as notas de uma reunião que a IA não pode ver.

A IA só lê mensagens dentro da área dela. Alguns conteúdos nunca são compartilhados: códigos de uso único e links de entrada, conversas vinculadas a um quadro ou projeto **Só você**, conversas que a The Machine identificou como sensíveis (negócios, RH, questões jurídicas, saúde, dinheiro), conversas que você manteve privadas e mensagens excluídas. Um documento excluído ou que não esteja mais compartilhado com você também deixa de ficar disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas consultadas, nunca o texto. Sua Machine compartilha o texto identificado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto **Mensagens** estiver ativado, as alterações no Graph feitas por uma IA com **Ler e editar** aguardam sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não exige aprovação: essas ações não alteram seu Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permite que uma IA como o ChatGPT comece a trabalhar por conta própria quando algo acontece: uma nova tarefa, um briefing de reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação do motivo, nada que já não pudesse ler, e nunca informações anteriores ao evento.

A IA continua sem poder enviar nada, e as alterações aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a IA interrompe a ação imediatamente.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, uma vez, com as permissões, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** no mesmo lugar. Pressione **Mudar** para alterar as permissões, a área ou a duração do acesso. A próxima chamada usará as novas configurações. A opção de acesso **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente depois que você reativar o acesso. Uma chave continua funcionando quando o acesso é reativado.

Se uma pesquisa estiver aguardando resultados por significado ou a IA tiver pedido várias coisas ao mesmo tempo, sua Machine verifica as novas configurações antes de devolver as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações ficam na sua Machine.

**Atividade** lista todas as chamadas, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico permanece. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada chamada por 90 dias. Uma linha simples de cada chamada fica para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de chamada, o resultado e as permissões disponíveis. Ela não guarda nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se essa IA já estava conectada, ela continua conectada com as novas permissões, a menos que a conexão anterior estivesse desativada, expirada ou tivesse menos permissões. Nesse caso, a sessão é encerrada. Uma IA que você usa continua conectada até a data de término. Se não for usada por 90 dias, será necessário entrar novamente.

Uma IA que não consegue entrar por conta própria pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha as permissões e a duração (1 ano, a menos que escolha um período menor) e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha sua conta segura

Todas as chamadas são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterá-la. Sua Machine guarda apenas uma impressão digital de cada entrada, então uma cópia dos dados não dá acesso a nada.
