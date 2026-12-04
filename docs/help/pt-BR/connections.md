---
title: Conexões
area: connections
summary: Veja todas as suas fontes em um só lugar: confira como estão, adicione uma nova ou desconecte uma.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 264081b7f0c6074e
---
## Como estão

A aba **Conexões** lista suas fontes por tipo, com **Logins** e **Verificações** abaixo de uma linha. No celular, toque em um tipo para abri-lo e em **Conexões** para voltar. O tipo que tiver uma fonte que precisa de você aparece primeiro. Cada fonte é uma linha com o status (Conectada, Aguardando a primeira sincronização, Reconectando automaticamente ou Precisa da sua ajuda) e o que chegou recentemente. Toque nela para ver o cartão e **Detalhes**.

Uma sincronização que falhou, mas foi compensada por uma sincronização posterior, aparece em cinza. Só uma falha que ainda é a mais recente aparece como problema, com a indicação de quando haverá uma nova tentativa.

A contagem mostra tudo o que a fonte trouxe, inclusive o [histórico](history.md), o que chegou nas últimas 24 horas e o que ainda não foi verificado. A contagem de um calendário inclui os eventos.

Cada fonte recebe o nome da conta, como o serviço a identifica: seu endereço, um perfil do X, um workspace do Slack ou de quem é o Signal ou o Telegram. Abaixo do nome aparece primeiro **Trabalho** ou **Pessoal**, além do endereço ou nome de usuário quando o nome não deixa isso claro. Se duas fontes do mesmo tipo tiverem o mesmo nome, também aparece uma informação que as diferencia, como o Slack ou o X, ou o endereço do workspace.

Cada fonte também informa em uma linha o que traz e, se puder realizar ações, que só age depois que você toca em **Enviar** ou aprova a ação.

## Adicionar uma fonte

Abra um tipo (**E-mail**, **Calendário**, **Chat**, **Reuniões**, **Documentos e arquivos**, **Clientes**, **Projetos e código**, **Outras**) e escolha uma fonte em **Adicionar outro**, ou abaixo da lista se nenhuma estiver conectada. As opções genéricas aparecem no fim: **Outro e-mail** em E-mail, **Link de calendário (ICS)** e **Outro calendário** em Calendário. O Exchange Server lê reuniões, por isso fica em Calendário.

Cada tipo mostra apenas as fontes correspondentes. Em uma Machine hospedada, **E-mail** também tem **Conectar Google**, **Conectar Microsoft** e **Conectar outro e-mail**, e todos os tipos terminam com **Sentiu falta de alguma fonte? Peça para adicionar.** Enquanto o formulário de uma fonte está aberto, só aparecem o formulário e **Voltar**.

**Sugerido para você** aparece no topo de **Conexões** quando sua Machine identifica um motivo para recomendar uma fonte. O motivo aparece em uma linha, por exemplo, e-mails da Stripe, reuniões do Zoom no seu calendário, mensagens com links para o Google Docs ou uma configuração que não foi concluída. A fonte também continua no próprio grupo, marcada como **Sugerido**. Essa contagem é feita na sua Machine. Nada sai dela. Uma fonte conectada nunca é sugerida.

O Microsoft Teams aparece duas vezes: em **Chat**, para as conversas, e em **Reuniões**, como **Reuniões do Teams**, para as anotações das reuniões. As duas opções usam o mesmo login da Microsoft, então conectar uma também conecta a outra.

Se você já conectou uma fonte, isso aparece na lista junto com a conta. Selecione-a para adicionar outra ao lado: o formulário informa isso e inclui um link para a fonte que você já tem.

Preencha o que for necessário, como uma chave ou endereço, escolha **Trabalho** com o nome da empresa ou **Pessoal** (e-mails e calendários só perguntam quando o endereço não deixa isso claro) e toque em **Conectar**. Em sites como LinkedIn ou X, a tela de login abre no navegador da sua Machine e o processo continua automaticamente depois que você entra. GitHub, WhatsApp e Codex mostram um código para inserir. Para conversas do Telegram e do Signal, aparece um QR code para escanear.

**Cancelar** interrompe a conexão. Saiu antes de terminar? Abra **Conexões** de novo, em qualquer dispositivo, e o processo continua da mesma etapa. Depois de conectar, sua Machine começa a ler a fonte na hora e mostra o andamento da primeira sincronização.

Em uma Machine hospedada, as fontes que têm seu próprio login permitem entrar por aqui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Escolha **Trabalho** ou **Pessoal** e toque no botão de login, como **Entrar com o Google**. Você volta ao formulário, que mostra o resultado. O código do GitHub, WhatsApp, Codex, das conversas do Telegram e do seu celular Android também aparece aqui.

No seu próprio computador, você entra nessas mesmas fontes depois de parear sua Machine com a sua conta. Na primeira vez, toque em **Parear esta Machine**. Algumas fontes também têm outra opção, como seu próprio app ou uma chave.

**Reconectar**, na fonte ou em **Precisa de você**, abre o mesmo formulário. No seu próprio computador, `assistant connect` faz o mesmo no terminal.

## Trabalho ou pessoal

