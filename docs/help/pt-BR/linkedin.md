---
title: LinkedIn
area: connections
summary: Suas mensagens do LinkedIn, lidas no navegador da sua Machine, conectado à sua conta. As respostas só são enviadas depois que você aprova.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: dcd941fe557c4f75
---
## O que ela lê

Suas mensagens do LinkedIn. A sua Machine lê as mensagens de vez em quando, durante o dia, no navegador dela, conectado à sua conta. Ela não marca nenhuma mensagem como lida. As respostas em conversas que você arquivou e as solicitações de mensagem também chegam. Mensagens de spam não aparecem.

Arquivos, fotos, GIFs, vídeos e mensagens de voz aparecem abaixo da mensagem na [Caixa de entrada](inbox.md) e nas tarefas. Toque em um anexo para abrir a conversa no LinkedIn. As revisões e as IAs conectadas conseguem ver o que foi anexado. Sua Machine não baixa os anexos.

Quando o LinkedIn informa, os arquivos aparecem com nome e tamanho. Publicações compartilhadas, perfis e mensagens encaminhadas aparecem identificados pelo título, se o LinkedIn o incluir.

Se sua Machine receber uma mensagem do LinkedIn primeiro por meio das [Notificações do Android](android.md), ela poderá verificar o LinkedIn mais cedo durante o dia. Ela faz no máximo uma verificação extra a cada cinco minutos por conexão. Se o navegador estiver ocupado, ela tenta de novo em instantes. A mensagem completa substitui a prévia na [Caixa de entrada](inbox.md).

Na [Caixa de entrada](inbox.md), **Lida** indica a última mensagem que o LinkedIn informa como lida. A Machine usa apenas as confirmações que o LinkedIn fornece durante a sincronização normal. Se o LinkedIn não compartilhar uma confirmação, o marcador **Lida** não aparece.

## Cargos e empresas

A sua Machine também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, com base na sua lista de Conexões. Ela não abre os perfis nem adiciona novas pessoas. Quando o cargo ou a empresa de alguém muda, isso aparece na linha do tempo, por exemplo: "Agora é Head of Sales na Acme, antes era Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. A Machine encontra a pessoa pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que o nome completo pertença a uma única pessoa no seu Graph. A página dessa pessoa também mostra desde quando vocês estão conectados.

A leitura é bem lenta: uma página por vez, com intervalos de alguns minutos, algumas dezenas de páginas por dia e somente durante o dia. Cerca de 3.000 conexões levam aproximadamente quatro dias. Se o LinkedIn impedir o acesso, a leitura para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) ou uma mensagem que você aprova em uma tarefa. A resposta começa quando você pressiona **Enviar**, seja na Caixa de entrada ou em uma tarefa, e as respostas são enviadas em ordem pelo navegador da sua Machine, conectado à sua conta. As respostas podem reutilizar uma aba em segundo plano enquanto sua Machine lê mensagens mais antigas. Se o LinkedIn não confirmar o envio, sua Machine verifica se a mensagem foi enviada, sem enviá-la de novo.

Quando um rascunho é endereçado a um perfil, a prévia de envio inclui um link para o nome de usuário público do destinatário ou mostra **Perfil do LinkedIn** se o nome de usuário for desconhecido.

As boas-vindas do LinkedIn abaixo seguem a programação própria depois que você aprova as mensagens.

O LinkedIn não oferece uma forma oficial de fazer isso. É muito improvável que a leitura e o envio ocasional de uma mensagem aprovada por você causem problemas. O envio em massa ou automatizado pode bloquear uma conta.

As reações aparecem na mensagem correspondente. Passe o cursor sobre uma mensagem ou mantenha o dedo pressionado para reagir com a sua conta do LinkedIn conectada. Selecione o mesmo emoji novamente para removê-lo.

## Boas-vindas do LinkedIn

A predefinição **Dar boas-vindas a novos cadastros** em **Sequências do LinkedIn** dá as boas-vindas às pessoas adicionadas por uma conexão sua, como uma etapa de cadastro no Zapier: um convite para se conectar com uma nota, depois uma mensagem 2 horas após a aceitação e outra 3 dias depois.

Use **Dar boas-vindas a novos cadastros** em **Sequências do LinkedIn** para configurar esse recurso. Se as sequências estiverem desativadas, use as boas-vindas independentes:

1. No cartão do LinkedIn em **Conexões**, abra **Boas-vindas do LinkedIn** e pressione **Configurar**.
2. Escreva a nota e as duas mensagens. Coloque `first_name` entre chaves em qualquer um dos três campos para inserir o primeiro nome da pessoa. O contador da nota estima o tamanho considerando um primeiro nome longo.
3. Defina o limite diário de convites. Em **Adiciona pessoas**, escolha a chave que adiciona pessoas. Se você não tiver uma chave Read & edit, siga **Adicionar uma chave** em **Configurações**, **Apps**.
4. Pressione **Aprove e ative**.

