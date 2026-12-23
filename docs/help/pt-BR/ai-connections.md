---
title: Conecte outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain lerem suas tarefas e seu Graph. Com Ler e editar, elas também podem adicionar, adiar ou marcar tarefas como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: df1707766022fd68
---
## O que outra IA pode fazer

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps compatíveis com comandos MCP também podem mostrá-las como comandos de barra. Todas as mensagens que a preparação leu, incluindo as relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vieram de notas ou se as fontes forem privadas, estiverem indisponíveis ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

A IA vê cada tarefa onde ela aparece na sua lista de **Tarefas**, com o mesmo status: as que parecem feitas ficam junto das concluídas, não das abertas.

Pergunte quem ainda está devendo algo a você, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre uma pessoa e a IA verá os fatos e as frases de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, a IA também vê o que sua Machine escreveu com base nas suas mensagens, como a forma de resolver uma promessa. Uma conexão limitada a Trabalho ou Pessoal vê apenas essa parte. O que tiver como base uma mensagem que você manteve privada fica de fora.

Com **Ler e editar**, a IA também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou incluir uma frase no resumo de alguém.

Quando você pedir, a IA também pode marcar uma tarefa aberta como feita, por exemplo: "marque a tarefa do contrato como feita". Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrar a tarefa como feita, assim como acontece quando você mesmo a marca como feita. A tarefa mostra qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou se houver um envio agendado, e pode marcar no máximo 20 por dia.

Diga "vamos passar pelas minhas tarefas" para analisar uma por uma, na ordem de **Para você**, com cada rascunho na íntegra. Você decide o que acontece com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com limite de 20 por dia de cada tipo. Não precisa, Renomear e Mover são marcadas como alterações, então o app de IA pode pedir sua confirmação antes.

A IA também pode marcar uma promessa como feita ou desnecessária, mudar a data dela, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com limite de 20 por dia de cada tipo. Para usar rotinas, a conexão precisa ter acesso a Trabalho e Pessoal. Rotinas novas ou alteradas ficam na The Machine.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita reabre a tarefa, assim como acontece com **Desfazer** no app. Desfazer um adiamento restaura a tarefa, desfazer uma renomeação restaura o título anterior e desfazer uma mudança de lista devolve a tarefa à lista anterior. Desfazer uma promessa a reabre. A opção Desfazer fica disponível por 5 minutos para Não precisa, assim como no app.

Assim como no app, Desfazer não apaga o que uma página de tarefa compartilhada ou seu Fleet já viu. A IA nunca mescla, exclui ou compartilha registros. O que ela salva aparece marcado como **IA:** seguido do nome dela, e sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho espera sua aprovação. Pressione **Enviar** você mesmo ou dê permissão a uma IA conectada para enviar um e-mail pronto quando você pedir.

## Enviar quando eu pedir

Em **Configurações**, **Apps**, abra **Mudar** na IA conectada e ative **Enviar quando eu pedir**. A opção fica desativada em todas as conexões, novas e existentes. Para enviar pelo chat, também é preciso ativar **Ler e editar** e **Mensagens**.

Peça à IA para mostrar ou ler o e-mail inteiro, incluindo De, Para, assunto, mensagem, assinatura e qualquer resposta citada. Depois, diga "envie" no mesmo chat. A IA precisa ter lido exatamente essa versão nos últimos 30 minutos. Se algo mudar ou não puder ser exibido por completo, revise o e-mail de novo ou use **Enviar** na The Machine.

Se sua Machine já respondeu exatamente a esse e-mail, da mesma conta para os mesmos destinatários, a IA pode mostrar quando isso aconteceu e incluir um link para a tarefa anterior, se conseguir lê-la. Você ainda pode enviar um follow-up.

O e-mail espera pelo menos 30 segundos antes do envio. Antes de o envio começar, peça à IA para desfazê-lo ou use **Desfazer** em Atividade ou no chat da tarefa. Se você remover o acesso da IA para enviar o e-mail, ele volta a ser um rascunho, desde que o envio ainda não tenha começado. Cada conexão pode deixar até cinco envios na fila por hora.

