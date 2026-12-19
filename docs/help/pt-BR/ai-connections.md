---
title: Conectar outras IAs
area: connections
summary: Permita que Claude, ChatGPT, Cursor, Codex ou GBrain leiam suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar tarefas, adiá-las, marcá-las como feitas e fazer mudanças que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: fc8a33eeca5f578d
---
## O que outra IA pode fazer

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefings da equipe, habilidades ativas e as pessoas e empresas no seu Graph.

Peça à IA que liste suas [habilidades](skills.md) ou use uma pelo nome. Apps compatíveis com prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens lidas durante a preparação, incluindo as relacionadas, precisam estar dentro do acesso Work ou Personal da conexão.

As habilidades continuam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

As IAs veem cada tarefa onde ela aparece na sua lista **Tarefas**, com o mesmo status: uma tarefa que parece feita fica junto das concluídas, não das abertas.

Pergunte quem ainda está devendo algo, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre alguém e a IA verá os fatos e as linhas de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, a IA também vê o que sua Machine escreveu com base nas suas mensagens, como a forma de cumprir uma promessa. Uma conexão restrita a Work ou Personal só vê essa parte. O que se basear em uma mensagem que você manteve privada fica de fora.

Com **Ler e editar**, a IA também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de alguém.

A IA também pode marcar uma tarefa aberta como feita quando você pedir, por exemplo, "marque a tarefa do contrato como feita". Funciona como **Marcar como feita** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrar a tarefa como feita, assim como quando você mesmo a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado, e pode marcar no máximo 20 por dia.

Diga "vamos revisar minhas tarefas" para passar por elas uma a uma, na ordem de **Para você**, com cada rascunho completo. Você decide o que acontece com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Work e Personal, quando você pedir, por exemplo: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com um limite de 20 por dia para cada uma. **Não precisa**, **Renomear** e **Mover** são marcadas como mudanças, então o app de IA pode pedir sua confirmação antes.

A IA também pode marcar uma promessa como feita ou como não necessária, mudar a data dela, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com um limite de 20 por dia para cada uma. Para rotinas, a conexão precisa ter acesso a Work e Personal. Rotinas novas ou alteradas continuam na The Machine.

Cada mudança aparece em **Atividade**, com **Desfazer**. Desfazer uma tarefa marcada como feita a reabre, assim como **Desfazer** no app. Desfazer uma tarefa adiada a traz de volta, desfazer uma renomeação restaura o título anterior e desfazer uma mudança a devolve ao lugar original. Desfazer uma promessa a reabre. **Não precisa** pode ser desfeito por 5 minutos, como no app.

Assim como no app, a opção **Desfazer** não desfaz o que uma página de tarefa compartilhada ou seu Fleet já viu. As IAs nunca mesclam, excluem nem compartilham registros. O que elas salvam é marcado com **IA:** e o nome delas, e sua Machine trata isso como uma afirmação delas, nunca como uma instrução sua.

Um rascunho espera sua aprovação. Pressione **Enviar** você mesmo ou autorize uma IA conectada a enviar um e-mail pronto quando você pedir.

## Enviar quando eu pedir

Em **Configurações**, abra **Apps**, selecione **Mudar** para a IA conectada e ative **Enviar quando eu pedir**. Essa opção fica desativada para todas as conexões, novas e existentes. Para enviar pelo chat, também é preciso ativar **Ler e editar** e **Mensagens**.

Peça à IA que mostre ou leia o e-mail completo, incluindo De, Para, assunto, mensagem, assinatura e qualquer resposta citada. Depois, diga “envie” no mesmo chat. A IA precisa ter lido exatamente essa versão nos últimos 30 minutos. Se alguma coisa mudar ou não puder ser mostrada por completo, revise o e-mail de novo ou use **Enviar** na The Machine.

Se sua Machine já respondeu a esse e-mail exato, da mesma conta e para os mesmos destinatários, a IA pode mostrar quando isso aconteceu e incluir um link para a tarefa anterior, se conseguir lê-la. Você ainda pode enviar um follow-up.

