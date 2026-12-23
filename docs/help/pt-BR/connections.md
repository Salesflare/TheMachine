---
title: Conexões
area: connections
summary: Suas fontes em um só lugar: veja como cada uma está, adicione uma nova ou desconecte uma delas.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: cff69004be616078
---
## Como estão

A aba **Conexões** mostra suas fontes por categoria, com **Logins** e **Verificações** abaixo de uma linha. No celular, toque em uma categoria para abri-la e em **Conexões** para voltar. A categoria que tiver uma fonte que precisa de você aparece primeiro. Cada fonte é uma linha que mostra como está (Conectada, Aguardando a primeira sincronização, Reconectando automaticamente ou Precisa da sua ajuda) e o que recebeu recentemente. Toque nela para ver o cartão e **Detalhes**.

Uma sincronização com falha que foi compensada por outra posterior aparece em cinza. Só uma falha que ainda seja a mais recente aparece como problema, junto com a data da próxima tentativa.

Um conector criado pela sua Machine espera pelo menos um minuto entre leituras comuns. Ele pode ler mais rápido quando tem mais conteúdo para trazer e volta ao ritmo normal se várias leituras não encontrarem nada novo. Se o código parar de funcionar, por exemplo, depois de uma atualização, só esse conector para. O cartão mostra **O código precisa ser atualizado**. Peça à The Machine pelo chat para corrigir, e ele voltará a ler sozinho.

As contagens mostram tudo o que ele trouxe, inclusive o [histórico](history.md), o que chegou nas últimas 24 horas e o que ainda não foi verificado. Um calendário conta os eventos.

Cada fonte recebe o nome da conta, como o serviço a identifica: seu endereço, um perfil no X, um espaço de trabalho do Slack ou de quem é o Signal ou o Telegram. Abaixo do nome, aparece **Trabalho** ou **Pessoal**, além do endereço ou nome de usuário quando o próprio nome não os informa. Se duas fontes da mesma categoria tiverem o mesmo nome, também aparece uma informação para diferenciá-las, como Slack ou X, ou o endereço do espaço de trabalho.

Cada fonte também descreve em uma linha o que recebe e, se puder realizar ações, informa que só age depois que você toca em **Enviar** ou aprova a ação.

## Adicionar uma fonte

Abra uma categoria (**E-mail**, **Calendário**, **Chat**, **Reuniões**, **Documentos e arquivos**, **Clientes**, **Projetos e tarefas**, **Código**, **Outras**) e escolha uma fonte em **Adicionar outro**, ou abaixo da lista se ainda não houver nenhuma conectada. As opções genéricas aparecem por último: **Outro e-mail** em E-mail, **Link de calendário (ICS)** e **Outro calendário** em Calendário. O Exchange Server lê reuniões, por isso fica em Calendário.

Cada categoria mostra apenas as fontes correspondentes. Em uma Machine hospedada, **E-mail** também tem **Conectar Google**, **Conectar Microsoft** e **Conectar outro e-mail**, e todas as categorias terminam com **Falta alguma fonte? Peça para adicioná-la.** Enquanto o formulário de uma fonte estiver aberto, só aparecem o formulário e **Voltar**.

**Sugerido para você** aparece no topo de **Conexões** quando sua Machine identifica um motivo para sugerir uma fonte. O motivo aparece em uma linha: e-mails do Stripe, reuniões do Zoom no seu calendário, mensagens com links para Google Docs ou uma configuração que não foi concluída. A fonte também continua no grupo correspondente, marcada como **Sugerido**. Essas informações são contabilizadas na sua Machine, nada sai dela. Uma fonte conectada nunca é sugerida.

O Microsoft Teams aparece duas vezes: em **Chat**, para as conversas, e em **Reuniões**, como **Reuniões do Teams**, para as notas das reuniões. As duas opções usam o mesmo login da Microsoft, então conectar uma também conecta a outra.

A lista indica quando uma fonte já está conectada e mostra a conta. Selecione-a para adicionar outra ao lado da existente. O formulário informa isso e inclui um link para a que você já tem.

