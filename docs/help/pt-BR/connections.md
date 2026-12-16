---
title: Conexões
area: connections
summary: Suas fontes em um só lugar: veja como cada uma está, adicione uma nova ou desconecte uma fonte.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 27c0bd1c6072fdcc
---
## Como estão

A aba **Conexões** lista suas fontes por tipo, com **Logins** e **Verificações** abaixo de uma linha. No celular, toque em um tipo para abrir e em **Conexões** para voltar. O tipo que tiver uma fonte precisando de você aparece primeiro. Cada fonte aparece em uma linha: como está (Conectada, Aguardando a primeira sincronização, Reconectando automaticamente ou Precisa da sua ajuda) e o que recebeu recentemente. Toque nela para ver o cartão e **Detalhes**.

Uma sincronização que falhou, mas foi compensada por uma sincronização posterior, aparece em cinza. Só uma falha que ainda seja a mais recente aparece como problema, com a informação de quando haverá uma nova tentativa.

Um conector criado pela sua Machine espera pelo menos um minuto entre leituras comuns. Ele pode ler mais rápido quando tem mais conteúdo para trazer e volta ao ritmo normal se várias leituras não encontrarem nada novo.

As contagens mostram tudo o que trouxe, inclusive o [histórico](history.md), o que chegou nas últimas 24 horas e o que ainda não foi verificado. Um calendário conta os eventos.

Cada fonte recebe o nome da conta, como o serviço a identifica: seu endereço, um perfil no X, um espaço de trabalho no Slack ou a pessoa a quem pertence a conta no Signal ou no Telegram. Abaixo do nome, aparece primeiro **Trabalho** ou **Pessoal**, além do endereço ou identificador, se o nome já não o indicar. Se duas fontes do mesmo tipo tiverem o mesmo nome, também aparece uma informação que ajuda a distingui-las, como Slack ou X, ou o endereço do espaço de trabalho.

Cada fonte também informa, em uma linha, o que traz e, se puder realizar ações, que só fará isso depois que você tocar em **Enviar** ou aprovar.

## Adicionar uma fonte

Abra um tipo (**E-mail**, **Calendário**, **Chat**, **Reuniões**, **Documentos e arquivos**, **Clientes**, **Projetos e tarefas**, **Código**, **Outras**) e escolha uma fonte em **Adicionar outro** ou abaixo da lista, se ainda não houver nenhuma conectada. As opções genéricas aparecem no fim: **Outro e-mail** em E-mail, **Link de calendário (ICS)** e **Outro calendário** em Calendário. O Exchange Server lê reuniões, por isso aparece em Calendário.

Cada tipo mostra apenas as fontes correspondentes. Em uma Machine hospedada, **E-mail** também oferece **Conectar Google**, **Conectar Microsoft** e **Conectar outro e-mail**, e todos os tipos terminam com **Falta alguma fonte? Peça para adicioná-la.** Enquanto o formulário de uma fonte estiver aberto, só aparecem o formulário e **Voltar**.

**Sugerido para você** aparece no topo de **Conexões** quando sua Machine identifica um motivo para sugerir uma fonte. O motivo é explicado em uma linha: e-mails da Stripe, reuniões do Zoom no seu calendário, mensagens com links para documentos do Google Docs ou uma configuração que não foi concluída. A fonte também continua no grupo correspondente, marcada como **Sugerido**. Essas informações são contabilizadas na sua Machine e nada sai dela. Uma fonte conectada nunca é sugerida.

O Microsoft Teams aparece em dois lugares: em **Chat**, para as conversas, e em **Reuniões**, como **Reuniões do Teams**, para as anotações das reuniões. Ambos usam o mesmo login da Microsoft, então conectar um também conecta o outro.

Se você já conectou uma fonte, isso aparece na lista, junto com a conta. Selecione-a para adicionar outra ao lado: o formulário informa isso e inclui um link para a que você já tem.

