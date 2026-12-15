---
title: LinkedIn
area: connections
summary: Leia suas mensagens do LinkedIn no navegador da sua Machine, conectado à sua conta. As respostas só são enviadas depois que você aprova.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 00be4c664004ad20
---
## O que ela lê

Suas mensagens do LinkedIn. Sua Machine as lê de vez em quando, durante o período em que você está acordado, no navegador dela, conectado à sua conta. Ela não marca nenhuma mensagem como lida. Também entram mensagens de conversas arquivadas e solicitações de mensagem. Spam fica de fora.

Na [Caixa de entrada](inbox.md), **Lida** marca a última mensagem que o LinkedIn informa como lida. A Machine usa apenas as confirmações que o LinkedIn fornece durante a sincronização normal. Se o LinkedIn não compartilhar uma confirmação, o marcador **Lida** não aparece.

## Cargos e empresas

A Machine também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, com base na sua lista de Conexões. Ela não abre os perfis nem adiciona novas pessoas. Quando o cargo ou a empresa de alguém muda, isso aparece na linha do tempo, por exemplo: "Agora é Head of Sales na Acme, antes era Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. A Machine encontra a pessoa pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que o nome completo apareça para uma única pessoa no seu Graph. A página dessa pessoa também mostra há quanto tempo vocês estão conectados.

A leitura é bem lenta: uma página por vez, com intervalos de alguns minutos, algumas dezenas de páginas por dia e apenas durante o dia. Cerca de 3.000 conexões levam uns quatro dias. Se o LinkedIn bloquear o acesso, a leitura para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) ou uma mensagem que você aprova em uma tarefa. Para iniciar uma resposta, pressione **Enviar**, tanto na Caixa de entrada quanto em uma tarefa. As respostas são enviadas em ordem, pelo navegador da sua Machine conectado à sua conta. As respostas podem reutilizar uma aba em segundo plano enquanto sua Machine lê mensagens mais antigas. Se o LinkedIn não confirmar uma resposta, sua Machine verifica se ela foi enviada, sem enviá-la de novo.

Quando um rascunho é direcionado a um perfil, a prévia do envio inclui um link para o nome de usuário público do destinatário ou mostra **Perfil do LinkedIn** se o nome de usuário for desconhecido.

As boas-vindas do LinkedIn abaixo seguem o próprio cronograma depois que você aprova as mensagens.

O LinkedIn não oferece uma forma oficial de fazer isso. Ler mensagens e enviar ocasionalmente uma mensagem que você aprovou dificilmente vai causar problemas. O envio em massa ou automatizado pode fazer com que uma conta seja bloqueada.

As reações aparecem na mensagem correspondente. Reaja às mensagens pelo próprio LinkedIn. Esta conexão não pode enviar reações.

## Boas-vindas do LinkedIn

Ainda não está disponível em todas as Machines. Esse recurso dá boas-vindas às pessoas adicionadas por uma das suas conexões, como uma etapa de cadastro no Zapier: envia uma solicitação de conexão com uma nota, depois uma mensagem 2 horas após a pessoa aceitar e outra 3 dias depois.

1. No cartão do LinkedIn em **Conexões**, abra **Boas-vindas do LinkedIn** e pressione **Configurar**.
2. Escreva a nota e as duas mensagens. Digite `first_name` entre chaves em qualquer um dos três campos para inserir o primeiro nome da pessoa. O contador da nota estima o tamanho usando um primeiro nome longo.
3. Defina o limite diário de convites. Em **Adiciona pessoas**, escolha a chave que adiciona pessoas. Se você não tiver uma chave de leitura e edição, siga **Adicionar uma chave** em **Configurações**, **Apps**.
4. Pressione **Aprove e ative**.

A partir daí, as mensagens são enviadas automaticamente durante seu horário de trabalho. O recurso ignora pessoas com quem você já está conectado ou para quem já enviou um convite, e para de enviar mensagens para alguém quando essa pessoa escreve para você ou o perfil está com outro nome. Cada convite e mensagem aparece em Atividade.

Se você alterar uma mensagem, o envio será pausado até você aprovar novamente. O modo cuidadoso também pausa o envio. O mesmo acontece se o LinkedIn desconectar sua Machine ou pedir uma verificação de segurança. Nesse caso, **Boas-vindas do LinkedIn** no cartão informa que precisa da sua atenção e explica o motivo. Você também pode **Pausar** ou **Parar**.

