---
title: Conecte outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain ler suas tarefas e seu Graph. Com Ler e editar, elas também podem adicionar, adiar ou marcar tarefas como feitas e fazer mudanças que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 4827f09f4344dd23
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe, habilidades ativas e as pessoas e empresas no seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps compatíveis com prompts MCP também podem exibi-las como comandos de barra. Todas as mensagens lidas na preparação, inclusive as relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vieram de notas ou se suas fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

A IA vê cada tarefa na lista de **Tarefas** onde ela aparece, com o mesmo status: as que parecem concluídas ficam junto das concluídas, não das abertas.

Pergunte quem ainda está devendo algo para você, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre uma pessoa e a IA verá os fatos e as frases de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, ela também vê o que sua Machine escreveu com base nas suas mensagens, como a forma como uma promessa foi cumprida. Uma conexão apenas de Trabalho ou Pessoal vê somente essa parte. O que se basear em uma mensagem que você manteve privada fica de fora.

Com **Ler e editar**, ela também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou adicionar uma frase ao resumo de alguém.

Ela também pode marcar uma tarefa aberta como feita quando você pedir, por exemplo: “marque como feita a tarefa do contrato”. Funciona como **Marcar como feita** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrar a tarefa como feita, assim como quando você mesmo a marca. A tarefa informa qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado, e pode fazer isso no máximo 20 vezes por dia.

Diga “vamos revisar minhas tarefas” para analisá-las uma por uma na ordem de **Para você**, com cada rascunho completo. Você decide o que acontece com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: “adie a tarefa da fatura até segunda-feira”. Cada ação funciona como o botão correspondente no app, com limite de 20 por dia. As ações Não precisa, Renomear e Mover são marcadas como mudanças, então o app de IA pode pedir sua confirmação primeiro.

A IA também pode marcar uma promessa como concluída ou como não necessária, alterar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com limite de 20 por dia. Para rotinas, a conexão precisa ter acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada mudança aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita reabre a tarefa, assim como **Desfazer** no app. Desfazer um adiamento restaura a tarefa, desfazer uma renomeação restaura o título anterior e desfazer uma mudança de área leva a tarefa de volta. Desfazer uma promessa a reabre. A opção Não precisa pode ser desfeita por 5 minutos, assim como no app.

Assim como no app, Desfazer não apaga o que uma página de tarefa compartilhada ou seu Fleet já viu. A IA nunca combina, exclui nem compartilha registros. O que ela salva aparece como **IA:** seguido do nome dela, e sua Machine trata isso como algo que ela afirma, nunca como uma instrução sua.

Um rascunho espera sua aprovação. Pressione **Enviar** você mesmo ou dê permissão a uma IA conectada para enviar um e-mail pronto quando você pedir.

## Enviar quando eu pedir

Em **Configurações**, **Apps**, abra **Mudar** para a IA conectada e ative **Enviar quando eu pedir**. Essa opção vem desativada em todas as conexões, novas e existentes. Para enviar pelo chat, também é preciso ativar **Ler e editar** e **Mensagens**.

Peça à IA para mostrar ou ler o e-mail inteiro, incluindo De, Para, assunto, mensagem, assinatura e qualquer resposta citada. Depois, diga “envie” no mesmo chat. A IA precisa ter lido exatamente essa versão nos últimos 30 minutos. Se algo mudar ou não puder ser exibido por completo, revise o e-mail novamente ou use **Enviar** na The Machine.

Se sua Machine já respondeu a esse e-mail exato, da mesma conta e para os mesmos destinatários, a IA pode mostrar quando isso aconteceu e criar um link para a tarefa anterior, se conseguir acessá-la. Você ainda pode enviar um follow-up.

O e-mail espera pelo menos 30 segundos antes de ser enviado. Até o envio começar, peça à IA para desfazê-lo ou use **Desfazer** em Atividade ou no chat da tarefa. Se você remover o acesso da IA para enviar o e-mail, ele volta a ser um rascunho, desde que o envio ainda não tenha começado. Cada conexão pode deixar até cinco envios na fila por hora.

