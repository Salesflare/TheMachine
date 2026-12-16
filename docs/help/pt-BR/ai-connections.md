---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain ler suas tarefas e seu Graph. Com Ler e editar, também podem adicionar, adiar ou marcar tarefas como feitas e fazer mudanças que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 2ad296f9dfe735eb
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens lidas durante a preparação, inclusive as relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

A IA vê cada tarefa onde ela aparece na sua lista de **Tarefas**, com o mesmo status: as que parecem feitas ficam junto das concluídas, não das abertas.

Pergunte quem ainda está devendo algo a você, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre alguém e a IA verá os fatos, os resumos que você escreveu e as promessas na página dessa pessoa.

Com **Mensagens** ativado, a IA também vê o que sua Machine escreveu a partir das suas mensagens, como a forma de resolver uma promessa. Uma conexão com acesso apenas a Trabalho ou Pessoal vê somente essa parte. O que estiver baseado em uma mensagem que você manteve privada fica de fora.

Com **Ler e editar**, a IA também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou incluir uma linha no resumo de alguém.

Quando você pedir, a IA também pode marcar uma tarefa aberta como feita, por exemplo, “marque a tarefa do contrato como feita”. Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrá-la como feita, assim como quando você mesmo a marca. A tarefa mostra qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado. O limite é de 20 por dia.

Diga “vamos revisar minhas tarefas” para ver uma por uma, começando pela mais urgente e com o rascunho completo. Você decide o que fazer com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: “adie a tarefa da fatura até segunda-feira”. Cada ação funciona como o botão correspondente no app, com limite de 20 por dia para cada uma. **Não precisa**, **Renomear** e **Mover** são marcadas como mudanças, então seu app de IA pode pedir sua confirmação primeiro.

A IA também pode marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com limite de 20 por dia para cada uma. Rotinas precisam de uma conexão com acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada mudança aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita reabre a tarefa, assim como **Desfazer** no app. Desfazer um adiamento faz a tarefa voltar, desfazer uma renomeação restaura o título anterior e desfazer uma mudança de lugar devolve a tarefa ao local anterior. Desfazer uma promessa a reabre. **Não precisa** tem a opção Desfazer por 5 minutos, como no app.

Assim como no app, Desfazer não desfaz o que uma página de tarefa compartilhada ou seu Fleet já viu. A IA nunca mescla, exclui nem compartilha registros. O que ela salva é marcado com **IA:** e o nome dela, e sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia mensagens nem faz o trabalho de uma tarefa por você.

## Cards no Claude e no ChatGPT

Claude e ChatGPT podem mostrar suas tarefas no chat em cards próprios da The Machine, com **Fazer**, **Marcar como feito**, **Adiar** e **Não precisa** em cada card, além de **Abrir na The Machine**. Um botão faz o mesmo que pedir à IA: valem os mesmos limites, e cada mudança aparece em **Atividade**, com **Desfazer**.

**Fazer** inicia a tarefa, como o botão na The Machine. O que for preparado fica aguardando você na The Machine. Nada é enviado. **Desfazer** interrompe a tarefa enquanto ela ainda está em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) oferece opções rápidas. Você também pode dizer no chat o que quer mudar. A The Machine reescreve apenas o texto do rascunho e mostra a nova versão. Os destinatários e os anexos não mudam, e você ainda precisa pressionar Enviar. **Desfazer** restaura o rascunho anterior.

Depois que você pressiona um botão, o card mostra o que aconteceu, com **Desfazer** logo ali. O que você pressiona no card não conta para o limite diário da IA.

No ChatGPT, um rascunho de e-mail pronto aparece no card com **Enviar**. O e-mail só é enviado quando você pressiona o botão, e você tem alguns segundos para **Desfazer**. A própria IA não pode enviar. No Claude, **Revisar e enviar** abre o rascunho na The Machine.

Esse recurso está em fase de testes: `ai_apps` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) ativa o recurso.

## O que ela aprende com você

Quando uma conversa começa, a IA recebe um resumo curto: quem você é, suas principais regras, promessas que estão para vencer e o que mudou desde a última vez. Depois que entende o que você pediu, ela pode receber um resumo só sobre esse assunto. Também pode buscar regras e fatos relevantes em **Aprendizado** e consultar seu jeito de escrever em cada canal. Com **Mensagens** ativado, ela também pode consultar o que você escreveu recentemente para alguém, para que um rascunho para essa pessoa soe como você.

A IA pode buscar regras e fatos pelo significado ou por palavras exatas, inclusive termos curtos e anos.

Com **Ler e editar**, a IA pode salvar o que vocês decidirem no chat. Um fato é salvo na hora, com **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica aguardando em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e qual foi o resultado. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado fica de fora.

Um rascunho com algo ainda por preencher, um arquivo mencionado que não está anexado ou apenas seu próprio endereço como destinatário volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine**, aparecem **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, ficam o endereço único do app oficial para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta: confira se o código exibido é o mesmo, confirme e escolha um nome. Sua Machine faz o pareamento sozinha, sem precisar reiniciar. As duas formas exigem essa etapa. Em um terminal, `assistant pair` faz o mesmo.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

No Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, um proprietário adiciona o app nas configurações da organização.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens já leu na primeira análise e quando suas primeiras tarefas devem aparecer. Se a lista estiver vazia, isso não quer dizer que nada precise da sua atenção.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e informa onde você pode fazer a conexão em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Quando os dois estiverem conectados ou você dispensar essa etapa no painel, ela para de mencionar o assunto.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro, o resumo; depois, suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. Depois, no Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