O e-mail espera pelo menos 30 segundos. Antes do início do envio, peça à IA que desfaça o envio ou use **Desfazer** em Atividade ou no chat da tarefa. Se você retirar da IA o acesso para enviar o e-mail, ele volta a ser um rascunho, desde que o envio ainda não tenha começado. Cada conexão pode deixar na fila até cinco envios por hora.

**Resultados e perguntas**, em Notificações, controla onde você recebe avisos sobre cada envio. Uma notificação do Telegram leva à tarefa, onde você pode desfazer o envio. Você pode ativar os envios mesmo com as notificações desativadas. A IA pode verificar se o envio foi confirmado.

**Atividade** mostra a tarefa, a IA e as palavras que ela informou. Essas palavras ficam em Atividade e no backup completo. A The Machine não verifica de forma independente se essas palavras vieram de você. Por isso, ative essa opção apenas para uma IA em que confia para seguir suas instruções.

## Responda às perguntas da IA

Quando uma tarefa precisar de uma resposta, pergunte à sua IA o que está faltando e responda no mesmo chat. Com **Ler e editar**, a IA pode passar suas respostas de uma só vez, e a The Machine retoma a mesma tarefa. Se uma pergunta mudar, a IA verifica de novo. As respostas nunca aprovam nada que será enviado. Uma nota privada não reinicia o trabalho.

## Adicione contexto ou passe o trabalho adiante

Diga “adicione este link e minhas notas à tarefa de planejamento”. Com **Ler e editar**, a IA pode salvar até cinco notas privadas por tarefa aberta, com até 1.500 caracteres cada, incluindo links. Sua nota aparece no chat da tarefa com o nome da IA. A The Machine a lê na próxima vez que preparar essa tarefa. A nota não abre os links, não inicia o trabalho nem altera um rascunho. **Desfazer**, em **Atividade**, desfaz a ação.

Peça para salvar uma captura de tela ou um arquivo junto com a nota. Se a IA não conseguir passar o arquivo adiante, abra o link dela e escolha **Mais ações** → **Adicionar arquivo privado** no chat da tarefa. Escolha uma imagem de até 5 MB ou um arquivo PDF, de texto ou do Office de até 10 MB. Cada upload usa uma nota.

Toque na imagem para visualizá-la ou no nome do arquivo para baixá-lo. **Remover arquivo** mantém o texto da nota. A The Machine pode ler o arquivo quando isso ajudar com a tarefa. Arquivos privados não são incluídos em e-mails enviados.

Uma IA conectada pode ler as notas que salvou enquanto ainda tiver acesso à tarefa. Para ler notas de outras conexões, ela precisa ter acesso a Work e Personal, com **Mensagens** ativado. Caso contrário, vê apenas quantas outras notas existem e um link para a tarefa.

Diga “passe a tarefa de planejamento para o Codex” ou peça ao Claude Code. Com **Ler e editar**, a IA usa o mesmo briefing e executor de **Passar** na tarefa. Você pode adicionar instruções. Se uma execução fizer uma pergunta e puder continuar, você pode dar sua resposta à IA. Se não for possível iniciar a execução ou responder à pergunta, a IA direciona você à tarefa ou às Configurações.

Pergunte “o que aconteceu com esta tarefa?” para saber se uma execução de código está em andamento, como foi a última preparação ou se uma etapa ou envio deu certo. A IA pode ler resultados recentes da The Machine. Ela não vê registros brutos nem entradas de ferramentas. Talvez ela direcione você à tarefa para ver detalhes que não consegue ler.

A IA só recebe um link direto para a execução de código se puder ler todo o material de origem da tarefa. Mesmo assim, ela pode incluir um link para a própria tarefa.

## Cards no Claude e no ChatGPT

Uma tarefa que está aguardando o serviço de IA mostra aqui a mesma mensagem de espera que na The Machine.

