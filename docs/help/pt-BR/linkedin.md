---
title: LinkedIn
area: connections
summary: Suas mensagens do LinkedIn, lidas no navegador da sua Machine, com sua sessão iniciada. As respostas só são enviadas depois da sua aprovação.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: e5172dc8dbd27851
---
## O que ela lê

Suas mensagens do LinkedIn. A sua Machine as lê de vez em quando, durante o dia, no próprio navegador, com a sua sessão iniciada. Ela não marca nada como lido. As conversas arquivadas e as solicitações de mensagem também são incluídas; o spam fica de fora.

Na [Caixa de entrada](inbox.md), **Lida** marca a última mensagem que o LinkedIn informa como lida. A Machine usa somente as confirmações que o LinkedIn fornece durante a sincronização normal. Se o LinkedIn não compartilhar uma confirmação, o marcador **Lida** não aparece.

## Cargos e empresas

A Machine também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, com base na sua lista de Conexões. Ela não abre os perfis dessas pessoas nem adiciona novas conexões. Quando o cargo ou a empresa de alguém muda, isso aparece na linha do tempo, como "Agora é Head of Sales na Acme, antes era Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. A Machine encontra a pessoa pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que o nome completo seja de uma única pessoa no seu Graph. A página da pessoa também mostra desde quando vocês estão conectados.

A leitura é bem lenta: uma página por vez, com alguns minutos de intervalo, algumas dezenas de páginas por dia e somente durante o dia. Cerca de 3.000 conexões levam uns quatro dias. Se o LinkedIn bloquear o acesso, a leitura para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) ou uma mensagem que você aprova em uma tarefa. A resposta começa quando você pressiona **Enviar**, seja na Caixa de entrada ou em uma tarefa, e as respostas são enviadas em ordem pelo navegador da sua Machine, com a sessão iniciada. As respostas podem reutilizar uma aba em segundo plano enquanto a sua Machine lê mensagens mais antigas. Se o LinkedIn não confirmar uma resposta, a sua Machine verifica se ela foi enviada, sem enviá-la de novo.

Quando um rascunho é endereçado a um perfil, a prévia do envio inclui um link para o identificador público da pessoa ou mostra **Perfil do LinkedIn** se o identificador for desconhecido.

A Boas-vindas do LinkedIn abaixo segue a própria programação depois que você aprova as mensagens.

O LinkedIn não oferece uma forma oficial de fazer isso. É muito improvável que a leitura e o envio ocasional de uma mensagem aprovada por você causem problemas; envios em massa ou automatizados podem bloquear uma conta.

As reações aparecem na mensagem correspondente. Reaja às mensagens pelo próprio LinkedIn. Esta conexão não pode enviar reações.

## Boas-vindas do LinkedIn

Ainda não está disponível em todas as Machines. Ela dá as boas-vindas às pessoas adicionadas por uma das suas conexões, como uma etapa de cadastro no Zapier: um convite de conexão com uma nota, depois uma mensagem 2 horas após a aceitação e outra 3 dias depois.

1. No cartão do LinkedIn em **Conexões**, abra **Boas-vindas do LinkedIn** e pressione **Configurar**.
2. Escreva a nota e as duas mensagens. Coloque `first_name` entre chaves em qualquer um dos três campos para inserir o primeiro nome da pessoa. O contador da nota estima o tamanho do texto considerando um primeiro nome longo.
3. Defina o limite diário de convites. Em **Adiciona pessoas**, escolha a chave que adiciona pessoas. Se você não tiver uma chave de leitura e edição, siga as instruções em **Adicionar uma chave**, em **Configurações**, **Apps**.
4. Pressione **Aprove e ative**.

A partir daí, ela envia as mensagens automaticamente durante seu horário de trabalho. Ela ignora quem já está conectado a você ou já recebeu um convite, e para de enviar mensagens para alguém quando essa pessoa escreve para você ou quando o perfil dela mostra outro nome. Cada convite e mensagem aparece em Atividade.

