---
title: Conecte outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain lerem suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar, adiar ou marcar tarefas como feitas e fazer mudanças que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 1c232e5ba3faf1c8
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefings da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem exibi-las como comandos de barra. Todas as mensagens lidas durante a preparação, inclusive as relacionadas, precisam estar dentro do acesso Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

A IA vê cada tarefa no lugar em que aparece na sua lista **Tarefas**, com o mesmo status: uma tarefa que parece feita aparece entre as concluídas, não entre as abertas.

Pergunte quem ainda está devendo algo, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre alguém e a IA verá os fatos e as linhas de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, a IA também vê o que sua Machine escreveu com base nas suas mensagens, como a forma de resolver uma promessa. Uma conexão limitada a Trabalho ou Pessoal vê apenas essa parte. O que se baseia em uma mensagem que você manteve privada fica de fora.

Com **Ler e editar**, a IA também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou acrescentar uma linha ao resumo de alguém.

Quando você pedir, a IA também pode marcar uma tarefa aberta como feita, por exemplo: "marque a tarefa do contrato como feita". Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrar a tarefa como feita, assim como quando você mesmo a marca. A tarefa informa qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado. Há um limite de 20 por dia.

Diga "vamos revisar minhas tarefas" para analisar uma por uma, começando pela mais urgente e mostrando o rascunho completo. Você decide o que acontece com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com limite de 20 de cada por dia. **Não precisa**, **Renomear** e **Mover** são marcadas como mudanças, então seu app de IA pode pedir confirmação antes.

A IA também pode marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com limite de 20 de cada por dia. As rotinas exigem uma conexão com acesso a Trabalho e Pessoal. Rotinas novas ou alteradas permanecem na The Machine.

Cada mudança aparece em **Atividade**, com **Desfazer**. Desfazer uma tarefa marcada como feita a reabre, como acontece com **Desfazer** no app. Desfazer um adiamento traz a tarefa de volta, desfazer uma renomeação restaura o título anterior e desfazer uma mudança de área a move de volta. Desfazer uma promessa a reabre. No caso de **Não precisa**, você tem 5 minutos para desfazer, como no app.

Assim como no app, **Desfazer** não reverte o que uma página de tarefa compartilhada ou seu Fleet já viu. A IA nunca mescla, exclui ou compartilha registros. O que ela salva aparece como **IA:**, seguido do nome dela, e sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar **Enviar**. Uma IA conectada nunca envia mensagens nem faz o trabalho de uma tarefa por você.

## Cards no Claude e no ChatGPT

Claude e ChatGPT podem mostrar suas tarefas como cards da The Machine no chat, com **Fazer**, **Marcar como feito**, **Adiar** e **Não precisa** em cada um, além de **Abrir na The Machine**. Um botão faz o mesmo que pedir à IA: valem os mesmos limites, e cada mudança aparece em **Atividade**, com **Desfazer**.

**Fazer** inicia a tarefa como o botão na The Machine. O que a IA preparar fica aguardando na The Machine. Nada é enviado. **Desfazer** interrompe a tarefa enquanto ela ainda estiver em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) oferece alterações rápidas. Você também pode dizer no chat o que quer mudar. A The Machine reescreve apenas o texto do rascunho e mostra a nova versão. Os destinatários e anexos continuam iguais, e você ainda precisa pressionar **Enviar**. **Desfazer** restaura o rascunho anterior.

Depois que você pressionar um botão, o card mostra o que aconteceu e exibe **Desfazer** ali mesmo. Os botões que você pressiona no card não contam para o limite diário da IA.

No ChatGPT, um rascunho de e-mail pronto aparece no card com **Enviar**. O e-mail só é enviado quando você pressiona o botão, e você tem alguns segundos para **Desfazer**. A própria IA não pode enviar. No Claude, **Revisar e enviar** abre o rascunho na The Machine.

Esse recurso está em teste: `ai_apps` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) ativa o recurso.

## O que a IA aprende com você

Quando uma conversa começa, a IA recebe um briefing curto: quem você é, suas principais regras, promessas que estão vencendo e o que mudou desde a última vez. Depois de entender o que você pediu, ela pode receber um briefing sobre aquele assunto. Também pode consultar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal. Com **Mensagens** ativado, ela também pode consultar o que você escreveu para alguém recentemente, para que um rascunho para essa pessoa soe como você.

A IA pode encontrar regras e fatos pelo significado ou pelas palavras exatas, inclusive termos curtos e anos.

Com **Ler e editar**, a IA pode salvar o que vocês decidirem no chat. Um fato é salvo na hora e pode ser revertido com **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado fica de fora.

Um rascunho com algo ainda por preencher, um arquivo mencionado que não está disponível ou apenas seu próprio endereço como destinatário volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você receberá apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine**, aparecem **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, você encontra o endereço único do app oficial para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione primeiro **Configurar**, abaixo de **Criar seu endereço**. Uma página da sua conta será aberta: confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem reiniciar. As duas formas exigem essa etapa. No terminal, `assistant pair` faz o mesmo.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento à sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento continua funcionando com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para usar o Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione **Conectar**. Nos planos Team e Enterprise, um proprietário precisa adicioná-la nas configurações da organização.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens já foram lidas na primeira consulta e quando suas primeiras tarefas devem aparecer. Se a lista estiver vazia, isso não significa que nada precise da sua atenção.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e informa onde você pode conectar esses serviços em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Depois que os dois estiverem conectados ou você dispensar essa etapa no painel, ela para de mencionar o assunto.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro o briefing, depois suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. No Claude, abra Personalizar, Habilidades e envie o arquivo.