**Resultados e perguntas**, em Notificações, controla onde você recebe avisos sobre cada envio. Uma notificação do Telegram leva à tarefa, onde você pode desfazer o envio. Você pode ativar o envio mesmo com as notificações desativadas. A IA pode verificar se o envio foi confirmado.

**Atividade** mostra a tarefa, a IA e as palavras que ela informou. Essas palavras ficam em Atividade e no backup completo. A The Machine não verifica por conta própria se as palavras vieram de você, então ative essa opção somente para uma IA em que você confia para seguir suas instruções.

## Responda às perguntas da IA

Quando uma tarefa precisa de uma resposta, pergunte à sua IA o que está faltando e responda no mesmo chat. Com **Ler e editar**, ela pode enviar suas respostas de uma só vez, e a The Machine retoma a mesma tarefa. Se uma pergunta tiver mudado, a IA verifica de novo. As respostas nunca aprovam nada que será enviado. Uma nota privada não retoma o trabalho.

## Adicione contexto ou encaminhe o trabalho

Diga “adicione este link e minhas notas à tarefa de planejamento”. Com **Ler e editar**, a IA pode salvar até cinco notas privadas por tarefa aberta, com até 1.500 caracteres cada, incluindo links. Sua nota aparece no chat da tarefa com o nome da IA. A The Machine a lê na próxima vez que preparar essa tarefa. A nota não abre os links, não inicia o trabalho nem altera um rascunho. **Desfazer**, em **Atividade**, remove a nota.

Peça para salvar uma captura de tela ou um arquivo junto com a nota. Se a IA não puder enviar o arquivo, siga o link dela e escolha **Mais ações** → **Adicionar arquivo privado** no chat da tarefa. Escolha uma imagem de até 5 MB ou um PDF, arquivo de texto ou do Office de até 10 MB. Cada envio usa uma nota.

Toque na imagem para visualizá-la ou no nome do arquivo para baixá-lo. **Remover arquivo** mantém o texto da nota. A The Machine pode ler o arquivo quando isso ajudar com a tarefa. Arquivos privados não são incluídos nos e-mails enviados.

Uma conexão de IA pode ler as notas que salvou enquanto ainda tiver acesso à tarefa. Para ler notas de outras conexões, ela precisa ter acesso a Trabalho e Pessoal e **Mensagens** ativado. Caso contrário, verá apenas quantas outras notas existem e um link para a tarefa.

Diga “passe a tarefa de planejamento para Codex” ou peça Claude Code. Com **Ler e editar**, a IA usa o mesmo resumo e executor de **Passar** na tarefa. Você pode adicionar instruções. Se um trabalho fizer uma pergunta e puder continuar, você pode responder à IA. Se não for possível iniciar um trabalho ou responder a uma pergunta, a IA direciona você para a tarefa ou para Configurações.

Pergunte “o que aconteceu com esta tarefa?” para saber se um trabalho de programação está em andamento, como foi a última preparação ou se uma etapa ou envio deu certo. A IA pode ler resultados recentes da The Machine. Ela não vê registros brutos nem entradas de ferramentas. Talvez ela direcione você à tarefa para ver detalhes que não consegue ler.

A IA só recebe um link direto para a execução de programação se puder ler todo o material de origem da tarefa. Ela ainda pode criar um link para a própria tarefa.

## Cartões no Claude e no ChatGPT

Uma tarefa que está esperando pelo serviço de IA exibe aqui a mesma mensagem de espera que na The Machine.

Claude e ChatGPT podem exibir suas tarefas como cartões da própria The Machine no chat, com **Fazer**, **Marcar como feita**, **Adiar** e **Não precisa** em cada cartão, além de **Abrir na The Machine**. Um botão faz o mesmo que pedir à IA: respeita os mesmos limites, e cada mudança aparece em **Atividade**, com **Desfazer**.

