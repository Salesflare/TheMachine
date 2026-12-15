---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain lerem suas tarefas e seu Graph. Com **Ler e editar**, também podem adicionar, adiar ou marcar tarefas como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: a1e8c5eb4103f9f8
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens que a preparação leu, incluindo as relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vieram de notas ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

Elas veem cada tarefa na lista **Tarefas** onde ela aparece, com o mesmo status: uma que parece feita aparece entre as concluídas, não entre as abertas.

Pergunte quem ainda está devendo algo a você, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre uma pessoa e elas verão os fatos e as frases de resumo que você escreveu, além das promessas na página dessa pessoa.

Com **Mensagens** ativado, elas também veem o que sua Machine escreveu com base nas suas mensagens, como a forma como uma promessa foi resolvida. Uma conexão limitada a Trabalho ou Pessoal vê apenas essa parte. O que estiver baseado em uma mensagem que você manteve privada fica de fora.

Com **Ler e editar**, elas também podem adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, corrigir detalhes, campos e tags ou adicionar uma frase ao resumo de alguém.

Elas também podem marcar uma tarefa aberta como feita quando você pedir, por exemplo, "marque a do contrato como feita". Funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrá-la como feita, assim como acontece quando você mesmo a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. Elas não podem marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado, e podem marcar no máximo 20 por dia.

Diga "vamos revisar minhas tarefas" para passar por elas uma a uma, começando pela mais urgente e vendo o rascunho completo. Você decide o que fazer com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir: "adie a da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com um limite de 20 por dia para cada uma. **Não precisa**, **Renomear** e **Mover** são marcadas como alterações, então seu app de IA pode pedir sua confirmação antes.

Elas também podem marcar uma promessa como feita ou como **Não precisa**, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com um limite de 20 por dia para cada uma. As rotinas precisam de uma conexão que tenha acesso a Trabalho e Pessoal. As rotinas novas ou alteradas continuam na The Machine.

Cada alteração aparece em **Atividade**, com **Desfazer**. Desfazer uma tarefa marcada como feita a reabre, como acontece com **Desfazer** no app. Desfazer um adiamento faz a tarefa voltar, desfazer uma renomeação restaura o título anterior e desfazer uma movimentação a leva de volta. Desfazer uma promessa a reabre. **Não precisa** pode ser desfeito por 5 minutos, como no app.

Assim como no app, **Desfazer** não apaga o que uma página de tarefa compartilhada ou seu Fleet já viu. Elas nunca mesclam, excluem nem compartilham registros. O que salvam é marcado como **IA:**, com o nome delas, e sua Machine trata isso como uma informação fornecida pela IA, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia uma mensagem nem faz o trabalho de uma tarefa por você.

## Cartões no Claude e no ChatGPT

Claude e ChatGPT podem mostrar suas tarefas como cartões da The Machine no chat, cada um com **Fazer**, **Marcar como feito**, **Adiar** e **Não precisa**, além de **Abrir na The Machine**. Um botão faz o mesmo que pedir à IA: vale o mesmo limite, e cada alteração aparece em **Atividade**, com **Desfazer**.

**Fazer** inicia a tarefa como o botão na The Machine. O que ela preparar fica aguardando na The Machine. Nada é enviado. **Desfazer** interrompe o trabalho enquanto ele ainda estiver em andamento.

Esse recurso está em teste: `ai_apps` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) ativa a opção.

## O que ela aprende com você

Quando um chat começa, a IA recebe um resumo curto: quem você é, suas principais regras, promessas que estão para vencer e o que mudou desde a última vez. Depois de entender o que você pediu, ela pode receber um resumo só sobre esse assunto. Também pode consultar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal.

A IA pode procurar regras e fatos pelo significado ou por palavras exatas, inclusive termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês decidirem no chat. Um fato é salvo na hora, com **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica aguardando em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca altera seu jeito de escrever.

Ela também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado fica de fora.

