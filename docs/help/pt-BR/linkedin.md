---
title: LinkedIn
area: connections
summary: Suas mensagens do LinkedIn, lidas no navegador da sua Machine, com sua sessão iniciada. As respostas só são enviadas depois que você aprova.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 43ca56f62af73100
---
## O que ela lê

Suas mensagens do LinkedIn. Ela as lê de vez em quando, durante o dia, no navegador da sua Machine, com sua sessão iniciada. Ela não marca nenhuma como lida. Mensagens de conversas arquivadas e solicitações de mensagem também chegam, mas o spam fica de fora.

Se sua Machine receber uma mensagem do LinkedIn primeiro pelas [Notificações do Android](android.md), ela poderá verificar o LinkedIn mais cedo durante o dia. Ela faz no máximo uma verificação extra a cada cinco minutos por conexão. Se o navegador estiver ocupado, ela tenta de novo em seguida. A mensagem completa substitui a prévia na [Caixa de entrada](inbox.md).

Na [Caixa de entrada](inbox.md), **Lida** indica a última mensagem que o LinkedIn informa como lida. A Machine só usa confirmações que o LinkedIn fornece durante a sincronização normal. Se o LinkedIn não compartilhar uma confirmação, o indicador **Lida** não aparece.

## Cargos e empresas

Ela também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, com base na sua lista de Conexões. Ela não abre os perfis dessas pessoas nem adiciona novas pessoas. Quando o cargo ou a empresa de alguém muda, isso aparece na linha do tempo, por exemplo: "Agora é Head of Sales na Acme, era Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. Ela encontra a pessoa pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que o nome completo pertença a uma única pessoa no seu Graph. A página dessa pessoa também mostra há quanto tempo vocês estão conectados.

A leitura é bem lenta: uma página por vez, com alguns minutos de intervalo, algumas dezenas de páginas por dia e somente durante o dia. Cerca de 3.000 conexões levam aproximadamente quatro dias. Se o LinkedIn bloquear o acesso, ela para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) ou uma mensagem que você aprova em uma tarefa. A resposta começa quando você pressiona **Enviar**, tanto na Caixa de entrada quanto em uma tarefa, e as respostas são enviadas em ordem pelo navegador da sua Machine com a sessão iniciada. As respostas podem reutilizar uma aba em segundo plano enquanto sua Machine lê mensagens mais antigas. Se o LinkedIn não confirmar uma resposta, sua Machine verifica se ela foi enviada, sem enviá-la novamente.

Quando um rascunho é endereçado a um perfil, a prévia do envio inclui um link para o nome de usuário público do destinatário ou mostra **Perfil do LinkedIn** se o nome de usuário for desconhecido.

As boas-vindas do LinkedIn abaixo seguem o próprio cronograma depois que você aprova as mensagens.

O LinkedIn não oferece uma forma oficial de fazer isso. Ler mensagens e enviar ocasionalmente uma mensagem que você aprovou dificilmente causará problemas. Envios em massa ou automatizados podem bloquear uma conta.

As reações aparecem na mensagem correspondente. Passe o cursor sobre uma mensagem ou mantenha-a pressionada para reagir pela sua conta do LinkedIn conectada. Selecione o mesmo emoji novamente para removê-lo.

## Boas-vindas do LinkedIn

A predefinição **Dar boas-vindas a novos cadastros** em **Sequências do LinkedIn** dá boas-vindas às pessoas adicionadas por uma conexão sua, como uma etapa de cadastro no Zapier: uma solicitação de conexão com uma nota, seguida de uma mensagem 2 horas depois que a pessoa aceitar e outra 3 dias depois.

Use **Dar boas-vindas a novos cadastros** em **Sequências do LinkedIn** para configurar esse recurso. Se as sequências estiverem desativadas, use as boas-vindas independentes:

1. No cartão do LinkedIn em **Conexões**, abra **Boas-vindas do LinkedIn** e pressione **Configurar**.
2. Escreva a nota e as duas mensagens. Coloque `first_name` entre chaves em qualquer uma das três caixas para inserir o primeiro nome da pessoa. O contador da nota estima o tamanho com um primeiro nome longo.
3. Defina o limite diário de convites. Em **Adiciona pessoas**, escolha a chave que adiciona pessoas. Se você não tiver uma chave Read & edit, siga **Adicionar uma chave** em **Configurações**, **Apps**.
4. Pressione **Aprove e ative**.

A partir daí, ela envia as mensagens automaticamente durante seu horário de trabalho. Ela pula as pessoas com quem você já está conectado ou para quem já enviou um convite e para de enviar para alguém quando essa pessoa escreve para você ou quando o nome no perfil é diferente. Cada convite e mensagem aparece em Atividade.