Cada fonte é classificada como de trabalho, para uma empresa que você informa, ou pessoal. Mude essa opção em **Detalhes**. **Adivinhado** significa que sua Machine identificou a opção pelo endereço. As tarefas de trabalho aguardam os seus dias de trabalho.

O Google e a Microsoft identificam se e-mails e calendários são de trabalho ou pessoais pelo endereço, quando isso fica claro: um provedor de e-mail, como Gmail ou Outlook.com, indica uso pessoal; o domínio da sua equipe indica trabalho. Caso contrário, a pergunta aparece uma vez, logo depois que você entra. **Mudar** permite escolher. Se os e-mails indicarem outra opção mais tarde, a tarefa **Aproveite mais a The Machine** pergunta uma vez se você quer mudar.

## Recursos

Uma fonte pode trazer sinais, que se transformam em tarefas, realizar ações para suas tarefas, como ler um documento ou enviar, responder ou alterar algo depois da sua aprovação, ou fazer as duas coisas. Quando faz as duas coisas, **Detalhes** mostra uma opção para cada recurso: **Traz sinais** e **Pode fazer coisas**. Um dos recursos precisa ficar ativado. Para desativar os dois, desconecte a fonte. Um chat, o Todoist e o Microsoft To Do só têm **Pode fazer coisas**.

Com **Traz sinais** desativado, a fonte não sincroniza. Com **Pode fazer coisas** desativado, sua Machine nunca lê, cria rascunhos ou altera nada nessa fonte.

## Remover uma fonte

Abra a fonte, toque em **Detalhes** e depois em **Desconectar**. Ela para de ser lida. O que já foi importado continua disponível. Em uma Machine hospedada, as fontes cujo login é gerenciado pela página de configuração (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) mostram **Desconectar ↗**, que abre essa página.

**Desconectado recentemente** lista as contas do Google, Microsoft, Zoom, Slack, Stripe e Salesforce que você removeu nos últimos 30 dias, com a data da remoção. Até o serviço confirmar, aparece como Pendente e a tentativa continua. Uma conta do Google aparece uma só vez, mesmo quando o Google Meet ou o Docs tinham um login próprio. Cada conta aparece no tipo correspondente: uma conta do Google ou da Microsoft em **E-mail**, e uma conta do Slack em **Chat**.

## Logins salvos

Em sites como LinkedIn ou X, marque **Salvar para a próxima vez** ao entrar. Depois, a lista de **Logins** mostra esses sites. Se um site desconectar sua Machine, ela entra de novo com um toque. As senhas ficam criptografadas na sua Machine. Toque em **Esquecer** para remover um login.

Um site pode ter várias contas, como **Trabalho** e **Pessoal**. **Salvar como** começa pela opção correspondente à tarefa, e **Outro nome…** permite escolher um nome. A tarefa usa o login adequado. Se não der para identificar qual é, uma caixa de diálogo pergunta uma vez qual conta usar e guarda essa escolha para a tarefa.

**Logins** lista cada site uma vez, com as contas correspondentes abaixo: o nome de usuário e um menu com a categoria da conta. Você pode mudar a categoria quando quiser. Os logins salvos antes de haver suporte a contas mostram **Trabalho ou pessoal?** até você escolher uma opção. Se você mudar a categoria, uma tarefa que usou aquele login perguntará de novo qual conta usar.

**Importar** adiciona logins de um gerenciador de senhas. Escolha uma opção:

- **LastPass**, **Bitwarden** ou **Gerenciador de senhas do Google**: a página de exportação do serviço abre no navegador da sua Machine e aparece diretamente na caixa de diálogo, como acontece com a opção Fazer de uma tarefa. Entre no serviço e sua Machine continua até a exportação. Uma linha informa o que você precisa fazer, como digitar a senha mestra. O LastPass envia por e-mail um link para confirmar a exportação. Sua Machine inicia o processo uma vez e abre o link automaticamente quando o e-mail chega a uma caixa de entrada conectada, dentro de 10 minutos. Caso contrário, ela pede que você confirme e exporte de novo. No celular, a tela amplia a área em que você digita. Se a página estiver diferente do esperado, aparecem instruções para concluir a exportação manualmente. Sua Machine pega o arquivo, lê e apaga.
- **1Password**: exporte um arquivo CSV pelo app do 1Password em um computador e selecione o arquivo. Se `op` do 1Password estiver conectado à sua Machine, ela usa essa conexão. O mesmo vale para `lpass` do LastPass.
- **De um arquivo de exportação**: use um arquivo CSV do 1Password, LastPass, Bitwarden ou Chrome. Apague o arquivo quando terminar.

Depois, marque os logins que quer manter. Sua Machine nunca entra no gerenciador de senhas por você, digita ou lê a senha mestra, nem mostra a página à assistente. Você mesma digita a senha na página.

Um login salvo só funciona no próprio endereço da web: no mesmo site, `https` e porta. Não funciona em um endereço parecido nem em outro subdomínio.

## Verificações

**Verificações** mostra como sua Machine lê o que chega: as verificações recentes e o que cada uma encontrou. Consulte [Nenhuma tarefa nova](reviews-paused.md).

Cada conexão tem seu próprio artigo nesta seção, que explica o que ela lê e o que pode enviar.
