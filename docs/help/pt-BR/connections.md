---
title: Conexões
area: connections
summary: Veja suas fontes em um só lugar: confira como estão, adicione uma nova ou desconecte uma.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b7398ec52b046278
---
## Como estão

A guia **Conexões** lista suas fontes por tipo, com **Logins** e **Verificações** abaixo de uma linha. No celular, toque em um tipo para abri-lo e em **Conexões** para voltar. Se um tipo tiver uma fonte que precisa de você, ele será aberto primeiro. Cada fonte aparece em uma linha: o status (Conectada, Aguardando a primeira sincronização, Reconectando automaticamente ou Precisa da sua ajuda) e o que chegou recentemente. Toque nela para ver o cartão e **Detalhes**.

Uma sincronização com falha, compensada por uma sincronização posterior, aparece em cinza. Só uma falha que ainda seja a mais recente aparece como problema, com a informação de quando haverá outra tentativa.

As contagens mostram tudo o que a fonte trouxe, incluindo o [histórico](history.md), o que chegou nas últimas 24 horas e o que ainda não foi verificado. Um calendário conta os eventos.

Cada fonte recebe o nome da conta, conforme o serviço a identifica: seu endereço, um perfil do X, um espaço de trabalho do Slack ou a pessoa dona da conta no Signal ou no Telegram. Abaixo do nome, aparece primeiro **Trabalho** ou **Pessoal**, além do endereço ou nome de usuário quando o nome não deixa isso claro. Se duas fontes do mesmo tipo tiverem o mesmo nome, também aparece uma informação que as diferencia, como Slack ou X, ou o endereço do espaço de trabalho.

Cada fonte também informa em uma linha o que traz e, se puder realizar ações, que só age depois que você toca em **Enviar** ou aprova a ação.

## Adicionar uma fonte

Abra um tipo (**E-mail**, **Calendário**, **Chat**, **Reuniões**, **Documentos e arquivos**, **Clientes**, **Projetos e tarefas**, **Código**, **Outras**) e escolha uma fonte em **Adicionar outro**, ou abaixo da lista se ainda não houver nenhuma conectada. As opções genéricas aparecem no final: **Outro e-mail** em E-mail, **Link de calendário (ICS)** e **Outro calendário** em Calendário. O Exchange Server lê reuniões, então fica em Calendário.

Cada tipo oferece apenas as fontes correspondentes. Em uma Machine hospedada, **E-mail** também tem **Conectar Google**, **Conectar Microsoft** e **Conectar outro e-mail**, e todos os tipos terminam com **Falta alguma fonte? Peça para adicioná-la.** Enquanto o formulário de uma fonte estiver aberto, só aparecem o formulário e **Voltar**.

**Sugerido para você** aparece no topo de **Conexões** quando sua Machine identifica um motivo para sugerir uma fonte, explicado em uma linha: e-mails da Stripe, reuniões do Zoom no seu calendário, mensagens com links para Google Docs ou uma configuração que não foi concluída. A fonte também continua no próprio grupo, marcada como **Sugerido**. Sua Machine faz essa contagem nela mesma. Nada sai dela. Uma fonte conectada nunca é sugerida.

O Microsoft Teams aparece duas vezes: em **Chat**, para as conversas, e em **Reuniões**, como **Reuniões do Teams**, para as notas das reuniões. Ambos usam o mesmo login da Microsoft, então conectar um também conecta o outro.

A lista mostra quando uma fonte já está conectada, junto com a conta. Selecione-a para adicionar outra ao lado: o formulário informa isso e inclui um link para a fonte que você já tem.

Preencha as informações necessárias, como uma chave ou um endereço, escolha **Trabalho** e a empresa correspondente ou **Pessoal** (para e-mails e calendários, essa escolha só é solicitada quando o endereço não deixa isso claro) e toque em **Conectar**. Sites como LinkedIn ou X abrem a página de login no navegador da sua Machine e continuam automaticamente depois que você entra. GitHub, WhatsApp e Codex mostram um código para inserir, enquanto as conversas do Telegram e do Signal mostram um QR code para escanear.

**Cancelar** interrompe a adição. Saiu antes de terminar? Abra **Conexões** novamente, em qualquer dispositivo, e o processo continuará da mesma etapa. Depois de conectar, sua Machine começa a ler a fonte na hora e mostra o andamento da primeira sincronização.

Em uma Machine hospedada, as fontes com login próprio permitem entrar aqui mesmo: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Escolha **Trabalho** ou **Pessoal** e toque no botão de login correspondente, como **Fazer login com Google**. Você voltará ao formulário, que mostrará como foi o processo. GitHub, WhatsApp, Codex, as conversas do Telegram e seu celular Android também mostram o código aqui.

Em seu próprio computador, você entra nessas mesmas fontes depois de parear sua Machine com sua conta: toque em **Parear esta Machine** na primeira vez. Algumas também oferecem outra opção, como seu próprio app ou uma chave.

**Reconectar**, em uma fonte ou em **Precisa de você**, abre o mesmo formulário. Em seu próprio computador, `assistant connect` faz o mesmo em um terminal.

## Trabalho ou pessoal

Cada fonte é classificada como de trabalho (de uma empresa que você informa) ou pessoal. Altere essa opção em **Detalhes**: o menu lista cada uma das suas empresas, **Pessoal** e **Trabalho, outra empresa…**. **Inferido** indica que sua Machine identificou a categoria pelo endereço. As tarefas de trabalho aguardam seus dias de trabalho.