Se você alterar uma mensagem, o envio será pausado até você aprová-la novamente. Ela também pausa se houver algum problema ou se o LinkedIn desconectar sua Machine ou pedir uma verificação de segurança. Nesse caso, **Boas-vindas do LinkedIn** no cartão informa que precisa da sua atenção e explica o motivo. As opções **Pausar** e **Parar** também estão disponíveis.

A chave inicia o envio para alguém com a ferramenta `start_linkedin_welcome`, passando `name` e `linkedin_url`.

## Sequências do LinkedIn

As sequências do LinkedIn ficam disponíveis quando você conecta o LinkedIn. Cada nova sequência fica desativada até você aprová-la. Se você já configurou as boas-vindas, elas mantêm as mensagens, as pessoas e a aprovação.

No cartão do LinkedIn em **Conexões**, abra **Sequências do LinkedIn**. Quando está fechado, mostra quantas sequências estão ativas ou pausadas e quando será o próximo envio. Ele abre automaticamente quando uma sequência precisa da sua atenção. Caso contrário, permanece como você deixou.

Pressione **Nova sequência** e escolha uma das três opções:

- **Enviar mensagem para conexões existentes (2 mensagens)**: uma mensagem e outra depois.
- **Conectar ou enviar mensagem, agradecer quando aceitarem**: uma etapa **Mensagem ou convite** e um agradecimento até uma hora depois que a pessoa aceitar.
- **Dar boas-vindas a novos cadastros**: as boas-vindas do LinkedIn.

Cada etapa é um convite, uma solicitação de conexão com uma nota opcional ou uma mensagem. Uma etapa **Mensagem ou convite** tem um único texto: ele é enviado como mensagem para alguém com quem você já está conectado e como nota da solicitação de conexão para qualquer outra pessoa. Por isso, o contador abaixo mostra o espaço disponível para a nota. A escolha é feita no momento do envio: quem se conectar com você enquanto estiver esperando receberá a mensagem.

Uma etapa definida para acontecer depois que a pessoa aceitar vem logo após a aceitação. Cada outra etapa pode ser enviada para qualquer pessoa, somente para conexões ou somente para quem não está conectado, imediatamente ou alguns minutos, horas ou dias depois da etapa anterior ou depois que a pessoa aceitar. Adicione, remova e reordene as etapas.

Coloque `first_name`, `name`, `company` ou `personal_line` entre chaves para preencher esses campos. Se não houver um valor conhecido para alguém, essa pessoa será ignorada, e o motivo aparecerá na lista.

Pressione **Aprove e ative**. A sequência é salva primeiro. Se algo impedir a ativação, a janela mostra o que precisa ser corrigido, no campo correspondente, e seus textos continuam salvos. O espaço reservado precisa estar entre chaves: `first_name` sem as chaves seria enviado como uma palavra, então não é aceito. Se você fechar a janela com alterações não salvas, será perguntado se quer continuar.

Se você alterar um texto ou uma etapa, a sequência será pausada até você aprová-la novamente.

Um limite acima do permitido para sua conta não será aceito. Primeiro, aumente o limite em **Limites** no cartão do LinkedIn.

Em **Pessoas**, pressione **Adicionar pessoas** e cole links de perfis do LinkedIn, um por linha, ou **Enviar um CSV** com um link, nome e empresa por linha. Você pode adicionar até 500 pessoas por vez. A lista mostra a etapa e o status de cada pessoa. **Parar** encerra a sequência de uma pessoa; **Remover** a tira da lista.

A lista informa quando uma etapa foi ignorada porque a condição não se aplicava, como "Etapa 1 ignorada: não está conectado": nada foi enviado nessa etapa. Se os textos de alguém precisarem de uma linha personalizada e ela não tiver sido adicionada, a mensagem **Sem linha personalizada: adicione uma para enviar** aparece imediatamente.

A sequência de uma pessoa para quando ela escreve para você, quando já recebeu um convite, quando o perfil não é encontrado, quando o nome no perfil é diferente ou quando você pressiona **Parar**.

Uma versão curta do primeiro nome conta como o mesmo nome, como Alex para Alexander ou Bob para Robert. As mensagens usam o nome com que a pessoa foi adicionada. Se a sequência de alguém parar porque o nome no perfil é diferente, adicione a pessoa novamente usando o nome que aparece no perfil. A sequência continua de onde parou, sem reenviar nada que já tenha sido enviado.

### Uma linha personalizada

Coloque `personal_line` entre chaves em uma nota de convite ou mensagem para dizer algo diferente a cada pessoa. A janela mostra abaixo da nota quantos caracteres ainda cabem.