Se você alterar uma mensagem, a sequência será pausada até você aprová-la novamente. Uma pausa por precaução também a interrompe, assim como quando o LinkedIn encerra a sessão da sua Machine ou pede uma verificação de segurança. Nesse caso, **Boas-vindas do LinkedIn** no cartão informa que precisa da sua atenção e explica o motivo. Você também pode **Pausar** ou **Parar**.

A chave inicia o processo para alguém usando a ferramenta `start_linkedin_welcome`, com `name` e `linkedin_url` dessa pessoa.

## Sequências do LinkedIn

Ainda não está disponível em todas as Machines. Onde estiver disponível, as Boas-vindas do LinkedIn acima passam a ser uma das suas sequências, com as mensagens, as pessoas e a aprovação já definidas. Uma sequência envia automaticamente para cada pessoa adicionada as etapas que você aprovou, dentro dos limites definidos.

No cartão do LinkedIn em **Conexões**, abra **Sequências do LinkedIn**. Quando fechada, ela mostra quantas sequências estão ativas ou pausadas e quando será o próximo envio. Ela abre sozinha quando precisa da sua atenção; caso contrário, permanece como você a deixou.

Pressione **Nova sequência** e escolha uma das três opções:

- **Enviar mensagem para conexões existentes (2 mensagens)**: uma mensagem e outra depois.
- **Conectar ou enviar mensagem, agradecer quando aceitarem**: uma mensagem se vocês já estiverem conectados; caso contrário, um convite de conexão com uma nota e um agradecimento até uma hora depois que aceitarem.
- **Dar boas-vindas a novos cadastros**: as Boas-vindas do LinkedIn.

Cada etapa é um convite, uma solicitação de conexão com uma nota opcional ou uma mensagem. Ela pode ser enviada para qualquer pessoa, somente para quem já está conectado a você ou somente para quem não está. O envio pode ser imediato, alguns minutos, horas ou dias depois da etapa anterior, ou depois que a pessoa aceitar. Adicione, remova e reordene as etapas.

Coloque `first_name`, `name`, `company` ou `personal_line` entre chaves para preencher esses dados. Se não houver um valor conhecido para alguém, essa pessoa será ignorada e o motivo aparecerá na lista.

Pressione **Aprove e ative**. As alterações são salvas primeiro. Se algo impedir a ativação, a janela informa o que corrigir no campo correspondente, e suas mensagens continuam salvas. Um marcador precisa estar entre chaves: `first_name` sem as chaves seria enviado como uma palavra, por isso não é aceito. Se você fechar a janela com alterações não salvas, será perguntado se quer mesmo fechar.

Se você alterar uma mensagem ou uma etapa, a sequência será pausada até você aprová-la novamente.

Um limite acima do permitido pela sua conta não será aceito. Primeiro, aumente-o em **Limites**, no cartão do LinkedIn.

Em **Pessoas**, pressione **Adicionar pessoas** e cole links de perfis do LinkedIn, um por linha, ou **Enviar um CSV** com um link, nome e empresa por linha. Você pode adicionar até 500 pessoas por vez. A lista mostra a etapa e o status de cada pessoa. **Parar** encerra a sequência de uma pessoa; **Remover** tira a pessoa da lista.

A sequência de uma pessoa é encerrada quando ela escreve para você, quando já recebeu um convite, quando o perfil não é encontrado ou quando você pressiona **Parar**.

### Uma mensagem personalizada

Coloque `personal_line` entre chaves em uma nota de convite ou mensagem para escrever algo diferente para cada pessoa. A janela mostra abaixo da nota quantos caracteres ainda estão disponíveis.

Quem adiciona a pessoa escreve a mensagem: você, em um CSV com o cabeçalho `link,name,company,personal_line`, ou uma chave, junto com cada pessoa. Você aprova as mensagens ao redor uma vez. A mensagem personalizada é enviada como foi escrita, sem precisar de uma aprovação separada.

**Pessoas** mostra as mensagens de cada pessoa como serão enviadas, com a mensagem personalizada em negrito: primeiro, quem precisa de uma mensagem, depois, quem vem a seguir. Mais abaixo, pressione **Mostrar mensagens**. **Editar linha** permite alterá-la até que seja enviada, sem interromper a sequência. **Parar** encerra a sequência para essa pessoa. Quem não tiver uma mensagem será ignorado. Pressione **Escrever linha** para que a sequência continue para essa pessoa. A atividade mostra o que foi enviado.

