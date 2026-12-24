---
title: Conexões
area: connections
summary: Veja suas fontes em um só lugar: confira o status de cada uma, adicione novas ou desconecte as que não usa mais.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 8e318965ad361eb8
---
## Como estão

A aba **Conexões** lista suas fontes por tipo, com **Logins** e **Verificações** abaixo de uma linha. No celular, toque em um tipo para abri-lo e em **Conexões** para voltar. O tipo que tiver uma fonte precisando de você aparece primeiro. Cada fonte é uma linha com o status (Conectada, Aguardando a primeira sincronização, Reconectando automaticamente ou Precisa da sua ajuda) e o que recebeu recentemente. Toque nela para ver o cartão e **Detalhes**.

Uma sincronização com falha que foi compensada por uma sincronização posterior aparece em cinza. Só uma falha que ainda seja a mais recente aparece como problema, junto com a data da próxima tentativa.

Uma integração criada pela sua Machine espera pelo menos um minuto entre leituras comuns. Ela pode ler mais rápido quando tem mais conteúdo para buscar, e depois volta ao ritmo normal se várias leituras não trouxerem nada novo. Se o código parar de funcionar, por exemplo, depois de uma atualização, só essa integração é afetada. No cartão, aparece **O código precisa ser atualizado**. Peça à The Machine pelo chat para corrigir, e ela voltará a ler sozinha.

As contagens mostram tudo o que a integração trouxe, incluindo o [histórico](history.md), o que chegou nas últimas 24 horas e o que ainda não foi verificado. Um calendário conta os eventos.

Cada fonte tem o nome da conta, como o serviço a identifica: seu endereço, um perfil no X, um espaço de trabalho no Slack ou de quem é a conta do Signal ou Telegram. Abaixo do nome, aparece **Trabalho** ou **Pessoal**, além do endereço ou nome de usuário quando isso não fica claro pelo nome. Se houver duas fontes do mesmo tipo com o mesmo nome, aparece também uma informação que as diferencia, como Slack ou X, ou o endereço do espaço de trabalho.

Cada fonte também informa em uma linha o que recebe e, se puder realizar ações, que só faz isso quando você pressiona **Enviar** ou aprova.

## Adicionar uma fonte

Abra um tipo (**E-mail**, **Calendário**, **Chat**, **Reuniões**, **Documentos e arquivos**, **Clientes**, **Projetos e tarefas**, **Código**, **Outras**) e escolha uma fonte em **Adicionar outro**, ou abaixo da lista quando ainda não houver nenhuma conectada. As opções mais abrangentes aparecem por último: **Outro e-mail** em E-mail, **Link de calendário (ICS)** e **Outro calendário** em Calendário. O Exchange Server lê reuniões, então fica em Calendário.

Cada tipo oferece apenas as fontes correspondentes. Em uma Machine hospedada, **E-mail** também inclui **Conectar Google**, **Conectar Microsoft** e **Conectar outro e-mail**, e todos os tipos terminam com **Falta alguma fonte? Peça para adicioná-la.** Enquanto o formulário de uma fonte está aberto, só aparecem o formulário e **Voltar**.

**Sugerido para você** aparece no topo de **Conexões** quando sua Machine identifica um motivo para sugerir uma fonte. O motivo aparece em uma linha: e-mails do Stripe, reuniões do Zoom no seu calendário, mensagens com links para Google Docs ou uma configuração que não foi concluída. A fonte também continua no próprio grupo, marcada como **Sugerido**. Essas informações são contadas na sua Machine, nada sai dela. Uma fonte conectada nunca é sugerida.

O Microsoft Teams aparece duas vezes: em **Chat**, para as conversas, e em **Reuniões**, como **Reuniões do Teams**, para as anotações das reuniões. Ambos usam o mesmo login da Microsoft, então conectar um também conecta o outro.

Uma fonte que você já conectou aparece na lista junto com a conta. Selecione-a para adicionar outra ao lado. O formulário informa isso e inclui um link para a fonte que você já tem.

