---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain ler suas tarefas e seu Graph. Com Ler e editar, elas também podem adicionar tarefas, adiá-las, marcá-las como feitas e fazer mudanças que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 0927f27de21d7e5f
---
## O que outra IA pode fazer

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps compatíveis com prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens lidas durante a preparação, incluindo as relacionadas, precisam estar dentro do acesso a Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

A IA vê cada tarefa na lista de **Tarefas** em que ela aparece, com o mesmo status: as que parecem feitas ficam com as concluídas, não com as abertas.

Pergunte quem ainda está devendo algo, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre uma pessoa e a IA verá os fatos e as frases de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, a IA também vê o que sua Machine escreveu com base nas suas mensagens, como a forma como uma promessa foi cumprida. Uma conexão limitada a Trabalho ou Pessoal vê apenas essa parte. O que se baseia em uma mensagem que você manteve privada fica de fora.

Com **Ler e editar**, a IA também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags, ou acrescentar uma frase ao resumo de uma pessoa.

Quando você pedir, a IA também pode marcar uma tarefa aberta como feita, por exemplo: “marque como feita a tarefa do contrato”. Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrá-la como feita, assim como quando você mesmo a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio programado. O limite é de 20 por dia.

Diga “vamos passar pelas minhas tarefas” para revisar uma por uma, na ordem de **Para você**, com cada rascunho completo. Você decide o que acontece com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir: “adie a tarefa da fatura até segunda-feira”. Cada ação funciona como o botão correspondente no app, com limite de 20 de cada por dia. **Não precisa**, **Renomear** e **Mover** são registradas como mudanças, então seu app de IA pode pedir sua confirmação antes.

A IA também pode marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com limite de 20 de cada por dia. Para as rotinas, a conexão precisa ter acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada mudança aparece em **Atividade**, com **Desfazer**. Desfazer uma tarefa marcada como feita reabre a tarefa, assim como **Desfazer** no app. Desfazer um adiamento reabre a tarefa, desfazer uma renomeação restaura o título anterior e desfazer uma mudança de área devolve a tarefa à área original. Desfazer uma promessa a reabre. A opção **Desfazer** fica disponível por 5 minutos para **Não precisa**, como no app.

Assim como no app, a opção **Desfazer** não apaga o que uma página de tarefa compartilhada ou seu Fleet já viu. A IA nunca mescla, exclui ou compartilha registros. O que ela salva é marcado como **IA:**, com o nome dela, e sua Machine trata isso como uma informação fornecida pela IA, nunca como uma instrução sua.

Um rascunho espera sua aprovação. Pressione **Enviar** você mesmo ou dê permissão a uma IA conectada para enviar um e-mail pronto quando você pedir.

## Enviar quando eu pedir

Em **Configurações**, abra **Apps**, selecione **Mudar** na IA conectada e ative **Enviar quando eu pedir**. A opção fica desativada em todas as conexões, novas e existentes. Para enviar pelo chat, também é preciso ativar **Ler e editar** e **Mensagens**.

Peça à IA para mostrar ou ler o e-mail completo, incluindo De, Para, assunto, mensagem, assinatura e qualquer resposta citada. Depois, diga “envie” no mesmo chat. A IA precisa ter lido essa versão exata nos últimos 30 minutos. Se algo mudar ou não puder ser mostrado por completo, revise o e-mail novamente ou use **Enviar** na The Machine.

Se sua Machine já tiver respondido àquele e-mail exato, da mesma conta e para os mesmos destinatários, a IA poderá mostrar quando isso aconteceu e criar um link para a tarefa anterior, se tiver acesso a ela. Você ainda pode enviar um follow-up.

O e-mail espera pelo menos 30 segundos. Antes do início do envio, peça à IA para desfazê-lo ou use **Desfazer** em **Atividade** ou no chat da tarefa. Se você remover a permissão da IA para enviar o e-mail, ele volta a ser um rascunho, desde que o envio ainda não tenha começado. Cada conexão pode agendar até cinco envios por hora.

**Resultados e perguntas**, em Notificações, controla onde você recebe avisos sobre cada envio. Uma notificação do Telegram leva à tarefa, onde você pode desfazer o envio. Você pode ativar o envio mesmo com as notificações desativadas. A IA pode verificar se o e-mail foi entregue.