A chave inicia o processo para alguém usando a ferramenta `start_linkedin_welcome`, fornecendo `name` e `linkedin_url`.

## Sequências do LinkedIn

Ainda não está disponível em todas as Machines. Quando estiver disponível, as boas-vindas do LinkedIn acima se tornam uma das suas sequências, com as mensagens, as pessoas e as aprovações existentes. Uma sequência envia automaticamente a cada pessoa adicionada as etapas que você aprovou, respeitando os limites definidos.

No cartão do LinkedIn em **Conexões**, abra **Sequências do LinkedIn**. Quando fechado, ele mostra quantas sequências estão ativas ou pausadas e quando será o próximo envio. Ele abre automaticamente quando uma sequência precisa da sua atenção. Caso contrário, permanece como você deixou.

Pressione **Nova sequência** e escolha uma das três opções:

- **Enviar mensagem para conexões existentes (2 mensagens)**: uma mensagem e, mais tarde, uma segunda.
- **Conectar ou enviar mensagem, agradecer quando aceitarem**: envia uma mensagem se vocês já estiverem conectados. Caso contrário, envia uma solicitação de conexão com uma nota e uma mensagem de agradecimento até uma hora depois que a pessoa aceitar.
- **Dar boas-vindas a novos cadastros**: as boas-vindas do LinkedIn.

Cada etapa é um convite, uma solicitação de conexão com uma nota opcional ou uma mensagem. Ela pode ser enviada para qualquer pessoa, apenas para quem já está conectado ou apenas para quem ainda não está conectado. O envio pode ser imediato, alguns minutos, horas ou dias após a etapa anterior, ou depois que a pessoa aceitar. Adicione, remova e reordene as etapas.

Digite `first_name`, `name`, `company` ou `personal_line` entre chaves para preencher esses campos. Se não houver um valor conhecido para alguém, essa pessoa será ignorada e o motivo aparecerá na lista.

Pressione **Aprove e ative**. Primeiro, a sequência é salva. Se algo impedir a ativação, a janela mostra o que corrigir, no campo correspondente, e mantém suas mensagens salvas. Um espaço reservado precisa estar entre chaves: `first_name` sem as chaves seria enviado como uma palavra, então não é aceito. Se você fechar a janela com alterações não salvas, será perguntado se quer continuar.

Se você alterar uma mensagem ou etapa, a sequência será pausada até você aprovar novamente.

Não é possível definir um limite acima do permitido pela sua conta. Primeiro, aumente-o em **Limites** no cartão do LinkedIn.

Em **Pessoas**, pressione **Adicionar pessoas** e cole links de perfis do LinkedIn, um por linha, ou **Enviar um CSV** com um link, nome e empresa por linha. Você pode adicionar até 500 pessoas por vez. A lista mostra a etapa e o status de cada pessoa. **Parar** encerra a sequência para uma pessoa. **Remover** tira a pessoa da sequência.

A sequência para de enviar mensagens para alguém quando essa pessoa escreve para você, quando já recebeu um convite, quando o perfil não é encontrado, quando o perfil está com outro nome ou quando você pressiona **Parar**.

Uma forma abreviada do primeiro nome conta como o mesmo nome, como Alex para Alexander ou Bob para Robert. As mensagens usam o nome com que a pessoa foi adicionada. Se alguém foi interrompido porque o perfil está com outro nome, adicione essa pessoa novamente usando o nome que aparece no perfil. A sequência continua de onde parou e nenhuma mensagem já enviada é enviada novamente.

### Uma mensagem personalizada

Digite `personal_line` entre chaves em uma nota de convite ou mensagem para escrever algo diferente para cada pessoa. Abaixo da nota, a janela mostra quantos caracteres ainda estão disponíveis.

Quem adiciona a pessoa escreve a mensagem: você, em um CSV com o cabeçalho `link,name,company,personal_line`, ou uma chave, junto com os dados de cada pessoa. Você aprova uma vez as mensagens que acompanham essa mensagem personalizada. Ela é enviada exatamente como foi escrita, sem uma aprovação separada.

