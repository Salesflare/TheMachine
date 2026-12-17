---
title: LinkedIn
area: connections
summary: Suas mensagens do LinkedIn, lidas no navegador da sua Machine, conectado à sua conta. As respostas só são enviadas depois da sua aprovação.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 36d0692b0a6698c9
---
## O que ela lê

Suas mensagens do LinkedIn. A sua Machine lê as mensagens no próprio navegador, conectado à sua conta, de tempos em tempos enquanto você está acordado. Ela não marca nenhuma mensagem como lida. As respostas em conversas arquivadas e as solicitações de mensagem também aparecem, mas o spam fica de fora.

Se a sua Machine receber primeiro uma mensagem do LinkedIn por meio das [Notificações do Android](android.md), ela poderá consultar o LinkedIn mais cedo enquanto você está acordado. Ela faz no máximo uma consulta extra a cada cinco minutos por conexão. Se o navegador estiver ocupado, ela tenta de novo em breve. A mensagem completa substitui a prévia na [Caixa de entrada](inbox.md).

Na [Caixa de entrada](inbox.md), **Lida** indica a última mensagem que o LinkedIn informa como lida. A Machine usa apenas as confirmações de leitura que o LinkedIn fornece durante a sincronização habitual. Se o LinkedIn não compartilhar uma confirmação, o indicador **Lida** não aparece.

## Cargos e empresas

Ela também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, com base na sua lista de Conexões. Ela não abre os perfis dessas pessoas nem adiciona novas pessoas. Quando o cargo ou a empresa de alguém muda, essa informação aparece na linha do tempo, como "Agora é Head of Sales na Acme, antes era Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. Ela encontra as pessoas pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que o nome completo corresponda ao de uma única pessoa no seu Graph. A página da pessoa também mostra há quanto tempo vocês estão conectados.

A leitura é bem lenta: uma página por vez, com alguns minutos de intervalo, algumas dezenas de páginas por dia e somente durante o dia. Cerca de 3.000 conexões levam aproximadamente quatro dias. Se o LinkedIn bloquear o acesso, ela para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) ou uma mensagem que você aprova em uma tarefa. A resposta começa quando você pressiona **Enviar**, seja na Caixa de entrada ou em uma tarefa. As respostas são enviadas em ordem pelo navegador da sua Machine, conectado à sua conta. Elas podem reutilizar uma aba em segundo plano enquanto a sua Machine lê mensagens mais antigas. Se o LinkedIn não confirmar uma resposta, a sua Machine verifica se ela foi enviada, sem enviá-la de novo.

Quando um rascunho é endereçado a um perfil, a prévia do envio inclui um link para o nome de usuário público do destinatário ou mostra **Perfil do LinkedIn** se o nome de usuário for desconhecido.

A experiência de boas-vindas do LinkedIn abaixo segue o próprio cronograma depois que você aprova as mensagens.

O LinkedIn não oferece uma forma oficial de fazer isso. É muito improvável que a leitura e o envio ocasional de uma mensagem aprovada causem problemas. O envio em massa ou automatizado pode levar ao bloqueio da conta.

As reações aparecem na mensagem correspondente. Passe o cursor sobre uma mensagem ou mantenha o dedo pressionado para reagir pela sua conta conectada do LinkedIn. Selecione o mesmo emoji de novo para removê-lo.

## Boas-vindas do LinkedIn

Ainda não está disponível em todas as Machines. Ela dá as boas-vindas às pessoas adicionadas por uma das suas conexões, como uma etapa de cadastro no Zapier: envia uma solicitação de conexão com uma nota, depois uma mensagem duas horas após a pessoa aceitar e outra três dias depois.

1. No cartão do LinkedIn em **Conexões**, abra **Boas-vindas do LinkedIn** e pressione **Configurar**.
2. Escreva a nota e as duas mensagens. Coloque `first_name` entre chaves em qualquer um dos três campos para inserir o primeiro nome da pessoa. O contador da nota estima o tamanho usando um primeiro nome longo.
3. Defina o limite diário de convites. Em **Adiciona pessoas**, escolha a chave que adiciona pessoas. Se você não tiver uma chave de leitura e edição, siga **Adicionar uma chave** até **Configurações** e **Apps**.
4. Pressione **Aprove e ative**.

Depois disso, ela envia as mensagens automaticamente durante seu horário de trabalho. Ela ignora quem já é sua conexão ou já recebeu um convite, e para de enviar mensagens para alguém quando essa pessoa escreve para você ou quando o perfil tem outro nome. Cada convite e mensagem aparece em Atividade.

Se você alterar uma mensagem, a sequência será pausada até você aprová-la de novo. Uma pausa por segurança também interrompe o envio, assim como quando o LinkedIn desconecta a sua Machine ou pede uma verificação de segurança. Nesse caso, **Boas-vindas do LinkedIn** no cartão informa que precisa da sua atenção e explica o motivo. Também há as opções **Pausar** e **Parar**.

