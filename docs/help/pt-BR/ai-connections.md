---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain ler suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar tarefas, adiá-las, marcá-las como feitas e fazer mudanças que você pode desfazer.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 9fb51eeff573057b
---
## O que outra IA pode fazer

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens lidas durante a preparação, incluindo as relacionadas, precisam estar dentro do acesso a Trabalho ou Pessoal da conexão.

As habilidades ficam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem indisponíveis ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

As IAs veem cada tarefa onde ela aparece na sua lista **Tarefas**, com o mesmo status: as que parecem feitas aparecem com as concluídas, não com as abertas.

Pergunte quem ainda está devendo algo a você, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre alguém para ver os fatos e as linhas de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, elas também veem o que sua Machine escreveu a partir das suas mensagens, como a forma como uma promessa foi resolvida. Uma conexão com acesso apenas a Trabalho ou Pessoal vê somente essa parte. O que depender de uma mensagem que você manteve privada não aparece.

Com **Ler e editar**, elas também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou incluir uma linha no resumo de alguém.

Quando você pedir, elas também podem marcar uma tarefa aberta como feita, por exemplo: "marque como feita a tarefa do contrato". Funciona como **Marcar como feita** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrar a tarefa como feita, assim como quando você mesmo a marca como feita. A tarefa indica qual IA a marcou, para você saber que não foi você. As IAs não podem marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado, e podem marcar no máximo 20 por dia.

Diga "vamos revisar minhas tarefas" para passar por elas uma a uma, na ordem de **Para você**, com cada rascunho completo. Você decide o que acontece com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, até 20 vezes por dia. As ações Não precisa, Renomear e Mover são marcadas como mudanças, para que o app de IA possa pedir sua confirmação antes.

As IAs também podem marcar uma promessa como feita ou como não necessária, alterar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, até 20 vezes por dia. As rotinas exigem uma conexão com acesso a Trabalho e Pessoal. Rotinas novas ou alteradas ficam na The Machine.

Cada mudança aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita a reabre, assim como **Desfazer** no app. Desfazer um adiamento traz a tarefa de volta, desfazer uma renomeação restaura o título anterior e desfazer uma mudança de área move a tarefa de volta. Desfazer uma promessa a reabre. A ação Não precisa pode ser desfeita por 5 minutos, assim como no app.

Assim como no app, Desfazer não altera o que uma página de tarefa compartilhada ou seu Fleet já viu. As IAs nunca mesclam, excluem ou compartilham registros. O que elas salvam é marcado como **IA:** com o nome delas, e sua Machine trata isso como uma informação fornecida pela IA, nunca como uma instrução sua.

Um rascunho espera até você aprová-lo. Pressione **Enviar** você mesmo ou permita que uma IA conectada envie um e-mail pronto quando você pedir.

## Converse com ela no app Claude

Com a The Machine conectada, inicie uma conversa por voz no app Claude e pergunte, por exemplo: “O que preciso resolver hoje?” ou “Do que se trata esse projeto?”. Claude consulta sua Machine e responde em voz alta, usando seu próprio plano do Claude.

Se Claude esperar você tocar na tela antes de consultar algo, configure as ferramentas da The Machine como sempre permitidas nas configurações do conector do Claude.

## Enviar quando eu pedir

Em **Configurações**, abra **Apps**, selecione **Mudar** na IA conectada e ative **Enviar quando eu pedir**. Essa opção vem desativada em todas as conexões, novas e existentes. Para enviar pelo chat, também é preciso ativar **Ler e editar** e **Mensagens**.

Peça à IA para mostrar ou ler o e-mail completo, incluindo De, Para, assunto, mensagem, assinatura e qualquer resposta citada. Depois, diga “envie” no mesmo chat. A IA precisa ter lido exatamente essa versão nos últimos 30 minutos. Se algo mudar ou o e-mail não puder ser mostrado por completo, revise-o novamente ou use **Enviar** na The Machine.

Se sua Machine já respondeu ao mesmo e-mail, da mesma conta e para os mesmos destinatários, a IA pode mostrar quando isso aconteceu e criar um link para a tarefa anterior, se conseguir lê-la. Você ainda pode enviar um follow-up.

