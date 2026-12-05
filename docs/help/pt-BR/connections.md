---
title: Conexões
area: connections
summary: Veja suas fontes em um só lugar: confira como estão, adicione uma nova ou desconecte uma.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f0b908e223714763
---
## Como estão

A aba **Conexões** lista suas fontes por tipo, com **Logins** e **Verificações** abaixo de uma linha. No celular, toque em um tipo para abri-lo e em **Conexões** para voltar. O tipo que tiver uma fonte que precisa de você aparece primeiro. Cada fonte é uma linha que mostra como está (Conectada, Aguardando a primeira sincronização, Reconectando automaticamente ou Precisa da sua ajuda) e o que chegou recentemente. Toque nela para ver o cartão e **Detalhes**.

Uma sincronização com falha que foi compensada por uma sincronização posterior aparece em cinza. Só uma falha que ainda é a mais recente aparece como problema, com o horário da próxima tentativa.

As contagens mostram tudo o que a fonte trouxe, inclusive o [histórico](history.md), o que chegou nas últimas 24 horas e o que ainda não foi verificado. Os calendários contam os eventos.

Cada fonte tem o nome da conta, como o serviço a identifica: seu endereço, um perfil do X, um espaço de trabalho do Slack ou de quem é o Signal ou o Telegram. Abaixo do nome, aparece primeiro **Trabalho** ou **Pessoal**, além do endereço ou nome de usuário quando o nome não deixa isso claro. Se houver duas fontes do mesmo tipo com o mesmo nome, também aparece o que as diferencia, como Slack ou X, ou o endereço do espaço de trabalho.

Cada fonte também descreve em uma linha o que traz e, se puder realizar ações, informa que só age depois que você toca em **Enviar** ou aprova a ação.

## Adicionar uma fonte

Abra um tipo (**E-mail**, **Calendário**, **Chat**, **Reuniões**, **Documentos e arquivos**, **Clientes**, **Projetos e tarefas**, **Código**, **Outras**) e escolha uma fonte em **Adicionar outro**, ou abaixo da lista se ainda não houver nenhuma conectada. As opções genéricas aparecem no fim: **Outro e-mail** em E-mail, **Link de calendário (ICS)** e **Outro calendário** em Calendário. O Exchange Server lê reuniões, por isso fica em Calendário.

Cada tipo mostra apenas as fontes correspondentes. Em uma Machine hospedada, **E-mail** também tem **Conectar Google**, **Conectar Microsoft** e **Conectar outro e-mail**, e todos os tipos terminam com **Falta alguma fonte? Peça para adicionar.** Enquanto o formulário de uma fonte está aberto, só aparecem o formulário e **Voltar**.

**Sugerido para você** aparece no topo de **Conexões** quando sua Machine identifica um motivo para sugerir uma fonte. O motivo é descrito em uma linha: e-mails da Stripe, reuniões do Zoom no seu calendário, mensagens com links para Google Docs ou uma configuração que não foi concluída. A fonte também continua no próprio grupo, com a indicação **Sugerido**. Essas informações são verificadas na sua Machine; nada sai dela. Uma fonte conectada nunca é sugerida.

O Microsoft Teams aparece duas vezes: em **Chat**, para as conversas, e em **Reuniões**, como **Reuniões do Teams**, para as notas das reuniões. As duas opções usam o mesmo login da Microsoft, então conectar uma também conecta a outra.

A lista indica quando você já conectou uma fonte e mostra a conta correspondente. Selecione-a para adicionar outra ao lado: o formulário informa isso e mostra um link para a fonte que você já tem.

Preencha as informações necessárias, como uma chave ou um endereço, escolha **Trabalho** com o nome da empresa ou **Pessoal** (para e-mails e calendários, essa opção só aparece quando o endereço não indica qual escolher) e toque em **Conectar**. Um site como LinkedIn ou X abre a tela de login no navegador da sua Machine e continua automaticamente depois que você entra. GitHub, WhatsApp e Codex mostram um código para inserir. As conversas do Telegram e do Signal mostram um código QR para ler.

**Cancelar** interrompe a adição. Saiu antes de concluir? Abra **Conexões** novamente, em qualquer dispositivo, e o processo continua de onde parou. Depois de conectar, sua Machine começa a ler a fonte na hora e mostra o andamento da primeira sincronização.

Em uma Machine hospedada, as fontes que têm um login próprio permitem entrar por aqui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Escolha **Trabalho** ou **Pessoal** e toque no botão de login, como **Entrar com Google**. Você volta a este formulário, que mostra o resultado. GitHub, WhatsApp, Codex, as conversas do Telegram e seu celular Android também mostram o código aqui.

No seu próprio computador, essas mesmas fontes permitem entrar quando sua Machine está pareada com sua conta: na primeira vez, toque em **Parear esta Machine**. Algumas também oferecem outra opção, como seu próprio app ou uma chave.

**Reconectar**, em uma fonte ou em **Precisa de você**, abre o mesmo formulário. No seu próprio computador, `assistant connect` faz o mesmo no terminal.

## Trabalho ou pessoal

