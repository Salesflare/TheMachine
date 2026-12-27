---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain ler suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar tarefas, adiá-las, marcá-las como feitas e fazer mudanças que você pode desfazer.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 78c43f912b9dd130
---
## O que outra IA pode fazer

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe, habilidades ativas e as pessoas e empresas no seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps compatíveis com prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens lidas na preparação, incluindo as mensagens relacionadas, precisam estar dentro do acesso a Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vierem das notas ou se as fontes forem privadas, estiverem indisponíveis ou não tiverem sido registradas. Uma resposta é privada se o tópico estiver vinculado a um projeto **Só você**.

A IA vê cada tarefa na lista **Tarefas** onde ela aparece, com o mesmo status: uma tarefa que parece feita fica com as feitas, não com as abertas.

Pergunte quem ainda está devendo algo a você, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre alguém e a IA verá os fatos e as linhas de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, a IA também vê o que sua Machine escreveu com base nas suas mensagens, como a forma de resolver uma promessa. Uma conexão limitada a Trabalho ou Pessoal vê só essa parte. O que estiver baseado em uma mensagem que você manteve privada não aparece.

Com **Ler e editar**, a IA também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de alguém.

Ela também pode marcar uma tarefa aberta como feita quando você pedir, por exemplo, “marque a tarefa do contrato como feita”. Isso funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrá-la como feita, assim como quando você mesmo a marca como feita. A tarefa indica qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou houver um envio agendado, e pode marcar no máximo 20 por dia.

Diga “vamos revisar minhas tarefas” para passar por elas uma a uma, na ordem de **Para você**, com cada rascunho completo. Você decide o que acontece com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: “adie a tarefa da fatura até segunda-feira”. Cada ação funciona como o botão correspondente no app, com limite de 20 por dia para cada uma. Não precisa, Renomear e Mover são marcados como mudanças, para que o app de IA possa pedir sua confirmação primeiro.

A IA também pode marcar uma promessa como feita ou como não necessária, mudar a data dela, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com limite de 20 por dia para cada uma. As rotinas precisam de uma conexão com acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada mudança aparece em **Atividade**, com **Desfazer**. Desfazer uma tarefa marcada como feita abre a tarefa novamente, assim como **Desfazer** no app. Desfazer um adiamento traz a tarefa de volta; desfazer uma renomeação restaura o título anterior; e desfazer uma mudança de área move a tarefa de volta. Desfazer uma promessa abre a promessa novamente. Você tem 5 minutos para desfazer a ação Não precisa, assim como no app.

Assim como no app, Desfazer não altera o que uma página de tarefa compartilhada ou seu Fleet já viu. A IA nunca combina, exclui ou compartilha registros. O que ela salva é marcado como **IA:** com o nome dela, e sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho fica esperando sua aprovação. Pressione **Enviar** ou permita que uma IA conectada envie um e-mail pronto quando você pedir.

## Enviar quando eu pedir

Em **Configurações**, **Apps**, abra **Mudar** para a IA conectada e ative **Enviar quando eu pedir**. Essa opção vem desativada para todas as conexões, novas e existentes. Para enviar pelo chat, também é preciso ativar **Ler e editar** e **Mensagens**.

Peça à IA para mostrar ou ler o e-mail completo, incluindo De, Para, assunto, mensagem, assinatura e qualquer resposta citada. Depois, diga “envie” no mesmo chat. A IA precisa ter lido exatamente essa versão nos últimos 30 minutos. Se algo mudar ou não puder ser mostrado por inteiro, revise o e-mail novamente ou use **Enviar** na The Machine.

Se sua Machine já tiver respondido àquele e-mail exato, usando a mesma conta e para os mesmos destinatários, a IA poderá mostrar quando isso aconteceu e incluir um link para a tarefa anterior, se puder lê-la. Você ainda pode enviar um follow-up.

O e-mail espera pelo menos 30 segundos antes de ser enviado. Antes de o envio começar, peça à IA para desfazê-lo ou use **Desfazer** em Atividade ou no chat da tarefa. Se você retirar o acesso da IA ao envio, o e-mail volta a ser um rascunho, desde que o envio ainda não tenha começado. Cada conexão pode deixar até cinco envios na fila por hora.

