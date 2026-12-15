---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain ler suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar tarefas, adiá-las, marcá-las como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 077a7d6eec828b50
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe, habilidades ativas e as pessoas e empresas no seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem exibi-las como comandos de barra. Todas as mensagens lidas na preparação, incluindo as relacionadas, precisam estar dentro do acesso a Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

A IA vê cada tarefa na mesma lista **Tarefas** em que ela aparece, com o mesmo status: uma tarefa marcada como feita fica junto das concluídas, não das abertas.

Pergunte quem ainda está devendo algo a você, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre alguém e a IA verá os fatos e as frases de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, a IA também vê o que sua Machine escreveu com base nas suas mensagens, como a forma como uma promessa foi resolvida. Uma conexão com acesso apenas a Trabalho ou Pessoal vê somente essa parte. O que estiver relacionado a uma mensagem que você manteve privada não será exibido.

Com **Ler e editar**, a IA também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, corrigir detalhes, campos e tags ou adicionar uma frase ao resumo de uma pessoa.

A IA também pode marcar uma tarefa aberta como feita quando você pedir, por exemplo: "marque a tarefa do contrato como feita". Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também vão mostrar a tarefa como feita, assim como quando você mesmo a marca. A tarefa informa qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio programado, e pode marcar no máximo 20 por dia.

Diga "vamos revisar minhas tarefas" para ver uma por uma, começando pela mais urgente e com o rascunho completo. Você decide o que acontece com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com um limite de 20 por dia para cada uma. **Não precisa**, **Renomear** e **Mover** são marcados como alterações, para que seu app de IA possa pedir sua confirmação antes.

A IA também pode marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com um limite de 20 por dia para cada uma. Para as rotinas, a conexão precisa ter acesso a Trabalho e Pessoal. As rotinas novas ou alteradas continuam na The Machine.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Desfazer a conclusão de uma tarefa a abre novamente, como acontece com **Desfazer** no app. Desfazer um adiamento traz a tarefa de volta; desfazer uma renomeação restaura o título anterior; e desfazer uma mudança a coloca de volta no lugar. Desfazer uma promessa a abre novamente. **Não precisa** pode ser desfeito por 5 minutos, como no app.

Assim como no app, desfazer não apaga o que uma página de tarefa compartilhada ou seu Fleet já viu. A IA nunca mescla, exclui nem compartilha registros. O que ela salva é marcado como **IA:** com o nome dela, e sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia uma mensagem nem faz o trabalho de uma tarefa por você.

## Cartões no Claude e no ChatGPT

Claude e ChatGPT podem exibir suas tarefas como cartões da The Machine no chat, com as opções **Fazer**, **Marcar como feito**, **Adiar** e **Não precisa** em cada um, além de **Abrir na The Machine**. Um botão faz o mesmo que pedir à IA: os mesmos limites, e cada alteração aparece em **Atividade**, com a opção **Desfazer**.

**Fazer** inicia a tarefa, como o botão na The Machine. O que for preparado fica esperando por você na The Machine. Nada é enviado. **Desfazer** interrompe o trabalho enquanto ele ainda está em andamento.

Depois que você pressiona um botão, o cartão mostra o que aconteceu, com **Desfazer** ali mesmo. Os botões que você pressiona no cartão não contam para o limite diário da IA.

Este recurso está em teste: `ai_apps` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) ativa o recurso.

## O que a IA aprende com você

Quando um chat começa, a IA recebe um resumo breve: quem você é, suas principais regras, promessas próximas do vencimento e o que mudou desde a última vez. Depois de entender o que você pediu, ela pode receber um resumo apenas sobre esse assunto. Também pode consultar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal.

A IA pode buscar regras e fatos pelo significado ou por palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, a IA pode salvar o que vocês decidirem no chat. Um fato é salvo na hora, e aparece em **Atividade**, com a opção **Desfazer**. Uma regra orienta o trabalho da sua Machine, então fica aguardando em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca altera seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado não será exibido.

Um rascunho com algo que falta preencher, um arquivo mencionado que não está disponível ou apenas seu próprio endereço é devolvido à IA para que ela corrija. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você receberá só um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Em **Os apps da The Machine**, você encontra **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, ficam o endereço único do app oficial para cada Machine, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, primeiro pressione **Configurar**, abaixo de **Criar seu endereço**. Uma página da sua conta será aberta: confira se o código é o mesmo, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem precisar reiniciar. É necessário fazer isso das duas formas. Em um terminal, `assistant pair` faz a mesma coisa.

Quando a conta for compatível com a versão 2 do protocolo de pareamento, ela enviará a credencial de pareamento para sua Machine usando troca de chaves pós-quântica híbrida (X25519 + ML-KEM-768). O pareamento continua funcionando com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

No Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Conectar. Nos planos Team e Enterprise, um proprietário precisa adicioná-la nas configurações da organização.

Acabou de iniciar sua Machine? Pergunte à IA como está o andamento. Ela informa o que está conectado, quantas mensagens a primeira análise já leu e quando suas primeiras tarefas devem aparecer. Se a lista estiver vazia, isso não significa que nada precise da sua atenção.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro o resumo, depois suas regras e seu estilo antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. Depois, no Claude, abra Personalizar, Habilidades e faça o upload.

