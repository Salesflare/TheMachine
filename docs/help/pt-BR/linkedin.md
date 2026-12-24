---
title: LinkedIn
area: connections
summary: Suas mensagens do LinkedIn, lidas no navegador da sua Machine, com a sessão iniciada. As respostas só são enviadas depois que você aprova.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, machine/people/linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 9900d0d2cebeedc5
---
## O que ela lê

Suas mensagens do LinkedIn. Sua Machine as lê de vez em quando, durante o dia, no navegador dela, com a sessão iniciada como você. Ela não marca nada como lido. Também recebe respostas em conversas que você arquivou e solicitações de mensagem. O spam fica de fora.

Arquivos, fotos, GIFs, vídeos e mensagens de voz aparecem abaixo da mensagem na [Caixa de entrada](inbox.md) e nas tarefas. Toque em um anexo para abrir a conversa no LinkedIn. As revisões e as IAs conectadas podem identificar o que foi anexado. Sua Machine não baixa os anexos.

Os arquivos mostram o nome e o tamanho quando o LinkedIn fornece essas informações. Publicações compartilhadas, perfis e mensagens encaminhadas são identificados quando o LinkedIn inclui o título.

Se sua Machine receber uma mensagem do LinkedIn primeiro por meio das [Notificações do Android](android.md), ela poderá verificar o LinkedIn mais cedo durante o dia. Ela faz no máximo uma verificação extra a cada cinco minutos por conexão. Se o navegador estiver ocupado, ela tenta de novo em pouco tempo. A mensagem completa substitui a prévia na [Caixa de entrada](inbox.md).

Na [Caixa de entrada](inbox.md), **Lida** indica a última mensagem que o LinkedIn informa como lida. A Machine usa apenas as confirmações que o LinkedIn fornece durante a sincronização normal. Se o LinkedIn não compartilhar uma confirmação, o marcador **Lida** não aparece.

## Cargos e empresas

Sua Machine também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, com base na sua lista de Conexões. Ela não abre os perfis nem adiciona pessoas. Quando o cargo ou a empresa de alguém muda, a linha do tempo dessa pessoa mostra a alteração, como "Agora é Head of Sales na Acme, antes era Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. Sua Machine identifica a pessoa pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que o nome completo pertença a apenas uma pessoa no seu Graph. A página da pessoa também mostra há quanto tempo vocês estão conectados.

A leitura é bem lenta: uma página por vez, com intervalos de alguns minutos, algumas dezenas de páginas por dia e somente durante o dia. Cerca de 3.000 conexões levam aproximadamente quatro dias. Se o LinkedIn impedir o acesso, ela para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) ou uma mensagem que você aprova em uma tarefa. A resposta começa quando você pressiona **Enviar**, seja na Caixa de entrada ou em uma tarefa, e as respostas são enviadas em ordem pelo navegador da sua Machine com a sessão iniciada. As respostas podem reutilizar uma aba em segundo plano enquanto sua Machine lê mensagens mais antigas. Se o LinkedIn não confirmar uma resposta, sua Machine verifica se ela foi enviada sem enviá-la de novo.

Quando um rascunho é endereçado a um perfil, a prévia de envio inclui um link para o identificador público do destinatário ou mostra **Perfil do LinkedIn** se o identificador for desconhecido.

A Boas-vindas do LinkedIn abaixo segue o próprio cronograma depois que você aprova os textos.

O LinkedIn não oferece uma forma oficial de fazer isso. É muito improvável que a leitura e o envio ocasional de uma mensagem aprovada por você causem problemas. Envios em massa ou automatizados podem levar ao bloqueio da conta.

As reações aparecem na mensagem correspondente. Passe o cursor sobre uma mensagem ou toque nela e segure para reagir pela sua conta do LinkedIn conectada. Selecione o mesmo emoji de novo para removê-lo.

## Boas-vindas do LinkedIn

