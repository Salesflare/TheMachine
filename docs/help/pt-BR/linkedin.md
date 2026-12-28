---
title: LinkedIn
area: connections
summary: Suas mensagens do LinkedIn, lidas no navegador da sua Machine, conectado à sua conta. As respostas só são enviadas depois que você aprova.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, machine/people/linkedin_catch_up.py, machine/app/linkedin_catch_up.py, machine/people/linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 766064361250b4c1
---
## O que ela lê

Suas mensagens do LinkedIn. Ela as lê de vez em quando, durante as horas em que você costuma estar acordado, no navegador da sua Machine, conectado à sua conta. Ela não marca nada como lido. Mensagens de conversas que você arquivou e solicitações de mensagem também aparecem; spam fica de fora.

Arquivos, fotos, GIFs, vídeos e mensagens de voz aparecem abaixo da mensagem na [Caixa de entrada](inbox.md) e nas tarefas. Toque em um anexo para abrir a conversa no LinkedIn. Quem faz as revisões e as IAs conectadas podem ver o que foi anexado. Sua Machine não baixa os anexos.

Os arquivos mostram o nome e o tamanho quando o LinkedIn disponibiliza essas informações. Publicações compartilhadas, perfis e mensagens encaminhadas aparecem identificados quando o LinkedIn inclui o título.

Se sua Machine receber uma mensagem do LinkedIn primeiro pelas [Notificações do Android](android.md), ela poderá consultar o LinkedIn mais cedo durante as horas em que você costuma estar acordado. Ela faz no máximo uma consulta extra a cada cinco minutos por conexão. Se o navegador estiver ocupado, tenta de novo em breve. A mensagem completa substitui a prévia na [Caixa de entrada](inbox.md).

Na [Caixa de entrada](inbox.md), **Lida** indica a última mensagem que o LinkedIn informa como lida. A Machine usa apenas as confirmações que o LinkedIn fornece durante a sincronização normal. Se o LinkedIn não compartilhar uma confirmação, o marcador **Lida** não aparece.

## Cargos e empresas

Ela também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, usando sua lista de Conexões. Ela não abre os perfis dessas pessoas nem adiciona pessoas novas. Quando o cargo ou a empresa de alguém muda, isso aparece na linha do tempo, por exemplo: "Agora é Head of Sales na Acme, antes era Sales Lead na Acme". Na primeira vez que lê as informações de alguém, ela apenas preenche os dados dessa pessoa.

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. Ela identifica a pessoa pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que o nome completo seja de uma única pessoa no seu Graph. A página dessa pessoa também mostra há quanto tempo vocês estão conectados.

A leitura é bem lenta: uma página de cada vez, com intervalos de alguns minutos, algumas dezenas de páginas por dia e somente durante o dia. Cerca de 3.000 conexões levam aproximadamente quatro dias. Se o LinkedIn bloquear o acesso, ela para até o dia seguinte.

## Mudanças de cargo e aniversários

Isso ainda está em teste e está desativado. Em uma Machine que você executa por conta própria, `linkedin_catch_up` em `config.json` ativa o recurso.

Uma vez por dia, ela também lê a página "Fique por dentro" do LinkedIn: quem mudou de cargo e de quem é o aniversário. Essas informações são adicionadas às pessoas que já estão no seu Graph. Aniversários de trabalho não são incluídos.

Uma mudança de cargo só vira uma tarefa quando alguém com quem você realmente mantém contato foi para outra empresa e vocês ainda não conversaram desde então. A tarefa inclui um rascunho curto no lugar em que você costuma escrever para essa pessoa e só é enviado quando você envia. São no máximo uma por dia e duas por semana, e na maioria das semanas não há nenhuma.

O novo cargo vem do título do perfil, então uma tarefa pode aparecer até uma semana depois. Na primeira vez que ela lê a página, nada vira tarefa.

