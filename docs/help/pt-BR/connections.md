---
title: Conexões
area: connections
summary: Veja suas fontes em um só lugar: confira como cada uma está, adicione uma nova ou desconecte uma fonte.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b647e26b49b1ff89
---
## Como estão

A aba **Conexões** lista suas fontes por categoria, com **Logins** e **Verificações** abaixo de uma linha. No celular, toque em uma categoria para abri-la e em **Conexões** para voltar. Uma categoria que tenha uma fonte precisando de você aparece primeiro. Cada fonte aparece em uma linha: mostra como está (Conectada, Aguardando a primeira sincronização, Reconectando automaticamente ou Precisa da sua ajuda) e o que chegou recentemente. Toque nela para abrir o cartão e ver **Detalhes**.

Uma sincronização que falhou, mas foi compensada por uma posterior, aparece em cinza. Só uma falha que ainda é a mais recente aparece como problema, junto com a data da próxima tentativa.

Um conector criado pela sua Machine espera pelo menos um minuto entre leituras comuns. Ele pode ler mais rápido quando tem mais conteúdo para trazer e volta ao ritmo normal se várias leituras não trouxerem nada novo. Se o código parar de funcionar, por exemplo, depois de uma atualização, só esse conector para. No cartão, aparece **O código precisa ser atualizado**. Peça para a The Machine corrigir isso pelo chat, e a leitura será retomada automaticamente.

As contagens mostram tudo o que a fonte trouxe, inclusive o [histórico](history.md), o que chegou nas últimas 24 horas e o que ainda não foi verificado. Para um calendário, a contagem mostra os eventos.

Cada fonte recebe o nome da conta, como o próprio serviço a identifica: seu endereço, um perfil no X, um workspace do Slack ou a pessoa responsável pela conta do Signal ou do Telegram. Abaixo do nome, aparece **Trabalho** ou **Pessoal**, além do endereço ou nome de usuário quando o nome já não deixa isso claro. Se duas fontes da mesma categoria tiverem o mesmo nome, também aparece o dado que as diferencia, como Slack ou X, ou o endereço do workspace.

Cada fonte também informa em uma linha o que traz e, se puder realizar ações, que só age depois que você toca em **Enviar** ou aprova a ação.

## Adicionar uma fonte

Abra uma categoria (**E-mail**, **Calendário**, **Chat**, **Reuniões**, **Documentos e arquivos**, **Clientes**, **Projetos e tarefas**, **Código**, **Outras**) e escolha uma fonte em **Adicionar outro**, ou abaixo da lista se ainda não houver nenhuma conectada. As opções genéricas ficam no fim: **Outro e-mail** em E-mail, **Link de calendário (ICS)** e **Outro calendário** em Calendário. O Exchange Server lê reuniões, então fica em Calendário.

Cada categoria mostra apenas as fontes disponíveis para ela. Em uma Machine hospedada, **E-mail** também tem **Conectar Google**, **Conectar Microsoft** e **Conectar outro e-mail**, e todas as categorias terminam com **Falta alguma fonte? Peça para adicioná-la.** Enquanto o formulário de uma fonte estiver aberto, só aparecem o formulário e **Voltar**.

**Sugerido para você** aparece no topo de **Conexões** quando sua Machine identifica um motivo para sugerir uma fonte, com o motivo em uma linha: e-mails da Stripe, reuniões do Zoom no seu calendário, mensagens com links para Google Docs ou uma configuração que não foi concluída. A fonte também continua no próprio grupo, marcada como **Sugerido**. Essas informações são contabilizadas na sua Machine, nada sai dela. Uma fonte conectada nunca é sugerida.

O Microsoft Teams aparece duas vezes: em **Chat**, para as conversas, e em **Reuniões**, como **Reuniões do Teams**, para as notas das reuniões. As duas opções usam o mesmo login da Microsoft, então, ao conectar uma, você conecta a outra também.

Se você já conectou uma fonte, isso aparece na lista, junto com a conta. Escolha-a para adicionar outra ao lado: o formulário informa isso e inclui um link para a fonte já conectada.

