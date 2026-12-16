---
title: Conectar outras IAs
area: connections
summary: Deixe Claude, ChatGPT, Cursor, Codex ou GBrain lerem suas tarefas e seu Graph. Com **Ler e editar**, elas também podem adicionar tarefas, adiá-las ou marcá-las como feitas, além de fazer mudanças que você pode desfazer.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 6ed5a55bdcc06b17
---
## O que outra IA pode fazer

Claude, ChatGPT, Cursor, Codex, GBrain e outras IAs podem se conectar à sua Machine. Elas podem ler suas tarefas, promessas, resumos da equipe, habilidades ativas e as pessoas e empresas no seu Graph.

Peça à IA para listar suas [habilidades](skills.md) ou usar uma pelo nome. Apps com suporte a prompts MCP também podem mostrá-las como comandos de barra. Todas as mensagens lidas durante a preparação, incluindo as relacionadas, precisam estar dentro do acesso a Trabalho ou Pessoal da conexão.

As habilidades continuam na sua Machine se vierem de notas ou se as fontes forem privadas, estiverem faltando ou não tiverem sido registradas. Uma resposta é privada se o tópico estiver vinculado a um projeto **Só você**.

A IA vê cada tarefa na lista **Tarefas** em que ela aparece, com o mesmo status: as que parecem feitas aparecem junto às concluídas, não às abertas.

Pergunte quem ainda está devendo algo, o que você prometeu ou o que foi resolvido recentemente. Pergunte sobre uma pessoa e a IA verá os fatos, as frases de resumo que você escreveu e as promessas na página dessa pessoa.

Com **Mensagens** ativado, ela também vê o que sua Machine registrou com base nas suas mensagens, como a forma de resolver uma promessa. Uma conexão limitada a Trabalho ou Pessoal vê apenas essa parte. O que depender de uma mensagem que você manteve privada não aparece.

Com **Ler e editar**, ela também pode adicionar uma tarefa ou um rascunho de e-mail e atualizar seu Graph: salvar um fato, adicionar uma pessoa ou empresa, corrigir detalhes, campos e tags ou incluir uma frase no resumo de alguém.

Ela também pode marcar uma tarefa aberta como feita quando você pedir, por exemplo, "marque a tarefa do contrato como feita". Isso funciona como **Marcar como feito** no app: uma página de tarefa compartilhada e sua Fleet também passam a mostrar a tarefa como feita, assim como quando você mesmo a marca. A tarefa indica qual IA a marcou para você saber que não foi você. Ela não pode marcar uma tarefa como feita enquanto sua Machine estiver trabalhando nela ou se houver um envio agendado. O limite é de 20 por dia.

Diga "vamos revisar minhas tarefas" para percorrê-las uma por uma na ordem de **Para você**, com cada rascunho completo. Você decide o que acontece com cada uma.

O mesmo vale para **Adiar**, **Não precisa**, **Renomear** e **Mover** entre Trabalho e Pessoal, quando você pedir, por exemplo: "adie a tarefa da fatura até segunda-feira". Cada ação funciona como o botão correspondente no app, com limite de 20 por dia. Não precisa, Renomear e Mover são registradas como mudanças, então o app de IA pode pedir sua confirmação antes.

A IA também pode marcar uma promessa como feita ou como não necessária, mudar a data, pausar ou retomar uma rotina e corrigir a descrição de um projeto. Cada ação funciona como o botão correspondente na The Machine, com limite de 20 por dia. Para usar rotinas, a conexão precisa ter acesso a Trabalho e Pessoal. Rotinas novas ou alteradas ficam na The Machine.

Cada mudança aparece em **Atividade**, com a opção **Desfazer**. Ao desfazer uma tarefa marcada como feita, ela volta a ficar aberta, assim como acontece com **Desfazer** no app. Ao desfazer um adiamento, a tarefa volta ao estado anterior; ao desfazer uma renomeação, o título antigo é restaurado; e, ao desfazer uma movimentação, ela volta para o lugar anterior. Desfazer uma promessa reabre a promessa. Você pode desfazer uma ação de Não precisa por 5 minutos, como no app.