Preencha o que for necessário, como uma chave ou endereço, escolha **Trabalho** e a empresa correspondente ou **Pessoal**. Para e-mails e calendários, essa escolha só é solicitada quando o endereço não deixa isso claro. Depois, toque em **Conectar**. Sites como LinkedIn ou X abrem a página de login no navegador da sua Machine e continuam automaticamente quando você entra. GitHub, WhatsApp e Codex mostram um código para inserir; as conversas do Telegram e do Signal mostram um código QR para escanear.

Se o login do LinkedIn travar, escolha **Use o navegador da sua Machine** para continuar de onde parou.

**Cancelar** interrompe a conexão. Se você saiu antes de terminar, abra **Conexões** novamente, em qualquer dispositivo, para continuar da mesma etapa. Depois de conectar, sua Machine começa a ler a fonte na hora e mostra como está indo a primeira sincronização.

Em uma Machine hospedada, as fontes que têm login próprio permitem entrar por aqui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Escolha **Trabalho** ou **Pessoal** e toque no botão de login correspondente, como **Entrar com o Google**. Você voltará a este formulário, que mostrará o resultado. GitHub, WhatsApp, Codex, conversas do Telegram e seu celular Android também mostram o código aqui.

Se o LinkedIn ou o X ainda estiver aguardando seu login, a outra conexão continuará mostrando o próprio código ou resultado. Toque em **Voltar** nesse formulário para continuar o login pendente. Se você tentar adicionar outra fonte que também executa a configuração na sua Machine, será solicitado que termine ou interrompa a configuração pendente.

No seu próprio computador, essas mesmas fontes permitem fazer login depois que sua Machine é pareada com sua conta: na primeira vez, toque em **Parear esta Machine**. Algumas também oferecem outra opção, como seu próprio app ou uma chave.

**Reconectar**, em uma fonte ou em **Precisa de você**, abre o mesmo formulário. No seu próprio computador, `assistant connect` faz o mesmo no terminal.

## Trabalho ou pessoal

Cada fonte é classificada como de trabalho, para uma empresa que você indica, ou pessoal. Altere essa opção em **Detalhes**: o menu lista cada uma das suas empresas, **Pessoal** e **Trabalho, outra empresa…**. **Inferido** significa que sua Machine identificou a categoria pelo endereço. As tarefas de trabalho aguardam seus dias de trabalho.

Para e-mails e calendários do Google e da Microsoft, a categoria é definida pelo endereço quando isso fica claro: um provedor de e-mail como Gmail ou Outlook.com indica uso pessoal; o domínio da sua equipe indica uso profissional. Caso contrário, a pergunta aparece uma vez, logo depois que você entra. **Mudar** permite escolher a categoria. Se mais tarde os e-mails indicarem a outra categoria, a tarefa **Aproveite mais a The Machine** perguntará uma vez se você quer alterá-la.

## Recursos

Uma fonte pode receber informações, que se transformam em tarefas, realizar ações para suas tarefas, como ler um documento ou enviar, responder ou alterar algo depois da sua aprovação, ou fazer as duas coisas. Em **Detalhes**, há um botão para cada opção, com os termos específicos da fonte:

- E-mail: **Ler e-mails** e **Enviar e-mails que você aprovar**.
- Google Calendar: **Ler eventos** e **Adicionar e alterar eventos com sua aprovação**.
- Conversas: **Enviar mensagens que você aprovar**. Intercom: **Enviar respostas que você aprovar**.
- Documentos e Notion: **Ler comentários e compartilhamentos** (Notion: **Ler páginas e comentários**) e **Abrir documentos e fazer edições com sua aprovação** (Notion: **Abrir páginas e fazer edições com sua aprovação**).
- Linear: **Ler problemas** e **Adicionar e atualizar problemas com sua aprovação**.
- Todoist, Microsoft To Do e Google Tasks: **Adicionar e concluir tarefas**.
- Obsidian: **Editar notas com sua aprovação**.

Uma opção fica sempre ativada. Para interromper as duas ações, desconecte a fonte. Conversas, apps de tarefas e Obsidian só têm o segundo botão: tudo o que eles recebem continua chegando.

