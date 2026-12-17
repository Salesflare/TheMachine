---
title: Conexões
area: connections
summary: Suas fontes em um só lugar: veja como cada uma está, adicione uma nova ou desconecte uma.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: aa0ea9a16d7dbaf9
---
## Como estão

A guia **Conexões** lista suas fontes por tipo, com **Logins** e **Verificações** abaixo de uma linha. No celular, toque em um tipo para abri-lo e em **Conexões** para voltar. Um tipo com uma fonte que precisa de você aparece primeiro. Cada fonte é exibida em uma linha: como está (Conectada, Aguardando a primeira sincronização, Reconectando automaticamente ou Precisa da sua ajuda) e o que recebeu recentemente. Toque nela para ver seu cartão e **Detalhes**.

Uma sincronização com falha que foi compensada por uma sincronização posterior aparece em cinza. Só uma falha que ainda seja a mais recente aparece como problema, junto de quando haverá outra tentativa.

Um conector criado pela sua Machine espera pelo menos um minuto entre leituras comuns. Ele pode ler mais rápido quando tem mais conteúdo para trazer. Se várias leituras não encontrarem nada novo, volta ao ritmo normal.

As contagens mostram tudo o que ele trouxe, inclusive o [histórico](history.md), o que chegou nas últimas 24 horas e o que ainda não foi verificado. Um calendário conta os eventos.

Cada fonte recebe o nome da conta, como o serviço a identifica: seu endereço, um perfil do X, um espaço de trabalho do Slack ou de quem é a conta do Signal ou do Telegram. Abaixo do nome aparece **Trabalho** ou **Pessoal**, além do endereço ou nome de usuário quando isso não fica claro pelo nome. Se houver duas fontes do mesmo tipo com o mesmo nome, também aparece o que as diferencia, como Slack ou X, ou o endereço do espaço de trabalho.

Cada fonte também informa em uma linha o que traz e, se puder realizar ações, que só faz isso depois que você pressiona **Enviar** ou aprova a ação.

## Adicionar uma fonte

Abra um tipo (**E-mail**, **Calendário**, **Chat**, **Reuniões**, **Documentos e arquivos**, **Clientes**, **Projetos e tarefas**, **Código**, **Outras**) e escolha uma fonte em **Adicionar outro** ou abaixo da lista, quando ainda não houver nenhuma conectada. As opções gerais aparecem no fim: **Outro e-mail** em E-mail, **Link de calendário (ICS)** e **Outro calendário** em Calendário. O Exchange Server lê reuniões, então aparece em Calendário.

Cada tipo oferece apenas as fontes correspondentes. Em uma Machine hospedada, **E-mail** também tem **Conectar Google**, **Conectar Microsoft** e **Conectar outro e-mail**, e todos os tipos terminam com **Faltou uma fonte? Peça para adicioná-la.** Enquanto o formulário de uma fonte estiver aberto, só aparecem o formulário e **Voltar**.

**Sugerido para você** aparece no topo de **Conexões** quando sua Machine identifica um motivo para adicionar uma fonte. O motivo aparece em uma linha: e-mails da Stripe, reuniões do Zoom na sua agenda, mensagens com links para documentos do Google ou uma configuração que não foi concluída. A fonte também continua no grupo correspondente, marcada como **Sugerido**. Essas sugestões são identificadas na sua Machine, e nada sai dela. Uma fonte conectada nunca é sugerida.

O Microsoft Teams aparece duas vezes: em **Chat**, para as conversas, e em **Reuniões**, como **Reuniões do Teams**, para as anotações das reuniões. Os dois usam o mesmo login da Microsoft. Então, conectar um também conecta o outro.

Se uma fonte já estiver conectada, isso aparece na lista junto da conta. Selecione-a para adicionar outra ao lado: o formulário informa isso e inclui um link para a fonte que você já tem.

