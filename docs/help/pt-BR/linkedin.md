---
title: LinkedIn
area: connections
summary: Suas mensagens do LinkedIn, lidas no navegador da sua Machine com sua conta conectada. As respostas só são enviadas depois que você aprova.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 0a794613ad97357f
---
## O que ela lê

Suas mensagens do LinkedIn. Ela as lê de vez em quando, durante suas horas acordado, no navegador da sua Machine, com sua conta conectada. Não marca nenhuma como lida. As respostas em conversas arquivadas e as solicitações de mensagem também são recebidas. O spam fica de fora.

Arquivos, fotos, GIFs, vídeos e mensagens de voz aparecem abaixo da mensagem na [Caixa de entrada](inbox.md) e nas tarefas. Toque em um anexo para abrir a conversa no LinkedIn. As revisões e as IAs conectadas podem ver o que foi anexado. Sua Machine não baixa os anexos.

Quando o LinkedIn informa o nome e o tamanho dos arquivos, eles aparecem. Publicações compartilhadas, perfis e mensagens encaminhadas são identificados quando o LinkedIn inclui o título.

Se sua Machine receber primeiro uma mensagem do LinkedIn pelas [Notificações do Android](android.md), ela poderá verificar o LinkedIn mais cedo durante suas horas acordado. Ela faz no máximo uma verificação extra a cada cinco minutos por conexão. Se o navegador estiver ocupado, tenta de novo em instantes. A mensagem completa substitui a prévia na [Caixa de entrada](inbox.md).

Na [Caixa de entrada](inbox.md), **Lida** marca a última mensagem que o LinkedIn informa como lida. A Machine usa apenas as confirmações que o LinkedIn fornece durante a sincronização normal. Se o LinkedIn não compartilhar uma confirmação, o indicador **Lida** não aparece.

## Cargos e empresas

Ela também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, a partir da sua lista de conexões. Não abre os perfis nem adiciona pessoas. Quando o cargo ou a empresa de alguém muda, isso aparece na linha do tempo, por exemplo: "Agora é Head of Sales na Acme, antes era Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. Ela encontra as pessoas pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que o nome completo pertença a uma única pessoa no seu Graph. A página da pessoa também mostra desde quando vocês estão conectados.

A leitura é bem lenta: uma página por vez, com intervalos de alguns minutos, algumas dezenas de páginas por dia e somente durante o dia. Cerca de 3.000 conexões levam aproximadamente quatro dias. Se o LinkedIn impedir o acesso, ela para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) ou uma mensagem que você aprova em uma tarefa. A resposta começa quando você pressiona **Enviar**, seja na Caixa de entrada ou em uma tarefa, e as respostas são enviadas em ordem pelo navegador da sua Machine com sua conta conectada. As respostas podem reutilizar uma aba em segundo plano enquanto sua Machine lê mensagens mais antigas. Se o LinkedIn não confirmar uma resposta, sua Machine verifica se ela foi enviada, sem enviá-la de novo.

Quando um rascunho é endereçado a um perfil, a prévia do envio contém um link para o identificador público do destinatário ou mostra **Perfil do LinkedIn** se o identificador for desconhecido.

A Boas-vindas do LinkedIn abaixo segue a própria programação depois que você aprova os textos.

O LinkedIn não oferece uma forma oficial de fazer isso. É muito improvável que a leitura e o envio ocasional de uma mensagem aprovada por você causem problemas. O envio em massa ou automatizado pode levar ao bloqueio da conta.

As reações aparecem na mensagem correspondente. Passe o cursor sobre uma mensagem ou mantenha-a pressionada para reagir pela sua conta do LinkedIn conectada. Escolha o mesmo emoji de novo para removê-lo.

## Boas-vindas do LinkedIn

A opção **Dar boas-vindas a novos cadastros** nas **Sequências do LinkedIn** dá as boas-vindas às pessoas adicionadas por uma das suas conexões, como uma etapa de cadastro no Zapier: um convite de conexão com uma nota, seguido de uma mensagem 2 horas depois que a pessoa aceitar e outra 3 dias depois.

Use **Dar boas-vindas a novos cadastros** nas **Sequências do LinkedIn** para configurar. Se as sequências estiverem desativadas, use as boas-vindas independentes:

1. No cartão do LinkedIn em **Conexões**, abra **Boas-vindas do LinkedIn** e pressione **Configurar**.
2. Escreva a nota e as duas mensagens. Coloque `first_name` entre chaves em qualquer uma das três caixas para inserir o primeiro nome da pessoa. O contador da nota estima o tamanho usando um primeiro nome comprido.
3. Defina o limite diário de convites. Em **Adiciona pessoas**, escolha a chave que adiciona pessoas. Se você não tiver uma chave de leitura e edição, siga as instruções de **Adicionar uma chave** em **Configurações**, **Apps**.
4. Pressione **Aprove e ative**.

Depois disso, as mensagens são enviadas automaticamente durante seu horário de trabalho. A sequência ignora pessoas com quem você já está conectado ou para quem já enviou um convite, e para de enviar mensagens para alguém quando essa pessoa escreve para você ou quando o nome no perfil é diferente. Cada convite e mensagem aparece em Atividade.

