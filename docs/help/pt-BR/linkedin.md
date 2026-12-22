---
title: LinkedIn
area: connections
summary: Suas mensagens do LinkedIn, lidas no navegador da sua Machine, com a sessão iniciada. As respostas só são enviadas depois da sua aprovação.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 5c1d33bb537cbeb2
---
## O que ela lê

Suas mensagens do LinkedIn. Ela as lê de tempos em tempos no navegador da sua Machine, com a sessão iniciada na sua conta, durante o dia. Nada é marcado como lido. Também chegam mensagens de conversas que você arquivou e solicitações de mensagem. Spam fica de fora.

Arquivos, fotos, GIFs, vídeos e mensagens de voz aparecem abaixo da mensagem na [Caixa de entrada](inbox.md) e nas tarefas. Toque em um anexo para abrir a conversa no LinkedIn. As avaliações e as IAs conectadas podem identificar o que foi anexado. Sua Machine não baixa os anexos.

Quando o LinkedIn informa, os arquivos aparecem com o nome e o tamanho. Publicações compartilhadas, perfis e mensagens encaminhadas são identificados pelo título quando o LinkedIn o inclui.

Se sua Machine receber primeiro uma mensagem do LinkedIn por meio das [Notificações do Android](android.md), ela poderá verificar o LinkedIn mais cedo durante o dia. Ela faz no máximo uma verificação extra a cada cinco minutos por conexão. Se o navegador estiver ocupado, tenta de novo em breve. A mensagem completa substitui a prévia na [Caixa de entrada](inbox.md).

Na [Caixa de entrada](inbox.md), **Lida** marca a última mensagem que o LinkedIn informa como lida. A Machine usa apenas as confirmações que o LinkedIn fornece durante a sincronização normal. Se o LinkedIn não compartilhar uma confirmação, não aparece a marca **Lida**.

## Cargos e empresas

Ela também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, usando sua lista de Conexões. Ela não abre os perfis nem adiciona pessoas novas. Quando o cargo ou a empresa de alguém muda, a linha do tempo mostra a alteração, como "Agora Head of Sales na Acme, antes Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales at Acme" ou "VP Sales and Strategy", nunca de um slogan. Ela encontra a pessoa pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que o nome completo pertença a uma única pessoa no seu Graph. A página dessa pessoa também mostra desde quando vocês estão conectados.

Ela lê muito devagar: uma página por vez, com alguns minutos de intervalo, algumas dezenas de páginas por dia e apenas durante o dia. Cerca de 3.000 conexões levam aproximadamente quatro dias. Se o LinkedIn impedir o acesso, ela para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) ou uma mensagem que você aprova em uma tarefa. A resposta começa quando você toca em **Enviar**, seja na Caixa de entrada ou em uma tarefa, e as respostas são enviadas em ordem pelo navegador da sua Machine, com a sessão iniciada. As respostas podem reutilizar uma aba em segundo plano enquanto sua Machine lê mensagens mais antigas. Se o LinkedIn não confirmar uma resposta, sua Machine verifica se ela foi enviada sem enviá-la de novo.

Quando um rascunho é endereçado a um perfil, a prévia do envio inclui um link para o identificador público do destinatário ou mostra **Perfil do LinkedIn** se o identificador for desconhecido.

A Boas-vindas do LinkedIn abaixo segue o próprio cronograma depois que você aprova os textos.

O LinkedIn não oferece uma forma oficial de fazer isso. Ler mensagens e enviar de vez em quando uma mensagem que você aprovou dificilmente causa problemas. O envio em massa ou automatizado pode levar ao bloqueio da conta.

As reações aparecem na mensagem correspondente. Passe o cursor sobre uma mensagem ou toque nela e segure para reagir pela sua conta do LinkedIn conectada. Selecione o mesmo emoji de novo para removê-lo.

## Boas-vindas do LinkedIn

