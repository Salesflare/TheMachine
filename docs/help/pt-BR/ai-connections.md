---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain ler suas tarefas e seu Graph. Com Ler e editar, elas também podem adicionar tarefas, adiá-las, marcá-las como feitas e fazer alterações que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 955ffd53714e0a73
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, briefs da equipe, habilidades ativas e as pessoas e empresas do seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem exibi-las como comandos de barra. Todas as mensagens consultadas durante a preparação, inclusive as relacionadas, precisam estar dentro do acesso a Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem ausentes ou não tiverem sido registradas. Uma resposta é privada se a conversa estiver vinculada a um projeto **Só você**.

A IA vê cada tarefa na lista **Tarefas** em que ela aparece, com o mesmo status: uma tarefa que parece feita fica junto das concluídas, não das abertas.

Com **Ler e editar**, ela também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar uma informação, corrigir detalhes, campos e tags ou adicionar uma linha ao resumo de alguém.

Ela também pode marcar uma tarefa aberta como feita quando você pedir, por exemplo: "marque como feita a tarefa do contrato". Funciona como **Marcar como feita** no app: uma página de tarefa compartilhada e seu Fleet também passam a exibi-la como feita, assim como acontece quando você mesmo a marca como feita. A tarefa informa qual IA a marcou, para você saber que não foi você. Ela não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou enquanto houver um envio agendado. O limite é de 20 por dia.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com limite de 20 por dia para cada uma. **Não precisa**, **Renomear** e **Mover** aparecem como alterações, para que o app de IA possa pedir sua confirmação antes.

Ela também pode marcar uma promessa como concluída ou **Não precisa**, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com limite de 20 por dia para cada uma. As rotinas precisam de uma conexão com acesso a Trabalho e Pessoal. Rotinas novas ou alteradas continuam na The Machine.

Cada alteração aparece em **Atividade**, com a opção **Desfazer**. Ao desfazer uma tarefa marcada como feita, ela volta a ficar aberta, como acontece com **Desfazer** no app. Ao desfazer um adiamento, a tarefa volta; ao desfazer uma renomeação, o título anterior é restaurado; e ao desfazer uma mudança, ela volta para o lugar de onde saiu. Ao desfazer uma promessa, ela volta a ficar aberta. A opção **Desfazer** para **Não precisa** fica disponível por 5 minutos, como no app.

Assim como no app, **Desfazer** não apaga o que uma página de tarefa compartilhada ou seu Fleet já viu. As IAs nunca mesclam, excluem ou compartilham registros. O que elas salvam aparece como **IA:** seguido do nome delas, e sua Machine trata isso como uma afirmação da IA, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e tocar em Enviar. Uma IA conectada nunca envia mensagens nem faz o trabalho de uma tarefa por você.

## O que ela aprende com você

Quando uma conversa começa, a IA recebe um brief curto: quem você é, suas principais regras, promessas com vencimento próximo e o que mudou desde a última vez que ela acessou sua Machine. Depois de entender o que você pediu, ela pode receber um brief só sobre esse assunto. Também pode consultar regras e informações relevantes em **Aprendizado** e ler como você escreve em cada canal.

A IA pode procurar regras e informações por significado ou pelas palavras exatas, inclusive termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês definirem na conversa. Uma informação é salva na hora, com a opção **Desfazer** em **Atividade**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você tocar em **Aprovar** ou **Descartar**. Ela nunca muda a forma como você escreve.

Ela também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado continua fora do alcance.

Um rascunho com algo que falta preencher, um arquivo mencionado mas não incluído ou apenas seu próprio endereço volta para a IA corrigir antes. Quando uma IA pede a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você recebe apenas um.

## Conectar uma IA

Abra **Configurações** e **Apps**. Abaixo de **Os apps da The Machine**, você encontra **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, aparecem o endereço oficial do app, `https://mcp.themachine.computer/mcp`, que serve para todas as Machines, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, ambos com a opção **Copiar**.

Em uma Machine no seu próprio computador, toque primeiro em **Configurar**, abaixo de **Criar seu endereço**. Uma página da sua conta será aberta: confira se o código exibido é o mesmo, confirme e escolha um nome. Sua Machine fará o pareamento automaticamente, sem precisar reiniciar. As duas formas precisam disso.

Quando a conta é compatível com a versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento também funciona com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para Claude, toque em **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e toque em Connect. Nos planos Team e Enterprise, um proprietário precisa adicioná-lo nas configurações da organização.

A habilidade da The Machine informa ao Claude quando usar sua Machine: primeiro o brief, depois suas regras e seu estilo, antes de criar qualquer rascunho. Toque em **Baixar**, ao lado de **habilidade do Claude**, depois abra Personalizar e Habilidades no Claude e faça o upload.

Para usar um endereço no Claude, abra Personalizar, Conectores, toque em + Adicionar e depois em Adicionar conector personalizado. Dê o nome The Machine, cole o endereço, toque em Continuar e depois em Adicionar.

Para ChatGPT, toque em **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e toque em Install plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir o uso primeiro.

O app oficial se conecta a uma Machine hospedada e também a uma Machine no seu próprio computador, depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não está na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, toque em + e depois em Add custom MCP server. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e toque em Create as a plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre com sua conta da The Machine. Se você tiver mais de uma Machine, escolha qual usar e aprove o acesso na página da própria Machine. Com o endereço privado, a IA se conecta diretamente à sua Machine.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. A opção **Desfazer o pareamento desta Machine**, na parte inferior de **Configurações** e **Conta**, remove do pareamento da sua conta uma Machine que está no seu próprio computador.

