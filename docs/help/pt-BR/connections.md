---
title: Conexões
area: connections
summary: Suas fontes em um só lugar: veja como cada uma está, adicione outra ou desconecte uma.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 4487bbfae48b07fc
---
## Como estão

A aba **Conexões** lista suas fontes por tipo, com **Logins** e **Verificações** abaixo de uma linha. No celular, toque em um tipo para abri-lo e em **Conexões** para voltar. Um tipo com uma fonte que precisa de você aparece primeiro. Cada fonte é uma linha: como está (Conectada, Aguardando a primeira sincronização, Reconectando automaticamente ou Precisa da sua ajuda) e o que chegou recentemente. Toque nela para abrir o cartão e ver **Detalhes**.

Uma falha de sincronização que foi compensada por uma sincronização posterior aparece em cinza. Só uma falha que ainda é a mais recente aparece como um problema, com o horário da próxima tentativa.

As contagens mostram tudo o que ela trouxe, inclusive o [histórico](history.md), o que chegou nas últimas 24 horas e o que ainda não foi verificado. Um calendário conta os eventos.

Cada fonte recebe o nome da conta, como o serviço a identifica: seu endereço, um perfil no X, um espaço de trabalho do Slack ou de quem é o Signal ou o Telegram. Abaixo do nome: **Trabalho** ou **Pessoal**, primeiro, e o endereço ou nome de usuário quando o nome não deixa isso claro. Se duas fontes do mesmo tipo tiverem o mesmo nome, também aparece a informação que as diferencia, como Slack ou X, ou o endereço do espaço de trabalho.

Cada fonte também explica em uma linha o que traz e, se puder realizar ações, informa que só age depois que você toca em **Enviar** ou confirma com OK.

## Adicionar uma fonte

Abra um tipo (**E-mail**, **Calendário**, **Chat**, **Reuniões**, **Documentos e arquivos**, **Clientes**, **Projetos e tarefas**, **Código**, **Outras**) e escolha uma fonte em **Adicionar outro** ou abaixo da lista, se ainda não houver nenhuma conectada. As opções genéricas aparecem por último: **Outro e-mail** em E-mail, **Link de calendário (ICS)** e **Outro calendário** em Calendário. O Exchange Server lê reuniões, por isso fica em Calendário.

Cada tipo oferece apenas as fontes correspondentes. Em uma Machine hospedada, **E-mail** também tem **Conectar Google**, **Conectar Microsoft** e **Conectar outro e-mail**, e todos os tipos terminam com **Não encontrou uma fonte? Peça para adicionarmos.** Enquanto o formulário de uma fonte estiver aberto, só aparecem o formulário e **Voltar**.

**Sugerido para você** aparece no topo de **Conexões** quando sua Machine identifica um motivo para sugerir uma fonte. O motivo aparece em uma linha, por exemplo: e-mails do Stripe, reuniões do Zoom no seu calendário, mensagens com links para o Google Docs ou uma configuração que não foi concluída. A fonte também continua no grupo correspondente, marcada como **Sugerido**. Essas informações são contabilizadas na sua Machine, nada sai dela. Uma fonte conectada nunca é sugerida.

O Microsoft Teams aparece duas vezes: em **Chat**, para as conversas, e em **Reuniões**, como **Reuniões do Teams**, para as anotações das reuniões. As duas opções usam o mesmo login da Microsoft, então conectar uma conecta a outra também.

Uma fonte que você já conectou aparece na lista junto com a conta. Selecione-a para adicionar outra ao lado: o formulário informa isso e inclui um link para a que você já tem.

Preencha as informações necessárias, como uma chave ou um endereço, escolha **Trabalho** e a empresa correspondente ou **Pessoal** (e-mails e calendários só perguntam quando o endereço não deixa isso claro) e toque em **Conectar**. Um site como LinkedIn ou X abre a página de login no navegador da sua Machine e continua automaticamente depois que você entra. GitHub, WhatsApp e Codex mostram um código para inserir. Nos chats do Telegram e do Signal, aparece um código QR para escanear.

**Cancelar** interrompe a conexão. Saiu antes de terminar? Abra **Conexões** de novo, em qualquer dispositivo, para continuar de onde parou. Depois de conectar, sua Machine começa a ler a fonte na hora e mostra o andamento da primeira sincronização.

Em uma Machine hospedada, as fontes com login próprio permitem entrar por aqui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Escolha **Trabalho** ou **Pessoal** e toque no botão de login, como **Entrar com Google**. Você volta para este formulário, que mostra o resultado. GitHub, WhatsApp, Codex, chats do Telegram e seu celular Android também mostram o código aqui.

No seu próprio computador, essas mesmas fontes permitem entrar depois que sua Machine é pareada com sua conta. Na primeira vez, toque em **Parear esta Machine**. Algumas também oferecem outra opção, como usar seu próprio app ou uma chave.

**Reconectar**, em uma fonte ou em **Precisa de você**, abre o mesmo formulário. No seu próprio computador, `assistant connect` faz a mesma coisa em um terminal.

## Trabalho ou pessoal

