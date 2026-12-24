---
title: Conexões
area: connections
summary: Veja suas fontes em um só lugar: confira como cada uma está, adicione uma nova ou desconecte uma.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b2b3c51a78abf999
---
## Como estão

A aba **Conexões** mostra suas fontes por tipo, com **Logins** e **Verificações** abaixo de uma linha. No celular, toque em um tipo para abri-lo e em **Conexões** para voltar. Primeiro, abre o tipo que tem uma fonte que precisa de você. Cada fonte aparece em uma linha: como está (Conectada, Aguardando a primeira sincronização, Reconectando automaticamente ou Precisa da sua ajuda) e o que recebeu recentemente. Toque nela para abrir o cartão e ver **Detalhes**.

Uma sincronização que falhou, mas foi compensada por outra posterior, aparece em cinza. Só uma falha que ainda é a mais recente aparece como problema, junto com a informação de quando haverá uma nova tentativa.

Um conector criado pela sua Machine espera pelo menos um minuto entre leituras normais. Ele pode ler mais rápido quando tem mais conteúdo para trazer e volta ao ritmo normal se várias leituras não trouxerem nada novo. Se o código parar de funcionar, por exemplo, depois de uma atualização, só esse conector para. No cartão, aparece **O código precisa ser atualizado**: peça à The Machine no chat para corrigir o problema, e o conector voltará a ler sozinho.

As contagens mostram tudo o que a fonte trouxe, inclusive o [histórico](history.md), o que chegou nas últimas 24 horas e o que ainda não foi verificado. Um calendário conta os eventos.

Cada fonte tem o nome da conta, como o serviço a identifica: seu endereço, um perfil do X, um espaço de trabalho do Slack ou o nome de quem usa aquele Signal ou Telegram. Abaixo do nome, aparece **Trabalho** ou **Pessoal**, além do endereço ou nome de usuário quando isso ainda não fica claro pelo nome. Se duas fontes do mesmo tipo tiverem o mesmo nome, também aparece o que diferencia uma da outra, como Slack ou X, ou o endereço do espaço de trabalho.

Cada fonte também diz em uma linha o que ela traz e, se puder realizar ações, informa que só faz isso depois que você toca em **Enviar** ou aprova a ação.

## Adicionar uma fonte

Abra um tipo (**E-mail**, **Calendário**, **Chat**, **Reuniões**, **Documentos e arquivos**, **Clientes**, **Projetos e tarefas**, **Código**, **Análises**, **Outras**) e escolha uma fonte em **Adicionar outro**, ou abaixo da lista se ainda não houver nenhuma conectada. No fim, aparecem opções genéricas: **Outro e-mail** em E-mail, **Link de calendário (ICS)** e **Outro calendário** em Calendário. O Exchange Server lê reuniões, por isso fica em Calendário.

Cada tipo mostra apenas as fontes correspondentes. Em uma Machine hospedada, **E-mail** também oferece **Conectar Google**, **Conectar Microsoft** e **Conectar outro e-mail**. No fim de cada tipo, aparece **Sentindo falta de uma fonte? Peça para adicioná-la.** Enquanto o formulário de uma fonte estiver aberto, só ele e **Voltar** aparecem.

**Sugerido para você** aparece no topo de **Conexões** quando sua Machine identifica um motivo para recomendar uma fonte. O motivo é explicado em uma linha: e-mails do Stripe, reuniões do Zoom no seu calendário, mensagens com links para Google Docs ou uma configuração que não foi concluída. A fonte também aparece no grupo correspondente, marcada como **Sugerido**. Sua Machine faz essa contagem localmente. Nada sai dela. Uma fonte conectada nunca é sugerida.

O Microsoft Teams aparece duas vezes: em **Chat**, para as conversas, e em **Reuniões**, como **Reuniões do Teams**, para as anotações das reuniões. As duas opções usam o mesmo login da Microsoft, então conectar uma também conecta a outra.

Se você já conectou uma fonte, ela aparece na lista com a conta correspondente. Selecione-a para adicionar outra ao lado. O formulário informa isso e inclui um link para a que você já tem.

