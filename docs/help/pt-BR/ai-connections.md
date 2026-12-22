---
title: Conectar outras IAs
area: connections
summary: Permita que Claude, ChatGPT, Cursor, Codex ou GBrain leiam suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar, adiar ou marcar tarefas como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, machine/fleet/pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: e7903a9f3a54d172
---
## O que outra IA pode fazer

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens lidas durante a preparação, inclusive as relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades ficam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

A IA vê cada tarefa no mesmo lugar em que ela aparece na sua lista de **Tarefas**, com o mesmo status: uma tarefa que parece feita aparece junto das concluídas, não das abertas.

Pergunte quem ainda está devendo algo a você, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre uma pessoa e a IA verá os fatos e os trechos de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, a IA também vê o que sua Machine escreveu com base nas suas mensagens, como a forma como uma promessa foi cumprida. Uma conexão com acesso apenas a Trabalho ou Pessoal vê somente essa parte. O que estiver relacionado a uma mensagem que você manteve privada não aparece.

Com **Ler e editar**, a IA também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou adicionar um trecho ao resumo de alguém.

A IA também pode marcar uma tarefa aberta como feita quando você pedir, por exemplo, "marque a tarefa do contrato como feita". Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrá-la como feita, como acontece quando você mesmo a marca como feita. A tarefa indica qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou se houver um envio agendado, e pode marcar no máximo 20 por dia.

Diga "vamos revisar minhas tarefas" para passar por elas uma a uma, na ordem de **Para você**, com cada rascunho completo. Você decide o que acontece com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com um limite de 20 por dia. **Não precisa**, **Renomear** e **Mover** são marcados como alterações, então seu app de IA pode pedir sua confirmação antes.

A IA também pode marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com um limite de 20 por dia. As rotinas exigem uma conexão com acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada alteração aparece em **Atividade** com **Desfazer**. Desfazer uma tarefa marcada como feita a reabre, assim como **Desfazer** no app. Desfazer um adiamento restaura a tarefa, desfazer uma renomeação restaura o título anterior e desfazer uma mudança a devolve ao lugar original. Desfazer uma promessa a reabre. A opção **Não precisa** pode ser desfeita por 5 minutos, como no app.

Como no app, desfazer não apaga o que uma página de tarefa compartilhada ou seu Fleet já viu. A IA nunca mescla, exclui ou compartilha registros. O que ela salva é marcado como **IA:** com o nome dela, e sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho espera sua aprovação. Pressione **Enviar** você mesmo ou permita que uma IA conectada envie um e-mail pronto quando você pedir.

## Enviar quando eu pedir

Em **Configurações**, abra **Apps**, selecione **Mudar** na IA conectada e ative **Enviar quando eu pedir**. Essa opção fica desativada em todas as conexões, novas e existentes. Para enviar pelo chat, também é preciso ativar **Ler e editar** e **Mensagens**.

Peça à IA para mostrar ou ler o e-mail completo, incluindo De, Para, assunto, mensagem, assinatura e qualquer resposta citada. Depois, diga “envie” no mesmo chat. A IA precisa ter lido exatamente essa versão nos últimos 30 minutos. Se algo mudar ou não puder ser mostrado por completo, revise o e-mail novamente ou use **Enviar** na The Machine.

Se sua Machine já tiver respondido àquele e-mail exato, da mesma conta e para os mesmos destinatários, a IA poderá informar quando isso aconteceu e incluir um link para a tarefa anterior, se tiver acesso a ela. Você ainda pode enviar um follow-up.

O e-mail espera pelo menos 30 segundos. Antes do início do envio, peça à IA para desfazê-lo ou use **Desfazer** em **Atividade** ou no chat da tarefa. Se você retirar da IA a permissão para enviar o e-mail, ele volta a ser um rascunho, desde que o envio ainda não tenha começado. Cada conexão pode deixar até cinco envios na fila por hora.

**Resultados e perguntas**, em Notificações, controla onde você recebe avisos sobre cada envio. Uma notificação do Telegram leva à tarefa, onde você pode desfazer o envio. Você pode ativar o envio mesmo com as notificações desativadas. A IA pode verificar se o recebimento foi confirmado.

