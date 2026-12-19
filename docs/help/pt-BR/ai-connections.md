---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain lerem suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar tarefas, adiá-las ou marcá-las como feitas, além de fazer mudanças que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 05f4faa7722b5145
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefings da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens lidas durante a preparação, inclusive as relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem indisponíveis ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

A IA vê cada tarefa na lista **Tarefas** onde ela está, com o mesmo status: uma tarefa que parece feita fica junto das feitas, não das abertas.

Pergunte quem ainda está devendo algo, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre alguém e a IA verá os fatos, as frases de resumo que você escreveu e as promessas na página dessa pessoa.

Com **Mensagens** ativado, a IA também vê o que sua Machine escreveu com base nas suas mensagens, como a forma de resolver uma promessa. Uma conexão limitada a Trabalho ou Pessoal vê apenas essa parte. O que estiver baseado em uma mensagem que você manteve privada não aparece.

Com **Ler e editar**, a IA também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou adicionar uma frase ao resumo de alguém.

A IA também pode marcar uma tarefa aberta como feita quando você pedir, por exemplo, «marque a do contrato como feita». Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também mostram a tarefa como feita, assim como quando você mesmo a marca como feita. A tarefa indica qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado. O limite é de 20 por dia.

Diga «vamos revisar minhas tarefas» para passar por elas uma a uma na ordem de **Para você**, com cada rascunho completo. Você decide o que acontece com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: «adie a tarefa da fatura até segunda-feira». Cada ação funciona como o botão correspondente no app, com limite de 20 de cada por dia. **Não precisa**, **Renomear** e **Mover** são marcadas como mudanças, então o app de IA pode pedir sua confirmação antes.

A IA também pode marcar uma promessa como feita ou desnecessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com limite de 20 de cada por dia. As rotinas exigem uma conexão com acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada mudança aparece em **Atividade** com **Desfazer**. Desfazer uma tarefa marcada como feita reabre a tarefa, como acontece com **Desfazer** no app. Desfazer um adiamento traz a tarefa de volta, desfazer uma renomeação restaura o título anterior e desfazer uma mudança de área move a tarefa de volta. Desfazer uma promessa reabre a promessa. A ação **Não precisa** pode ser desfeita por 5 minutos, como no app.

Como no app, **Desfazer** não apaga o que uma página de tarefa compartilhada ou seu Fleet já viu. As IAs nunca mesclam, excluem nem compartilham registros. O que salvam vem marcado como **IA:**, com o nome delas, e sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho fica esperando sua aprovação. Pressione **Enviar** você mesmo ou permita que uma IA conectada envie um e-mail pronto quando você pedir.

## Enviar quando eu pedir

Em **Configurações**, abra **Apps**, selecione **Mudar** na IA conectada e ative **Enviar quando eu pedir**. Essa opção fica desativada para todas as conexões, novas ou existentes. Para enviar pelo chat, também é preciso ativar **Ler e editar** e **Mensagens**.

Peça à IA para mostrar ou ler o e-mail inteiro, incluindo remetente, destinatário, assunto, mensagem, assinatura e qualquer resposta citada. Depois, diga «envie» no mesmo chat. A IA precisa ter lido exatamente essa versão nos últimos 30 minutos. Se algo mudar ou não puder ser mostrado por completo, revise o e-mail novamente ou use **Enviar** na The Machine.

Se sua Machine já tiver respondido àquele e-mail exato, usando a mesma conta e os mesmos destinatários, a IA poderá mostrar quando isso aconteceu e incluir um link para a tarefa anterior, se tiver acesso a ela. Você ainda pode enviar um follow-up.

O e-mail espera pelo menos 30 segundos antes de ser enviado. Antes do início do envio, peça à IA para desfazê-lo ou use **Desfazer** em **Atividade** ou no chat da tarefa. Se você retirar da IA a permissão para enviar o e-mail, ele volta a ser um rascunho, desde que o envio ainda não tenha começado. Cada conexão pode colocar na fila até cinco envios por hora.

**Resultados e perguntas** em Notificações controla onde você recebe avisos sobre cada envio. Uma notificação do Telegram inclui um link para a tarefa, onde você pode desfazer o envio. Você pode ativar o envio mesmo com as notificações desativadas. A IA pode verificar se o envio foi confirmado.

**Atividade** mostra a tarefa, a IA e as palavras que ela relatou. Essas palavras ficam em Atividade e no backup completo. A The Machine não verifica por conta própria se as palavras vieram de você. Por isso, ative essa opção apenas para uma IA em que você confia para seguir suas instruções.

## Responda às perguntas da IA