O e-mail espera pelo menos 30 segundos antes de ser enviado. Até o envio começar, peça à IA para desfazê-lo ou use **Desfazer** em Atividade ou no chat da tarefa. Se você remover a permissão da IA para enviar o e-mail, ele volta a ser um rascunho, desde que o envio ainda não tenha começado. Cada conexão pode deixar na fila até cinco envios por hora.

**Resultados e perguntas**, em Notificações, controla onde você recebe avisos sobre cada envio. Uma notificação do Telegram leva à tarefa, onde você pode desfazer o envio. Você pode ativar o envio mesmo com as notificações desativadas. A IA pode verificar se o envio foi confirmado.

**Atividade** mostra a tarefa, a IA e as palavras que ela informou. Essas palavras ficam em Atividade e no backup completo. A The Machine não verifica de forma independente se as palavras vieram de você. Por isso, só ative essa opção para uma IA em que você confia para seguir suas instruções.

## Responder às perguntas da IA

Quando uma tarefa precisar de uma resposta, pergunte à sua IA o que está faltando e responda no mesmo chat. Com **Ler e editar**, ela pode enviar suas respostas de uma só vez, e a The Machine retoma a mesma tarefa. Se uma pergunta mudar, sua IA verifica novamente. As respostas nunca aprovam algo que será enviado. Uma nota privada não reinicia o trabalho.

## Adicionar contexto ou passar o trabalho

Diga “adicione este link e minhas notas à tarefa de planejamento”. Com **Ler e editar**, a IA pode salvar até cinco notas privadas por tarefa aberta, com até 1.500 caracteres cada, incluindo links. Sua nota aparece no chat da tarefa com o nome da IA. A The Machine a lê na próxima vez que preparar essa tarefa. Ela não abre os links, não inicia o trabalho nem altera um rascunho. **Desfazer**, em **Atividade**, reverte a ação.

Peça para salvar uma captura de tela ou um arquivo junto com a nota. Se a IA não conseguir compartilhar o arquivo, abra o link e adicione-o ao chat da tarefa usando **+** ao lado da caixa de mensagem (o clipe em um computador): veja [Adicionar arquivos](card-chat.md#add-files). Um arquivo salvo pela IA usa uma nota.

Toque na imagem para ver uma prévia ou no nome do arquivo para baixá-lo. **Remover arquivo** mantém o texto da nota. A The Machine pode ler o arquivo quando ele ajudar com esta tarefa. Arquivos salvos dessa forma não são incluídos em e-mails enviados.

Uma conexão de IA pode ler as notas que salvou enquanto ainda tiver acesso à tarefa. Para ler notas de outras conexões, ela precisa ter acesso a Trabalho e Pessoal, com **Mensagens** ativado. Caso contrário, verá apenas quantas outras notas existem e um link para a tarefa.

Diga “passe a tarefa de planejamento para Codex” ou peça para usar Claude Code. Com **Ler e editar**, a IA usa o mesmo resumo e executor de **Passar** na tarefa. Você pode adicionar instruções. Se um trabalho fizer uma pergunta e puder continuar, você pode dar sua resposta à IA. Se não for possível iniciar um trabalho ou responder a uma pergunta, a IA direciona você à tarefa ou às Configurações.

Pergunte “o que aconteceu com esta tarefa?” para saber se um trabalho de programação está em andamento, como foi a última preparação ou se uma etapa ou um envio deu certo. A IA pode ler resultados recentes da The Machine. Ela não vê registros brutos nem entradas de ferramentas. Talvez ela direcione você à tarefa para ver detalhes que não consegue ler.

A IA recebe um link direto para a execução de programação somente se puder ler todo o material de origem da tarefa. Ela ainda pode criar um link para a própria tarefa.

## Cartões no Claude e no ChatGPT

Uma tarefa aguardando o serviço de IA mostra aqui a mesma mensagem de espera que aparece na The Machine.

Claude e ChatGPT podem mostrar suas tarefas no chat como cartões da própria The Machine, com **Fazer**, **Marcar como feita**, **Adiar** e **Não precisa** em cada cartão, além de **Abrir na The Machine**. Um botão faz o mesmo que pedir a ação à IA: valem os mesmos limites, e cada mudança aparece em **Atividade**, com **Desfazer**.

A lista resumida mostra primeiro **Para você**. Se houver espaço, ela também mostra tarefas de **Aguardando outras pessoas**. Pressione esse título para ver no resultado as tarefas restantes que estão aguardando. Os números indicam quantas tarefas existem, mesmo quando a IA pediu menos.

Pressione **Todos** para ver o resultado completo. Depois, use a opção Mostrar aqui do seu app de chat para voltar à lista resumida. Se o resultado não incluir as tarefas desejadas, peça à IA **Depois**, **Feito** ou mais tarefas.

**Fazer** inicia a tarefa, assim como o botão na The Machine. O que ela preparar fica à sua espera na The Machine; nada é enviado. Desfazer interrompe a tarefa enquanto ela ainda estiver em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) sugere mudanças rápidas. Você também pode dizer no chat o que quer alterar. A The Machine mantém os destinatários e anexos. Se a descrição da tarefa não corresponder mais ao rascunho, ela também será atualizada. Desfazer restaura os dois.