Se você alterar um texto, a sequência será pausada até você aprová-la novamente. Uma revisão cuidadosa também a pausa, assim como quando o LinkedIn desconecta sua Machine ou solicita uma verificação de segurança. Nesse caso, **Boas-vindas do LinkedIn** no cartão informa que precisa da sua atenção e explica o motivo. As opções **Pausar** e **Parar** também ficam disponíveis.

A chave inicia a sequência para alguém com a ferramenta `start_linkedin_welcome`, fornecendo `name` e `linkedin_url`.

## Sequências do LinkedIn

As sequências do LinkedIn ficam disponíveis quando você conecta sua conta do LinkedIn. Cada sequência nova fica desativada até você aprová-la. Se você já configurou as boas-vindas, os textos, as pessoas e a aprovação existentes são mantidos.

No cartão do LinkedIn em **Conexões**, abra **Sequências do LinkedIn**. Quando está fechada, a seção informa quantas sequências estão ativas ou pausadas e quando será o próximo envio. Ela abre automaticamente quando uma sequência precisa da sua atenção. Caso contrário, permanece como você a deixou.

Pressione **Nova sequência** e escolha uma das três opções:

- **Enviar mensagem para conexões existentes (2 mensagens)**: uma mensagem e, depois, outra.
- **Conectar ou enviar mensagem, agradecer quando aceitarem**: uma etapa de **Mensagem ou convite** e uma mensagem de agradecimento até uma hora depois que a pessoa aceitar.
- **Dar boas-vindas a novos cadastros**: as boas-vindas do LinkedIn.

Cada etapa é um convite, uma solicitação de conexão com uma nota opcional ou uma mensagem. Uma etapa de **Mensagem ou convite** tem um único texto: ele é enviado como mensagem para alguém com quem você já está conectado e como nota do convite de conexão para qualquer outra pessoa. Por isso, o contador abaixo mostra o espaço disponível para a nota. A decisão é tomada no momento do envio. Se alguém se conectar com você enquanto espera, receberá a mensagem.

Uma etapa definida para depois que a pessoa aceitar vem naturalmente após o convite. Cada uma das outras etapas pode ser enviada para qualquer pessoa, somente para quem já está conectado ou somente para quem ainda não está. Ela pode ser enviada imediatamente, alguns minutos, horas ou dias depois da etapa anterior, ou depois que a pessoa aceitar. Você pode adicionar, remover e reordenar etapas.

Coloque `first_name`, `name`, `company` ou `personal_line` entre chaves para preencher os dados. Quem não tiver um valor conhecido para algum deles será ignorado, e o motivo aparecerá na lista.

Pressione **Aprove e ative**. A sequência é salva primeiro. Se algo impedir que ela seja ativada, a janela informa o que precisa ser corrigido, no campo correspondente, e seus textos continuam salvos. O espaço reservado precisa estar entre chaves. Sem elas, `first_name` seria enviado como uma palavra, então não é aceito. Se você fechar a janela com alterações não salvas, será perguntado se quer mesmo fechar.

Se você alterar um texto ou uma etapa, a sequência será pausada até você aprová-la novamente.

Um limite acima do permitido para sua conta não é aceito. Primeiro, aumente-o em **Limites** no cartão do LinkedIn.

Em **Pessoas**, pressione **Adicionar pessoas** e cole links de perfis do LinkedIn, um por linha, ou **Enviar um CSV** com um link, nome e empresa por linha. Você pode adicionar até 500 pessoas por vez. A lista mostra a etapa e o estado de cada pessoa. **Parar** encerra a sequência de alguém, e **Remover** tira a pessoa da lista.

A lista informa quando uma etapa foi ignorada porque a condição não se aplicava, por exemplo, "Etapa 1 ignorada: não está conectado". Nenhuma mensagem foi enviada nessa etapa. Para alguém adicionado sem a linha personalizada necessária, a lista mostra imediatamente **Sem linha personalizada: adicione uma para enviar**.

A sequência para de enviar mensagens para alguém quando essa pessoa escreve para você, já recebeu um convite, não tem um perfil encontrado, tem outro nome no perfil ou quando você pressiona **Parar**.

Uma versão curta do primeiro nome conta como o mesmo nome, como Alex para Alexander ou Bob para Robert. As mensagens usam o nome informado ao adicionar a pessoa. Se a sequência de alguém parou porque o perfil tem outro nome, adicione essa pessoa novamente usando o nome que aparece no perfil. A sequência continua de onde parou e nada que já foi enviado será enviado novamente.

### Uma linha personalizada

Coloque `personal_line` entre chaves na nota do convite ou em uma mensagem para escrever algo diferente para cada pessoa. A janela mostra abaixo da nota quantos caracteres ainda estão disponíveis.

Quem adiciona a pessoa escreve a linha: você, em um CSV com o cabeçalho `link,name,company,personal_line`, ou uma chave, para cada pessoa. Você aprova os textos ao redor da linha uma vez. A linha é enviada exatamente como foi escrita, sem precisar de uma aprovação separada.