Quando uma tarefa precisa de uma resposta, pergunte à IA o que está faltando e responda no mesmo chat. Com **Ler e editar**, a IA pode enviar suas respostas juntas, e a The Machine retoma a mesma tarefa. Se uma pergunta tiver mudado, a IA verifica novamente. As respostas nunca aprovam nada que será enviado. Uma nota privada não reinicia o trabalho.

## Adicione contexto ou repasse o trabalho

Diga «adicione este link e minhas notas à tarefa de planejamento». Com **Ler e editar**, a IA pode salvar até cinco notas privadas por tarefa aberta, com até 1.500 caracteres cada, incluindo links. Sua nota aparece no chat da tarefa com o nome da IA. A The Machine lê a nota na próxima preparação da tarefa. Ela não abre os links, não inicia o trabalho nem altera um rascunho. **Desfazer** em **Atividade** desfaz a ação.

Uma conexão de IA pode ler as notas que salvou enquanto ainda tiver acesso à tarefa. Para ler notas de outras conexões, ela precisa ter acesso a Trabalho e Pessoal, com **Mensagens** ativado. Caso contrário, verá apenas quantas outras notas existem e um link para a tarefa.

Diga «passe a tarefa de planejamento para Codex» ou peça ao Claude Code para fazer isso. Com **Ler e editar**, a IA usa o mesmo briefing e executor de **Passar** na tarefa. Você pode adicionar instruções. Se uma tarefa perguntar algo e puder continuar, você pode dar sua resposta à IA. Se não puder começar nem receber uma resposta, a IA direcionará você à tarefa ou a Configurações.

Pergunte «o que aconteceu com esta tarefa?» para saber se uma tarefa de programação está em andamento, como foi a última preparação ou se uma etapa ou envio funcionou. A IA pode ler resultados recentes da The Machine. Ela não vê registros brutos nem dados de entrada das ferramentas. Talvez direcione você à tarefa para consultar detalhes que não consegue ler.

A IA só recebe um link direto para a execução de programação se puder ler todo o material de origem da tarefa. Mesmo assim, ela ainda pode incluir um link para a própria tarefa.

## Cards no Claude e no ChatGPT

Uma tarefa aguardando o serviço de IA mostra aqui a mesma mensagem de espera que aparece na The Machine.

Claude e ChatGPT podem mostrar suas tarefas no chat como cards da própria The Machine, com **Fazer**, **Marcar como feito**, **Adiar** e **Não precisa** em cada card, além de **Abrir na The Machine**. Os botões fazem o mesmo que pedir a ação à IA: valem os mesmos limites, e cada mudança aparece em **Atividade** com **Desfazer**.

A lista resumida mostra primeiro **Para você**. Se houver espaço, também mostra tarefas de **Aguardando outras pessoas**. Pressione esse título para exibir no resultado as outras tarefas que estão aguardando. As contagens mostram quantas tarefas existem, mesmo que a IA tenha pedido menos.

Pressione **Todos** para ver o resultado completo. Depois, use a opção «Mostrar aqui» do app de chat para voltar à lista resumida. Se o resultado não incluir o que você quer, peça à IA **Depois**, **Feito** ou mais tarefas.

**Fazer** inicia a tarefa como o botão na The Machine. O que ela preparar fica esperando por você na The Machine. Nada é enviado. **Desfazer** interrompe a tarefa enquanto ela ainda está em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) oferece mudanças rápidas. Você também pode dizer no chat o que quer mudar. A The Machine mantém os destinatários e anexos. Se a descrição da tarefa não corresponder mais ao rascunho, ela também será atualizada. **Desfazer** restaura os dois.

O rascunho do e-mail mantém a despedida e seu primeiro nome. O bloco de assinatura configurado é adicionado separadamente no envio. Se você informar o texto exato, a The Machine o mantém como você escreveu. Leia o novo rascunho novamente antes de aprová-lo.

Depois de **Fazer**, **Marcar como feito**, **Adiar** ou **Não precisa**, você volta à lista se tiver aberto a tarefa por lá. Se tiver aberto uma única tarefa, ela continua aberta e mostra o status atual. **Desfazer** aparece quando estiver disponível. O card verifica se houve mudanças quando você abre uma tarefa ou volta ao chat.

No ChatGPT, pressione **Enviar** em um e-mail pronto. Se você veio de uma lista, a tarefa volta para ela. **Desfazer** aparece quando a The Machine confirma a espera de 10 segundos. Se a resposta não chegar, a tarefa verifica se ainda dá tempo de desfazer.

O rascunho só mostra **Enviado** quando o envio é confirmado. Um envio pode deixar a tarefa aberta, e marcar uma tarefa como feita não envia o rascunho. Um novo rascunho na mesma tarefa tem um status próprio. Se a confirmação demorar, use **Verificar de novo**. O card informa o motivo particular de uma falha apenas na conexão que fez o envio.

