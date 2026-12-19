---
title: Conecte outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain lerem suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar tarefas, adiá-las ou marcá-las como feitas, além de fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: e35bd15ffb42c163
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefs da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça para a IA listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps compatíveis com prompts MCP também podem exibi-las como comandos de barra. Todas as mensagens lidas durante a preparação, incluindo mensagens relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

As IAs veem cada tarefa onde sua lista de **Tarefas** a exibe, com o mesmo status: uma tarefa que parece feita aparece junto das concluídas, não das abertas.

Pergunte quem ainda está devendo algo, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre alguém e a IA verá os fatos e as frases de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, as IAs também veem o que sua Machine escreveu com base nas suas mensagens, como a forma como uma promessa foi resolvida. Uma conexão que tenha acesso apenas a Trabalho ou Pessoal vê somente essa parte. O que depender de uma mensagem que você manteve privada fica de fora.

Com **Ler e editar**, elas também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou adicionar uma frase ao resumo de uma pessoa.

Elas também podem marcar uma tarefa aberta como feita quando você pedir, por exemplo: "marque a tarefa do contrato como feita". Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrar a tarefa como feita, assim como quando você mesmo a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. As IAs não podem marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio programado. O limite é de 20 por dia.

Diga "vamos passar pelas minhas tarefas" para analisar uma por uma na ordem de **Para você**, com cada rascunho completo. Você decide o que fazer com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com limite de 20 por dia para cada uma. Não precisa, Renomear e Mover são marcadas como alterações, então seu app de IA pode pedir sua confirmação antes.

As IAs também podem marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com limite de 20 por dia para cada uma. Para rotinas, a conexão precisa ter acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita a reabre, assim como **Desfazer** no app. Desfazer uma tarefa adiada faz com que ela volte, renomear restaura o título antigo e mover a leva de volta ao lugar anterior. Desfazer uma promessa a reabre. A opção Desfazer fica disponível por 5 minutos para Não precisa, como no app.

Assim como no app, Desfazer não desfaz o que uma página de tarefa compartilhada ou seu Fleet já viu. As IAs nunca mesclam, excluem ou compartilham registros. O que elas salvam é marcado como **IA:** seguido do nome delas, e sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho fica aguardando sua aprovação. Você pode pressionar **Enviar** ou dar permissão a uma IA conectada para enviar um e-mail pronto quando você pedir.

## Enviar quando eu pedir

Em **Configurações**, abra **Apps**, selecione **Mudar** na IA conectada e ative **Enviar quando eu pedir**. Essa opção fica desativada para todas as conexões novas e existentes. Para enviar pelo chat, também é preciso ativar **Ler e editar** e **Mensagens**.

Peça à IA para mostrar ou ler o e-mail inteiro, incluindo De, Para, assunto, mensagem, assinatura e qualquer resposta citada. Depois, diga “envie” no mesmo chat. A IA precisa ter lido exatamente essa versão nos últimos 30 minutos. Se algo mudar ou não puder ser exibido por completo, confira de novo ou use **Enviar** na The Machine.

Se sua Machine já tiver respondido àquele e-mail exato, da mesma conta e para os mesmos destinatários, a IA pode informar quando isso aconteceu e incluir um link para a tarefa anterior, se puder lê-la. Você ainda pode enviar um follow-up.

O e-mail aguarda pelo menos 30 segundos. Antes do início do envio, peça à IA para desfazê-lo ou use **Desfazer** em Atividade ou no chat da tarefa. Se você retirar da IA a permissão para enviar o e-mail, ele volta a ser um rascunho, desde que o envio ainda não tenha começado. Cada conexão pode enfileirar até cinco envios por hora.

**Resultados e perguntas**, em Notificações, define onde você recebe avisos sobre cada envio. Uma notificação do Telegram leva à tarefa, onde você pode desfazer o envio. Você pode ativar o envio mesmo com as notificações desativadas. A IA pode verificar se o envio foi confirmado.

**Atividade** mostra a tarefa, a IA e as palavras que ela informou. Essas palavras ficam em Atividade e no backup completo. A The Machine não verifica por conta própria se as palavras vieram de você. Por isso, só ative essa opção para uma IA em que confia para seguir suas instruções.

## Responda às perguntas dela

Quando uma tarefa precisar de uma resposta, pergunte à sua IA o que está faltando e responda no mesmo chat. Com **Ler e editar**, ela pode repassar suas respostas de uma só vez, e a The Machine retoma a mesma tarefa. Se uma pergunta tiver mudado, sua IA verifica de novo. As respostas nunca aprovam nada que será enviado. Uma nota privada não reinicia o trabalho.