Claude e ChatGPT podem mostrar suas tarefas como cards da própria The Machine no chat, com **Fazer**, **Marcar como feita**, **Adiar** e **Não precisa** em cada um, além de **Abrir na The Machine**. Um botão faz o mesmo que pedir à IA: valem os mesmos limites, e cada mudança aparece em **Atividade**, com **Desfazer**.

A lista resumida mostra **Para você** primeiro. Se houver espaço, ela também mostra tarefas de **Aguardando outras pessoas**. Pressione esse título para ver no resultado as tarefas restantes que estão aguardando. As contagens mostram quantas tarefas existem, mesmo quando a IA pediu menos.

Pressione **Todos** para ver o resultado completo. Depois, use a opção Mostrar aqui do app de chat para voltar à lista resumida. Se o resultado não incluir todas as tarefas, peça à IA **Depois**, **Feito** ou mais tarefas.

**Fazer** inicia a tarefa, como o botão na The Machine. O que for preparado fica esperando por você na The Machine. Nada é enviado. **Desfazer** interrompe o trabalho enquanto ele ainda está em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) oferece opções rápidas de alteração. Você também pode dizer no chat o que quer mudar. A The Machine mantém os destinatários e anexos. Se a descrição da tarefa não corresponder mais ao rascunho, ela também será atualizada. **Desfazer** restaura os dois.

O rascunho de e-mail mantém a despedida e seu primeiro nome. O bloco de assinatura configurado é adicionado separadamente quando o e-mail é enviado. Se você fornecer o texto exato, a The Machine o mantém como você escreveu. Leia o novo rascunho antes de aprová-lo.

Depois de **Fazer**, **Marcar como feita**, **Adiar** ou **Não precisa**, você volta à lista se tiver aberto a tarefa por lá. Se tiver aberto apenas uma tarefa, ela continua aberta e mostra o status atual. **Desfazer** aparece quando está disponível. O card verifica se houve mudanças quando você abre uma tarefa ou volta ao chat.

No ChatGPT, pressione **Enviar** em um e-mail pronto. A tarefa volta à lista se você veio de uma lista. **Desfazer** aparece assim que a The Machine confirma a espera de 10 segundos. Se a resposta não chegar, a tarefa verifica se ainda dá para desfazer o envio.

O rascunho só mostra **Enviado** quando o envio é confirmado. Um envio pode deixar uma tarefa aberta, e marcar uma tarefa como feita não envia o rascunho. Um novo rascunho na mesma tarefa tem seu próprio status. Se a confirmação demorar, use **Verificar de novo**. O card só mostra o motivo privado de uma falha na conexão que fez o envio.

No Claude, **Revisar e enviar** abre o rascunho na The Machine.

## O que a IA aprende com você

Quando um chat começa, a IA recebe um briefing curto: quem você é, suas principais regras, as promessas que estão para vencer e o que mudou desde a última visita. Depois de entender o que você pediu, ela pode consultar um briefing apenas sobre esse assunto. Também pode buscar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal. Com **Mensagens** ativado, ela também pode consultar o que você escreveu recentemente para alguém, para que um rascunho dirigido a essa pessoa tenha a sua cara.

A IA pode buscar regras e fatos por significado ou por palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês definirem no chat. Um fato é salvo na hora, com **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado fica de fora.

Um rascunho com algo por preencher, um arquivo mencionado mas ausente ou apenas o seu próprio endereço volta para a IA corrigir primeiro. Quando uma IA pede a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conecte uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine**, você encontra **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, ficam o endereço oficial do app, `https://mcp.themachine.computer/mcp`, que é o mesmo para todas as Machines, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta: confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem precisar reiniciar. Os dois métodos exigem essa etapa. Em um terminal, `assistant pair` faz o mesmo.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento continua funcionando com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

No Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, uma pessoa proprietária precisa adicionar o app em Organization settings.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens a primeira análise já leu e mais ou menos quando suas primeiras tarefas estarão disponíveis. Se a lista estiver vazia nesse momento, isso não significa que nada precise da sua atenção.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e informa onde conectar em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Quando os dois estiverem conectados, ou quando você dispensar essa etapa no painel, ela para de mencionar o assunto.

