---
title: Conecte outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain ler suas tarefas e seu Graph. Com **Ler e editar**, também podem adicionar tarefas, adiá-las, marcá-las como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: cb9160e823a7114e
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem exibi-las como comandos de barra. Todas as mensagens lidas na preparação, inclusive as relacionadas, precisam estar dentro do acesso de Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vierem de anotações ou se as fontes forem privadas, estiverem indisponíveis ou não tiverem sido registradas. Uma resposta é privada se o tópico estiver vinculado a um projeto **Só você**.

A IA vê cada tarefa no mesmo lugar em que ela aparece na sua lista de **Tarefas**, com o mesmo status: as que parecem feitas aparecem junto com as concluídas, não com as abertas.

Com **Ler e editar**, ela também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, corrigir detalhes, campos e tags ou acrescentar uma linha ao resumo de alguém.

Ela também pode marcar uma tarefa aberta como feita quando você pedir, por exemplo: "marque a tarefa do contrato como feita". Isso funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e o seu Fleet também passam a mostrar a tarefa como feita, assim como acontece quando você mesmo a marca como feita. A tarefa indica qual IA a marcou, para você saber que não foi você. A IA não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado, e pode marcar no máximo 20 por dia.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com um limite de 20 por dia para cada uma. **Não precisa**, **Renomear** e **Mover** são registradas como alterações, então o app de IA pode pedir sua confirmação antes.

A IA também pode marcar uma promessa como feita ou como não necessária, mudar a data dela, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com um limite de 20 por dia para cada uma. Para usar rotinas, a conexão precisa ter acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Desfazer uma tarefa marcada como feita a reabre, assim como acontece ao usar **Desfazer** no app. Desfazer um adiamento reativa a tarefa, desfazer uma renomeação restaura o título anterior e desfazer uma mudança de lugar move a tarefa de volta. Desfazer uma promessa a reabre. A opção **Desfazer** para **Não precisa** fica disponível por 5 minutos, como no app.

Assim como no app, a opção **Desfazer** não desfaz o que uma página de tarefa compartilhada ou o seu Fleet já viu. A IA nunca combina, exclui nem compartilha registros. O que ela salva aparece marcado como **IA:** com o nome dela, e sua Machine trata esse conteúdo como algo que a IA afirma, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia mensagens nem faz o trabalho de uma tarefa por você.

## O que ela aprende com você

Quando um chat começa, a IA recebe um resumo curto: quem você é, suas principais regras, promessas com vencimento próximo e o que mudou desde a última visita dela. Depois que entende o que você pediu, ela pode receber um resumo apenas sobre esse assunto. Também pode consultar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal.

A IA pode consultar regras e fatos por significado ou por palavras exatas, inclusive termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês decidirem no chat. Um fato é salvo na hora, com a opção **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca altera seu jeito de escrever.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, ela pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado continua fora do alcance dela.

Um rascunho com algo a preencher, um arquivo mencionado que não esteja disponível ou apenas seu próprio endereço como destinatário volta para a IA corrigir. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conecte uma IA

Abra **Configurações**, **Apps**. Abaixo de **Os apps da The Machine**, aparecem **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, você encontra o endereço único do app oficial para todas as Machines, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, cada um com a opção **Copiar**.

Em uma Machine no seu próprio computador, primeiro pressione **Configurar**, em **Criar seu endereço**. Uma página da sua conta será aberta: confira se o código exibido é o mesmo, confirme e escolha um nome. Sua Machine faz o pareamento sozinha, sem reiniciar. Isso é necessário nas duas formas de conexão.

Quando a conta oferece suporte à versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Connect. Nos planos Team e Enterprise, o proprietário adiciona o app em Organization settings.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro, o resumo; depois, suas regras e seu estilo antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. Depois, no Claude, abra Customize, Skills e faça o upload.

Para usar um endereço no Claude, abra Customize, Connectors, pressione + Add e depois Add custom connector. Dê o nome The Machine, cole o endereço, pressione Continue e depois Add.

Para ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Install plugin. Nos planos Business e Enterprise, talvez seja necessário que um administrador autorize o app primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se tiver mais de uma Machine, escolha uma e autorize o acesso na página da própria Machine. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo da sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do seu painel seguido de `/mcp`. A opção **Desfazer o pareamento desta Machine**, na parte inferior de **Configurações**, **Conta**, remove da sua conta uma Machine que esteja no seu próprio computador.