A chave inicia a sequência para alguém com a ferramenta `start_linkedin_welcome`, fornecendo `name` e `linkedin_url`.

## Sequências do LinkedIn

Ainda não está disponível em todas as Machines. Onde estiver disponível, a experiência de boas-vindas do LinkedIn acima se torna uma das suas sequências, com as mensagens, as pessoas e a aprovação que já estavam configuradas. Uma sequência envia automaticamente para cada pessoa adicionada as etapas aprovadas, dentro dos limites definidos.

No cartão do LinkedIn em **Conexões**, abra **Sequências do LinkedIn**. Quando fechada, ela mostra quantas sequências estão ativas ou pausadas e quando será o próximo envio. Ela abre automaticamente quando precisa da sua atenção. Caso contrário, permanece como você a deixou.

Pressione **Nova sequência** e escolha uma das três opções:

- **Enviar mensagem para conexões existentes (2 mensagens)**: uma mensagem, seguida de outra mais tarde.
- **Conectar ou enviar mensagem, agradecer quando aceitarem**: uma etapa de **Mensagem ou convite** e uma mensagem de agradecimento até uma hora depois que a pessoa aceitar.
- **Dar boas-vindas a novos cadastros**: a experiência de boas-vindas do LinkedIn.

Cada etapa é um convite, uma solicitação de conexão com uma nota opcional ou uma mensagem. A etapa **Mensagem ou convite** tem um único texto: ele é enviado como mensagem para alguém com quem você já está conectado e como nota da solicitação de conexão para qualquer outra pessoa. Por isso, o contador abaixo mostra o espaço disponível para a nota. O tipo de envio é decidido na hora: quem se conectar com você enquanto estiver aguardando receberá a mensagem.

Uma etapa configurada para ocorrer depois que a pessoa aceitar vem logo após a aceitação. Cada outra etapa pode ser enviada para qualquer pessoa, apenas para quem já está conectado ou apenas para quem ainda não está conectado. Ela pode ser enviada imediatamente, alguns minutos, horas ou dias após a etapa anterior, ou depois que a pessoa aceitar. Adicione, remova e reorganize as etapas.

Coloque `first_name`, `name`, `company` ou `personal_line` entre chaves para preencher os campos. Quem não tiver um valor conhecido para algum deles será ignorado, e o motivo aparecerá na lista.

Pressione **Aprove e ative**. Primeiro, as alterações são salvas. Se algo impedir a ativação, a janela mostra o que precisa ser corrigido, no campo correspondente, e mantém as mensagens salvas. Um marcador precisa estar entre chaves: `first_name` sem as chaves seria enviado como uma palavra, então não é aceito. Se fechar a janela com alterações não salvas, você precisará confirmar primeiro.

Se você alterar uma mensagem ou etapa, a sequência será pausada até você aprová-la de novo.

Não é possível definir um limite acima do permitido para sua conta. Primeiro, aumente-o em **Limites**, no cartão do LinkedIn.

Em **Pessoas**, pressione **Adicionar pessoas** e cole links de perfis do LinkedIn, um por linha, ou **Enviar um CSV** com um link, nome e empresa por linha. Você pode adicionar até 500 pessoas por vez. A lista mostra a etapa e o status de cada pessoa. **Parar** encerra a sequência de uma pessoa. **Remover** exclui a pessoa da sequência.

A lista informa quando uma etapa foi ignorada porque a condição não se aplicava, como "Etapa 1 ignorada: não está conectado". Nenhuma mensagem foi enviada nessa etapa. Se uma pessoa for adicionada sem uma linha personalizada necessária para as mensagens, a lista mostrará **Sem linha personalizada: adicione uma para enviar** imediatamente.

A sequência para de enviar mensagens para uma pessoa quando ela escreve para você, quando já recebeu um convite, quando o perfil não é encontrado, quando o perfil tem outro nome ou quando você pressiona **Parar**.

Uma forma abreviada do primeiro nome conta como o mesmo nome, como Alex para Alexander ou Bob para Robert. As mensagens usam o nome com que a pessoa foi adicionada. Se a sequência foi interrompida porque o perfil tem outro nome, adicione a pessoa novamente com o nome que aparece no perfil. A sequência continua de onde parou, e nada que já foi enviado será enviado de novo.

### Uma linha personalizada

Coloque `personal_line` entre chaves em uma nota de convite ou mensagem para escrever algo diferente para cada pessoa. Abaixo da nota, a janela mostra quantos caracteres ainda cabem.

Quem adiciona a pessoa escreve a linha: você, em um CSV com o cabeçalho `link,name,company,personal_line`, ou uma chave, junto com cada pessoa. Você aprova uma vez as mensagens que acompanham a linha. A linha é enviada como foi escrita, sem uma aprovação separada.

