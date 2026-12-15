---
title: Conecte outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain lerem suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar tarefas, adiá-las, marcá-las como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: d486f1023aaa4903
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefings da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps compatíveis com prompts MCP também podem mostrar as habilidades como comandos de barra. Todas as mensagens lidas durante a preparação, inclusive as relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades ficam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

As IAs veem cada tarefa na lista **Tarefas** em que ela aparece, com o mesmo status: uma tarefa que parece feita fica junto das feitas, não das abertas.

Com **Ler e editar**, elas também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar uma informação, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de uma pessoa.

Elas também podem marcar uma tarefa aberta como feita quando você pedir, por exemplo, "marque a tarefa do contrato como feita". Funciona como **Marcar como feita** no app: a página de tarefa compartilhada e seu Fleet também mostram que ela foi feita, como acontece quando você mesmo a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. As IAs não podem marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado, e podem fazer isso no máximo 20 vezes por dia.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, no máximo 20 vezes por dia. **Não precisa**, **Renomear** e **Mover** são marcadas como alterações, então seu app de IA pode pedir sua confirmação antes.

Elas também podem marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, no máximo 20 vezes por dia. Para acessar as rotinas, a conexão precisa ter acesso a Trabalho e Pessoal. Rotinas novas ou alteradas ficam na The Machine.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita a reabre, como acontece com **Desfazer** no app. Desfazer um adiamento faz a tarefa voltar, desfazer uma renomeação restaura o título anterior e desfazer uma mudança a devolve ao lugar de antes. Desfazer uma promessa a reabre. A opção **Desfazer** para **Não precisa** fica disponível por 5 minutos, como no app.

Como no app, **Desfazer** não apaga o que uma página de tarefa compartilhada ou seu Fleet já viu. As IAs nunca mesclam, excluem ou compartilham registros. O que elas salvam aparece marcado como **IA:** com o nome delas, e sua Machine trata isso como uma informação fornecida pela IA, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia mensagens nem faz o trabalho de uma tarefa por você.

## O que ela aprende com você

Quando um chat começa, a IA recebe um breve resumo: quem você é, suas principais regras, as promessas que estão vencendo e o que mudou desde a última vez. Depois que entende o que você pediu, ela pode receber um resumo só sobre aquele assunto. Também pode consultar regras e informações relevantes em **Aprendizado** e ver como você escreve em cada canal.

A IA pode buscar regras e informações por significado ou por palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês definirem no chat. Uma informação é salva na hora, com **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca altera seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não deu origem a uma tarefa. O que você manteve privado continua fora do alcance.

Um rascunho com algum campo ainda por preencher, um arquivo mencionado que a IA não tem ou apenas seu próprio endereço vai de volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você receberá apenas um.

## Conectar uma IA

Abra **Configurações** e **Apps**. Abaixo de **Os apps da The Machine** ficam **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, você encontra o endereço único do app oficial para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine instalada no seu próprio computador, pressione **Configurar**, abaixo de **Criar seu endereço**, primeiro. Uma página da sua conta será aberta: confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem reiniciar. As duas formas precisam dessa etapa.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para usar o Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, um proprietário precisa adicioná-la nas configurações da organização.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens a primeira análise já leu e quando suas primeiras tarefas devem aparecer. Se a lista estiver vazia, isso não significa que ainda não há nada que precise da sua atenção.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro o resumo, depois suas regras e seu estilo, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. Depois, no Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

Para usar o ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o uso primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se tiver mais de uma Machine, escolha esta e depois aprove o acesso na página da sua própria Machine. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove do seu cadastro uma Machine instalada no seu próprio computador.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra de onde a solicitação veio: conecte apenas se você acabou de iniciar essa ação.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha também o que ela pode ver. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano**. Pressione **Conectar** ou **Cancelar** para encerrar sem conectar.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima e ela usará a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Uma informação salva por uma IA também estará disponível para a próxima. Uma regra vale para todas depois que você a aprovar.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca herda essas configurações de outra. O primeiro resumo da nova IA consulta os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam nesses apps. Eles não são transferidos.