**Resultados e perguntas** em Notificações define onde você recebe avisos sobre cada envio. Uma notificação do Telegram inclui um link para a tarefa, onde você pode desfazer o envio. Você pode ativar os envios mesmo com as notificações desativadas. A IA pode verificar se o envio foi confirmado.

**Atividade** mostra a tarefa, a IA e as palavras que ela informou. Essas palavras permanecem em Atividade e no backup completo. A The Machine não verifica por conta própria se as palavras vieram de você. Por isso, só ative essa opção para uma IA em que confia para seguir suas instruções.

## Responder às perguntas da IA

Quando uma tarefa precisar de uma resposta, pergunte à IA o que falta e responda no mesmo chat. Com **Ler e editar**, ela pode enviar suas respostas de uma só vez, e a The Machine continua a mesma tarefa. Se uma pergunta tiver mudado, a IA verifica de novo. As respostas nunca aprovam nada que será enviado. Uma nota privada não reinicia o trabalho.

## Adicionar contexto ou passar o trabalho

Diga “adicione este link e minhas notas à tarefa de planejamento”. Com **Ler e editar**, a IA pode salvar até cinco notas privadas por tarefa aberta, com até 1.500 caracteres cada, incluindo links. Sua nota aparece no chat da tarefa com o nome da IA. A The Machine lê a nota na próxima vez que preparar essa tarefa. A nota não abre os links, não inicia o trabalho nem altera um rascunho. **Desfazer** em **Atividade** cancela essa ação.

Peça para salvar uma captura de tela ou arquivo junto com a nota. Se a IA não conseguir enviar o arquivo, abra o link dela e escolha **Mais ações** → **Adicionar arquivo privado** no chat da tarefa. Escolha uma imagem de até 5 MB ou um arquivo PDF, de texto ou do Office de até 10 MB. Cada envio usa uma nota.

Toque na imagem para visualizá-la ou no nome do arquivo para baixá-lo. **Remover arquivo** mantém o texto da nota. A The Machine pode ler o arquivo quando ele for útil para essa tarefa. Arquivos privados não são incluídos nos e-mails enviados.

Uma IA conectada pode ler as notas que salvou enquanto ainda tiver acesso à tarefa. Para ler notas de outras conexões, ela precisa ter acesso a Trabalho e Pessoal, com **Mensagens** ativado. Caso contrário, verá apenas quantas outras notas existem e um link para a tarefa.

Diga “passe a tarefa de planejamento para Codex” ou peça por Claude Code. Com **Ler e editar**, a IA usa o mesmo resumo e executor que **Passar** na tarefa. Você pode adicionar instruções. Se uma tarefa fizer uma pergunta e puder continuar, você pode dar sua resposta à IA. Se ela não puder começar ou receber uma resposta, a IA direcionará você à tarefa ou às Configurações.

Pergunte “o que aconteceu com esta tarefa?” para saber se uma tarefa de programação está em andamento, como foi a última preparação ou se uma etapa ou envio deu certo. A IA pode ler resultados recentes da The Machine. Ela não vê registros brutos nem entradas de ferramentas. Talvez ela direcione você à tarefa para consultar detalhes que não consegue ler.

A IA recebe um link direto para a execução de programação somente se puder ler todo o material de origem da tarefa. Ela ainda pode incluir um link para a própria tarefa.

## Cards no Claude e no ChatGPT

Uma tarefa que está aguardando o serviço de IA mostra aqui a mesma mensagem de espera que na The Machine.

Claude e ChatGPT podem mostrar suas tarefas como cards da The Machine no chat, com **Fazer**, **Marcar como feito**, **Adiar**, **Não precisa** em cada card e **Abrir na The Machine**. Um botão faz o mesmo que pedir uma ação à IA: valem os mesmos limites, e cada mudança aparece em **Atividade**, com **Desfazer**.

A lista resumida mostra primeiro **Para você**. Se houver espaço, ela também mostra tarefas de **Aguardando outras pessoas**. Pressione esse título para ver no resultado as tarefas restantes que estão aguardando. As contagens mostram quantas tarefas existem, mesmo quando a IA pediu menos.

Pressione **Todos** para ver o resultado completo. Depois, use a opção Mostrar aqui do seu app de chat para voltar à lista resumida. Peça à IA **Depois**, **Feito** ou mais tarefas se elas não aparecerem no resultado.