Preencha os dados necessários, como uma chave ou um endereço, escolha **Trabalho** e o nome da empresa ou **Pessoal** (para e-mails e calendários, essa opção só aparece quando o endereço não deixa isso claro) e toque em **Conectar**. Um site como LinkedIn ou X abre a tela de login no navegador da sua Machine e continua automaticamente depois que você entra. GitHub, WhatsApp e Codex mostram um código para inserir. Para conversas do Telegram e do Signal, aparece um QR code para ler.

Se o login do LinkedIn travar, escolha **Use o navegador da sua Machine** para continuar de onde parou.

Toque em **Cancelar** para interromper a adição. Se você saiu antes de terminar, abra **Conexões** novamente, em qualquer dispositivo, para continuar da mesma etapa. Depois de conectar, sua Machine começa a ler a fonte na hora e mostra como está a primeira sincronização.

Em uma Machine hospedada, as fontes com login próprio permitem entrar diretamente por aqui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Escolha **Trabalho** ou **Pessoal** e toque no botão de login, como **Fazer login com Google**. Você volta a este formulário, que mostra o resultado. GitHub, WhatsApp, Codex, conversas do Telegram e seu celular Android também mostram o código aqui.

Se o LinkedIn ou o X ainda estiver aguardando seu login, a outra conexão continua mostrando seu próprio código ou resultado. Toque em **Voltar** nesse formulário para retomar o login pendente. Se você tentar adicionar outra fonte que também faça a configuração na sua Machine, será necessário terminar ou interromper a configuração pendente.

No seu próprio computador, as mesmas fontes permitem fazer login depois que sua Machine estiver pareada com sua conta. Toque em **Parear esta Machine** na primeira vez. Algumas fontes também oferecem outra opção, como seu próprio app ou uma chave.

**Reconectar**, na fonte e em **Precisa de você**, abre o mesmo formulário. No seu próprio computador, `assistant connect` faz a mesma coisa em um terminal.

## Trabalho ou pessoal

Cada fonte é classificada como trabalho (para uma empresa que você identifica) ou pessoal. Altere essa opção em **Detalhes**: o menu mostra cada uma das suas empresas, **Pessoal** e **Trabalho, outra empresa…**. **Inferido** significa que sua Machine escolheu essa opção com base no endereço. As tarefas de trabalho esperam pelos seus dias de trabalho.

Para e-mails e calendários do Google e da Microsoft, a categoria é definida pelo endereço quando isso é possível: um provedor de e-mail como Gmail ou Outlook.com é pessoal; o domínio da sua equipe é de trabalho. Um endereço que tenha o nome de uma empresa que você já conectou para o trabalho, como acme.io junto de acme.com, é associado a essa empresa.

Caso contrário, a pergunta aparece uma vez, logo depois que você faz login. **Mudar** permite definir a categoria. Se os e-mails da fonte indicarem depois que a outra categoria é mais adequada, a tarefa **Aproveite mais a The Machine** pergunta uma vez se você quer alterá-la.

## Permissões

Uma fonte pode trazer conteúdo (que vira tarefas), realizar ações para suas tarefas (ler um documento, enviar, responder ou alterar algo depois da sua aprovação) ou fazer as duas coisas. Em **Detalhes**, há uma opção para cada permissão, descrita com os termos da própria fonte:

- E-mail: **Ler e-mails** e **Enviar e-mails que você aprovar**.
- Google Calendar: **Ler eventos** e **Adicionar e alterar eventos com sua aprovação**.
- Chats: **Enviar mensagens que você aprovar**. Intercom: **Enviar respostas que você aprovar**.
- Documentos e Notion: **Ler comentários e compartilhamentos** (Notion: **Ler páginas e comentários**) e **Abrir documentos e fazer edições com sua aprovação** (Notion: **Abrir páginas e fazer edições com sua aprovação**).
- Linear: **Ler problemas** e **Adicionar e atualizar problemas com sua aprovação**.
- Todoist, TickTick, Microsoft To Do e Google Tasks: **Adicionar e concluir tarefas**.
- Obsidian: **Editar notas com sua aprovação**.

Uma das opções fica sempre ativada. Para interromper as duas, desconecte a fonte. Chat, apps de tarefas e Obsidian têm apenas a segunda opção: todo o conteúdo que trazem é sempre recebido.