Quem adiciona a pessoa escreve a linha: você, em um CSV com o cabeçalho `link,name,company,personal_line`, ou uma chave, junto com cada pessoa. Você aprova os textos em volta dela uma vez. A linha em si é enviada como foi escrita, sem uma aprovação separada.

**Pessoas** mostra as mensagens de cada pessoa como serão enviadas, com a linha em negrito: primeiro, quem precisa de uma linha; depois, quem vem em seguida. Mais abaixo, pressione **Mostrar mensagens**. **Editar linha** altera a linha até que ela seja enviada, e a sequência continua. **Parar** encerra a sequência dessa pessoa. Quem não tiver uma linha será ignorado. Pressione **Escrever linha** para continuar. A Atividade mostra o que foi enviado.

A linha deve ser um texto simples em uma única linha, com até 300 caracteres e sem espaços reservados ou links. Em uma nota de convite, ela precisa caber nos 200 caracteres permitidos pelo LinkedIn junto com o restante do texto. Isso é verificado quando você a adiciona.

### Limites e horários de envio

Os **Limites** na lista de sequências valem para toda a sua conta do LinkedIn, em todas as sequências. As respostas da Caixa de entrada também contam para esses limites:

- Solicitações de conexão: 20 por dia, 5 por hora
- Mensagens: 50 por dia, 10 por hora

Cada sequência também tem um limite diário e por hora para novas pessoas, que nunca pode ultrapassar o limite da conta.

A sequência envia mensagens durante o horário de envio, que corresponde ao seu horário de trabalho, a menos que você escolha outro. Os envios são distribuídos ao longo desse período para que nunca ocorram em rajadas. Uma etapa definida para acontecer imediatamente também espera esse horário: fora dele, aparece "Envia às 09:00" para a pessoa. Se um limite for atingido, aparece "Aguardando o limite por hora" ou "Aguardando o limite de amanhã". Nada é descartado. Cada sequência mostra o próximo envio planejado.

### Adicionar pessoas com sua chave de API

O Zapier, o Make ou seu próprio script pode adicionar pessoas com uma chave Read & edit. Na sequência, em **Quem pode adicionar pessoas**, pressione **Nova chave**. Isso cria uma chave Read & edit com o nome da sequência, válida por um ano, e a marca. Copie a chave imediatamente: ela só aparece uma vez. Salve ou aprove novamente se a sequência estiver ativa. Uma chave criada em **Configurações**, **Apps** também aparece na mesma lista. Em seguida, envie uma solicitação por pessoa:

- `POST` para o endereço `/mcp` da sua Machine, com o cabeçalho `Authorization: Bearer` e sua chave, e `Content-Type: application/json`.
- O corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` são opcionais. Não inclua `personal_line` quando os textos não o usarem. Quando usarem, quem não tiver um será ignorado, e a resposta informará isso.
- Adicionar alguém duas vezes não muda nada, nem mesmo a linha personalizada.
- Uma chave pode adicionar até 500 pessoas por dia. Quem já estiver na sequência não conta. Depois desse limite, a resposta informa quando será possível adicionar mais pessoas.

`list_linkedin_sequences` mostra os nomes das suas sequências e `needs_personal_line` mostra os nomes das pessoas em uma sequência cujos textos usam esse campo. Uma IA conectada no Ask pode usar as mesmas duas ferramentas. As IAs conectadas com Read & edit, como ChatGPT ou Claude, também aparecem em **Quem pode adicionar pessoas**. Quando marcadas, podem adicionar pessoas da mesma forma.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha LinkedIn.
2. Escolha **Trabalho** (com a empresa correspondente) ou **Pessoal** e pressione **Conectar**.
3. Pressione **Entrar no LinkedIn** e entre pelo navegador da sua Machine. A conexão é feita automaticamente quando você entra.

Em uma Machine hospedada, a página de configuração em app.themachine.computer/setup também funciona: acesse **Mais fontes**, abra LinkedIn, entre quando solicitado e pressione **Conectar**. No seu próprio computador, `assistant connect linkedin` faz o mesmo no terminal.

Uma segunda conta do LinkedIn usa um navegador próprio. Se o LinkedIn desconectar sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Se o LinkedIn pedir um código

Na primeira vez que sua Machine entrar, o LinkedIn costuma enviar um código por e-mail. Digite-o na janela de entrada, em **Código**, e pressione **Entrar**. A página permanece aberta enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e pressione **Tentar de novo**. Se o LinkedIn mostrar uma verificação de robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, abra o LinkedIn, pressione **Detalhes** e depois **Desconectar**. A leitura para. O que já foi importado permanece.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do LinkedIn na página de configuração.

## Desconectar sua sessão no LinkedIn

No LinkedIn, abra Settings, Sign in and security, Where you're signed in e encerre a sessão do navegador da sua Machine.