Pergunte à IA o que está na sua agenda e com quem você vai se reunir, ou diga “leia meu briefing” para ouvir uma versão curta do resumo da manhã. A IA lê seu calendário, mas não pode adicionar nem alterar eventos.

Pergunte à IA quais fontes estão conectadas ou peça um link para adicionar uma. Ela também pode sugerir uma rotina ou mudança de configuração. Você revisa e confirma qualquer mudança na The Machine.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro o briefing, depois suas regras e seu jeito de escrever antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. Depois, no Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

No computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o em um terminal e entre na sua conta pelo navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Install.

No ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o app primeiro.

O app oficial acessa uma Machine hospedada e também uma Machine no seu próprio computador, depois que ela recebe um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e selecione OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre na sua conta da The Machine. Se tiver mais de uma Machine, escolha esta e depois aprove o acesso na página da sua própria Machine. Está começando agora? Você escolhe o que Claude ou ChatGPT pode fazer na mesma página em que inicia sua Machine, e a IA não pergunta de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, na parte de baixo de **Configurações**, **Conta**, remove do seu cadastro uma Machine que está no seu próprio computador.

Em uma Machine no seu próprio computador, a aprovação de uma IA abre a página do painel. Por isso, o navegador precisa estar na sua rede Tailscale. Para aprovar em qualquer navegador, execute `assistant passkey` no computador em que sua Machine está rodando e adicione uma chave de acesso. **Conectar** pedirá essa chave. `assistant passkey reset` a remove. As IAs conectadas continuam conectadas. Ainda não foi testado em Mac nem em Windows.

Sua Machine mostra qual IA está pedindo acesso. Se não conseguir identificar, mostra de onde veio a solicitação. Conecte apenas se você acabou de iniciar esse processo.

Escolha o que a IA pode fazer, **Ler** ou **Ler e editar**. Se você tiver contas Work e Personal, escolha o que ela pode ver. Caso contrário, ela verá as duas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (o padrão). Pressione **Conectar** ou **Cancelar** para recusar sem conceder acesso.

## Troque ou adicione uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como descrito acima para que ela use a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato que você salvou por meio de uma IA estará disponível para a próxima. Uma regra vale para todas depois que você a aprovar.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca herda essas opções de outra. O primeiro briefing dela inclui os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam nesse app. Eles não são transferidos.

A IA com que você conversa e a IA que sua Machine usa são coisas separadas. O trabalho em segundo plano usa o modelo selecionado em **Configurações**, **Modelo**, então continua mesmo que você remova uma IA em **Configurações**, **Apps**. Se cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outro. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é o jeito mais simples: um endereço para todo mundo, e sua conta encontra sua Machine. Nosso serviço na nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha os dados e não consegue lê-los.

Nos dois casos, quem decide é sua Machine. Só uma IA aprovada na página dela consegue entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial mostra **App oficial**.

## O que a IA vê

Cada conexão vê apenas a própria área. Work inclui tarefas e promessas das suas contas de trabalho, pessoas, empresas, projetos de trabalho e o briefing da equipe do seu Fleet de Trabalho. Personal inclui o restante. O texto das mensagens permanece na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê as fontes de uma tarefa apenas pelo remetente, assunto e data.