O rascunho de e-mail mantém a despedida e seu primeiro nome. Sua assinatura configurada é adicionada separadamente no envio. Se você fornecer o texto exato, a The Machine o mantém como foi escrito. Leia o novo rascunho novamente antes de aprová-lo.

Depois de **Fazer**, **Marcar como feita**, **Adiar** ou **Não precisa**, você volta à lista se abriu a tarefa por ela. Se abriu apenas uma tarefa, ela continua aberta e mostra o status atual. **Desfazer** aparece quando está disponível. O cartão verifica se houve mudanças quando você abre uma tarefa ou volta ao chat.

No ChatGPT, pressione **Enviar** em um e-mail pronto. Se você veio de uma lista, a tarefa volta para ela. **Desfazer** aparece assim que a The Machine confirma a espera de 10 segundos. Se a resposta não chegar, a tarefa verifica se ainda dá tempo de desfazer.

O rascunho só mostra **Enviado** quando o envio é confirmado. Um envio pode deixar uma tarefa aberta, e marcar uma tarefa como feita não envia o rascunho. Um novo rascunho na mesma tarefa tem seu próprio status. Se a confirmação demorar, use **Verificar de novo**. O cartão mostra um motivo privado para a falha somente na conexão que enviou o e-mail.

No Claude, **Revisar e enviar** abre o rascunho na The Machine.

## O que a IA aprende com você

Quando um chat começa, a IA recebe um resumo curto: quem você é, suas principais regras, promessas que estão vencendo e o que mudou desde a última vez. Depois de entender o que você pediu, ela pode receber um resumo apenas sobre esse assunto. Também pode consultar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal. Com **Mensagens** ativado, ela também pode consultar o que você escreveu recentemente para alguém, para que um rascunho para essa pessoa soe como você.

A IA pode buscar regras e fatos por significado ou por palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês decidirem no chat. Um fato é salvo na hora, com **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine e fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca altera seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado não aparece.

Um rascunho com algo que ainda precisa ser preenchido, um arquivo mencionado mas não anexado ou apenas seu próprio endereço volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você receberá apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Em **Os apps da The Machine**, na seção **Use a The Machine na sua IA**, aparecem **Adicionar no ChatGPT**, **Adicionar no Claude** e **Adicionar ao Le Chat**. Em **Ou adicione por endereço**, ficam o endereço do app oficial, `https://mcp.themachine.computer/mcp`, usado em todas as Machines, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine instalada no seu próprio computador, pressione primeiro **Configurar**, abaixo de **Criar seu endereço**. Uma página da sua conta será aberta: confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem reiniciar. Isso é necessário das duas formas. Em um terminal, `assistant pair` faz o mesmo.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento continua funcionando com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para usar Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), pressione Add e conecte a The Machine em Connectors. Nos planos Team e Enterprise, um proprietário precisa adicioná-la em Organization settings.

Para usar Le Chat, pressione **Adicionar ao Le Chat**. O endereço do app oficial será copiado e a página Connectors do Le Chat será aberta. Pressione New connector e depois Add custom connector. Cole o endereço em Server, dê o nome The Machine e pressione Add connector. Em seguida, Le Chat pedirá que você entre na sua conta.

A opção Adicionar no Claude também inclui as habilidades da The Machine. Elas indicam ao Claude quando usar sua Machine: primeiro, o resumo; depois, suas regras e seu jeito de escrever, antes de preparar qualquer texto.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens a primeira análise já leu e quando suas primeiras tarefas devem aparecer. Se a lista estiver vazia, isso não significa que nada precise da sua atenção ainda.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e informa onde conectá-lo em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Quando os dois estiverem conectados, ou você dispensar essa etapa no painel, ela para de mencionar o assunto.

