---
title: Conexões
area: connections
summary: Veja todas as suas fontes em um só lugar: como estão, como adicionar uma nova ou desconectar uma delas.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f100e11c54c5b6e7
---
## Como estão

A aba **Conexões** lista suas fontes por tipo, com **Logins** e **Verificações** abaixo de uma linha divisória. No celular, toque em um tipo para abrir e em **Conexões** para voltar. Um tipo que tenha uma fonte precisando de você é aberto primeiro. Cada fonte aparece em uma linha com o status (Conectada, Aguardando a primeira sincronização, Reconectando automaticamente ou Precisa da sua ajuda) e o que chegou recentemente. Toque nela para abrir o cartão e **Detalhes**.

Uma sincronização que falhou, mas foi compensada por uma sincronização posterior, aparece em cinza. Só uma falha que continua sendo a mais recente aparece como problema, com a informação de quando haverá uma nova tentativa.

Quando uma fonte precisa que você faça login novamente, sua Machine avisa uma vez, dentro do seu horário de trabalho: "Gmail (sam@acme.com) precisa que você faça login novamente. Não chegam novos e-mails desde ter., 22 de dez., às 14:10." Abra o aviso para ir direto a **Reconectar**. Se a fonte continuar aguardando depois de 3 dias, você recebe um lembrete. Gmail e Google Agenda compartilham o mesmo login, então você recebe uma única mensagem.

Problemas que não dependem de você, como um serviço fora do ar ou um limite atingido, são tratados automaticamente com novas tentativas. Depois de um dia, uma linha em **Precisa de você** informa o que aconteceu. Uma fonte que não trouxe nada nos últimos 60 dias, ou que você pausou, só aparece aqui.

Um conector criado pela sua Machine espera pelo menos um minuto entre leituras comuns. Ele pode ler mais rápido quando tem mais conteúdo para trazer e, se várias leituras não trouxerem nada novo, volta ao ritmo normal. Se o código parar de funcionar, por exemplo, depois de uma atualização, só esse conector para. No cartão, aparece **O código precisa ser atualizado**. Peça à The Machine para corrigir pelo chat, e o conector voltará a ler automaticamente.

As contagens mostram tudo o que a fonte trouxe, inclusive o que está no [histórico](history.md), o que chegou nas últimas 24 horas e o que ainda não foi verificado. Um calendário conta os eventos.

Cada fonte recebe o nome da conta, como o serviço a identifica: seu endereço, um perfil do X, um espaço de trabalho do Slack ou a pessoa dona da conta do Signal ou Telegram. Abaixo do nome aparece **Trabalho** ou **Pessoal**, além do endereço ou nome de usuário, quando isso ainda não estiver claro. Se duas fontes do mesmo tipo tiverem o mesmo nome, aparece também uma informação para diferenciá-las, como Slack ou X, ou o endereço do espaço de trabalho.

Cada fonte também informa, em uma linha, o que traz e, se puder executar ações, que só faz isso depois que você toca em **Enviar** ou aprova a ação.

## Adicionar uma fonte

Abra um tipo (**E-mail**, **Calendário**, **Chat**, **Reuniões**, **Documentos e arquivos**, **Clientes**, **Projetos e tarefas**, **Código**, **Análises**, **Outras**) e escolha uma fonte em **Adicionar outro**, ou abaixo da lista se ainda não houver nenhuma conectada. As opções genéricas aparecem no fim: **Outro e-mail** em E-mail, **Link de calendário (ICS)** e **Outro calendário** em Calendário. O Exchange Server lê reuniões, então fica em Calendário.

Cada tipo mostra apenas as fontes que pertencem a ele. Em uma Machine hospedada, **E-mail** também inclui **Conectar Google**, **Conectar Microsoft** e **Conectar outro e-mail**, e todos os tipos terminam com **Faltou uma fonte? Peça para adicioná-la.** Enquanto o formulário de uma fonte estiver aberto, só ele e **Voltar** aparecem.