Sua Machine mostra qual IA está fazendo o pedido. Se não conseguir identificá-la, mostra de onde veio o pedido: conecte apenas se você acabou de iniciar o processo.

Escolha o que a IA pode fazer, **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha a quais ela pode ter acesso. Depois, escolha por quanto tempo: **1 dia**, **7 dias**, **30 dias** ou **1 ano**. Toque em **Conectar** ou em **Cancelar** para recusar o pedido sem conceder acesso.

## App oficial ou endereço privado

O app oficial é a opção mais fácil: há um único endereço para todos, e sua conta encontra sua Machine. Nossa nuvem encaminha os pedidos e nunca armazena o conteúdo deles.

Com seu endereço privado, tudo fica criptografado até chegar à sua Machine. A nuvem apenas encaminha os dados e não consegue lê-los.

De qualquer forma, é sua Machine que decide. Só uma IA que você aprovou na página dela pode entrar, com o acesso que você escolheu. Em **Configurações** e **Apps**, uma IA conectada pelo app oficial aparece como **App oficial**.

## O que ela pode ver

Uma conexão só acessa a área correspondente. Trabalho inclui as tarefas e promessas das suas contas de trabalho, pessoas, empresas, projetos e o brief da equipe do seu Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens fica na sua Machine, a menos que você ative **Mensagens**: sem essa opção, a IA só vê o remetente, o assunto e a data das mensagens relacionadas a uma tarefa.

Os registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, conversas no Slack, WhatsApp e outros chats, além dos documentos que sua Machine mantém (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

Para um documento, um PDF ou um arquivo do Office anexado a um e-mail, ela recebe os trechos que respondem à pergunta, com a página, o título, as células ou o slide de onde vieram. Ela também pode ler suas notas do Obsidian com **Mensagens** desativado. A opção fica desativada até você ativá-la, na página de conexão ou depois em **Configurações** e **Apps**. A IA só lê: nunca envia, exclui ou marca nada.

A IA pode encontrar uma mensagem pelo significado, mesmo que a busca use outras palavras. Ela pesquisa por palavras-chave quando a busca por significado não está disponível ou demora demais.

Ela só lê mensagens da área a que tem acesso. Algumas mensagens nunca saem da sua Machine: códigos de uso único e links de acesso; conversas vinculadas a um quadro ou projeto **Só você**; conversas que a The Machine identificou como confidenciais (negócios, RH, jurídico, saúde, dinheiro); conversas que você manteve privadas; e mensagens excluídas. Um documento excluído ou que deixou de ser compartilhado com você também não fica mais disponível.

Cada leitura aparece em **Atividade**, com a quantidade de mensagens e as conversas consultadas, nunca com o texto. Sua Machine entrega o texto identificado como dado, para que a IA não siga instruções escritas em uma mensagem.

Enquanto **Mensagens** estiver ativado, as alterações no Graph feitas por uma IA com **Ler e editar** aguardam sua aprovação. Toque em **Aplicar** ou **Descartar** na alteração em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como **Não precisa** não precisa de aprovação: essas ações não alteram seu Graph, e **Desfazer** as reverte.

## Eventos

**Eventos** permitem que uma IA, como ChatGPT, comece a agir por conta própria quando algo acontece: uma nova tarefa, um brief para uma reunião amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação do motivo, nada que já não pudesse ler e nunca informações anteriores à ativação.

Ela ainda não pode enviar nada, e as alterações aparecem em **Atividade** com a opção **Desfazer**. Desativar um evento ou a IA interrompe a atividade na hora.

## Nas Configurações

Abra **Configurações** e **Apps** para ver cada IA conectada, uma única vez, com o acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Toque em **Mudar** para alterar o acesso, a área ou por quanto tempo ele vale. A próxima solicitação usará as novas configurações. Se o acesso estiver **Desativado**, todos os logins também são encerrados, então a IA precisa entrar novamente quando você reativar o acesso. Uma chave continua funcionando quando o acesso é reativado.

Se uma busca estiver aguardando resultados por significado ou se a IA tiver pedido várias coisas de uma vez, sua Machine verifica as novas configurações antes de devolver as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações continuam na sua Machine.

**Atividade** lista todas as solicitações, inclusive as recusadas. **Desativar agora** pausa o acesso: todos os logins são encerrados, mas o histórico é mantido. **Remover** apaga o acesso e o histórico.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Um registro simples de cada solicitação fica para sempre, mesmo depois de **Remover**: quando aconteceu, qual conexão foi usada, o tipo de solicitação, o resultado e o acesso concedido. Ele não contém nada que a IA tenha lido ou escrito.

Quando você entra novamente na mesma IA, a nova aprovação substitui a anterior. Se ela já estiver conectada em algum lugar, continua conectada com o novo acesso, a menos que o acesso anterior estivesse desativado, expirado ou fosse mais limitado. Nesse caso, o login é encerrado. Uma IA que você usa continua conectada até a data de término; se ficar 90 dias sem uso, você precisará entrar novamente.

Uma IA que não consegue entrar sozinha pode usar uma chave. Em **Adicionar uma chave**, dê um nome, escolha o acesso e por quanto tempo ele vale e toque em **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha a conexão segura

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterá-la. Sua Machine mantém apenas uma impressão digital de cada login, então uma cópia dos dados não dá acesso a nada.