Se o LinkedIn recusar o acesso por três dias seguidos, ela para de ler essa página. O cartão do LinkedIn em **Conexões** informa isso e mostra **Reativar**. Se o LinkedIn pedir para você entrar, ela espera até você fazer isso.

Um aniversário conta para a rotina **Aniversários** em [Rotinas](routines.md), assim como um aniversário do seu calendário. Ele nunca substitui um aniversário que você adicionou por conta própria.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) ou uma mensagem que você aprova em uma tarefa. A resposta começa quando você toca em **Enviar**, seja na Caixa de entrada ou em uma tarefa, e as respostas são enviadas em ordem pelo navegador da sua Machine, conectado à sua conta. As respostas podem reutilizar uma aba em segundo plano enquanto sua Machine lê mensagens mais antigas. Se o LinkedIn não confirmar uma resposta, sua Machine verifica se ela foi enviada sem enviá-la de novo.

Quando um rascunho é endereçado a um perfil, a prévia do envio inclui um link para o nome de usuário público do destinatário ou mostra **Perfil do LinkedIn** se o nome de usuário for desconhecido.

A Boas-vindas do LinkedIn abaixo segue seu próprio cronograma depois que você aprova as mensagens.

O LinkedIn não oferece uma maneira oficial de fazer isso. É muito improvável que a leitura e o envio ocasional de uma mensagem aprovada por você causem problemas. O envio em massa ou automatizado pode levar ao bloqueio da conta.

As reações aparecem na mensagem correspondente. Passe o cursor sobre uma mensagem ou toque nela e segure para reagir usando sua conta do LinkedIn conectada. Escolha o mesmo emoji de novo para removê-lo.

## Boas-vindas do LinkedIn

A predefinição **Dar boas-vindas a novos cadastros** em **Sequências do LinkedIn** dá as boas-vindas às pessoas adicionadas por uma das suas conexões, como uma etapa de cadastro no Zapier: primeiro, uma solicitação de conexão com uma nota; depois, uma mensagem 2 horas após a pessoa aceitar e outra 3 dias depois.

Use **Dar boas-vindas a novos cadastros** em **Sequências do LinkedIn** para configurar. Se as sequências estiverem desativadas, use as boas-vindas independentes:

1. No cartão do LinkedIn em **Conexões**, abra **Boas-vindas do LinkedIn** e toque em **Configurar**.
2. Escreva a nota e as duas mensagens. Coloque `first_name` entre chaves em qualquer um dos três campos para inserir o primeiro nome da pessoa. O contador da nota estima o tamanho usando um primeiro nome longo.
3. Defina o limite diário de convites. Em **Adiciona pessoas**, escolha a chave que adiciona pessoas. Se você não tiver uma chave de leitura e edição, siga as instruções em **Adicionar uma chave**, em **Configurações**, **Apps**.
4. Toque em **Aprovar e ativar**.

A partir daí, ela envia as mensagens automaticamente, durante seu horário de trabalho. Ela ignora pessoas com quem você já está conectado ou para quem já enviou um convite, e para de enviar mensagens para alguém quando essa pessoa escreve para você ou quando o perfil tem outro nome. Cada convite e mensagem aparece em Atividade.

Alterar uma mensagem pausa o envio até você aprovar de novo. O modo cuidadoso também pausa o envio, assim como quando o LinkedIn desconecta sua Machine ou pede uma verificação de segurança. Nesse caso, **Boas-vindas do LinkedIn** no cartão informa que precisa da sua atenção e explica o motivo. Também há as opções **Pausar** e **Parar**.

A chave inicia o processo para alguém usando a ferramenta `start_linkedin_welcome`, com `name` e `linkedin_url` dessa pessoa.

## Sequências do LinkedIn

As sequências do LinkedIn ficam disponíveis quando você conecta o LinkedIn. Cada nova sequência fica desativada até você aprová-la. Se você já configurou as boas-vindas, as mensagens, as pessoas e a aprovação continuam salvas.