Preencha as informações necessárias, como uma chave ou um endereço, escolha **Trabalho** com o nome da empresa ou **Pessoal** (para e-mails e calendários, essa opção só aparece quando o endereço não indica qual escolher) e toque em **Conectar**. Em sites como LinkedIn ou X, o login abre no navegador da sua Machine e o processo continua sozinho depois que você entra. GitHub, WhatsApp e Codex mostram um código para inserir. Para conversas do Telegram e do Signal, aparece um código QR para escanear.

Se o login do LinkedIn travar, escolha **Use o navegador da sua Machine** para continuar de onde parou.

**Cancelar** interrompe a adição. Saiu antes de terminar? Abra **Conexões** novamente, em qualquer dispositivo, e o processo continua na mesma etapa. Depois de conectar, sua Machine começa a ler a fonte na hora e mostra como está indo a primeira sincronização.

Em uma Machine hospedada, as fontes que têm login próprio permitem entrar aqui mesmo: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Escolha **Trabalho** ou **Pessoal** e toque no botão de login, como **Entrar com Google**. Você voltará ao formulário, que mostrará o resultado. GitHub, WhatsApp, Codex, conversas do Telegram e seu celular Android também exibem o código aqui.

Se o LinkedIn ou o X ainda estiver aguardando seu login, a outra conexão continua mostrando o próprio código ou resultado. Toque em **Voltar** nesse formulário para continuar o login pendente. Se tentar adicionar outra fonte que também configura tudo na sua Machine, será preciso concluir ou interromper a configuração pendente.

No seu próprio computador, essas fontes permitem entrar depois que sua Machine for pareada com sua conta: toque em **Parear esta Machine** na primeira vez. Algumas também oferecem outra opção, como seu próprio app ou uma chave.

**Reconectar** em uma fonte abre o mesmo formulário. **Reconectar** e **Concluir** em **Precisa de você** também fazem isso. No seu próprio computador, `assistant connect` faz o mesmo em um terminal.

## Trabalho ou pessoal

Cada fonte é classificada como de trabalho, para uma empresa que você informa, ou pessoal. Altere a classificação em **Detalhes**: o menu mostra cada uma das suas empresas, **Pessoal** e **Trabalho, outra empresa…**. **Estimado** significa que sua Machine identificou a classificação pelo endereço. As tarefas de trabalho ficam aguardando seus dias de trabalho.

O Google e a Microsoft identificam se os e-mails e calendários são de trabalho ou pessoais pelo endereço, quando isso fica claro: um provedor de e-mail, como Gmail ou Outlook.com, é pessoal; o domínio da sua equipe é de trabalho. Um endereço que tenha o nome de uma empresa que você já conectou para o trabalho, como acme.io junto de acme.com, fica associado a essa empresa.

Caso contrário, a pergunta aparece uma vez, logo depois que você entra. **Mudar** permite escolher a classificação. Se os e-mails indicarem depois que a classificação é outra, a tarefa **Aproveite mais a The Machine** perguntará uma vez se você quer alterá-la.

## Permissões

Uma fonte pode receber informações (que se transformam em tarefas), realizar ações para suas tarefas (ler um documento, enviar ou responder algo, ou fazer alterações depois da sua aprovação) ou fazer as duas coisas. Em **Detalhes**, há uma opção para cada permissão, descrita com os termos da própria fonte:

- E-mail: **Ler e-mails** e **Enviar e-mails que você aprovar**.
- Google Calendar: **Ler eventos** e **Adicionar e alterar eventos com sua aprovação**.
- Chats: **Enviar mensagens que você aprovar**. Intercom: **Enviar respostas que você aprovar**.
- Documentos e Notion: **Ler comentários e compartilhamentos** (Notion: **Ler páginas e comentários**) e **Abrir documentos e fazer edições com sua aprovação** (Notion: **Abrir páginas e fazer edições com sua aprovação**).
- Linear: **Ler problemas** e **Adicionar e atualizar problemas com sua aprovação**.
- Todoist, TickTick, Microsoft To Do e Google Tasks: **Adicionar e concluir tarefas**.
- Obsidian: **Editar notas com sua aprovação**.

Uma opção fica sempre ativada. Para interromper as duas coisas, desconecte a fonte. Chats, apps de tarefas e Obsidian têm apenas a segunda opção. Tudo o que recebem continua chegando.

