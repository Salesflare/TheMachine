---
title: Conectar outras IAs
area: connections
summary: Permita que Claude, ChatGPT, Cursor, Codex ou GBrain leiam suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar, adiar ou marcar tarefas como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: c54400d736559e41
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens lidas pela preparação, incluindo as mensagens relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vieram de notas ou se as fontes forem privadas, estiverem indisponíveis ou não tiverem sido registradas. Uma resposta é privada se o tópico estiver vinculado a um projeto **Só você**.

A IA vê cada tarefa na lista **Tarefas** em que ela aparece, com o mesmo status: uma tarefa que parece feita fica entre as feitas, não entre as abertas.

Com **Ler e editar**, ela também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de alguém.

Ela também pode marcar uma tarefa aberta como feita quando você pedir, por exemplo, "marque como feita a tarefa do contrato". Isso funciona como **Marcar como feita** no app: uma página de tarefa compartilhada e seu Fleet também passam a mostrá-la como feita, assim como quando você mesmo a marca como feita. A tarefa indica qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou se houver um envio programado, e pode marcar no máximo 20 por dia.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com um limite de 20 por dia para cada uma. As ações Não precisa, Renomear e Mover são identificadas como alterações, para que seu app de IA possa pedir sua confirmação antes.

A IA também pode marcar uma promessa como feita ou como não necessária, mudar sua data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com um limite de 20 por dia para cada uma. As rotinas exigem uma conexão com acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita a reabre, assim como **Desfazer** no app. Desfazer uma tarefa adiada a restaura, desfazer uma renomeação restaura o título anterior e desfazer uma movimentação a leva de volta. Desfazer uma promessa a reabre. A opção Não precisa pode ser desfeita por 5 minutos, como no app.

Assim como no app, Desfazer não desfaz o que uma página de tarefa compartilhada ou seu Fleet já viram. A IA nunca combina, exclui ou compartilha registros. O que ela salva é identificado como **IA:** com o nome dela, e sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia uma mensagem nem realiza o trabalho de uma tarefa por você.

## O que ela aprende com você

Quando um chat começa, a IA recebe um resumo curto: quem você é, suas principais regras, as promessas que estão para vencer e o que mudou desde a última vez. Depois de saber o que você pediu, ela pode receber um resumo só sobre esse assunto. Também pode consultar regras e fatos relevantes em **Aprendizado** e ver como você escreve em cada canal.

A IA pode procurar regras e fatos por significado ou por palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês definirem no chat. Um fato é salvo na hora, e aparece em **Atividade** com a opção **Desfazer**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca altera seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e qual foi o resultado. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado continua fora do alcance.

Um rascunho que ainda precise ser preenchido, um arquivo mencionado que não esteja disponível ou um rascunho que contenha apenas seu próprio endereço volta para a IA corrigir primeiro. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você receberá apenas um.

## Conectar uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine** estão **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, você encontra o endereço oficial do app, `https://mcp.themachine.computer/mcp`, que serve para todas as Machines, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`. Os dois têm a opção **Copiar**.

Em uma Machine no seu próprio computador, pressione **Configurar** em **Criar seu endereço** primeiro. Uma página da sua conta será aberta: confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine fará o pareamento automaticamente, sem reiniciar. As duas opções precisam disso.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca híbrida de chaves pós-quântica (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, um responsável precisa adicionar o app nas configurações da organização.

A habilidade da The Machine indica ao Claude quando usar sua Machine: primeiro o resumo, depois suas regras e seu estilo antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. Depois, no Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

Para ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, um administrador talvez precise permitir o app primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se você tiver mais de uma Machine, escolha esta e aprove a conexão na página da própria Machine. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. A opção **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove da sua conta uma Machine no seu próprio computador.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra de onde veio a solicitação. Conecte-se somente se você acabou de iniciar o processo.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode ver. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano**. Pressione **Conectar** ou **Cancelar** para recusar a conexão.

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todos, e sua conta encontra sua Machine. Nosso serviço na nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo fica criptografado até chegar à sua Machine. O serviço na nuvem só encaminha as solicitações e não consegue lê-las.

De qualquer forma, quem decide é sua Machine. Só uma IA aprovada na página dela pode se conectar, com o acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece como **App oficial**.

## O que ela vê

Uma conexão só acessa sua área. Trabalho inclui as tarefas e promessas das suas contas de trabalho, além das pessoas, empresas, projetos e do resumo da equipe do seu Fleet de Trabalho. Pessoal inclui todo o resto. O conteúdo das mensagens permanece na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, uma IA só vê o remetente, o assunto e a data das fontes de uma tarefa.

Os registros do Graph da equipe dos colegas nunca são enviados a uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, mensagens do Slack, WhatsApp e outros chats, além dos documentos que sua Machine mantém (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

No caso de um documento, a IA recebe os trechos que respondem à pergunta, com a página, o título ou as células de onde vieram. Ela também pode ler suas notas do Obsidian com Mensagens desativado. A opção fica desativada até você ativá-la, na página de conexão ou depois em **Configurações**, **Apps**. A IA só lê: nunca envia, exclui nem marca nada.

A IA pode encontrar uma mensagem pelo significado, mesmo que a busca use outras palavras. Quando a busca por significado não está disponível ou demora demais, ela pesquisa por palavras-chave.

A IA só lê mensagens da própria área. Algumas nunca são enviadas: códigos de uso único e links de acesso; conversas vinculadas a um quadro ou projeto **Só você**; conversas que a The Machine identificou como sensíveis (negócios, RH, assuntos jurídicos, saúde ou dinheiro); conversas que você manteve privadas; e mensagens excluídas. Um documento excluído ou que deixou de ser compartilhado com você também não fica mais disponível.

Cada leitura aparece em **Atividade**, com o número de mensagens e as conversas, mas nunca o conteúdo. Sua Machine entrega o texto identificado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as alterações feitas no Graph por uma IA com **Ler e editar** ficam aguardando sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não fica aguardando aprovação: não altera nada no seu Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permitem que uma IA, como o ChatGPT, comece a agir automaticamente quando algo acontece: uma nova tarefa, um resumo de reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação do motivo, nada que ela já não pudesse ler, e nunca recebe informações anteriores ao evento.

A IA continua sem poder enviar nada, e as alterações aparecem em **Atividade** com a opção **Desfazer**. Desativar um evento ou a IA interrompe a atividade na hora.

## Em Configurações

Abra **Configurações**, **Apps** para ver cada IA que se conectou, com o acesso, a área, a data de término e a última utilização. Você pode ativar e desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou a duração. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisará entrar novamente quando você reativá-lo. Uma chave volta a funcionar quando o acesso é reativado.

Se uma busca estiver aguardando resultados por significado ou a IA tiver pedido várias coisas ao mesmo tempo, sua Machine confere as novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações permanecem na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico permanece. **Remover** apaga a conexão e o histórico.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Uma linha simples de cada solicitação fica registrada para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso disponível. Ela não contém nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se essa IA já estava conectada, continua conectada com o novo acesso, a menos que a conexão anterior estivesse desativada, expirada ou tivesse menos acesso. Nesse caso, a sessão é encerrada. Uma IA que você usa continua conectada até a data de término. Se ficar 90 dias sem uso, ela pedirá que você entre novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome à chave, escolha o acesso e a duração e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha a conexão segura

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterar as configurações. Sua Machine guarda apenas uma impressão digital de cada sessão, então uma cópia dos dados não permite acessar nada.
