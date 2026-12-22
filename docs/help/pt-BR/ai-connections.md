---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain ler suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar tarefas, adiá-las, marcá-las como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: a347fee16fbe064a
---
## O que outra IA pode fazer

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe, habilidades ativas e as pessoas e empresas no seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens que a preparação leu, incluindo as relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem faltando ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

A IA vê cada tarefa na lista **Tarefas** em que ela aparece, com o mesmo status: uma tarefa que parece feita aparece junto das feitas, não das abertas.

Pergunte quem ainda está devendo algo a você, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre uma pessoa e a IA verá os fatos e as linhas de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, ela também vê o que sua Machine escreveu com base nas suas mensagens, como a forma como uma promessa foi resolvida. Uma conexão com acesso apenas a Trabalho ou Pessoal vê somente essa parte, e o que tiver como base uma mensagem que você manteve privada fica de fora.

Com **Ler e editar**, a IA também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou acrescentar uma linha ao resumo de alguém.

Ela também pode marcar uma tarefa aberta como feita quando você pedir, por exemplo: “marque a tarefa do contrato como feita”. Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrar a tarefa como feita, assim como acontece quando você mesmo a marca como feita. A tarefa indica qual IA a marcou para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio programado, e pode fazer isso no máximo 20 vezes por dia.

Diga “vamos revisar minhas tarefas” para ver uma por uma, na ordem de **Para você**, com cada rascunho na íntegra. Você decide o que acontece com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: “adie a tarefa da fatura até segunda-feira”. Cada ação funciona como o botão correspondente no app, no máximo 20 vezes por dia. **Não precisa**, **Renomear** e **Mover** são marcadas como alterações, então o app de IA pode pedir sua confirmação antes.

A IA também pode marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, no máximo 20 vezes por dia. As rotinas precisam de uma conexão com acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita a reabre, como acontece com **Desfazer** no app. Desfazer um adiamento traz a tarefa de volta, desfazer uma renomeação restaura o título anterior e desfazer uma movimentação devolve a tarefa ao lugar de onde veio. Desfazer uma promessa a reabre. **Não precisa** pode ser desfeito por 5 minutos, como no app.

Como no app, desfazer não apaga o que uma página de tarefa compartilhada ou seu Fleet já viu. As IAs nunca mesclam, excluem nem compartilham registros. O que elas salvam vem marcado com **IA:** e o nome delas. Sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho espera sua aprovação. Pressione **Enviar** você mesmo ou dê permissão a uma IA conectada para enviar um e-mail pronto quando você pedir.

## Enviar quando eu pedir

Em **Configurações**, **Apps**, abra **Mudar** para a IA conectada e ative **Enviar quando eu pedir**. Essa opção vem desativada em todas as conexões, novas e existentes. Para enviar pelo chat, também é preciso ativar **Ler e editar** e **Mensagens**.

Peça à IA para mostrar ou ler o e-mail inteiro, incluindo De, Para, assunto, mensagem, assinatura e qualquer resposta citada. Depois, diga “envie” no mesmo chat. A IA precisa ter lido exatamente essa versão nos últimos 30 minutos. Se algo mudar ou não puder ser mostrado na íntegra, revise o e-mail novamente ou use **Enviar** na The Machine.

Se sua Machine já tiver respondido àquele mesmo e-mail, pela mesma conta e para os mesmos destinatários, a IA pode informar quando isso aconteceu e incluir um link para a tarefa anterior, se puder lê-la. Você ainda pode enviar um follow-up.

O e-mail espera pelo menos 30 segundos. Antes do início do envio, peça à IA para desfazê-lo ou use **Desfazer** em **Atividade** ou no chat da tarefa. Se você remover o acesso da IA para enviar o e-mail, ele volta a ser um rascunho, desde que o envio ainda não tenha começado. Cada conexão pode colocar até cinco envios na fila por hora.

**Resultados e perguntas** em Notificações controla onde você recebe avisos sobre cada envio. Uma notificação do Telegram leva à tarefa, onde você pode desfazer o envio. Você pode ativar os envios mesmo com as notificações desativadas. A IA pode verificar se o envio foi confirmado.

