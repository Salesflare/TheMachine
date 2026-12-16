---
title: Conexões
area: connections
summary: Veja todas as suas fontes em um só lugar: confira como cada uma está, adicione uma nova ou desconecte uma.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 1a8df9f5e0d59ba9
---
## Como estão

A guia **Conexões** lista suas fontes por tipo, com **Logins** e **Verificações** abaixo de uma linha. No celular, toque em um tipo para abri-lo e em **Conexões** para voltar. O tipo que tiver uma fonte precisando de você aparece primeiro. Cada fonte é uma linha que mostra como ela está (Conectada, Aguardando a primeira sincronização, Reconectando automaticamente ou Precisa da sua ajuda) e o que recebeu recentemente. Toque nela para abrir o cartão e **Detalhes**.

Uma sincronização que falhou, mas foi compensada por uma posterior, aparece em cinza. Só uma falha que ainda seja a mais recente aparece como problema, junto de quando haverá uma nova tentativa.

Um conector criado pela sua Machine aguarda pelo menos um minuto entre leituras comuns. Ele pode ler mais rápido quando tem mais conteúdo para trazer e volta ao ritmo normal se várias leituras não encontrarem nada novo.

As contagens mostram tudo o que ele trouxe, inclusive o [histórico](history.md), o que chegou nas últimas 24 horas e o que ainda não foi verificado. Um calendário conta os eventos.

Cada fonte recebe o nome da conta, como o serviço a identifica: seu endereço, um perfil do X, um workspace do Slack ou de quem são o Signal ou Telegram. Abaixo do nome aparece primeiro **Trabalho** ou **Pessoal**, além do endereço ou nome de usuário quando o nome já não os informa. Se duas fontes do mesmo tipo tiverem o mesmo nome, também aparece o que as diferencia, como Slack ou X, ou o endereço do workspace.

Cada fonte também informa em uma linha o que traz e, se puder realizar ações, que só fará isso depois que você tocar em **Enviar** ou aprovar.

## Adicionar uma fonte

Abra um tipo (**E-mail**, **Calendário**, **Chat**, **Reuniões**, **Documentos e arquivos**, **Clientes**, **Projetos e tarefas**, **Código**, **Outras**) e escolha uma fonte em **Adicionar outro**, ou abaixo da lista se nenhuma estiver conectada. As opções genéricas aparecem por último: **Outro e-mail** em E-mail, **Link de calendário (ICS)** e **Outro calendário** em Calendário. O Exchange Server lê reuniões, então fica em Calendário.

Cada tipo oferece apenas as fontes correspondentes. Em uma Machine hospedada, **E-mail** também tem **Conectar Google**, **Conectar Microsoft** e **Conectar outro e-mail**, e todos os tipos terminam com **Está faltando uma fonte? Peça para adicioná-la.** Enquanto o formulário de uma fonte estiver aberto, só ele e **Voltar** aparecem.

**Sugerido para você** aparece no topo de **Conexões** quando sua Machine identifica um motivo para sugerir uma fonte. O motivo é mostrado em uma linha: e-mails do Stripe, reuniões do Zoom no calendário, mensagens com links para Google Docs ou uma configuração que não foi concluída. A fonte também continua no próprio grupo, marcada como **Sugerido**. Sua Machine faz essa contagem nela. Nada sai dela. Uma fonte conectada nunca é sugerida.

O Microsoft Teams aparece duas vezes: em **Chat**, para as conversas, e em **Reuniões**, como **Reuniões do Teams**, para as notas das reuniões. Os dois usam o mesmo login da Microsoft, então conectar um também conecta o outro.

Uma fonte que você já conectou aparece na lista junto da conta. Selecione-a para adicionar outra ao lado: o formulário informa isso e inclui um link para a fonte que você já tem.

Preencha as informações necessárias, como uma chave ou um endereço, escolha **Trabalho** com o nome da empresa ou **Pessoal** (e-mails e calendários só perguntam quando o endereço não deixa isso claro) e toque em **Conectar**. Um site como LinkedIn ou X abre a tela de login no navegador da sua Machine e continua automaticamente depois que você entrar. GitHub, WhatsApp e Codex mostram um código para digitar; os chats do Telegram e do Signal mostram um código QR para escanear.

**Cancelar** interrompe a adição. Saiu antes de terminar? Abra **Conexões** novamente, em qualquer dispositivo, para continuar de onde parou. Depois de conectar, sua Machine começa a ler a fonte na hora e mostra como está indo a primeira sincronização.

Em uma Machine hospedada, as fontes que têm login próprio permitem entrar aqui mesmo: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Escolha **Trabalho** ou **Pessoal** e toque no botão de login, como **Entrar com Google**. Você volta a este formulário, que mostra o resultado. GitHub, WhatsApp, Codex, os chats do Telegram e seu celular Android também mostram o código aqui.

No seu próprio computador, você só precisa entrar nessas mesmas fontes depois que sua Machine estiver pareada à sua conta: na primeira vez, toque em **Parear esta Machine**. Algumas também oferecem outra opção, como seu próprio app ou uma chave.

**Reconectar**, em uma fonte ou em **Precisa de você**, abre o mesmo formulário. No seu próprio computador, `assistant connect` faz o mesmo em um terminal.

## Trabalho ou pessoal

Cada fonte é classificada como de trabalho, para uma empresa que você identifica, ou pessoal. Altere essa opção em **Detalhes**: o menu lista cada uma das suas empresas, **Pessoal** e **Trabalho, outra empresa…**. **Inferido** significa que sua Machine identificou a opção pelo endereço. As tarefas de trabalho aguardam seus dias de trabalho.