**Resultados e perguntas**, em Notificações, controla onde você recebe avisos sobre cada envio. Uma notificação do Telegram leva à tarefa, onde você pode desfazer o envio. Você pode ativar o envio com as notificações desativadas. A IA pode verificar se o envio foi confirmado.

**Atividade** mostra a tarefa, a IA e as palavras que ela informou. Essas palavras ficam em Atividade e no backup completo. A The Machine não verifica por conta própria se as palavras vieram de você. Ative essa opção apenas para uma IA em que você confia para seguir suas instruções.

## Responda às perguntas

Quando uma tarefa precisar de uma resposta, pergunte à IA o que está faltando e responda no mesmo chat. Com **Ler e editar**, ela pode repassar suas respostas, e a The Machine retoma a mesma tarefa. Se uma pergunta tiver mudado, a IA verifica de novo. As respostas nunca aprovam nada que será enviado. Uma nota privada não reinicia o trabalho.

## Adicione contexto ou passe o trabalho adiante

Diga "adicione este link e minhas notas à tarefa de planejamento". Com **Ler e editar**, a IA pode salvar até cinco notas privadas por tarefa aberta, com até 1.500 caracteres cada, incluindo links. Sua nota aparece no chat da tarefa com o nome da IA. A The Machine lê a nota na próxima vez que preparar essa tarefa. Ela não abre os links, inicia o trabalho nem altera um rascunho. **Desfazer**, em **Atividade**, reverte a ação.

Peça para salvar uma captura de tela ou um arquivo junto com a nota. Se a IA não conseguir encaminhá-lo, siga o link e escolha **Mais ações** → **Adicionar arquivo privado** no chat da tarefa. Escolha uma imagem de até 5 MB ou um arquivo PDF, de texto ou do Office de até 10 MB. Cada envio usa uma nota.

Toque na imagem para visualizar ou no nome do arquivo para baixá-lo. **Remover arquivo** mantém o texto da nota. A The Machine pode ler o arquivo quando isso ajudar com a tarefa. Arquivos privados não são incluídos em e-mails enviados.

Uma conexão de IA pode ler as notas que salvou enquanto ainda tiver acesso à tarefa. Para ler notas de outras conexões, precisa ter acesso a Trabalho e Pessoal, com **Mensagens** ativado. Caso contrário, verá apenas quantas outras notas existem e um link para a tarefa.

Diga "passe a tarefa de planejamento para Codex" ou peça ajuda a Claude Code. Com **Ler e editar**, a IA usa o mesmo resumo e executor de **Passar** na tarefa. Você pode adicionar instruções. Se uma execução fizer uma pergunta e puder continuar, você pode dar sua resposta à IA. Se não for possível iniciar uma execução ou responder a uma pergunta, a IA direciona você para a tarefa ou para Configurações.

Pergunte "o que aconteceu com esta tarefa?" para saber se uma execução de programação está em andamento, como foi a última preparação ou se uma etapa ou envio deu certo. A IA pode ler resultados recentes da The Machine. Ela não vê registros brutos nem entradas de ferramentas. Se não conseguir ler algum detalhe, pode direcionar você para a tarefa.

A IA recebe um link direto para uma execução de programação apenas se puder ler todo o material de origem da tarefa. Ainda assim, ela pode incluir um link para a própria tarefa.

## Cartões no Claude e no ChatGPT

Uma tarefa que está aguardando o serviço de IA mostra aqui a mesma mensagem de espera que na The Machine.

Claude e ChatGPT podem mostrar suas tarefas como cartões da própria The Machine no chat, com as opções **Fazer**, **Marcar como feito**, **Adiar** e **Não precisa** em cada cartão, além de **Abrir na The Machine**. Um botão faz o mesmo que pedir à IA: valem os mesmos limites, e cada alteração aparece em **Atividade**, com **Desfazer**.

A lista resumida mostra **Para você** primeiro. Se houver espaço, também mostra tarefas de **Aguardando outras pessoas**. Pressione esse título para mostrar no resultado as tarefas restantes que aguardam outras pessoas. Os números mostram quantas tarefas existem, mesmo quando a IA pediu menos.