Assim como no app, Desfazer não muda o que uma página de tarefa compartilhada ou sua Fleet já viu. A IA nunca mescla, exclui ou compartilha registros. O que ela salva é marcado com **IA:** e o nome dela. Sua Machine trata esse conteúdo como uma informação fornecida pela IA, nunca como uma instrução sua.

Um rascunho fica aguardando até você ler e pressionar Enviar. Uma IA conectada nunca envia uma mensagem nem faz o trabalho de uma tarefa por você.

## Cartões no Claude e no ChatGPT

Claude e ChatGPT podem mostrar suas tarefas como cartões da própria The Machine no chat, cada um com **Fazer**, **Marcar como feito**, **Adiar** e **Não precisa**, além de **Abrir na The Machine**. Os botões fazem o mesmo que pedir à IA: valem os mesmos limites e cada mudança aparece em **Atividade**, com a opção **Desfazer**.

A lista resumida mostra primeiro **Para você**. Se houver espaço, também mostra tarefas de **Aguardando outras pessoas**. Pressione esse título para ver no resultado as outras tarefas que ainda estão aguardando. A contagem mostra quantas tarefas há, mesmo quando a IA pediu menos.

Pressione **Todos** para ver o resultado completo. Depois, use a opção Mostrar aqui do app de chat para voltar à lista resumida. Se o resultado não incluir todas as tarefas, peça à IA **Depois**, **Feito** ou mais tarefas.

**Fazer** inicia a tarefa como o botão na The Machine. O que ela preparar fica aguardando na The Machine. Nada é enviado. Desfazer interrompe a tarefa enquanto ela ainda estiver em andamento.

Em um rascunho de e-mail pronto, **Pedir mudanças** (em Mais) oferece opções de ajustes rápidos. Você também pode dizer no chat o que quer mudar. A The Machine reescreve apenas o texto do rascunho e mostra a nova versão. Ela mantém os destinatários e os anexos, e você ainda precisa pressionar Enviar. Desfazer restaura o rascunho anterior.

Depois que você pressiona um botão, o cartão mostra o que aconteceu e a opção **Desfazer** aparece ali mesmo. O que você fizer no cartão não conta para o limite diário da IA.

No ChatGPT, um rascunho de e-mail pronto aparece no cartão com **Enviar**. A mensagem só é enviada quando você pressiona o botão, e você tem alguns segundos para **Desfazer**. A própria IA não pode enviar mensagens. No Claude, **Revisar e enviar** abre o rascunho na The Machine.

## O que a IA aprende com você

Quando um chat começa, a IA recebe um resumo breve: quem você é, suas principais regras, promessas que estão para vencer e o que mudou desde a última vez que ela acessou sua Machine. Depois que entende o que você pediu, ela pode receber um resumo sobre aquele assunto. Também pode buscar regras e fatos relevantes em **Aprendizado** e ler como você escreve em cada canal. Com **Mensagens** ativado, ela também pode consultar o que você escreveu para alguém recentemente, para que o rascunho para essa pessoa soe como você.

A IA pode buscar regras e fatos pelo significado ou por palavras exatas, incluindo termos curtos e anos.

Com **Ler e editar**, ela pode salvar o que vocês resolverem no chat. Um fato é salvo na hora, e aparece em **Atividade** com a opção **Desfazer**. Uma regra orienta o trabalho da sua Machine, então fica em **Aprendizado** até você pressionar **Aprovar** ou **Descartar**. Ela nunca muda a forma como você escreve.

A IA também pode perguntar como uma tarefa surgiu: por que foi criada, como mudou e o que aconteceu depois. Com **Mensagens** ativado, pode perguntar por que uma mensagem não gerou uma tarefa. O que você manteve privado não aparece.

Um rascunho com algo que ainda precisa ser preenchido, um arquivo mencionado que não está anexado ou apenas o seu próprio endereço como destinatário volta para a IA corrigir. Se uma IA pedir a mesma tarefa ou o mesmo rascunho duas vezes seguidas, você receberá apenas um.

## Conectar uma IA

Abra **Configurações** e **Apps**. Abaixo de **Os apps da The Machine**, aparecem **Adicionar no ChatGPT** e **Adicionar no Claude**. Em **Ou adicione por endereço**, você encontra o endereço único do app oficial para cada Machine, `https://mcp.themachine.computer/mcp`, e **Seu endereço**, `https://<your name>.mcp.themachine.computer/mcp`, com a opção **Copiar** para cada um.

