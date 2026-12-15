---
title: Conectar outras IAs
area: connections
summary: Permita que Claude, ChatGPT, Cursor, Codex ou GBrain leiam suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar, adiar ou marcar tarefas como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 630f9099602c1512
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefings da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem mostrá-las como comandos de barra. Toda mensagem lida durante a preparação, inclusive mensagens relacionadas, precisa estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

A IA vê cada tarefa onde sua lista de **Tarefas** a exibe, com o mesmo status: uma que parece feita aparece junto das concluídas, não das abertas.

Pergunte quem ainda está devendo algo, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre alguém e a IA verá os fatos e as linhas de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, a IA também vê o que sua Machine escreveu com base nas suas mensagens, como a forma de resolver uma promessa. Uma conexão restrita a Trabalho ou Pessoal vê apenas essa parte, e nada que tenha como base uma mensagem que você manteve privada fica disponível.

Com **Ler e editar**, a IA também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de uma pessoa.

Quando você pedir, a IA também pode marcar uma tarefa aberta como feita, por exemplo: "marque a do contrato como feita". Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrar a tarefa como feita, como acontece quando você mesmo a marca. A tarefa informa qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado, e pode fazer isso no máximo 20 vezes por dia.

Diga "vamos revisar minhas tarefas" para analisá-las uma por uma, começando pela mais urgente e mostrando o rascunho completo. Você decide o que fazer com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app e pode ser usada no máximo 20 vezes por dia. **Não precisa**, **Renomear** e **Mover** são marcadas como alterações, para que seu app de IA possa pedir confirmação antes.

A IA também pode marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine e pode ser usada no máximo 20 vezes por dia. As rotinas precisam de uma conexão que tenha acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita a reabre, como acontece com **Desfazer** no app. Desfazer um adiamento faz a tarefa reaparecer, desfazer uma renomeação restaura o título anterior e desfazer uma mudança de área move a tarefa de volta. Desfazer uma promessa a reabre. É possível desfazer **Não precisa** por 5 minutos, como no app.

Como no app, **Desfazer** não reverte o que uma página de tarefa compartilhada ou seu Fleet já viu. As IAs nunca mesclam, excluem nem compartilham registros. O que elas salvam é marcado com **IA:** e o nome da IA. Sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia uma mensagem nem faz o trabalho de uma tarefa por você.

## Cartões no Claude e no ChatGPT

Claude e ChatGPT podem mostrar suas tarefas como cartões da própria The Machine no chat, com **Fazer**, **Marcar como feito**, **Adiar** e **Não precisa** em cada cartão, além de **Abrir na The Machine**. Um botão faz o mesmo que pedir à IA: valem os mesmos limites, e cada alteração aparece em **Atividade**, com a opção **Desfazer**.

**Fazer** inicia a tarefa, como o botão na The Machine. O que for preparado fica aguardando na The Machine. Nada é enviado. **Desfazer** interrompe a tarefa enquanto ela ainda estiver em andamento.

Depois que você pressiona um botão, o cartão mostra o que aconteceu, com **Desfazer** ali mesmo. Os botões que você pressiona no cartão não contam para o limite diário da IA.

No ChatGPT, um e-mail pronto aparece no cartão com **Enviar**. Ele só é enviado quando você pressiona o botão, e você tem alguns segundos para **Desfazer**. A própria IA não pode enviar. No Claude, **Revisar e enviar** abre o rascunho na The Machine.

Este recurso está em fase de testes: `ai_apps` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) ativa o recurso.

## O que ela aprende com você

Quando uma conversa começa, a IA recebe um briefing curto: quem você é, suas principais regras, promessas com vencimento próximo e o que mudou desde a última vez. Depois de entender o que você pediu, ela pode receber um briefing apenas sobre esse assunto. Ela também pode consultar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal.

A IA pode buscar regras e fatos pelo significado ou por palavras exatas, inclusive termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que você decidir no chat. Um fato é salvo na hora, com a opção **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica aguardando em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca altera seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e qual foi o resultado. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado continua indisponível.

Um rascunho com algo para preencher, um arquivo mencionado que não está disponível ou apenas o seu próprio endereço no campo de destinatário volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você receberá apenas um.

## Conectar uma IA

Abra **Configurações** e **Apps**. Abaixo de **Os apps da The Machine**, você verá **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, aparecem o endereço único do app oficial para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, ambos com a opção **Copiar**.

Em uma Machine no seu próprio computador, primeiro pressione **Configurar**, abaixo de **Criar seu endereço**. Uma página da sua conta será aberta: confira se o código exibido é o mesmo, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem precisar reiniciar. As duas formas exigem esse passo. No terminal, `assistant pair` faz a mesma coisa.

Quando a conta oferece suporte à versão 2 do protocolo de pareamento, ela envia à sua Machine a credencial de pareamento usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

No Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, um proprietário adiciona o app em Organization settings.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens já leu na primeira análise e mais ou menos quando suas primeiras tarefas estarão disponíveis. Uma lista vazia nesse momento não significa que nada precise da sua atenção.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e informa onde você pode conectá-lo em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Quando os dois estiverem conectados, ou quando você dispensar essa etapa no painel, ela para de mencionar o assunto.