A partir daí, as mensagens são enviadas automaticamente durante seu horário de trabalho. O recurso ignora pessoas com quem você já está conectado ou para quem já enviou um convite, e para de enviar para alguém quando essa pessoa escreve para você ou quando o perfil tem outro nome. Cada convite e mensagem aparece em Atividade.

Alterar uma mensagem pausa o recurso até você aprovar novamente. Isso também pausa o recurso, assim como quando o LinkedIn desconecta sua Machine ou pede uma verificação de segurança. Nesse caso, **Boas-vindas do LinkedIn** no cartão informa que você precisa agir e explica o motivo. Também há as opções **Pausar** e **Parar**.

A chave inicia o recurso para alguém com a ferramenta `start_linkedin_welcome`, fornecendo `name` e `linkedin_url`.

## Sequências do LinkedIn

As sequências do LinkedIn ficam disponíveis quando você conecta o LinkedIn. Cada nova sequência fica desativada até você aprová-la. Se você já configurou as boas-vindas, as mensagens, as pessoas e a aprovação são mantidas.

No cartão do LinkedIn em **Conexões**, abra **Sequências do LinkedIn**. Quando fechada, a seção informa quantas sequências estão ativadas ou pausadas e quando será o próximo envio. Ela abre automaticamente quando uma sequência precisa da sua atenção. Caso contrário, fica como você deixou.

Se o navegador da sua Machine estiver ocupado ou reiniciando, a sequência espera e tenta de novo automaticamente. Ela só pausa quando você precisa agir: abra com **Editar** para ver o motivo e pressione **Retomar** depois de resolver o problema.

Pressione **Nova sequência** e escolha uma das três opções:

- **Enviar mensagem para conexões existentes (2 mensagens)**: uma mensagem e outra depois.
- **Conectar ou enviar mensagem, agradecer quando aceitarem**: uma etapa **Mensagem ou convite** e uma mensagem de agradecimento até uma hora após a aceitação.
- **Dar boas-vindas a novos cadastros**: as boas-vindas do LinkedIn.

Cada etapa é um convite, uma solicitação de conexão com uma nota opcional ou uma mensagem. A etapa **Mensagem ou convite** tem um único texto: ele é enviado como mensagem para quem já está conectado com você e como nota do convite para as outras pessoas. Por isso, o contador abaixo mostra o espaço disponível para a nota. O tipo de envio é decidido na hora. Se alguém se conectar com você enquanto espera, receberá a mensagem.

Uma etapa definida para acontecer depois da aceitação vem logo após ela. Qualquer outra etapa pode ser enviada para qualquer pessoa, somente para conexões ou somente para quem ainda não é uma conexão, imediatamente ou alguns minutos, horas ou dias depois da etapa anterior ou da aceitação. Você pode adicionar, remover e reordenar etapas.

Coloque `first_name`, `name`, `company` ou `personal_line` entre chaves para preencher esses campos. Quem não tiver um valor conhecido para algum deles será ignorado, e o motivo aparecerá na lista.

Pressione **Aprove e ative**. A sequência é salva primeiro. Se algo impedir que ela seja ativada, a janela mostra o que corrigir no campo correspondente, e suas mensagens continuam salvas. Um espaço reservado precisa estar entre chaves: `first_name` sem as chaves seria enviado como essa palavra, então não é aceito. Se você fechar a janela com alterações não salvas, será perguntado se quer mesmo sair.

Alterar uma mensagem ou etapa pausa a sequência até você aprová-la novamente.

Um limite acima do permitido pela sua conta não é aceito. Primeiro, aumente-o em **Limites** no cartão do LinkedIn.

Em **Pessoas**, pressione **Adicionar pessoas** e cole links de perfis do LinkedIn, um por linha, ou **Enviar um CSV** com um link, nome e empresa por linha. Você pode adicionar até 500 pessoas por vez. A lista mostra a etapa e o status de cada pessoa. **Parar** encerra a sequência de uma pessoa. **Remover** tira a pessoa da lista.

A lista informa quando uma etapa foi ignorada porque a condição não se aplicava, como em "Etapa 1 ignorada: não é uma conexão". Nada foi enviado nessa etapa. Se alguém for adicionado sem a linha personalizada necessária para as mensagens, verá **Sem linha personalizada: adicione uma para enviar** imediatamente.

A sequência de uma pessoa para quando ela escreve para você, quando já recebeu um convite, quando o perfil não é encontrado, quando o perfil tem outro nome ou quando você pressiona **Parar**.

Uma forma abreviada do primeiro nome conta como o mesmo nome, como Alex para Alexander ou Bob para Robert. As mensagens usam o nome com que a pessoa foi adicionada. Se a sequência de alguém parou porque o perfil tem outro nome, adicione essa pessoa novamente com o nome usado no perfil. A sequência continua de onde parou, sem reenviar nada que já tenha sido enviado.

### Uma linha personalizada

Coloque `personal_line` entre chaves em uma nota de convite ou mensagem para escrever algo diferente para cada pessoa. Abaixo da nota, a janela mostra quantos caracteres ainda cabem nela.