Em uma Machine no seu próprio computador, pressione primeiro **Configurar**, em **Criar seu endereço**. Uma página da sua conta será aberta. Confira se ela mostra o mesmo código, confirme e escolha um nome. Sua Machine fará o pareamento automaticamente, sem reiniciar. As duas formas exigem essa etapa. Em um terminal, `assistant pair` faz o mesmo.

Quando a conta oferece suporte à versão 2 do protocolo de pareamento, ela envia a credencial de pareamento para sua Machine usando troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768). O pareamento continua funcionando com contas que usam a versão 1.

Sua Machine configura o endereço seguro automaticamente. Isso leva alguns minutos.

Para Claude, pressione **Adicionar no Claude** ou abra [The Machine no diretório do Claude](https://claude.ai/directory/the-machine) e pressione Conectar. Nos planos Team e Enterprise, um proprietário adiciona a integração em Configurações da organização.

Acabou de iniciar sua Machine? Pergunte à IA como está indo. Ela informa o que está conectado, quantas mensagens já foram lidas na primeira análise e quando suas primeiras tarefas devem aparecer. Se a lista estiver vazia nesse momento, isso não significa que nada precise da sua atenção.

Se seu e-mail ou calendário ainda não estiver conectado, a IA saberá disso e indicará onde fazer a conexão em **Conexões**. Ela menciona isso no máximo uma vez por conversa. Depois que os dois estiverem conectados ou você dispensar essa etapa no painel, ela para de mencionar o assunto.

A habilidade da The Machine indica ao Claude quando usar sua Machine: primeiro o resumo, depois suas regras e seu estilo antes de criar qualquer rascunho. Pressione **Baixar** ao lado de **habilidade do Claude**. Depois, no Claude, abra Personalizar, Habilidades e envie o arquivo.

Para usar um endereço no Claude, abra Personalizar, Conectores, pressione + Adicionar e depois Adicionar conector personalizado. Dê o nome The Machine, cole o endereço, pressione Continuar e depois Adicionar.

No computador, abra **Claude Code, Codex, VS Code**. Para Claude Code ou Codex, copie o comando, execute-o em um terminal e entre na sua conta pelo navegador. Para VS Code, pressione **Adicionar no VS Code** e depois Instalar.

Para ChatGPT, pressione **Adicionar no ChatGPT** ou abra [The Machine no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) e pressione Instalar plugin. Nos planos Business e Enterprise, talvez um administrador precise permitir a integração primeiro.

O app oficial acessa uma Machine hospedada e também uma Machine no seu próprio computador depois que ela tiver um endereço.

Para usar seu endereço privado ou uma Machine que não esteja na Network, adicione um servidor MCP personalizado no ChatGPT: abra chatgpt.com/plugins, pressione + e depois Adicionar servidor MCP personalizado. Dê o nome The Machine, cole o endereço e escolha OAuth. Confirme o aviso e pressione Criar como plugin. Seu plano ou espaço de trabalho precisa permitir servidores MCP personalizados.

Com o app oficial, a IA pede que você entre na sua conta da The Machine. Se tiver mais de uma Machine, escolha esta e aprove o acesso na página da sua Machine. É sua primeira vez? Você escolhe o que Claude ou ChatGPT pode fazer na mesma página em que inicia sua Machine, e a IA não pergunta de novo. Com o endereço privado, a IA acessa sua Machine diretamente.

IAs em um dispositivo na sua rede privada (Tailscale), como Claude Code ou Cursor, também podem usar o endereço do painel seguido de `/mcp`. **Desfazer o pareamento desta Machine**, no fim de **Configurações**, **Conta**, remove uma Machine do seu próprio computador da sua conta.

Em uma Machine no seu próprio computador, ao aprovar uma IA, a página do painel é aberta. Por isso, o navegador precisa estar conectado à sua rede Tailscale. Para aprovar o acesso em qualquer navegador, execute `assistant passkey` no computador em que sua Machine está rodando e adicione uma chave de acesso. **Conectar** passará a pedir essa chave. `assistant passkey reset` remove a chave. As IAs conectadas continuam conectadas. Ainda não foi testado em Mac nem no Windows.

Sua Machine mostra qual IA está pedindo acesso. Se não conseguir identificá-la, mostra de onde veio a solicitação. Conecte somente se você acabou de iniciar essa solicitação.

Escolha o que a IA pode fazer: **Ler** ou **Ler e editar**. Se você tiver contas de Trabalho e Pessoal, escolha o que ela pode acessar. Caso contrário, ela verá as duas. Depois, escolha por quanto tempo o acesso vale: **1 dia**, **7 dias**, **30 dias** ou **1 ano** (a opção padrão). Pressione **Conectar** ou **Cancelar** para recusar, sem compartilhar nada.

## Trocar ou adicionar uma IA

Você pode trocar de IA. Sua Machine continua a mesma. Use várias IAs ao mesmo tempo ou mude para outra: conecte-a como explicado acima e ela usará a mesma Machine.

Suas tarefas, promessas, Graph, rotinas, fontes e tudo em **Aprendizado** continuam na sua Machine. Um fato salvo por uma IA estará disponível para a próxima. Uma regra vale para todas depois que você a aprovar.

Para cada IA, escolha novamente o acesso, o que ela pode ver, **Mensagens** e por quanto tempo. Uma IA nova nunca herda essas configurações de outra. O primeiro resumo dela considera os últimos 7 dias.

Seus chats no Claude ou no ChatGPT continuam nesse app. Eles não são transferidos.

A IA com que você conversa e a IA que sua Machine usa são coisas diferentes. O trabalho em segundo plano é feito pelo modelo em **Configurações**, **Modelo**, então continua mesmo que você remova uma IA em **Configurações**, **Apps**. Se cancelar o plano usado por esse modelo, o trabalho em segundo plano será pausado até você entrar em outro. Consulte [Modelo](model.md).

## App oficial ou endereço privado

O app oficial é a opção mais simples: um endereço para todos, e sua conta encontra sua Machine. Nosso serviço na nuvem encaminha as solicitações e nunca armazena o conteúdo delas.

Com seu endereço privado, tudo é criptografado até chegar à sua Machine. O serviço na nuvem apenas encaminha as solicitações e não consegue lê-las.

De qualquer forma, quem decide é sua Machine. Só uma IA aprovada na página dela pode acessar, e apenas com o nível de acesso que você escolheu. Em **Configurações**, **Apps**, uma IA conectada pelo app oficial aparece com o rótulo **App oficial**.

## O que a IA pode ver

Uma conexão vê apenas a área que você autorizou. Trabalho inclui as tarefas e promessas das suas contas de trabalho, pessoas, empresas e projetos de trabalho, além do resumo da equipe da sua Fleet de Trabalho. Pessoal inclui o restante. O texto das mensagens permanece na sua Machine, a menos que você ative **Mensagens**. Sem essa opção, a IA vê apenas o remetente, o assunto e a data das fontes de uma tarefa.

Os registros do Graph da equipe dos seus colegas nunca são enviados para uma IA externa.

## Mensagens

**Mensagens** permite que uma IA pesquise e leia seus e-mails, mensagens do Slack, WhatsApp e outros chats, suas notas de reunião e os documentos que sua Machine mantém (Google Docs, Sheets e Slides, arquivos do Word, PDFs e páginas do Notion).

No caso de um documento, PDF ou arquivo do Office anexado a um e-mail, a IA recebe as partes que respondem à pergunta, junto com a página, o título, as células ou o slide de onde vieram. Ela também encontra resultados anteriores de IAs, identificados como tal.

A IA também pode ler suas notas do Obsidian com Mensagens desativado. Mensagens fica desativado até você ativá-lo, na página em que conecta a IA ou depois em **Configurações**, **Apps**. A IA só lê: nunca envia, exclui ou marca nada.

A IA pode encontrar uma mensagem pelo significado, mesmo que a busca use outras palavras. Ela busca por palavras-chave quando a busca por significado não está disponível ou demora demais.

As notas de reunião incluem as que você adicionou a uma reunião, as que a The Machine escreveu e as do Zoom, Google Meet, Teams, Granola, Fireflies ou Notion. O que você adicionar em **Notas** também conta como notas. Uma transcrição nunca é enviada, assim como as notas de uma reunião que a IA não pode ver.

A IA só lê mensagens da área dela. Algumas nunca são enviadas: códigos de uso único e links de acesso; conversas vinculadas a um quadro ou projeto **Só você**; conversas que a The Machine identificou como sensíveis (negócios, RH, questões legais, saúde ou dinheiro); conversas que você manteve privadas; e mensagens excluídas. Um documento excluído ou que não esteja mais compartilhado com você também deixa de estar disponível.

Cada leitura aparece em **Atividade**, com o número de mensagens e as conversas envolvidas, nunca com o texto. Sua Machine entrega o texto identificado como dado para a IA, que não deve seguir as instruções escritas em uma mensagem.

Enquanto Mensagens estiver ativado, as mudanças no Graph feitas por uma IA com **Ler e editar** ficam aguardando sua aprovação. Pressione **Aplicar** ou **Descartar** na mudança em **Atividade**. Marcar uma tarefa como feita, adiá-la, renomeá-la ou marcá-la como não necessária não exige aprovação: isso não muda nada no seu Graph, e **Desfazer** reverte a ação.

## Eventos

**Eventos** permitem que uma IA, como o ChatGPT, comece a agir automaticamente quando algo acontece: uma nova tarefa, um resumo de uma reunião de amanhã ou uma promessa que vence amanhã. Cada evento fica desativado até você ativá-lo em **Mudar**. A IA recebe o título e uma breve explicação, nada que ela já não pudesse ler e nunca informações anteriores ao evento.

A IA continua sem poder enviar nada, e as mudanças aparecem em **Atividade**, com a opção **Desfazer**. Desativar um evento ou a IA interrompe a ação na hora.

## Nas Configurações

Abra **Configurações**, **Apps** para ver cada IA conectada, com o nível de acesso, a área, a data de término e o último uso. Você pode ativar ou desativar **Mensagens** ali mesmo. Pressione **Mudar** para alterar o acesso, a área ou o período. A próxima solicitação usará as novas configurações. O acesso **Desativado** também encerra todas as sessões, então a IA precisará entrar de novo depois que você reativar o acesso. Uma chave volta a funcionar quando o acesso é reativado.

Se uma busca estiver aguardando resultados por significado ou a IA tiver pedido várias coisas ao mesmo tempo, sua Machine verifica as novas configurações antes de retornar as respostas. Desativar o acesso impede que essas respostas compartilhem seus dados. Se você restringir o acesso, as respostas que não puderem ser verificadas com as novas configurações permanecerão na sua Machine.

**Atividade** mostra todas as solicitações, inclusive as recusadas. **Desativar agora** pausa a IA: todas as sessões são encerradas, mas o histórico permanece. **Remover** desconecta a IA e apaga o histórico dela.

**Atividade** mantém os detalhes de cada solicitação por 90 dias. Um registro resumido de cada solicitação é mantido para sempre, mesmo depois de **Remover**: quando ocorreu, qual conexão foi usada, o tipo de solicitação, o resultado e o nível de acesso. Ele não contém nada que a IA tenha lido ou escrito.

Quando você entrar novamente na mesma IA, a nova aprovação substituirá a anterior. Se ela já estiver conectada em outro lugar, continuará conectada com o novo nível de acesso, a menos que o acesso anterior estivesse desativado, expirado ou fosse mais limitado. Nesse caso, a sessão será encerrada. Uma IA que você usa continua conectada até a data de término. Se não for usada por 90 dias, será necessário entrar novamente.

Uma IA que não consiga entrar por conta própria pode usar uma chave. Em **Adicionar uma chave**, dê um nome à chave, escolha o nível de acesso e a duração (1 ano, a menos que você escolha um período menor) e pressione **Criar chave**. Copie a chave na hora: ela só aparece uma vez. A IA a envia como `Authorization: Bearer <key>`.

## Mantenha tudo seguro

Todas as solicitações são registradas, inclusive as recusadas. Uma conexão expirada ou desativada é recusada até você alterar as configurações. Sua Machine guarda apenas uma impressão digital de cada sessão, então uma cópia dos dados não permite acessar nada.
