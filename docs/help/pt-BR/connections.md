---
title: Conexões
area: connections
summary: Veja suas fontes em um só lugar: confira como estão, adicione uma nova ou desconecte uma fonte.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: ffa2cda150d048b3
---
## Como estão

A aba **Conexões** lista suas fontes por tipo, com **Logins** e **Verificações** abaixo de uma linha. No celular, toque em um tipo para abri-lo e em **Conexões** para voltar. Se uma fonte precisar de você, o tipo que a contém aparece primeiro. Cada fonte aparece em uma linha: o status (Conectada, Aguardando a primeira sincronização, Reconectando automaticamente ou Precisa da sua ajuda) e o que chegou recentemente. Toque nela para ver o cartão e **Detalhes**.

Uma sincronização que falhou, mas foi compensada por outra posterior, aparece em cinza. Só uma falha que ainda seja a mais recente aparece como problema, com a informação de quando haverá uma nova tentativa.

Um conector criado pela sua Machine espera pelo menos um minuto entre leituras comuns. Ele pode ler com mais frequência quando há mais conteúdo para trazer e volta ao ritmo normal se várias leituras não encontrarem nada novo.

Os números mostram tudo o que foi trazido, incluindo o [histórico](history.md), o que chegou nas últimas 24 horas e o que ainda não foi verificado. No caso de um calendário, eles contam os eventos.

Cada fonte tem o nome da conta, como o serviço a identifica: seu endereço, um perfil do X, um workspace do Slack ou de quem é a conta do Signal ou do Telegram. Abaixo do nome aparece primeiro **Trabalho** ou **Pessoal** e, se o nome não deixar isso claro, o endereço ou nome de usuário. Se duas fontes do mesmo tipo tiverem o mesmo nome, também aparece uma informação que as diferencia, como Slack ou X, ou o endereço do workspace.

Cada fonte também informa, em uma linha, o que traz e, se puder realizar ações, que só fará isso depois que você tocar em **Enviar** ou aprovar a ação.

## Adicionar uma fonte

Abra um tipo (**E-mail**, **Calendário**, **Chat**, **Reuniões**, **Documentos e arquivos**, **Clientes**, **Projetos e tarefas**, **Código**, **Outras**) e escolha uma fonte em **Adicionar outro**, ou abaixo da lista se ainda não houver nenhuma conectada. As opções genéricas aparecem por último: **Outro e-mail** em E-mail, **Link de calendário (ICS)** e **Outro calendário** em Calendário. O Exchange Server lê reuniões, por isso aparece em Calendário.

Cada tipo oferece apenas as fontes correspondentes. Em uma Machine hospedada, **E-mail** também oferece **Conectar Google**, **Conectar Microsoft** e **Conectar outro e-mail**. No fim de cada tipo aparece **Falta alguma fonte? Peça para adicionar.** Enquanto o formulário de uma fonte estiver aberto, só ele e **Voltar** aparecem.

**Sugerido para você** aparece no topo de **Conexões** quando sua Machine identifica um motivo para adicionar uma fonte. O motivo aparece em uma linha: e-mails da Stripe, reuniões do Zoom no calendário, mensagens com links para Google Docs ou uma configuração que não foi concluída. A fonte também continua no grupo correspondente, marcada como **Sugerido**. Essa contagem é feita na sua Machine. Nada sai dela. Uma fonte conectada nunca é sugerida.

O Microsoft Teams aparece duas vezes: em **Chat**, para as conversas, e em **Reuniões**, como **Reuniões do Teams**, para as notas das reuniões. As duas opções usam o mesmo login da Microsoft, então conectar uma também conecta a outra.

Se uma fonte já estiver conectada, isso aparece na lista junto com a conta. Escolha-a para adicionar outra ao lado da existente. O formulário informa isso e inclui um link para a fonte que você já tem.