Quem adiciona a pessoa escreve a linha: você, em um CSV com o cabeçalho `link,name,company,personal_line`, ou uma chave, junto com cada pessoa. Você aprova uma vez as mensagens que vêm antes e depois da linha. A linha é enviada como foi escrita, sem uma aprovação separada.

Em **Pessoas**, as mensagens de cada pessoa aparecem como serão enviadas, com a linha em negrito: primeiro, a pessoa que precisa de uma linha; depois, quem vem a seguir. Mais abaixo, pressione **Mostrar mensagens**. **Editar linha** altera a linha até que ela seja enviada, sem interromper a sequência. **Parar** encerra a sequência dessa pessoa. Quem não tiver uma linha será ignorado. Pressione **Escrever linha** para que a sequência continue. Atividade mostra o que foi enviado.

A linha deve ser um texto simples em uma única linha, com até 300 caracteres, sem espaços reservados nem links. Em uma nota de convite, ela precisa caber no limite de 200 caracteres do LinkedIn junto com o restante do texto. Isso é verificado quando você adiciona a linha.

### Limites e horários de envio

Os **Limites** na lista de sequências valem para toda a sua conta do LinkedIn, em todas as sequências, e incluem as respostas da Caixa de entrada:

- Solicitações de conexão: 20 por dia, 5 por hora
- Mensagens: 50 por dia, 10 por hora

Cada sequência também tem seu próprio limite diário e por hora para novas pessoas, nunca acima do limite da conta.

A sequência distribui os envios ao longo dos horários de envio, que correspondem ao seu horário de trabalho, a menos que você escolha outros. Mesmo uma etapa configurada para ser enviada imediatamente espera até que haja horário e limite disponíveis. Cada sequência mostra o próximo envio planejado.

Em **Pessoas**, somente a pessoa programada para ser a próxima mostra "Envia às". Para as pessoas seguintes, aparece uma estimativa, arredondada para intervalos de cinco minutos para hoje ou amanhã, e apenas com o dia da semana para datas mais distantes. As estimativas podem mudar quando alguém responde ou aceita, ou quando outros envios usam os limites da conta. Pessoas que precisam de uma linha, estão esperando uma aceitação ou têm uma data muito distante não têm estimativa.

### Adicionar pessoas com sua chave de API

O Zapier, o Make ou um script seu podem adicionar pessoas com uma chave Read & edit. Na sequência, em **Quem pode adicionar pessoas**, pressione **Nova chave**. É criada uma chave Read & edit com o nome da sequência, válida por um ano e já selecionada. Copie a chave imediatamente: ela só aparece uma vez. Salve ou aprove novamente se a sequência estiver ativada. Uma chave criada em **Configurações**, **Apps** também aparece na mesma lista. Em seguida, envie uma solicitação por pessoa:

- `POST` para o endereço `/mcp` da sua Machine, com o cabeçalho `Authorization: Bearer` e sua chave, e `Content-Type: application/json`.
- O corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` são opcionais. Não inclua `personal_line` se as mensagens não usarem esse campo. Se as mensagens usarem esse campo, quem não tiver um será ignorado, e a resposta explicará o motivo.
- Adicionar alguém duas vezes não muda nada, nem mesmo a linha dessa pessoa.
- Uma chave pode adicionar até 500 pessoas por dia. Pessoas que já estão na sequência não contam. Depois desse limite, a resposta informa quando será possível adicionar mais pessoas.

`list_linkedin_sequences` informa os nomes das suas sequências e `needs_personal_line` identifica uma sequência cujas mensagens usam esse campo. Uma IA conectada no Ask pode usar as mesmas duas ferramentas. IAs conectadas com acesso Read & edit, como ChatGPT ou Claude, também aparecem em **Quem pode adicionar pessoas**. Se estiverem selecionadas, podem adicionar pessoas da mesma forma.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha LinkedIn.
2. Escolha **Trabalho** (com a empresa) ou **Pessoal** e pressione **Conectar**.
3. Pressione **Entrar no LinkedIn** e entre pelo navegador da sua Machine. A conexão é feita automaticamente quando você entra.

Em uma Machine hospedada, você também pode usar a página de configuração em app.themachine.computer/setup: acesse **Mais fontes**, abra LinkedIn, entre quando solicitado e pressione **Conectar**. No seu próprio computador, `assistant connect linkedin` faz a mesma coisa no terminal.

Uma segunda conta do LinkedIn tem seu próprio navegador. Se o LinkedIn desconectar sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Se o LinkedIn pedir um código

Na primeira vez que sua Machine entrar, o LinkedIn costuma enviar um código por e-mail. Digite-o na janela de entrada, em **Código**, e pressione **Entrar**. A página permanece aberta enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e pressione **Tentar de novo**. Se o LinkedIn mostrar uma verificação de robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, abra LinkedIn, **Detalhes** e, depois, **Desconectar**. A leitura para, mas o que já foi importado continua disponível.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do LinkedIn na página de configuração.

## Sair da conta no LinkedIn

No LinkedIn, abra Configurações, Acesso e segurança, Onde você está conectado e encerre a sessão do navegador da sua Machine.