**Atividade** mostra a tarefa, a IA e as palavras que ela informou. Essas palavras ficam em **Atividade** e no backup completo. A The Machine não verifica por conta própria se as palavras vieram de você, então só ative essa opção para uma IA em que confia para seguir suas instruções.

## Responder às perguntas da IA

Quando uma tarefa precisar de uma resposta, pergunte à sua IA o que está faltando e responda no mesmo chat. Com **Ler e editar**, ela pode repassar suas respostas de uma só vez, e a The Machine retoma a mesma tarefa. Se uma pergunta tiver mudado, a IA verifica novamente. As respostas nunca aprovam nada que será enviado. Uma nota privada não reinicia o trabalho.

## Adicionar contexto ou passar o trabalho

Diga “adicione este link e minhas notas à tarefa de planejamento”. Com **Ler e editar**, a IA pode salvar até cinco notas privadas por tarefa aberta, com até 1.500 caracteres cada, incluindo links. Sua nota aparece no chat da tarefa com o nome da IA. A The Machine a lê na próxima vez que preparar a tarefa. Ela não abre os links, inicia o trabalho nem altera um rascunho. **Desfazer**, em **Atividade**, desfaz essa ação.

Peça para salvar uma captura de tela ou um arquivo junto com a nota. Se a IA não conseguir repassar o arquivo, acesse o link e escolha **Mais ações** → **Adicionar arquivo privado** no chat da tarefa. Escolha uma imagem de até 5 MB ou um PDF, arquivo de texto ou arquivo do Office de até 10 MB. Cada envio usa uma nota.

Toque na imagem para visualizá-la ou no nome do arquivo para baixá-lo. **Remover arquivo** mantém o texto da nota. A The Machine pode ler o arquivo quando ele for útil para essa tarefa. Arquivos privados não são incluídos em e-mails enviados.

Uma IA conectada pode ler as notas que salvou enquanto ainda tiver acesso à tarefa. Para ler notas de outras conexões, ela precisa ter acesso a Trabalho e Pessoal, com **Mensagens** ativado. Caso contrário, verá apenas quantas outras notas existem e um link para a tarefa.

Diga “passe a tarefa de planejamento para o Codex” ou peça ao Claude Code. Com **Ler e editar**, a IA usa o mesmo resumo e executor de **Passar** na tarefa. Você pode adicionar instruções. Se uma execução fizer uma pergunta e puder continuar, você pode dar sua resposta à IA. Se ela não puder iniciar ou aceitar uma resposta, a IA direcionará você à tarefa ou às Configurações.

Pergunte “o que aconteceu com esta tarefa?” para saber se uma execução de programação está em andamento, como foi a última preparação ou se uma etapa ou envio funcionou. A IA pode ler resultados recentes da The Machine. Ela não vê registros brutos nem entradas das ferramentas. Se não puder ler algum detalhe, poderá direcionar você à tarefa.

A IA só recebe um link direto para a execução de programação se puder ler todo o material de origem da tarefa. Ela ainda pode incluir um link para a própria tarefa.

## Cartões no Claude e no ChatGPT

Uma tarefa aguardando o serviço de IA mostra aqui a mesma mensagem de espera que aparece na The Machine.

Claude e ChatGPT podem mostrar suas tarefas no chat como cartões próprios da The Machine, com **Fazer**, **Marcar como feito**, **Adiar** e **Não precisa** em cada cartão, além de **Abrir na The Machine**. Um botão faz o mesmo que pedir a ação à IA: valem os mesmos limites e cada alteração aparece em **Atividade** com **Desfazer**.

A lista resumida mostra primeiro **Para você**. Se houver espaço, também mostra tarefas de **Aguardando outras pessoas**. Pressione esse título para ver no resultado as outras tarefas que ainda estão aguardando. Os números mostram quantas tarefas existem, mesmo quando a IA pediu menos.

Pressione **Todos** para ver o resultado completo e use a opção Mostrar aqui do seu app de chat para voltar à lista resumida. Se o resultado não incluir algumas tarefas, peça à IA **Depois**, **Feito** ou mais tarefas.