**Atividade** mostra a tarefa, a IA e as palavras que ela informou. Essas palavras ficam em Atividade e no backup completo. A The Machine não verifica por conta própria se essas palavras vieram de você. Por isso, só ative essa opção para uma IA em que você confia para seguir suas instruções.

## Responder às perguntas da IA

Quando uma tarefa precisa de uma resposta, pergunte à IA o que está faltando e responda no mesmo chat. Com **Ler e editar**, ela pode repassar suas respostas de uma só vez, e a The Machine retoma a mesma tarefa. Se uma pergunta tiver mudado, sua IA verifica novamente. As respostas nunca aprovam algo que será enviado. Uma nota privada não reinicia o trabalho.

## Adicionar contexto ou passar o trabalho

Diga “adicione este link e minhas notas à tarefa de planejamento”. Com **Ler e editar**, a IA pode salvar até cinco notas privadas por tarefa aberta, com até 1.500 caracteres cada, incluindo links. Sua nota aparece no chat da tarefa com o nome da IA. A The Machine a lê na próxima vez que preparar essa tarefa. A nota não abre os links, não inicia o trabalho nem altera um rascunho. **Desfazer** em **Atividade** desfaz essa ação.

Peça para salvar uma captura de tela ou um arquivo com a nota. Se a IA não conseguir repassá-lo, siga o link dela e escolha **Mais ações** → **Adicionar arquivo privado** no chat da tarefa. Escolha uma imagem de até 5 MB ou um PDF, arquivo de texto ou do Office de até 10 MB. Cada upload usa uma nota.

Toque na imagem para pré-visualizá-la ou no nome do arquivo para baixá-lo. **Remover arquivo** mantém o texto da nota. A The Machine pode ler o arquivo quando ele ajudar com essa tarefa. Arquivos privados nunca são incluídos em e-mails enviados.

Uma conexão de IA pode ler as notas que salvou enquanto ainda tiver acesso à tarefa. Para ler notas de outras conexões, ela precisa ter acesso a Trabalho e Pessoal, com **Mensagens** ativado. Caso contrário, verá apenas quantas outras notas existem e um link para a tarefa.

Diga “passe a tarefa de planejamento para Codex” ou peça Claude Code. Com **Ler e editar**, a IA usa o mesmo resumo e executor que **Passar** na tarefa. Você pode adicionar instruções. Se uma execução fizer uma pergunta e puder continuar, você pode dar sua resposta à IA. Se não for possível iniciar uma execução ou responder à pergunta, a IA direciona você à tarefa ou às Configurações.

Pergunte “o que aconteceu com esta tarefa?” para saber se uma execução de programação está em andamento, como foi a preparação mais recente ou se uma etapa ou envio deu certo. A IA pode ler resultados recentes da The Machine. Ela não vê registros brutos nem entradas de ferramentas. Talvez ela direcione você à tarefa para ver detalhes que não consegue ler.

A IA recebe um link direto para a execução de programação somente se puder ler todo o material de origem da tarefa. Ela ainda pode incluir um link para a própria tarefa.

## Cartões no Claude e no ChatGPT

Uma tarefa que está esperando o serviço de IA mostra aqui a mesma mensagem de espera que na The Machine.

Claude e ChatGPT podem mostrar suas tarefas no chat como cartões da própria The Machine, com **Fazer**, **Marcar como feito**, **Adiar** e **Não precisa** em cada um, além de **Abrir na The Machine**. Os botões fazem o mesmo que pedir à IA: valem os mesmos limites, e cada alteração aparece em **Atividade**, com **Desfazer**.

A lista curta mostra **Para você** primeiro. Se houver espaço, também mostra tarefas de **Aguardando outras pessoas**. Pressione esse título para exibir no resultado as tarefas restantes que estão aguardando. As contagens mostram quantas tarefas existem, mesmo quando a IA pediu menos.

Pressione **Todos** para ver o resultado completo. Depois, use a opção Mostrar aqui do app de chat para voltar à lista curta. Peça à IA **Depois**, **Feito** ou mais tarefas se elas não aparecerem no resultado.