No cartão do LinkedIn em **Conexões**, abra **Sequências do LinkedIn**. Quando está fechada, ela mostra quantas sequências estão ativadas ou pausadas e quando será o próximo envio. Ela abre automaticamente quando uma sequência precisa da sua atenção; caso contrário, permanece como você deixou.

Se o navegador da sua Machine estiver ocupado ou não for possível acessar o LinkedIn, a sequência tenta de novo automaticamente: depois de meia hora, de duas horas e no próximo dia útil. Só então ela é pausada. Nada é enviado duas vezes: se não der para saber se algo foi enviado, não será enviado de novo.

### Quando uma sequência é pausada automaticamente

Ela avisa você uma vez, com uma tarefa e uma notificação em um dia útil: qual sequência foi pausada, o motivo, quantas pessoas estão aguardando e o botão para resolver o problema. Depois de três dias úteis, há um lembrete. A tarefa é fechada automaticamente quando a sequência volta a funcionar. A linha do LinkedIn em **Conexões** também mostra isso, por exemplo, "2 sequências pausadas".

- Não foi possível acessar o LinkedIn por um dia útil: ela tenta de novo uma vez por dia e continua quando conseguir. **Retomar** tenta imediatamente.
- Você saiu da conta do LinkedIn: toque em **Entrar no LinkedIn**. A sequência continua automaticamente algumas horas depois que você entrar.
- O limite definido pelo próprio LinkedIn foi atingido: a sequência continua automaticamente depois de uma semana. Primeiro, o limite diário da conta é reduzido pela metade. Aumente-o novamente em **Limites**.
- O LinkedIn pediu uma verificação de segurança: toque em **Abrir LinkedIn**, conclua a verificação e depois toque em **Retomar**. A sequência nunca continua sem você. Todas as sequências dessa conta do LinkedIn ficam pausadas, assim como a leitura de mudanças de cargo e aniversários, até o LinkedIn voltar a funcionar normalmente.
- Uma sequência que será retomada automaticamente informa quando isso acontecerá. Para mantê-la pausada até você tocar em **Retomar**, abra-a com **Editar** e toque em **Manter pausada**.
- **Enviar mensagens que você aprovar** foi desativado para o LinkedIn, em **Detalhes**. A sequência será retomada quando você ativar essa opção novamente.
- A conta do LinkedIn da sequência não está mais conectada: conecte o LinkedIn e aprove a sequência novamente em **Editar**.

Uma sequência que você pausou fica pausada até você retomá-la.

Se não for possível acessar repetidamente o perfil de apenas uma pessoa, a sequência continua sem ela. Em **Pessoas**, aparece "Não foi possível acessar, 2 tentativas". Adicione o link da pessoa novamente para tentar mais uma vez.

Toque em **Nova sequência** e escolha uma das três opções:

- **Enviar mensagem para conexões existentes (2 mensagens)**: uma mensagem e, mais tarde, uma segunda.
- **Conectar ou enviar mensagem, agradecer quando aceitarem**: uma etapa de **Mensagem ou convite** e uma mensagem de agradecimento até uma hora depois que a pessoa aceitar.
- **Dar boas-vindas a novos cadastros**: as boas-vindas do LinkedIn.

Cada etapa é um convite, uma solicitação de conexão com uma nota opcional ou uma mensagem. Uma etapa de **Mensagem ou convite** tem um único texto: ele é enviado como mensagem para alguém com quem você já está conectado e como nota da solicitação de conexão para qualquer outra pessoa. Por isso, o contador abaixo mostra o espaço disponível para a nota. A decisão é tomada no momento do envio: quem se conectar com você enquanto aguarda receberá a mensagem.