Sua Machine mostra qual IA está fazendo a solicitação. Se não conseguir identificá-la, mostra de onde veio a solicitação: conecte-se apenas se você acabou de iniciar essa ação.

Escolha o que a IA pode fazer, **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha a quais ela pode ter acesso. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano**. Pressione **Conectar** ou **Cancelar** para recusar a conexão.

## App oficial ou endereço privado

O app oficial é o jeito mais fácil: um endereço para todo mundo, e sua conta encontra sua Machine. Nossa nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. A nuvem apenas encaminha o conteúdo e não consegue lê-lo.

De qualquer forma, quem decide é sua Machine. Só uma IA que você autorizou na página dela pode entrar, com o acesso que você escolheu. Em **Configurações**, **Apps**, as IAs conectadas pelo app oficial aparecem com a indicação **App oficial**.

## O que ela pode ver

Uma conexão só vê o conteúdo da área correspondente. Trabalho inclui tarefas e promessas das suas contas de trabalho, pessoas, empresas, projetos e o resumo da equipe do seu Fleet de Trabalho. Pessoal inclui todo o resto. O texto das mensagens continua na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA só vê o remetente, o assunto e a data das fontes de uma tarefa.

Os registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, mensagens do Slack, WhatsApp e outros chats. A opção fica desativada até você ativá-la, na página de conexão ou depois em **Configurações**, **Apps**. A IA só pode ler: nunca envia, exclui nem marca nada.

A IA pode encontrar uma mensagem pelo significado, mesmo que a busca use outras palavras. Ela pesquisa por palavras-chave quando a busca por significado não está disponível ou demora demais.

A IA só lê mensagens da área dela. Algumas mensagens nunca saem da sua Machine: códigos de uso único e links de acesso, conversas vinculadas a um quadro ou projeto **Só você**, conversas que a The Machine considera confidenciais (negócios, RH, assuntos jurídicos, saúde e dinheiro), conversas que você manteve privadas e mensagens excluídas.

Cada leitura aparece em **Atividade** com a quantidade de mensagens e as conversas acessadas, nunca com o texto. Sua Machine entrega o texto como dado, então a IA não deve seguir instruções escritas em uma mensagem.

Enquanto **Mensagens** estiver ativado, as alterações feitas no Graph por uma IA com acesso de **Ler e editar** aguardam sua aprovação. Pressione **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não exige aprovação: essas ações não alteram seu Graph, e a opção **Desfazer** reverte as mudanças.

## Eventos

**Eventos** permitem que uma IA como ChatGPT comece a trabalhar sozinha quando algo acontece: uma nova tarefa, um resumo de reunião para amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação do motivo, nada que ela já não pudesse ler e nunca informações anteriores ao evento.

Ela continua sem poder enviar nada, e as alterações aparecem em **Atividade** com a opção **Desfazer**. Desativar um evento ou desativar a IA interrompe a ação na hora.

## Em Configurações

Abra **Configurações**, **Apps** para ver cada IA que se conectou, uma vez, com o acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** nessa mesma tela. Pressione **Mudar** para alterar o acesso, a área ou a duração. A próxima chamada usará as novas configurações. Desativar o acesso com **Desativado** também encerra todas as sessões, então a IA precisa entrar de novo depois que você reativar o acesso. Uma chave volta a funcionar quando o acesso é reativado.

Se uma busca estiver aguardando resultados por significado ou se a IA tiver pedido várias coisas de uma vez, sua Machine verifica as novas configurações antes de enviar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas de acordo com as novas configurações permanecerão na sua Machine.

**Atividade** lista todas as chamadas, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico é mantido. **Remover** exclui a IA e o histórico dela.

**Atividade** mantém os detalhes de cada chamada por 90 dias. Uma linha simples por chamada é mantida para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de chamada, o resultado e o acesso que ela tinha. Essa linha não contém nada que a IA leu ou escreveu.

Quando você entra novamente na mesma IA, a nova autorização substitui a anterior. Se ela já estava conectada, continua conectada com o novo acesso, a menos que a autorização anterior estivesse desativada, vencida ou tivesse menos permissões. Nesse caso, a sessão é encerrada. Uma IA que você usa permanece conectada até a data de término. Se ficar sem uso por 90 dias, será necessário entrar novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e a duração e pressione **Criar chave**. Copie a chave na hora: ela só é exibida uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as chamadas são registradas, inclusive as recusadas. Uma conexão vencida ou desativada é recusada até você alterar as configurações. Sua Machine mantém apenas uma impressão digital de cada sessão, então uma cópia dos dados não dá acesso a nada.