Pergunte à IA o que está na sua agenda e com quem você vai se reunir, ou diga “leia meu resumo” para ouvir uma versão curta do resumo da manhã. Ela lê seu calendário, mas não pode adicionar nem alterar eventos.

Pergunte à IA quais fontes estão conectadas ou peça um link para adicionar uma. Ela também pode sugerir uma rotina ou mudança nas Configurações. Você revisa e confirma qualquer mudança na The Machine.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add. Um conector personalizado não inclui as habilidades: pressione **Baixar a habilidade** em **Ou adicione por endereço**. Depois, no Claude, abra Customize, Skills e envie a habilidade.

No computador, abra **Claude Code, Codex, VS Code, OpenClaw**. Para Claude Code ou Codex, copie o comando, execute-o em um terminal e entre na sua conta pelo navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Install. Para OpenClaw, se você tiver o app, consulte “No OpenClaw” abaixo.

Para usar ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o uso antes.

O app oficial se conecta a uma Machine hospedada e também a uma Machine instalada no seu computador, depois que ela recebe um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

No app oficial, a IA pede que você entre com sua conta da The Machine. Se tiver mais de uma Machine, escolha uma e aprove a conexão na página da própria Machine. Se for sua primeira vez, você escolhe o que Claude ou ChatGPT poderá fazer na mesma página em que inicia sua Machine. Essa pergunta não aparece de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove da sua conta uma Machine instalada no seu computador.

Em uma Machine instalada no seu computador, a aprovação de uma IA abre a página do painel. Por isso, o navegador precisa estar na sua rede Tailscale. Para aprovar em qualquer navegador, execute `assistant passkey` no computador em que sua Machine está rodando e adicione uma chave de acesso. Ao pressionar **Conectar**, será solicitada essa chave de acesso. `assistant passkey reset` a remove; as IAs conectadas continuam conectadas. Ainda não foi testado em Mac nem Windows.

Sua Machine mostra qual IA está solicitando acesso. Se não conseguir identificá-la, mostra de onde veio a solicitação: conecte somente se você acabou de iniciar essa ação.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha a quais ela pode acessar. Caso contrário, ela terá acesso às duas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (o padrão). Pressione **Conectar** ou **Cancelar** para recusar sem enviar nada.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima para que ela use a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato salvo por uma IA fica disponível para a próxima. Uma regra vale para todas quando você a aprova.

Para cada IA, escolha novamente o acesso, o que ela pode ver, se terá **Mensagens** e por quanto tempo. Uma IA nova não herda essas configurações de outra. O primeiro resumo dela considera os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam nesses apps. Eles não são transferidos.

A IA com que você conversa e a IA usada pela sua Machine são coisas diferentes. O trabalho em segundo plano usa o modelo em **Configurações**, **Modelo**, então continua mesmo que você remova uma IA em **Configurações**, **Apps**. Se você cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outro. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todos, e sua conta encontra sua Machine. Nosso serviço na nuvem encaminha as solicitações e nunca armazena o que elas dizem.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. O serviço na nuvem apenas encaminha as solicitações e não consegue lê-las.

De qualquer forma, quem decide é sua Machine. Só uma IA aprovada na página dela consegue entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial mostra **App oficial**.

## O que a IA pode ver

Uma conexão só vê a área a que tem acesso. Trabalho inclui as tarefas e promessas das suas contas de trabalho, pessoas, empresas, projetos e o resumo da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê as fontes de uma tarefa apenas pelo remetente, assunto e data.

Uma tarefa cuja **Área** ainda aparece como **Ainda não definida** só fica visível para uma conexão com acesso às duas áreas, até ser definida.

Os registros do Graph da equipe de colegas nunca são enviados para uma IA externa.

## Faça uma pergunta

Faça à sua IA qualquer pergunta aberta, como “que horas meu irmão chega?” ou “o que combinamos com Marta?”. Ela pode encaminhar sua pergunta à The Machine, que consulta suas mensagens, pessoas, promessas, tarefas e calendário em conjunto e responde com as fontes.

Ela usa apenas o que essa conexão pode ver. Com **Mensagens** desativado, a resposta se baseia nas suas tarefas, promessas, calendário, pessoas e notas do Obsidian, e isso fica claro. A resposta é gerada pelo modelo escolhido na The Machine e conta para o limite do seu plano ou da IA incluída: até 100 perguntas por dia por conexão e 20 por hora no total.