A mensagem personalizada precisa ser uma linha de texto simples, com até 300 caracteres e sem marcadores ou links. Em uma nota de convite, ela precisa caber nos 200 caracteres permitidos pelo LinkedIn junto com o restante do texto. Isso é verificado quando você adiciona a mensagem.

### Limites e horários de envio

Os **Limites** na lista de sequências valem para toda a sua conta do LinkedIn, em todas as sequências. As respostas da Caixa de entrada também entram na contagem:

- Solicitações de conexão: 20 por dia, 5 por hora
- Mensagens: 50 por dia, 10 por hora

Cada sequência também tem um limite diário e por hora de novas pessoas, que nunca pode ser maior que o limite da conta.

A sequência envia mensagens durante o horário de envio definido, que é seu horário de trabalho, a menos que você escolha outro. Os envios são distribuídos uniformemente ao longo desse período para evitar disparos em massa. Uma etapa configurada para ser enviada imediatamente também espera pelo horário de envio: fora desse horário, aparece "Envia às 09:00". Quando um limite é atingido, aparece "Aguardando o limite por hora" ou "Aguardando o limite de amanhã". Nenhum envio é descartado. Cada sequência mostra o próximo envio planejado.

### Adicionar pessoas com sua chave de API

O Zapier, o Make ou seu próprio script podem adicionar pessoas usando uma chave de leitura e edição. Crie uma em **Configurações**, **Apps**, marque a opção em **Adicionar pessoas** com sua chave de API na sequência e aprove novamente. Depois, envie uma solicitação por pessoa:

- `POST` para o endereço `/mcp` da sua Machine, com o cabeçalho `Authorization: Bearer` e sua chave, e `Content-Type: application/json`.
- O corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` são opcionais. Não inclua `personal_line` se as mensagens não usarem esse dado. Se usarem, quem não tiver um valor será ignorado, e a resposta informará o motivo.
- Se você adicionar alguém duas vezes, nada muda, nem mesmo a mensagem personalizada.
- Uma chave pode adicionar até 500 pessoas por dia. Quem já estiver na sequência não entra na contagem. Depois desse limite, a resposta informa quando será possível adicionar pessoas novamente.

`list_linkedin_sequences` retorna os nomes das suas sequências e `needs_personal_line` retorna as pessoas de uma sequência cujas mensagens usam esse dado. Uma IA conectada no Ask pode usar as mesmas duas ferramentas.

## Conectar

1. No painel, abra **Conexões**, depois **Chat** e escolha LinkedIn.
2. Escolha **Trabalho** (com a empresa) ou **Pessoal**, depois pressione **Conectar**.
3. Pressione **Entrar no LinkedIn** e entre pelo navegador da sua Machine. A conexão é feita automaticamente depois que você entrar.

Em uma Machine hospedada, você também pode usar a página de configuração em app.themachine.computer/setup: acesse **Mais fontes**, abra LinkedIn e entre quando solicitado. Depois, pressione **Conectar**. No seu próprio computador, `assistant connect linkedin` faz o mesmo pelo terminal.

Uma segunda conta do LinkedIn usa um navegador próprio. Se o LinkedIn encerrar a sessão da sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Se o LinkedIn pedir um código

O LinkedIn costuma enviar um código por e-mail na primeira vez que sua Machine entra na conta. Digite-o na janela de entrada, em **Código**, e pressione **Entrar**. A página permanece aberta enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e pressione **Tentar de novo**. Se o LinkedIn mostrar uma verificação para confirmar que você não é um robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, selecione LinkedIn, **Detalhes** e depois **Desconectar**. A leitura será interrompida. O conteúdo que já foi importado permanece.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do LinkedIn na página de configuração.

## Encerrar a sessão pelo LinkedIn

No LinkedIn, abra Settings, Sign in and security, Where you're signed in e encerre a sessão do navegador da sua Machine.