A predefinição **Dar boas-vindas a novos cadastros** em **Sequências do LinkedIn** dá as boas-vindas às pessoas adicionadas por uma das suas conexões, como uma etapa de cadastro no Zapier: uma solicitação de conexão com uma nota, depois uma mensagem duas horas após a aceitação e outra três dias depois.

Use **Dar boas-vindas a novos cadastros** em **Sequências do LinkedIn** para configurar esse recurso. Se as sequências estiverem desativadas, use as boas-vindas independentes:

1. No cartão do LinkedIn em **Conexões**, abra **Boas-vindas do LinkedIn** e pressione **Configurar**.
2. Escreva a nota e as duas mensagens. Coloque `first_name` entre chaves em qualquer um dos três campos para inserir o primeiro nome da pessoa. O contador da nota estima o tamanho considerando um primeiro nome longo.
3. Defina o limite diário de convites. Em **Adiciona pessoas**, escolha a chave que adiciona pessoas. Se você não tiver uma chave de leitura e edição, siga as instruções de **Adicionar uma chave** em **Configurações**, **Apps**.
4. Pressione **Aprove e ative**.

A partir daí, as mensagens são enviadas automaticamente durante seu horário de trabalho. O recurso ignora as pessoas com quem você já está conectado ou para quem já enviou um convite, e para de enviar para alguém se essa pessoa escrever para você ou se o perfil dela estiver com outro nome. Cada convite e mensagem aparece em Atividade.

Se você alterar um texto, o envio será pausado até que você aprove de novo. O envio também será pausado se o LinkedIn desconectar sua Machine ou pedir uma verificação de segurança. Nesse caso, **Boas-vindas do LinkedIn** no cartão informa que precisa de você e explica o motivo. Você também pode **Pausar** ou **Parar**.

A chave inicia o recurso para alguém usando a ferramenta `start_linkedin_welcome`, com `name` e `linkedin_url`.

## Sequências do LinkedIn

As sequências do LinkedIn ficam disponíveis quando você conecta o LinkedIn. Cada sequência nova fica desativada até que você a aprove. Se você já configurou as boas-vindas, os textos, as pessoas e a aprovação existentes serão mantidos.

No cartão do LinkedIn em **Conexões**, abra **Sequências do LinkedIn**. Quando está fechado, mostra quantas sequências estão ativadas ou pausadas e quando será o próximo envio. Ele abre automaticamente quando uma sequência precisa da sua atenção. Caso contrário, fica como você deixou.

Se o navegador da sua Machine estiver ocupado ou reiniciando, uma sequência aguardará e tentará de novo automaticamente. Ela só será pausada quando você precisar fazer algo: abra-a com **Editar** para ver o motivo e pressione **Retomar** depois de resolver o problema.

Pressione **Nova sequência** e escolha uma das três opções:

- **Enviar mensagem para conexões existentes (2 mensagens)**: uma mensagem e outra mais tarde.
- **Conectar ou enviar mensagem, agradecer quando aceitarem**: uma etapa **Mensagem ou convite** e uma mensagem de agradecimento até uma hora depois que aceitarem.
- **Dar boas-vindas a novos cadastros**: as boas-vindas do LinkedIn.

Cada etapa é um convite, uma solicitação de conexão com uma nota opcional ou uma mensagem. Uma etapa **Mensagem ou convite** tem um único texto: ele é enviado como mensagem para alguém com quem você está conectado e como nota da solicitação de conexão para qualquer outra pessoa. Por isso, o contador abaixo mostra o espaço disponível para a nota. O tipo de envio é definido no momento do envio. Se alguém se conectar com você enquanto espera, receberá a mensagem.

Uma etapa posterior à aceitação vem logo depois dela. Cada uma das outras etapas pode ser enviada para qualquer pessoa, apenas para quem já está conectado ou apenas para quem ainda não está conectado. Ela pode ser enviada imediatamente, alguns minutos, horas ou dias depois da etapa anterior, ou depois que a pessoa aceitar. Adicione, remova e reordene as etapas.