## Adicione contexto ou passe o trabalho adiante

Diga “adicione este link e minhas notas à tarefa de planejamento”. Com **Ler e editar**, a IA pode salvar até cinco notas privadas por tarefa aberta, com até 1.500 caracteres cada, incluindo links. Sua nota aparece no chat da tarefa com o nome da IA. A The Machine a lê na próxima vez que preparar a tarefa. Ela não abre os links, inicia o trabalho nem altera um rascunho. **Desfazer**, em **Atividade**, cancela a alteração.

Uma conexão de IA pode ler as notas que salvou enquanto ainda tiver acesso à tarefa. Para ler notas de outras conexões, precisa ter acesso a Trabalho e Pessoal, com **Mensagens** ativado. Caso contrário, verá apenas quantas outras notas existem e um link para a tarefa.

Diga “passe a tarefa de planejamento para Codex” ou peça Claude Code. Com **Ler e editar**, a IA usa o mesmo brief e o mesmo runner que **Passar** na tarefa. Você pode adicionar instruções. Se um trabalho fizer uma pergunta e puder continuar, você pode dar sua resposta à IA. Se o trabalho não puder começar ou receber uma resposta, a IA direciona você à tarefa ou a Configurações.

Pergunte “o que aconteceu com esta tarefa?” para saber se um trabalho de programação está em andamento, como foi a última preparação ou se uma etapa ou envio deu certo. A IA pode ler resultados recentes da The Machine. Ela não vê registros brutos nem entradas de ferramentas. Pode direcionar você à tarefa para ver detalhes que não consegue ler.

A IA recebe um link direto para a execução de programação somente se puder ler todo o material de origem da tarefa. Mesmo assim, ela pode incluir um link para a própria tarefa.

## Cards no Claude e no ChatGPT

Uma tarefa aguardando o serviço de IA mostra aqui a mesma mensagem de espera que na The Machine.

Claude e ChatGPT podem exibir suas tarefas como cards próprios da The Machine no chat, com **Fazer**, **Marcar como feito**, **Adiar** e **Não precisa** em cada card, além de **Abrir na The Machine**. Um botão faz o mesmo que pedir à IA: os mesmos limites, e cada alteração aparece em **Atividade**, com **Desfazer**.

A lista curta mostra primeiro **Para você**. Se houver espaço, ela também mostra tarefas de **Aguardando outras pessoas**. Pressione esse título para exibir no resultado as tarefas restantes que aguardam outras pessoas. As contagens mostram quantas tarefas existem, mesmo quando a IA pediu menos.

Pressione **Todos** para ver o resultado completo. Depois, use a opção “Mostrar aqui” do seu app de chat para voltar à lista curta. Peça à IA **Depois**, **Feito** ou mais tarefas se elas não aparecerem no resultado.

**Fazer** inicia a tarefa, como o botão na The Machine. O que for preparado fica aguardando você na The Machine. Nada é enviado. Desfazer interrompe a tarefa enquanto ela ainda está em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) oferece opções rápidas de alteração. Você também pode dizer no chat o que quer mudar. A The Machine mantém os destinatários e anexos. Se a descrição da tarefa não corresponder mais ao rascunho, ela também será atualizada. Desfazer restaura os dois.

O rascunho de e-mail mantém a despedida e seu primeiro nome. Quando o e-mail é enviado, o bloco de assinatura configurado é adicionado separadamente. Se você fornecer o texto exato, a The Machine o mantém como foi escrito. Leia o novo rascunho de novo antes de aprová-lo.

Depois de **Fazer**, **Marcar como feito**, **Adiar** ou **Não precisa**, você volta à lista se tiver aberto a tarefa por ela. Se tiver aberto apenas uma tarefa, ela continua aberta e mostra o status atual. **Desfazer** aparece quando estiver disponível. O card verifica se houve mudanças quando você abre uma tarefa ou volta ao chat.

No ChatGPT, pressione **Enviar** em um e-mail pronto. Se você veio de uma lista, a tarefa volta para ela. **Desfazer** aparece quando a The Machine confirma a espera de 10 segundos. Se a resposta não chegar, a tarefa verifica se ainda dá tempo de desfazer o envio.

O rascunho só mostra **Enviado** quando o envio é confirmado. Um envio pode deixar uma tarefa aberta, e marcar uma tarefa como feita não envia o rascunho. Um novo rascunho na mesma tarefa tem status próprio. Se a confirmação demorar, use **Verificar de novo**. O card informa o motivo da falha somente para a conexão que fez o envio.

No Claude, **Revisar e enviar** abre o rascunho na The Machine.

## O que ela aprende com você