A habilidade da The Machine ensina ao Claude quando usar sua Machine: primeiro, o briefing; depois, suas regras e seu estilo, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. Em seguida, no Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e, em seguida, Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

Em um computador, abra **Claude Code, Codex, VS Code**. No Claude Code ou Codex, copie o comando, execute-o no terminal e entre na sua conta pelo navegador. No VS Code, pressione **Adicionar no VS Code** e, em seguida, Install.

No ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o app primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e, em seguida, Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se você tiver mais de uma Machine, escolha uma e aprove a conexão na página da sua Machine. É a primeira vez? Na mesma página em que você inicia sua Machine, escolha o que Claude ou ChatGPT pode fazer. A IA não perguntará novamente. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. A opção **Desfazer o pareamento desta Machine**, no final de **Configurações**, em **Conta**, remove do seu cadastro uma Machine no seu próprio computador.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra de onde veio a solicitação: conecte-se apenas se você acabou de iniciar essa ação.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Em seguida, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (o padrão). Pressione **Conectar** ou **Cancelar** para encerrar sem conectar.

## Trocar de IA ou adicionar outra

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como descrito acima e ela funcionará com a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato salvo por uma IA também estará disponível para a próxima. Uma regra vale para todas depois que você a aprovar.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca assume as configurações de outra. O primeiro briefing dela considera os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam nesse app. Eles não são transferidos.

A IA com que você conversa e a IA que sua Machine usa são duas coisas diferentes. O trabalho em segundo plano usa o modelo em **Configurações**, **Modelo**, então continua mesmo quando você remove uma IA em **Configurações**, **Apps**. Se você cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outro. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um único endereço para todos, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha os dados e não consegue lê-los.

De qualquer forma, quem decide é sua Machine. Só uma IA aprovada na página dela consegue se conectar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece como **App oficial**.

## O que a IA pode ver

Uma conexão só vê a área dela. Trabalho inclui tarefas e promessas das suas contas de trabalho, pessoas, empresas e projetos de trabalho, além do briefing da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens continua na sua Machine, a menos que você ative **Mensagens**. Sem isso, a IA vê apenas o remetente, o assunto e a data das fontes de uma tarefa.

Os registros do Team Graph dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas no Slack, WhatsApp e outros chats, além dos documentos que sua Machine mantém (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Em um documento, ou em um PDF ou arquivo do Office anexado a um e-mail, a IA recebe os trechos que respondem à pergunta, junto com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IAs, identificados como tal.

A IA também pode ler suas notas do Obsidian com **Mensagens** desativado. **Mensagens** fica desativado até você ativá-lo, na página em que conecta a IA ou depois em **Configurações**, **Apps**. O acesso é somente para leitura: a IA nunca envia, exclui nem marca nada.

A IA pode encontrar uma mensagem pelo significado, mesmo que a busca use palavras diferentes. Ela busca por palavras-chave quando a busca por significado não está disponível ou demora demais.

A IA lê apenas mensagens da área dela. Algumas mensagens nunca são compartilhadas: códigos de uso único e links de acesso; conversas vinculadas a um quadro ou projeto **Só você**; conversas que a The Machine identificou como sensíveis (negócios, RH, jurídico, saúde ou dinheiro); conversas que você manteve privadas; e mensagens excluídas. Um documento excluído ou que não esteja mais compartilhado com você também deixa de estar disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas consultadas, nunca com o texto. Sua Machine entrega o texto identificado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto **Mensagens** estiver ativado, as alterações da IA no Graph com acesso a **Ler e editar** ficam aguardando sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como desnecessária não fica aguardando: essas ações não alteram seu Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permite que uma IA como o ChatGPT comece a trabalhar automaticamente quando algo acontece: uma nova tarefa, um briefing de reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação do motivo, nada que ela já não pudesse ler e nunca informações anteriores ao evento.

A IA continua sem poder enviar nada, e as alterações aparecem em **Atividade**, com a opção **Desfazer**. Desativar um evento ou a IA interrompe a ação imediatamente.

## Em Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, uma única vez, com o nível de acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou a duração. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente depois que você reativar o acesso. Uma chave continua funcionando depois de ser reativada.

Se uma busca estiver aguardando resultados por significado ou se a IA tiver solicitado várias coisas ao mesmo tempo, sua Machine confere as novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser conferidas com as novas configurações ficarão na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa o acesso: todas as sessões são encerradas, mas o histórico é mantido. **Remover** exclui a conexão e o histórico.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha resumida por solicitação é mantida para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso que ela tinha. Essa linha não contém nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se essa IA já estiver conectada em algum lugar, ela continuará conectada com o novo acesso, a menos que o acesso anterior estivesse desativado, expirado ou fosse mais restrito. Nesse caso, a sessão será encerrada. Uma IA que você usa continua conectada até a data de término; se ficar sem uso por 90 dias, será necessário entrar novamente.

Uma IA que não consegue entrar por conta própria pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e a duração (1 ano, a menos que escolha um período menor) e pressione **Criar chave**. Copie a chave imediatamente: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterar as configurações. Sua Machine mantém apenas uma impressão digital de cada sessão, então uma cópia dos dados não permite acessar nada.