Os e-mails e calendários do Google e da Microsoft usam o endereço para identificar a categoria quando ela está clara: um provedor de e-mail, como Gmail ou Outlook.com, é Pessoal; o domínio da sua equipe é Trabalho. Caso contrário, a Machine pergunta uma vez, logo após você entrar. **Mudar** permite escolher a opção. Se os e-mails da conta indicarem outra categoria mais tarde, a tarefa **Aproveite mais a The Machine** perguntará uma vez se você quer alterá-la.

## Permissões

Uma fonte pode trazer informações (que se tornam tarefas), realizar ações para suas tarefas (ler um documento ou enviar, responder ou alterar algo depois da sua aprovação) ou fazer as duas coisas. **Detalhes** tem uma opção para cada ação, descrita com as palavras usadas pela própria fonte:

- E-mail: **Ler e-mails** e **Enviar e-mails que você aprovar**.
- Google Calendar: **Ler eventos** e **Adicionar e alterar eventos com sua aprovação**.
- Chats: **Enviar mensagens que você aprovar**. Intercom: **Enviar respostas que você aprovar**.
- Docs e Notion: **Ler comentários e compartilhamentos** (Notion: **Ler páginas e comentários**) e **Abrir documentos e fazer edições com sua aprovação** (Notion: **Abrir páginas e fazer edições com sua aprovação**).
- Linear: **Ler problemas** e **Adicionar e atualizar problemas com sua aprovação**.
- Todoist, Microsoft To Do e Google Tasks: **Adicionar e concluir tarefas**.
- Obsidian: **Editar notas com sua aprovação**.

Uma das opções fica sempre ativada. Para interromper as duas ações, desconecte a fonte. Um chat, um app de tarefas e o Obsidian só têm a segunda opção: tudo o que trazem é sempre recebido.

Com a primeira opção desativada, a fonte não sincroniza. Com a segunda desativada, sua Machine nunca lê, cria rascunhos nem altera nada nela. No Obsidian, **Editar notas com sua aprovação** fica desativada até você ativá-la.

## Remover uma fonte

Abra a fonte, toque em **Detalhes** e depois em **Desconectar**. Ela para de ler. O que já trouxe continua disponível. Em uma Machine hospedada, uma fonte cujo login é gerenciado pela sua página de configuração (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) mostra **Desconectar ↗**, que abre essa página.

**Desconectado recentemente** lista as contas do Google, Microsoft, Zoom, Slack, Stripe e Salesforce que você removeu nos últimos 30 dias, e quando isso aconteceu. Até o serviço confirmar, aparece como Pendente e a Machine continua tentando. Uma conta do Google aparece uma única vez, mesmo que o Google Meet ou o Docs tenham um login próprio. Cada conta aparece no tipo correspondente: uma conta do Google ou da Microsoft em **E-mail**, uma do Slack em **Chat**.

## Logins salvos

Em sites como LinkedIn ou X, marque **Salvar para a próxima vez** ao entrar. A guia **Logins** passa a listar esses sites. Quando um site desconectar sua Machine, ela poderá entrar novamente com um toque. As senhas ficam criptografadas na sua Machine. **Esquecer** remove um login salvo.

Um site pode ter várias contas, como **Trabalho** e **Pessoal**. **Salvar como** começa pela categoria da própria tarefa, e **Outro nome…** permite usar um nome personalizado. Uma tarefa entra com a conta correspondente. Quando não dá para saber qual é, a caixa de diálogo pergunta uma vez e guarda a escolha para aquela tarefa.

**Logins** lista cada site uma vez, com as contas abaixo: o nome de usuário e um menu com a categoria. Você pode alterá-la quando quiser. Logins salvos antes da criação das categorias mostram **Trabalho ou pessoal?** até você escolher uma. Se uma tarefa usou um login salvo, ela perguntará novamente depois que você alterar a categoria.

**Importar** adiciona logins de um gerenciador de senhas. Escolha um:

- **LastPass**, **Bitwarden** ou **Gerenciador de senhas do Google**: a página de exportação abre no navegador da sua Machine, exibida na própria caixa de diálogo, como acontece com o botão Fazer de uma tarefa. Entre nessa página e sua Machine continuará até a exportação. Uma linha informa o que falta fazer, como digitar a senha mestra. O LastPass envia um link por e-mail para confirmar a exportação: sua Machine inicia o processo uma vez e abre o link automaticamente quando o e-mail chega a uma caixa de entrada conectada em até 10 minutos. Caso contrário, ela pede que você confirme e exporte novamente. No celular, a visualização amplia a área em que você digita. Se a página estiver diferente do esperado, aparecem as instruções para concluir o processo manualmente. Sua Machine pega o arquivo, lê e o exclui.
- **1Password**: exporte um CSV pelo app do 1Password em um computador e escolha esse arquivo. Se `op` do 1Password estiver conectado à sua Machine, ela lê os dados de lá (o mesmo vale para `lpass` do LastPass).
- **De um arquivo de exportação**: um CSV do 1Password, LastPass, Bitwarden ou Chrome. Exclua o arquivo quando terminar.

Depois, marque os logins que quer manter. Sua Machine nunca entra no gerenciador de senhas por você, nunca digita nem lê a senha mestra e nunca mostra a página à assistente: você mesma digita a senha na página.

Um login salvo só é usado no endereço web correspondente: no mesmo site, `https` e porta. Não é usado em um endereço parecido nem em outro subdomínio.

## Verificações

**Verificações** mostra como sua Machine lê o que chega: as verificações recentes e o que cada uma encontrou. Consulte [Nenhuma tarefa nova](reviews-paused.md).

Cada conexão tem um artigo nesta seção com informações sobre o que ela lê e o que pode enviar.