Cada fonte é classificada como de trabalho, para uma empresa que você indica, ou pessoal. Altere a opção em **Detalhes**: o menu lista cada uma das suas empresas, **Pessoal** e **Trabalho, outra empresa…**. **Estimado** significa que sua Machine deduziu a opção pelo endereço. As tarefas de trabalho aguardam seus dias de trabalho.

Os e-mails e calendários do Google e da Microsoft usam o endereço quando ele deixa isso claro: um provedor de e-mail, como Gmail ou Outlook.com, é pessoal; o domínio da sua equipe é de trabalho. Caso contrário, a pergunta aparece uma vez, logo depois que você entra. **Mudar** permite definir a opção. Se os e-mails indicarem outra opção mais tarde, a tarefa **Aproveite mais a The Machine** perguntará uma vez se você quer alterá-la.

## Recursos

Uma fonte pode trazer sinais (o que chega vira tarefas), realizar ações para suas tarefas (ler um documento ou enviar, responder ou alterar algo depois da sua confirmação) ou fazer as duas coisas. Quando oferece os dois recursos, **Detalhes** tem um controle para cada um: **Traz sinais** e **Pode fazer coisas**. Um deles precisa ficar ativado. Para desativar os dois, desconecte a fonte. Um chat, Todoist, Microsoft To Do, Google Tasks e Obsidian só têm **Pode fazer coisas**.

Com **Traz sinais** desativado, a fonte não sincroniza. Com **Pode fazer coisas** desativado, sua Machine nunca lê, redige nem altera nada usando essa fonte. No Obsidian, **Pode fazer coisas** fica desativado até você ativá-lo.

## Remover uma fonte

Abra a fonte e selecione **Detalhes** e depois **Desconectar**. Ela para de ser lida, mas o que já trouxe continua disponível. Em uma Machine hospedada, as fontes cujo login fica salvo na página de configuração mostram **Desconectar ↗**. Essa opção abre a página de configuração.

**Desconectado recentemente** lista as contas do Google, Microsoft, Zoom, Slack, Stripe e Salesforce que você removeu nos últimos 30 dias, junto com a data. Enquanto o serviço não confirmar a desconexão, aparece Pendente e a tentativa continua. Uma conta do Google aparece uma única vez, mesmo quando o Google Meet ou o Docs tinha um login próprio. Cada conta aparece no tipo correspondente: uma conta do Google ou da Microsoft em **E-mail**, e uma conta do Slack em **Chat**.

## Logins salvos

Em sites como LinkedIn ou X, marque **Salvar para a próxima vez** ao entrar. Depois, **Logins** lista essas contas e permite entrar com um toque quando um site desconecta sua Machine. As senhas ficam criptografadas na sua Machine. **Esquecer** remove uma conta.

Um site pode ter várias contas, como **Trabalho** e **Pessoal**. **Salvar como** começa pela opção da própria tarefa, e **Outro nome…** permite escolher um nome. Uma tarefa entra com a conta correspondente. Quando não está claro qual usar, uma janela pergunta uma vez e guarda a escolha para aquela tarefa.

**Logins** lista cada site uma vez, com as contas abaixo: o nome de usuário e um menu com a categoria da conta. Você pode alterar a categoria por ali quando quiser. Os logins salvos antes da inclusão de categorias mostram **Trabalho ou pessoal?** até você escolher uma. Se você mudar a categoria, a próxima tarefa que usar esse login vai pedir que você escolha de novo.

**Importar** traz logins de um gerenciador de senhas. Escolha uma opção:

- **LastPass**, **Bitwarden** ou **Gerenciador de senhas do Google**: a página de exportação abre no navegador da sua Machine e aparece direto na janela, como quando uma tarefa está sendo executada com Fazer. Entre na página para que sua Machine continue a exportação. Uma linha informa o que falta, como digitar sua senha mestra. O LastPass envia um link para confirmar a exportação: sua Machine inicia o processo uma vez e abre o link automaticamente quando o e-mail chega a uma caixa de entrada conectada, dentro de 10 minutos. Caso contrário, pede que você confirme e exporte de novo. No celular, a página aumenta o zoom até o campo de digitação. Se a página estiver diferente do esperado, aparecem instruções para concluir manualmente. Sua Machine encontra o arquivo, lê uma vez e o exclui.
- **1Password**: exporte um CSV pelo app do 1Password em um computador e escolha esse arquivo. Se `op` do 1Password estiver conectado na sua Machine, ela lê os dados diretamente de lá. O mesmo vale para `lpass` do LastPass.
- **De um arquivo de exportação**: um CSV do 1Password, LastPass, Bitwarden ou Chrome. Exclua o arquivo quando terminar.

Depois, marque os logins que quer manter. Sua Machine nunca entra no gerenciador de senhas por você, nunca digita nem lê sua senha mestra e nunca mostra a página à assistente. Você mesmo digita a senha na página.

Um login salvo só é usado no endereço web correspondente: o mesmo site, `https` e porta. Nunca em um endereço parecido nem em outro subdomínio.

## Verificações

**Verificações** mostra como sua Machine lê o que chega: as verificações recentes e o que cada uma encontrou. Veja [Nenhuma tarefa nova](reviews-paused.md).

Cada conexão tem um artigo próprio nesta seção, com informações sobre o que ela lê e o que pode enviar.