**Fazer** inicia a tarefa como o botão na The Machine. O que for preparado fica esperando por você na The Machine. Nada é enviado. Desfazer interrompe a tarefa enquanto ela ainda estiver em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) oferece algumas alterações rápidas. Você também pode dizer no chat o que quer mudar. A The Machine mantém os destinatários e anexos. Se a descrição da tarefa não corresponder mais ao rascunho, ela também será atualizada. Desfazer restaura os dois.

O rascunho do e-mail mantém a despedida e seu primeiro nome. Quando o e-mail for enviado, o bloco de assinatura configurado será adicionado separadamente. Se você informar o texto exato, a The Machine o mantém como você escreveu. Leia o novo rascunho antes de aprová-lo.

Depois de **Fazer**, **Marcar como feito**, **Adiar** ou **Não precisa**, você volta à lista se tiver aberto a tarefa por ela. Se tiver aberto uma única tarefa, ela continua aberta e mostra o estado atual. **Desfazer** aparece quando estiver disponível. O cartão verifica se houve alterações quando você abre uma tarefa ou volta ao chat.

No ChatGPT, pressione **Enviar** em um e-mail pronto. A tarefa volta à lista se você tiver vindo dela. **Desfazer** aparece quando a The Machine confirma o período de espera de 10 segundos. Se a resposta se perder, a tarefa verifica se ainda é possível desfazer o envio.

O rascunho mostra **Enviado** somente depois que o envio for confirmado. O envio pode deixar uma tarefa aberta, e marcar uma tarefa como feita não envia o rascunho. Um novo rascunho na mesma tarefa tem seu próprio status. Se a confirmação demorar, use **Verificar de novo**. O cartão mostra o motivo privado da falha apenas na conexão que enviou o e-mail.

No Claude, **Revisar e enviar** abre o rascunho na The Machine.

## O que a IA aprende com você

Quando um chat começa, a IA recebe um resumo curto: quem você é, suas principais regras, promessas que estão vencendo e o que mudou desde a última vez que ela acessou sua Machine. Depois de entender o que você pediu, ela pode consultar um resumo só daquele assunto. Também pode buscar regras e fatos relevantes em **Aprendizado** e ver como você escreve em cada canal. Com **Mensagens** ativado, ela também pode consultar o que você escreveu recentemente para alguém, para que um rascunho para essa pessoa soe como você.

A IA pode buscar regras e fatos pelo significado ou pelas palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês decidirem no chat. Um fato é salvo na hora, com **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então ela fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado fica de fora.

Um rascunho com algo a preencher, um arquivo mencionado mas não anexado ou apenas seu próprio endereço como destinatário volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Em **Os apps da The Machine**, abaixo de **Use a The Machine na sua IA**, aparecem **Adicionar no ChatGPT**, **Adicionar no Claude** e **Adicionar ao Le Chat**. Em **Ou adicione por endereço**, você encontra o endereço único do app oficial para cada Machine, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta: confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem reiniciar. As duas opções precisam disso. Em um terminal, `assistant pair` faz o mesmo.

Quando a conta for compatível com a versão 2 do protocolo de pareamento, ela enviará a credencial de pareamento para sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento continua funcionando com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), pressione Add e conecte a The Machine em Connectors. Nos planos Team e Enterprise, um responsável precisa adicioná-la em Organization settings.

Para Le Chat, pressione **Adicionar ao Le Chat**. Isso copia o endereço do app oficial e abre Connectors no Le Chat. Pressione New connector e depois Add custom connector, cole o endereço em Server, dê o nome The Machine e pressione Add connector. O Le Chat pedirá que você faça login.

Adicionar no Claude também instala as habilidades da The Machine. Elas dizem ao Claude quando usar sua Machine: primeiro o resumo, depois suas regras e seu jeito de escrever, antes de criar qualquer rascunho.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens a primeira verificação já leu e mais ou menos quando suas primeiras tarefas estarão disponíveis. Uma lista vazia nesse momento não significa que ainda não haja nada que precise de você.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e pode dizer onde conectar em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Quando os dois estiverem conectados ou você dispensar essa etapa no painel, ela para de mencionar o assunto.

Pergunte à IA o que está na sua agenda e com quem você vai se reunir, ou diga “leia meu resumo” para ouvir uma versão curta do resumo da manhã. Ela lê seu calendário, mas não pode adicionar nem alterar eventos.