Preencha os dados necessários, como uma chave ou um endereço, escolha **Trabalho** e a empresa correspondente ou **Pessoal**. Para e-mails e calendários, essa escolha só aparece quando não dá para identificar pelo endereço. Depois, pressione **Conectar**. Um site como LinkedIn ou X abre a tela de login no navegador da sua Machine e continua automaticamente quando você entra. GitHub, WhatsApp e Codex mostram um código para inserir. Para conversas do Telegram e do Signal, aparece um código QR para escanear.

Se o login do LinkedIn travar, escolha **Use o navegador da sua Machine** para continuar de onde parou.

**Cancelar** interrompe a conexão. Se você saiu antes de terminar, abra **Conexões** de novo em qualquer dispositivo. O processo continua na mesma etapa. Depois de conectar, sua Machine começa a ler a fonte imediatamente e mostra como está a primeira sincronização.

Em uma Machine hospedada, as fontes que têm login próprio permitem entrar aqui mesmo: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Escolha **Trabalho** ou **Pessoal** e pressione o botão de login, como **Entrar com Google**. Você volta para este formulário, que mostra o resultado. GitHub, WhatsApp, Codex, conversas do Telegram e seu celular Android também mostram o código aqui.

Se o LinkedIn ou o X ainda estiver aguardando seu login, a outra conexão continua mostrando o próprio código ou resultado. Pressione **Voltar** nesse formulário para continuar o login pendente. Se tentar adicionar outra fonte que também faz a configuração na sua Machine, será preciso concluir ou interromper a configuração pendente.

No seu próprio computador, essas fontes permitem entrar quando sua Machine estiver pareada com sua conta. Na primeira vez, pressione **Parear esta Machine**. Algumas também oferecem outra opção, como usar seu próprio app ou uma chave.

**Reconectar**, na fonte ou em **Precisa de você**, abre o mesmo formulário. No seu próprio computador, `assistant connect` faz o mesmo em um terminal.

## Trabalho ou pessoal

Cada fonte é classificada como de trabalho, para uma empresa que você informa, ou pessoal. Você pode mudar essa opção em **Detalhes**: o menu lista cada uma das suas empresas, **Pessoal** e **Trabalho, outra empresa…**. **Inferido** significa que sua Machine identificou a opção pelo endereço. As tarefas de trabalho aguardam seus dias de trabalho.

O tipo de conta do e-mail e do calendário do Google e da Microsoft é identificado pelo endereço quando isso fica claro: um provedor de e-mail, como Gmail ou Outlook.com, é Pessoal; o domínio da sua equipe é Trabalho. Um endereço que tenha o nome de uma empresa que você já conectou para o trabalho, como acme.io junto de acme.com, fica associado a essa empresa.

Caso contrário, a Machine pergunta uma vez, logo depois que você entra. **Mudar** permite definir a opção manualmente. Se mais tarde os e-mails indicarem que a conta é do outro tipo, a tarefa **Aproveite mais a The Machine** pergunta uma vez se você quer mudar essa opção.

## Permissões

Uma fonte pode trazer conteúdo, que se transforma em tarefas, realizar ações para suas tarefas, como ler um documento ou enviar, responder ou alterar algo depois da sua aprovação, ou fazer as duas coisas. Em **Detalhes**, há uma opção para cada permissão, com o nome usado pela própria fonte:

- E-mail: **Ler e-mails** e **Enviar e-mails que você aprovar**.
- Google Calendar: **Ler eventos** e **Adicionar e alterar eventos com sua aprovação**.
- Chats: **Enviar mensagens que você aprovar**. Intercom: **Enviar respostas que você aprovar**.
- Documentos e Notion: **Ler comentários e compartilhamentos** (Notion: **Ler páginas e comentários**) e **Abrir documentos e fazer edições com sua aprovação** (Notion: **Abrir páginas e fazer edições com sua aprovação**).
- Linear: **Ler problemas** e **Adicionar e atualizar problemas com sua aprovação**.
- Todoist, TickTick, Microsoft To Do e Google Tasks: **Adicionar e concluir tarefas**.
- Obsidian: **Editar notas com sua aprovação**.

Uma das opções fica sempre ativada. Para interromper as duas, desconecte a fonte. Chat, apps de tarefas e Obsidian só têm a segunda opção. Tudo o que eles trazem continua chegando.

