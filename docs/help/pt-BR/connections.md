---
title: Conexões
area: connections
summary: Veja suas fontes em um só lugar: confira como estão, adicione uma nova ou desconecte uma.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 528a0ac84b79a4f4
---
## Como estão

A guia **Conexões** lista suas fontes por tipo, com **Logins** e **Verificações** abaixo de uma linha. No celular, toque em um tipo para abri-lo e em **Conexões** para voltar. Se uma fonte precisar de você, o tipo dela aparece primeiro. Cada fonte aparece em uma linha com o status (Conectada, Aguardando a primeira sincronização, Reconectando automaticamente ou Precisa da sua ajuda) e o que chegou recentemente. Toque nela para ver o cartão e **Detalhes**.

Uma sincronização que falhou, mas foi recuperada por uma sincronização posterior, aparece em cinza. Só uma falha que ainda é a mais recente aparece como problema, com o horário da próxima tentativa.

Os números mostram tudo o que a fonte trouxe, inclusive o [histórico](history.md), o que chegou nas últimas 24 horas e o que ainda não foi verificado. Um calendário conta os eventos.

Cada fonte recebe o nome da conta, como o próprio serviço a identifica: seu endereço, um perfil do X, um espaço de trabalho do Slack ou de quem é a conta do Signal ou Telegram. Abaixo do nome aparece primeiro **Trabalho** ou **Pessoal**, além do endereço ou nome de usuário quando o nome não deixa isso claro. Se duas fontes do mesmo tipo tiverem o mesmo nome, aparece também o que as diferencia, como Slack ou X, ou o endereço do espaço de trabalho.

Cada fonte também explica em uma linha o que traz e, se puder realizar ações, informa que só age depois que você toca em **Enviar** ou confirma.

## Adicionar uma fonte

Abra um tipo (**E-mail**, **Calendário**, **Chat**, **Reuniões**, **Documentos e arquivos**, **Clientes**, **Projetos e tarefas**, **Código**, **Outras**) e escolha uma fonte em **Adicionar outro** ou abaixo da lista, se ainda não houver nenhuma conectada. As opções genéricas ficam por último: **Outro e-mail** em E-mail, **Link de calendário (ICS)** e **Outro calendário** em Calendário. O Exchange Server lê reuniões, por isso fica em Calendário.

Cada tipo mostra apenas as fontes correspondentes. Em uma Machine hospedada, **E-mail** também inclui **Conectar Google**, **Conectar Microsoft** e **Conectar outro e-mail**. No fim de cada tipo aparece **Falta alguma fonte? Peça para adicioná-la.** Enquanto o formulário de uma fonte estiver aberto, só ele e **Voltar** aparecem.

**Sugerido para você** aparece no início de **Conexões** quando sua Machine detecta um motivo para recomendar uma fonte. O motivo é explicado em uma linha: e-mails da Stripe, reuniões do Zoom no seu calendário, mensagens com links para Google Docs ou uma configuração que não foi concluída. A fonte continua no grupo correspondente, marcada como **Sugerido**. Esses dados são contados na sua Machine, nada sai dela. Uma fonte conectada nunca é sugerida.

O Microsoft Teams aparece duas vezes: em **Chat**, para as conversas, e em **Reuniões**, como **Reuniões do Teams**, para as notas das reuniões. As duas opções usam o mesmo login da Microsoft, então conectar uma também conecta a outra.

A lista indica quando você já conectou uma fonte e mostra a conta correspondente. Selecione-a para adicionar outra ao lado: o formulário informa isso e inclui um link para a que você já tem.

Preencha os dados necessários, como uma chave ou um endereço, escolha **Trabalho** e o nome da empresa, ou **Pessoal**. E-mails e calendários só perguntam quando o endereço não deixa isso claro. Depois, toque em **Conectar**. Em sites como LinkedIn ou X, o navegador da sua Machine abre a página de login e continua automaticamente quando você entra. GitHub, WhatsApp e Codex mostram um código para inserir. Para conversas do Telegram e do Signal, aparece um QR code para escanear.

**Cancelar** interrompe a adição. Se você saiu antes de terminar, abra **Conexões** novamente, em qualquer dispositivo, para continuar da mesma etapa. Depois de conectar, sua Machine começa a ler a fonte na hora e mostra o andamento da primeira sincronização.

Em uma Machine hospedada, as fontes que têm login próprio permitem que você entre aqui mesmo: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Escolha **Trabalho** ou **Pessoal** e toque no botão de login, como **Entrar com Google**. Você volta para o formulário, que mostra o resultado. GitHub, WhatsApp, Codex, conversas do Telegram e seu celular Android também mostram o código aqui.

No seu computador, essas mesmas fontes permitem que você entre depois que sua Machine estiver pareada com sua conta. Na primeira vez, toque em **Parear esta Machine**. Algumas também oferecem outra opção, como usar seu próprio app ou uma chave.

**Reconectar**, na fonte ou em **Precisa de você**, abre o mesmo formulário. No seu computador, `assistant connect` faz o mesmo no terminal.

## Trabalho ou pessoal

