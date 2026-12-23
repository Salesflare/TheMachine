---
title: Conexões
area: connections
summary: Veja suas fontes em um só lugar: confira como cada uma está, adicione uma nova ou desconecte uma delas.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 7c198b338b3d385a
---
## Como estão

A aba **Conexões** lista suas fontes por tipo, com **Logins** e **Verificações** abaixo de uma linha. No celular, toque em um tipo para abri-lo e em **Conexões** para voltar. Um tipo que tenha uma fonte que precisa de você é exibido primeiro. Cada fonte aparece em uma linha: como está (Conectada, Aguardando a primeira sincronização, Reconectando automaticamente ou Precisa da sua ajuda) e o que chegou recentemente. Toque nela para abrir o cartão e ver **Detalhes**.

Uma sincronização que falhou, mas foi compensada por uma posterior, aparece em cinza. Só uma falha que ainda seja a mais recente aparece como um problema, junto com o horário da próxima tentativa.

Um conector criado pela sua Machine espera pelo menos um minuto entre leituras comuns. Ele pode ler mais rápido quando há mais coisas para trazer e volta ao ritmo normal se várias leituras não encontrarem nada novo. Se o código parar de funcionar, por exemplo, depois de uma atualização, só aquele conector para. No cartão, aparece **O código precisa ser atualizado**. Peça à The Machine no chat para corrigir, e a leitura será retomada automaticamente.

As contagens mostram tudo o que o conector trouxe, inclusive o que está no [histórico](history.md), o que chegou nas últimas 24 horas e o que ainda não foi verificado. Um calendário conta os eventos.

Cada fonte recebe o nome da conta, como o serviço a identifica: seu endereço, um perfil do X, um espaço de trabalho do Slack ou a pessoa responsável pela conta do Signal ou do Telegram. Abaixo do nome aparece **Trabalho** ou **Pessoal**, além do endereço ou identificador quando o nome não deixa isso claro. Se duas fontes do mesmo tipo tiverem o mesmo nome, também aparece o que as diferencia, como Slack ou X, ou o endereço do espaço de trabalho.

Cada fonte também informa, em uma linha, o que traz e, se puder realizar ações, que só age depois que você toca em **Enviar** ou aprova a ação.

## Adicionar uma fonte

Abra um tipo (**E-mail**, **Calendário**, **Chat**, **Reuniões**, **Documentos e arquivos**, **Clientes**, **Projetos e tarefas**, **Código**, **Outras**) e escolha uma fonte em **Adicionar outro** ou abaixo da lista, se ainda não houver nenhuma conectada. As opções gerais aparecem por último: **Outro e-mail** em E-mail, **Link de calendário (ICS)** e **Outro calendário** em Calendário. O Exchange Server lê reuniões, por isso aparece em Calendário.

Cada tipo oferece apenas as fontes correspondentes. Em uma Machine hospedada, **E-mail** também tem **Conectar Google**, **Conectar Microsoft** e **Conectar outro e-mail**. No fim de cada tipo aparece **Faltou alguma fonte? Peça para adicionar.** Enquanto o formulário de uma fonte estiver aberto, só ele e **Voltar** serão exibidos.

**Sugerido para você** aparece no topo de **Conexões** quando sua Machine identifica um motivo para sugerir uma fonte. O motivo é descrito em uma linha: e-mails do Stripe, reuniões do Zoom no calendário, mensagens com links para o Google Docs ou uma configuração que não foi concluída. A fonte também continua no próprio grupo, marcada como **Sugerido**. Essa contagem é feita na sua Machine, sem que nada saia dela. Uma fonte conectada nunca é sugerida.

O Microsoft Teams aparece duas vezes: em **Chat**, para as conversas, e em **Reuniões**, como **Reuniões do Teams**, para as anotações das reuniões. Os dois usam o mesmo login da Microsoft, então conectar um também conecta o outro.

Se uma fonte já estiver conectada, isso aparece na lista, junto com a conta. Escolha-a para adicionar outra ao lado. O formulário informa isso e tem um link para a fonte já conectada.