Um rascunho que ainda tenha algo para preencher, um arquivo que mencione mas não tenha ou que contenha apenas seu próprio endereço volta para a IA corrigir antes. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você receberá apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine** ficam **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, estão o endereço do app oficial, `https://mcp.themachine.computer/mcp`, que serve para todas as Machines, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`. Os dois têm a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta: confira se o código exibido é o mesmo, confirme e escolha um nome. Sua Machine será pareada automaticamente, sem reiniciar. As duas formas precisam dessa etapa. No terminal, `assistant pair` faz o mesmo.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, um proprietário adiciona o app nas configurações da organização.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens leu até agora na primeira análise e quando suas primeiras tarefas devem aparecer. Se a lista estiver vazia, isso não significa que ainda não haja nada que precise da sua atenção.

A habilidade da The Machine indica ao Claude quando usar sua Machine: primeiro o resumo, depois suas regras e seu estilo antes de criar um rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. No Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

Para ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o app primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tem um endereço.

Para usar seu endereço privado ou uma Machine fora da Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se tiver mais de uma Machine, escolha esta e depois aprove o acesso na página da sua Machine. É sua primeira vez? Na mesma página em que inicia sua Machine, você escolhe o que Claude ou ChatGPT pode fazer. Essa pergunta não aparece de novo. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove uma Machine do seu próprio computador da sua conta.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra de onde veio a solicitação. Conecte apenas se você acabou de iniciar essa ação.

Escolha o que ela pode fazer, **Ler** ou **Ler e editar**. Se tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (o padrão). Pressione **Conectar** ou **Cancelar** para voltar sem conectar.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima e ela usará a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato que você salvar com uma IA estará disponível para a próxima. Uma regra vale para todas depois que você a aprovar.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca herda as configurações de outra. O primeiro resumo dela considera os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam nesse app. Eles não são transferidos.

A IA com que você conversa e a IA que sua Machine usa são coisas diferentes. O trabalho em segundo plano usa o modelo em **Configurações**, **Modelo**, então continua mesmo que você remova uma IA em **Configurações**, **Apps**. Se cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outro. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todos, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o que elas dizem.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem só encaminha os dados e não consegue lê-los.

Nos dois casos, sua Machine decide. Só uma IA que você aprovou na página dela pode entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece como **App oficial**.

## O que ela vê

Uma conexão só vê a área correspondente. Trabalho inclui tarefas e promessas das suas contas de trabalho, pessoas, empresas e projetos de trabalho, além do resumo da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, uma IA vê apenas o remetente, o assunto e a data das fontes de uma tarefa.

Os registros do Team Graph dos seus colegas nunca são enviados a uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, mensagens do Slack, WhatsApp e outros chats, além dos documentos que sua Machine mantém (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Para um documento ou um PDF ou arquivo do Office anexado a um e-mail, ela recebe os trechos que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IA, identificados como tal.

Ela também pode ler suas notas do Obsidian com **Mensagens** desativado. **Mensagens** fica desativado até você ativá-lo, na página em que conecta a IA ou depois em **Configurações**, **Apps**. A IA só lê: nunca envia, exclui nem marca nada.

A IA pode encontrar uma mensagem pelo significado, mesmo que a busca use palavras diferentes. Ela pesquisa por palavras-chave quando a busca por significado não está disponível ou demora demais.

Ela só lê mensagens da própria área. Algumas nunca são compartilhadas: códigos de uso único e links de login, conversas vinculadas a um quadro ou projeto **Só você**, conversas que a The Machine identificou como sensíveis (negócios, RH, questões jurídicas, saúde e dinheiro), conversas que você manteve privadas e mensagens excluídas. Um documento excluído ou que deixou de ser compartilhado com você também não fica disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas, nunca com o texto. Sua Machine entrega o texto identificado como dados, para que a IA não siga instruções escritas em uma mensagem.

Enquanto **Mensagens** estiver ativado, alterações no Graph feitas por uma IA com **Ler e editar** ficam aguardando sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como **Não precisa** não fica aguardando: isso não altera nada no seu Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permitem que uma IA como ChatGPT comece a agir sozinha quando algo acontece: uma tarefa nova, um resumo de reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação, nada que já não pudesse ler e nunca informações anteriores ao evento.

Ela continua sem poder enviar nada, e as alterações aparecem em **Atividade**, com **Desfazer**. Desativar um evento ou a IA interrompe a ação na hora.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA que se conectou, uma única vez, com o acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou a duração. As próximas solicitações usarão as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisa entrar novamente quando você reativá-la. Uma chave volta a funcionar quando é reativada.

Se uma busca estiver aguardando resultados por significado ou se a IA tiver pedido várias coisas de uma vez, sua Machine verifica as novas configurações antes de devolver as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações ficam na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico continua. **Remover** exclui a IA e o histórico dela.

**Atividade** guarda os detalhes de cada solicitação por 90 dias. Uma linha resumida de cada solicitação fica para sempre, mesmo depois de **Remover**: quando ocorreu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso concedido. Ela não contém nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se essa IA já tiver uma sessão iniciada, ela continua conectada com o novo acesso, a menos que o acesso anterior estivesse desativado, expirado ou fosse mais restrito. Nesse caso, a sessão é encerrada. Uma IA que você usa continua conectada até a data de término. Se não for usada por 90 dias, pedirá que você entre novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e a duração (1 ano, a menos que escolha um prazo menor) e pressione **Criar chave**. Copie a chave imediatamente: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterá-la. Sua Machine mantém apenas uma impressão digital de cada sessão, então uma cópia dos dados não permite acessar nada.