Quando um chat começa, a IA recebe um brief curto: quem você é, suas principais regras, promessas que estão vencendo e o que mudou desde a última vez. Depois de entender o que você pediu, ela pode receber um brief só sobre esse assunto. Também pode consultar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal. Com **Mensagens** ativado, também pode ver o que você escreveu para alguém recentemente, para que um rascunho para essa pessoa soe como você.

A IA pode buscar regras e fatos por significado ou por palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês decidirem no chat. Um fato é salvo na hora, com **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica aguardando em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e qual foi o resultado. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não resultou em uma tarefa. O que você manteve privado fica de fora.

Um rascunho que ainda precise ser preenchido, um arquivo mencionado que não esteja disponível ou um e-mail que tenha apenas seu próprio endereço como destinatário volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conecte uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine** ficam **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, ficam o endereço único do app oficial para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`. Ambos têm a opção **Copiar**.

Em uma Machine no seu próprio computador, primeiro pressione **Configurar**, em **Criar seu endereço**. Uma página da sua conta será aberta. Confira se o código exibido é o mesmo, confirme e escolha um nome. Sua Machine faz o pareamento sozinha, sem precisar reiniciar. Isso é necessário nos dois casos. Em um terminal, `assistant pair` faz o mesmo.

Quando a conta for compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para usar Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, o responsável precisa adicioná-la nas configurações da organização.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens já foram lidas na primeira análise e mais ou menos quando suas primeiras tarefas estarão disponíveis. Uma lista vazia nesse momento não significa que você ainda não tenha nada para fazer.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e informa onde conectar em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Depois que os dois estiverem conectados ou você dispensar essa etapa no painel, ela para de mencionar isso.

Pergunte à IA o que está na sua agenda e com quem você vai se reunir, ou diga “leia meu brief” para ouvir uma versão curta do resumo da manhã. Ela lê seu calendário, mas não pode adicionar nem alterar eventos.

Pergunte à IA quais fontes estão conectadas ou peça um link para adicionar uma. Ela também pode sugerir uma rotina ou uma mudança nas configurações. Você confere e confirma qualquer alteração na The Machine.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro o brief, depois suas regras e seu estilo antes de escrever qualquer coisa. Pressione **Baixar** ao lado de **habilidade do Claude**. No Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

Em um computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o em um terminal e entre na sua conta pelo navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Install.

Para usar ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir isso primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e selecione OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

No app oficial, a IA pede para você entrar com sua conta da The Machine. Se tiver mais de uma Machine, escolha uma e aprove o acesso na página da própria Machine. Se for sua primeira vez, escolha o que Claude ou ChatGPT poderá fazer na mesma página em que você inicia sua Machine. A IA não perguntará de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove do seu conta uma Machine que esteja no seu próprio computador.

Em uma Machine no seu próprio computador, aprovar uma IA abre a página do seu painel, então o navegador precisa estar na sua rede Tailscale. Para aprovar usando qualquer navegador, execute `assistant passkey` no computador em que sua Machine está e adicione uma passkey. Depois, **Conectar** pedirá essa passkey. `assistant passkey reset` a remove. As IAs conectadas continuam conectadas. Ainda não foi testado em um Mac nem no Windows.

Sua Machine mostra qual IA está pedindo acesso. Se não conseguir identificá-la, mostra de onde veio o pedido. Conecte somente se tiver iniciado esse processo.

Escolha o que a IA pode fazer, **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Caso contrário, ela terá acesso às duas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (o padrão). Pressione **Conectar** ou **Cancelar** para recusar o pedido.

## Troque ou adicione uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou migre para outra: conecte-a como explicado acima e ela usará a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato salvo por uma IA fica disponível para a próxima. Uma regra vale para todas depois que você a aprovar.

Para cada IA, você escolhe de novo o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca herda essas configurações de outra. O primeiro brief dela considera os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam nesses apps. Eles não são transferidos.

A IA com que você conversa e a IA usada pela sua Machine são coisas diferentes. O trabalho em segundo plano usa o modelo em **Configurações**, **Modelo**, então continua mesmo quando você remove uma IA em **Configurações**, **Apps**. Se cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outro plano. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todos, e sua conta encontra sua Machine. Nossa nuvem encaminha os pedidos e nunca armazena o conteúdo deles.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha os pedidos e não consegue lê-los.

Nos dois casos, quem decide é sua Machine. Só uma IA aprovada na página dela pode entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial mostra **App oficial**.

## O que ela vê

Uma conexão só vê o que corresponde à sua área. Trabalho inclui as tarefas e promessas das suas contas de trabalho, pessoas, empresas e projetos de trabalho, além do brief da equipe do seu Fleet de Trabalho. Pessoal inclui todo o resto. O texto das mensagens continua na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê as fontes de uma tarefa apenas pelo remetente, assunto e data.

Os registros do Graph da equipe dos colegas nunca são enviados a uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, chats do Slack, WhatsApp e outros apps, suas notas de reunião e os documentos que sua Machine mantém (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Em um documento, PDF ou arquivo do Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IA, identificados como tal.

Suas notas do Obsidian podem ser lidas mesmo com Mensagens desativado. Mensagens fica desativado até você ativá-lo, na página de conexão ou depois em **Configurações**, **Apps**. Mensagens permite que a IA leia. Para enviar um rascunho aprovado, é preciso ativar separadamente **Enviar quando eu pedir**.

Para abrir uma conversa longa, pergunte sobre uma mensagem específica. A IA recebe essa mensagem e as respostas próximas, e pode ler mensagens anteriores ou posteriores e o restante de um e-mail ou nota de reunião longa. Ela também pode seguir uma fonte na tarefa ou na página de uma pessoa ou empresa. Cada leitura confere suas configurações de acesso atuais.

Se uma busca cobrir apenas parte da conversa, pergunte sobre um intervalo menor de datas ou uma conta específica.

Peça à IA para procurar em um app ou conta específica, entre determinadas datas ou por mensagens de alguém ou enviadas para alguém. Coloque as palavras entre aspas quando elas precisarem aparecer juntas. Correspondências exatas aparecem antes das menos precisas, e a IA também pode encontrar mensagens pelo significado.

Se mais de uma conexão usar o mesmo endereço de e-mail, a busca incluirá todas elas nos canais que você especificar. Informe o ID da conta para pesquisar em apenas uma. Os remetentes de chats correspondem à identidade da conta quando o app fornece essa informação.

A busca informa onde procurou e até que data as mensagens da conta foram lidas, quando essa informação estiver disponível. Notificações do celular não são pesquisadas. O Telegram exclui bots e canais e só lê chats silenciados ou arquivados se você tiver permitido.

As notas de reunião incluem as que você adicionou a uma reunião, as que a The Machine escreveu e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você colar em **Notas** também conta como nota. Uma transcrição nunca é enviada, assim como as notas de uma reunião que a IA não pode ver.

A IA lê somente mensagens da área à qual tem acesso. Algumas nunca são compartilhadas: códigos de uso único e links de acesso; conversas vinculadas a um quadro ou projeto **Só você**; conversas que a The Machine identificou como confidenciais (negócios, RH, jurídico, saúde ou dinheiro); conversas que você manteve privadas; e mensagens excluídas. Um documento excluído ou que não esteja mais compartilhado com você também deixa de estar disponível.

Cada leitura aparece em **Atividade**, com o número de mensagens e as conversas consultadas, nunca com o texto. Sua Machine passa o texto como dados, então a IA não deve seguir instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as alterações no Graph feitas por uma IA com **Ler e editar** aguardam sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não precisa de aprovação: isso não altera seu Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permite que uma IA como ChatGPT comece a trabalhar sozinha quando algo acontecer: uma nova tarefa, um brief para a reunião de amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma explicação breve, sem nada que já não pudesse ler e sem informações anteriores ao evento.

A IA continua sem poder enviar nada, e as alterações aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a própria IA interrompe a ação imediatamente.

## Em Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, uma única vez, com o acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou a duração. A próxima solicitação já usará as novas configurações. A opção **Desativado** também encerra todas as sessões, então a IA precisará entrar de novo depois que você reativá-la. Uma chave continua funcionando quando for reativada.

Se uma busca estiver aguardando resultados por significado ou se a IA tiver pedido várias coisas ao mesmo tempo, sua Machine confere as novas configurações antes de devolver as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações ficam na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico continua disponível. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha resumida por solicitação é mantida para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso concedido. Ela não inclui nada que a IA tenha lido ou escrito.

Quando você entra de novo na mesma IA, a nova aprovação substitui a anterior. Se essa IA já tiver uma sessão aberta, ela continua conectada com o novo acesso, a menos que o acesso anterior estivesse desativado, expirado ou fosse mais restrito. Nesse caso, a sessão termina. Uma IA que você usa continua conectada até a data de término. Se ficar 90 dias sem uso, ela pedirá que você entre de novo.

Uma IA que não consegue entrar por conta própria pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e a duração (1 ano, a menos que você escolha um prazo menor) e pressione **Criar chave**. Copie a chave na hora, pois ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterar o acesso. Sua Machine mantém apenas uma impressão digital de cada sessão, então uma cópia dos dados não dá acesso a nada.