Preencha as informações necessárias, como uma chave ou um endereço, escolha **Trabalho** e a empresa correspondente ou **Pessoal**. Para e-mails e calendários, essa escolha só aparece se o endereço não indicar a categoria. Depois, toque em **Conectar**. Um site como LinkedIn ou X abre a página de login no navegador da sua Machine e continua automaticamente quando você entrar. GitHub, WhatsApp e Codex mostram um código para inserir. Para conversas do Telegram e do Signal, aparece um código QR para escanear.

Se o login do LinkedIn travar, escolha **Use o navegador da sua Machine** para continuar de onde parou.

**Cancelar** interrompe a adição. Se você saiu antes de terminar, abra **Conexões** novamente em qualquer dispositivo para continuar da mesma etapa. Depois de conectar, sua Machine começa a ler a fonte na hora e mostra o andamento da primeira sincronização.

Em uma Machine hospedada, as fontes que têm login próprio permitem entrar aqui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Escolha **Trabalho** ou **Pessoal** e toque no botão de login, como **Entrar com Google**. Você volta a este formulário, que mostra o resultado. GitHub, WhatsApp, Codex, conversas do Telegram e seu celular Android também mostram o código aqui.

Se o LinkedIn ou o X ainda estiver aguardando seu login, a outra conexão continua mostrando o próprio código ou resultado. Toque em **Voltar** nesse formulário para retomar o login pendente. Se tentar adicionar outra fonte que também configura tudo na sua Machine, será necessário concluir ou interromper a configuração pendente.

No seu próprio computador, as mesmas fontes permitem entrar depois que sua Machine é pareada com sua conta. Na primeira vez, toque em **Parear esta Machine**. Algumas fontes também oferecem outra opção, como seu próprio app ou uma chave.

**Reconectar**, na fonte ou em **Precisa de você**, abre o mesmo formulário. No seu próprio computador, `assistant connect` faz o mesmo em um terminal.

## Trabalho ou pessoal

Cada fonte é classificada como de trabalho, para uma empresa que você informa, ou pessoal. Mude a classificação em **Detalhes**: o menu lista suas empresas, **Pessoal** e **Trabalho, outra empresa…**. **Estimado** significa que sua Machine deduziu a classificação pelo endereço. As tarefas de trabalho ficam para seus dias de trabalho.

Os e-mails e calendários do Google e da Microsoft usam o endereço para identificar a categoria quando isso está claro: um provedor de e-mail como Gmail ou Outlook.com indica Pessoal; o domínio da sua equipe indica Trabalho. Caso contrário, a pergunta aparece uma vez, logo depois do login. **Mudar** permite escolher a categoria. Se os e-mails da fonte indicarem outra categoria mais tarde, a tarefa **Aproveite mais a The Machine** perguntará uma vez se você quer mudar a classificação.

## Recursos

Uma fonte pode trazer conteúdo, que vira tarefas, realizar ações para suas tarefas, como ler um documento ou enviar, responder ou alterar algo depois que você aprovar, ou fazer as duas coisas. Em **Detalhes**, há um botão para cada opção, descrito com os termos da própria fonte:

- E-mail: **Ler e-mails** e **Enviar e-mails que você aprovar**.
- Google Calendar: **Ler eventos** e **Adicionar e alterar eventos com sua aprovação**.
- Chats: **Enviar mensagens que você aprovar**. Intercom: **Enviar respostas que você aprovar**.
- Docs e Notion: **Ler comentários e compartilhamentos** (Notion: **Ler páginas e comentários**) e **Abrir documentos e fazer edições com sua aprovação** (Notion: **Abrir páginas e fazer edições com sua aprovação**).
- Linear: **Ler problemas** e **Adicionar e atualizar problemas com sua aprovação**.
- Todoist, TickTick, Microsoft To Do e Google Tasks: **Adicionar e concluir tarefas**.
- Obsidian: **Editar notas com sua aprovação**.

Uma opção fica sempre ativada. Para interromper as duas, desconecte a fonte. Chat, apps de tarefas e Obsidian só têm a segunda opção: o conteúdo que trazem é sempre recebido.