A lista resumida mostra primeiro **Para você**. Se houver espaço, ela também mostra tarefas de **Aguardando outras pessoas**. Pressione esse título para exibir no resultado as demais tarefas que estão aguardando. As contagens mostram quantas tarefas existem, mesmo quando a IA pediu menos.

Pressione **Todos** para ver o resultado completo e use a opção Mostrar aqui do app de chat para voltar à lista resumida. Peça à IA **Depois**, **Feito** ou mais tarefas se elas não aparecerem no resultado.

**Fazer** inicia a tarefa como o botão da The Machine. O que for preparado fica esperando por você na The Machine. Nada é enviado. Desfazer interrompe o trabalho enquanto ele ainda estiver em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) oferece opções rápidas de mudança. Você também pode dizer no chat o que quer mudar. A The Machine mantém os destinatários e anexos. Se a descrição da tarefa não corresponder mais ao rascunho, ela também será atualizada. Desfazer restaura os dois.

O rascunho de e-mail mantém o encerramento e seu primeiro nome. Sua assinatura configurada é adicionada separadamente no envio. Se você fornecer o texto exato, a The Machine o mantém como foi escrito. Leia o novo rascunho antes de aprová-lo.

Depois de **Fazer**, **Marcar como feita**, **Adiar** ou **Não precisa**, você volta à lista se abriu a tarefa por ela. Se abriu uma única tarefa, ela continua aberta e mostra o status atual. A opção **Desfazer** aparece quando está disponível. O cartão verifica se houve mudanças quando você abre uma tarefa ou volta ao chat.

No ChatGPT, pressione **Enviar** em um rascunho de e-mail pronto. Se você veio de uma lista, volta para ela. **Desfazer** aparece quando a The Machine confirma a espera de 10 segundos. Se a resposta não chegar, a tarefa verifica se ainda dá tempo de desfazer o envio.

O rascunho mostra **Enviado** somente quando o envio é confirmado. Um envio pode deixar uma tarefa aberta, e marcar uma tarefa como feita não envia o rascunho. Um novo rascunho na mesma tarefa tem seu próprio status. Se a confirmação demorar, use **Verificar de novo**. O cartão só mostra um motivo de falha privado na conexão que fez o envio.

No Claude, **Revisar e enviar** abre o rascunho na The Machine.

## O que a IA aprende com você

Quando um chat começa, a IA recebe um resumo curto: quem você é, suas principais regras, promessas que vencem em breve e o que mudou desde a última vez que ela acessou sua Machine. Quando sabe o que você pediu, ela pode obter um resumo apenas sobre esse assunto. Também pode buscar regras e fatos relevantes em **Aprendizado** e consultar seu jeito de escrever em cada canal. Com **Mensagens** ativado, ela também pode ver o que você escreveu recentemente para alguém, para que um rascunho para essa pessoa soe como você.

A IA pode buscar regras e fatos por significado ou por palavras exatas, inclusive termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês decidirem no chat. Um fato é salvo na hora, e você pode usar **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e qual foi o resultado. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado fica de fora.

Um rascunho com algo ainda por preencher, um arquivo mencionado mas ausente ou apenas seu próprio endereço vai de volta para a IA corrigir. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conecte uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine** estão **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, estão o endereço único do app oficial para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, ambos com **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta. Confira se o código exibido é o mesmo, confirme e escolha um nome. Sua Machine é pareada automaticamente, sem reiniciar. As duas opções precisam disso. Em um terminal, `assistant pair` faz o mesmo.

Quando a conta oferece suporte à versão 2 do protocolo de pareamento, ela envia a credencial de pareamento à sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, alguém responsável precisa adicioná-la nas configurações da organização.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens foram lidas até agora na primeira análise e quando suas primeiras tarefas devem aparecer. Uma lista vazia nesse momento não significa que ainda não há nada que precise da sua atenção.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e informa onde você pode conectá-lo em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Quando os dois estiverem conectados ou você adiar essa etapa no painel, ela para de mencioná-la.