**Atividade** mostra a tarefa, a IA e as palavras que ela informou. Essas palavras permanecem em Atividade e no backup completo. A The Machine não verifica por conta própria se as palavras vieram de você. Por isso, ative essa opção apenas para uma IA em que confia para seguir suas instruções.

## Responder às perguntas da IA

Quando uma tarefa precisar de uma resposta, pergunte à IA o que está faltando e responda no mesmo chat. Com **Ler e editar**, ela pode enviar suas respostas de uma só vez, e a The Machine retoma a mesma tarefa. Se uma pergunta tiver mudado, sua IA verifica novamente. As respostas nunca aprovam algo que será enviado. Uma nota privada não reinicia o trabalho.

## Adicionar contexto ou passar um trabalho

Diga “adicione este link e minhas notas à tarefa de planejamento”. Com **Ler e editar**, a IA pode salvar até cinco notas privadas por tarefa aberta, com até 1.500 caracteres cada, incluindo links. Sua nota aparece no chat da tarefa com o nome da IA. A The Machine lê a nota na próxima preparação dessa tarefa. Ela não abre os links, não começa o trabalho nem altera um rascunho. **Desfazer**, em **Atividade**, reverte a ação.

Peça para salvar uma captura de tela ou um arquivo com a nota. Se a IA não conseguir enviar o arquivo, abra o link que ela fornecer e selecione **Mais ações** → **Adicionar arquivo privado** no chat da tarefa. Escolha uma imagem de até 5 MB ou um PDF, arquivo de texto ou do Office de até 10 MB. Cada arquivo enviado usa uma nota.

Toque na imagem para visualizá-la ou no nome do arquivo para baixá-lo. **Remover arquivo** mantém o texto da nota. A The Machine pode ler o arquivo quando ele ajudar com essa tarefa. Arquivos privados não são incluídos em e-mails enviados.

Uma conexão de IA pode ler as notas que salvou enquanto ainda tiver acesso à tarefa. Para ler notas de outras conexões, ela precisa ter acesso a Trabalho e Pessoal, com **Mensagens** ativado. Caso contrário, verá apenas quantas outras notas existem e um link para a tarefa.

Diga “passe a tarefa de planejamento para Codex” ou peça Claude Code. Com **Ler e editar**, a IA usa o mesmo resumo e executor de **Passar** na tarefa. Você pode adicionar instruções. Se um trabalho fizer uma pergunta e puder continuar, você pode dar sua resposta à IA. Se o trabalho não puder começar ou receber uma resposta, a IA direcionará você à tarefa ou às Configurações.

Pergunte “o que aconteceu com esta tarefa?” para saber se um trabalho de programação está em andamento, como foi a última preparação ou se uma etapa ou envio deu certo. A IA pode ler resultados recentes da The Machine. Ela não vê registros brutos nem entradas das ferramentas. Talvez direcione você à tarefa para consultar detalhes que não consegue ler.

A IA só recebe um link direto para a execução de programação se puder ler todo o material de origem da tarefa. Mesmo assim, ela pode criar um link para a própria tarefa.

## Cards no Claude e no ChatGPT

Quando uma tarefa estiver esperando pelo serviço de IA, a mensagem de espera aqui será igual à exibida na The Machine.

Claude e ChatGPT podem mostrar suas tarefas no chat como cards próprios da The Machine, com **Fazer**, **Marcar como feito**, **Adiar** e **Não precisa** em cada um, além de **Abrir na The Machine**. Um botão faz o mesmo que pedir à IA: vale o mesmo limite, e cada mudança aparece em **Atividade**, com **Desfazer**.

A lista curta mostra primeiro **Para você**. Se houver espaço, ela também mostra tarefas de **Aguardando outras pessoas**. Pressione esse título para ver no resultado as demais tarefas que estão aguardando. As contagens mostram quantas tarefas existem, mesmo que a IA tenha pedido menos.

Pressione **Todos** para ver o resultado completo. Depois, use a opção “Mostrar aqui” do seu app de chat para voltar à lista curta. Se o resultado não incluir tudo, peça à IA **Depois**, **Feito** ou mais tarefas.