**Sugerido para você** aparece no topo de **Conexões** quando sua Machine identifica um motivo para conectar uma fonte. O motivo aparece em uma linha: e-mails da Stripe, reuniões do Zoom no seu calendário, mensagens com links para Google Docs ou uma configuração que não foi concluída. A fonte também continua no próprio grupo, marcada como **Sugerido**. Essa contagem é feita na sua Machine. Nada sai dela. Uma fonte conectada nunca é sugerida.

Microsoft Teams aparece em dois lugares: em **Chat**, para os chats, e em **Reuniões**, como **Reuniões do Teams**, para as notas das reuniões. Os dois usam o mesmo login da Microsoft, então conectar um também conecta o outro.

Se uma fonte já estiver conectada, isso aparece na lista junto com a conta. Escolha-a para adicionar outra ao lado. O formulário informa isso e inclui um link para a fonte que você já tem.

Preencha as informações necessárias, como uma chave ou um endereço, escolha **Trabalho** e a empresa correspondente ou **Pessoal** (e-mail e calendários só perguntam quando o endereço não deixa isso claro) e toque em **Conectar**. Para sites como LinkedIn ou X, o login abre no navegador da sua Machine e o processo continua automaticamente depois que você entra. GitHub, WhatsApp e Codex mostram um código para inserir. Os chats do Telegram e do Signal mostram um código QR para escanear.

Se o login do LinkedIn travar, escolha **Usar o navegador da sua Machine** para continuar de onde parou.

**Cancelar** interrompe a adição. Saiu antes de terminar? Abra **Conexões** novamente, em qualquer dispositivo, para retomar na mesma etapa. Depois de conectar, sua Machine começa a ler a fonte na hora e mostra o andamento da primeira sincronização.

Em uma Machine hospedada, as fontes com login próprio permitem entrar aqui mesmo: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Clique no botão de login, como **Entrar com o Google**. O endereço ou espaço de trabalho usado no login define se a classificação é Trabalho ou Pessoal. O formulário informa qual é, com **Mudar** ao lado.

Quando o login não indica de quem é a conta, como no WhatsApp ou no GitHub, escolha **Trabalho**, com o nome da sua empresa, ou **Pessoal**. O WhatsApp começa em **Pessoal**. Se o login não for concluído, **Tentar de novo** mantém sua escolha e faz login na mesma conta.

Depois do login, o formulário mostra o resultado. Os códigos do GitHub, WhatsApp, Codex, dos chats do Telegram e do seu celular Android também aparecem aqui.

Se o LinkedIn ou o X ainda estiver aguardando seu login, a outra conexão continua mostrando o próprio código ou resultado. Toque em **Voltar** nesse formulário para retomar o login que está aguardando. Se você tentar adicionar outra fonte que também executa a configuração na sua Machine, ela vai pedir que você conclua ou interrompa a configuração pendente.

No seu próprio computador, essas mesmas fontes permitem fazer login depois que sua Machine estiver pareada com sua conta. Na primeira vez, toque em **Parear esta Machine**. Algumas também oferecem outra opção, como seu próprio app ou uma chave.

**Reconectar** em uma fonte abre o mesmo formulário. O mesmo vale para **Reconectar** e **Concluir** em **Precisa de você**. No seu próprio computador, `assistant connect` faz o mesmo em um terminal.

## Trabalho ou pessoal

Cada fonte é classificada como de trabalho, para uma empresa que você informa, ou pessoal. Para mudar a classificação, acesse **Detalhes**: o menu lista cada uma das suas empresas, **Pessoal** e **Trabalho, outra empresa…**. **Inferido** significa que sua Machine identificou a classificação pelo endereço. As tarefas de trabalho aguardam seus dias de trabalho. Em um Fleet de Trabalho, sua equipe vê o [trabalho de clientes que você compartilha](team-graph.md). O conteúdo pessoal continua só com você.