Cada fonte é classificada como de trabalho, para uma empresa que você informa, ou pessoal. Mude essa opção em **Detalhes**. **Estimado** significa que sua Machine identificou a categoria pelo endereço. As tarefas de trabalho ficam aguardando seus dias de trabalho.

O Google e a Microsoft identificam se os e-mails e calendários são de trabalho ou pessoais pelo endereço, quando isso está claro: provedores de e-mail como Gmail ou Outlook.com são pessoais, e o domínio da sua equipe indica trabalho. Caso contrário, a Machine pergunta uma vez, logo depois que você entra. **Mudar** permite definir a categoria. Se os e-mails indicarem outra categoria depois, a tarefa **Aproveite mais a The Machine** pergunta uma vez se você quer mudar.

## Recursos

Uma fonte pode trazer sinais (o que chega vira tarefa), realizar ações para suas tarefas (ler um documento ou enviar, responder ou alterar algo depois da sua aprovação), ou fazer as duas coisas. Se fizer as duas, **Detalhes** mostra uma opção para cada recurso: **Traz sinais** e **Pode fazer coisas**. Um dos dois precisa ficar ativado. Para desativar ambos, desconecte a fonte. Uma conversa, o Todoist, o Microsoft To Do, o Google Tasks e o Obsidian só têm a opção **Pode fazer coisas**.

Com **Traz sinais** desativado, a fonte não sincroniza. Com **Pode fazer coisas** desativado, sua Machine nunca lê, cria rascunhos ou altera nada nessa fonte. No Obsidian, **Pode fazer coisas** fica desativado até você ativar.

## Remover uma fonte

Abra a fonte, toque em **Detalhes** e depois em **Desconectar**. Ela para de ser lida. O que já trouxe continua disponível. Em uma Machine hospedada, as fontes cujo login fica na página de configuração mostram **Desconectar ↗**. Isso abre a página de configuração. São elas: Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce.

**Desconectado recentemente** lista as contas do Google, Microsoft, Zoom, Slack, Stripe e Salesforce que você removeu nos últimos 30 dias, com a data da remoção. Até o serviço confirmar, aparece Pendente e a tentativa continua. Uma conta do Google aparece uma vez, mesmo quando o Google Meet ou o Docs tinham um login próprio. Cada conta aparece no tipo correspondente: uma conta do Google ou da Microsoft em **E-mail**, e uma conta do Slack em **Chat**.

## Logins salvos

Em sites como LinkedIn ou X, marque **Salvar para a próxima vez** quando entrar. Depois, **Logins** lista esses sites e, quando um site desconecta sua Machine, ela entra novamente com um toque. As senhas permanecem criptografadas na sua Machine. **Esquecer** remove um login.

Um site pode ter várias contas, como **Trabalho** e **Pessoal**. **Salvar como** começa pela categoria da própria tarefa. **Outro nome…** permite dar um nome personalizado. A tarefa entra com a conta correspondente. Quando não dá para saber qual usar, uma janela pergunta uma vez e guarda a resposta para aquela tarefa.

**Logins** lista cada site uma vez, com as contas abaixo: o nome de usuário e um menu com a categoria. Você pode mudar a categoria ali quando quiser. Os logins salvos antes da inclusão de categorias mostram **Trabalho ou pessoal?** até você escolher uma. Depois que você mudar a categoria, as tarefas que usavam aquele login perguntam novamente qual conta usar.

**Importar** adiciona logins de um gerenciador de senhas. Escolha uma opção:

- **LastPass**, **Bitwarden** ou **Gerenciador de senhas do Google**: a página de exportação abre no navegador da sua Machine, dentro da janela, como acontece com o **Fazer** de uma tarefa. Entre nessa página, e sua Machine continua até a exportação. Uma linha informa o que falta você fazer, como digitar sua senha mestra. O LastPass envia por e-mail um link para confirmar a exportação. Sua Machine inicia o processo uma vez e abre o link sozinha quando o e-mail chega a uma caixa de entrada conectada em até 10 minutos. Caso contrário, pede que você confirme e exporte novamente. No celular, a tela amplia a área onde você digita. Se a página estiver diferente do esperado, aparecem instruções para concluir manualmente. Sua Machine recebe o arquivo, lê uma vez e o exclui.
- **1Password**: exporte um CSV pelo app do 1Password em um computador e escolha esse arquivo. Se o `op` do 1Password estiver conectado à sua Machine, ela lê os dados de lá. O mesmo vale para o `lpass` do LastPass.
- **De um arquivo de exportação**: um CSV do 1Password, LastPass, Bitwarden ou Chrome. Exclua o arquivo quando terminar.

Depois, marque os logins que quer manter. Sua Machine nunca entra no gerenciador de senhas por você, nunca digita nem lê sua senha mestra e nunca mostra a página à assistente. Você mesma digita a senha na página.

Um login salvo só é usado no próprio endereço da web: o mesmo site, `https` e porta. Não é usado em um endereço parecido nem em outro subdomínio.

## Verificações

**Verificações** mostra como sua Machine lê o que chega: as verificações recentes e o que cada uma encontrou. Consulte [Nenhuma tarefa nova](reviews-paused.md).

Cada conexão tem um artigo próprio nesta seção, que explica o que ela lê e o que pode enviar.