Pergunte à IA o que está na sua agenda e com quem você vai se reunir, ou diga “leia meu resumo” para ouvir uma versão curta do resumo da manhã. Ela lê seu calendário, mas não pode adicionar nem alterar eventos.

Pergunte à IA quais fontes estão conectadas ou peça um link para adicionar uma. Ela também pode sugerir uma rotina ou uma mudança nas configurações. Você revisa e confirma qualquer mudança na The Machine.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro o resumo, depois suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. No Claude, abra Customize, Skills e envie o arquivo.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

No computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o em um terminal e entre na sua conta pelo navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Install.

Para ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o app primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tem um endereço.

Para usar seu endereço privado ou uma Machine fora da Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se você tiver mais de uma Machine, escolha uma e depois aprove o acesso na página dela. É sua primeira vez? Você escolhe o que Claude ou ChatGPT pode fazer na mesma página em que inicia sua Machine, e a IA não pergunta de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove do seu account uma Machine que está no seu próprio computador.

Em uma Machine no seu próprio computador, a aprovação de uma IA abre a página do painel. Por isso, o navegador precisa estar na sua rede Tailscale. Para aprovar em qualquer navegador, execute `assistant passkey` no computador onde sua Machine está e adicione uma chave-senha. **Conectar** pedirá essa chave-senha. `assistant passkey reset` a remove, mas as IAs conectadas continuam conectadas. Ainda não foi testado no Mac nem no Windows.

Sua Machine mostra qual IA está pedindo acesso. Se não conseguir identificá-la, mostra de onde veio o pedido. Conecte somente se você acabou de iniciar essa ação.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode acessar. Caso contrário, ela terá acesso às duas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (o padrão). Pressione **Conectar** ou **Cancelar** para recusar sem permitir o acesso.

## Troque ou adicione uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou passe a usar outra: conecte-a como explicado acima para que ela funcione com a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato salvo por uma IA estará disponível para a próxima. Uma regra vale para todas depois que você a aprovar.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca herda essas configurações de outra. O primeiro resumo dela cobre os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam nesse app. Eles não são transferidos.

A IA com quem você conversa e a IA usada pela sua Machine são coisas diferentes. O trabalho em segundo plano usa o modelo em **Configurações**, **Modelo**, então continua mesmo se você remover uma IA em **Configurações**, **Apps**. Se cancelar o plano desse modelo, o trabalho em segundo plano será pausado até você entrar em outro. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um único endereço para todos, e sua conta encontra sua Machine. Nosso serviço na nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha o conteúdo e não consegue lê-lo.

Nos dois casos, quem decide é sua Machine. Só uma IA aprovada na página dela tem acesso, e apenas ao que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece como **App oficial**.

## O que a IA pode ver

Uma conexão vê apenas a área à qual tem acesso. Trabalho inclui tarefas e promessas das suas contas de trabalho, pessoas, empresas, projetos e o resumo da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê as fontes de uma tarefa apenas pelo remetente, assunto e data.

Registros do Graph da equipe dos colegas nunca são enviados a uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas no Slack, WhatsApp e outros chats, suas notas de reunião e os documentos que sua Machine mantém (Google Docs, Sheets, Slides, arquivos do Word, PDFs e páginas do Notion).

No caso de um documento ou de um PDF ou arquivo do Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IA, identificados como tal.

Ela também pode ler suas notas do Obsidian com Mensagens desativado. Mensagens fica desativado até você ativá-lo, na página em que conecta a IA ou mais tarde em **Configurações**, **Apps**. Mensagens permite que a IA leia. Para enviar um rascunho aprovado, é preciso ativar separadamente **Enviar quando eu pedir**.