Com a primeira opção desativada, a fonte não é sincronizada. Com a segunda desativada, sua Machine nunca lê, prepara rascunhos nem altera nada nela. No Obsidian, **Editar notas com sua aprovação** fica desativado até você ativá-lo.

## Remover uma fonte

Abra a fonte, toque em **Detalhes** e depois em **Desconectar**. Ela para de ler os dados, mas o que já trouxe continua disponível. Em uma Machine hospedada, uma fonte cujo login é gerenciado pela sua página de configuração (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) mostra **Desconectar ↗**, que abre essa página.

**Desconectado recentemente** lista as contas do Google, Microsoft, Zoom, Slack, Stripe e Salesforce que você removeu nos últimos 30 dias, com a data da remoção. Até o serviço confirmar, o status aparece como Pendente e a tentativa continua. Uma conta do Google aparece uma só vez, mesmo quando o Google Meet ou o Docs tinha um login próprio. Cada conta aparece no tipo correspondente: uma conta do Google ou da Microsoft em **E-mail**, e uma conta do Slack em **Chat**.

## Logins salvos

Para sites como LinkedIn ou X, marque **Salvar para a próxima vez** ao entrar. Depois, eles aparecem em **Logins**. Se um site encerrar a sessão da sua Machine, ela entrará novamente com um toque. As senhas ficam criptografadas na sua Machine. Toque em **Esquecer** para remover um login.

Um site pode ter várias contas, como **Trabalho** e **Pessoal**. **Salvar como** começa pela categoria da própria tarefa, e **Outro nome…** permite escolher um nome. A tarefa usa o login da conta correspondente. Se não for possível identificar a conta, uma caixa de diálogo perguntará qual usar e lembrará sua escolha para aquela tarefa.

**Logins** lista cada site uma vez, com as contas abaixo: o nome de usuário e um menu com a categoria da conta. Você pode mudar a categoria pelo menu a qualquer momento. Os logins salvos antes de ser possível ter várias contas mostram **Trabalho ou pessoal?** até você escolher uma categoria. Se você mudar a categoria de um login usado por uma tarefa, essa tarefa pedirá que você escolha um login novamente.

**Importar** traz logins de um gerenciador de senhas. Escolha um:

- **LastPass**, **Bitwarden** ou **Gerenciador de senhas do Google**: a página de exportação abre no navegador da sua Machine, exibida na própria caixa de diálogo, como na opção Fazer de uma tarefa. Entre na página e sua Machine continua a exportação. Uma linha informa o que falta você fazer, como digitar sua senha mestra. O LastPass envia um link por e-mail para confirmar a exportação. Sua Machine inicia o processo uma vez e abre o link quando o e-mail chega a uma caixa de entrada conectada, em até 10 minutos. Caso contrário, pede que você confirme e faça a exportação novamente. No celular, a visualização amplia a área onde você digita. Se a página estiver diferente do esperado, aparecem instruções para concluir o processo manualmente. Sua Machine seleciona o arquivo, lê-o uma vez e o exclui.
- **1Password**: exporte um CSV pelo app do 1Password em um computador e selecione o arquivo. Se `op` do 1Password estiver conectado à sua Machine, ela lê os dados diretamente de lá (o mesmo vale para `lpass` do LastPass).
- **De um arquivo de exportação**: um CSV do 1Password, LastPass, Bitwarden ou Chrome. Exclua o arquivo quando terminar.

Depois, marque os logins que quer manter. Sua Machine nunca entra no gerenciador de senhas por você, digita ou lê sua senha mestra, nem mostra a página para a assistente. Você mesma digita a senha na página.

Um login salvo só é usado no endereço da web correspondente: o mesmo site, `https` e porta. Ele não será usado em um endereço parecido nem em outro subdomínio.

## Verificações

**Verificações** mostra como sua Machine lê o conteúdo recebido: as verificações recentes e o que cada uma encontrou. Consulte [Nenhuma tarefa nova](reviews-paused.md).

Cada conexão tem um artigo próprio nesta seção, com informações sobre o que ela lê e o que pode enviar.