Preencha as informações necessárias, como uma chave ou um endereço, escolha **Trabalho** com a empresa correspondente ou **Pessoal**. E-mail e calendários só perguntam quando o endereço não deixa isso claro. Depois, toque em **Conectar**. Um site como LinkedIn ou X abre a tela de login no navegador da sua Machine e continua automaticamente depois que você entra. GitHub, WhatsApp e Codex mostram um código para inserir. Os chats do Telegram e do Signal mostram um código QR para escanear.

Se o login do LinkedIn travar, escolha **Use o navegador da sua Machine** para continuar de onde parou.

Toque em **Cancelar** para interromper a conexão. Se você saiu antes de concluir, abra **Conexões** novamente em qualquer dispositivo. O processo continua de onde parou. Depois de conectar, sua Machine começa a ler a fonte na hora e mostra como está a primeira sincronização.

Em uma Machine hospedada, as fontes que têm login próprio permitem que você entre por aqui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Escolha **Trabalho** ou **Pessoal** e toque no botão de login, como **Entrar com o Google**. Você volta a este formulário, que mostra o resultado. GitHub, WhatsApp, Codex, chats do Telegram e seu celular Android também mostram o código aqui.

Se o LinkedIn ou o X ainda estiver aguardando seu login, a outra conexão continua mostrando o próprio código ou resultado. Toque em **Voltar** nesse formulário para continuar o login pendente. Se tentar adicionar outra fonte que também configura tudo na sua Machine, ela pedirá que você conclua ou interrompa a conexão pendente.

No seu próprio computador, essas fontes permitem que você faça login depois que sua Machine estiver pareada com sua conta. Na primeira vez, toque em **Parear esta Machine**. Algumas também oferecem outra opção, como usar seu próprio aplicativo ou uma chave.

Toque em **Reconectar** em uma fonte para abrir o mesmo formulário. **Reconectar** e **Concluir** em **Precisa de você** também abrem esse formulário. No seu próprio computador, `assistant connect` faz o mesmo pelo terminal.

## Trabalho ou pessoal

Cada fonte é classificada como de trabalho, para uma empresa que você informa, ou pessoal. Altere essa classificação em **Detalhes**: o menu lista cada uma das suas empresas, **Pessoal** e **Trabalho, outra empresa…**. **Estimado** indica que sua Machine deduziu a classificação pelo endereço. As tarefas de trabalho aguardam seus dias de trabalho.

O e-mail e os calendários do Google e da Microsoft usam o endereço quando ele deixa a classificação clara: um provedor de e-mail como Gmail ou Outlook.com é pessoal, e o domínio da sua equipe é de trabalho. Um endereço que use o nome de uma empresa que você já conectou para o trabalho, como acme.io ao lado de acme.com, fica associado a essa empresa.

Caso contrário, a pergunta aparece uma vez, logo depois que você entra. **Mudar** permite definir a classificação. Se mais tarde um e-mail da fonte indicar a outra opção, a tarefa **Aproveite mais a The Machine** perguntará uma vez se você quer alterá-la.

## Permissões

Uma fonte pode trazer conteúdo, que se transforma em tarefas, realizar ações para suas tarefas, como ler um documento ou enviar, responder ou alterar algo depois da sua aprovação, ou fazer as duas coisas. Em **Detalhes**, há um botão para cada permissão, descrita com as palavras da própria fonte:

- E-mail: **Ler e-mails** e **Enviar e-mails que você aprovar**.
- Google Calendar: **Ler eventos** e **Adicionar e alterar eventos com sua aprovação**.
- Chats: **Enviar mensagens que você aprovar**. Intercom: **Enviar respostas que você aprovar**.
- Docs e Notion: **Ler comentários e compartilhamentos** (Notion: **Ler páginas e comentários**) e **Abrir documentos e fazer edições com sua aprovação** (Notion: **Abrir páginas e fazer edições com sua aprovação**).
- Linear: **Ler problemas** e **Adicionar e atualizar problemas com sua aprovação**.
- Todoist, TickTick, Microsoft To Do e Google Tasks: **Adicionar e concluir tarefas**.
- Obsidian: **Editar notas com sua aprovação**.

Uma permissão fica sempre ativada. Para interromper as duas, desconecte a fonte. Chats, aplicativos de tarefas e Obsidian têm apenas a segunda opção. O conteúdo que trazem sempre é sincronizado.