Pressione **Todos** para ver o resultado completo e use a opção Mostrar aqui do app de chat para voltar à lista resumida. Se o resultado não incluir todas as tarefas, peça à IA **Depois**, **Feito** ou mais tarefas.

**Fazer** inicia a tarefa, como o botão na The Machine. O que for preparado fica esperando você na The Machine. Nada é enviado. Desfazer interrompe a tarefa enquanto ela ainda estiver em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) oferece opções de mudanças rápidas. Você também pode dizer no chat o que quer mudar. A The Machine mantém os destinatários e anexos. Se a descrição da tarefa não corresponder mais ao rascunho, ela também será atualizada. Desfazer restaura os dois.

O rascunho de e-mail mantém o encerramento e seu primeiro nome. Sua assinatura configurada é adicionada separadamente no envio. Se você fornecer o texto exato, a The Machine o mantém como foi escrito. Leia o novo rascunho antes de aprová-lo.

Depois de **Fazer**, **Marcar como feito**, **Adiar** ou **Não precisa**, você volta à lista se tiver aberto a tarefa por lá. Se tiver aberto uma única tarefa, ela continua aberta e mostra o status atual. **Desfazer** aparece quando estiver disponível. O cartão verifica se houve mudanças quando você abre uma tarefa ou volta ao chat.

No ChatGPT, pressione **Enviar** em um e-mail pronto. Se você veio de uma lista, a tarefa volta para ela. **Desfazer** aparece quando a The Machine confirma a espera de 10 segundos. Se a resposta não chegar, a tarefa verifica se ainda dá tempo de desfazer o envio.

O rascunho mostra **Enviado** apenas quando o envio é confirmado. Um envio pode deixar a tarefa aberta, e marcar uma tarefa como feita não envia o rascunho. Um novo rascunho na mesma tarefa tem seu próprio status. Se a confirmação demorar, use **Verificar de novo**. O cartão mostra um motivo privado para a falha apenas na conexão que enviou o e-mail.

No Claude, **Revisar e enviar** abre o rascunho na The Machine.

## O que ela aprende com você

Quando um chat começa, a IA recebe um resumo curto: quem você é, suas principais regras, promessas que estão perto do prazo e o que mudou desde a última vez. Depois de entender o que você pediu, ela pode receber um resumo só sobre esse assunto. Também pode consultar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal. Com **Mensagens** ativado, ela também pode consultar o que você escreveu recentemente para alguém, para que um rascunho para essa pessoa soe como você.

A IA pode encontrar regras e fatos pelo significado ou pelas palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês resolverem no chat. Um fato é salvo na hora, com a opção **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e qual foi o resultado. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado fica de fora.

Um rascunho que ainda tenha algo a preencher, mencione um arquivo que não esteja anexado ou tenha apenas seu próprio endereço como destinatário volta para a IA corrigir. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conecte uma IA