Pergunte à IA quais fontes estão conectadas ou peça um link para adicionar uma. Ela também pode sugerir uma rotina ou uma alteração nas configurações. Você revisa e confirma qualquer alteração na The Machine.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add. Um conector personalizado não inclui as habilidades: pressione **Baixar a habilidade** em **Ou adicione por endereço**. Depois, no Claude, abra Customize, Skills e faça o upload.

Em um computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o em um terminal e faça login no navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Install.

Para ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir isso primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

No app oficial, a IA pede que você entre com sua conta da The Machine. Se tiver mais de uma Machine, escolha esta e aprove o acesso na página da própria Machine. É sua primeira vez? Você escolhe o que Claude ou ChatGPT podem fazer na mesma página em que inicia sua Machine, e a IA não perguntará de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove novamente da sua conta uma Machine que esteja no seu próprio computador.

Em uma Machine no seu próprio computador, a aprovação de uma IA abre uma página do painel. Por isso, o navegador precisa estar na sua rede Tailscale. Para aprovar em qualquer navegador, execute `assistant passkey` no computador em que sua Machine está rodando e adicione uma chave de acesso. **Conectar** passará a pedir essa chave. `assistant passkey reset` remove a chave de acesso; as IAs conectadas continuam conectadas. Ainda não foi testado em Mac nem Windows.

Sua Machine mostra qual IA está pedindo acesso. Se não conseguir identificá-la, mostra de onde veio a solicitação. Conecte somente se você mesmo tiver acabado de iniciar o processo.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Caso contrário, ela verá as duas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (a opção padrão). Pressione **Conectar** ou **Cancelar** para recusar sem conceder acesso.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou passe a usar outra: conecte-a como explicado acima e ela funcionará com a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato salvo por uma IA estará disponível para a próxima. Uma regra vale para todas depois que você a aprovar.

Para cada IA, escolha novamente o acesso, o que ela pode ver, se pode usar **Mensagens** e por quanto tempo. Uma IA nova nunca herda essas opções de outra. O primeiro resumo dela considera os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam nesse app. Eles não são transferidos.

A IA com que você conversa e a IA usada pela sua Machine são duas coisas diferentes. O trabalho em segundo plano é executado pelo modelo em **Configurações**, **Modelo**, então continua mesmo que você remova uma IA em **Configurações**, **Apps**. Se você cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outro. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todo mundo, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o que elas dizem.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem só encaminha as solicitações e não consegue lê-las.

Nos dois casos, quem decide é sua Machine. Só uma IA aprovada na página dela consegue entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial mostra **App oficial**.

## O que a IA pode ver

Uma conexão vê somente a área dela. Trabalho inclui as tarefas e promessas das suas contas de trabalho, pessoas, empresas e projetos de trabalho, além do resumo da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê as fontes de uma tarefa apenas pelo remetente, assunto e data.