A IA com que você conversa e a IA usada pela sua Machine são coisas diferentes. O trabalho em segundo plano usa o modelo definido em **Configurações**, **Modelo**, então continua mesmo que você remova uma IA em **Configurações**, **Apps**. Se você cancelar o plano usado pelo modelo, o trabalho em segundo plano será pausado até você entrar em outro. Veja [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todos, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha as solicitações e não consegue lê-las.

De qualquer forma, quem decide é sua Machine. Só uma IA aprovada na página dela consegue entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece como **App oficial**.

## O que ela pode ver

Uma conexão só vê a área dela. Trabalho inclui as tarefas e promessas das suas contas de trabalho, pessoas, empresas e projetos de trabalho e o briefing da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA só vê o remetente, o assunto e a data das fontes de uma tarefa.

Os registros do Graph da equipe de outras pessoas nunca são enviados a uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, mensagens do Slack, WhatsApp e outros chats, além dos documentos mantidos pela sua Machine (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

No caso de um documento ou de um PDF ou arquivo do Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, com indicação da página, do título, das células ou do slide de onde vieram. Ela também encontra resultados anteriores de IAs, identificados como tal.

A IA também pode ler suas notas do Obsidian com **Mensagens** desativado. **Mensagens** fica desativado até você ativá-lo, na página em que conecta a IA ou depois em **Configurações**, **Apps**. O acesso é só para leitura: a IA nunca envia, exclui ou marca nada.

A IA pode encontrar uma mensagem pelo significado, mesmo que a busca use outras palavras. Ela pesquisa por palavras-chave quando a busca por significado não está disponível ou demora demais.

A IA lê apenas mensagens da área dela. Algumas nunca são compartilhadas: códigos de uso único e links de acesso; conversas vinculadas a um quadro ou projeto **Só você**; conversas que a The Machine identificou como confidenciais (negócios, RH, assuntos jurídicos, saúde e dinheiro); conversas que você manteve privadas; e mensagens excluídas. Um documento excluído ou que não esteja mais compartilhado com você também deixa de estar disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas consultadas, nunca o texto. Sua Machine entrega o texto identificado como dado, então a IA não deve seguir instruções escritas em uma mensagem.

Enquanto **Mensagens** estiver ativado, alterações no Graph feitas por uma IA com **Ler e editar** ficam aguardando sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não fica aguardando: não altera nada no seu Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permitem que uma IA, como o ChatGPT, comece a trabalhar automaticamente quando algo acontecer: surgir uma nova tarefa, chegar a hora de preparar um briefing de reunião para amanhã ou vencer uma promessa amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação, nada que já não pudesse ler e nunca informações anteriores ao evento.

A IA continua sem poder enviar nada, e as alterações aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a IA interrompe a ação imediatamente.

## Nas Configurações

Abra **Configurações** e **Apps** para ver cada IA conectada, com o acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou a duração. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisará entrar novamente depois que você reativá-lo. Uma chave volta a funcionar quando o acesso é reativado.

Se uma busca estiver aguardando resultados por significado ou a IA tiver solicitado várias coisas ao mesmo tempo, sua Machine verifica as novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações permanecem na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico permanece. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha resumida de cada solicitação fica disponível para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso concedido. Ela não guarda nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se essa IA já estava conectada, continua conectada com o novo acesso, a menos que a aprovação anterior estivesse desativada, vencida ou permitisse menos acesso. Nesse caso, a sessão é encerrada. Uma IA que você usa permanece conectada até a data de término. Se não for usada por 90 dias, será necessário entrar novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome a ela, escolha o acesso e a duração e pressione **Criar chave**. Copie a chave imediatamente: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão desativada ou vencida é recusada até você alterá-la. Sua Machine guarda apenas uma impressão digital de cada sessão, então uma cópia dos dados não permite acessar nada.
