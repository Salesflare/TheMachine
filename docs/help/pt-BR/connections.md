---
title: Conexões
area: connections
summary: Veja suas fontes em um só lugar: confira como estão, adicione uma nova ou desconecte uma delas.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f500a88455b30ef0
---
## Como estão

A guia **Conexões** lista suas fontes por tipo, com **Logins** e **Verificações** abaixo de uma linha. No celular, toque em um tipo para abri-lo e em **Conexões** para voltar. O tipo que tiver uma fonte que precisa de você aparece primeiro. Cada fonte é uma linha: mostra como está (Conectada, Aguardando a primeira sincronização, Reconectando automaticamente ou Precisa da sua ajuda) e o que chegou recentemente. Toque nela para abrir o cartão e ver **Detalhes**.

Uma sincronização que falhou, mas foi recuperada por uma sincronização posterior, aparece em cinza. Só uma falha que ainda é a mais recente aparece como problema, com a data da próxima tentativa.

As contagens mostram tudo o que ela trouxe, inclusive o [histórico](history.md), o que chegou nas últimas 24 horas e o que ainda não foi verificado. Um calendário conta os eventos.

Cada fonte recebe o nome da conta, conforme o serviço a identifica: seu endereço, um perfil do X, um espaço de trabalho do Slack ou de quem é o Signal ou o Telegram. Abaixo do nome aparece primeiro **Trabalho** ou **Pessoal**, além do endereço ou nome de usuário, se o nome não os indicar. Se duas fontes do mesmo tipo tiverem o mesmo nome, também aparece o que as diferencia, como Slack ou X, ou o endereço do espaço de trabalho.

Cada fonte também informa em uma linha o que traz e, se puder realizar ações, que só age quando você toca em **Enviar** ou aprova a ação.

## Adicionar uma fonte

Abra um tipo (**E-mail**, **Calendário**, **Chat**, **Reuniões**, **Documentos e arquivos**, **Clientes**, **Projetos e tarefas**, **Código**, **Outras**) e escolha uma fonte em **Adicionar outro**, ou abaixo da lista se ainda não houver nenhuma conectada. As opções genéricas aparecem no fim: **Outro e-mail** em E-mail, **Link de calendário (ICS)** e **Outro calendário** em Calendário. O Exchange Server lê reuniões, por isso fica em Calendário.

Cada tipo mostra apenas as fontes correspondentes. Em uma Machine hospedada, **E-mail** também tem **Conectar Google**, **Conectar Microsoft** e **Conectar outro e-mail**, e todos os tipos terminam com **Falta alguma fonte? Peça para adicioná-la.** Enquanto o formulário de uma fonte estiver aberto, só o formulário e **Voltar** aparecem.

**Sugerido para você** aparece no topo de **Conexões** quando sua Machine identifica um motivo para sugerir uma fonte. O motivo é informado em uma linha: e-mails do Stripe, reuniões do Zoom no seu calendário, mensagens com links para o Google Docs ou uma configuração que não foi concluída. A fonte também continua no próprio grupo, marcada como **Sugerido**. Essa contagem é feita na sua Machine. Nada sai dela. Uma fonte conectada nunca é sugerida.

O Microsoft Teams aparece duas vezes: em **Chat**, para as conversas, e em **Reuniões**, como **Reuniões do Teams**, para as notas das reuniões. Ambos usam o mesmo login da Microsoft, então conectar um também conecta o outro.

Uma fonte que você já conectou aparece na lista com essa indicação e a conta correspondente. Selecione-a para adicionar outra ao lado: o formulário informa isso e mostra um link para a que você já tem.

Preencha os dados necessários, como uma chave ou um endereço, escolha **Trabalho** com o nome da empresa ou **Pessoal**. E-mail e calendários só perguntam quando o endereço não deixa isso claro. Depois, toque em **Conectar**. Um site como LinkedIn ou X abre o login no navegador da sua Machine e continua automaticamente quando você entra. GitHub, WhatsApp e Codex mostram um código para inserir; chats do Telegram e do Signal mostram um código QR para escanear.

**Cancelar** interrompe a conexão. Saiu antes de terminar? Abra **Conexões** novamente em qualquer dispositivo para continuar de onde parou. Depois de conectada, sua Machine começa a ler a fonte na hora e mostra o andamento da primeira sincronização.

Em uma Machine hospedada, as fontes com login próprio permitem entrar por aqui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Escolha **Trabalho** ou **Pessoal** e toque no botão de login, como **Entrar com o Google**. Você volta ao formulário, que mostra como foi. GitHub, WhatsApp, Codex, chats do Telegram e seu celular Android também mostram o código aqui.

No seu próprio computador, as mesmas fontes permitem entrar depois que sua Machine é pareada com sua conta: toque em **Parear esta Machine** na primeira vez. Algumas também oferecem outra opção, como seu próprio app ou uma chave.

**Reconectar**, na fonte ou em **Precisa de você**, abre o mesmo formulário. No seu próprio computador, `assistant connect` faz o mesmo em um terminal.

## Trabalho ou pessoal

Cada fonte é classificada como de trabalho, para uma empresa que você informa, ou pessoal. Altere essa opção em **Detalhes**: o menu lista cada uma das suas empresas, **Pessoal** e **Trabalho, outra empresa…**. **Estimado** significa que sua Machine identificou a categoria pelo endereço. Tarefas de trabalho aguardam seus dias de trabalho.