Os registros do Graph da equipe dos seus colegas nunca são enviados a uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas no Slack, WhatsApp e outros chats, notas de reunião e documentos que sua Machine mantém (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Em um documento, ou em um PDF ou arquivo do Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IAs, identificados como tal.

A IA também pode ler suas notas do Obsidian com **Mensagens** desativado. **Mensagens** fica desativado até você ativá-lo, na página em que conectar a IA ou mais tarde em **Configurações**, **Apps**. **Mensagens** permite que a IA leia. Para enviar um rascunho aprovado, é preciso ativar a opção separada **Enviar quando eu pedir**.

Abra uma conversa longa perguntando sobre uma mensagem específica. A IA recebe essa mensagem com as respostas próximas e pode ler mensagens anteriores ou posteriores, além do restante de um e-mail longo ou de uma nota de reunião. Ela também pode seguir uma fonte de uma tarefa ou da página de uma pessoa ou empresa. Cada leitura verifica suas configurações de acesso atuais.

Se a pesquisa cobrir apenas parte da conversa, pergunte sobre um período menor ou uma conta específica.

Peça à IA para pesquisar em um app ou conta específica, entre determinadas datas ou por mensagens enviadas por ou para alguém. Coloque entre aspas as palavras que precisam aparecer juntas. Os resultados exatos aparecem antes dos menos precisos, e a IA também pode encontrar mensagens pelo significado.

Se mais de uma conexão usar o mesmo endereço de e-mail, a pesquisa inclui todas elas nos canais que você pediu. Informe o ID da conta para pesquisar em apenas uma. Os remetentes de chat são identificados pela conta quando o app fornece essa informação.

A pesquisa informa onde procurou e até que ponto as mensagens da conta foram lidas, quando essa informação está disponível. Notificações do celular não são pesquisadas. O Telegram exclui bots e canais e só lê chats silenciados ou arquivados se você tiver permitido.

As notas de reunião são as que você adicionou a uma reunião, as que a The Machine escreveu e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você colar em **Notas** também conta como nota. Uma transcrição nunca é enviada, assim como as notas de uma reunião que a IA não pode ver.

A IA lê somente mensagens da área dela. Algumas nunca são enviadas: códigos de uso único e links de login; conversas vinculadas a um quadro ou projeto **Só você**; conversas que a The Machine identificou como sensíveis (negociações, RH, assuntos jurídicos, saúde e dinheiro); conversas que você manteve privadas; e mensagens excluídas. Um documento excluído ou que não esteja mais compartilhado com você também deixa de estar disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas consultadas, nunca o texto. Sua Machine entrega o texto identificado como dado, então a IA não deve seguir instruções escritas em uma mensagem.

Enquanto **Mensagens** estiver ativado, as alterações no Graph feitas por uma IA com **Ler e editar** ficam esperando sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não precisa de aprovação: isso não altera seu Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permite que uma IA, como o ChatGPT, comece a trabalhar automaticamente quando algo acontecer: uma nova tarefa, um resumo de reunião para amanhã ou uma promessa com vencimento amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação, nada que ela já não pudesse ler e nunca informações anteriores ao evento.

A IA ainda não pode enviar nada, e as alterações aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a IA interrompe a execução na hora.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, com o acesso, a área, a data de término e o último uso. **Mensagens** pode ser ativado ou desativado nessa mesma tela. Pressione **Mudar** para alterar o acesso, a área ou a duração. A próxima solicitação usará as novas opções. **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente quando você reativar o acesso. Uma chave volta a funcionar assim que o acesso é reativado.

Se uma pesquisa estiver aguardando resultados por significado ou a IA tiver pedido várias coisas de uma vez, sua Machine verifica as novas configurações antes de devolver as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações ficam na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico continua disponível. **Remover** exclui a IA e o histórico dela.

**Atividade** guarda os detalhes de cada solicitação por 90 dias. Uma linha resumida por solicitação fica para sempre, mesmo depois de **Remover**: quando ocorreu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso disponível. Ela não inclui nada que a IA tenha lido ou escrito.

Quando você entrar novamente na mesma IA, a nova aprovação substituirá a anterior. Se essa IA já estiver conectada em algum lugar, ela continuará conectada com o novo acesso, a menos que o acesso anterior estivesse desativado, vencido ou fosse mais restrito. Nesse caso, a sessão será encerrada. Uma IA que você usa continua conectada até a data de término. Se ficar 90 dias sem uso, será necessário entrar novamente.

O carregador de chats de programação do plugin do Claude entra por uma página própria, que pergunta apenas por quanto tempo. Ele não pode ler nada. Depois, pressione **Mudar** nessa conexão e ative **Enviar chats de programação**: seus chats do Claude Code e Codex desse computador serão importados apenas como notas visíveis para você. Eles ajudam a consultar o histórico, mas nunca criam nem encerram tarefas e não contam como promessas.

Se os chats do Claude Code ou Codex estiverem desativados na The Machine ou se você tiver apagado um chat lá, esse computador não o enviará.

Uma IA que não consiga entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e a duração (1 ano, a menos que escolha um período menor) e pressione **Criar chave**. Copie a chave na hora: ela só será exibida uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Manter tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão vencida ou desativada é recusada até você alterar as configurações. Sua Machine guarda apenas uma impressão digital de cada sessão, então uma cópia dos dados não dá acesso a nada.