Coloque `first_name`, `name`, `company` ou `personal_line` entre chaves para preencher esses campos. Se alguém não tiver um dos valores, essa pessoa será ignorada, e o motivo aparecerá na lista.

Pressione **Aprove e ative**. Primeiro, a sequência é salva. Se algo impedir que ela seja ativada, a janela mostrará o que você precisa corrigir, no campo correspondente, e seus textos continuarão salvos. Um marcador precisa estar entre chaves: `first_name` sem as chaves seria enviado como essa palavra, então não é aceito. Se você fechar a janela com alterações não salvas, será perguntado se quer continuar.

Se você alterar um texto ou uma etapa, a sequência será pausada até que você aprove de novo.

Um limite acima do permitido na sua conta não será aceito. Primeiro, aumente-o em **Limites** no cartão do LinkedIn.

Em **Pessoas**, pressione **Adicionar pessoas** e cole links de perfis do LinkedIn, um por linha, ou **Enviar um CSV** com um link, um nome e uma empresa por linha. Você pode adicionar até 500 pessoas de cada vez. A lista mostra a etapa e o status de cada pessoa. **Parar** encerra a sequência de uma pessoa; **Remover** exclui a pessoa da lista.

A lista informa quando uma etapa foi ignorada porque a condição não se aplicava, como "Etapa 1 ignorada: não está conectado". Nenhuma mensagem foi enviada nessa etapa. Se alguém for adicionado sem a linha personalizada necessária nas mensagens, a lista mostrará **Sem linha personalizada: adicione uma para enviar** imediatamente.

A sequência de uma pessoa para quando ela escreve para você, quando já recebeu um convite, quando o perfil não é encontrado, quando o perfil está com outro nome ou quando você pressiona **Parar**.

Uma forma abreviada do primeiro nome conta como o mesmo nome, como Alex para Alexander ou Bob para Robert. As mensagens usam o nome com que a pessoa foi adicionada. Se a sequência de alguém parar porque o perfil está com outro nome, adicione essa pessoa de novo com o nome que aparece no perfil. A sequência continua de onde parou, e nada que já foi enviado será enviado de novo.

### Uma linha personalizada

Coloque `personal_line` entre chaves em uma nota de convite ou mensagem para escrever algo diferente para cada pessoa. Abaixo da nota, a janela mostra quantos caracteres ainda estão disponíveis.

Quem adiciona a pessoa escreve a linha: você, em um CSV com o cabeçalho `link,name,company,personal_line`, ou uma chave, junto com cada pessoa. Você aprova os textos que acompanham a linha uma vez. A linha em si é enviada como foi escrita, sem uma aprovação separada.

**Pessoas** mostra as mensagens de cada pessoa como serão enviadas, com a linha em negrito: primeiro, a de quem precisa de uma linha, depois a de quem vem em seguida. Mais abaixo, pressione **Mostrar mensagens**. **Editar linha** permite alterá-la até que seja enviada, sem interromper a sequência. **Parar** encerra a sequência dessa pessoa. Quem não tiver uma linha será ignorado. Pressione **Escrever linha** para continuar. Atividade mostra o que foi enviado.

A linha precisa ter apenas uma linha de texto simples, com até 300 caracteres e sem marcadores ou links. Em uma nota de convite, ela precisa caber nos 200 caracteres permitidos pelo LinkedIn junto com o restante do texto. Isso é verificado quando você adiciona a linha.

### Limites e horários de envio

Os **Limites** na lista de sequências valem para toda a sua conta do LinkedIn, em todas as sequências, e incluem as respostas enviadas pela Caixa de entrada:

- Solicitações de conexão: 20 por dia, 5 por hora
- Mensagens: 50 por dia, 10 por hora

Cada sequência também tem seu próprio limite diário e por hora para novas pessoas, que nunca pode ultrapassar o limite da conta.