Os e-mails e calendários do Google e da Microsoft identificam a classificação pelo endereço quando isso é possível: um provedor de e-mail, como Gmail ou Outlook.com, é pessoal; o domínio da sua equipe é de trabalho. Um endereço que tenha o nome de uma empresa que você já conectou para o trabalho, como acme.io ao lado de acme.com, fica associado a essa empresa.

Caso contrário, sua Machine pergunta uma vez, logo depois que você faz login. **Mudar** permite escolher a classificação. Se mais tarde o e-mail indicar a outra opção, a tarefa **Aproveite mais a The Machine** pergunta uma vez se você quer mudar.

## Permissões

Uma fonte pode trazer informações (que viram tarefas), executar ações para suas tarefas (como ler um documento ou enviar, responder ou alterar algo depois da sua aprovação) ou fazer as duas coisas. **Detalhes** tem uma opção para cada permissão, descrita com as palavras usadas pela própria fonte:

- E-mail: **Ler e-mails** e **Enviar e-mails que você aprovar**.
- Google Agenda: **Ler eventos** e **Adicionar e alterar eventos com sua aprovação**. A segunda opção só funciona quando o [login permite gravar](google-calendar.md#what-it-can-do).
- Chats: **Enviar mensagens que você aprovar**. Intercom: **Enviar respostas que você aprovar**.
- Docs e Notion: **Ler comentários e compartilhamentos** (Notion: **Ler páginas e comentários**) e **Abrir documentos e fazer edições com sua aprovação** (Notion: **Abrir páginas e fazer edições com sua aprovação**).
- Linear: **Ler issues** e **Adicionar e atualizar issues com sua aprovação**.
- Todoist, TickTick, Microsoft To Do e Google Tasks: **Adicionar e concluir tarefas**.
- Obsidian: **Editar notas com sua aprovação**.

Uma opção fica sempre ativada. Para interromper as duas atividades, desconecte a fonte. Um chat, um app de tarefas e o Obsidian só têm a segunda opção: tudo o que trazem sempre é recebido.

Com a primeira opção desativada, a fonte não sincroniza. Com a segunda desativada, sua Machine nunca lê, cria rascunhos nem altera nada nessa fonte. No Obsidian, **Editar notas com sua aprovação** fica desativada até você ativá-la.

## Remover uma fonte

Abra a fonte, **Detalhes** e **Desconectar**. Ela para de ler, mas o que já trouxe continua. A janela também informa as duas exceções: as notas de um cofre do Obsidian saem da sua Machine, assim como a cópia dos chats do Telegram ou Signal que fica na própria Machine.

Para excluir esses dados também, escolha **Desconectar e excluir os dados** ou, mais tarde, **Excluir dados** em **Desconectado recentemente**. Primeiro, aparece quantas mensagens e tarefas serão excluídas. Uma tarefa que também dependa de outra conexão ou que você tenha escrito por conta própria mantém o título e os arquivos que você adicionou. O texto, o rascunho e os resultados são excluídos, mas um rascunho que você alterou ou aprovou permanece.

O que sua Machine aprendeu permanece se você também tiver mencionado isso em outro lugar: em outra tarefa, em um chat ou em uma mensagem que continua aqui. Os Google Docs lidos com uma conta do Gmail param junto com ela, mas mantêm o que trouxeram até você escolher **Excluir dados** para eles também.

Nada muda na própria conta nem no que você compartilhou com um Fleet de Trabalho. Uma cópia de segurança fica na sua Machine por 7 dias e depois também é excluída.

Os backups anteriores ainda contêm esses dados. Restaurar um deles os traz de volta, mas eles são excluídos novamente quando o próximo backup noturno é feito. Se você conectar a conta de novo, sua Machine lê novamente os últimos dias dela.

Se houver muitas mensagens, pode levar uma hora. Sua Machine continua trabalhando e retoma depois de reiniciar.

Em uma Machine hospedada, desconectar Google Meet, Google Tasks, Slack, Zoom, Stripe e Salesforce leva um ou dois minutos. Uma conta Google ou Microsoft, que pode ser compartilhada por várias conexões, mostra **Desconectar ↗**, que abre a página de configuração. Google Docs, Microsoft OneDrive, Teams e To Do mostram **Remover ↗**, que abre a linha correspondente nessa página.

**Desconectado recentemente** lista as conexões cujos dados ainda estão aqui e as contas Google, Microsoft, Zoom, Slack, Stripe e Salesforce removidas nos últimos 30 dias.

Até o serviço confirmar, aparece “Pendente” e sua Machine continua tentando. Uma conta Google aparece uma única vez, mesmo quando Google Meet ou Docs têm um login próprio. Cada conexão aparece no tipo correspondente: uma conta Google ou Microsoft em **E-mail**, e Slack em **Chat**.

## Logins salvos

Para sites como LinkedIn ou X, marque **Salvar para a próxima vez** ao fazer login. Depois, **Logins** mostra esses sites. Quando um deles desconectar sua Machine, ela faz login novamente com um toque. As senhas ficam criptografadas na sua Machine. **Esquecer** remove um login.

Um site pode ter várias contas, como **Trabalho** e **Pessoal**. **Salvar como** começa pela categoria da própria tarefa, e **Outro nome…** permite escolher um nome. Uma tarefa usa a conta adequada para ela. Se isso não estiver claro, uma janela pergunta uma vez qual conta usar e guarda a escolha para aquela tarefa.

**Logins** lista cada site uma vez, com as contas abaixo: o nome de usuário e um menu com a categoria. Você pode mudar a categoria quando quiser. Logins salvos antes da criação das categorias mostram **Trabalho ou pessoal?** até você escolher uma. Depois que você mudar a categoria, uma tarefa que usava aquele login faz uma nova escolha.

**Importar** adiciona logins de um gerenciador de senhas. Escolha um:

- **LastPass**, **Bitwarden** ou **Gerenciador de senhas do Google**: a página de exportação abre no navegador da sua Machine, dentro da janela, como acontece com o botão Fazer de uma tarefa. Faça login nessa página e sua Machine continua até a exportação. Uma linha informa o que falta fazer, como digitar sua senha mestra. O LastPass envia um link por e-mail para confirmar a exportação. Sua Machine inicia o processo uma vez e abre o link automaticamente quando o e-mail chega a uma caixa de entrada conectada, dentro de 10 minutos. Caso contrário, ela pede que você confirme e exporte novamente. No celular, a tela aproxima automaticamente o campo onde você deve digitar. Se a página estiver diferente do esperado, aparecem as instruções para concluir o processo manualmente. Sua Machine pega o arquivo, lê uma vez e o apaga.
- **1Password**: exporte um CSV pelo app do 1Password no computador e escolha o arquivo. Se o `op` do 1Password estiver com a sessão iniciada na sua Machine, ela lê direto dele (o mesmo vale para o `lpass` do LastPass).
- **De um arquivo de exportação**: um CSV do 1Password, LastPass, Bitwarden ou Chrome. Apague o arquivo quando terminar.

Depois, marque os logins que quer manter. Sua Machine nunca faz login no gerenciador de senhas por você, nunca digita nem lê sua senha mestra e nunca mostra a página à assistente. É você quem digita a senha na página.

Um login salvo só é usado no próprio endereço da página: o mesmo site, `https` e a mesma porta. Não funciona em um endereço parecido nem em outro subdomínio.

## Verificações

**Verificações** mostra como sua Machine lê o que chega: as verificações recentes e o que cada uma encontrou. Veja [Nenhuma tarefa nova](reviews-paused.md).

Cada conexão tem um artigo próprio nesta seção, que explica o que ela lê e o que pode enviar.
