---
title: LinkedIn
area: connections
summary: Suas mensagens do LinkedIn, lidas no navegador da sua Machine com sua sessão iniciada. As respostas só são enviadas depois da sua aprovação.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: d1de85cbbf8f6f49
---
## O que ela lê

Suas mensagens do LinkedIn. Ela as lê de vez em quando, durante suas horas acordado, no navegador da sua Machine com sua sessão iniciada. Não marca nada como lido. Também recebe respostas em conversas que você arquivou e solicitações de mensagem; spam fica de fora.

Se sua Machine receber primeiro uma mensagem do LinkedIn pelas [Notificações do Android](android.md), ela poderá verificar o LinkedIn mais cedo durante suas horas acordado. Ela faz no máximo uma verificação extra a cada cinco minutos por conexão. Se o navegador estiver ocupado, tenta de novo em instantes. A mensagem completa substitui a prévia na [Caixa de entrada](inbox.md).

Na [Caixa de entrada](inbox.md), **Lida** indica a última mensagem que o LinkedIn informa como lida. The Machine usa apenas as confirmações que o LinkedIn fornece durante a sincronização habitual. Se o LinkedIn não compartilhar uma confirmação, o marcador **Lida** não aparece.

## Cargos e empresas

Ela também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, usando sua lista de Conexões. Não abre os perfis delas nem adiciona novas pessoas. Quando o cargo ou a empresa de alguém muda, isso aparece na linha do tempo, como "Agora é Head of Sales na Acme; antes, Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. Ela encontra a pessoa pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que apenas uma pessoa no seu Graph tenha aquele nome completo. A página da pessoa também mostra há quanto tempo vocês estão conectados.

A leitura é bem lenta: uma página por vez, com intervalos de alguns minutos, algumas dezenas de páginas por dia e apenas durante o dia. Cerca de 3.000 conexões levam mais ou menos quatro dias. Se o LinkedIn impedir o acesso, ela para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) ou uma mensagem que você aprovar em uma tarefa. Uma resposta começa quando você pressiona **Enviar**, seja na Caixa de entrada ou em uma tarefa, e as respostas são enviadas em ordem pelo navegador da sua Machine com a sessão iniciada. As respostas podem reutilizar uma aba em segundo plano enquanto sua Machine lê mensagens mais antigas. Se o LinkedIn não confirmar uma resposta, sua Machine verifica se ela foi enviada, sem enviá-la de novo.

Quando um rascunho é endereçado a um perfil, a prévia de envio leva ao identificador público do destinatário ou mostra **Perfil do LinkedIn** se o identificador for desconhecido.

As boas-vindas do LinkedIn abaixo seguem uma programação própria depois que você aprova os textos.

O LinkedIn não oferece uma maneira oficial de fazer isso. Ler mensagens e enviar ocasionalmente uma mensagem aprovada por você dificilmente causará problemas; envios em massa ou automatizados podem bloquear uma conta.

As reações aparecem na mensagem correspondente. Passe o cursor sobre uma mensagem ou mantenha-a pressionada para reagir com sua conta do LinkedIn conectada. Selecione o mesmo emoji novamente para removê-lo.

## Boas-vindas do LinkedIn

Ainda não está disponível em todas as Machines. Ela dá as boas-vindas às pessoas adicionadas por uma das suas conexões, como uma etapa de cadastro no Zapier: um convite para se conectar com uma nota, depois uma mensagem 2 horas após a aceitação e outra 3 dias depois.

1. No cartão do LinkedIn em **Conexões**, abra **Boas-vindas do LinkedIn** e pressione **Configurar**.
2. Escreva a nota e as duas mensagens. Coloque `first_name` entre chaves em qualquer um dos três campos para inserir o primeiro nome da pessoa. O contador da nota estima o tamanho usando um primeiro nome longo.
3. Defina o limite diário de convites. Em **Adiciona pessoas**, escolha a chave que adiciona pessoas. Se você não tiver uma chave de leitura e edição, siga **Adicionar uma chave** em **Configurações**, **Apps**.
4. Pressione **Aprove e ative**.

A partir daí, ela envia essas mensagens automaticamente durante seu horário de trabalho. Ignora as pessoas com quem você já está conectado ou para quem já enviou um convite, e para de enviar para alguém quando essa pessoa escreve para você ou quando o perfil tem outro nome. Cada convite e mensagem aparece em Atividade.

Alterar um texto pausa o envio até você aprovar novamente. Uma pausa cuidadosa também interrompe o envio, assim como o LinkedIn desconectar sua Machine ou pedir uma verificação de segurança: **Boas-vindas do LinkedIn** no cartão informa que precisa da sua atenção e explica o motivo. **Pausar** e **Parar** também estão disponíveis.