Uma sequência distribui os envios ao longo dos horários de envio, que correspondem ao seu horário de trabalho, a menos que você escolha outros. Mesmo uma etapa configurada para ser enviada imediatamente aguarda os horários e limites disponíveis. Cada sequência mostra o próximo envio planejado.

Em **Pessoas**, apenas a pessoa que está programada para ser a próxima mostra "Envia às". Para as pessoas seguintes, aparece uma estimativa, arredondada para cinco minutos para hoje ou amanhã, e apenas com o dia da semana para datas mais distantes. As estimativas podem mudar quando as pessoas respondem ou aceitam, ou quando outros envios usam os limites da conta. Não há estimativa para quem precisa de uma linha, está esperando uma aceitação ou está muito longe na fila.

### Adicionar pessoas com sua chave de API

O Zapier, o Make ou seu próprio script pode adicionar pessoas usando uma chave de leitura e edição. Na sequência, em **Quem pode adicionar pessoas**, pressione **Nova chave**. Será criada uma chave de leitura e edição com o nome da sequência, válida por um ano, e ela será selecionada. Copie a chave imediatamente: ela só aparece uma vez. Salve ou aprove de novo se a sequência estiver ativada. Uma chave criada em **Configurações**, **Apps** também aparece na mesma lista. Depois, envie uma solicitação por pessoa:

- `POST` para o endereço `/mcp` da sua Machine, com o cabeçalho `Authorization: Bearer` e sua chave, e `Content-Type: application/json`.
- O corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` são opcionais. Omita `personal_line` quando os textos não o usarem. Quando o usarem, quem não tiver um será ignorado, e a resposta informará isso.
- Se você adicionar alguém duas vezes, nada muda, nem mesmo a linha dessa pessoa.
- Uma chave pode adicionar até 500 pessoas por dia. Quem já estiver na sequência não entra nessa contagem. Depois desse limite, a resposta informa quando você poderá adicionar mais pessoas.

`list_linkedin_sequences` retorna os nomes das suas sequências, e `needs_personal_line` retorna os nomes daquelas cujos textos usam esse campo. Uma IA conectada no Ask pode usar as mesmas duas ferramentas. As IAs conectadas com acesso de leitura e edição, como ChatGPT ou Claude, também aparecem em **Quem pode adicionar pessoas**. Se estiverem selecionadas, poderão adicionar pessoas da mesma forma.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha LinkedIn.
2. Escolha **Trabalho** (com a empresa) ou **Pessoal**, depois pressione **Conectar**.
3. Pressione **Entrar no LinkedIn** e entre no LinkedIn pelo navegador da sua Machine. A conexão é feita automaticamente quando você entra.

Em uma Machine hospedada, você também pode usar a página de configuração em app.themachine.computer/setup: acesse **Mais fontes**, abra o LinkedIn, entre quando solicitado e pressione **Conectar**. No seu próprio computador, `assistant connect linkedin` faz o mesmo no terminal.

Uma segunda conta do LinkedIn terá um navegador próprio. Se o LinkedIn desconectar sua Machine, consulte [Sessão encerrada em um site](signed-out.md).

## Se o LinkedIn pedir um código

Na primeira vez que sua Machine entrar, o LinkedIn costuma enviar um código por e-mail. Digite-o na janela de entrada, em **Código**, e pressione **Entrar**. A página permanece aberta enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e pressione **Tentar de novo**. Se o LinkedIn mostrar uma verificação para confirmar que você não é um robô, conclua-a no navegador da sua Machine.

## Desconectar

- No painel: abra **Conexões**, abra o LinkedIn, selecione **Detalhes** e depois **Desconectar**. A leitura será interrompida. O que já foi importado será mantido.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do LinkedIn na página de configuração.

## Sair do LinkedIn

No LinkedIn, abra Configurações, Entrar e segurança, Onde você está conectado e encerre a sessão do navegador da sua Machine.
