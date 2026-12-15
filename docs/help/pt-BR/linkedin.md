---
title: LinkedIn
area: connections
summary: Suas mensagens do LinkedIn, lidas no navegador da sua Machine, conectado à sua conta. As respostas só são enviadas depois que você aprova.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 872f6de61a76c8b5
---
## O que ela lê

Suas mensagens do LinkedIn. A sua Machine lê as mensagens no próprio navegador, conectado à sua conta, de vez em quando durante o dia. Ela não marca nada como lido. As respostas em conversas arquivadas e as solicitações de mensagem também são recebidas. O spam fica de fora.

Na [Caixa de entrada](inbox.md), **Lida** indica a última mensagem que o LinkedIn informa como lida. A Machine usa apenas as confirmações que o LinkedIn fornece durante a sincronização normal. Se o LinkedIn não compartilhar uma confirmação, o indicador **Lida** não aparece.

## Cargos e empresas

A Machine também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, com base na sua lista de Conexões. Ela não abre os perfis nem adiciona pessoas. Quando o cargo ou a empresa de alguém muda, isso aparece na linha do tempo, por exemplo: "Agora é Head of Sales na Acme, antes era Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales at Acme" ou "VP Sales and Strategy", nunca de um slogan. A Machine identifica a pessoa pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que o nome completo pertença a uma única pessoa no seu Graph. A página dessa pessoa também mostra desde quando vocês estão conectados.

A leitura é bem lenta: uma página por vez, com minutos de intervalo, algumas dezenas de páginas por dia, só durante o dia. Cerca de 3.000 conexões levam uns quatro dias. Se o LinkedIn bloquear o acesso, a leitura para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) ou uma mensagem que você aprova em uma tarefa. A resposta começa quando você pressiona **Enviar**, seja na Caixa de entrada ou em uma tarefa, e as respostas são enviadas em ordem pelo navegador da sua Machine conectado à sua conta. Enquanto a sua Machine lê mensagens antigas, as respostas podem reutilizar uma aba em segundo plano. Se o LinkedIn não confirmar uma resposta, a sua Machine verifica se ela foi enviada sem enviá-la de novo.

Quando um rascunho é destinado a um perfil, a prévia de envio tem um link para o nome de usuário público do destinatário ou mostra **Perfil do LinkedIn** se o nome de usuário for desconhecido.

Depois que você aprova as mensagens, as boas-vindas do LinkedIn abaixo seguem o cronograma definido.

O LinkedIn não oferece uma forma oficial de fazer isso. É muito improvável que a leitura e o envio ocasional de uma mensagem aprovada por você causem problemas. O envio em massa ou automatizado pode bloquear uma conta.

As reações aparecem na mensagem correspondente. Use o próprio LinkedIn para reagir a uma mensagem. Esta conexão não pode enviar reações.

## Boas-vindas do LinkedIn

Ainda não está disponível em todas as Machines. Esse recurso dá as boas-vindas às pessoas adicionadas por uma das suas conexões, como uma etapa de cadastro no Zapier: envia uma solicitação de conexão com uma nota e, depois que a pessoa aceita, envia uma mensagem após 2 horas e outra 3 dias depois.

1. No cartão do LinkedIn em **Conexões**, abra **Boas-vindas do LinkedIn** e pressione **Configurar**.
2. Escreva a nota e as duas mensagens. Coloque `first_name` entre chaves em qualquer um dos três campos para inserir o primeiro nome da pessoa. O contador da nota calcula o tamanho estimado considerando um primeiro nome longo.
3. Defina o limite diário de convites. Em **Adiciona pessoas**, escolha a chave que adiciona pessoas. Se você não tiver uma chave de leitura e edição, siga as instruções de **Adicionar uma chave** em **Configurações**, **Apps**.
4. Pressione **Aprove e ative**.

Depois disso, as mensagens serão enviadas automaticamente durante seu horário de trabalho. O recurso ignora as pessoas com quem você já está conectado ou para quem já enviou um convite, e para de enviar mensagens para alguém quando essa pessoa escreve para você ou quando o perfil tem outro nome. Cada convite e mensagem aparece em Atividade.

Se você alterar uma mensagem, o recurso será pausado até você aprovar de novo. Ele também é pausado se você tomar cuidado, se o LinkedIn desconectar a sua Machine ou pedir uma verificação de segurança. Nesse caso, **Boas-vindas do LinkedIn** no cartão informa que precisa da sua atenção e o motivo. Você também pode **Pausar** ou **Parar** o recurso.

A chave inicia o recurso para alguém usando a ferramenta `start_linkedin_welcome`, com os valores `name` e `linkedin_url` dessa pessoa.

## Sequências do LinkedIn