Abra uma conversa longa perguntando sobre uma mensagem específica. A IA recebe essa mensagem e as respostas próximas, e pode ler mensagens anteriores ou posteriores, além do restante de um e-mail ou nota de reunião longa. Ela também pode seguir uma fonte de uma tarefa ou da página de uma pessoa ou empresa. Cada leitura verifica suas configurações de acesso atuais.

Se a busca cobrir apenas parte da conversa, pergunte sobre um período menor ou uma conta específica.

Peça à IA para pesquisar em um app ou conta específica, entre determinadas datas ou mensagens de ou para alguém. Coloque entre aspas as palavras que precisam aparecer juntas. Os resultados exatos aparecem primeiro, mas a IA também pode encontrar mensagens pelo significado.

Se mais de uma conexão usar o mesmo endereço de e-mail, a busca inclui todas elas nos canais que você pediu. Informe o ID da conta para pesquisar em apenas uma. Os remetentes de chat são identificados pela conta, quando o app fornece essa informação.

A busca informa onde procurou e até que data as mensagens da conta foram lidas, quando essa informação está disponível. Notificações do celular não são pesquisadas. O Telegram exclui bots e canais e só lê chats silenciados ou arquivados se você tiver autorizado o acesso a eles.

As notas de reunião incluem as que você adicionou a uma reunião, as escritas pela The Machine e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você colar em **Notas** também conta como nota. As transcrições nunca são enviadas, assim como as notas de reuniões que a IA não pode acessar.

A IA só lê mensagens da área à qual tem acesso. Alguns conteúdos nunca são enviados: códigos de uso único e links de acesso, conversas vinculadas a um quadro ou projeto **Só você**, conversas que a The Machine identificou como confidenciais (negócios, RH, jurídico, saúde ou dinheiro), conversas que você manteve privadas e mensagens excluídas. Um documento excluído ou que não esteja mais compartilhado com você também não fica disponível.

Cada leitura aparece em **Atividade** com a quantidade de mensagens e as conversas acessadas, mas nunca com o texto. Sua Machine envia o texto como dados, então a IA não deve seguir instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as mudanças no Graph feitas por uma IA com **Ler e editar** ficam aguardando sua aprovação. Pressione **Aplicar** ou **Descartar** na mudança em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não fica aguardando: nada disso altera seu Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permite que uma IA como o ChatGPT comece a trabalhar automaticamente quando algo acontecer: uma nova tarefa, um resumo para uma reunião de amanhã ou uma promessa que vence amanhã. Cada evento vem desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve justificativa, nada que ela já não pudesse ler e nunca informações anteriores ao evento.

A IA continua sem poder enviar nada, e as mudanças aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a IA a interrompe na hora.

## Em Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, junto com o acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou o prazo. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente quando você reativar o acesso. Uma chave volta a funcionar quando o acesso é reativado.

Se uma busca estiver aguardando resultados por significado ou se a IA tiver pedido várias coisas de uma vez, sua Machine verifica as novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações continuam na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico continua disponível. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Um registro resumido de cada solicitação é mantido para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o nível de acesso. Ele não inclui nada que a IA tenha lido ou escrito.

Quando você entra de novo na mesma IA, a nova aprovação substitui a anterior. Onde essa IA já estiver conectada, ela continua conectada com o novo acesso, a menos que a aprovação anterior estivesse desativada, tivesse expirado ou permitisse menos acesso. Nesse caso, a sessão termina. Uma IA que você usa permanece conectada até a data de término. Uma que não for usada por 90 dias pedirá que você entre novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e por quanto tempo ela vale (1 ano, a menos que você escolha um período menor) e pressione **Criar chave**. Copie a chave na hora, pois ela será exibida uma única vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha a segurança

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterar as configurações. Sua Machine mantém apenas uma impressão digital de cada sessão, então uma cópia dos dados dela não dá acesso a nada.
