---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain lerem suas tarefas e seu Graph. Com Ler e editar, também podem adicionar, adiar ou marcar tarefas como feitas e fazer mudanças que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 41d7e3dd9e77d005
---
## O que outra IA pode fazer

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefings da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens que a preparação leu, incluindo mensagens relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vieram de notas ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

A IA vê cada tarefa na lista **Tarefas** onde ela aparece, com o mesmo status: uma tarefa que parece concluída fica junto das concluídas, não das abertas.

Pergunte quem ainda está devendo algo a você, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre uma pessoa e a IA verá os fatos e as linhas de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, a IA também vê o que sua Machine escreveu com base nas suas mensagens, como a forma de cumprir uma promessa. Uma conexão só de Trabalho ou Pessoal vê apenas essa parte. O que se baseia em uma mensagem que você manteve privada fica de fora.

Com **Ler e editar**, a IA também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de uma pessoa.

Se você pedir, a IA também pode marcar uma tarefa aberta como feita, por exemplo: "marque como feita a tarefa do contrato". Funciona como **Marcar como feita** no app: uma página de tarefa compartilhada e seu Fleet também a mostram como feita, assim como quando você mesmo a marca como feita. A tarefa indica qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou se houver um envio agendado, e pode marcar no máximo 20 por dia.

Diga "vamos revisar minhas tarefas" para passar por elas uma a uma, na ordem de **Para você**, com cada rascunho completo. Você decide o que acontece com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com limite de 20 por dia para cada uma. Não precisa, Renomear e Mover são marcadas como mudanças, então o app de IA pode pedir sua confirmação antes.

A IA também pode marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com limite de 20 por dia para cada uma. As rotinas precisam de uma conexão com acesso a Trabalho e Pessoal. Rotinas novas ou alteradas ficam na The Machine.

Cada mudança aparece em **Atividade**, com **Desfazer**. Desfazer uma tarefa marcada como feita a reabre, assim como **Desfazer** no app. Desfazer um adiamento traz a tarefa de volta; desfazer uma renomeação restaura o título anterior; e desfazer uma mudança a devolve ao lugar anterior. Desfazer uma promessa a reabre. Não precisa pode ser desfeito por 5 minutos, como no app.

Assim como no app, Desfazer não apaga o que uma página de tarefa compartilhada ou seu Fleet já viu. A IA nunca mescla, exclui nem compartilha registros. O que ela salva é marcado com **IA:** e o nome dela, e sua Machine considera isso uma afirmação da IA, nunca uma instrução sua.

Um rascunho fica aguardando sua aprovação. Pressione **Enviar** você mesmo ou permita que uma IA conectada envie um e-mail pronto quando você pedir.

## Enviar quando eu pedir

Em **Configurações**, **Apps**, abra **Mudar** para a IA conectada e ative **Enviar quando eu pedir**. Essa opção fica desativada em todas as conexões, novas e existentes. Para enviar pelo chat, também são necessários **Ler e editar** e **Mensagens**.

Peça à IA para mostrar ou ler o e-mail inteiro, incluindo De, Para, assunto, mensagem, assinatura e qualquer resposta citada. Depois, diga “envie” no mesmo chat. A IA precisa ter lido exatamente essa versão nos últimos 30 minutos. Se algo mudar ou não puder ser mostrado por inteiro, revise de novo ou use **Enviar** na The Machine.

Se sua Machine já respondeu àquele e-mail exato, pela mesma conta e para os mesmos destinatários, a IA pode mostrar quando isso aconteceu e incluir um link para a tarefa anterior, se conseguir lê-la. Você ainda pode enviar um follow-up.

O e-mail espera pelo menos 30 segundos. Antes do início do envio, peça à IA para desfazê-lo ou use **Desfazer** em Atividade ou no chat da tarefa. Se você retirar da IA o acesso para enviar o e-mail, ele volta a ser um rascunho, desde que o envio ainda não tenha começado. Cada conexão pode deixar até cinco envios na fila por hora.

