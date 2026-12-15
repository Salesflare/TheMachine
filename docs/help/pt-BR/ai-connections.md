---
title: Conectar outras IAs
area: connections
summary: Permita que Claude, ChatGPT, Cursor, Codex ou GBrain leiam suas tarefas e seu Graph. Com Ler e editar, elas também podem adicionar tarefas, adiá-las ou marcá-las como feitas, além de fazer mudanças que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 90cd5ab836dc1ad5
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefings da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps compatíveis com prompts de MCP também podem mostrá-las como comandos de barra. Todas as mensagens lidas durante a preparação, incluindo as relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vieram de anotações ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

As IAs veem cada tarefa na lista **Tarefas** em que ela aparece, com o mesmo status: uma tarefa que parece feita fica junto das tarefas feitas, não das abertas.

Pergunte quem ainda está devendo algo a você, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre alguém para que a IA veja os fatos e as linhas de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, as IAs também veem o que sua Machine escreveu com base nas suas mensagens, como a forma de resolver uma promessa. Uma conexão limitada a Trabalho ou Pessoal vê apenas essa parte. O que estiver baseado em uma mensagem que você manteve privada não aparece.

Com **Ler e editar**, elas também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de uma pessoa.

Se você pedir, elas também podem marcar uma tarefa aberta como feita, por exemplo, se você disser "marque a tarefa do contrato como feita". Funciona como **Marcar como feita** no app: uma página de tarefa compartilhada e seu Fleet também mostram que ela foi feita, como acontece quando você mesmo a marca como feita. A tarefa indica qual IA a marcou, para você saber que não foi você. As IAs não podem marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou se houver um envio agendado. Também há um limite de 20 por dia.

Diga "vamos revisar minhas tarefas" para analisá-las uma por uma, começando pela mais urgente e mostrando o rascunho completo. Você decide o que fazer com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com limite de 20 de cada por dia. As ações Não precisa, Renomear e Mover são marcadas como mudanças, para que seu app de IA possa pedir sua confirmação antes.

As IAs também podem marcar uma promessa como feita ou desnecessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com limite de 20 de cada por dia. As rotinas exigem uma conexão que tenha acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada mudança aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita a reabre, como acontece com **Desfazer** no app. Desfazer um adiamento faz a tarefa voltar, desfazer uma renomeação restaura o título anterior e desfazer uma mudança de área move a tarefa de volta. Desfazer uma promessa a reabre. A opção Não precisa fica disponível para desfazer por 5 minutos, como no app.

Assim como no app, desfazer não altera o que uma página de tarefa compartilhada ou seu Fleet já viu. As IAs nunca mesclam, excluem nem compartilham registros. O que elas salvam aparece marcado como **IA:** com o nome delas, e sua Machine trata isso como uma informação fornecida por elas, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia uma mensagem nem faz o trabalho de uma tarefa por você.

## Cards no Claude e no ChatGPT

Claude e ChatGPT podem mostrar suas tarefas como cards da The Machine no chat, com as opções **Fazer**, **Marcar como feita**, **Adiar** e **Não precisa** em cada card, além de **Abrir na The Machine**. Um botão faz o mesmo que pedir à IA: respeita os mesmos limites e cada mudança aparece em **Atividade**, com a opção **Desfazer**.

**Fazer** inicia a tarefa como o botão na The Machine. O que for preparado fica aguardando na The Machine. Nada é enviado. Desfazer interrompe o processo enquanto ele ainda está em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) sugere alterações curtas, ou você pode dizer no chat o que quer mudar. A The Machine reescreve apenas o texto do rascunho e mostra a nova versão. Ela mantém os destinatários e os anexos, e você ainda precisa pressionar Enviar. Desfazer restaura o rascunho anterior.

Depois que você pressiona um botão, o card mostra o resultado e a opção **Desfazer** aparece ali mesmo. Seus próprios cliques no card não contam para o limite diário da IA.

No ChatGPT, um rascunho de e-mail pronto aparece no card com a opção **Enviar**. Ele só é enviado quando você pressiona o botão, e você tem alguns segundos para **Desfazer**. A própria IA não pode enviar. No Claude, **Revisar e enviar** abre o rascunho na The Machine.

Esse recurso está em fase de testes: `ai_apps` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) ativa a opção.

## O que ela aprende com você

Quando uma conversa começa, a IA recebe um briefing curto: quem você é, suas principais regras, as promessas que estão perto do prazo e o que mudou desde a última vez. Depois de entender o que você pediu, ela pode receber um briefing só sobre aquele assunto. Também pode consultar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal.

A IA pode consultar regras e fatos pelo significado ou por palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que você decidir no chat. Um fato é salvo na hora, e aparece em **Atividade** com a opção **Desfazer**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado não aparece.