A opção **Dar boas-vindas a novos cadastros** em **Sequências do LinkedIn** dá as boas-vindas às pessoas adicionadas por uma conexão sua, como uma etapa de cadastro no Zapier: um convite de conexão com uma nota, depois uma mensagem duas horas após a pessoa aceitar e outra três dias depois.

Use **Dar boas-vindas a novos cadastros** em **Sequências do LinkedIn** para configurar. Se as sequências estiverem desativadas, use as boas-vindas independentes:

1. No cartão do LinkedIn em **Conexões**, abra **Boas-vindas do LinkedIn** e toque em **Configurar**.
2. Escreva a nota e as duas mensagens. Coloque `first_name` entre chaves em qualquer um dos três campos para inserir o primeiro nome da pessoa. O contador da nota estima o tamanho usando um primeiro nome longo.
3. Defina o limite diário de convites. Em **Adiciona pessoas**, escolha a chave que adiciona pessoas. Se você não tiver uma chave de leitura e edição, siga **Adicionar uma chave** em **Configurações**, **Apps**.
4. Toque em **Aprove e ative**.

A partir daí, as mensagens são enviadas automaticamente durante seu horário de trabalho. Ela ignora as pessoas com quem você já está conectado ou para quem já enviou um convite, e para de enviar mensagens para alguém quando essa pessoa escreve para você ou quando o perfil dela tem outro nome. Cada convite e mensagem aparece em Atividade.

Se você alterar um texto, a sequência será pausada até você aprová-la novamente. Ela também é pausada se você tomar cuidado, se o LinkedIn desconectar sua Machine ou pedir uma verificação de segurança: **Boas-vindas do LinkedIn** no cartão informa que precisa da sua atenção e explica o motivo. As opções **Pausar** e **Parar** também estão disponíveis.

A chave inicia a sequência para alguém usando a ferramenta `start_linkedin_welcome`, com `name` e `linkedin_url` dessa pessoa.

## Sequências do LinkedIn

As sequências do LinkedIn ficam disponíveis quando você conecta o LinkedIn. Cada sequência nova fica desativada até você aprová-la. Se você já configurou as boas-vindas, elas mantêm os textos, as pessoas e a aprovação.

No cartão do LinkedIn em **Conexões**, abra **Sequências do LinkedIn**. Quando fechada, ela informa quantas sequências estão ativadas ou pausadas e quando será o próximo envio. Ela abre automaticamente quando uma sequência precisa da sua atenção. Caso contrário, fica como você a deixou.

Se o navegador da sua Machine estiver ocupado ou reiniciando, uma sequência aguarda e tenta de novo automaticamente. Ela só é pausada quando você precisa agir: abra-a com **Editar** para ver o motivo e toque em **Retomar** depois de resolver o problema.

Toque em **Nova sequência** e escolha uma das três opções:

- **Enviar mensagem para conexões existentes (2 mensagens)**: uma mensagem e, mais tarde, uma segunda.
- **Conectar ou enviar mensagem, agradecer quando aceitarem**: uma etapa de **Mensagem ou convite** e uma mensagem de agradecimento até uma hora depois que a pessoa aceitar.
- **Dar boas-vindas a novos cadastros**: as boas-vindas do LinkedIn.

Cada etapa é um convite, uma solicitação de conexão com uma nota opcional ou uma mensagem. Uma etapa de **Mensagem ou convite** tem um único texto: ele é enviado como mensagem para alguém com quem você está conectado e como nota da solicitação de conexão para qualquer outra pessoa. Por isso, o contador abaixo mostra o limite de caracteres da nota. A escolha é feita no momento do envio: quem se conectar com você enquanto espera receberá a mensagem.

Uma etapa posterior à aceitação acontece naturalmente depois que a pessoa aceita. Cada outra etapa pode ser enviada para qualquer pessoa, apenas para quem já está conectado ou apenas para quem ainda não está conectado. Ela pode ser enviada imediatamente, alguns minutos, horas ou dias após a etapa anterior ou depois que a pessoa aceitar. Adicione, remova e reordene as etapas.