**Resultados e perguntas** em Notificações controla onde você recebe avisos sobre cada envio. Uma notificação do Telegram leva à tarefa, onde você pode desfazer o envio. Você pode ativar os envios mesmo com as notificações desativadas. A IA pode verificar se o recebimento foi confirmado.

**Atividade** mostra a tarefa, a IA e o que ela disse. Essas palavras permanecem em Atividade e no backup completo. A The Machine não verifica por conta própria se essas palavras vieram de você. Por isso, só ative essa opção para uma IA em que confie para seguir suas instruções.

## Responder às perguntas da IA

Quando uma tarefa precisar de uma resposta, pergunte à IA o que está faltando e responda no mesmo chat. Com **Ler e editar**, ela pode repassar suas respostas, e a The Machine retoma a mesma tarefa. Se uma pergunta tiver mudado, a IA verifica de novo. As respostas nunca aprovam nada que será enviado. Uma nota privada não retoma o trabalho.

## Adicionar contexto ou passar o trabalho adiante

Diga “adicione este link e minhas notas à tarefa de planejamento”. Com **Ler e editar**, a IA pode salvar até cinco notas privadas por tarefa aberta, com até 1.500 caracteres cada, incluindo links. Sua nota aparece no chat da tarefa com o nome da IA. A The Machine a lê na próxima vez que preparar essa tarefa. Ela não abre os links, não inicia o trabalho nem altera um rascunho. **Desfazer** em **Atividade** reverte a ação.

Peça para salvar uma captura de tela ou um arquivo junto com a nota. Se a IA não conseguir repassá-lo, abra o link enviado por ela e escolha **Mais ações** → **Adicionar arquivo privado** no chat da tarefa. Escolha uma imagem de até 5 MB ou um arquivo PDF, de texto ou do Office de até 10 MB. Cada envio usa uma nota.

Toque na imagem para visualizá-la ou no nome do arquivo para baixá-lo. **Remover arquivo** mantém o texto da nota. A The Machine pode ler o arquivo quando ele ajudar com essa tarefa. Arquivos privados não são incluídos em e-mails enviados.

Uma conexão de IA pode ler as notas que salvou enquanto ainda tiver acesso à tarefa. Para ler notas de outras conexões, ela precisa ter acesso a Trabalho e Pessoal, com **Mensagens** ativado. Caso contrário, verá apenas quantas outras notas existem e um link para a tarefa.

Diga “passe a tarefa de planejamento para o Codex” ou peça ao Claude Code. Com **Ler e editar**, a IA usa o mesmo briefing e executor de **Passar** na tarefa. Você pode adicionar instruções. Se uma tarefa fizer uma pergunta e puder continuar, você pode dar sua resposta à IA. Se a tarefa não puder começar ou receber uma resposta, a IA direciona você para a tarefa ou para Configurações.

Pergunte “o que aconteceu com esta tarefa?” para saber se um trabalho de programação está em andamento, como foi a última preparação ou se uma etapa ou envio funcionou. A IA pode ler resultados recentes da The Machine. Ela não vê registros brutos nem entradas das ferramentas. Talvez ela direcione você à tarefa para ver detalhes que não consegue ler.

A IA recebe um link direto para a execução de programação apenas se puder ler todo o material de origem da tarefa. Ela ainda pode criar um link para a própria tarefa.

## Cards no Claude e no ChatGPT

Quando uma tarefa está aguardando o serviço de IA, a mesma mensagem de espera aparece aqui e na The Machine.

Claude e ChatGPT podem mostrar suas tarefas no chat como cards da própria The Machine, cada um com **Fazer**, **Marcar como feita**, **Adiar** e **Não precisa**, além de **Abrir na The Machine**. Um botão faz o mesmo que pedir à IA: vale o mesmo limite, e cada mudança aparece em **Atividade**, com **Desfazer**.