A chave inicia a sequência para alguém usando a ferramenta `start_linkedin_welcome`, passando `name` e `linkedin_url`.

## Sequências do LinkedIn

Ainda não está disponível em todas as Machines. Onde estiver disponível, as boas-vindas do LinkedIn acima se tornam uma das suas sequências, com os textos, as pessoas e a aprovação atuais. Uma sequência envia automaticamente para cada pessoa adicionada as etapas que você aprovou, respeitando os limites definidos.

No cartão do LinkedIn em **Conexões**, abra **Sequências do LinkedIn**. Fechada, ela informa quantas sequências estão ativas ou pausadas e quando será o próximo envio. Ela abre automaticamente quando precisa da sua atenção; caso contrário, permanece como você a deixou.

Pressione **Nova sequência** e escolha uma das três opções:

- **Enviar mensagem para conexões existentes (2 mensagens)**: uma mensagem e, mais tarde, outra.
- **Conectar ou enviar mensagem, agradecer quando aceitarem**: uma etapa de **Mensagem ou convite** e um agradecimento até uma hora depois da aceitação.
- **Dar boas-vindas a novos cadastros**: as boas-vindas do LinkedIn.

Cada etapa é um convite, uma solicitação de conexão com uma nota opcional ou uma mensagem. Uma etapa de **Mensagem ou convite** tem um único texto: ele é enviado como mensagem para alguém com quem você já está conectado e como nota do convite para qualquer outra pessoa. Por isso, o contador abaixo mostra o espaço disponível para a nota. A decisão é tomada no momento do envio: quem se conectar com você enquanto aguarda receberá a mensagem.

Uma etapa depois da aceitação vem logo após a aceitação. Cada uma das outras etapas pode ser enviada para qualquer pessoa, apenas para quem já está conectado ou apenas para quem ainda não está conectado, imediatamente ou alguns minutos, horas ou dias depois da etapa anterior ou da aceitação. Adicione, remova e reordene as etapas.

Coloque `first_name`, `name`, `company` ou `personal_line` entre chaves para preencher os dados. Quem não tiver um valor conhecido para algum deles será ignorado, e o motivo aparecerá na lista.

Pressione **Aprove e ative**. Primeiro, as alterações são salvas. Se algo impedir a ativação, a janela informa o que corrigir, no campo correspondente, e seus textos continuam salvos. Um espaço reservado precisa estar entre chaves: `first_name` sem as chaves seria enviado como essa palavra, então não é aceito. Se você fechar a janela com alterações não salvas, será perguntado se quer mesmo fechá-la.

Alterar um texto ou uma etapa pausa a sequência até você aprovar novamente.

Um limite maior do que o da sua conta não é aceito: primeiro, aumente-o em **Limites**, no cartão do LinkedIn.

Em **Pessoas**, pressione **Adicionar pessoas** e cole links de perfis do LinkedIn, um por linha, ou **Enviar um CSV** com um link, nome e empresa por linha. Você pode adicionar até 500 pessoas por vez. A lista mostra a etapa e o status de cada pessoa. **Parar** encerra a sequência de uma pessoa; **Remover** exclui a pessoa da lista.

A lista informa quando uma etapa foi ignorada porque a condição não se aplicava, por exemplo, "Etapa 1 ignorada: não está conectado". Nada foi enviado nessa etapa. Quem for adicionado sem a linha personalizada necessária para as mensagens verá **Sem linha personalizada: adicione uma para enviar** imediatamente.

O envio para uma pessoa para quando ela escreve para você, quando já recebeu um convite, quando o perfil não é encontrado, quando o perfil tem outro nome ou quando você pressiona **Parar**.

Uma forma abreviada do primeiro nome é considerada o mesmo nome, como Alex para Alexander ou Bob para Robert. As mensagens usam o nome com que a pessoa foi adicionada. Se o envio para alguém foi interrompido porque o perfil tem outro nome, adicione a pessoa novamente com o nome exibido no perfil. A sequência continua de onde parou, sem reenviar nada que já tenha sido enviado.

### Uma linha personalizada

Coloque `personal_line` entre chaves em uma nota de convite ou mensagem para escrever algo diferente para cada pessoa. Abaixo da nota, a janela mostra quantos caracteres ainda cabem.

Quem adiciona a pessoa escreve a linha: você, em um CSV com o cabeçalho `link,name,company,personal_line`, ou uma chave, com cada pessoa. Você aprova os textos ao redor uma vez. A linha é enviada exatamente como foi escrita, sem uma aprovação separada.