Ainda não está disponível em todas as Machines. Quando disponível, as boas-vindas do LinkedIn acima passam a ser uma das suas sequências, mantendo as mensagens, as pessoas e as aprovações existentes. Uma sequência envia automaticamente para cada pessoa adicionada as etapas que você aprovou, dentro dos limites definidos.

No cartão do LinkedIn em **Conexões**, abra **Sequências do LinkedIn**. Quando está fechada, a seção mostra quantas sequências estão ativas ou pausadas e quando será o próximo envio. Ela abre automaticamente quando precisa da sua atenção. Caso contrário, permanece como você a deixou.

Pressione **Nova sequência** e escolha uma das três opções:

- **Enviar mensagem para conexões existentes (2 mensagens)**: envia uma mensagem e outra mais tarde.
- **Conectar ou enviar mensagem, agradecer quando aceitarem**: uma etapa de **Mensagem ou convite** e uma mensagem de agradecimento até uma hora depois que a pessoa aceitar.
- **Dar boas-vindas a novos cadastros**: as boas-vindas do LinkedIn.

Cada etapa é um convite, uma solicitação de conexão com uma nota opcional ou uma mensagem. Uma etapa de **Mensagem ou convite** tem um único texto: ele é enviado como mensagem para alguém com quem você está conectado e como nota da solicitação de conexão para qualquer outra pessoa. Por isso, o contador abaixo mostra o espaço disponível para a nota. A opção usada é decidida no momento do envio: quem se conectar com você enquanto espera receberá a mensagem.

Uma etapa definida para acontecer depois que a pessoa aceitar é enviada logo após a aceitação. Cada outra etapa pode ser enviada para qualquer pessoa, apenas para quem já está conectado ou apenas para quem ainda não está conectado, imediatamente ou alguns minutos, horas ou dias depois da etapa anterior ou da aceitação. Adicione, remova e reordene as etapas.

Coloque `first_name`, `name`, `company` ou `personal_line` entre chaves para preencher os dados correspondentes. Quem não tiver um valor conhecido para um deles será ignorado, e o motivo aparecerá na lista.

Pressione **Aprove e ative**. A sequência é salva primeiro. Se algo impedir a ativação, a janela mostra o que corrigir, no campo correspondente, e mantém as mensagens salvas. O marcador precisa estar entre chaves: se você escrever `first_name` sem as chaves, esse texto será enviado literalmente, por isso ele não é aceito. Se fechar a janela com alterações não salvas, você precisará confirmar antes.

Se você alterar uma mensagem ou etapa, a sequência será pausada até você aprovar de novo.

Não é possível definir um limite acima do permitido pela sua conta. Primeiro, aumente o limite em **Limites**, no cartão do LinkedIn.

Em **Pessoas**, pressione **Adicionar pessoas** e cole os links dos perfis do LinkedIn, um por linha, ou pressione **Enviar um CSV** com um link, nome e empresa por linha. Você pode adicionar até 500 pessoas por vez. A lista mostra a etapa e o status de cada pessoa. **Parar** encerra a sequência para uma pessoa. **Remover** tira a pessoa da lista.

A lista informa quando uma etapa foi ignorada porque a condição não se aplicava, por exemplo, "Etapa 1 ignorada: não está conectado". Nesse caso, nada foi enviado nessa etapa. Se alguém for adicionado sem uma linha personalizada necessária para as mensagens, verá **Sem linha personalizada: adicione uma para enviar** imediatamente.

A sequência para de enviar mensagens para alguém quando essa pessoa escreve para você, quando já recebeu um convite, quando o perfil não é encontrado, quando o perfil tem outro nome ou quando você pressiona **Parar**.

Uma forma abreviada do primeiro nome conta como o mesmo nome, como Alex para Alexander ou Bob para Robert. As mensagens usam o nome com que a pessoa foi adicionada. Se a sequência parar porque o perfil tem outro nome, adicione a pessoa de novo usando o nome que aparece no perfil. A sequência continua de onde parou, sem reenviar nada que já tenha sido enviado.

### Uma linha personalizada

Coloque `personal_line` entre chaves em uma nota de convite ou mensagem para escrever algo diferente para cada pessoa. A janela mostra abaixo da nota quantos caracteres ainda podem ser usados.

Quem adiciona a pessoa escreve a linha: você, em um CSV com o cabeçalho `link,name,company,personal_line`, ou uma chave, com cada pessoa. Você aprova uma vez as mensagens que acompanham a linha. A linha é enviada exatamente como foi escrita, sem precisar de uma aprovação separada.