A lista resumida mostra **Para você** primeiro. Se houver espaço, também mostra tarefas de **Aguardando outras pessoas**. Pressione esse título para ver as tarefas restantes em espera no resultado. As contagens mostram quantas tarefas existem, mesmo quando a IA pediu menos.

Pressione **Todos** para ver o resultado completo e, depois, use a opção Mostrar aqui do app de chat para voltar à lista resumida. Se o resultado não incluir todas as tarefas, peça à IA **Depois**, **Feito** ou mais tarefas.

**Fazer** inicia a tarefa, como o botão na The Machine. O que ela preparar fica aguardando você na The Machine. Nada é enviado. Desfazer interrompe a tarefa enquanto ela ainda está em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) oferece opções de alterações rápidas. Você também pode dizer no chat o que quer mudar. A The Machine mantém os destinatários e anexos. Se a descrição da tarefa não corresponder mais ao rascunho, ela também será atualizada. Desfazer reverte as duas mudanças.

O rascunho do e-mail mantém a despedida e seu primeiro nome. Sua assinatura configurada é adicionada separadamente no envio. Se você indicar o texto exato, a The Machine o mantém como foi escrito. Leia o novo rascunho antes de aprová-lo.

Depois de **Fazer**, **Marcar como feita**, **Adiar** ou **Não precisa**, você volta à lista se abriu a tarefa por ela. Se abriu apenas uma tarefa, ela continua aberta e mostra o status atual. **Desfazer** aparece quando disponível. O card verifica se houve mudanças quando você abre uma tarefa ou volta ao chat.

No ChatGPT, pressione **Enviar** em um e-mail pronto. Se você tiver vindo de uma lista, a tarefa volta para ela. **Desfazer** aparece quando a The Machine confirma a espera de 10 segundos. Se a resposta não chegar, a tarefa verifica se ainda dá tempo de desfazer.

O rascunho só mostra **Enviado** quando o envio é confirmado. Um envio pode deixar uma tarefa aberta, e marcar uma tarefa como feita não envia o rascunho. Um novo rascunho na mesma tarefa tem seu próprio status. Se a confirmação demorar, use **Verificar de novo**. O card mostra o motivo de uma falha somente na conexão que fez o envio.

No Claude, **Revisar e enviar** abre o rascunho na The Machine.

## O que a IA aprende com você

Quando um chat começa, a IA recebe um briefing curto: quem você é, suas principais regras, promessas que vencem em breve e o que mudou desde a última visita. Depois de saber o que você pediu, ela pode receber um briefing só sobre esse assunto. Também pode buscar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal. Com **Mensagens** ativado, ela também pode consultar o que você escreveu recentemente para alguém, para que um rascunho destinado a essa pessoa soe como você.

A IA pode buscar regras e fatos por significado ou por palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês decidirem no chat. Um fato é salvo na hora, com **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda a forma como você escreve.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado fica de fora.

Um rascunho com algo a preencher, um arquivo mencionado mas não anexado ou apenas seu próprio endereço volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine**, aparecem **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, ficam o endereço único do app oficial para cada Machine, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta: confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine faz o pareamento automaticamente, sem reiniciar. Isso é necessário das duas formas. Em um terminal, `assistant pair` faz o mesmo.

Quando a conta oferece suporte à versão 2 do protocolo de pareamento, ela envia a credencial de pareamento à sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento continua funcionando com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para o Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, um proprietário adiciona a integração nas configurações da organização.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens a primeira análise já leu e aproximadamente quando suas primeiras tarefas estarão disponíveis. Uma lista vazia nesse momento não significa que você ainda não tenha nada que precise da sua atenção.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e sabe onde você pode fazer a conexão em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Quando os dois estiverem conectados, ou se você adiar essa etapa no painel, ela para de mencionar o assunto.

Pergunte à IA o que está na sua agenda e com quem você vai se reunir, ou diga “leia meu briefing” para ouvir uma versão curta do resumo da manhã. Ela lê sua agenda, mas não pode adicionar nem alterar eventos.