**Pessoas** mostra as mensagens de cada pessoa como serão enviadas, com a linha em negrito: primeiro, quem precisa de uma linha; depois, quem vai receber as mensagens. Mais abaixo, pressione **Mostrar mensagens**. **Editar linha** altera a linha até o envio, e a sequência continua. **Parar** encerra a sequência para essa pessoa. Quem não tiver uma linha será ignorado. Pressione **Escrever linha** para continuar. Atividade mostra o que foi enviado.

A linha precisa ser uma única linha de texto simples, com até 300 caracteres, sem espaços reservados nem links. Em uma nota de convite, ela precisa caber nos 200 caracteres permitidos pelo LinkedIn junto com o restante da nota. Isso é verificado quando você a adiciona.

### Limites e horários de envio

**Limites** na lista de sequências valem para toda a sua conta do LinkedIn, em todas as sequências, e incluem as respostas da Caixa de entrada:

- Solicitações de conexão: 20 por dia, 5 por hora
- Mensagens: 50 por dia, 10 por hora

Cada sequência também tem seu próprio limite diário e por hora para novas pessoas, nunca maior do que o limite da conta.

A sequência envia mensagens durante os horários de envio, que correspondem ao seu horário de trabalho, a menos que você escolha outros. Os envios são distribuídos uniformemente ao longo desse período para evitar disparos em sequência. Uma etapa configurada para ser enviada imediatamente também aguarda esse período: fora dele, a pessoa verá "Envio às 09:00". Se um limite for excedido, a pessoa verá "Aguardando o limite por hora" ou "Aguardando o limite de amanhã". Nada é descartado. Cada sequência mostra o próximo envio planejado.

### Adicionar pessoas com sua chave de API

O Zapier, o Make ou seu próprio script podem adicionar pessoas usando uma chave de leitura e edição. Na sequência, em **Quem pode adicionar pessoas**, pressione **Nova chave**. A ferramenta cria uma chave de leitura e edição com o nome da sequência, válida por um ano, e a marca. Copie a chave imediatamente: ela só aparece uma vez. Salve ou aprove novamente se a sequência estiver ativa. Uma chave criada em **Configurações**, **Apps** também aparece na mesma lista. Depois, envie uma solicitação para cada pessoa:

- `POST` para o endereço `/mcp` da sua Machine, com o cabeçalho `Authorization: Bearer` e sua chave, e `Content-Type: application/json`.
- O corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` são opcionais. Omita `personal_line` se os textos não usarem esse campo. Se usarem, quem não tiver um valor será ignorado, e a resposta informará isso.
- Adicionar alguém duas vezes não muda nada, nem mesmo a linha personalizada.
- Uma chave pode adicionar até 500 pessoas por dia. Quem já estiver na sequência não conta para o limite. Depois disso, a resposta informa quando será possível adicionar pessoas novamente.

`list_linkedin_sequences` retorna os nomes das suas sequências e `needs_personal_line` retorna os nomes de uma sequência que use esse campo nos textos. Uma IA conectada no Ask pode usar as mesmas duas ferramentas. IAs conectadas com acesso de leitura e edição, como ChatGPT ou Claude, também aparecem em **Quem pode adicionar pessoas**. Se estiverem marcadas, poderão adicionar pessoas da mesma forma.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha LinkedIn.
2. Escolha **Trabalho** (com a empresa correspondente) ou **Pessoal** e pressione **Conectar**.
3. Pressione **Entrar no LinkedIn** e entre pelo navegador da sua Machine. A conexão é feita automaticamente assim que você entrar.

Em uma Machine hospedada, você também pode acessar a página de configuração em app.themachine.computer/setup: vá até **Mais fontes**, abra LinkedIn, entre quando solicitado e pressione **Conectar**. No seu próprio computador, `assistant connect linkedin` faz o mesmo em um terminal.

Uma segunda conta do LinkedIn terá seu próprio navegador. Se o LinkedIn desconectar sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Se o LinkedIn pedir um código

Na primeira vez que sua Machine entrar, o LinkedIn costuma enviar um código por e-mail. Digite-o na janela de entrada, em **Código**, e pressione **Entrar**. A página permanece aberta enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e pressione **Tentar de novo**. Se o LinkedIn mostrar uma verificação para confirmar que você não é um robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, selecione LinkedIn, pressione **Detalhes** e depois **Desconectar**. A leitura para, mas o que já foi importado permanece.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado de LinkedIn na página de configuração.

## Encerrar a sessão no LinkedIn

No LinkedIn, abra Configurações, Entrar e segurança, Onde você está conectado e encerre a sessão do navegador da sua Machine.