**Fazer** inicia a tarefa, assim como o botão na The Machine. O que ela preparar fica esperando você na The Machine. Nada é enviado. Desfazer interrompe a tarefa enquanto ela ainda está em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) oferece mudanças rápidas. Você também pode dizer no chat o que quer mudar. A The Machine mantém os destinatários e anexos. Se a descrição da tarefa não corresponder mais ao rascunho, ela também será atualizada. Desfazer restaura os dois.

O rascunho de e-mail mantém a despedida e seu primeiro nome. Sua assinatura configurada é adicionada separadamente quando o e-mail é enviado. Se você fornecer o texto exato, a The Machine o mantém como você escreveu. Leia o novo rascunho novamente antes de aprová-lo.

Depois de **Fazer**, **Marcar como feito**, **Adiar** ou **Não precisa**, você volta à lista se tiver aberto a tarefa por ela. Se tiver aberto apenas uma tarefa, ela continua aberta e mostra o estado atual. **Desfazer** aparece quando está disponível. O card verifica se houve mudanças quando você abre uma tarefa ou volta ao chat.

No ChatGPT, pressione **Enviar** em um e-mail pronto. A tarefa volta à lista se você tiver vindo de uma lista. **Desfazer** aparece quando a The Machine confirma a espera de 10 segundos. Se a resposta não chegar, a tarefa verifica se ainda há tempo para desfazer.

O rascunho só mostra **Enviado** depois que o envio é confirmado. Um envio pode deixar uma tarefa aberta, e marcar uma tarefa como feita não envia o rascunho. Um novo rascunho na mesma tarefa tem status próprio. Se a confirmação demorar, use **Verificar de novo**. O card mostra o motivo de uma falha particular somente na conexão que fez o envio.

No Claude, **Revisar e enviar** abre o rascunho na The Machine.

## O que a IA aprende com você

Quando um chat começa, a IA recebe um resumo curto: quem você é, suas principais regras, promessas que estão vencendo e o que mudou desde a última vez que ela acessou sua Machine. Depois que souber o que você pediu, ela poderá consultar um resumo só sobre esse assunto. Também pode buscar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal. Com **Mensagens** ativado, ela também pode consultar o que você escreveu para alguém recentemente, para que um rascunho para essa pessoa soe como você.

A IA pode buscar regras e fatos pelo significado ou pelas palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês decidirem no chat. Um fato é salvo na hora, e aparece com **Desfazer** em **Atividade**. Uma regra orienta o trabalho feito pela sua Machine, por isso fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado não aparece.

Um rascunho com algo ainda por preencher, um arquivo mencionado mas ausente ou somente seu próprio endereço volta para a IA corrigir. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você receberá apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine**, em **Use a The Machine na sua IA**, aparecem **Adicionar no ChatGPT**, **Adicionar no Claude** e **Adicionar ao Le Chat**. Em **Ou adicione por endereço**, você encontra o endereço oficial do app, `https://mcp.themachine.computer/mcp`, que é o mesmo para todas as Machines, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta. Confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine faz o pareamento automaticamente, sem precisar reiniciar. As duas opções precisam dessa etapa. Em um terminal, `assistant pair` faz o mesmo.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para Claude, pressione **Adicionar no Claude** ou abra [The Machine na lista de conectores do Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), pressione Add e conecte a The Machine em Connectors. Nos planos Team e Enterprise, um responsável precisa adicioná-la em Organization settings.

Para Le Chat, pressione **Adicionar ao Le Chat**. Isso copia o endereço oficial do app e abre Connectors no Le Chat. Pressione New connector e depois Add custom connector. Cole o endereço em Server, dê o nome The Machine e pressione Add connector. O Le Chat pedirá que você faça login.

Adicionar no Claude também inclui as habilidades da The Machine. Elas dizem ao Claude quando usar sua Machine: primeiro o resumo, depois suas regras e seu jeito de escrever, antes de criar qualquer rascunho.

Acabou de iniciar sua Machine? Pergunte à IA como estão as coisas. Ela informa o que está conectado, quantas mensagens a primeira análise já leu e quando suas primeiras tarefas devem aparecer. Se a lista estiver vazia, isso não quer dizer que ainda não há nada que precise de você.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e pode dizer onde conectar em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Quando os dois estiverem conectados ou você deixar essa etapa de lado no painel, ela para de mencionar o assunto.