## O que você comprou e paga

Com **Mensagens** ativado e [Papelada](admin.md) no menu, pergunte à sua IA sobre suas compras e contas:

- “Quanto custou meu celular e onde comprei?”
- “Quando minha encomenda chega?”
- “O que ainda posso devolver?”
- “Quanto custam minhas assinaturas por ano?”
- “Encontre a nota fiscal da minha cadeira de escritório.”

Ela informa os mesmos valores e datas que aparecem em Papelada, indica quais valores sua Machine calculou e pode abrir os e-mails relacionados. Uma conexão com acesso apenas a Trabalho ou Pessoal vê somente o que aquela área paga. Ela nunca recebe códigos de retirada, números de conta bancária ou de cartão, nem o que você informou manualmente. Ela não pode cancelar, pagar nem alterar nada: isso continua sendo feito em Papelada.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, chats do Slack, WhatsApp e outros apps, suas notas de reunião e os documentos que sua Machine guarda (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Em documentos, PDFs ou arquivos do Office anexados a e-mails, ela recebe as partes que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IAs, identificados como tais.

A IA também pode ler suas notas do Obsidian com Mensagens desativado. Mensagens fica desativado até você ativá-lo, na página em que conecta a IA ou depois em **Configurações**, **Apps**. Mensagens permite que a IA leia. Para enviar um rascunho aprovado, é necessário ativar a opção separada **Enviar quando eu pedir**.

Para abrir uma conversa longa, pergunte sobre uma mensagem específica. A IA recebe essa mensagem e as respostas próximas. Ela também pode ler mensagens anteriores ou posteriores e o restante de um e-mail ou nota de reunião longa. Além disso, pode seguir uma fonte de uma tarefa ou da página de uma pessoa ou empresa. Cada leitura verifica suas configurações de acesso atuais.

Se a busca cobrir apenas parte da conversa, pergunte sobre um período menor ou uma conta específica.

Peça à IA para pesquisar em um app ou conta específicos, entre determinadas datas ou por mensagens de ou para alguém. Coloque entre aspas as palavras que precisam aparecer juntas. Correspondências exatas aparecem antes das menos precisas, e a IA também pode encontrar mensagens pelo significado.

Se mais de uma conexão usar o mesmo endereço de e-mail, a busca incluirá todas elas nos canais solicitados. Informe o ID da conta para pesquisar em apenas uma. Os remetentes dos chats são identificados pela conta quando o app fornece essa informação.

A busca informa onde procurou e até que data as mensagens da conta foram lidas, quando essa informação está disponível. Notificações do celular não são pesquisadas. O Telegram exclui bots e canais. Ele só lê chats silenciados ou arquivados se você permitir.

As notas de reunião incluem as que você adicionou a uma reunião, as que a The Machine escreveu e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você colar em **Notas** conta como nota. Uma transcrição nunca é enviada, nem as notas de uma reunião que a IA não pode ver ou de uma gravação que não pertence a nenhuma reunião do seu calendário.

A IA só lê mensagens da área a que tem acesso. Algumas nunca são enviadas: códigos de uso único e links de acesso; conversas vinculadas a um quadro ou projeto **Só você**; conversas que a The Machine identificou como sensíveis (negócios, RH, jurídico, saúde e dinheiro); conversas que você manteve privadas; e mensagens excluídas. Um documento excluído ou que deixou de ser compartilhado com você também não fica disponível.

Cada leitura aparece em **Atividade** com a quantidade de mensagens e as conversas, nunca com o texto. Sua Machine envia o texto identificado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as mudanças feitas no Graph por uma IA com **Ler e editar** aguardam sua aprovação. Pressione **Aplicar** ou **Descartar** na mudança em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não precisa de aprovação: essas ações não alteram seu Graph, e **Desfazer** as reverte.

## Eventos

**Eventos** permitem que uma IA, como o ChatGPT, comece a trabalhar sozinha quando algo acontece: uma nova tarefa, um briefing de reunião para o dia seguinte ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma explicação curta, sem nada que ela já não pudesse ler e sem informações anteriores ao evento.

Ela ainda não pode enviar nada, e as mudanças aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a IA interrompe a execução na hora.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA que se conectou, com o acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou o período de validade. As próximas solicitações usarão as novas configurações. Se mudar o acesso para **Desativado**, todos os acessos serão encerrados. A IA precisará entrar de novo quando você reativá-lo. Uma chave volta a funcionar quando o acesso é reativado.

Se uma busca estiver aguardando resultados por significado ou a IA tiver solicitado várias coisas de uma vez, sua Machine verifica as novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas de acordo com as novas configurações continuarão na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todos os acessos são encerrados, mas o histórico fica. **Remover** exclui a conexão e o histórico.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha simples por solicitação fica para sempre, mesmo depois de **Remover**: quando ocorreu, qual conexão, tipo de solicitação, resultado e acesso concedido. Ela não inclui nada que a IA leu ou escreveu.

Quando você entrar de novo na mesma IA, a nova aprovação substituirá a anterior. Se a IA já estiver conectada em outro dispositivo, ela continuará conectada com o novo acesso, a menos que o acesso anterior estivesse desativado, expirado ou fosse mais limitado. Nesse caso, a conexão será encerrada. Uma IA que você usa continua conectada até a data de término. Se não for usada por 90 dias, será preciso entrar novamente.

O carregador de chats de programação do plugin do Claude entra na conta pela própria página, que pergunta apenas por quanto tempo. Ele não pode ler nada. Depois, pressione **Mudar** nessa conexão e ative **Enviar chats de programação**: seus chats do Claude Code e Codex desse computador serão importados como notas que só você vê. Eles ajudam você a consultar o histórico, mas nunca criam nem concluem tarefas e não contam como promessas.

Se os chats do Claude Code ou Codex estiverem desativados na The Machine, ou se você apagar um chat lá, esse computador não o enviará.

Uma IA que não consiga entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e por quanto tempo ela será válida (1 ano, a menos que você escolha um período menor) e pressione **Criar chave**. Copie a chave imediatamente: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## No OpenClaw

Seu OpenClaw também pode usar a The Machine: suas tarefas, promessas, pessoas e rotinas, além das mensagens, se você permitir. É necessário usar o OpenClaw 2026.11.10 ou mais recente.

Se os dois estiverem no mesmo computador, abra a The Machine nele: no navegador ou no app para computador.

1. Abra **Configurações**, **Apps**, depois **Claude Code, Codex, VS Code, OpenClaw** e pressione **Conectar** ao lado de OpenClaw.
2. Escolha o acesso, o que a IA pode ver, por quanto tempo e se ela pode ler **Mensagens**. Depois, pressione **Criar chave**.
3. Copie o comando e execute-o em um terminal (no Windows, no WSL). O comando pedirá a chave.
4. Copie a chave, cole-a e pressione Enter. Você não verá a chave ao colá-la.

Não é preciso usar Tailscale nem um endereço, e a chave só funciona nesse computador. O OpenClaw guarda a chave no próprio arquivo de configurações, `~/.openclaw/openclaw.json`. Qualquer pessoa que consiga ler esse arquivo poderá usar a chave por lá, inclusive uma execução da The Machine que use um terminal. Quando não precisar mais da conexão, pressione **Mudar** e **Remover** ao lado de OpenClaw em **IAs conectadas**.

Se o OpenClaw estiver em outro computador ou sua Machine estiver hospedada, copie o comando exibido, execute-o nesse computador e entre na sua conta pelo navegador.

O mesmo comando adiciona oito habilidades do ClawHub para que o OpenClaw saiba quando consultar a The Machine: o que você perdeu, quem é alguém e o que precisa da sua atenção hoje. Depois disso, inicie um novo chat no OpenClaw. Para atualizá-las para versões mais recentes, execute `openclaw skills update --all --global`. Isso também atualiza suas outras habilidades do ClawHub.

Para remover as habilidades, exclua as pastas em `~/.openclaw/skills`: `the-machine`, `personal-crm`, `never-miss-a-follow-up`, `after-the-meeting`, `automatic-to-do-list`, `brief-me-on-anyone`, `make-any-skill-proactive` e `what-did-i-miss`. Para remover a conexão do OpenClaw, execute `openclaw mcp unset the-machine`.

As tarefas e rotinas da The Machine nunca usam essa conexão nem essas habilidades, porque têm ferramentas e regras próprias.

## Manter tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até que você altere as configurações. Sua Machine guarda apenas uma impressão digital de cada acesso, então uma cópia dos dados não permite entrar.