O Google e a Microsoft identificam e-mails e calendários pelo endereço quando isso fica claro: um provedor de e-mail como Gmail ou Outlook.com é classificado como pessoal, e o domínio da sua equipe, como de trabalho. Caso contrário, a Machine pergunta uma vez, logo depois que você entra. **Mudar** permite escolher por conta própria. Se os e-mails dessa fonte indicarem mais tarde a outra categoria, a tarefa **Aproveite mais a The Machine** perguntará uma vez se você quer alterá-la.

## Recursos

Uma fonte pode trazer informações (que se transformam em tarefas), realizar ações para suas tarefas (ler um documento, enviar, responder ou alterar algo depois da sua aprovação) ou fazer as duas coisas. Em **Detalhes**, há uma opção para cada recurso, descrita com os termos próprios da fonte:

- E-mail: **Ler e-mails** e **Enviar e-mails que você aprovar**.
- Google Calendar: **Ler eventos** e **Adicionar e alterar eventos com sua aprovação**.
- Chats: **Enviar mensagens que você aprovar**. Intercom: **Enviar respostas que você aprovar**.
- Documentos e Notion: **Ler comentários e compartilhamentos** (Notion: **Ler páginas e comentários**) e **Abrir documentos e fazer edições com sua aprovação** (Notion: **Abrir páginas e fazer edições com sua aprovação**).
- Linear: **Ler problemas** e **Adicionar e atualizar problemas com sua aprovação**.
- Todoist, Microsoft To Do e Google Tasks: **Adicionar e concluir tarefas**.
- Obsidian: **Editar notas com sua aprovação**.

Uma das opções fica sempre ativada. Para interromper as duas, desconecte a fonte. Um chat, um app de tarefas e o Obsidian só têm a segunda opção: tudo o que trazem sempre chega até você.

Com a primeira opção desativada, a fonte não sincroniza. Com a segunda desativada, sua Machine nunca lê, cria rascunhos nem altera nada nela. No Obsidian, **Editar notas com sua aprovação** fica desativada até você ativá-la.

## Remover uma fonte

Abra a fonte, toque em **Detalhes** e depois em **Desconectar**. Ela deixará de ser lida. O que já tiver sido trazido continuará disponível. Em uma Machine hospedada, uma fonte cujo login fica salvo na sua página de configuração (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) mostra **Desconectar ↗**, que abre essa página.

**Desconectado recentemente** lista as contas do Google, Microsoft, Zoom, Slack, Stripe e Salesforce que você removeu nos últimos 30 dias, com a data da remoção. Até o serviço confirmar, o status aparece como Pendente e a Machine continua tentando. Uma conta do Google aparece uma única vez, mesmo quando o Google Meet ou o Docs tinham um login próprio. Cada conta aparece em seu tipo correspondente: uma conta do Google ou da Microsoft em **E-mail**, e uma do Slack em **Chat**.

## Logins salvos

Em sites como LinkedIn ou X, marque **Salvar para a próxima vez** ao entrar. Depois, **Logins** mostra essas contas e, quando um site desconectar sua Machine, ela entrará novamente com um toque. As senhas ficam criptografadas na sua Machine. **Esquecer** remove um login salvo.

Um site pode ter várias contas, como **Trabalho** e **Pessoal**. **Salvar como** começa pela categoria da própria tarefa, e **Outro nome…** permite escolher um nome. Uma tarefa entra com a conta correspondente. Quando não fica claro qual usar, a janela pergunta uma vez e guarda a escolha para essa tarefa.

**Logins** lista cada site uma vez, com as contas abaixo: o nome de usuário e um menu com a categoria da conta. Você pode mudar a categoria pelo menu quando quiser. Os logins salvos antes da criação das categorias mostram **Trabalho ou pessoal?** até você escolher uma. Depois que você muda a categoria, uma tarefa que usou esse login faz a escolha novamente.

**Importar** traz logins de um gerenciador de senhas. Escolha uma opção:

- **LastPass**, **Bitwarden** ou **Gerenciador de senhas do Google**: a página de exportação do serviço abre no navegador da sua Machine, dentro da janela, como acontece com a opção Fazer de uma tarefa. Entre no serviço, e sua Machine continuará até a exportação. Uma linha informa o que falta fazer, como digitar sua senha mestra. O LastPass envia um link para confirmar a exportação: sua Machine inicia o processo uma vez e abre o link automaticamente quando o e-mail chega a uma caixa de entrada conectada em até 10 minutos. Caso contrário, pede que você confirme e exporte novamente. No celular, a página aumenta o zoom até o campo de digitação. Se a página estiver diferente do esperado, serão exibidas instruções para concluir o processo manualmente. Sua Machine encontra o arquivo, lê uma vez e o exclui.
- **1Password**: exporte um arquivo CSV pelo app do 1Password em um computador e selecione o arquivo. Se `op` do 1Password estiver conectado na sua Machine, ela lê os dados diretamente de lá (o mesmo vale para `lpass` do LastPass).
- **De um arquivo de exportação**: um arquivo CSV do 1Password, LastPass, Bitwarden ou Chrome. Exclua-o quando terminar.

Depois, marque os logins que quer manter. Sua Machine nunca entra no gerenciador de senhas por você, nem digita ou lê sua senha mestra, e nunca mostra a página para a assistente. Você mesma digita a senha na página.

Um login salvo só é usado no próprio endereço da Web: no mesmo site, `https` e porta. Ele não será usado em um endereço parecido nem em outro subdomínio.

## Verificações

**Verificações** mostra como sua Machine lê o que chega: as verificações recentes e o que cada uma encontrou. Consulte [Nenhuma tarefa nova](reviews-paused.md).

Cada conexão tem seu próprio artigo nesta seção, com informações sobre o que ela lê e o que pode enviar.