**Pessoas** mostra as mensagens de cada pessoa como serão enviadas, com a mensagem personalizada em negrito: primeiro, as de quem precisa escrever uma mensagem; depois, as de quem vai recebê-las. Mais abaixo, pressione **Mostrar mensagens**. **Editar linha** permite alterar a mensagem até ela ser enviada, sem interromper a sequência. **Parar** encerra a sequência para aquela pessoa. Quem não tiver uma mensagem personalizada será ignorado. Pressione **Escrever linha** para que a sequência continue. Atividade mostra o que foi enviado.

A mensagem personalizada deve ser uma única linha de texto simples, com até 300 caracteres, sem espaços reservados nem links. Em uma nota de convite, ela precisa caber no limite de 200 caracteres do LinkedIn junto com o restante da nota. Isso é verificado quando você adiciona a mensagem.

### Limites e horários de envio

Os **Limites** na lista de Sequências valem para toda a sua conta do LinkedIn, em todas as sequências. As respostas da Caixa de entrada também contam para esses limites:

- Solicitações de conexão: 20 por dia, 5 por hora
- Mensagens: 50 por dia, 10 por hora

Cada sequência também tem um limite diário e por hora para novas pessoas, que nunca pode ser maior que o limite da conta.

Uma sequência envia mensagens durante os horários de envio definidos: seu horário de trabalho, a menos que você escolha outro. Os envios são distribuídos ao longo desse período para evitar disparos em sequência. Uma etapa configurada para envio imediato também espera por esse horário. Fora dele, a pessoa verá "Envia às 09:00". Quando um limite é atingido, a pessoa verá "Aguardando o limite por hora" ou "Aguardando o limite de amanhã". Nenhum envio é descartado. Cada sequência mostra o próximo envio planejado.

### Adicionar pessoas com sua chave de API

O Zapier, o Make ou seu próprio script podem adicionar pessoas usando uma chave de leitura e edição. Crie uma em **Configurações**, **Apps**, marque a opção em **Adicionar pessoas com sua chave de API** na sequência e aprove novamente. Depois, envie uma solicitação por pessoa:

- `POST` para o endereço `/mcp` da sua Machine, com o cabeçalho `Authorization: Bearer` e sua chave, e `Content-Type: application/json`.
- O corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` são opcionais. Omita `personal_line` quando as mensagens não o usarem. Quando usarem, as pessoas sem esse valor serão ignoradas, e a resposta informará isso.
- Adicionar alguém duas vezes não altera nada, nem mesmo a mensagem personalizada.
- Uma chave pode adicionar até 500 pessoas por dia. Quem já estiver na sequência não conta. Depois desse limite, a resposta informa quando será possível adicionar mais pessoas.

`list_linkedin_sequences` informa os nomes das suas sequências, e `needs_personal_line` informa o nome de uma sequência cujas mensagens usam esse campo. Uma IA conectada no Ask pode usar as mesmas duas ferramentas.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha LinkedIn.
2. Escolha **Trabalho** (com a empresa) ou **Pessoal** e pressione **Conectar**.
3. Pressione **Entrar no LinkedIn** e entre pelo navegador da sua Machine. A conexão é feita automaticamente depois que você entrar.

Em uma Machine hospedada, você também pode usar sua página de configuração em app.themachine.computer/setup: acesse **Mais fontes**, abra LinkedIn, entre quando solicitado e pressione **Conectar**. No seu próprio computador, `assistant connect linkedin` faz a mesma coisa pelo terminal.

Uma segunda conta do LinkedIn terá seu próprio navegador. Se o LinkedIn desconectar sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Se o LinkedIn pedir um código

Na primeira vez que sua Machine entrar, o LinkedIn costuma enviar um código por e-mail. Digite-o na janela de entrada, em **Código**, e pressione **Entrar**. A página permanece aberta enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e pressione **Tentar de novo**. Se o LinkedIn mostrar uma verificação para saber se você é um robô, conclua-a no navegador da sua Machine.

## Desconectar

- No painel: abra **Conexões**, selecione LinkedIn, pressione **Detalhes** e depois **Desconectar**. A leitura é interrompida. O que já foi importado permanece.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do LinkedIn na página de configuração.

## Sair da conta no LinkedIn

No LinkedIn, abra Configurações, Entrar e segurança, Onde você está conectado e encerre a sessão do navegador da sua Machine.
