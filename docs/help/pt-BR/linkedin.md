---
title: LinkedIn
area: connections
summary: Mensagens do LinkedIn, lidas no navegador da sua Machine com a sessão iniciada. As respostas só são enviadas depois da sua aprovação.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: da88eff9942fa35b
---
## O que ela lê

Suas mensagens do LinkedIn. Ela as lê de vez em quando, durante o dia, no navegador da sua Machine com a sessão iniciada na sua conta. Ela não marca nada como lido. Também entram conversas arquivadas e solicitações de mensagem; spam fica de fora.

Na [Caixa de entrada](inbox.md), **Lida** indica a última mensagem que o LinkedIn informa como lida. A Machine só usa confirmações que o LinkedIn fornece durante a sincronização habitual. Se o LinkedIn não compartilhar uma confirmação, o marcador **Lida** não aparece.

## Cargos e empresas

Ela também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, usando sua lista de Conexões. Ela não abre os perfis nem adiciona pessoas. Quando o cargo ou a empresa de alguém muda, isso aparece na linha do tempo da pessoa, por exemplo: "Agora é Head of Sales na Acme, antes era Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. Ela encontra a pessoa pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que o nome completo pertença a uma única pessoa no seu Graph. A página da pessoa também mostra há quanto tempo vocês estão conectados.

Ela lê bem devagar: uma página por vez, com alguns minutos de intervalo, algumas dezenas de páginas por dia e só durante o dia. Cerca de 3.000 conexões levam uns quatro dias. Se o LinkedIn bloquear o acesso, ela para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) ou uma mensagem que você aprova em uma tarefa. A resposta começa a ser enviada quando você pressiona **Enviar**, seja na Caixa de entrada ou em uma tarefa, e as respostas são enviadas em ordem pelo navegador da sua Machine com a sessão iniciada. As respostas podem reutilizar uma aba em segundo plano enquanto sua Machine lê mensagens mais antigas. Se o LinkedIn não confirmar uma resposta, sua Machine verifica se ela foi enviada, sem enviá-la de novo.

Quando um rascunho é endereçado a um perfil, a prévia do envio inclui um link para o identificador público do destinatário ou mostra **Perfil do LinkedIn** se o identificador for desconhecido.

A mensagem de boas-vindas do LinkedIn abaixo segue sua própria programação depois que você aprova os textos.

O LinkedIn não oferece uma forma oficial de fazer isso. É muito improvável que a leitura e o envio ocasional de uma mensagem aprovada por você causem problemas; envios em massa ou automatizados podem levar ao bloqueio da conta.

As reações aparecem na mensagem correspondente. Para reagir a uma mensagem, use o próprio LinkedIn. Esta conexão não pode enviar reações.

## Boas-vindas do LinkedIn

Ainda não está disponível em todas as Machines. Ela dá as boas-vindas às pessoas adicionadas por uma conexão sua, como uma etapa de cadastro no Zapier: um convite de conexão com uma nota, seguido de uma mensagem 2 horas depois que a pessoa aceita e outra 3 dias depois.

1. No cartão do LinkedIn em **Conexões**, pressione **Configurar**.
2. Escreva a nota e as duas mensagens. Coloque `first_name` entre chaves em qualquer uma das três caixas para inserir o primeiro nome da pessoa. O contador da nota estima o tamanho considerando um primeiro nome comprido.
3. Defina o limite diário de convites. Em **Adiciona pessoas**, escolha a chave que adiciona pessoas. Se você não tiver uma chave Read & edit, siga **Adicionar uma chave** até **Configurações**, **Apps**.
4. Pressione **Aprove e ative**.

A partir daí, ela envia as mensagens automaticamente durante seu horário de trabalho. Ela ignora pessoas com quem você já está conectado ou para quem já enviou um convite, e para de enviar mensagens para alguém quando essa pessoa escreve para você ou quando o perfil passa a mostrar outro nome. Cada convite e mensagem aparece em Atividade.

Se você alterar um texto, a sequência será pausada até você aprová-la novamente. Uma ação cuidadosa também pausa a sequência, assim como o LinkedIn desconectar sua Machine ou pedir uma verificação de segurança. O cartão informa o motivo. **Pausar** e **Parar** ficam no cartão.

A chave inicia a sequência para alguém com a ferramenta `start_linkedin_welcome`, fornecendo `name` e `linkedin_url`.

## Sequências do LinkedIn

Ainda não está disponível em todas as Machines. Quando estiver disponível, a mensagem de boas-vindas do LinkedIn acima se torna uma das suas sequências, com os textos, as pessoas e a aprovação que já estavam configurados. Uma sequência envia automaticamente a cada pessoa adicionada as etapas que você aprovou, respeitando os limites definidos.

No cartão do LinkedIn em **Conexões**, em **Sequências do LinkedIn**, pressione **Nova sequência**. Escolha um dos três modelos:

- **Enviar mensagem para conexões existentes (2 mensagens)**: uma mensagem, seguida de outra mais tarde.
- **Conectar ou enviar mensagem, agradecer quando aceitar**: uma mensagem se vocês já estiverem conectados; caso contrário, um convite de conexão com uma nota e uma mensagem de agradecimento até uma hora depois que a pessoa aceitar.
- **Dar boas-vindas a novos cadastros**: a mensagem de boas-vindas do LinkedIn.

Cada etapa pode ser um convite, uma solicitação de conexão com uma nota opcional ou uma mensagem. Ela pode ser enviada para qualquer pessoa, apenas para quem já está conectado ou apenas para quem ainda não está conectado. O envio pode ser imediato, alguns minutos, horas ou dias depois da etapa anterior ou depois que a pessoa aceitar. Adicione, remova e reordene as etapas. Coloque `first_name`, `name` ou `company` entre chaves para preencher esses dados. Se um dado não for conhecido, a pessoa será ignorada e o motivo aparecerá na lista.

Pressione **Aprove e ative**. Se você alterar um texto ou uma etapa, a sequência será pausada até você aprová-la novamente.

Em **Pessoas**, pressione **Adicionar pessoas** e cole links de perfis do LinkedIn, um por linha, ou pressione **Enviar um CSV** com um link, nome e empresa por linha. A lista mostra a etapa e o status de cada pessoa. **Parar** encerra a sequência de uma pessoa; **Remover** tira a pessoa da lista.

A sequência para de enviar mensagens para uma pessoa quando ela escreve para você, quando você já enviou um convite, quando o perfil não é encontrado ou quando você pressiona **Parar**.

### Limites e horários de envio

Os **Limites** da lista de Sequências valem para toda a sua conta do LinkedIn, em todas as sequências, e incluem as respostas enviadas pela Caixa de entrada:

- Solicitações de conexão: 20 por dia, 5 por hora
- Mensagens: 50 por dia, 10 por hora

Cada sequência também tem seu próprio limite diário e por hora de novas pessoas, que nunca pode ultrapassar os limites da conta.

A sequência envia mensagens durante os horários de envio definidos, que por padrão são seu horário de trabalho, mas você pode escolher outros. Os envios são distribuídos igualmente ao longo do período para evitar disparos em sequência. Uma etapa configurada para ser enviada imediatamente também espera por esse horário: fora dele, a pessoa verá "Envia às 09:00". Quando um limite é atingido, a pessoa verá "Aguardando o limite por hora" ou "Aguardando o limite de amanhã". Nenhuma mensagem é descartada. Cada sequência mostra o próximo envio planejado.

### Adicionar pessoas com sua chave de API

O Zapier, o Make ou seu próprio script podem adicionar pessoas com uma chave Read & edit. Crie uma em **Configurações**, **Apps**, marque a opção em **Adicionar pessoas com sua chave de API** na sequência e aprove novamente. Depois, envie uma solicitação por pessoa:

- `POST` para o endereço `/mcp` da sua Machine, com o cabeçalho `Authorization: Bearer` e sua chave, e `Content-Type: application/json`.
- O corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company"}}}`
- `name` e `company` são opcionais. Adicionar a mesma pessoa duas vezes não muda nada.

`list_linkedin_sequences` retorna os nomes das suas sequências. Uma IA conectada no Ask pode usar as mesmas duas ferramentas.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha LinkedIn.
2. Escolha **Trabalho** (com a empresa) ou **Pessoal** e pressione **Conectar**.
3. Pressione **Entrar no LinkedIn** e entre na sua conta no navegador da sua Machine. A conexão será feita automaticamente assim que você entrar.

Em uma Machine hospedada, você também pode usar a página de configuração em app.themachine.computer/setup: acesse **Mais fontes**, abra LinkedIn, entre na sua conta quando solicitado e pressione **Conectar**. No seu próprio computador, `assistant connect linkedin` faz o mesmo em um terminal.

Uma segunda conta do LinkedIn terá seu próprio navegador. Se o LinkedIn desconectar sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Se o LinkedIn pedir um código

Na primeira vez que sua Machine entrar na conta, o LinkedIn costuma enviar um código por e-mail. Digite-o na janela de entrada, em **Código**, e pressione **Entrar**. A página fica aberta enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e pressione **Tentar de novo**. Se o LinkedIn mostrar uma verificação de robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, escolha LinkedIn, pressione **Detalhes** e depois **Desconectar**. A leitura será interrompida. O que já foi importado continua lá.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado da conexão na página de configuração.

## Desconectar sua conta do LinkedIn

No LinkedIn, abra Configurações, Acesso e segurança, Onde você está conectado e encerre a sessão do navegador da sua Machine.