Com a primeira opção desativada, a fonte não sincroniza. Com a segunda desativada, sua Machine nunca lê, prepara rascunhos nem altera nada nessa fonte. No Obsidian, **Editar notas com sua aprovação** fica desativada até você ativá-la.

## Remover uma fonte

Abra a fonte, toque em **Detalhes** e depois em **Desconectar**. Ela para de ler. O conteúdo que já trouxe continua disponível. Em uma Machine hospedada, isso leva um ou dois minutos para Google Meet, Google Tasks, Slack, Zoom, Stripe e Salesforce. Uma conta do Google ou da Microsoft, que pode ser compartilhada por várias conexões, mostra **Desconectar ↗**. Essa opção abre a página de configuração.

**Desconectado recentemente** lista as contas do Google, Microsoft, Zoom, Slack, Stripe e Salesforce que você removeu nos últimos 30 dias, além da data da remoção. Até o serviço confirmar, aparece Pendente e a confirmação continua sendo solicitada. Uma conta do Google aparece uma só vez, mesmo quando Google Meet ou Docs tinha um login próprio. Cada conta aparece na categoria correspondente: uma conta do Google ou da Microsoft em **E-mail**, e uma conta do Slack em **Chat**.

## Logins salvos

Para sites como LinkedIn ou X, marque **Salvar para a próxima vez** ao fazer login. Depois, eles aparecem em **Logins**, e quando um site desconecta sua Machine, você pode entrar de novo com um toque. As senhas ficam criptografadas na sua Machine. Toque em **Esquecer** para remover um login salvo.

Um site pode ter várias contas, como **Trabalho** e **Pessoal**. **Salvar como** começa pela categoria da própria tarefa, e **Outro nome…** permite escolher um nome. A tarefa faz login com a conta mais adequada. Quando isso não fica claro, uma janela pergunta qual conta usar e guarda essa escolha para a tarefa.

**Logins** mostra cada site uma vez, com as contas abaixo: o nome de usuário e um menu com a categoria. Você pode mudar a categoria ali quando quiser. Os logins salvos antes da inclusão das categorias mostram **Trabalho ou pessoal?** até você escolher uma. Se você mudar a categoria, a tarefa que usava aquele login escolhe uma conta novamente.

**Importar** adiciona logins de um gerenciador de senhas. Escolha uma opção:

- **LastPass**, **Bitwarden** ou **Gerenciador de senhas do Google**: a página de exportação abre no navegador da sua Machine, dentro da janela, como acontece com a opção **Fazer** de uma tarefa. Faça login nessa página e sua Machine continua até a exportação. Uma linha informa o que falta, como digitar a senha mestra. O LastPass envia um link por e-mail para confirmar a exportação: sua Machine inicia o processo uma vez e abre o link quando o e-mail chega a uma caixa de entrada conectada, dentro de 10 minutos. Caso contrário, pede para você confirmar e exportar novamente. No celular, a visualização aproxima a área onde você digita. Se a página estiver diferente do esperado, aparecem as etapas para concluir manualmente. Sua Machine pega o arquivo, lê uma vez e o exclui.
- **1Password**: exporte um CSV pelo app do 1Password em um computador e escolha esse arquivo. Se `op` do 1Password estiver conectado na sua Machine, ela lê os dados por lá (o mesmo vale para `lpass` do LastPass).
- **De um arquivo de exportação**: um CSV do 1Password, LastPass, Bitwarden ou Chrome. Exclua o arquivo quando terminar.

Depois, marque os logins que quer manter. Sua Machine nunca faz login no gerenciador de senhas por você, nunca digita nem lê sua senha mestra e nunca mostra a página à assistente. Você mesma digita a senha na página.

Um login salvo só é usado no próprio endereço web: o mesmo site, `https` e porta. Não é usado em um endereço parecido nem em outro subdomínio.

## Verificações

**Verificações** mostra como sua Machine lê o conteúdo recebido: as verificações recentes e o que cada uma encontrou. Consulte [Nenhuma tarefa nova](reviews-paused.md).

Cada conexão tem seu próprio artigo nesta seção, com informações sobre o que ela lê e o que pode enviar.
