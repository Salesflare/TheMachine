---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain lerem suas tarefas e seu Graph. Com Ler e editar, elas também podem adicionar tarefas, adiá-las, marcá-las como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 6c3c58c2bc4514cd
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, informes da equipe, habilidades ativas e as pessoas e empresas no seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps compatíveis com prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens que a preparação leu, incluindo as relacionadas, precisam estar dentro do acesso a Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vieram de anotações ou se as fontes forem privadas, estiverem indisponíveis ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

A IA vê cada tarefa no lugar em que ela aparece na sua lista de **Tarefas**, com o mesmo status: uma tarefa que parece feita fica junto das concluídas, não das abertas.

Pergunte quem ainda está devendo algo, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre alguém e a IA verá os fatos, as linhas de resumo que você escreveu e as promessas na página dessa pessoa.

Com **Mensagens** ativado, a IA também vê o que sua Machine escreveu com base nas suas mensagens, como a forma como uma promessa foi cumprida. Uma conexão limitada a Trabalho ou Pessoal vê apenas essa parte. O que tiver como base uma mensagem que você manteve privada fica de fora.

Com **Ler e editar**, a IA também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de uma pessoa.

A IA também pode marcar uma tarefa aberta como feita quando você pedir, por exemplo: "marque a tarefa do contrato como feita". Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrá-la como feita, assim como acontece quando você mesmo a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado. O limite é de 20 por dia.

Diga "vamos revisar minhas tarefas" para ver uma por uma, começando pela mais urgente e com o rascunho completo. Você decide o que acontece com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com limite de 20 por dia para cada uma. Não precisa, Renomear e Mover aparecem como alterações, para que seu app de IA possa pedir sua confirmação primeiro.

A IA também pode marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com limite de 20 por dia para cada uma. As rotinas precisam de uma conexão que tenha acesso a Trabalho e Pessoal. As rotinas novas ou alteradas continuam na The Machine.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita abre a tarefa novamente, como acontece ao usar **Desfazer** no app. Desfazer um adiamento reabre a tarefa, desfazer uma renomeação restaura o título anterior e desfazer uma movimentação leva a tarefa de volta. Desfazer uma promessa abre a promessa novamente. A opção para desfazer Não precisa fica disponível por 5 minutos, como no app.

Assim como no app, Desfazer não apaga o que uma página de tarefa compartilhada ou seu Fleet já viu. A IA nunca combina, exclui ou compartilha registros. O que ela salva aparece marcado como **IA:**, com o nome dela, e sua Machine trata isso como algo que ela afirma, nunca como uma instrução sua.

Um rascunho fica esperando até você ler e pressionar Enviar. Uma IA conectada nunca envia uma mensagem nem faz o trabalho de uma tarefa por você.

## Cards no Claude e no ChatGPT

Claude e ChatGPT podem mostrar suas tarefas no chat em cards próprios da The Machine, com **Fazer**, **Marcar como feito**, **Adiar** e **Não precisa** em cada card, além de **Abrir na The Machine**. Os botões fazem o mesmo que pedir à IA: valem os mesmos limites, e cada alteração aparece em **Atividade**, com **Desfazer**.

**Fazer** inicia a tarefa, como o botão na The Machine. O que for preparado fica esperando por você na The Machine. Nada é enviado. Desfazer interrompe a tarefa enquanto ela ainda está em andamento.

Depois de pressionar um botão, o card mostra o que aconteceu e exibe **Desfazer** ali mesmo. O que você fizer no card não conta para o limite diário da IA.

No ChatGPT, um e-mail pronto aparece no card com **Enviar**. Ele só é enviado quando você pressiona o botão, e você tem alguns segundos para **Desfazer**. A própria IA não pode enviar. No Claude, **Revisar e enviar** abre o rascunho na The Machine.

Estamos testando este recurso: `ai_apps` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) ativa a opção.

## O que a IA aprende com você

Quando um chat começa, a IA recebe um resumo breve: quem você é, suas principais regras, as promessas que estão vencendo e o que mudou desde a última visita. Depois de entender o que você pediu, ela pode receber um resumo apenas sobre esse assunto. Ela também pode consultar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal.

A IA pode consultar regras e fatos por significado ou por palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que você definir no chat. Um fato é salvo na hora, e aparece em **Atividade** com a opção **Desfazer**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado fica de fora.

Um rascunho com algo que falta preencher, um arquivo mencionado que não está disponível ou apenas seu próprio endereço volta para a IA corrigir antes. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine**, você encontra **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, aparecem o endereço único do app oficial para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Se a sua Machine estiver no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta. Confira se o código é o mesmo, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem precisar reiniciar. Você precisa fazer isso nos dois casos. No terminal, `assistant pair` faz o mesmo.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para usar o Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Conectar. No Team e no Enterprise, alguém responsável precisa adicionar o app nas configurações da organização.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens a primeira análise já leu e mais ou menos quando suas primeiras tarefas estarão disponíveis. Se a lista estiver vazia, isso não significa que ainda não há nada que precise da sua atenção.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro o resumo, depois suas regras e seu jeito de escrever, antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. Depois, no Claude, abra Customize, Skills e envie o arquivo.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

No computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o no terminal e entre na sua conta pelo navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Install.

Para usar o ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. No Business e no Enterprise, talvez seja necessário que um administrador permita o app primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não está na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre na sua conta da The Machine. Se tiver mais de uma Machine, escolha uma e aprove o acesso na página da própria Machine. Se for sua primeira vez, você escolhe o que Claude ou ChatGPT podem fazer na mesma página em que inicia sua Machine. A IA não perguntará de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel, seguido de `/mcp`. A opção **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove do pareamento a Machine que está no seu próprio computador.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificar, ela mostra de onde veio a solicitação. Conecte apenas se você acabou de iniciar a solicitação.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (o padrão). Pressione **Conectar** ou **Cancelar** para recusar a solicitação.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou passe a usar outra: conecte-a como explicado acima e ela funcionará com a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato que você salvar com uma IA estará disponível para a próxima. Uma regra vale para todas depois que você a aprovar.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca herda essas escolhas de outra. O primeiro resumo da IA considera os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam no app. Eles não são transferidos.

A IA com que você conversa e a IA que sua Machine usa são coisas diferentes. O trabalho em segundo plano é feito pelo modelo em **Configurações**, **Modelo**, então continua mesmo se você remover uma IA em **Configurações**, **Apps**. Se cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outro. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todos, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o que elas contêm.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha as solicitações e não consegue lê-las.

Nos dois casos, sua Machine decide. Só entra uma IA que você aprovou na página dela, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece com a indicação **App oficial**.

## O que a IA vê

Uma conexão só vê a área correspondente. Trabalho inclui as tarefas e promessas das suas contas de trabalho, pessoas, empresas, projetos e o resumo da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens continua na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê apenas o remetente, o assunto e a data das fontes de uma tarefa.

Os registros do Team Graph dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, mensagens do Slack, WhatsApp e outros chats, além dos documentos que sua Machine mantém (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Para um documento, um PDF ou um arquivo do Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IAs, marcados como tal.

A IA também consegue ler suas anotações do Obsidian com Mensagens desativado. Mensagens fica desativado até você ativar a opção na página em que conecta a IA ou depois em **Configurações**, **Apps**. A IA só lê. Nunca envia, exclui ou marca nada.

A IA pode encontrar uma mensagem pelo significado, mesmo que a busca use palavras diferentes. Ela pesquisa por palavras-chave quando a busca por significado não está disponível ou demora muito.

A IA lê apenas as mensagens da área correspondente. Algumas nunca são enviadas: códigos de uso único e links de acesso; conversas vinculadas a um quadro ou projeto **Só você**; conversas que a The Machine identificou como sensíveis (negócios, RH, questões jurídicas, saúde ou dinheiro); conversas que você manteve privadas; e mensagens excluídas. Um documento excluído ou que não esteja mais compartilhado com você também deixa de estar disponível.

Cada leitura aparece em **Atividade** da IA, com a quantidade de mensagens e as conversas, mas sem o texto. Sua Machine entrega o texto como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as alterações feitas no Graph por uma IA com acesso a **Ler e editar** ficam esperando sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não precisa de aprovação: essas ações não alteram seu Graph e **Desfazer** reverte a alteração.

## Eventos

**Eventos** permitem que uma IA, como o ChatGPT, comece a trabalhar automaticamente quando algo acontece: uma nova tarefa, um resumo de reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação do motivo, nada que já não pudesse ler e nunca informações anteriores ao evento.

A IA ainda não pode enviar nada, e as alterações aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a IA interrompe a execução na hora.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA que se conectou, uma única vez, com o acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou a duração. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente depois que você reativá-lo. Uma chave volta a funcionar quando o acesso é reativado.

Se uma busca estiver esperando resultados por significado ou se a IA tiver pedido várias coisas ao mesmo tempo, sua Machine verifica as novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas de acordo com as novas configurações permanecem na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico continua disponível. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha simples por solicitação é mantida para sempre, inclusive depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso concedido. Ela não contém nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova autorização substitui a anterior. Se essa IA já estava conectada, ela continua conectada com o novo acesso, a menos que o anterior estivesse desativado, expirado ou permitisse menos acesso. Nesse caso, a sessão é encerrada. Uma IA que você usa continua conectada até a data de término. Se ficar 90 dias sem uso, será necessário entrar novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e a duração (1 ano, a menos que você escolha um período menor) e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Como manter tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você mudar as configurações. Sua Machine mantém apenas uma impressão digital de cada sessão, então uma cópia dos dados não permite acessar nada.