Preencha o que for necessário, como uma chave ou um endereço, escolha **Trabalho** e a empresa correspondente ou **Pessoal** (para e-mails e calendários, essa pergunta só aparece quando o endereço não deixa isso claro) e toque em **Conectar**. Em sites como LinkedIn ou X, a página de login abre no navegador da sua Machine. Depois que você entrar, o processo continua automaticamente. GitHub, WhatsApp e Codex mostram um código para inserir. Para conversas do Telegram e do Signal, aparece um QR code para escanear.

Se o login do LinkedIn travar, escolha **Use o navegador da sua Machine** para continuar de onde parou.

Toque em **Cancelar** para interromper a conexão. Se você saiu antes de terminar, abra **Conexões** novamente em qualquer dispositivo. O processo continua na mesma etapa. Depois de conectar, sua Machine começa a ler a fonte na hora e mostra como está indo a primeira sincronização.

Em uma Machine hospedada, as fontes que têm login próprio permitem entrar diretamente aqui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Escolha **Trabalho** ou **Pessoal** e toque no botão de login, como **Entrar com Google**. Você voltará a este formulário, que mostrará o resultado. GitHub, WhatsApp, Codex, conversas do Telegram e seu celular Android também mostram o código aqui.

Se o LinkedIn ou o X ainda estiver aguardando seu login, a outra conexão continuará exibindo o próprio código ou resultado. Toque em **Voltar** nesse formulário para continuar o login pendente. Se tentar adicionar outra fonte que também configure tudo na sua Machine, será preciso concluir ou interromper a configuração pendente.

Em um computador próprio, as mesmas fontes permitem entrar depois que sua Machine estiver pareada com sua conta. Na primeira vez, toque em **Parear esta Machine**. Algumas também oferecem outra opção, como seu próprio app ou uma chave.

**Reconectar** em uma fonte ou em **Precisa de você** abre o mesmo formulário. Em um computador próprio, `assistant connect` faz o mesmo pelo terminal.

## Trabalho ou pessoal

Cada fonte é classificada como de trabalho (para uma empresa que você indicar) ou pessoal. Altere essa opção em **Detalhes**. O menu lista cada uma das suas empresas, **Pessoal** e **Trabalho, outra empresa…**. **Estimado** indica que sua Machine identificou a categoria pelo endereço. As tarefas de trabalho aguardam seus dias de trabalho.

Para e-mails e calendários do Google e da Microsoft, a categoria é definida pelo endereço quando isso fica claro: um provedor de e-mail, como Gmail ou Outlook.com, é classificado como pessoal; o domínio da sua equipe, como trabalho. Um endereço que contenha o nome de uma empresa que você já conectou para o trabalho, como acme.io junto de acme.com, fica associado a essa empresa.

Caso contrário, a pergunta aparece uma vez, logo depois que você entrar. **Mudar** permite definir a categoria manualmente. Se mais tarde os e-mails indicarem a outra categoria, a tarefa **Aproveite mais a The Machine** perguntará uma vez se você quer alterá-la.

## Recursos

Uma fonte pode trazer informações (que se transformam em tarefas), realizar ações para suas tarefas (ler um documento, enviar, responder ou alterar algo depois da sua aprovação) ou fazer as duas coisas. Em **Detalhes**, há uma opção para cada recurso, descrita com os termos da própria fonte:

- E-mail: **Ler e-mails** e **Enviar e-mails que você aprovar**.
- Google Calendar: **Ler eventos** e **Adicionar e alterar eventos com sua aprovação**.
- Chats: **Enviar mensagens que você aprovar**. Intercom: **Enviar respostas que você aprovar**.
- Documentos e Notion: **Ler comentários e compartilhamentos** (Notion: **Ler páginas e comentários**) e **Abrir documentos e fazer edições com sua aprovação** (Notion: **Abrir páginas e fazer edições com sua aprovação**).
- Linear: **Ler problemas** e **Adicionar e atualizar problemas com sua aprovação**.
- Todoist, TickTick, Microsoft To Do e Google Tasks: **Adicionar e concluir tarefas**.
- Obsidian: **Editar notas com sua aprovação**.

