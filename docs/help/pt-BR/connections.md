---
title: Conexões
area: connections
summary: Veja todas as suas fontes em um só lugar: confira como cada uma está, adicione uma nova ou desconecte uma fonte.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: e7a2e62a69051081
---
## Como estão

A aba **Conexões** lista suas fontes por tipo, com **Logins** e **Verificações** abaixo de uma linha. No celular, toque em um tipo para abri-lo e em **Conexões** para voltar. Um tipo com uma fonte que precisa de você aparece primeiro. Cada fonte ocupa uma linha com o status (Conectada, Aguardando a primeira sincronização, Reconectando automaticamente ou Precisa da sua ajuda) e o que chegou recentemente. Toque nela para abrir o cartão e ver **Detalhes**.

Uma sincronização que falhou, mas foi compensada pela seguinte, aparece em cinza. Só uma falha que ainda é a mais recente aparece como problema, com a data da próxima tentativa.

As contagens mostram tudo o que a fonte trouxe, incluindo o [histórico](history.md), o que chegou nas últimas 24 horas e o que ainda não foi verificado. Um calendário conta os eventos.

O nome de cada fonte vem da conta, conforme o serviço a identifica: seu endereço, um perfil no X, um espaço de trabalho do Slack ou a pessoa responsável pela conta no Signal ou no Telegram. Abaixo do nome aparecem primeiro **Trabalho** ou **Pessoal**, além do endereço ou nome de usuário, quando o nome ainda não os informa. Se duas fontes do mesmo tipo tiverem o mesmo nome, também aparece algo que as diferencia, como Slack ou X, ou o endereço do espaço de trabalho.

Cada fonte também informa, em uma linha, o que traz e, se puder realizar ações, que só age depois que você toca em **Enviar** ou aprova a ação.

## Adicionar uma fonte

Abra um tipo (**E-mail**, **Calendário**, **Chat**, **Reuniões**, **Documentos e arquivos**, **Clientes**, **Projetos e código**, **Outras**) e escolha uma fonte em **Adicionar outro** ou abaixo da lista, se ainda não houver nenhuma conectada. As opções genéricas aparecem por último: **Outro e-mail** em E-mail, **Link de calendário (ICS)** e **Outro calendário** em Calendário. O Exchange Server importa reuniões, por isso fica em Calendário.

Cada tipo mostra apenas as fontes correspondentes. Em uma Machine hospedada, **E-mail** também tem **Conectar Google**, **Conectar Microsoft** e **Conectar outro e-mail**, e todos os tipos terminam com **Falta uma fonte? Peça para adicioná-la.** Enquanto o formulário de uma fonte está aberto, só aparecem o formulário e **Voltar**.

**Sugerido para você** aparece no topo de **Conexões** quando sua Machine identifica um motivo para adicionar uma fonte, explicado em uma linha: e-mails da Stripe, reuniões do Zoom no seu calendário, mensagens com links para o Google Docs ou uma configuração que não foi concluída. A fonte também continua no próprio grupo, marcada como **Sugerido**. Essas informações são contabilizadas na sua Machine. Nada sai dela. Uma fonte conectada nunca aparece como sugestão.

O Microsoft Teams aparece duas vezes: em **Chat**, para as conversas, e em **Reuniões**, como **Reuniões do Teams**, para as notas das reuniões. Os dois usam o mesmo login da Microsoft. Por isso, ao conectar um, você conecta o outro também.

Uma fonte que você já conectou aparece na lista com a conta correspondente. Escolha essa fonte para adicionar outra ao lado dela. O formulário informa isso e inclui um link para a fonte já conectada.

Preencha as informações necessárias, como uma chave ou um endereço, escolha **Trabalho** e o nome da empresa ou **Pessoal** (para e-mails e calendários, essa pergunta só aparece quando o endereço não deixa isso claro) e toque em **Conectar**. Um site como LinkedIn ou X abre a página de login no navegador da sua Machine e continua sozinho depois que você entra. GitHub, WhatsApp e Codex mostram um código para inserir. Os chats do Telegram e do Signal mostram um QR code para escanear.

**Cancelar** interrompe a adição. Saiu antes de terminar? Abra **Conexões** novamente, em qualquer dispositivo, para continuar de onde parou. Depois de conectar, sua Machine começa a ler a fonte na hora e mostra o andamento da primeira sincronização.

Em uma Machine hospedada, as fontes com login próprio permitem que você entre por aqui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Escolha **Trabalho** ou **Pessoal** e toque no botão de login, como **Fazer login com Google**. Você volta ao formulário, que mostra o resultado. GitHub, WhatsApp, Codex, os chats do Telegram e seu celular Android também mostram o código aqui.

No seu computador, as mesmas fontes permitem fazer login depois que sua Machine é pareada com a sua conta. Na primeira vez, toque em **Parear esta Machine**. Algumas fontes também oferecem outra opção, como seu próprio app ou uma chave.

**Reconectar**, em uma fonte ou em **Precisa de você**, abre o mesmo formulário. No seu computador, `assistant connect` faz a mesma coisa no terminal.

## Trabalho ou pessoal