**Fazer** inicia a tarefa, como o botão na The Machine. O que ela preparar espera por você na The Machine. Nada é enviado. **Desfazer** interrompe a tarefa enquanto ela ainda estiver em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) oferece alterações rápidas, ou você pode dizer no chat o que quer mudar. A The Machine mantém os destinatários e os anexos. Se a descrição da tarefa não corresponder mais ao rascunho, ela também será atualizada. **Desfazer** restaura os dois.

O rascunho de e-mail mantém a despedida e seu primeiro nome. Sua assinatura configurada é adicionada separadamente no envio. Se você fornecer o texto exato, a The Machine o mantém como foi escrito. Leia o novo rascunho antes de aprová-lo.

Depois de **Fazer**, **Marcar como feito**, **Adiar** ou **Não precisa**, você volta à lista se tiver aberto a tarefa por lá. Se tiver aberto uma única tarefa, ela continua aberta e mostra o estado atual. **Desfazer** aparece quando estiver disponível. O cartão verifica se houve alterações quando você abre uma tarefa ou volta ao chat.

No ChatGPT, pressione **Enviar** em um rascunho de e-mail pronto. Se você veio de uma lista, a tarefa volta para ela. **Desfazer** aparece quando a The Machine confirma a espera de 10 segundos. Se a resposta se perder, a tarefa verifica se ainda dá tempo de desfazer.

O rascunho mostra **Enviado** somente quando o envio é confirmado. Um envio pode deixar uma tarefa aberta, e marcar uma tarefa como feita não envia o rascunho. Um novo rascunho na mesma tarefa tem seu próprio status. Se a confirmação demorar, use **Verificar de novo**. O cartão informa o motivo de uma falha somente na conexão que enviou o e-mail.

No Claude, **Revisar e enviar** abre o rascunho na The Machine.

## O que a IA aprende com você

Quando um chat começa, a IA recebe um resumo curto: quem você é, suas principais regras, promessas que estão vencendo e o que mudou desde a última vez que ela acessou sua Machine. Quando souber o que você pediu, ela poderá consultar um resumo apenas sobre esse assunto. Ela também pode pesquisar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal. Com **Mensagens** ativado, ela também pode consultar o que você escreveu recentemente para alguém, para que um rascunho para essa pessoa soe como você.

A IA pode pesquisar regras e fatos pelo significado ou por palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, a IA pode salvar o que você decidir no chat. Um fato é salvo imediatamente, e você pode usar **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. A regra nunca muda a forma como você escreve.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e qual foi o resultado. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado não aparece.

Um rascunho com algo que ainda precisa ser preenchido, um arquivo mencionado mas ausente ou somente seu próprio endereço volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você receberá apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine**, em **Use a The Machine na sua IA**, aparecem **Adicionar no ChatGPT**, **Adicionar no Claude** e **Adicionar ao Le Chat**. Em **Ou adicione por endereço**, você encontra o endereço único do app oficial para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta: confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine faz o pareamento automaticamente, sem precisar reiniciar. As duas formas exigem essa etapa. Em um terminal, `assistant pair` faz o mesmo.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento à sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para usar o Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), pressione Add e conecte a The Machine em Connectors. Nos planos Team e Enterprise, um proprietário precisa adicioná-la em Organization settings.

Para usar o Le Chat, pressione **Adicionar ao Le Chat**. O endereço do app oficial será copiado e a página Connectors do Le Chat será aberta. Pressione New connector e depois Add custom connector, cole o endereço em Server, dê o nome The Machine e pressione Add connector. Em seguida, o Le Chat pedirá que você faça login.

A opção Adicionar no Claude inclui as habilidades da The Machine. Elas dizem ao Claude quando usar sua Machine: primeiro o resumo, depois suas regras e seu estilo, antes de criar qualquer rascunho.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens a primeira análise já leu e quando suas primeiras tarefas devem aparecer. Se a lista estiver vazia, isso não significa que ainda não há nada que precise da sua atenção.

Se seu e-mail ou calendário ainda não estiver conectado, a IA saberá disso e indicará onde conectar em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Depois que os dois estiverem conectados ou que você dispensar essa etapa no painel, ela deixa de mencionar o assunto.