Em **Pessoas**, as mensagens de cada pessoa aparecem como serão enviadas, com a linha personalizada em negrito: primeiro, quem precisa de uma linha; depois, quem vem a seguir. Mais abaixo, pressione **Mostrar mensagens**. **Editar linha** permite alterá-la até o envio, enquanto a sequência continua ativa. **Parar** encerra a sequência para essa pessoa. Quem não tiver uma linha será ignorado. Pressione **Escrever linha** para continuar. A Atividade mostra o que foi enviado.

A linha deve ser um texto simples em uma única linha, com até 300 caracteres e sem marcadores ou links. Em uma nota de convite, ela precisa caber no limite de 200 caracteres do LinkedIn junto com o restante do texto. Isso é verificado quando você adiciona a linha.

### Limites e horários de envio

Os **Limites** da lista de sequências valem para toda a sua conta do LinkedIn, em todas as sequências, e incluem as respostas da Caixa de entrada:

- Solicitações de conexão: 20 por dia, 5 por hora
- Mensagens: 50 por dia, 10 por hora

Cada sequência também tem um limite diário e por hora para novas pessoas, que nunca pode ser maior que o limite da conta.

Uma sequência envia mensagens durante o horário de envio definido, que por padrão é seu horário de trabalho, a menos que você escolha outro. Os envios são distribuídos ao longo desse período para evitar que aconteçam em sequência. Uma etapa configurada para envio imediato também aguarda o horário de envio: fora desse horário, a pessoa verá "Envio às 09:00". Quando um limite é atingido, a pessoa verá "Aguardando o limite por hora" ou "Aguardando o limite de amanhã". Nada é descartado. Cada sequência mostra o próximo envio programado.

### Adicionar pessoas com sua chave de API

O Zapier, o Make ou um script seu pode adicionar pessoas com uma chave de leitura e edição. Na sequência, em **Quem pode adicionar pessoas**, pressione **Nova chave**. Ela cria uma chave de leitura e edição com o nome da sequência, válida por um ano, e a seleciona. Copie a chave imediatamente: ela só aparece uma vez. Salve as alterações ou aprove de novo se a sequência estiver ativa. Uma chave criada em **Configurações**, **Apps** também aparece na mesma lista. Depois, envie uma solicitação por pessoa:

- `POST` para o endereço `/mcp` da sua Machine, com o cabeçalho `Authorization: Bearer` e sua chave, e `Content-Type: application/json`.
- O corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` são opcionais. Não inclua `personal_line` quando as mensagens não usarem esse campo. Quando usarem, quem não tiver um valor será ignorado, e a resposta informará o motivo.
- Adicionar alguém duas vezes não muda nada, nem mesmo a linha personalizada.
- Uma chave pode adicionar até 500 pessoas por dia. Quem já estiver na sequência não conta. Depois desse limite, a resposta informa quando será possível adicionar pessoas de novo.

`list_linkedin_sequences` retorna os nomes das suas sequências, e `needs_personal_line` retorna o valor em uma sequência cujas mensagens usem esse campo. Uma IA conectada no Ask pode usar as mesmas duas ferramentas. IAs conectadas com acesso de leitura e edição, como ChatGPT ou Claude, também aparecem em **Quem pode adicionar pessoas**. Quando selecionadas, podem adicionar pessoas da mesma forma.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha LinkedIn.
2. Escolha **Trabalho** (com a empresa) ou **Pessoal** e pressione **Conectar**.
3. Pressione **Entrar no LinkedIn** e entre no LinkedIn pelo navegador da sua Machine. A conexão é feita automaticamente quando você entra.

Em uma Machine hospedada, você também pode usar a página de configuração em app.themachine.computer/setup: acesse **Mais fontes**, abra o LinkedIn, entre quando solicitado e pressione **Conectar**. No seu próprio computador, `assistant connect linkedin` faz a mesma coisa no terminal.

Uma segunda conta do LinkedIn terá um navegador próprio. Se o LinkedIn desconectar a sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Se o LinkedIn pedir um código

Na primeira vez que a sua Machine entra, o LinkedIn costuma enviar um código por e-mail. Digite o código na janela de entrada, em **Código**, e pressione **Entrar**. A página fica aberta enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e pressione **Tentar de novo**. Se o LinkedIn mostrar uma verificação para confirmar que você não é um robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, selecione LinkedIn, escolha **Detalhes** e pressione **Desconectar**. A leitura é interrompida. O conteúdo que já foi importado permanece.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do LinkedIn na página de configuração.

## Sair do LinkedIn

No LinkedIn, abra Configurações, Segurança e acesso à conta, Onde você está conectado e encerre a sessão do navegador da sua Machine.
