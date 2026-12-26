---
title: Notificações do Android
area: connections
summary: As notificações e ligações do seu celular Android, pelo app The Machine. Ela só lê.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 77c720e88e578ac8
---
## O que ela lê

As notificações do seu celular Android, pelo app The Machine. Códigos de uso único não são incluídos, nem notificações contínuas, como as de música. O mesmo vale para notificações de novos e-mails e chats de um app que sua Machine já lê pela própria conexão, como Gmail, Slack ou Signal, enquanto essa conexão estiver funcionando. Ligações, lembretes e eventos desses apps continuam chegando.

Se um app tiver várias contas, como Gmail ou Slack, só ficam de fora as notificações da conta conectada, quando o campo da conta na notificação corresponde exatamente ao endereço ou espaço de trabalho dessa conta. Sem uma conexão, ou enquanto ela estiver com problemas, as notificações chegam. As que já chegaram continuam aqui.

As mensagens no chat com o bot próprio da sua Machine no Telegram são notificações dela mesma. Elas são mantidas, mas nunca são lidas como tarefas nem exibidas como origem de uma tarefa.

As notificações de outros apps sempre chegam, incluindo WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, porque as conexões desses apps leem apenas parte do que eles notificam ou não conseguem identificar a conta a que uma notificação se refere. Pelo app OpenClaw, as notificações de WhatsApp, Telegram, Signal e Discord não chegam.

As pessoas que falam com você pelo Messenger, Instagram ou mensagem de texto também entram no seu Graph, mesmo quando só aparecem no celular. Se o nome completo corresponder a uma única pessoa que você conhece, a conversa será vinculada a ela. Caso contrário, o chat fica separado, mas você pode mesclá-lo. Se duas pessoas que você conhece tiverem esse nome, a conversa não será vinculada a nenhuma delas. Um primeiro nome, um nome de usuário ou uma mensagem de alguém novo não será vinculado a ninguém.

Suas próprias respostas nesses apps não aparecem em uma notificação, então sua Machine nunca diz que você não respondeu por lá.

Notificações de novas mensagens do LinkedIn, X, Teams e Intercom podem pedir para sua Machine verificar o app conectado antes. Quando ela consegue associar uma prévia a um chat do LinkedIn, X ou Teams, mostra a prévia na [Caixa de entrada](inbox.md) até a mensagem completa chegar.

### Ligações

O app The Machine também pode receber suas ligações: recebidas, feitas, perdidas e recusadas, com o número e o país, se a pessoa ocultou o número, o nome do contato exibido pelo celular, o horário, a duração e o app usado na ligação, se não for o app de telefone do próprio celular.

As ligações têm uma conexão própria, separada das notificações. No app, abra **Conexões**, depois **Outras**, escolha as ligações do Android e toque em **Permitir acesso ao registro de chamadas**. O app explica o que será enviado e, em seguida, o Android pede acesso ao registro de chamadas. Se um celular enviar apenas as ligações, as notificações aparecerão como desativadas e sua Machine não pedirá para ativá-las.

Primeiro são importadas as ligações dos últimos 30 dias. Depois, as novas ligações são importadas em segundo plano. Elas aparecem na linha do tempo e são vinculadas às pessoas pelo número. São enviadas apenas para sua Machine, nunca para a Network.

As ligações aparecem no cartão do celular em **Conexões**, separadas das notificações. Enquanto o celular envia as ligações, o status delas no Android aparece como Conectada, junto com o nome do celular. **Abrir o cartão** abre esse cartão. Se você desativar o acesso ao registro de chamadas, o status deixará de aparecer como Conectada quando o celular se conectar novamente.

Para parar, desative o acesso ao registro de chamadas do app The Machine nas configurações do Android ou remova o celular. As ligações que já chegaram continuam aqui.

## O que ela pode fazer

Nada no seu celular. Ela só lê as notificações e, depois que você autoriza, as ligações.

## Conectar

1. Instale o app The Machine pelo Google Play e faça login.
2. No app, abra **Conexões**, depois **Outras**, escolha as notificações do Android e toque em **Permitir acesso às notificações**.
3. Ative The Machine na tela de acesso às notificações do Android e volte ao app. A página mostrará Conectada.

As notificações chegam assim que são recebidas. Se o celular estiver offline, o app as guarda e envia quando voltar a ficar online. O cartão recebe o nome do modelo do celular e mostra **Aguardando o celular** até o primeiro envio do celular.

Se você tiver um relógio Wear OS pareado com o mesmo celular Android, instale The Machine também no relógio para usar a captura de voz, suas tarefas e as notas de reunião. Veja [App de relógio para Wear OS](wear-os.md).

### Ou pelo app OpenClaw

Em uma Machine hospedada:

1. Instale o OpenClaw pelo Google Play no celular.
2. No painel, abra **Conexões**, depois **Outras**, escolha as notificações do Android, toque em **Use o app OpenClaw no lugar** e depois em **Mostrar um código de configuração**.
3. No app OpenClaw, adicione um Gateway e leia o código. Volte ao painel e toque em **Aprovar**.
4. Quando o app pedir, permita o acesso às notificações. Depois, ative Encaminhar eventos de notificação nas configurações do app para que as notificações cheguem assim que forem recebidas, em vez de apenas na verificação a cada 10 minutos.

No seu próprio computador, pareie o celular no app OpenClaw e execute `assistant connect android`.

## Remover um celular

No painel: abra **Conexões**, depois Android, e toque em **Remover** ao lado do celular. Ele para de enviar na hora, e também são removidos os dados enviados que ainda não tinham sido lidos. O que já chegou continua aqui. Para conectar de novo, abra **Notificações do Android** em **Adicionar outro** no app The Machine do celular. Enquanto a página mostrar **Aguardando o celular**, toque em **Tentar de novo** para configurar tudo de novo.

## Celular não conectado

Abra o app The Machine no celular. O cartão mostra **Aguardando o celular** até ele se conectar, geralmente em alguns minutos. Se o cartão indicar que o acesso às notificações está desativado, toque novamente em **Permitir acesso às notificações** no app.

Se o celular estiver pareado pelo app OpenClaw, abra esse app no celular. Um celular novo precisa ser pareado primeiro:

- Em uma Machine hospedada: toque em **Mostrar um código de configuração** e leia o código no app OpenClaw, como em Conectar.
- No seu próprio computador: execute `openclaw qr` em um terminal e leia o código no app OpenClaw.

## Remover a conexão

- No painel: abra **Conexões**, depois Android, toque em **Detalhes** e em **Desconectar**. Todos os celulares deixam de enviar.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do celular na página de configuração.

## Remover no celular

Desative o acesso às notificações do app The Machine nas configurações do Android. Se você conectou o celular pelo app OpenClaw, desative o acesso nesse app ou desfaça o pareamento por lá. Para as ligações, desative o acesso ao registro de chamadas do app The Machine.