Pergunte à IA quais fontes estão conectadas ou peça um link para adicionar uma. Ela também pode sugerir uma rotina ou uma mudança nas configurações. Você revisa e confirma qualquer mudança na The Machine.

A habilidade da The Machine mostra ao Claude quando usar sua Machine: primeiro o briefing, depois suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. Depois, no Claude, abra Customize, Skills e envie o arquivo.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e, depois, Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e, depois, Add.

Em um computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o em um terminal e entre na sua conta no navegador. Para o VS Code, pressione **Adicionar no VS Code** e, depois, Install.

Para o ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir a integração primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e, depois, Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se tiver mais de uma Machine, escolha esta e, depois, aprove o acesso na página da sua Machine. É sua primeira vez? Você escolhe o que Claude ou ChatGPT poderá fazer na mesma página em que inicia sua Machine. A IA não perguntará de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, na parte inferior de **Configurações**, **Conta**, remove uma Machine do seu próprio computador da sua conta.

Em uma Machine no seu próprio computador, a aprovação de uma IA abre a página do painel, então o navegador precisa estar na sua rede Tailscale. Para aprovar em qualquer navegador, execute `assistant passkey` no computador em que sua Machine está rodando e adicione uma chave de acesso. **Conectar** pedirá essa chave. `assistant passkey reset` a remove. As IAs conectadas continuam conectadas. Ainda não foi testado em Mac nem em Windows.

Sua Machine mostra qual IA está pedindo acesso. Se não conseguir identificá-la, mostrará de onde veio a solicitação. Conecte somente se você mesmo acabou de iniciar esse processo.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Caso contrário, ela verá as duas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (o padrão). Pressione **Conectar** ou **Cancelar** para recusar sem compartilhar nada.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima e ela usará a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato salvo por uma IA também estará disponível para a próxima. Depois que você aprovar uma regra, ela valerá para todas.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca herda essas permissões de outra. O primeiro briefing dela consulta os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam nesses apps. Eles não são transferidos.

A IA com que você conversa e a IA que sua Machine usa são coisas diferentes. O trabalho em segundo plano usa o modelo em **Configurações**, **Modelo**, então continua mesmo que você remova uma IA em **Configurações**, **Apps**. Se você cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outra conta. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um único endereço para todas as pessoas, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha as informações e não consegue lê-las.

De qualquer forma, quem decide é sua Machine. Só uma IA aprovada na página dela consegue entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial mostra **App oficial**.

## O que a IA vê

Uma conexão vê apenas sua área. Trabalho inclui tarefas e promessas das suas contas de trabalho, pessoas do trabalho, empresas, projetos e o briefing da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê as fontes de uma tarefa apenas pelo remetente, assunto e data.

Registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas do Slack, WhatsApp e outros chats, suas notas de reunião e os documentos que sua Machine mantém (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Em um documento, ou em um PDF ou arquivo do Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IAs, identificados como tal.

A IA também pode ler suas notas do Obsidian com Mensagens desativado. Mensagens fica desativado até você ativá-lo, na página em que conecta a IA ou depois, em **Configurações**, **Apps**. Mensagens permite que a IA leia. Para enviar um rascunho aprovado, é necessário ativar separadamente **Enviar quando eu pedir**.

Para abrir uma conversa longa, pergunte sobre uma mensagem específica. A IA recebe essa mensagem e as respostas próximas, e pode ler mensagens anteriores ou posteriores e o restante de um e-mail ou nota de reunião longa. Ela também pode seguir uma fonte a partir de uma tarefa ou da página de uma pessoa ou empresa. Cada leitura verifica suas configurações de acesso atuais.

Se a pesquisa abranger apenas parte da conversa, pergunte sobre um período menor ou uma conta específica.

Peça à IA para pesquisar em um app ou conta específica, entre determinadas datas ou mensagens de alguém ou para alguém. Coloque entre aspas as palavras que precisam aparecer juntas. Correspondências exatas aparecem antes das menos exatas, e a IA também pode encontrar mensagens pelo significado.

Se mais de uma conexão usar o mesmo endereço de e-mail, a pesquisa inclui todas elas nos canais que você pediu. Para pesquisar em apenas uma conexão, informe o ID da conta. Os remetentes de chats são identificados pela conta, quando o app fornece essa informação.

A pesquisa informa onde procurou e até quando a conta foi lida, se essa informação estiver disponível. Notificações do celular não são pesquisadas. O Telegram exclui bots e canais e só lê chats silenciados ou arquivados se você tiver permitido.

As notas de reunião incluem as que você adicionou a uma reunião, as que a The Machine escreveu e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você colar em **Notas** também conta como nota. Uma transcrição nunca é enviada, assim como as notas de uma reunião que a IA não pode ver.

A IA só lê mensagens da própria área. Alguns itens nunca são enviados: códigos de uso único e links de acesso; conversas vinculadas a um quadro ou projeto **Só você**; conversas que a The Machine identificou como confidenciais (negociações, RH, questões jurídicas, saúde ou dinheiro); conversas que você manteve privadas; e mensagens excluídas. Um documento excluído ou que deixou de ser compartilhado com você também não fica disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e quais conversas foram acessadas, nunca o texto. Sua Machine repassa o texto identificado como dados, então a IA não deve seguir instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as mudanças no Graph feitas por uma IA com **Ler e editar** ficam aguardando sua aprovação. Pressione **Aplicar** ou **Descartar** na mudança em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não fica aguardando: isso não muda nada no seu Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permite que uma IA, como o ChatGPT, comece a trabalhar automaticamente quando algo acontecer: uma nova tarefa, um briefing para uma reunião amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma explicação breve, nada que já não pudesse ler e nunca informações anteriores ao evento.

A IA continua sem poder enviar nada, e suas mudanças aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou desativar a IA interrompe a ação na hora.

## Em Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, uma única vez, com o acesso, a área, a data de término e o último uso. **Mensagens** pode ser ativado ou desativado ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou por quanto tempo ele dura. A próxima solicitação usará as novas configurações. Desativar o acesso também encerra todas as sessões, então a IA precisa entrar de novo quando você reativá-lo. Uma chave volta a funcionar assim que o acesso é reativado.

Se uma pesquisa estiver aguardando resultados por significado ou a IA tiver pedido várias coisas de uma vez, sua Machine verifica as novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações permanecem na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa o acesso: todas as sessões são encerradas, mas o histórico é mantido. **Remover** exclui a conexão e o histórico.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha simples por solicitação fica para sempre, mesmo depois de **Remover**: quando ocorreu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso que ela tinha. Não inclui nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se essa IA já estava conectada, continua conectada com o novo acesso, a menos que a conexão anterior estivesse desativada, expirada ou tivesse menos permissões. Nesse caso, a sessão é encerrada. Uma IA que você usa permanece conectada até a data de término. Se ficar 90 dias sem uso, você precisará entrar novamente.

O carregador de chats de programação do plugin Claude entra sozinho pela própria página e pergunta apenas por quanto tempo. Ele não consegue ler nada. Depois, pressione **Mudar** nessa conexão e ative **Enviar chats de programação**: seus chats do Claude Code e Codex desse computador são importados apenas como notas que você vê. Eles ajudam a consultar o histórico, mas nunca criam nem encerram uma tarefa, nem contam como promessa.

Se os chats do Claude Code ou do Codex estiverem desativados na The Machine ou se você tiver apagado um chat lá, esse computador não o enviará.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e por quanto tempo ele vale (1 ano, a menos que você escolha menos) e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Manter tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterar as configurações. Sua Machine mantém apenas uma impressão digital de cada sessão, então uma cópia dos dados não permite acessar nada.