**Fazer** inicia a tarefa, como o botão na The Machine. O que for preparado fica aguardando na The Machine. Nada é enviado. **Desfazer** interrompe a tarefa enquanto ela ainda estiver em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) sugere mudanças rápidas. Você também pode dizer no chat o que quer alterar. A The Machine mantém os destinatários e anexos. Se a descrição da tarefa não corresponder mais ao rascunho, ela também será atualizada. **Desfazer** restaura os dois.

O rascunho de e-mail mantém o encerramento e seu primeiro nome. Sua assinatura configurada é adicionada separadamente no envio. Se você fornecer o texto exato, a The Machine o mantém como foi escrito. Leia o novo rascunho antes de aprová-lo.

Depois de **Fazer**, **Marcar como feito**, **Adiar** ou **Não precisa**, você volta à lista se tiver aberto a tarefa por lá. Se tiver aberto uma única tarefa, ela continua aberta e mostra o status atual. **Desfazer** aparece quando estiver disponível. O card verifica se houve mudanças quando você abre uma tarefa ou volta ao chat.

No ChatGPT, pressione **Enviar** em um rascunho de e-mail pronto. Se você tiver vindo de uma lista, a tarefa volta para ela. **Desfazer** aparece quando a The Machine confirma a espera de 10 segundos. Se a resposta se perder, a tarefa verifica se ainda dá tempo de desfazer.

O rascunho só mostra **Enviado** depois que o envio for confirmado. Um envio pode deixar uma tarefa aberta, e marcar uma tarefa como feita não envia o rascunho. Um novo rascunho na mesma tarefa tem seu próprio status. Se a confirmação demorar, use **Verificar de novo**. O card mostra um motivo privado da falha apenas na conexão que fez o envio.

No Claude, **Revisar e enviar** abre o rascunho na The Machine.

## O que a IA aprende com você

Quando um chat começa, a IA recebe um resumo curto: quem você é, suas principais regras, promessas que vencem em breve e o que mudou desde a última vez. Depois de entender o que você pediu, ela pode obter um resumo apenas daquele assunto. Também pode buscar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal. Com **Mensagens** ativado, ela também pode consultar o que você escreveu recentemente para alguém, para que o rascunho para essa pessoa soe como você.

A IA pode buscar regras e fatos pelo significado ou por palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês decidirem no chat. Um fato é salvo na hora, e **Desfazer** fica disponível em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda a forma como você escreve.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado fica de fora.

Um rascunho com algo que ainda precisa ser preenchido, um arquivo mencionado mas ausente ou apenas seu próprio endereço volta para a IA corrigir. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você receberá apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine**, em **Use a The Machine na sua IA**, estão **Adicionar no ChatGPT**, **Adicionar no Claude** e **Adicionar ao Le Chat**. Em **Ou adicione por endereço**, você encontra o endereço único do app oficial para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar**, em **Criar seu endereço**, primeiro. Uma página da sua conta será aberta. Confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine faz o pareamento automaticamente, sem reiniciar. É necessário fazer isso nos dois casos. No terminal, `assistant pair` faz o mesmo.

Quando a conta for compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento à sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento continua funcionando com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), pressione Add e conecte a The Machine em Connectors. Nos planos Team e Enterprise, um proprietário precisa adicioná-la em Organization settings.

Para Le Chat, pressione **Adicionar ao Le Chat**. O endereço do app oficial será copiado, e a página Connectors do Le Chat será aberta. Pressione New connector e depois Add custom connector, cole o endereço em Server, dê o nome The Machine e pressione Add connector. Em seguida, o Le Chat pedirá que você entre.

A opção Adicionar no Claude também adiciona as habilidades da The Machine. Elas dizem ao Claude quando usar sua Machine: primeiro o resumo, depois suas regras e seu estilo, antes de criar qualquer rascunho.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens a primeira análise já leu e aproximadamente quando suas primeiras tarefas estarão disponíveis. Se a lista estiver vazia, isso não significa que nada precise da sua atenção.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e informa onde você pode conectar em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Depois que os dois estiverem conectados, ou que você dispensar essa etapa no painel, ela para de mencionar o assunto.