Preencha as informações necessárias, como uma chave ou um endereço, escolha **Trabalho** e a empresa correspondente ou **Pessoal** (em e-mails e calendários, essa escolha só aparece quando o endereço não deixa isso claro) e pressione **Conectar**. Um site como LinkedIn ou X abre o login no navegador da sua Machine e continua automaticamente depois que você entra. GitHub, WhatsApp e Codex mostram um código para inserir. As conversas do Telegram e do Signal mostram um código QR para escanear.

Se o login do LinkedIn travar, escolha **Use o navegador da sua Machine** para continuar de onde parou.

**Cancelar** interrompe a adição. Se você saiu antes de concluir, abra **Conexões** novamente em qualquer dispositivo para continuar da mesma etapa. Depois de conectada, sua Machine começa a ler a fonte imediatamente e mostra o status da primeira sincronização.

Em uma Machine hospedada, as fontes que têm login próprio permitem que você entre por aqui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Escolha **Trabalho** ou **Pessoal** e pressione o botão de login, como **Fazer login com o Google**. Você volta para este formulário, que mostra o resultado. GitHub, WhatsApp, Codex, conversas do Telegram e seu celular Android também mostram o código aqui.

Se o LinkedIn ou o X ainda estiver aguardando seu login, a outra conexão continua mostrando o próprio código ou resultado. Pressione **Voltar** nesse formulário para retomar o login pendente. Se tentar adicionar outra fonte que também executa a configuração na sua Machine, ela pedirá que você conclua ou interrompa a configuração pendente.

No seu próprio computador, você entra nas mesmas fontes depois de parear sua Machine com sua conta. Na primeira vez, pressione **Parear esta Machine**. Algumas fontes também oferecem outra opção, como seu próprio app ou uma chave.

**Reconectar** em uma fonte abre o mesmo formulário. O mesmo acontece com **Reconectar** e **Concluir** em **Precisa de você**. No seu próprio computador, `assistant connect` faz o mesmo no terminal.

## Trabalho ou pessoal

Cada fonte é classificada como de trabalho, para uma empresa que você identifica, ou pessoal. Altere essa classificação em **Detalhes**: o menu lista suas empresas, **Pessoal** e **Trabalho, outra empresa…**. **Inferido** significa que sua Machine identificou a classificação pelo endereço. As tarefas de trabalho aguardam seus dias de trabalho.

O e-mail e os calendários do Google e da Microsoft usam o endereço quando ele deixa isso claro: um provedor de e-mail como Gmail ou Outlook.com é pessoal, e o domínio da sua equipe é de trabalho. Um endereço que tenha o nome de uma empresa que você já conectou para o trabalho, como acme.io ao lado de acme.com, fica associado a essa empresa.

Caso contrário, sua Machine pergunta uma vez, logo depois que você entra. **Mudar** permite definir a classificação. Se um e-mail posterior indicar a outra opção, a tarefa **Aproveite mais a The Machine** perguntará uma vez se você quer alterá-la.

## Recursos

Uma fonte pode receber informações (o que chega se transforma em tarefas), executar ações para suas tarefas (ler um documento ou enviar, responder ou alterar algo depois da sua aprovação) ou fazer as duas coisas. Em **Detalhes**, há uma opção para cada recurso, com o nome usado pela fonte:

- E-mail: **Ler e-mails** e **Enviar e-mails que você aprovar**.
- Google Calendar: **Ler eventos** e **Adicionar e alterar eventos com sua aprovação**.
- Chats: **Enviar mensagens que você aprovar**. Intercom: **Enviar respostas que você aprovar**.
- Documentos e Notion: **Ler comentários e compartilhamentos** (Notion: **Ler páginas e comentários**) e **Abrir documentos e fazer edições com sua aprovação** (Notion: **Abrir páginas e fazer edições com sua aprovação**).
- Linear: **Ler problemas** e **Adicionar e atualizar problemas com sua aprovação**.
- Todoist, TickTick, Microsoft To Do e Google Tasks: **Adicionar e concluir tarefas**.
- Obsidian: **Editar notas com sua aprovação**.

Uma opção sempre fica ativada. Para desativar as duas, desconecte a fonte. Um chat, um app de tarefas e o Obsidian só têm a segunda opção: tudo o que recebem sempre chega à sua Machine.