Uma etapa após a aceitação acontece naturalmente depois que a pessoa aceita. As outras etapas podem ser enviadas para qualquer pessoa, somente para conexões ou somente para quem não é uma conexão. Você pode defini-las para serem enviadas imediatamente, alguns minutos, horas ou dias após a etapa anterior, ou depois que a pessoa aceitar. Adicione, remova e reordene as etapas.

Coloque `first_name`, `name`, `company` ou `personal_line` entre chaves para preencher os campos. Se não houver um valor conhecido para algum deles, a pessoa será ignorada e o motivo aparecerá na lista.

Toque em **Aprovar e ativar**. A sequência é salva primeiro. Se algo impedir que ela seja ativada, a janela mostrará o que corrigir, no campo correspondente, e suas mensagens continuarão salvas. Os espaços reservados precisam estar entre chaves: `first_name` sem as chaves seria enviado como essa palavra, então não é aceito. Se fechar a janela com alterações não salvas, você precisará confirmar primeiro.

Alterar uma mensagem ou uma etapa pausa a sequência até você aprová-la de novo.

Um limite acima do permitido para sua conta não será aceito. Primeiro, aumente o limite em **Limites**, no cartão do LinkedIn.

Em **Pessoas**, toque em **Adicionar pessoas** e cole os links dos perfis do LinkedIn, um por linha, ou toque em **Enviar um CSV** com um link, nome e empresa por linha. Você pode adicionar até 500 pessoas por vez. A lista mostra a etapa e o estado de cada pessoa. **Parar** encerra a sequência de uma pessoa; **Remover** tira a pessoa da lista.

A lista informa quando uma etapa foi ignorada porque a condição não se aplicava, por exemplo: "Etapa 1 ignorada: não é uma conexão". Nada foi enviado nessa etapa. Se alguém for adicionado sem a linha personalizada necessária para as mensagens, a indicação **Sem linha personalizada: adicione uma para enviar** aparece imediatamente.

A sequência de uma pessoa para quando ela escreve para você, quando já recebeu um convite, quando o perfil não é encontrado, quando o perfil tem outro nome ou quando você toca em **Parar**.

Uma forma abreviada do primeiro nome conta como o mesmo nome, como Alex para Alexander ou Bob para Robert. As mensagens usam o nome com que a pessoa foi adicionada. Se a sequência de alguém parou porque o perfil tem outro nome, adicione a pessoa novamente usando o nome que aparece no perfil. A sequência continua de onde parou, e nada que já foi enviado será enviado de novo.

### Uma linha personalizada

Coloque `personal_line` entre chaves em uma nota de convite ou mensagem para escrever algo diferente para cada pessoa. Abaixo da nota, a janela mostra quantos caracteres ainda estão disponíveis.

Quem adiciona a pessoa escreve a linha: você, em um CSV com o cabeçalho `link,name,company,personal_line`, ou uma chave, junto com os dados de cada pessoa. Você aprova as mensagens ao redor da linha uma única vez. A linha é enviada exatamente como foi escrita, sem uma aprovação separada.

**Pessoas** mostra as mensagens de cada pessoa como serão enviadas, com a linha em negrito: primeiro a de quem precisa de uma linha, depois a de quem receberá a mensagem em seguida. Mais abaixo, toque em **Mostrar mensagens**. **Editar linha** altera a linha até ela ser enviada, e a sequência continua. **Parar** encerra a sequência para essa pessoa. Quem não tiver uma linha será ignorado. Toque em **Escrever linha** para continuar. Atividade mostra o que foi enviado.

A linha deve ser um único trecho de texto simples, com até 300 caracteres e sem espaços reservados ou links. Em uma nota de convite, ela precisa caber nos 200 caracteres permitidos pelo LinkedIn junto com o restante do texto. Isso é verificado quando você adiciona a linha.

### Limites e horários de envio

Os **Limites** na lista de sequências valem para toda a sua conta do LinkedIn, em todas as sequências, e incluem as respostas da Caixa de entrada:

- Solicitações de conexão: 20 por dia, 5 por hora
- Mensagens: 50 por dia, 10 por hora