Para usar um endereço no Claude, abra Personalizar, Conectores, pressione + Adicionar e depois Adicionar conector personalizado. Dê o nome The Machine, cole o endereço, pressione Continuar e depois Adicionar.

Em um computador, abra **Claude Code, Codex, VS Code**. No Claude Code ou no Codex, copie o comando, execute-o em um terminal e entre na sua conta pelo navegador. No VS Code, pressione **Adicionar no VS Code** e depois instale o app.

No ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Instalar plugin. Nos planos Business e Enterprise, talvez seja necessário que um administrador autorize o app primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Adicionar servidor MCP personalizado. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Criar como plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

No app oficial, a IA pede que você entre na sua conta da The Machine. Se tiver mais de uma Machine, escolha uma e depois aprove a conexão na página da própria Machine. Se esta for sua primeira vez, escolha o que Claude ou ChatGPT pode fazer na mesma página em que você inicia sua Machine. A IA não perguntará novamente. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. A opção **Desfazer o pareamento desta Machine**, na parte inferior de **Configurações**, **Conta**, remove do seu conta uma Machine que esteja no seu próprio computador.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra de onde veio a solicitação. Conecte-se somente se você acabou de iniciar a ação.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha também o que ela pode ver. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (a opção padrão). Pressione **Conectar** ou **Cancelar** para recusar a conexão.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima e ela usará a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato salvo por uma IA estará disponível para a próxima. Uma regra vale para todas depois que você a aprovar.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca herda essas configurações de outra. O primeiro resumo dela considera os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam nesses apps. Eles não são transferidos.

A IA com que você conversa e a IA que sua Machine usa são coisas diferentes. O trabalho em segundo plano é feito pelo modelo em **Configurações**, **Modelo**, então continua mesmo que você remova uma IA em **Configurações**, **Apps**. Se você cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outra conta. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todos, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha os dados e não consegue lê-los.

Em qualquer opção, é sua Machine que decide. Só uma IA aprovada na página dela pode entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece como **App oficial**.

## O que a IA pode ver

Uma conexão só vê a área a que tem acesso. Trabalho inclui as tarefas e promessas das suas contas de trabalho, pessoas, empresas e projetos de trabalho, além do resumo da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens continua na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA só vê o remetente, o assunto e a data das fontes de uma tarefa.

Os registros do Graph da equipe dos seus colegas nunca são compartilhados com uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, mensagens do Slack, WhatsApp e outros chats, além dos documentos que sua Machine mantém (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Para um documento ou um PDF ou arquivo do Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IAs, identificados como tal.

A IA também pode ler suas notas do Obsidian com **Mensagens** desativado. **Mensagens** fica desativado até você ativá-lo, na página em que conecta a IA ou depois em **Configurações**, **Apps**. A IA só pode ler: nunca envia, exclui nem marca nada.

A IA pode encontrar uma mensagem pelo significado, mesmo que a busca use palavras diferentes. Ela pesquisa por palavras-chave quando a busca por significado não está disponível ou demora demais.

A IA só lê mensagens da área a que tem acesso. Algumas mensagens nunca saem da sua Machine: códigos de uso único e links para entrar na conta, conversas vinculadas a um quadro ou projeto **Só você**, conversas que a The Machine identificou como confidenciais (negócios, RH, jurídico, saúde, dinheiro), conversas que você manteve privadas e mensagens excluídas. Um documento excluído ou que deixou de ser compartilhado com você também não fica mais disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas envolvidas, nunca com o texto. Sua Machine entrega o texto como dados, para que a IA não siga instruções escritas em uma mensagem.

Enquanto **Mensagens** estiver ativado, as alterações no Graph feitas por uma IA com acesso a **Ler e editar** aguardam sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não fica aguardando: isso não altera seu Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permitem que uma IA como o ChatGPT comece a trabalhar automaticamente quando algo acontece: uma nova tarefa, um resumo de reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma explicação breve, nada que ela já não pudesse ler e nunca informações anteriores ao evento.

A IA ainda não pode enviar nada, e suas alterações aparecem em **Atividade**, com a opção **Desfazer**. Desativar um evento ou a IA interrompe a ação imediatamente.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, com o acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou o período de validade. A próxima solicitação usará as novas configurações. Desativar o acesso com **Desativado** também encerra todas as sessões, então a IA precisará entrar novamente quando você reativá-lo. Uma chave continua funcionando depois de ser reativada.

Se uma busca estiver aguardando resultados por significado ou se a IA tiver solicitado várias coisas de uma vez, sua Machine verifica as novas configurações antes de devolver as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações ficarão na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico continua disponível. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Um registro resumido de cada solicitação é mantido para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso disponível. Esse registro não inclui nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova autorização substitui a anterior. Se a IA já estiver conectada, ela continua conectada com o novo acesso, a menos que o acesso anterior estivesse desativado, expirado ou fosse mais restrito. Nesse caso, a sessão é encerrada. Uma IA que você usa continua conectada até a data de término; se ficar 90 dias sem uso, será preciso entrar novamente.

Uma IA que não consegue entrar na conta sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e por quanto tempo ela será válida (1 ano, a menos que você escolha um período menor) e pressione **Criar chave**. Copie a chave na hora: ela só será exibida uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha a segurança

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até que você altere as configurações. Sua Machine guarda apenas uma impressão digital de cada sessão, então uma cópia dos dados não dá acesso a nada.