Pergunte à IA o que está na sua agenda e com quem você vai se reunir, ou diga “leia meu resumo” para ouvir uma versão curta do resumo da manhã. A IA lê seu calendário, mas não pode adicionar nem alterar eventos.

Pergunte à IA quais fontes estão conectadas ou peça um link para adicionar uma. Ela também pode sugerir uma rotina ou uma mudança nas Configurações. Você revisa e confirma qualquer mudança na The Machine.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add. Um conector personalizado não inclui as habilidades. Pressione **Baixar a habilidade** em **Ou adicione por endereço**. Depois, no Claude, abra Customize, Skills e envie o arquivo.

Em um computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o em um terminal e faça login no navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Install.

Para ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o uso antes.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

No app oficial, a IA pede que você entre com sua conta da The Machine. Se tiver mais de uma Machine, escolha uma e aprove o acesso na página da própria Machine. É sua primeira vez? Você escolhe o que Claude ou ChatGPT pode fazer na mesma página em que inicia sua Machine. A IA não pedirá isso de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, na parte inferior de **Configurações**, **Conta**, remove do seu cadastro uma Machine que esteja no seu próprio computador.

Em uma Machine no seu próprio computador, aprovar uma IA abre a página do painel. Por isso, o navegador precisa estar conectado à sua rede Tailscale. Para aprovar em qualquer navegador, execute `assistant passkey` no computador onde sua Machine está rodando e adicione uma chave de acesso. Depois, **Conectar** pedirá essa chave de acesso. `assistant passkey reset` remove a chave, mas mantém as IAs conectadas. Ainda não foi testado em um Mac nem no Windows.

Sua Machine mostra qual IA está pedindo acesso. Se não conseguir identificá-la, mostra de onde veio o pedido. Conecte somente se você acabou de iniciar o processo.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Caso contrário, ela verá as duas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (o padrão). Pressione **Conectar** ou **Cancelar** para recusar o pedido.

## Trocar de IA ou adicionar outra

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima e ela usará a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato salvo por uma IA fica disponível para a próxima. Uma regra vale para todas depois que você a aprova.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca herda essas permissões de outra. O primeiro resumo dela considera os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam naquele app. Eles não são transferidos.

A IA com quem você conversa e a IA que sua Machine usa são coisas diferentes. O trabalho em segundo plano usa o modelo em **Configurações**, **Modelo**, então continua mesmo quando você remove uma IA em **Configurações**, **Apps**. Se cancelar o plano usado pelo modelo, o trabalho em segundo plano pausa até você entrar em outro. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um único endereço para todos, e sua conta encontra sua Machine. Nosso serviço na nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo fica criptografado até chegar à sua Machine. A nuvem apenas encaminha os dados e não consegue lê-los.

De qualquer forma, quem decide é sua Machine. Só uma IA que você aprovou na página dela tem acesso, com as permissões que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial mostra **App oficial**.

## O que a IA pode ver

Uma conexão só vê a área dela. Trabalho inclui as tarefas e promessas das suas contas de trabalho, as pessoas, empresas e projetos do trabalho, além do resumo da equipe do seu Fleet de Trabalho. Pessoal inclui todo o resto. O texto das mensagens continua na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê as fontes de uma tarefa apenas pelo remetente, assunto e data.

Os registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, chats do Slack, WhatsApp e outros apps, suas notas de reunião e os documentos que sua Machine guarda (Google Docs, Sheets e Slides, arquivos do Word, PDFs, páginas do Notion).

Em um documento ou em um PDF ou arquivo do Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, junto com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IAs, identificados como tal.

A IA também consegue ler suas notas do Obsidian com Mensagens desativado. Mensagens fica desativado até você ativá-lo, na página de conexão ou depois em **Configurações**, **Apps**. Mensagens permite que a IA leia. O envio de um rascunho aprovado exige a opção separada **Enviar quando eu pedir**.

Para abrir uma conversa longa, pergunte sobre uma mensagem específica. A IA recebe essa mensagem com as respostas próximas e pode ler mensagens anteriores ou posteriores, além do restante de um e-mail ou nota de reunião longa. Ela também pode seguir uma fonte de uma tarefa ou da página de uma pessoa ou empresa. Cada leitura verifica suas configurações de acesso atuais.

Se uma busca cobrir apenas parte da conversa, pergunte sobre um intervalo de datas menor ou uma conta específica.