Cada fonte é classificada como de trabalho, para uma empresa que você informa, ou pessoal. Você pode mudar isso em **Detalhes**. **Estimado** significa que sua Machine definiu a categoria com base no endereço. As tarefas de trabalho ficam para os seus dias de trabalho.

O e-mail e os calendários do Google e da Microsoft usam o endereço quando ele deixa isso claro: um provedor de e-mail, como Gmail ou Outlook.com, indica uso pessoal; o domínio da sua equipe indica trabalho. Caso contrário, a pergunta aparece uma vez, logo depois que você entra. **Mudar** permite definir a categoria. Se os e-mails indicarem outra categoria mais tarde, a tarefa **Aproveite mais a The Machine** pergunta uma vez se você quer alterá-la.

## Recursos

Uma fonte pode trazer sinais, transformando o que chega em tarefas, realizar ações para suas tarefas, como ler um documento ou enviar, responder ou alterar algo depois da sua confirmação, ou fazer as duas coisas. Quando faz as duas coisas, **Detalhes** tem um botão para cada opção: **Traz sinais** e **Pode fazer coisas**. Uma delas precisa ficar ativada. Para desativar as duas, desconecte a fonte. Um chat, Todoist, Microsoft To Do e Google Tasks só têm a opção **Pode fazer coisas**.

Com **Traz sinais** desativado, a fonte não sincroniza. Com **Pode fazer coisas** desativado, sua Machine nunca lê, cria rascunhos nem altera nada usando essa fonte.

## Remover uma fonte

Abra a fonte, toque em **Detalhes** e depois em **Desconectar**. Ela para de ser lida. O que já trouxe continua disponível. Em uma Machine hospedada, as fontes cujo login é gerenciado pela página de configuração mostram **Desconectar ↗**. Essa opção abre sua página de configuração. Isso se aplica a Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce.

**Desconectado recentemente** lista as contas do Google, Microsoft, Zoom, Slack, Stripe e Salesforce que você removeu nos últimos 30 dias, com as respectivas datas. Até que o serviço confirme, aparece como Pendente e a tentativa continua. Uma conta do Google aparece uma só vez, mesmo que Google Meet ou Docs tivesse um login próprio. Cada conta aparece no tipo correspondente: uma conta do Google ou da Microsoft em **E-mail**, e uma conta do Slack em **Chat**.

## Logins salvos

Em sites como LinkedIn ou X, marque **Salvar para a próxima vez** ao entrar. Depois, **Logins** lista essas contas. Se um site desconectar sua Machine, ela entra de novo com um toque. As senhas ficam criptografadas na sua Machine. Toque em **Esquecer** para remover um login salvo.

Um site pode ter várias contas, como **Trabalho** e **Pessoal**. **Salvar como** começa pela categoria da própria tarefa, e **Outro nome…** permite dar um nome personalizado. A tarefa usa o login da conta correspondente. Se não der para saber qual é, uma janela pergunta uma vez e lembra a escolha para aquela tarefa.

**Logins** mostra cada site uma vez, com as contas abaixo: o nome de usuário e um menu com a categoria. Você pode alterá-la ali quando quiser. Os logins salvos antes de as contas serem criadas mostram **Trabalho ou pessoal?** até você escolher uma categoria. Se você mudar a categoria, a tarefa que usou aquele login pede que você escolha de novo.

**Importar** adiciona logins de um gerenciador de senhas. Escolha uma opção:

- **LastPass**, **Bitwarden** ou **Gerenciador de senhas do Google**: a página de exportação abre no navegador da sua Machine e aparece na própria janela, como acontece com a opção Fazer de uma tarefa. Entre na página e sua Machine continua até a exportação. Uma linha informa o que falta fazer, como digitar a senha mestra. O LastPass envia um link por e-mail para confirmar a exportação. Sua Machine inicia o processo uma vez e abre o link automaticamente quando o e-mail chega a uma caixa de entrada conectada, em até 10 minutos. Caso contrário, ela pede que você confirme e exporte novamente. No celular, a visualização aumenta o zoom para mostrar onde digitar. Se a página estiver diferente do esperado, aparecem as etapas para concluir a ação manualmente. Sua Machine localiza o arquivo, lê os dados uma vez e o exclui.
- **1Password**: exporte um CSV pelo app do 1Password em um computador e selecione o arquivo. Se `op` do 1Password estiver conectado à sua Machine, ela importa os dados de lá. O mesmo vale para `lpass` do LastPass.
- **De um arquivo de exportação**: use um CSV do 1Password, LastPass, Bitwarden ou Chrome. Exclua o arquivo quando terminar.

Depois, marque os logins que quer manter. Sua Machine nunca entra no gerenciador de senhas por você, nunca digita nem lê a senha mestra e nunca mostra a página para a assistente. Você digita a senha na própria página.

Um login salvo só funciona no endereço web correspondente: o mesmo site, `https` e a mesma porta. Não funciona em um endereço parecido nem em outro subdomínio.

## Verificações

**Verificações** mostra como sua Machine lê o que chega: as verificações recentes e o que cada uma encontrou. Consulte [Nenhuma tarefa nova](reviews-paused.md).

Cada conexão tem um artigo próprio nesta seção, com informações sobre o que ela lê e o que pode enviar.