Cada sequência também tem limites diários e por hora para novas pessoas, nunca acima dos limites da conta.

A sequência distribui os envios ao longo do horário de envio, que por padrão é seu horário de trabalho, a menos que você escolha outro. Mesmo uma etapa configurada para ser enviada imediatamente aguarda o horário e os limites. Cada sequência mostra o próximo envio planejado.

Em **Pessoas**, somente a pessoa programada para receber a próxima mensagem mostra "Envia às". Para as pessoas seguintes, aparece uma estimativa, arredondada para intervalos de cinco minutos para hoje ou amanhã, e apenas com o dia da semana para datas mais distantes. As estimativas podem mudar quando as pessoas respondem ou aceitam, ou quando outros envios usam os limites da conta. Não há estimativa para quem precisa de uma linha, está aguardando uma aceitação ou está muito longe na fila.

### Adicionar pessoas com sua chave de API

O Zapier, o Make ou seu próprio script podem adicionar pessoas usando uma chave de leitura e edição. Na sequência, em **Quem pode adicionar pessoas**, toque em **Nova chave**. Isso cria uma chave de leitura e edição com o nome da sequência, válida por um ano, e a seleciona. Copie a chave imediatamente: ela só aparece uma vez. Salve ou aprove de novo se a sequência estiver ativada. Uma chave criada em **Configurações**, **Apps** também aparece na mesma lista. Depois, envie uma solicitação por pessoa:

- `POST` para o endereço `/mcp` da sua Machine, com o cabeçalho `Authorization: Bearer` e sua chave, e `Content-Type: application/json`.
- O corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` são opcionais. Não inclua `personal_line` se as mensagens não o usarem. Quando o usarem, quem não tiver esse valor será ignorado, e a resposta informará isso.
- Adicionar alguém duas vezes não altera nada, nem mesmo a linha personalizada.
- Uma chave pode adicionar até 500 pessoas por dia. Pessoas que já estão na sequência não contam. Depois desse limite, a resposta informa quando será possível adicionar mais.

`list_linkedin_sequences` retorna os nomes das suas sequências, e `needs_personal_line` retorna os dados de uma delas quando as mensagens usam esse campo. Uma IA conectada no Ask pode usar as mesmas duas ferramentas. IAs conectadas com acesso de leitura e edição, como ChatGPT ou Claude, também aparecem em **Quem pode adicionar pessoas**. Se estiverem selecionadas, podem adicionar pessoas da mesma maneira.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha LinkedIn.
2. Escolha **Trabalho** (com a empresa) ou **Pessoal** e toque em **Conectar**.
3. Toque em **Entrar no LinkedIn** e entre pelo navegador da sua Machine. A conexão é feita automaticamente depois que você entrar.

Em uma Machine hospedada, você também pode usar a página de configuração em app.themachine.computer/setup: acesse **Mais fontes**, abra o LinkedIn, entre quando solicitado e toque em **Conectar**. No seu próprio computador, `assistant connect linkedin` faz o mesmo pelo terminal.

Uma segunda conta do LinkedIn terá seu próprio navegador. Se o LinkedIn desconectar sua Machine, consulte [Saiu da conta de um site](signed-out.md).

## Se o LinkedIn pedir um código

O LinkedIn costuma enviar um código por e-mail na primeira vez que sua Machine entra. Digite-o na janela de entrada, em **Código**, e toque em **Entrar**. A página fica aberta enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e toque em **Tentar de novo**. Se o LinkedIn mostrar uma verificação de robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, abra o LinkedIn, toque em **Detalhes** e depois em **Desconectar**. A leitura para. O que já foi importado permanece.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do LinkedIn na página de configuração.

## Sair da conta no LinkedIn

No LinkedIn, abra Configurações, Segurança e acesso à conta, Onde você está conectado e encerre a sessão do navegador da sua Machine.