Em **Pessoas**, as mensagens de cada pessoa aparecem como serão enviadas, com a linha em negrito. A lista mostra primeiro quem precisa de uma linha e depois quem será atendido. Mais abaixo, pressione **Mostrar mensagens**. **Editar linha** altera a linha até ela ser enviada, sem pausar a sequência. **Parar** encerra a sequência para essa pessoa. Quem não tiver uma linha será ignorado. Pressione **Escrever linha** para continuar. Atividade mostra o que foi enviado.

A linha deve ser um texto simples em uma única linha, com até 300 caracteres, sem marcadores nem links. Em uma nota de convite, ela precisa caber nos 200 caracteres permitidos pelo LinkedIn junto com o restante do texto. Isso é verificado quando você adiciona a linha.

### Limites e horários de envio

Os **Limites** na lista de Sequências valem para toda a sua conta do LinkedIn, em todas as sequências. As respostas enviadas pela Caixa de entrada também contam para esses limites:

- Solicitações de conexão: 20 por dia, 5 por hora
- Mensagens: 50 por dia, 10 por hora

Cada sequência também tem um limite diário e por hora para pessoas novas, que nunca pode ser maior que o limite da conta.

A sequência envia mensagens durante o horário de envio definido, que é seu horário de trabalho, a menos que você escolha outro. Os envios são distribuídos ao longo desse período para que nunca aconteçam em rajadas. Uma etapa definida para acontecer imediatamente também aguarda esse horário: fora dele, a pessoa verá "Envia às 09:00". Quando um limite é atingido, a pessoa verá "Aguardando o limite por hora" ou "Aguardando o limite de amanhã". Nada é descartado. Cada sequência mostra o próximo envio programado.

### Adicionar pessoas com sua chave de API

O Zapier, o Make ou um script seu pode adicionar pessoas usando uma chave de leitura e edição. Na sequência, em **Quem pode adicionar pessoas**, pressione **Nova chave**. Isso cria uma chave de leitura e edição com o nome da sequência, válida por um ano, e a seleciona. Copie a chave imediatamente: ela só aparece uma vez. Salve as alterações ou aprove a sequência de novo se ela estiver ativa. Uma chave criada em **Configurações**, **Apps** também aparece na mesma lista. Depois, envie uma solicitação por pessoa:

- `POST` para o endereço `/mcp` da sua Machine, com o cabeçalho `Authorization: Bearer` e sua chave, e `Content-Type: application/json`.
- O corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` são opcionais. Não inclua `personal_line` quando as mensagens não o usarem. Quando usarem, quem não tiver esse valor será ignorado, e a resposta informará o motivo.
- Adicionar a mesma pessoa duas vezes não altera nada, nem mesmo a linha personalizada.
- Uma chave pode adicionar até 500 pessoas por dia. Pessoas que já estão na sequência não contam. Depois desse limite, a resposta informa quando será possível adicionar mais.

`list_linkedin_sequences` retorna os nomes das suas sequências, e `needs_personal_line` retorna o nome de uma sequência que usa esse valor nas mensagens. Uma IA conectada no Ask pode usar as mesmas duas ferramentas. IAs conectadas com acesso de leitura e edição, como ChatGPT ou Claude, também aparecem em **Quem pode adicionar pessoas**. Quando selecionadas, podem adicionar pessoas da mesma forma.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha LinkedIn.
2. Escolha **Trabalho** (com o nome da empresa) ou **Pessoal** e pressione **Conectar**.
3. Pressione **Entrar no LinkedIn** e entre pelo navegador da sua Machine. A conexão é feita automaticamente depois que você entra.

Em uma Machine hospedada, você também pode usar a página de configuração em app.themachine.computer/setup: acesse **Mais fontes**, abra LinkedIn, entre quando solicitado e pressione **Conectar**. No seu próprio computador, `assistant connect linkedin` faz a mesma coisa pelo terminal.

Uma segunda conta do LinkedIn terá seu próprio navegador. Se o LinkedIn desconectar a sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Se o LinkedIn pedir um código

Na primeira vez que a sua Machine entrar, o LinkedIn costuma enviar um código por e-mail. Digite o código na janela de entrada, em **Código**, e pressione **Entrar**. A página permanece aberta enquanto você digita.

Se o LinkedIn voltar para o início ou nada acontecer por dois minutos, espere um minuto e pressione **Tentar de novo**. Se o LinkedIn mostrar uma verificação para confirmar que você não é um robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, abra LinkedIn, pressione **Detalhes** e depois **Desconectar**. A leitura é interrompida. O que já foi importado permanece.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do LinkedIn na página de configuração.

## Desconectar sua conta no LinkedIn

No LinkedIn, abra Settings, Sign in and security, Where you're signed in e encerre a sessão do navegador da sua Machine.