Em um computador, abra **Claude Code, Codex, VS Code**. No Claude Code ou no Codex, copie o comando, execute-o em um terminal e entre na sua conta pelo navegador. No VS Code, pressione **Adicionar no VS Code** e depois Install.

No ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o app primeiro.

O app oficial acessa uma Machine hospedada e também uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine fora da Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre na sua conta da The Machine. Se você tiver mais de uma Machine, escolha uma e aprove o acesso na página da própria Machine. É sua primeira vez? Você escolhe o que Claude ou ChatGPT pode fazer na mesma página em que inicia sua Machine. Essa escolha não é solicitada de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, na parte inferior de **Configurações**, **Conta**, remove do seu cadastro uma Machine que está no seu próprio computador.

Em uma Machine no seu próprio computador, aprovar uma IA abre a página do seu painel, então o navegador precisa estar conectado à sua rede Tailscale. Para aprovar usando qualquer navegador, execute `assistant passkey` no computador em que sua Machine está rodando e adicione uma chave de acesso. **Conectar** passará a pedir essa chave. `assistant passkey reset` a remove. As IAs conectadas continuam conectadas. Ainda não foi testado em um Mac nem no Windows.

Sua Machine mostra qual IA está pedindo acesso. Se não conseguir identificá-la, mostra de onde veio a solicitação. Conecte apenas se você acabou de iniciar a conexão.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Caso contrário, ela verá as duas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (o padrão). Pressione **Conectar** ou **Cancelar** para recusar sem fazer nada.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima e ela funcionará com a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato salvo por uma IA estará disponível para a próxima. Uma regra vale para todas depois que você a aprovar.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma nova IA nunca herda essas configurações de outra. O primeiro resumo da nova IA considera os últimos 7 dias.

Suas conversas no Claude ou no ChatGPT continuam nesse app. Elas não são transferidas.

A IA com quem você conversa e a IA usada pela sua Machine são coisas diferentes. O trabalho em segundo plano usa o modelo em **Configurações**, **Modelo**, então continua mesmo que você remova uma IA em **Configurações**, **Apps**. Se você cancelar o plano usado pelo modelo, o trabalho em segundo plano será pausado até você entrar em outro. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todo mundo, e sua conta encontra sua Machine. Nosso serviço em nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo fica criptografado até chegar à sua Machine. A nuvem apenas encaminha os dados e não pode lê-los.

De qualquer forma, quem decide é sua Machine. Só uma IA aprovada na página dela tem acesso, com as permissões que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece como **App oficial**.

## O que a IA vê

Uma conexão vê apenas a área permitida. Trabalho inclui tarefas e promessas das suas contas de trabalho, pessoas, empresas, projetos e o resumo da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O conteúdo das mensagens continua na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê apenas o remetente, o assunto e a data das fontes de uma tarefa.

Registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas no Slack, WhatsApp e outros chats, notas de reunião e documentos que sua Machine mantém (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Em um documento, PDF ou arquivo do Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IA, identificados como tal.

A IA também pode ler suas notas do Obsidian com Mensagens desativado. Mensagens fica desativado até você ativá-lo, na página de conexão ou depois em **Configurações**, **Apps**. A IA só lê: nunca envia, exclui nem marca nada.

A IA pode encontrar uma mensagem pelo significado, mesmo que a busca use outras palavras. Ela pesquisa por palavras-chave quando a busca por significado não está disponível ou demora demais.

As notas de reunião incluem as que você adicionou a uma reunião, as que a The Machine escreveu e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você colar em **Notas** também conta como nota. Uma transcrição nunca é enviada, assim como as notas de uma reunião que a IA não pode ver.

A IA só lê mensagens da área dela. Algumas nunca são enviadas: códigos de uso único e links de acesso, conversas vinculadas a um quadro ou projeto **Só você**, conversas que a The Machine identificou como sensíveis (negócios, RH, questões legais, saúde, dinheiro), conversas que você manteve privadas e mensagens excluídas. Um documento excluído ou que não é mais compartilhado com você também deixa de estar disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas envolvidas, nunca o conteúdo. Sua Machine entrega o texto marcado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as mudanças no Graph feitas por uma IA com acesso a **Ler e editar** aguardam sua aprovação. Pressione **Aplicar** ou **Descartar** na mudança em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não precisa de aprovação: isso não muda nada no Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permitem que uma IA, como o ChatGPT, comece a trabalhar sozinha quando algo acontece: uma nova tarefa, um resumo de reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação do motivo, nada que já não pudesse ler e nunca informações anteriores ao evento.

A IA ainda não pode enviar nada, e as mudanças aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a IA interrompe a ação na hora.

## Nas configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, uma vez só, com as permissões, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar as permissões, a área ou a duração. A próxima solicitação usará as novas configurações. A opção **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente depois que você reativá-la. Uma chave volta a funcionar quando é reativada.

Se uma busca estiver aguardando resultados por significado ou a IA tiver solicitado várias coisas ao mesmo tempo, sua Machine verifica as novas configurações antes de devolver as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações continuam na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa o acesso: todas as sessões são encerradas, mas o histórico continua. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Um registro resumido de cada solicitação é mantido para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e as permissões disponíveis. Ele não inclui nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se essa IA já estava conectada, ela continua conectada com as novas permissões, a menos que a conexão anterior estivesse desativada, vencida ou tivesse menos permissões. Nesse caso, a sessão é encerrada. Uma IA que você usa continua conectada até a data de término. Se ficar 90 dias sem uso, será necessário entrar novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha as permissões e a duração (1 ano, a menos que escolha um prazo menor) e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha sua conta segura

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão vencida ou desativada é recusada até você alterar as configurações. Sua Machine mantém apenas uma impressão digital de cada acesso, então uma cópia dos dados dela não permite entrar.