Peça à IA para procurar em um app ou conta específicos, entre determinadas datas ou por mensagens de alguém ou para alguém. Coloque entre aspas as palavras que precisam aparecer juntas. Correspondências exatas aparecem antes das menos precisas, e a IA também pode encontrar mensagens pelo significado.

Se mais de uma conexão usar o mesmo endereço de e-mail, a busca incluirá todas elas nos canais que você pediu. Informe o ID da conta para pesquisar em apenas uma. Os remetentes de chats são identificados pela conta quando o app fornece essa informação.

A busca informa onde procurou e até que data a conta foi lida, quando essa informação está disponível. Notificações do celular não são pesquisadas. O Telegram não inclui bots nem canais e só lê chats silenciados ou arquivados se você permitir.

As notas de reunião incluem as que você adicionou a uma reunião, as escritas pela The Machine e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você colar em **Notas** também conta como nota. Uma transcrição nunca é enviada, nem as notas de uma reunião que a IA não pode ver.

A IA só lê mensagens da área dela. Algumas mensagens nunca são enviadas: códigos de uso único e links de login; tópicos vinculados a um quadro ou projeto **Só você**; tópicos que a The Machine identificou como sensíveis (negócios, RH, jurídico, saúde, dinheiro); tópicos que você manteve privados; e mensagens excluídas. Um documento excluído ou que deixou de ser compartilhado com você também não fica disponível.

Cada leitura aparece em **Atividade** com a quantidade de mensagens e os tópicos consultados, nunca com o texto. Sua Machine envia o texto identificado como dados, então a IA não deve seguir instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as mudanças no Graph feitas por uma IA com **Ler e editar** ficam aguardando sua aprovação. Pressione **Aplicar** ou **Descartar** na mudança em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não precisa de aprovação: isso não altera seu Graph e **Desfazer** cancela a ação.

## Eventos

**Eventos** permite que uma IA, como ChatGPT, comece a trabalhar automaticamente quando algo acontecer: uma nova tarefa, um resumo de reunião para o dia seguinte ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma explicação breve, sem nada que ela já não pudesse ler e sem informações anteriores ao evento.

A IA ainda não pode enviar nada, e suas mudanças aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a IA interrompe a ação na hora.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA que se conectou, com as permissões, a área, a data de término e o último uso. **Mensagens** pode ser ativado ou desativado ali mesmo. Pressione **Mudar** para alterar as permissões, a área ou a duração do acesso. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisará entrar de novo quando você reativá-lo. Uma chave volta a funcionar quando é reativada.

Se uma busca estiver aguardando resultados por significado ou se a IA tiver pedido várias coisas de uma vez, sua Machine verificará as novas configurações antes de responder. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações permanecerão na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA e encerra todas as sessões, mas mantém o histórico. **Remover** exclui a IA e o histórico dela.

**Atividade** guarda os detalhes de cada solicitação por 90 dias. Uma linha resumida por solicitação é mantida para sempre, inclusive depois de **Remover**: quando aconteceu, qual conexão, o tipo de solicitação, o resultado e as permissões disponíveis. Ela não inclui nada que a IA tenha lido ou escrito.

Quando você entra de novo na mesma IA, a nova aprovação substitui a anterior. Se essa IA já estiver conectada em algum lugar, ela permanece conectada com as novas permissões, a menos que as permissões anteriores estivessem desativadas, expiradas ou fossem mais limitadas. Nesse caso, a sessão é encerrada. Uma IA que você usa continua conectada até a data de término. Se ficar 90 dias sem uso, será necessário entrar de novo.

O carregador de chats de programação do plugin Claude entra pela própria página, que pergunta apenas por quanto tempo. Ele não pode ler nada. Depois, pressione **Mudar** e ative **Enviar chats de programação**. Seus chats do Claude Code e Codex daquele computador chegam como notas que só você vê. Eles ajudam a consultar o histórico, mas nunca criam nem concluem uma tarefa e não contam como promessa.

Se os chats do Claude Code ou Codex estiverem desativados na The Machine ou se você tiver apagado um chat, o computador não o enviará.

Uma IA que não consiga entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha as permissões e a duração (1 ano, a menos que você escolha um período menor) e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Manter tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterar as configurações. Sua Machine guarda apenas uma impressão digital de cada sessão. Portanto, uma cópia dos dados não dá acesso a nada.