Abra **Configurações**, **Apps**. Em **Os apps da The Machine**, na seção **Use a The Machine na sua IA**, você encontra **Adicionar no ChatGPT**, **Adicionar no Claude** e **Adicionar ao Le Chat**. Em **Ou adicione por endereço**, estão o endereço do app oficial, o mesmo para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`. Cada um tem a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta. Confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine faz o pareamento sozinha, sem precisar reiniciar. As duas formas precisam dessa etapa. No terminal, `assistant pair` faz o mesmo.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca híbrida de chaves pós-quântica (X25519 + ML-KEM-768). O pareamento continua funcionando com contas que usam a versão 1.

Sua Machine configura o endereço seguro sozinha. Isso leva alguns minutos.

Para Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), pressione Add e conecte a The Machine em Connectors. Nos planos Team e Enterprise, o proprietário adiciona o app em Organization settings.

Para Le Chat, pressione **Adicionar ao Le Chat**. Isso copia o endereço do app oficial e abre a seção Connectors do Le Chat. Pressione New connector, depois Add custom connector, cole o endereço em Server, dê o nome The Machine e pressione Add connector. Em seguida, o Le Chat pedirá que você entre na sua conta.

Adicionar no Claude também inclui as habilidades da The Machine. Elas dizem ao Claude quando usar sua Machine: primeiro o resumo e, antes de criar qualquer rascunho, suas regras e seu jeito de escrever.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens a primeira análise já leu e quando suas primeiras tarefas devem aparecer. Se a lista estiver vazia, isso não quer dizer que ainda não haja nada que precise da sua atenção.

Se seu e-mail ou calendário ainda não estiver conectado, a IA saberá e indicará onde fazer a conexão em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Depois que ambos estiverem conectados ou você dispensar essa etapa no painel, ela para de mencionar o assunto.

Pergunte à IA o que está na sua agenda e com quem você vai se reunir, ou diga "leia meu resumo" para ouvir uma versão curta do resumo da manhã. Ela lê seu calendário, mas não pode adicionar nem alterar eventos.

Pergunte à IA quais fontes estão conectadas ou peça um link para adicionar uma. Ela também pode sugerir uma rotina ou uma mudança nas configurações. Você revisa e confirma qualquer mudança na The Machine.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add. Um conector personalizado não inclui as habilidades: pressione **Baixar a habilidade** em **Ou adicione por endereço**. Depois, no Claude, abra Customize, Skills e envie a habilidade.

No computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o no terminal e entre na sua conta pelo navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Install.

Para ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o app primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se tiver mais de uma Machine, escolha uma e depois aprove a conexão na página da sua Machine. É sua primeira vez? Você escolhe o que Claude ou ChatGPT pode fazer na mesma página em que inicia sua Machine, e essa pergunta não aparece de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove do seu perfil uma Machine que está no seu próprio computador.

Em uma Machine no seu próprio computador, aprovar uma IA abre a página do seu painel, então o navegador precisa estar na sua rede Tailscale. Para aprovar de qualquer navegador, execute `assistant passkey` no computador onde sua Machine está rodando e adicione uma chave de acesso. **Conectar** pedirá essa chave. `assistant passkey reset` a remove. As IAs conectadas continuam conectadas. Ainda não foi testado em Mac nem Windows.

Sua Machine mostra qual IA está pedindo acesso. Se não conseguir identificá-la, mostra de onde veio o pedido. Conecte apenas se você tiver iniciado o processo.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Caso contrário, ela poderá ver as duas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (padrão). Pressione **Conectar** ou **Cancelar** para recusar sem conceder acesso.

## Troque ou adicione uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima para que ela use a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato que você salvar com uma IA estará disponível para a próxima. Uma regra vale para todas depois que você a aprovar.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca herda essas permissões de outra. O primeiro resumo dela considera os últimos 7 dias.

Seus chats no Claude ou ChatGPT continuam nesses apps. Eles não são transferidos.

A IA com quem você conversa e a IA que sua Machine usa são coisas diferentes. O trabalho em segundo plano usa o modelo em **Configurações**, **Modelo**, então continua mesmo que você remova uma IA em **Configurações**, **Apps**. Se você cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outro. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um único endereço para todos, e sua conta encontra sua Machine. Nossa nuvem encaminha os pedidos e nunca armazena o conteúdo.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem só encaminha os dados e não consegue lê-los.

De qualquer forma, quem decide é sua Machine. Só uma IA que você aprovou na página dela pode entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial mostra **App oficial**.

## O que a IA pode ver

Uma conexão só acessa o que estiver dentro da área permitida. Trabalho inclui as tarefas e promessas das suas contas de trabalho, pessoas, empresas, projetos e o resumo da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA só vê o remetente, o assunto e a data das fontes de uma tarefa.

Registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas no Slack, WhatsApp e outros chats, suas notas de reunião e os documentos que sua Machine guarda (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Em um documento ou em um PDF ou arquivo do Office anexado a um e-mail, a IA recebe os trechos que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IA, marcados como tal.

A IA também pode ler suas notas do Obsidian com Mensagens desativado. Mensagens fica desativado até você ativá-lo, na página de conexão ou depois em **Configurações**, **Apps**. Mensagens permite que a IA leia. O envio de um rascunho aprovado depende da opção separada **Enviar quando eu pedir**.

Para abrir uma conversa longa, pergunte sobre uma mensagem específica. A IA recebe essa mensagem e as respostas próximas, e pode ler mensagens anteriores ou posteriores, além do restante de um e-mail ou de uma nota de reunião longa. Também pode seguir uma fonte a partir de uma tarefa ou da página de uma pessoa ou empresa. Cada leitura verifica suas configurações de acesso atuais.

Se uma pesquisa cobrir apenas parte da conversa, pergunte sobre um período menor ou uma conta específica.

Peça à IA para pesquisar em um app ou conta específica, entre determinadas datas ou por mensagens enviadas por ou para alguém. Coloque entre aspas as palavras que precisam aparecer juntas. Os resultados exatos aparecem primeiro, seguidos dos menos precisos. A IA também pode encontrar mensagens pelo significado.

Se mais de uma conexão usar o mesmo endereço de e-mail, a pesquisa incluirá todas elas nos canais que você pediu. Informe o ID da conta para pesquisar em apenas uma. Os remetentes dos chats são identificados pela conta quando o app fornece essa informação.

A pesquisa informa onde procurou e até que data a conta foi lida, quando essa informação está disponível. Notificações do celular não são pesquisadas. O Telegram exclui bots e canais, e só lê chats silenciados ou arquivados se você tiver permitido o acesso a eles.

As notas de reunião são as que você adicionou a uma reunião, as que a The Machine escreveu e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você colar em **Notas** também conta como nota. Uma transcrição nunca é enviada, assim como as notas de uma reunião que a IA não pode ver.

A IA só lê mensagens dentro da área permitida. Algumas nunca são enviadas: códigos de uso único e links para entrar na conta; conversas vinculadas a um quadro ou projeto **Só você**; conversas que a The Machine identificou como sensíveis (negócios, RH, questões jurídicas, saúde ou dinheiro); conversas que você manteve privadas; e mensagens excluídas. Um documento excluído ou que não seja mais compartilhado com você também deixa de estar disponível.

Cada leitura aparece em **Atividade** com o número de mensagens e as conversas consultadas, nunca com o texto. Sua Machine entrega o texto identificado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, alterações no Graph feitas por uma IA com **Ler e editar** aguardam sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como desnecessária não precisa de aprovação: isso não altera nada no seu Graph e **Desfazer** reverte a ação.

## Eventos

**Eventos** permite que uma IA como ChatGPT comece a trabalhar sozinha quando algo acontecer: uma nova tarefa, um resumo de reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação, nada que já não pudesse ler e nunca informações anteriores ao evento.

A IA continua sem poder enviar nada, e suas alterações aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a IA interrompe o evento na hora.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, com o acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou a duração. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisará entrar novamente quando você reativá-lo. Uma chave volta a funcionar quando o acesso é reativado.

Se uma pesquisa estiver aguardando resultados por significado ou a IA tiver pedido várias coisas ao mesmo tempo, sua Machine verifica as novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações ficam na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico fica. **Remover** exclui a IA e o histórico dela.

**Atividade** guarda os detalhes de cada solicitação por 90 dias. Uma linha resumida de cada solicitação fica para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso disponível. Ela não guarda nada que a IA leu ou escreveu.

Quando você entrar novamente na mesma IA, a nova aprovação substituirá a anterior. Se ela já estiver conectada em outro lugar, continuará conectada com o novo acesso, a menos que o anterior estivesse desativado, expirado ou permitisse menos acesso. Nesse caso, a sessão será encerrada. Uma IA que você usa continua conectada até a data de término. Se não for usada por 90 dias, pedirá que você entre novamente.

O carregador de chats de programação do plugin do Claude entra na conta pela própria página, que pergunta apenas por quanto tempo. Ele não pode ler nada. Depois, pressione **Mudar** nessa conexão e ative **Enviar chats de programação**: seus chats do Claude Code e Codex desse computador serão importados como notas que só você pode ver. Eles ajudam você a consultar o histórico, mas nunca criam nem encerram uma tarefa e não contam como uma promessa.

Se os chats do Claude Code ou Codex estiverem desativados na The Machine ou você tiver apagado um chat nela, esse computador não o enviará.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e a duração (1 ano, a menos que escolha um período menor) e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha a segurança

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterar as configurações. Sua Machine guarda apenas uma impressão digital de cada sessão, então uma cópia dos dados não dá acesso a nada.