Com a primeira opção desativada, a fonte não sincroniza. Com a segunda desativada, sua Machine nunca lê, prepara rascunhos nem altera nada nela. No Obsidian, **Editar notas com sua aprovação** fica desativada até você ativá-la.

## Remover uma fonte

Abra a fonte, vá para **Detalhes** e pressione **Desconectar**. Ela para de ler. O conteúdo que já trouxe continua disponível. Em uma Machine hospedada, as fontes cujo login é gerenciado pela página de configuração (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) mostram **Desconectar ↗**, que abre essa página.

**Desconectado recentemente** lista as contas do Google, Microsoft, Zoom, Slack, Stripe e Salesforce que você removeu nos últimos 30 dias, além de quando foram removidas. Até o serviço confirmar, o status aparece como Pendente, e a Machine continua tentando. Uma conta do Google aparece uma só vez, mesmo quando o Google Meet ou o Docs tinham um login próprio. Cada conta aparece no tipo correspondente: uma conta do Google ou da Microsoft em **E-mail**, e uma conta do Slack em **Chat**.

## Logins salvos

Em sites como LinkedIn ou X, marque **Salvar para a próxima vez** ao entrar. Depois, **Logins** lista essas contas. Quando um site desconecta sua Machine, você pode entrar de novo com um toque. As senhas ficam criptografadas na sua Machine. **Esquecer** remove um login salvo.

Um site pode ter várias contas, como **Trabalho** e **Pessoal**. **Salvar como** começa pela opção associada à tarefa, e **Outro nome…** permite dar um nome personalizado. Uma tarefa entra com a conta correspondente. Quando não dá para identificar qual é, uma janela pergunta uma vez qual conta usar e guarda essa escolha para a tarefa.

**Logins** lista cada site uma vez, com as contas abaixo: o nome de usuário e um menu com a categoria de cada conta. Você pode mudar a categoria a qualquer momento. Os logins salvos antes de ser possível ter várias contas mostram **Trabalho ou pessoal?** até você escolher uma opção. Se você mudar a categoria de um login, uma tarefa que já o usou fará a escolha novamente.

**Importar** traz logins de um gerenciador de senhas. Escolha um:

- **LastPass**, **Bitwarden** ou **Gerenciador de senhas do Google**: a página de exportação abre no navegador da sua Machine, dentro da própria janela, como acontece com o botão Fazer de uma tarefa. Entre na página, e sua Machine continua até a exportação. Uma linha informa o que falta, como digitar sua senha mestra. O LastPass envia um link por e-mail para confirmar a exportação. Sua Machine tenta fazer isso uma vez e abre o link automaticamente quando o e-mail chega a uma caixa de entrada conectada em até 10 minutos. Caso contrário, pede para você confirmar e exportar de novo. No celular, a página aumenta o zoom até o campo de digitação. Se a página estiver diferente do esperado, aparecem instruções para concluir o processo manualmente. Sua Machine busca o arquivo, lê e o exclui.
- **1Password**: exporte um CSV pelo app do 1Password em um computador e escolha o arquivo. Se `op` do 1Password estiver conectado à sua Machine, ela lê os dados por ali (o mesmo vale para `lpass` do LastPass).
- **De um arquivo de exportação**: um CSV do 1Password, LastPass, Bitwarden ou Chrome. Exclua o arquivo quando terminar.

Depois, marque os logins que quer manter. Sua Machine nunca entra no gerenciador de senhas por você, nunca digita nem lê sua senha mestra e nunca mostra a página à assistente. Você mesma digita a senha na página.

Um login salvo só funciona no endereço web correspondente: o mesmo site, `https` e porta. Não funciona em um endereço parecido nem em outro subdomínio.

## Verificações

**Verificações** mostra como sua Machine lê o conteúdo recebido: as verificações recentes e o que cada uma encontrou. Consulte [Nenhuma tarefa nova](reviews-paused.md).

Cada conexão tem seu próprio artigo nesta seção, com informações sobre o que ela lê e o que pode enviar.