Para usar um endereço no Claude, abra Personalizar, Conectores, pressione + Adicionar e depois Adicionar conector personalizado. Dê o nome The Machine, cole o endereço, pressione Continuar e depois Adicionar.

No computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o no terminal e entre na sua conta pelo navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Instalar.

Para usar o ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione **Instalar plugin**. Nos planos Business e Enterprise, talvez um administrador precise permitir o acesso primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Adicionar servidor MCP personalizado. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Criar como plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede para você entrar na sua conta da The Machine. Se tiver mais de uma Machine, escolha esta e aprove o acesso na página da sua Machine. É sua primeira vez? Na mesma página em que você inicia sua Machine, escolha o que Claude ou ChatGPT pode fazer. A IA não pedirá isso de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove do seu account uma Machine que esteja no seu próprio computador.

Em uma Machine no seu próprio computador, ao aprovar uma IA, a página do painel é aberta. Por isso, o navegador precisa estar na sua rede Tailscale. Para aprovar em qualquer navegador, execute `assistant passkey` no computador em que sua Machine está rodando e adicione uma chave de acesso. **Conectar** pedirá essa chave. `assistant passkey reset` a remove, mas as IAs conectadas continuam conectadas. Ainda não foi testado em Mac nem em Windows.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra de onde veio a solicitação. Conecte-se apenas se você acabou de iniciar essa ação.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Caso contrário, ela poderá ver as duas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (padrão). Pressione **Conectar** ou **Cancelar** para recusar sem conceder acesso.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima e ela usará a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato salvo com uma IA também estará disponível para a próxima. Uma regra vale para todas quando você a aprovar.

Para cada IA, escolha novamente o acesso, o que ela pode ver, se terá acesso a **Mensagens** e por quanto tempo. Uma IA nova nunca herda essas configurações de outra. O primeiro briefing consulta os últimos 7 dias.

Suas conversas no Claude ou no ChatGPT continuam nesse app. Elas não são transferidas.

A IA com quem você conversa e a IA usada pela sua Machine são coisas diferentes. O trabalho em segundo plano usa o modelo em **Configurações**, **Modelo**, então continua mesmo se você remover uma IA em **Configurações**, **Apps**. Se você cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até entrar em outro plano. Veja [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todo mundo, e sua conta encontra sua Machine. Nosso serviço na nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha as solicitações e não consegue lê-las.

De qualquer forma, quem decide é sua Machine. Só uma IA aprovada na página dela pode entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece com o rótulo **App oficial**.

## O que a IA pode ver

Uma conexão só vê sua área. Trabalho inclui as tarefas e promessas das suas contas de trabalho, pessoas, empresas, projetos e o briefing da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê apenas o remetente, o assunto e a data das fontes de uma tarefa.

Os registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas no Slack, WhatsApp e outros chats, suas notas de reunião e os documentos que sua Machine mantém (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Em um documento ou em um PDF ou arquivo do Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IAs, identificados como tal.

A IA também pode ler suas notas do Obsidian com **Mensagens** desativado. **Mensagens** fica desativado até você ativar a opção na página em que conecta a IA ou depois em **Configurações**, **Apps**. A IA só lê: nunca envia, exclui ou marca nada.

A IA pode encontrar uma mensagem pelo significado, mesmo que a busca use outras palavras. Ela pesquisa por palavras-chave quando a busca por significado não está disponível ou demora demais.

As notas de reunião incluem as que você adicionou a uma reunião, as que a The Machine escreveu e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. Uma transcrição nunca é enviada, assim como as notas de uma reunião que a IA não pode ver.

A IA só lê mensagens da área dela. Algumas nunca são enviadas: códigos de uso único e links de acesso, conversas vinculadas a um quadro ou projeto **Só você**, conversas que a The Machine identificou como sensíveis (negociações, RH, questões jurídicas, saúde e dinheiro), conversas que você manteve privadas e mensagens excluídas. Um documento excluído ou que não esteja mais compartilhado com você também deixa de estar disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas consultadas, nunca o texto. Sua Machine entrega o texto identificado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto **Mensagens** estiver ativado, as mudanças no Graph feitas por uma IA com **Ler e editar** aguardam sua aprovação. Pressione **Aplicar** ou **Descartar** na mudança em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não fica aguardando: essas ações não alteram seu Graph e **Desfazer** reverte a mudança.

## Eventos

**Eventos** permite que uma IA como o ChatGPT comece a trabalhar sozinha quando algo acontece: uma nova tarefa, um briefing de reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e um breve motivo, nada que já não pudesse ler, e nunca recebe informações anteriores ao evento.

A IA ainda não pode enviar nada, e as mudanças aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a IA interrompe a ação na hora.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, uma vez, com o nível de acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou a duração. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisa entrar de novo depois que você o reativar. Uma chave volta a funcionar quando o acesso é reativado.

Se uma busca estiver aguardando resultados por significado ou se a IA tiver solicitado várias coisas de uma vez, sua Machine verifica as novas configurações antes de devolver as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações ficam na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico permanece. **Remover** exclui a IA e o histórico dela.

**Atividade** guarda os detalhes de cada solicitação por 90 dias. Um registro resumido de cada solicitação é mantido para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso concedido. O registro não contém nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se ela já estava conectada, continua conectada com o novo acesso, a menos que o acesso anterior estivesse desativado, expirado ou fosse mais limitado. Nesses casos, a sessão é encerrada. Uma IA que você usa continua conectada até a data de término. Se ficar 90 dias sem uso, será necessário entrar novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e a duração (1 ano, a menos que você escolha um período menor) e pressione **Criar chave**. Copie a chave imediatamente: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterá-la. Sua Machine guarda apenas uma impressão digital de cada sessão, então uma cópia dos dados não permite acessar nada.