Coloque `first_name`, `name`, `company` ou `personal_line` entre chaves para preencher esses dados. Quem não tiver um valor conhecido para algum deles será ignorado, e o motivo aparecerá na lista.

Toque em **Aprove e ative**. A sequência é salva primeiro. Se algo impedir a ativação, a janela mostra o que corrigir no campo correspondente, e seus textos continuam salvos. Um marcador precisa estar entre chaves: `first_name` sem as chaves seria enviado como uma palavra, por isso não é aceito. Se você fechar a janela com alterações não salvas, será perguntado se quer mesmo fechar.

Se você alterar um texto ou uma etapa, a sequência será pausada até você aprová-la novamente.

Um limite acima do permitido na sua conta não será aceito. Primeiro, aumente-o em **Limites** no cartão do LinkedIn.

Em **Pessoas**, toque em **Adicionar pessoas** e cole os links dos perfis do LinkedIn, um por linha, ou **Enviar um CSV** com um link, um nome e uma empresa por linha. Você pode adicionar até 500 pessoas por vez. A lista mostra a etapa e o status de cada pessoa. **Parar** encerra a sequência de uma pessoa; **Remover** exclui essa pessoa.

A lista informa quando uma etapa foi ignorada porque a condição não se aplicava, como "Etapa 1 ignorada: não está conectado". Nada foi enviado nessa etapa. Se alguém for adicionado sem uma linha personalizada necessária para as mensagens, a lista mostrará **Sem linha personalizada: adicione uma para enviar** imediatamente.

A sequência de uma pessoa para quando ela escreve para você, quando já recebeu um convite, quando o perfil não é encontrado, quando o perfil tem outro nome ou quando você toca em **Parar**.

Uma forma abreviada do primeiro nome conta como o mesmo nome, como Alex para Alexander ou Bob para Robert. As mensagens usam o nome com que a pessoa foi adicionada. Se a sequência de alguém parar porque o perfil tem outro nome, adicione essa pessoa de novo usando o nome do perfil. A sequência continua de onde parou, e nada que já foi enviado é enviado outra vez.

### Uma linha personalizada

Coloque `personal_line` entre chaves em uma nota de convite ou mensagem para escrever algo diferente para cada pessoa. Abaixo da nota, a janela mostra quantos caracteres ainda estão disponíveis para essa linha.

Quem adiciona a pessoa escreve a linha: você, em um CSV com o cabeçalho `link,name,company,personal_line`, ou uma chave, junto com os dados de cada pessoa. Você aprova uma vez os textos que acompanham a linha. A linha é enviada como foi escrita, sem uma aprovação separada.

**Pessoas** mostra as mensagens de cada pessoa como serão enviadas, com a linha em negrito: primeiro, quem precisa de uma linha; depois, quem vem em seguida. Mais abaixo, toque em **Mostrar mensagens**. **Editar linha** permite alterá-la até o envio, sem interromper a sequência. **Parar** encerra a sequência dessa pessoa. Quem não tiver uma linha será ignorado. Toque em **Escrever linha** para que a sequência continue para essa pessoa. Atividade mostra o que foi enviado.

A linha deve ter uma única linha de texto simples, com até 300 caracteres, sem marcadores nem links. Em uma nota de convite, ela precisa caber nos 200 caracteres permitidos pelo LinkedIn, junto com o restante do texto. Isso é verificado quando você adiciona a linha.

### Limites e horários de envio

Os **Limites** na lista de sequências valem para toda a sua conta do LinkedIn, em todas as sequências, e as respostas da Caixa de entrada também contam:

- Solicitações de conexão: 20 por dia, 5 por hora
- Mensagens: 50 por dia, 10 por hora