Com o primeiro botão desativado, a fonte não sincroniza. Com o segundo desativado, sua Machine nunca lê, cria rascunhos ou altera nada nessa fonte. No Obsidian, **Editar notas com sua aprovação** fica desativado até você ativá-lo.

## Remover uma fonte

Abra a fonte, toque em **Detalhes** e depois em **Desconectar**. Ela para de ler. O que já trouxe continua disponível. Em uma Machine hospedada, as fontes cujo login fica na sua página de configuração (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) mostram **Desconectar ↗**, que abre essa página.

**Desconectado recentemente** lista as contas do Google, Microsoft, Zoom, Slack, Stripe e Salesforce que você removeu nos últimos 30 dias, e quando foram removidas. Até o serviço confirmar, o status fica como Pendente e a Machine continua tentando. Uma conta do Google aparece uma única vez, mesmo que o Google Meet ou o Google Docs tenham um login próprio. Cada conta aparece no tipo correspondente: uma conta do Google ou da Microsoft em **E-mail**, e uma conta do Slack em **Chat**.

## Logins salvos

Para sites como LinkedIn ou X, marque **Salvar para a próxima vez** ao entrar. Depois, o item **Logins** lista essas contas e, quando um site desconecta sua Machine, ela entra novamente com um toque. As senhas ficam criptografadas na sua Machine. **Esquecer** remove uma conta.

Um site pode ter várias contas, como **Trabalho** e **Pessoal**. **Salvar como** começa pela categoria da própria tarefa, e **Outro nome…** permite dar um nome personalizado. Uma tarefa entra com a conta adequada. Se não for possível identificar qual é, uma caixa de diálogo pergunta uma vez qual conta usar e guarda essa escolha para a tarefa.

**Logins** lista cada site uma vez, com as contas abaixo: o nome de usuário e um menu com a categoria. Você pode alterá-la a qualquer momento. Os logins salvos antes da criação das categorias mostram **Trabalho ou pessoal?** até que você escolha uma. Se você alterar a categoria de um login usado por uma tarefa, ela perguntará novamente qual conta usar.

**Importar** traz logins de um gerenciador de senhas. Escolha uma opção:

- **LastPass**, **Bitwarden** ou **Gerenciador de senhas do Google**: a página de exportação abre no navegador da sua Machine, dentro da caixa de diálogo, como acontece com a opção **Fazer** de uma tarefa. Entre na página para que sua Machine continue até a exportação. Uma linha informa o que falta fazer, como digitar sua senha mestra. O LastPass envia por e-mail um link para confirmar a exportação: sua Machine inicia o processo uma vez e abre o link automaticamente quando o e-mail chega a uma caixa conectada em até 10 minutos. Caso contrário, pede que você confirme e exporte novamente. No celular, a visualização amplia a área onde você digita. Se a página estiver diferente do esperado, aparecem instruções para concluir o processo manualmente. Sua Machine pega o arquivo, lê e o exclui.
- **1Password**: exporte um CSV pelo app do 1Password em um computador e selecione o arquivo. Se o `op` do 1Password estiver conectado à sua Machine, ela lê os dados de lá (e também os do `lpass` do LastPass).
- **De um arquivo de exportação**: um CSV do 1Password, LastPass, Bitwarden ou Chrome. Exclua o arquivo quando terminar.

Depois, marque quais logins quer manter. Sua Machine nunca entra no gerenciador de senhas por você, digita ou lê sua senha mestra, nem mostra a página à assistente. Você mesma digita a senha na página.

Um login salvo só é usado no endereço web correspondente: o mesmo site, `https` e a mesma porta. Ele não é usado em um endereço parecido nem em outro subdomínio.

## Verificações

**Verificações** mostra como sua Machine lê o que chega: as verificações recentes e o que cada uma encontrou. Consulte [Nenhuma tarefa nova](reviews-paused.md).

Cada conexão tem um artigo próprio nesta seção, com informações sobre o que ela lê e o que pode enviar.