Pergunte à IA o que está na sua agenda e com quem você vai se reunir, ou diga “leia meu resumo” para ouvir uma versão curta do resumo da manhã. A IA lê seu calendário, mas não pode adicionar nem alterar eventos.

Pergunte à IA quais fontes estão conectadas ou peça um link para adicionar uma. Ela também pode sugerir uma rotina ou uma mudança nas configurações. Você revisa e confirma qualquer mudança na The Machine.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço e pressione Continue e, em seguida, Add. Um conector personalizado não inclui as habilidades: pressione **Baixar a habilidade** em **Ou adicione por endereço**. Depois, no Claude, abra Customize, Skills e envie a habilidade.

No computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o no terminal e entre pelo navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Install.

Para ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o uso primeiro.

O app oficial acessa uma Machine hospedada e também uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

No app oficial, a IA pede para você entrar com sua conta da The Machine. Se tiver mais de uma Machine, escolha uma e aprove a conexão na página da própria Machine. Se for sua primeira vez, você escolhe o que Claude ou ChatGPT poderá fazer na mesma página em que inicia sua Machine. A IA não perguntará de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no final de **Configurações**, **Conta**, remove do seu plano uma Machine que esteja no seu próprio computador.

Em uma Machine no seu próprio computador, aprovar uma IA abre a página do painel. Por isso, o navegador precisa estar conectado à sua rede Tailscale. Para aprovar em qualquer navegador, execute `assistant passkey` no computador em que sua Machine está rodando e adicione uma chave de acesso. **Conectar** solicitará essa chave. `assistant passkey reset` a remove. As IAs conectadas continuam conectadas. Ainda não foi testado em Mac ou Windows.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra de onde a solicitação veio. Conecte apenas se você tiver iniciado essa ação.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela poderá ver. Caso contrário, ela verá as duas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (o padrão). Pressione **Conectar** ou **Cancelar** para recusar sem enviar nada.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima e ela poderá usar a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato que você salvar com uma IA também estará disponível para a próxima. Uma regra vale para todas elas depois que você a aprovar.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca assume essas configurações de outra. O primeiro resumo dela consulta os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam no app correspondente. Eles não são transferidos.

A IA com que você conversa e a IA que sua Machine executa são coisas diferentes. O trabalho em segundo plano é executado pelo modelo em **Configurações**, **Modelo**, então continua mesmo que você remova uma IA em **Configurações**, **Apps**. Se você cancelar o plano usado pelo modelo, o trabalho em segundo plano será pausado até você entrar em outro plano. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todos, e sua conta encontra sua Machine. Nosso serviço na nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. O serviço na nuvem apenas encaminha o conteúdo e não consegue lê-lo.

De qualquer forma, quem decide é sua Machine. Só uma IA aprovada na página dela pode entrar, com o acesso escolhido por você. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial mostra **App oficial**.

## O que a IA vê

Uma conexão vê apenas a área a que tem acesso. Trabalho inclui as tarefas e promessas das suas contas de trabalho, pessoas do trabalho, empresas, projetos e o resumo da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens continua na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê apenas o remetente, o assunto e a data das fontes de uma tarefa.

Os registros do Graph da equipe dos seus colegas nunca são enviados a uma IA externa.

## Mensagens