Uma das opções fica sempre ativada. Para desativar as duas, desconecte a fonte. Um chat, um app de tarefas e o Obsidian só têm a segunda opção: tudo o que trazem é sempre recebido.

Com a primeira opção desativada, a fonte não sincroniza. Com a segunda desativada, sua Machine nunca lê, cria rascunhos nem altera nada nessa fonte. No Obsidian, **Editar notas com sua aprovação** fica desativada até você ativá-la.

## Remover uma fonte

Abra a fonte, toque em **Detalhes** e depois em **Desconectar**. A fonte para de ser lida, mas o que já foi recebido continua disponível. Em uma Machine hospedada, uma fonte cujo login é gerenciado pela sua página de configuração (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) mostra **Desconectar ↗**, que abre essa página.

**Desconectado recentemente** lista as contas do Google, Microsoft, Zoom, Slack, Stripe e Salesforce que você removeu nos últimos 30 dias, com a data da remoção. Até o serviço confirmar, o status aparece como Pendente e a tentativa continua. Uma conta do Google aparece uma só vez, mesmo quando o Google Meet ou o Google Docs tinha um login próprio. Cada conta aparece no tipo correspondente: uma conta do Google ou da Microsoft em **E-mail**, e uma conta do Slack em **Chat**.

## Logins salvos

Em sites como LinkedIn ou X, marque **Salvar para a próxima vez** ao entrar. Depois, os logins aparecem em **Logins**. Se um site desconectar sua Machine, basta tocar uma vez para entrar novamente. As senhas ficam criptografadas na sua Machine. Toque em **Esquecer** para remover um login.

Um site pode ter várias contas, como **Trabalho** e **Pessoal**. **Salvar como** começa pela categoria da própria tarefa, e **Outro nome…** permite escolher um nome. Uma tarefa entra com a conta correspondente. Quando isso não fica claro, uma caixa de diálogo pergunta uma vez qual conta usar e guarda a escolha para aquela tarefa.

**Logins** lista cada site uma vez, com as contas abaixo: o nome de usuário e um menu com a categoria. Você pode alterá-la ali quando quiser. Os logins salvos antes da inclusão de contas mostram **Trabalho ou pessoal?** até você escolher uma opção. Uma tarefa que usou um login fará uma nova escolha depois que você alterar a categoria desse login.

**Importar** adiciona logins de um gerenciador de senhas. Escolha uma opção:

- **LastPass**, **Bitwarden** ou **Gerenciador de senhas do Google**: a página de exportação abre no navegador da sua Machine, dentro da própria caixa de diálogo, como acontece com o Fazer de uma tarefa. Entre na página e sua Machine continua até a exportação. Uma linha informa o que falta fazer, como digitar a senha mestra. O LastPass envia um link por e-mail para confirmar a exportação. Sua Machine inicia o processo uma vez e abre o link automaticamente quando o e-mail chega a uma caixa postal conectada dentro de 10 minutos. Caso contrário, pede que você confirme e exporte novamente. No celular, a tela amplia a área onde você digita. Se a página estiver diferente do esperado, serão exibidas instruções para concluir o processo manualmente. Sua Machine seleciona o arquivo, lê e o exclui.
- **1Password**: exporte um arquivo CSV pelo app do 1Password em um computador e selecione esse arquivo. Se `op` do 1Password estiver conectado à sua Machine, ela lerá os dados de lá (e também os de `lpass` do LastPass).
- **De um arquivo de exportação**: um arquivo CSV do 1Password, LastPass, Bitwarden ou Chrome. Exclua-o quando terminar.

Marque os logins que quer manter. Sua Machine nunca entra no gerenciador de senhas por você, nunca digita nem lê a senha mestra e nunca mostra a página à assistente. Você mesma digita a senha na página.

Um login salvo só é usado no endereço web correspondente: no mesmo site, `https` e porta. Ele não é usado em um endereço parecido nem em outro subdomínio.

## Verificações

**Verificações** mostra como sua Machine lê o que chega: as verificações recentes e o que cada uma encontrou. Consulte [Nenhuma tarefa nova](reviews-paused.md).

Cada conexão tem um artigo próprio nesta seção, com informações sobre o que lê e o que pode enviar.