No Claude, **Revisar e enviar** abre o rascunho na The Machine.

## O que a IA aprende com você

Quando um chat começa, a IA recebe um briefing curto: quem você é, suas principais regras, promessas que estão vencendo e o que mudou desde a última vez. Depois de entender o que você pediu, ela pode receber um briefing só sobre esse assunto. Também pode consultar regras e fatos relevantes em **Aprendizado** e ver como você escreve em cada canal. Com **Mensagens** ativado, ela também pode consultar o que você escreveu recentemente para alguém, para que um rascunho para essa pessoa soe como você.

A IA pode pesquisar regras e fatos por significado ou por palavras exatas, inclusive termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que você decidir no chat. Um fato é salvo na hora, com **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda sua forma de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu com ela. Com **Mensagens** ativado, pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado não aparece.

Um rascunho que ainda tenha algo para preencher, mencione um arquivo que não está disponível ou mostre apenas seu próprio endereço volta para a IA corrigir. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você receberá apenas um.

## Conecte uma IA

Abra **Configurações**, **Apps**. Depois de **Os apps da The Machine**, aparecem **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, você encontra o endereço único do app oficial para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta: confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine faz o pareamento automaticamente, sem precisar reiniciar. Isso é necessário para os dois métodos. No terminal, `assistant pair` faz a mesma coisa.