**Mensagens** permite que a IA pesquise e leia seus e-mails, chats do Slack, WhatsApp e outros apps, suas notas de reunião e os documentos mantidos pela sua Machine (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Em um documento ou em um PDF ou arquivo do Office anexado a um e-mail, a IA recebe os trechos que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IA, identificados como tais.

A IA também pode ler suas notas do Obsidian com Mensagens desativado. Mensagens fica desativado até você ativá-lo, na página em que conecta a IA ou depois em **Configurações**, **Apps**. Mensagens permite que a IA leia. O envio de um rascunho aprovado precisa da opção separada **Enviar quando eu pedir**.

Para abrir uma conversa longa, pergunte sobre uma mensagem específica. A IA recebe essa mensagem e as respostas próximas e pode ler mensagens anteriores ou posteriores, além do restante de um e-mail ou nota de reunião longa. Ela também pode abrir uma fonte a partir de uma tarefa ou da página de uma pessoa ou empresa. Cada leitura verifica suas configurações de acesso atuais.

Se a busca abranger apenas parte da conversa, pergunte sobre um intervalo de datas menor ou uma conta específica.

Peça à IA para pesquisar em um app ou conta específicos, entre determinadas datas ou por mensagens enviadas por alguém ou para alguém. Coloque entre aspas as palavras que precisam aparecer juntas. Os resultados exatos aparecem primeiro, seguidos pelos menos precisos. A IA também pode encontrar mensagens pelo significado.

Se mais de uma conexão usar o mesmo endereço de e-mail, a busca incluirá todas elas nos canais que você especificou. Informe o ID da conta para pesquisar em apenas uma. Os remetentes de chats são identificados pela conta quando o app fornece essa informação.

A busca informa onde pesquisou e até quando a conta foi lida, se essa informação estiver disponível. Notificações do celular não são pesquisadas. O Telegram exclui bots e canais e só lê chats silenciados ou arquivados se você permitir.

As notas de reunião incluem as que você adicionou a uma reunião, as que a The Machine escreveu e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você colar em **Notas** também conta como nota. Uma transcrição nunca é enviada, nem as notas de uma reunião que a IA não pode ver.

A IA só lê mensagens da área a que tem acesso. Alguns conteúdos nunca são enviados: códigos de uso único e links de acesso, conversas vinculadas a um quadro ou projeto **Só você**, conversas que a The Machine identificou como sensíveis (negócios, RH, questões jurídicas, saúde e dinheiro), conversas que você manteve privadas e mensagens excluídas. Um documento excluído ou que não esteja mais compartilhado com você também não fica disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas, nunca o texto. Sua Machine entrega o texto identificado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as mudanças no Graph feitas por uma IA com **Ler e editar** ficam aguardando sua aprovação. Pressione **Aplicar** ou **Descartar** na mudança em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não exige aprovação: essas ações não alteram seu Graph e **Desfazer** as reverte.

## Eventos

**Eventos** permite que uma IA, como o ChatGPT, comece a trabalhar por conta própria quando algo acontecer: uma nova tarefa, um resumo da reunião de amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação do motivo, sem nada que já não pudesse ler e nunca informações anteriores ao evento.

A IA continua sem poder enviar nada, e as mudanças aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a IA interrompe a ação na hora.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, com o acesso, a área, a data de término e o último uso. **Mensagens** pode ser ativado ou desativado ali. Pressione **Mudar** para alterar o acesso, a área ou a duração. A próxima chamada usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisará entrar novamente quando você reativá-lo. Uma chave continua funcionando depois de reativada.

Se uma busca estiver aguardando resultados por significado ou a IA tiver solicitado várias coisas ao mesmo tempo, sua Machine verificará suas novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com base nas novas configurações continuarão na sua Machine.

**Atividade** lista todas as chamadas, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico permanece. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada chamada por 90 dias. Uma linha básica por chamada permanece para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão, o tipo de chamada, o resultado e o acesso disponível. Ela não contém nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se ela já tiver uma sessão aberta, continuará conectada com o novo acesso, a menos que a aprovação anterior estivesse desativada, expirada ou permitisse menos acesso. Nesse caso, a sessão será encerrada. Uma IA que você usa continua conectada até a data de término. Se ficar 90 dias sem uso, será preciso entrar novamente.

O carregador de chats de programação do plugin Claude entra por uma página própria, que pergunta apenas por quanto tempo. Ele não pode ler nada. Depois, pressione **Mudar** e ative **Enviar chats de programação**: seus chats do Claude Code e do Codex naquele computador serão importados como notas visíveis apenas para você. Eles ajudam a consultar o histórico, mas nunca criam nem encerram uma tarefa e não contam como promessa.

Se os chats do Claude Code ou do Codex estiverem desativados na The Machine, ou se você tiver apagado um chat, o computador não o enviará.

Uma IA que não consiga entrar por conta própria pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e a duração (1 ano, a menos que você escolha menos tempo) e pressione **Criar chave**. Copie a chave na hora: ela será exibida apenas uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha a segurança

Todas as chamadas são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterar as configurações. Sua Machine guarda apenas uma impressão digital de cada sessão, então uma cópia dos dados não permite acessar nada.