Pergunte à IA o que está na sua agenda e com quem você vai se reunir, ou diga “leia meu resumo” para ouvir uma versão curta do resumo da manhã. Ela lê seu calendário, mas não pode adicionar nem alterar eventos.

Pergunte à IA quais fontes estão conectadas ou peça um link para adicionar uma. Ela também pode sugerir uma rotina ou uma mudança nas configurações. Você revisa e confirma qualquer alteração na The Machine.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add. Um conector personalizado não inclui as habilidades: pressione **Baixar a habilidade** em **Ou adicione por endereço** e, no Claude, abra Customize, Skills e faça o upload.

Em um computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o em um terminal e faça login no navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Install.

Para usar o ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise autorizá-lo primeiro.

O app oficial se conecta a uma Machine hospedada e a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço, escolha OAuth, confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você faça login com sua conta da The Machine. Se tiver mais de uma Machine, escolha uma e aprove o acesso na página da própria Machine. Está começando agora? Você escolhe o que Claude ou ChatGPT pode fazer na mesma página em que inicia sua Machine, e a IA não pergunta novamente. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove do seu conta uma Machine no seu próprio computador.

Em uma Machine no seu próprio computador, a aprovação de uma IA abre a página do painel, então o navegador precisa estar conectado à sua rede Tailscale. Para aprovar em qualquer navegador, execute `assistant passkey` no computador onde sua Machine está rodando e adicione uma chave de acesso. **Conectar** pedirá essa chave. `assistant passkey reset` a remove; as IAs conectadas continuam conectadas. Ainda não foi testado em Mac nem em Windows.

Sua Machine mostra qual IA está pedindo acesso. Se não conseguir identificá-la, mostra de onde veio o pedido: só conecte se você acabou de iniciar essa ação.

Escolha o que a IA pode fazer, **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Caso contrário, ela terá acesso a ambas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (a opção padrão). Pressione **Conectar** ou **Cancelar** para recusar sem fazer alterações.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima e ela poderá usar a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato que você salvar usando uma IA estará disponível para a próxima. Uma regra vale para todas depois que você a aprovar.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma nova IA nunca herda essas permissões de outra. O primeiro resumo da nova IA considera os últimos 7 dias.

Seus chats no Claude ou ChatGPT continuam nesses apps. Eles não são transferidos.

A IA com que você conversa e a IA usada pela sua Machine são coisas diferentes. O trabalho em segundo plano usa o modelo em **Configurações**, **Modelo**, então continua mesmo se você remover uma IA em **Configurações**, **Apps**. Se cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outro. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais fácil: um endereço para todos, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha o conteúdo e não consegue lê-lo.

Nos dois casos, quem decide é sua Machine. Só uma IA aprovada na página dela pode entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial mostra **App oficial**.

## O que a IA pode ver

Uma conexão só vê os dados da área dela. Trabalho inclui tarefas e promessas das suas contas de trabalho, pessoas, empresas, projetos e o resumo da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê apenas o remetente, o assunto e a data das fontes de uma tarefa.