Em **Pessoas**, você vê as mensagens de cada pessoa como serão enviadas, com a linha em negrito. Primeiro, aparecem as pessoas que precisam de uma linha, seguidas por quem vem depois. Mais abaixo, pressione **Mostrar mensagens**. **Editar linha** permite alterá-la até o envio, e a sequência continua ativa. **Parar** encerra a sequência para aquela pessoa. Quem não tiver uma linha será ignorado. Pressione **Escrever linha** para que essa pessoa continue. A Atividade mostra o que foi enviado.

A linha deve ser um texto simples, em uma única linha, com até 300 caracteres e sem espaços reservados nem links. Em uma nota de convite, ela precisa caber nos 200 caracteres permitidos pelo LinkedIn junto com o restante do texto. Isso é verificado quando você adiciona a linha.

### Limites e horários de envio

Os **Limites** da lista de sequências valem para toda a sua conta do LinkedIn, em todas as sequências, e incluem as respostas da Caixa de entrada:

- Solicitações de conexão: 20 por dia, 5 por hora
- Mensagens: 50 por dia, 10 por hora

Cada sequência também tem o próprio limite diário e por hora para novas pessoas, que nunca pode ser maior que o limite da conta.

A sequência distribui os envios ao longo dos horários de envio. Ela usa seu horário de trabalho, a menos que você escolha outro. Mesmo uma etapa configurada para ser enviada imediatamente espera pelos horários e limites disponíveis. Cada sequência mostra o próximo envio planejado.

Em **Pessoas**, somente a pessoa que está programada para ser a próxima mostra "Envia às". Para as pessoas seguintes, aparece uma estimativa, arredondada para cinco minutos quando o envio está previsto para hoje ou amanhã, e apenas com o dia da semana quando está previsto para mais adiante. As estimativas podem mudar quando as pessoas respondem ou aceitam, ou quando outros envios usam os limites da conta. Não há estimativa para quem precisa de uma linha, está esperando uma aceitação ou tem um envio previsto para muito mais adiante.

### Adicionar pessoas com sua chave de API

O Zapier, o Make ou seu próprio script pode adicionar pessoas usando uma chave de leitura e edição. Na sequência, em **Quem pode adicionar pessoas**, pressione **Nova chave**. Ela cria uma chave de leitura e edição com o nome da sequência e validade de um ano, e a seleciona. Copie a chave na hora: ela só aparece uma vez. Salve ou aprove novamente se a sequência estiver ativa. Uma chave criada em **Configurações**, **Apps** também aparece na mesma lista. Depois, envie uma solicitação por pessoa:

- `POST` para o endereço `/mcp` da sua Machine, com o cabeçalho `Authorization: Bearer` e sua chave, e `Content-Type: application/json`.
- O corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` são opcionais. Omita `personal_line` quando os textos não o usarem. Quando usarem, quem não tiver um será ignorado, e a resposta informará isso.
- Se adicionar alguém duas vezes, nada muda, nem mesmo a linha dessa pessoa.
- Uma chave pode adicionar até 500 pessoas por dia. Quem já está na sequência não conta. Depois desse limite, a resposta informa quando será possível adicionar mais pessoas.

`list_linkedin_sequences` informa os nomes das suas sequências e `needs_personal_line` informa os nomes daquelas que usam o recurso. Uma IA conectada no Ask pode usar as mesmas duas ferramentas. As IAs conectadas com leitura e edição, como ChatGPT ou Claude, também aparecem em **Quem pode adicionar pessoas**. Se estiverem selecionadas, poderão adicionar pessoas da mesma forma.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha LinkedIn.
2. Escolha **Trabalho** (com a empresa) ou **Pessoal**, depois pressione **Conectar**.
3. Pressione **Entrar no LinkedIn** e entre pelo navegador da sua Machine. A conexão é feita automaticamente depois que você entra.

Em uma Machine hospedada, a página de configuração em app.themachine.computer/setup também funciona: acesse **Mais fontes**, abra LinkedIn, entre quando solicitado e pressione **Conectar**. No seu próprio computador, `assistant connect linkedin` faz o mesmo no terminal.

Uma segunda conta do LinkedIn usa o próprio navegador. Se o LinkedIn desconectar sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Se o LinkedIn pedir um código

O LinkedIn costuma enviar um código por e-mail na primeira vez que sua Machine entra na conta. Digite-o na janela de entrada em **Código** e pressione **Entrar**. A página não muda enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e pressione **Tentar de novo**. Se o LinkedIn mostrar uma verificação para confirmar que você não é um robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, selecione LinkedIn e pressione **Detalhes** e, depois, **Desconectar**. A leitura é interrompida. O conteúdo que já foi importado permanece.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do LinkedIn na página de configuração.

## Sair da conta no LinkedIn

No LinkedIn, abra Configurações, Acesso e segurança, Onde você entrou e encerre a sessão do navegador da sua Machine.