Quando a conta for compatível com a versão 2 do protocolo de pareamento, ela enviará a credencial de pareamento para sua Machine usando troca híbrida de chaves pós-quântica (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para usar Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, uma pessoa responsável precisa adicioná-la nas configurações da organização.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens a primeira análise já leu e quando suas primeiras tarefas devem aparecer. Uma lista vazia nesse momento não significa que ainda não há nada precisando da sua atenção.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e informa onde conectar em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Quando os dois estiverem conectados ou você dispensar essa etapa no painel, ela para de mencionar o assunto.

Pergunte à IA o que está na sua agenda e com quem você vai se reunir, ou diga «leia meu briefing» para ouvir uma versão curta do resumo da manhã. A IA lê seu calendário, mas não pode adicionar nem alterar eventos.

Pergunte à IA quais fontes estão conectadas ou peça um link para adicionar uma. Ela também pode sugerir uma rotina ou mudança nas configurações. Você revisa e confirma qualquer mudança na The Machine.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro o briefing, depois suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. No Claude, abra Customize, Skills e carregue o arquivo.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

No computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o no terminal e entre na sua conta pelo navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Install.

Para usar ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez uma pessoa administradora precise permitir o uso primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e selecione OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

No app oficial, a IA pede que você entre com sua conta da The Machine. Se você tiver mais de uma Machine, escolha qual usar e aprove o acesso na página da sua própria Machine. Se for sua primeira vez, escolha o que Claude ou ChatGPT pode fazer na mesma página em que você inicia sua Machine. A IA não perguntará novamente. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, na parte inferior de **Configurações**, **Conta**, remove novamente do seu conta uma Machine no seu próprio computador.

Em uma Machine no seu próprio computador, a aprovação de uma IA abre a página do seu painel, então o navegador precisa estar na sua rede Tailscale. Para aprovar em qualquer navegador, execute `assistant passkey` no computador onde sua Machine está e adicione uma chave de acesso. Depois, **Conectar** solicitará essa chave. `assistant passkey reset` remove a chave; as IAs conectadas continuam conectadas. Ainda não foi testado em Mac nem Windows.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra de onde veio a solicitação. Conecte-se apenas se você acabou de iniciar essa ação.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela poderá ver. Caso contrário, ela terá acesso às duas. Em seguida, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (a opção padrão). Pressione **Conectar** ou **Cancelar** para recusar sem conceder acesso.

## Troque ou adicione uma IA

Você pode mudar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou troque para outra: conecte-a como explicado acima e ela usará a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato que você salvar por uma IA também estará disponível para a próxima. Depois que você aprovar uma regra, ela valerá para todas.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca assume essas configurações de outra. O primeiro briefing dela considera os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam nesse app. Eles não são transferidos.

A IA com que você conversa e a IA usada pela sua Machine são coisas diferentes. O trabalho em segundo plano usa o modelo em **Configurações**, **Modelo**, então continua mesmo que você remova uma IA em **Configurações**, **Apps**. Se você cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outro plano. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todas as pessoas, e sua conta encontra sua Machine. Nosso serviço na nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha o conteúdo e não consegue lê-lo.

Nos dois casos, quem decide é sua Machine. Só uma IA aprovada na página dela pode acessar sua Machine, com as permissões escolhidas por você. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial mostra **App oficial**.

## O que a IA pode ver

Cada conexão vê apenas a área a que tem acesso. Trabalho inclui as tarefas e promessas das suas contas de trabalho, contatos de trabalho, empresas, projetos e o briefing da equipe do seu Fleet de Trabalho. Pessoal inclui todo o resto. O texto das mensagens continua na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê as fontes de uma tarefa apenas por remetente, assunto e data.

Os registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, mensagens no Slack, WhatsApp e outros chats, suas notas de reunião e os documentos guardados pela sua Machine (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Em um documento ou em um PDF ou arquivo do Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, junto com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IA, identificados como tal.

A IA também pode ler suas notas do Obsidian com Mensagens desativado. Mensagens fica desativado até você ativá-lo, na página de conexão ou depois em **Configurações**, **Apps**. Mensagens permite que a IA leia. Para enviar um rascunho aprovado, é preciso ativar separadamente **Enviar quando eu pedir**.

Peça à IA para pesquisar em um app ou conta específicos, entre determinadas datas ou mensagens de alguém ou para alguém. Coloque entre aspas as palavras que precisam aparecer juntas. As correspondências exatas aparecem primeiro, seguidas das menos precisas. A IA também pode encontrar mensagens pelo significado.

Se mais de uma conexão usar o mesmo endereço de e-mail, a pesquisa incluirá todas elas nos canais que você indicar. Informe o ID da conta para pesquisar apenas em uma. Os remetentes de chats são identificados pela conta quando o app fornece essa informação.

A pesquisa informa onde procurou e até quando leu a conta, quando essa informação está disponível. Notificações do celular não são pesquisadas. O Telegram exclui bots e canais. Chats silenciados ou arquivados só são lidos se você permitir.

As notas de reunião incluem as que você adicionou a uma reunião, as que a The Machine escreveu e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você inserir em **Notas** também conta como nota. Transcrições nunca são enviadas, assim como as notas de reuniões que a IA não pode ver.

A IA lê apenas mensagens da área a que tem acesso. Algumas nunca são enviadas: códigos de uso único e links de acesso; conversas vinculadas a um quadro ou projeto **Só você**; conversas que a The Machine identificou como confidenciais (negócios, RH, questões jurídicas, saúde ou finanças); conversas que você manteve privadas; e mensagens excluídas. Um documento excluído ou que não esteja mais compartilhado com você também deixa de estar disponível.

Cada leitura aparece em **Atividade** com a quantidade de mensagens e as conversas consultadas, nunca com o texto. Sua Machine envia o texto identificado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as mudanças feitas no Graph por uma IA com **Ler e editar** ficam esperando sua aprovação. Pressione **Aplicar** ou **Descartar** na mudança em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcar que ela não é necessária não exige aprovação: essas ações não alteram seu Graph e **Desfazer** permite revertê-las.

## Eventos

**Eventos** permitem que uma IA, como ChatGPT, comece a trabalhar por conta própria quando algo acontece: uma nova tarefa, o briefing de uma reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma explicação breve, sem nada que já não pudesse ler e nunca informações anteriores ao evento.

A IA continua sem poder enviar nada, e as mudanças aparecem em **Atividade** com **Desfazer**. Desativar um evento ou a IA interrompe a ação imediatamente.

## Em Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, uma única vez, com as permissões, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar as permissões, a área ou a duração do acesso. A próxima solicitação usará as novas configurações. **Desativado** também encerra todas as sessões, então a IA terá que entrar novamente depois que você reativar o acesso. Uma chave continua funcionando quando o acesso é reativado.

Se uma pesquisa estiver esperando resultados por significado ou a IA tiver pedido várias coisas de uma vez, sua Machine verifica as novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas de acordo com as novas configurações continuarão na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico continua disponível. **Remover** desconecta a IA e apaga o histórico dela.

**Atividade** guarda os detalhes de cada solicitação por 90 dias. Um registro resumido de cada solicitação fica para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e as permissões disponíveis. Ele não contém nada que a IA tenha lido ou escrito.

Quando você entrar novamente na mesma IA, a nova aprovação substituirá a anterior. Se essa IA já estiver conectada em outro lugar, continuará conectada com as novas permissões, a menos que a conexão anterior esteja desativada, expirada ou tenha menos permissões. Nesse caso, a sessão será encerrada. Uma IA que você usa continuará conectada até a data de término. Se ficar 90 dias sem uso, ela pedirá que você entre novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha as permissões e a duração (1 ano, a menos que você escolha menos tempo) e pressione **Criar chave**. Copie a chave na hora, porque ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha sua conta segura

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterar as configurações. Sua Machine guarda apenas uma impressão digital de cada sessão, então uma cópia dos dados não permite acessar nada.