Cada fonte é classificada como de trabalho, para uma empresa que você informa, ou pessoal. Altere essa opção em **Detalhes**. **Adivinhado** significa que sua Machine identificou a categoria pelo endereço. As tarefas de trabalho aguardam seus dias úteis.

O Gmail e o Microsoft Mail e Calendar identificam a categoria pelo endereço quando ela fica clara: um provedor de e-mail como Gmail ou Outlook.com indica uso pessoal; o domínio da sua equipe indica trabalho. Caso contrário, a pergunta aparece uma vez, logo depois do login. **Mudar** permite escolher a categoria. Se os e-mails da fonte indicarem depois a outra categoria, a tarefa **Aproveite mais a The Machine** pergunta uma vez se você quer alterá-la.

## Recursos

Uma fonte pode trazer sinais (o que chega vira tarefa), realizar ações para suas tarefas (ler um documento, enviar, responder ou alterar algo depois da sua aprovação) ou fazer as duas coisas. Quando faz as duas coisas, **Detalhes** mostra um controle para cada opção: **Traz sinais** e **Pode fazer coisas**. Uma das opções precisa ficar ativada. Para desativar as duas, desconecte a fonte. Um chat só tem a opção **Pode fazer coisas**.

Com **Traz sinais** desativado, a fonte não sincroniza. Com **Pode fazer coisas** desativado, sua Machine nunca lê, cria rascunhos nem altera nada nessa fonte.

## Remover uma fonte

Abra a fonte, toque em **Detalhes** e depois em **Desconectar**. Ela para de ser lida. O que já trouxe continua disponível. Em uma Machine hospedada, uma fonte cujo login fica salvo na página de configuração (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) mostra **Desconectar ↗**, que abre essa página.

**Desconectado recentemente** lista as contas do Google, Microsoft, Zoom, Slack, Stripe e Salesforce que você removeu nos últimos 30 dias, com as respectivas datas. Até o serviço confirmar, o status fica como Pendente e a Machine continua tentando. Uma conta do Google aparece uma só vez, mesmo quando o Google Meet ou o Google Docs tinham um login próprio. Cada conta aparece no tipo correspondente: uma conta do Google ou da Microsoft em **E-mail**, e uma conta do Slack em **Chat**.

## Logins salvos

Em sites como LinkedIn ou X, marque **Salvar para a próxima vez** ao entrar. Os logins aparecem em **Logins**. Se o site desconectar sua Machine, ela entra de novo com um toque. As senhas ficam criptografadas na sua Machine. **Esquecer** remove um login.

Um site pode ter várias contas, como **Trabalho** e **Pessoal**. **Salvar como** começa pela categoria da própria tarefa, e **Outro nome…** permite escolher um nome. A tarefa entra com a conta correspondente. Se não der para saber qual usar, uma janela pergunta uma vez e guarda a escolha para essa tarefa.

**Logins** lista cada site uma vez, com as contas abaixo: o nome de usuário e um menu com a categoria da conta. Você pode mudar a categoria pelo menu a qualquer momento. Os logins salvos antes da criação das categorias mostram **Trabalho ou pessoal?** até você escolher uma. Se você mudar a categoria de um login usado por uma tarefa, a tarefa pede para escolher uma conta novamente.

**Importar** traz logins de um gerenciador de senhas. Escolha um:

- **LastPass**, **Bitwarden** ou **Gerenciador de senhas do Google**: a página de exportação do serviço abre no navegador da sua Machine, diretamente na janela, como acontece com a opção **Fazer** de uma tarefa. Entre na página e sua Machine avança até a exportação. Uma linha informa o que falta fazer, como digitar a senha mestra. O LastPass envia por e-mail um link para confirmar a exportação: sua Machine inicia o processo uma vez e abre o link automaticamente se o e-mail chegar a uma caixa conectada em até 10 minutos. Caso contrário, pede para você confirmar e exportar de novo. No celular, a visualização aproxima o trecho em que você precisa digitar. Se a página estiver diferente do esperado, aparecem instruções para concluir o processo manualmente. Sua Machine localiza o arquivo, lê o conteúdo uma vez e o exclui.
- **1Password**: exporte um arquivo CSV pelo app do 1Password em um computador e escolha o arquivo. Se o `op` do 1Password estiver conectado à sua Machine, ela importa os dados de lá. O mesmo vale para o `lpass` do LastPass.
- **De um arquivo de exportação**: use um arquivo CSV do 1Password, LastPass, Bitwarden ou Chrome. Exclua o arquivo quando terminar.

Depois, marque quais logins quer manter. Sua Machine nunca entra no gerenciador de senhas por você, nunca digita nem lê a senha mestra e nunca mostra a página para a assistente. Você digita a senha na página.

Um login salvo só é usado no próprio endereço da Web: o mesmo site, `https` e a mesma porta. Não é usado em um endereço parecido nem em outro subdomínio.

## Verificações

**Verificações** mostra como sua Machine lê o que chega: as verificações recentes e o que cada uma encontrou. Consulte [Nenhuma tarefa nova](reviews-paused.md).

Cada conexão tem um artigo próprio nesta seção, com informações sobre o que ela lê e o que pode enviar.