Cada sequência também tem um limite diário e por hora para novas pessoas, que nunca pode ultrapassar o limite da conta.

A sequência distribui os envios ao longo dos horários de envio, que correspondem ao seu horário de trabalho, a menos que você escolha outros. Mesmo uma etapa configurada para envio imediato espera pelos horários e limites. Cada sequência mostra o próximo envio programado.

Em **Pessoas**, apenas a pessoa que está programada para ser a próxima mostra "Envia às". Para as pessoas seguintes, aparece uma estimativa, arredondada para cinco minutos quando o envio está previsto para hoje ou amanhã, e apenas com o dia da semana para datas mais distantes. As estimativas podem mudar quando as pessoas respondem ou aceitam, ou quando outros envios usam os limites da conta. Pessoas que precisam de uma linha, estão aguardando uma aceitação ou têm um envio muito distante não têm estimativa.

### Adicionar pessoas com sua chave de API

O Zapier, o Make ou seu próprio script podem adicionar pessoas com uma chave de leitura e edição. Na sequência, em **Quem pode adicionar pessoas**, toque em **Nova chave**. Ela cria uma chave de leitura e edição com o nome da sequência, válida por um ano, e a seleciona. Copie a chave imediatamente: ela só aparece uma vez. Salve ou aprove a sequência novamente se ela estiver ativa. Uma chave criada em **Configurações**, **Apps** também aparece na mesma lista. Depois, envie uma solicitação por pessoa:

- `POST` para o endereço `/mcp` da sua Machine, com o cabeçalho `Authorization: Bearer` e sua chave, e `Content-Type: application/json`.
- O corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` são opcionais. Omita `personal_line` se os textos não o usarem. Se os textos o usarem, quem não tiver esse valor será ignorado, e a resposta informará isso.
- Adicionar alguém duas vezes não altera nada, nem mesmo a linha dessa pessoa.
- Uma chave pode adicionar até 500 pessoas por dia. Quem já estiver na sequência não conta. Depois desse limite, a resposta informa quando será possível adicionar mais pessoas.

`list_linkedin_sequences` fornece os nomes das suas sequências e `needs_personal_line` fornece os dados de uma sequência cujos textos o utilizam. Uma IA conectada no Ask pode usar as mesmas duas ferramentas. IAs conectadas com acesso de leitura e edição, como ChatGPT ou Claude, também aparecem em **Quem pode adicionar pessoas**. Quando selecionadas, elas podem adicionar pessoas da mesma forma.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e selecione LinkedIn.
2. Selecione **Trabalho** (com a empresa) ou **Pessoal** e toque em **Conectar**.
3. Toque em **Entrar no LinkedIn** e entre na sua conta pelo navegador da sua Machine. A conexão é feita automaticamente assim que você entra.

Em uma Machine hospedada, você também pode usar a página de configuração em app.themachine.computer/setup: acesse **Mais fontes**, abra LinkedIn, entre na sua conta quando solicitado e toque em **Conectar**. No seu próprio computador, `assistant connect linkedin` faz o mesmo pelo terminal.

Uma segunda conta do LinkedIn usa o próprio navegador. Se o LinkedIn desconectar sua Machine, consulte [Sessão encerrada em um site](signed-out.md).

## Se o LinkedIn pedir um código

Na primeira vez que sua Machine entrar na conta, o LinkedIn costuma enviar um código por e-mail. Digite-o na janela de login, em **Código**, e toque em **Entrar**. A página não muda enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e toque em **Tentar de novo**. Se o LinkedIn mostrar uma verificação para confirmar que você não é um robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, selecione LinkedIn, **Detalhes** e depois **Desconectar**. A leitura é interrompida. O que já foi importado continua disponível.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do LinkedIn na página de configuração.

## Sair da conta no LinkedIn

No LinkedIn, abra Configurações, Entrar e segurança, Onde você está conectado e encerre a sessão do navegador da sua Machine.