Registros do Graph da equipe dos seus colegas nunca são enviados a uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas no Slack, WhatsApp e outros chats, notas de reunião e documentos guardados pela sua Machine (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Em um documento ou em um PDF ou arquivo do Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IA, identificados como tais.

A IA também pode ler suas notas do Obsidian com **Mensagens** desativado. **Mensagens** fica desativado até você ativá-lo na página de conexão ou depois, em **Configurações**, **Apps**. **Mensagens** permite que a IA leia. O envio de um rascunho aprovado exige que a opção separada **Enviar quando eu pedir** esteja ativada.

Para abrir uma conversa longa, pergunte sobre uma mensagem específica. A IA recebe essa mensagem com as respostas próximas e pode ler mensagens anteriores ou posteriores, além do restante de um e-mail ou de uma nota de reunião longa. Ela também pode seguir uma fonte de uma tarefa ou da página de uma pessoa ou empresa. Cada leitura verifica suas configurações de acesso atuais.

Se a pesquisa abranger apenas parte da conversa, pergunte sobre um intervalo menor ou uma conta específica.

Peça à IA para pesquisar em um app ou conta específicos, entre determinadas datas ou por mensagens enviadas por alguém ou para alguém. Coloque entre aspas as palavras que precisam aparecer juntas. Os resultados exatos aparecem primeiro, mas a IA também pode encontrar mensagens pelo significado.

Se mais de uma conexão usar o mesmo endereço de e-mail, a pesquisa incluirá todas elas nos canais que você especificou. Informe o ID da conta para pesquisar apenas uma. Os remetentes de chats são identificados pela conta quando o app fornece essa informação.

A pesquisa informa onde procurou e até que data a conta foi lida, quando essa informação está disponível. Notificações do celular não são pesquisadas. O Telegram exclui bots e canais e só lê chats silenciados ou arquivados se você tiver autorizado.

As notas de reunião incluem as que você adicionou a uma reunião, as que a The Machine escreveu e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você colar em **Notas** também conta como nota. Uma transcrição nunca é enviada, assim como as notas de uma reunião que a IA não pode ver.

A IA só lê mensagens da área dela. Algumas nunca são enviadas: códigos de uso único e links de login, conversas vinculadas a um quadro ou projeto **Só você**, conversas que a The Machine identificou como confidenciais (negócios, RH, jurídico, saúde, dinheiro), conversas que você manteve privadas e mensagens excluídas. Um documento excluído ou que não esteja mais compartilhado com você também não fica disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas consultadas, nunca com o texto. Sua Machine repassa o texto identificado como dado, então a IA não deve seguir instruções escritas em uma mensagem.

Enquanto **Mensagens** estiver ativado, as alterações no Graph feitas por uma IA com **Ler e editar** aguardam sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como desnecessária não exige aprovação: isso não altera nada no seu Graph e **Desfazer** reverte a ação.

## Eventos

**Eventos** permite que uma IA como o ChatGPT comece a trabalhar sozinha quando algo acontecer: uma nova tarefa, o resumo de uma reunião de amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação, nada que já não pudesse ler e nunca informações anteriores ao evento.

A IA continua sem poder enviar nada, e suas alterações aparecem em **Atividade** com **Desfazer**. Desativar um evento ou a própria IA interrompe a ação imediatamente.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, uma vez, com o nível de acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou por quanto tempo ele dura. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todos os logins, então a IA precisará entrar novamente depois que você reativá-lo. Uma chave volta a funcionar quando o acesso é reativado.

Se uma pesquisa estiver aguardando resultados por significado ou se a IA tiver pedido várias coisas ao mesmo tempo, sua Machine verificará as novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações continuarão na sua Machine.

**Atividade** lista todas as chamadas, inclusive as recusadas. **Desativar agora** pausa a IA: todos os logins são encerrados, mas o histórico continua. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada chamada por 90 dias. Um registro resumido de cada chamada fica para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de chamada, o resultado e o acesso disponível. O registro não inclui nada que a IA tenha lido ou escrito.

Quando você entrar novamente na mesma IA, a nova aprovação substituirá a anterior. Se a IA já tiver uma sessão iniciada, ela continuará conectada com o novo acesso, a menos que o acesso anterior estivesse desativado, expirado ou permitisse menos coisas. Nesse caso, a sessão será encerrada. Uma IA que você usa continua conectada até a data de término. Se não for usada por 90 dias, pedirá que você entre novamente.

O carregador de chats de programação do plugin do Claude entra na própria página, que pergunta apenas por quanto tempo. Ele não pode ler nada. Depois, pressione **Mudar** nele e ative **Enviar chats de programação**: os chats do Claude Code e do Codex desse computador serão adicionados como notas que só você pode ver. Eles ajudam você a consultar conversas anteriores, mas nunca criam nem concluem uma tarefa, nem contam como uma promessa.

Se os chats do Claude Code ou do Codex estiverem desativados na The Machine ou se você tiver apagado um chat, esse computador não o enviará.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e por quanto tempo ele vale (1 ano, a menos que você escolha um período menor) e pressione **Criar chave**. Copie a chave imediatamente: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as chamadas são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterar as configurações. Sua Machine mantém apenas uma impressão digital de cada login, então uma cópia dos dados não permite acessar nada.