Um rascunho com algo ainda por preencher, um arquivo mencionado que não está disponível ou apenas seu próprio endereço como destinatário volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine** aparecem **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, você encontra o endereço único do app oficial para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`. Os dois têm a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar**, abaixo de **Criar seu endereço**, primeiro. Uma página da sua conta será aberta. Confira se o código é o mesmo, confirme e escolha um nome. Sua Machine faz o pareamento sozinha, sem reiniciar. As duas formas exigem essa etapa. Em um terminal, `assistant pair` faz o mesmo.

Quando a conta for compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento à sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento continua funcionando com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

No Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Conectar. Nos planos Team e Enterprise, alguém com perfil de proprietário adiciona o app nas configurações da organização.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens já foram lidas na primeira análise e mais ou menos quando suas primeiras tarefas estarão disponíveis. Se a lista estiver vazia nesse momento, isso não significa que nada precise da sua atenção.

Se seu e-mail ou calendário ainda não estiver conectado, a IA sabe disso e informa onde conectar em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Quando os dois estiverem conectados, ou você dispensar essa etapa no painel, ela para de mencionar o assunto.

A habilidade da The Machine explica ao Claude quando usar sua Machine: primeiro o briefing, depois suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. Depois, no Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

No computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o em um terminal e entre na sua conta pelo navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Install.

No ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o uso primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e selecione OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se tiver mais de uma Machine, escolha uma e aprove o acesso na página dela. Se for a primeira vez, você escolhe o que Claude ou ChatGPT pode fazer na mesma página em que inicia sua Machine, e essa pergunta não aparece de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove uma Machine do seu próprio computador da sua conta.

Em uma Machine no seu próprio computador, aprovar uma IA abre a página do seu painel. Por isso, o navegador precisa estar na sua rede Tailscale. Para aprovar o acesso em qualquer navegador, execute `assistant passkey` no computador em que sua Machine está rodando e adicione uma passkey. **Conectar** passará a pedir essa passkey. `assistant passkey reset` remove a passkey. As IAs conectadas continuam conectadas. Ainda não foi testado em Mac nem Windows.

Sua Machine mostra qual IA está pedindo acesso. Se não conseguir identificá-la, mostra de onde veio a solicitação. Conecte apenas se você acabou de iniciar essa ação.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Caso contrário, ela verá as duas. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (o padrão). Pressione **Conectar** ou **Cancelar** para recusar sem fazer nada.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima e ela funcionará com a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato salvo por uma IA também fica disponível para a próxima. Uma regra vale para todas depois que você a aprova.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca assume as configurações de outra. O primeiro briefing dela consulta os últimos 7 dias.

Suas conversas no Claude ou no ChatGPT continuam nesse app. Elas não são transferidas.

A IA com que você conversa e a IA que roda na sua Machine são duas coisas diferentes. O trabalho em segundo plano usa o modelo em **Configurações**, **Modelo**, então continua quando você remove uma IA em **Configurações**, **Apps**. Se cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outro. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um único endereço para todo mundo, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem só encaminha o conteúdo e não consegue lê-lo.

De qualquer forma, quem decide é sua Machine. Só uma IA aprovada na página dela consegue entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece com o rótulo **App oficial**.

## O que ela vê

Uma conexão vê apenas a área dela. Trabalho inclui as tarefas e promessas das suas contas de trabalho, pessoas, empresas, projetos e o briefing da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê apenas o remetente, o assunto e a data das fontes de uma tarefa.

Os registros do Graph da equipe dos seus colegas nunca são enviados a uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas no Slack, WhatsApp e outros chats, além dos documentos que sua Machine mantém (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

No caso de um documento ou de um PDF ou arquivo do Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IAs, identificados como tal.

A IA também consegue ler suas notas do Obsidian com Mensagens desativado. Mensagens fica desativado até você ativá-lo, na página em que conecta a IA ou depois em **Configurações**, **Apps**. O acesso é apenas para leitura: a IA nunca envia, exclui nem marca nada.

A IA pode encontrar uma mensagem pelo significado, mesmo que a busca use palavras diferentes. Ela pesquisa por palavras-chave quando a busca por significado não está disponível ou demora demais.

A IA lê apenas mensagens da área dela. Algumas nunca são compartilhadas: códigos de uso único e links de acesso, conversas vinculadas a um quadro ou projeto **Só você**, conversas que a The Machine identificou como sensíveis (negócios, RH, jurídico, saúde, dinheiro), conversas que você manteve privadas e mensagens excluídas. Um documento excluído ou que não esteja mais compartilhado com você também não fica disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas consultadas, nunca com o texto. Sua Machine entrega o texto marcado como dado, então a IA não deve seguir instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as mudanças no Graph feitas por uma IA com **Ler e editar** ficam aguardando sua aprovação. Pressione **Aplicar** ou **Descartar** na mudança em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como desnecessária não exige aprovação: isso não altera nada no seu Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permitem que uma IA, como o ChatGPT, comece a trabalhar sozinha quando algo acontecer: uma tarefa nova, um briefing de reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação, mas nada que já não pudesse ler, e nunca recebe informações anteriores ao evento.

Ela continua sem poder enviar nada, e as mudanças aparecem em **Atividade**, com a opção **Desfazer**. Desativar um evento ou a IA interrompe a execução na hora.

## Em Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, uma vez, com seu acesso, área, data de término e último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou a duração. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente depois que você reativá-lo. Uma chave volta a funcionar quando o acesso é reativado.

Se uma busca estiver aguardando resultados por significado ou se a IA tiver solicitado várias coisas de uma vez, sua Machine verifica as novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas de acordo com as novas configurações continuarão na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico permanece. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha resumida de cada solicitação é mantida para sempre, mesmo depois de **Remover**: quando ocorreu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso que ela tinha. Ela não contém nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se a IA já estava conectada, continua conectada com o novo acesso, a menos que a conexão anterior estivesse desativada, expirada ou tivesse menos acesso. Nesse caso, a sessão é encerrada. Uma IA que você usa continua conectada até a data de término. Se não for usada por 90 dias, será necessário entrar novamente.

Uma IA que não consegue entrar por conta própria pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e a duração (1 ano, a menos que você escolha um período menor) e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterá-la. Sua Machine mantém apenas uma impressão digital de cada sessão, então uma cópia dos dados não dá acesso a nada.
