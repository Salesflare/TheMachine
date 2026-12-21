---
title: Notificações do Android
area: connections
summary: Notificações e ligações do seu celular Android pelo app The Machine. Ela só lê.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: e266ad36d7db15d7
---
## O que ela lê

As notificações do seu celular Android pelo app The Machine. Códigos de uso único não são enviados, nem notificações contínuas, como as de música. O mesmo vale para notificações de novos e-mails e mensagens de chat de um app que sua Machine já lê pela própria conexão, como Gmail, Slack ou Signal, enquanto essa conexão estiver funcionando. Ligações, lembretes e eventos desses apps continuam chegando.

Se um app tiver várias contas, como Gmail ou Slack, as notificações da conta conectada não são enviadas apenas quando o campo da conta na notificação corresponde exatamente ao endereço ou espaço de trabalho dessa conta. Sem uma conexão, ou enquanto houver um problema com ela, essas notificações chegam. As notificações que já chegaram continuam disponíveis.

As mensagens no seu chat com o próprio bot do Telegram da sua Machine são notificações dela. Elas são mantidas, mas nunca são lidas para criar tarefas nem aparecem como origem de uma tarefa.

As notificações de outros apps sempre chegam, incluindo WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, porque as conexões desses apps leem apenas parte do que eles notificam ou não conseguem identificar a conta a que uma notificação se refere. Pelo app OpenClaw, as notificações de WhatsApp, Telegram, Signal e Discord não são enviadas.

As notificações de novas mensagens do LinkedIn, X, Teams e Intercom podem pedir para sua Machine verificar o app conectado antes. Quando ela consegue associar uma prévia a um chat do LinkedIn, X ou Teams, mostra a prévia na [Caixa de entrada](inbox.md) até a mensagem completa chegar.

### Ligações

O app The Machine também pode receber os dados das suas ligações: recebidas, feitas, perdidas e recusadas, com o número e o país, se a pessoa ocultou o número, o nome do contato exibido pelo celular, o horário, a duração e o app usado para ligar, caso não seja o app de telefone do próprio celular.

As ligações têm uma conexão própria, separada das notificações. No app, abra **Conexões**, depois **Outras**, escolha as ligações do Android e toque em **Permitir acesso ao registro de chamadas**. O app explica o que será enviado e, em seguida, o Android pede acesso ao registro de chamadas. Se um celular enviar apenas as ligações, as notificações aparecerão como desativadas, e sua Machine não pedirá para ativá-las.

Primeiro chegam as ligações dos últimos 30 dias; depois, as novas ligações são sincronizadas em segundo plano. Elas aparecem na linha do tempo e são associadas às pessoas pelo número. São enviadas apenas para sua Machine, nunca para a Network.

As ligações aparecem no cartão do celular em **Conexões**, com uma contagem separada das notificações. A opção Chamadas do Android mostra Conectado, junto ao nome do celular, enquanto ele envia as ligações. **Abrir o cartão** abre esse cartão. Se você desativar o acesso ao registro de chamadas, o status deixará de mostrar Conectado na próxima vez que o celular se conectar.

Para parar, desative o acesso ao registro de chamadas para o app The Machine nas configurações do Android ou remova o celular. As ligações que já chegaram continuam disponíveis.

## O que ela pode fazer

Nada no seu celular. Ela só lê as notificações e, depois que você autorizar, as ligações.

## Conectar

1. Instale o app The Machine pelo Google Play e faça login.
2. No app, abra **Conexões**, depois **Outras**, escolha as notificações do Android e toque em **Permitir acesso às notificações**.
3. Ative The Machine na tela de acesso às notificações do Android e volte ao app. A página mostrará Conectado.

As notificações começam a chegar assim que são recebidas. Quando o celular está sem conexão, o app as guarda e envia depois. O cartão recebe o nome do modelo do celular e mostra Aguardando o celular até que ele envie as primeiras notificações.

Se você tiver um relógio Wear OS pareado com o mesmo celular Android, instale The Machine também no relógio para capturar voz, acessar suas tarefas e criar notas de reunião. Consulte [App da The Machine para relógios Wear OS](wear-os.md).

### Ou pelo app OpenClaw

Em uma Machine hospedada:

1. Instale o OpenClaw pelo Google Play no celular.
2. No painel, abra **Conexões**, depois **Outras**, escolha as notificações do Android, toque em **Use o app OpenClaw no lugar** e depois em **Mostrar um código de configuração**.
3. No app OpenClaw, adicione um Gateway e escaneie o código. Volte ao painel e toque em **Aprovar**.
4. Quando o app pedir, permita o acesso às notificações. Depois, ative Encaminhar eventos de notificação nas configurações do app para que as notificações cheguem assim que forem recebidas, em vez de apenas na verificação a cada 10 minutos.

No seu próprio computador, pareie o celular no app OpenClaw e execute `assistant connect android`.

## Remover um celular

No painel: abra **Conexões**, depois Android e toque em **Remover** ao lado do celular. Ele para de enviar imediatamente, e o que já enviou, mas ainda não foi lido, também é removido. O que já chegou continua disponível. Para conectar de novo, abra **Notificações do Android** em **Adicionar outro** no app The Machine do celular. Enquanto a página mostrar **Aguardando o celular**, **Tentar de novo** configura a conexão do zero.

## Celular desconectado

Abra o app The Machine no celular. Se o cartão indicar que o acesso às notificações está desativado, toque novamente em **Permitir acesso às notificações** no app.

Se o celular estiver pareado pelo app OpenClaw, abra o app OpenClaw nele. Um celular novo precisa ser pareado primeiro:

- Em uma Machine hospedada: toque em **Mostrar um código de configuração** e escaneie o código no app OpenClaw, como em Conectar.
- No seu próprio computador: execute `openclaw qr` em um terminal e escaneie o código no app OpenClaw.

## Desconectar

- No painel: abra **Conexões**, depois Android, **Detalhes** e **Desconectar**. Todos os celulares param de enviar.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do celular na página de configuração.

## Remover no celular

Desative o acesso às notificações para o app The Machine nas configurações do Android, ou para o app OpenClaw, ou desemparelhe o celular no app OpenClaw. Para as ligações, desative o acesso ao registro de chamadas para o app The Machine.