O Google e a Microsoft identificam se e-mails e calendários são de trabalho ou pessoais pelo endereço, quando isso fica claro: um provedor de e-mail como Gmail ou Outlook.com é pessoal; o domínio da sua equipe é de trabalho. Caso contrário, a pergunta aparece uma vez, logo depois que você entra. **Mudar** permite definir isso manualmente. Se mais tarde um e-mail indicar o contrário, a tarefa **Aproveite mais a The Machine** pergunta uma vez se você quer mudar a categoria.

## Recursos

Uma fonte pode trazer informações, que se transformam em tarefas, realizar ações para suas tarefas, como ler um documento ou enviar, responder ou alterar algo depois da sua aprovação, ou fazer as duas coisas. **Detalhes** tem um botão para cada opção, descrito com as palavras da própria fonte:

- E-mail: **Ler e-mails** e **Enviar e-mails que você aprovar**.
- Google Calendar: **Ler eventos** e **Adicionar e alterar eventos com sua aprovação**.
- Chats: **Enviar mensagens que você aprovar**. Intercom: **Enviar respostas que você aprovar**.
- Documentos e Notion: **Ler comentários e compartilhamentos** (Notion: **Ler comentários e menções**) e **Abrir documentos e fazer edições com sua aprovação** (Notion: **Abrir páginas e fazer edições com sua aprovação**).
- Linear: **Ler problemas** e **Adicionar e atualizar problemas com sua aprovação**.
- Todoist, Microsoft To Do e Google Tasks: **Adicionar e concluir tarefas**.
- Obsidian: **Editar notas com sua aprovação**.

Uma opção fica sempre ativada. Para interromper as duas, desconecte a fonte. Chats, apps de tarefas e Obsidian só têm a segunda opção: tudo o que trazem é recebido.

Com a primeira opção desativada, a fonte não sincroniza. Com a segunda desativada, sua Machine nunca lê, cria rascunhos ou altera nada nela. No Obsidian, **Editar notas com sua aprovação** fica desativada até você ativá-la.

## Remover uma fonte

Abra a fonte, toque em **Detalhes** e depois em **Desconectar**. Ela para de ler os dados. O que já trouxe permanece. Em uma Machine hospedada, as fontes cujo login é gerenciado pela página de configuração (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) mostram **Desconectar ↗**, que abre essa página.

**Desconectado recentemente** lista as contas do Google, Microsoft, Zoom, Slack, Stripe e Salesforce que você removeu nos últimos 30 dias, com as respectivas datas. Até o serviço confirmar, a conta aparece como Pendente e a Machine continua tentando. Uma conta do Google aparece uma só vez, mesmo que o Google Meet ou o Docs tenham login próprio. Cada conta aparece no seu tipo: uma conta do Google ou da Microsoft em **E-mail**, e uma conta do Slack em **Chat**.

## Logins salvos

Em sites como LinkedIn ou X, marque **Salvar para a próxima vez** ao entrar. **Logins** passa a listar esses sites. Se um site desconectar sua Machine, ela entra novamente com um toque. As senhas ficam criptografadas na sua Machine. **Esquecer** remove um login.

Um site pode ter várias contas, como **Trabalho** e **Pessoal**. **Salvar como** começa pela opção correspondente à tarefa, e **Outro nome…** permite escolher um nome. Uma tarefa usa o login da conta adequada. Se não estiver claro qual é, uma janela pergunta uma vez e guarda a escolha para aquela tarefa.

**Logins** lista cada site uma vez, com as contas logo abaixo: o nome de usuário e um menu com a categoria. Você pode mudar a categoria ali a qualquer momento. Os logins salvos antes da criação das categorias mostram **Trabalho ou pessoal?** até você escolher uma. Depois que você muda a categoria, uma tarefa que usava aquele login pede para escolher novamente.

**Importar** traz logins de um gerenciador de senhas. Escolha uma opção:

- **LastPass**, **Bitwarden** ou **Gerenciador de senhas do Google**: a página de exportação abre no navegador da sua Machine e aparece diretamente na janela, como acontece com a opção **Fazer** de uma tarefa. Entre no site e sua Machine continua até a exportação. Uma linha informa o que falta fazer, como digitar a senha mestra. O LastPass envia um link por e-mail para confirmar a exportação: sua Machine inicia o processo uma vez e abre o link automaticamente quando o e-mail chega a uma caixa de entrada conectada em até 10 minutos. Caso contrário, pede que você confirme e exporte novamente. No celular, a visualização aumenta o zoom até o campo de digitação. Se a página estiver diferente do esperado, aparecem as instruções para concluir manualmente. Sua Machine busca o arquivo, lê o conteúdo uma vez e o exclui.
- **1Password**: exporte um arquivo CSV pelo app 1Password no computador e escolha esse arquivo. Se `op` do 1Password estiver conectado na sua Machine, ela importa os dados de lá (e também de `lpass` do LastPass).
- **De um arquivo de exportação**: um arquivo CSV do 1Password, LastPass, Bitwarden ou Chrome. Exclua-o quando terminar.

Depois, marque os logins que quer manter. Sua Machine nunca entra no gerenciador de senhas por você, nunca digita nem lê a senha mestra e nunca mostra a página à assistente: você mesmo digita a senha na página.

Um login salvo só é usado no próprio endereço da web: no mesmo site, `https` e porta. Nunca em um endereço parecido nem em outro subdomínio.

## Verificações

**Verificações** mostra como sua Machine lê o que chega: as verificações recentes e o que cada uma encontrou. Consulte [Nenhuma tarefa nova](reviews-paused.md).

Cada conexão tem um artigo próprio nesta seção, com informações sobre o que ela lê e o que pode enviar.