Com a primeira opção desativada, a fonte não sincroniza. Com a segunda desativada, sua Machine nunca lê, cria rascunhos nem altera nada nela. No Obsidian, **Editar notas com sua aprovação** fica desativada até você ativá-la.

## Remover uma fonte

Abra a fonte, toque em **Detalhes** e depois em **Desconectar**. Ela para de ler. O conteúdo que já trouxe continua disponível.

Em uma Machine hospedada, o processo leva um ou dois minutos para Google Meet, Google Tasks, Slack, Zoom, Stripe e Salesforce. Uma conta do Google ou da Microsoft, que pode ser compartilhada por várias conexões, mostra **Desconectar ↗**, que abre a página de configuração. Google Docs, Microsoft OneDrive, Teams e To Do mostram **Remover ↗**, que abre a linha correspondente.

**Desconectado recentemente** lista as contas do Google, Microsoft, Zoom, Slack, Stripe e Salesforce que você removeu nos últimos 30 dias, junto com a data. Até o serviço confirmar, aparece Pendente e a tentativa continua. Uma conta do Google aparece uma só vez, mesmo que Google Meet ou Docs tenha tido um login próprio. Cada conta aparece no tipo correspondente: uma conta do Google ou da Microsoft em **E-mail**, e uma conta do Slack em **Chat**.

## Logins salvos

Para sites como LinkedIn ou X, marque **Salvar para a próxima vez** ao entrar. Os logins aparecem em **Logins**. Quando um site desconectar sua Machine, você poderá entrar de novo com um toque. As senhas ficam criptografadas na sua Machine. **Esquecer** remove um login.

Um site pode ter várias contas, como **Trabalho** e **Pessoal**. **Salvar como** começa pela opção correspondente à tarefa, e **Outro nome…** permite dar um nome personalizado. Uma tarefa entra com a conta adequada. Quando isso não fica claro, uma janela pergunta uma vez qual conta usar e guarda a escolha para aquela tarefa.

**Logins** lista cada site uma vez, com as contas abaixo: o nome de usuário e um menu com a classificação. Você pode alterá-la a qualquer momento. Os logins salvos antes da criação das contas mostram **Trabalho ou pessoal?** até você escolher uma opção. Se você alterar a classificação, uma tarefa que já usou esse login perguntará novamente qual conta usar.

**Importar** adiciona logins de um gerenciador de senhas. Escolha uma opção:

- **LastPass**, **Bitwarden** ou **Gerenciador de senhas do Google**: a página de exportação abre no navegador da sua Machine, dentro da janela, como acontece com a opção **Fazer** de uma tarefa. Entre no site, e sua Machine continua até a exportação. Uma linha informa o que falta fazer, como digitar a senha mestra. O LastPass envia um link por e-mail para confirmar a exportação. Sua Machine inicia o processo uma vez e abre o link automaticamente quando o e-mail chega a uma caixa conectada dentro de 10 minutos. Caso contrário, pede que você confirme e exporte novamente. No celular, a tela aumenta o zoom até o campo de texto. Se a página estiver diferente do esperado, as etapas para concluir manualmente aparecem. Sua Machine pega o arquivo, lê uma vez e o exclui.
- **1Password**: exporte um CSV pelo app do 1Password em um computador e escolha o arquivo. Se `op` do 1Password estiver conectado na sua Machine, ela lê o arquivo de lá (o `lpass` do LastPass também).
- **De um arquivo de exportação**: um CSV do 1Password, LastPass, Bitwarden ou Chrome. Exclua o arquivo quando terminar.

Depois, marque os logins que quer manter. Sua Machine nunca entra no gerenciador de senhas por você, nunca digita nem lê a senha mestra e nunca mostra a página à assistente. Você digita a senha na própria página.

Um login salvo só é usado no próprio endereço da web: o mesmo site, `https` e porta. Ele não é usado em um endereço parecido nem em outro subdomínio.

## Verificações

**Verificações** mostra como sua Machine lê o que chega: as verificações recentes e o que cada uma encontrou. Consulte [Nenhuma tarefa nova](reviews-paused.md).

Cada conexão tem um artigo nesta seção com informações sobre o que ela lê e o que pode enviar.