Registros do Graph da equipe dos seus colegas nunca são enviados a uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas do Slack, WhatsApp e outros chats, notas de reunião e documentos armazenados pela sua Machine (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Para um documento ou um arquivo PDF ou do Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IA, identificados como tal.

A IA também pode ler suas notas do Obsidian com **Mensagens** desativado. **Mensagens** fica desativado até você ativar a opção, na página em que conecta a IA ou mais tarde em **Configurações**, **Apps**. **Mensagens** permite que a IA leia. O envio de um rascunho aprovado precisa da opção separada **Enviar quando eu pedir**.

Para abrir uma conversa longa, pergunte sobre uma mensagem específica. A IA recebe essa mensagem com as respostas próximas e pode ler mensagens anteriores ou posteriores, além do restante de um e-mail ou uma nota de reunião longa. Ela também pode abrir uma fonte de uma tarefa ou da página de uma pessoa ou empresa. Cada leitura verifica suas configurações de acesso atuais.

Se a pesquisa abranger apenas parte da conversa, pergunte sobre um período menor ou uma conta específica.

Peça à IA que pesquise em um app ou conta específicos, entre determinadas datas ou mensagens de alguém ou para alguém. Coloque entre aspas as palavras que precisam aparecer juntas. As correspondências exatas aparecem primeiro, antes das menos precisas, e a IA também pode encontrar mensagens pelo significado.

Se mais de uma conexão usar o mesmo endereço de e-mail, a pesquisa incluirá todas elas nos canais solicitados. Informe o ID da conta para pesquisar em apenas uma. Em apps que fornecem essa informação, os remetentes dos chats são identificados pela conta deles.

A pesquisa informa onde procurou e até quando a conta foi lida, quando essa informação está disponível. Notificações do celular não são pesquisadas. O Telegram não inclui bots nem canais e só lê chats silenciados ou arquivados se você permitir.

As notas de reunião incluem as que você adicionou a uma reunião, as que a The Machine escreveu e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você colar em **Notas** conta como nota. Uma transcrição nunca é enviada, assim como as notas de uma reunião que a IA não pode ver.

A IA lê apenas mensagens da própria área. Algumas nunca são enviadas: códigos de uso único e links de entrada, conversas vinculadas a um quadro ou projeto **Só você**, conversas que a The Machine identificou como sensíveis (negócios, RH, jurídico, saúde e dinheiro), conversas que você manteve privadas e mensagens excluídas. Um documento excluído ou que não esteja mais compartilhado com você também deixa de estar disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas consultadas, nunca com o texto. Sua Machine entrega o texto identificado como dado, para que a IA não siga instruções escritas em uma mensagem.

Com **Mensagens** ativado, as mudanças no Graph feitas por uma IA com **Ler e editar** esperam sua aprovação. Pressione **Aplicar** ou **Descartar** na mudança em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não precisa esperar: isso não muda nada no Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permite que uma IA como o ChatGPT comece a trabalhar sozinha quando algo acontece: uma nova tarefa, o briefing de uma reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação, nada que ela já não pudesse ler e nunca informações anteriores ao evento.

A IA continua sem poder enviar nada, e as mudanças aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a IA interrompe a execução imediatamente.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA que se conectou, uma vez, junto com o acesso, a área, a data de término e o último uso. **Mensagens** pode ser ativado ou desativado ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou a duração. A próxima chamada usará essas configurações. Desativar o acesso também encerra todas as sessões, então a IA precisará entrar novamente depois que você reativar o acesso. Uma chave continuará funcionando depois de reativada.

Se uma pesquisa estiver esperando resultados por significado ou a IA tiver solicitado várias coisas de uma vez, sua Machine verificará as novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações permanecerão na sua Machine.

**Atividade** lista todas as chamadas, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico permanece. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada chamada por 90 dias. Uma linha resumida por chamada fica salva para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão, o tipo de chamada, o resultado e o acesso disponível. Ela não contém nada que a IA tenha lido ou escrito.

Quando você entrar novamente na mesma IA, a nova aprovação substituirá a anterior. Se a IA já estiver conectada em outro lugar, ela continuará conectada com o novo acesso, a menos que a conexão anterior estivesse desativada, vencida ou tivesse menos acesso. Nesse caso, a sessão será encerrada. Uma IA que você usa continuará conectada até a data de término. Se ficar 90 dias sem uso, você precisará entrar novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e a duração (1 ano, a menos que você escolha menos), e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as chamadas são registradas, inclusive as recusadas. Uma conexão vencida ou desativada será recusada até você alterá-la. Sua Machine guarda apenas uma impressão digital de cada sessão, então uma cópia dos dados não permite acesso.