Com a primeira opção desativada, a fonte não sincroniza. Com a segunda desativada, sua Machine não lê, cria rascunhos nem altera nada nela. No Obsidian, **Editar notas com sua aprovação** fica desativada até você ativá-la.

## Remover uma fonte

Abra a fonte, toque em **Detalhes** e depois em **Desconectar**. Ela para de ler. O que já recebeu continua disponível. Em uma Machine hospedada, a desconexão leva um ou dois minutos para Google Meet, Google Tasks, Slack, Zoom, Stripe e Salesforce. Uma conta do Google ou da Microsoft pode ser compartilhada por várias conexões. Nesse caso, aparece **Desconectar ↗**, que abre a página de configuração.

**Desconectado recentemente** mostra as contas do Google, da Microsoft, do Zoom, do Slack, do Stripe e do Salesforce removidas nos últimos 30 dias, junto com a data da remoção. Enquanto aguarda a confirmação do serviço, a conta aparece como Pendente e a Machine continua tentando. Uma conta do Google aparece uma só vez, mesmo quando Google Meet ou Docs tinham um login próprio. Cada conta aparece na categoria correspondente: contas do Google ou da Microsoft em **E-mail**, e do Slack em **Chat**.

## Logins salvos

Ao entrar em sites como LinkedIn ou X, marque **Salvar para a próxima vez**. Eles aparecerão em **Logins**. Quando um site encerrar a sessão da sua Machine, ela entrará de novo com um toque. As senhas ficam criptografadas na sua Machine. Toque em **Esquecer** para remover um login.

Um site pode ter várias contas, como **Trabalho** e **Pessoal**. **Salvar como** começa pela opção da própria tarefa, e **Outro nome…** permite escolher um nome. A tarefa usa o login correspondente. Se não der para identificar qual usar, uma caixa de diálogo perguntará uma vez e guardará sua escolha para aquela tarefa.

**Logins** mostra cada site uma vez, com as contas listadas abaixo: o nome de usuário e um menu com a classificação. Você pode alterá-la a qualquer momento. Os logins salvos antes da criação das contas mostram **Trabalho ou pessoal?** até você escolher uma opção. Se você alterar a classificação, a tarefa que usava o login fará a escolha novamente.

**Importar** adiciona logins de um gerenciador de senhas. Escolha uma opção:

- **LastPass**, **Bitwarden** ou **Gerenciador de senhas do Google**: a página de exportação abre no navegador da sua Machine, dentro da caixa de diálogo, como acontece com a opção Fazer de uma tarefa. Entre na página e sua Machine continuará o processo de exportação. Uma linha informa o que falta fazer, como digitar a senha mestra. O LastPass envia um link por e-mail para confirmar a exportação. Sua Machine inicia o processo uma vez e abre o link automaticamente quando o e-mail chega a uma caixa de entrada conectada, em até 10 minutos. Caso contrário, pede para você confirmar e exportar novamente. No celular, a visualização aumenta para mostrar onde digitar. Se a página for diferente do esperado, serão exibidas instruções para concluir o processo manualmente. Sua Machine seleciona o arquivo, lê o conteúdo uma vez e o apaga.
- **1Password**: exporte um CSV pelo app do 1Password em um computador e selecione o arquivo. Se `op` do 1Password estiver conectado na sua Machine, ela fará a leitura dali (e também de `lpass` do LastPass).
- **De um arquivo de exportação**: um arquivo CSV do 1Password, LastPass, Bitwarden ou Chrome. Apague-o quando terminar.

Depois, marque os logins que quer manter. Sua Machine nunca entra no gerenciador de senhas por você, não digita nem lê sua senha mestra e não mostra a página à assistente. Você mesma digita a senha na página.

Um login salvo só é usado no endereço correspondente: o mesmo site, `https` e porta. Ele não é usado em um endereço parecido nem em outro subdomínio.

## Verificações

**Verificações** mostra como sua Machine lê o que chega: as verificações recentes e o que cada uma encontrou. Consulte [Nenhuma tarefa nova](reviews-paused.md).

Cada conexão tem um artigo próprio nesta seção, com informações sobre o que lê e o que pode enviar.