Se a primeira opção estiver desativada, a fonte não sincroniza. Se a segunda estiver desativada, sua Machine nunca lê, cria rascunhos ou altera nada nessa fonte. No Obsidian, **Editar notas com sua aprovação** fica desativado até você ativá-lo.

## Remover uma fonte

Abra a fonte, toque em **Detalhes** e depois em **Desconectar**. Ela para de ler. O que já trouxe continua disponível.

Em uma Machine hospedada, a desconexão do Google Meet, Google Tasks, Slack, Zoom, Stripe e Salesforce leva um ou dois minutos. Uma conta do Google ou da Microsoft, que pode ser compartilhada por várias conexões, mostra **Desconectar ↗**, que abre a página de configuração da conta. Google Docs, Microsoft OneDrive, Teams e To Do mostram **Remover ↗**, que abre a linha correspondente na página.

**Desconectado recentemente** lista as contas do Google, Microsoft, Zoom, Slack, Stripe e Salesforce que você removeu nos últimos 30 dias e quando foram removidas. Enquanto o serviço não confirmar, aparece Pendente e a Machine continua tentando. Uma conta do Google aparece uma só vez, mesmo quando o Google Meet ou o Docs tinha um login próprio. Cada conta aparece no tipo correspondente: uma conta do Google ou da Microsoft em **E-mail**, e o Slack em **Chat**.

## Logins salvos

Para sites como LinkedIn ou X, marque **Salvar para a próxima vez** ao entrar. Depois, **Logins** mostra esses sites. Quando um deles desconectar sua Machine, você poderá entrar novamente com um toque. As senhas ficam criptografadas na sua Machine. Toque em **Esquecer** para remover um login.

Um site pode ter várias contas, como **Trabalho** e **Pessoal**. **Salvar como** começa na categoria da própria tarefa, e **Outro nome…** permite escolher um nome. Uma tarefa entra com a conta correspondente. Se não ficar claro qual usar, uma caixa de diálogo perguntará uma vez e lembrará sua escolha para essa tarefa.

**Logins** mostra cada site uma vez, com as contas correspondentes abaixo: o nome de usuário e um menu com a categoria. Você pode alterá-la a qualquer momento. Os logins salvos antes da criação das categorias mostram **Trabalho ou pessoal?** até você escolher uma. Se você mudar a categoria, uma tarefa que usava esse login perguntará novamente qual conta usar.

**Importar** traz logins de um gerenciador de senhas. Escolha uma opção:

- **LastPass**, **Bitwarden** ou **Gerenciador de senhas do Google**: a página de exportação do serviço abre no navegador da sua Machine, dentro da caixa de diálogo, como acontece com o botão **Fazer** de uma tarefa. Entre na página para que sua Machine continue até a exportação. Uma linha informa o que falta fazer, como digitar sua senha mestra. O LastPass envia um link para confirmar a exportação por e-mail: sua Machine inicia a exportação uma vez e abre o link automaticamente quando o e-mail chega a uma caixa de entrada conectada em até 10 minutos. Caso contrário, pede que você confirme e exporte de novo. No celular, a visualização aproxima a área onde você digita. Se a página estiver diferente do esperado, aparecem instruções para concluir manualmente. Sua Machine pega o arquivo, lê uma vez e o exclui.
- **1Password**: exporte um CSV pelo aplicativo 1Password no computador e escolha esse arquivo. Se o `op` do 1Password estiver conectado na sua Machine, ela lê o arquivo de lá (o `lpass` do LastPass também).
- **De um arquivo de exportação**: um CSV do 1Password, LastPass, Bitwarden ou Chrome. Exclua o arquivo quando terminar.

Depois, marque quais logins quer manter. Sua Machine nunca entra no gerenciador de senhas por você, nunca digita nem lê sua senha mestra e nunca mostra a página à assistente. Você digita a senha na própria página.

Um login salvo só é usado no endereço correspondente: o mesmo site, `https` e porta. Não é usado em um endereço parecido nem em outro subdomínio.

## Verificações

**Verificações** mostra como sua Machine lê o conteúdo recebido: as verificações recentes e o que cada uma encontrou. Consulte [Nenhuma tarefa nova](reviews-paused.md).

Cada conexão tem um artigo próprio nesta seção, com informações sobre o que ela lê e o que pode enviar.
