---
title: Notificações do Android
area: connections
summary: Notificações e chamadas do seu celular Android, pela The Machine. Ela só lê.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: c3462cc43df079d3
---
## O que ela lê

As notificações do seu celular Android, pela The Machine. Códigos de uso único não são enviados, nem notificações contínuas, como as de música. O mesmo vale para notificações de novos e-mails e chats de um app que sua Machine já lê pela própria conexão, como Gmail, Slack ou Signal, enquanto essa conexão estiver funcionando. Chamadas, lembretes e eventos desses apps continuam sendo enviados.

Se um app tiver várias contas, como Gmail ou Slack, as notificações só deixam de ser enviadas para a conta conectada quando a linha da conta na notificação corresponder exatamente ao endereço ou espaço de trabalho dessa conta. Sem uma conexão, ou enquanto houver algum problema com ela, as notificações são enviadas. As notificações que já chegaram continuam lá.

As notificações de outros apps sempre são enviadas, inclusive as do WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, porque as conexões deles só leem parte do que notificam ou não conseguem identificar a conta a que uma notificação se refere. Pelo app OpenClaw, as notificações do WhatsApp, Telegram, Signal e Discord não são enviadas.

### Chamadas

O app The Machine também pode receber suas chamadas: recebidas, feitas, perdidas e recusadas, com o número e o país, se a pessoa que ligou ocultou o número, o nome do contato exibido pelo celular, o horário, a duração e o app de chamadas, se não for o próprio app do celular.

As chamadas têm uma conexão própria, separada das notificações. No app, abra **Conexões**, toque em **Outras**, escolha Android calls e toque em **Permitir acesso ao registro de chamadas**. O app explica o que será enviado e, em seguida, o Android pede acesso ao registro de chamadas. Um celular que envia apenas chamadas mostra as notificações como desativadas, e sua Machine não pede para ativá-las.

Primeiro, são enviados os registros dos últimos 30 dias. Depois, as novas chamadas são enviadas em segundo plano. As chamadas aparecem na linha do tempo e são associadas às pessoas pelo número. Elas são enviadas apenas para sua Machine, nunca para a Network.

As chamadas aparecem no cartão do seu celular em **Conexões**, separadas das notificações. Android calls mostra o status Conectado e o nome do celular enquanto ele envia as chamadas. **Abrir o cartão** abre esse cartão. Se você desativar o acesso ao registro de chamadas, o status Conectado deixará de aparecer na próxima vez que o celular se conectar.

Para parar, desative o acesso ao registro de chamadas do app The Machine nas configurações do Android ou remova o celular. As chamadas que já chegaram continuam lá.

## O que ela pode fazer

Nada no seu celular. Ela só lê notificações e, depois que você autoriza, suas chamadas.

## Conectar

1. Instale o app The Machine pela Google Play e faça login.
2. No app, abra **Conexões**, toque em **Outras**, escolha Android notifications e toque em **Permitir acesso às notificações**.
3. Ative The Machine na tela de acesso às notificações do Android e volte ao app. A página mostrará Conectado.

As notificações serão enviadas assim que chegarem. Quando o celular estiver offline, o app as guarda e envia depois. O cartão recebe o nome do modelo do celular e mostra Aguardando o celular até que ele envie algo pela primeira vez.

### Ou pelo app OpenClaw

Em uma Machine hospedada:

1. Instale o OpenClaw pela Google Play no celular.
2. No painel, abra **Conexões**, toque em **Outras**, escolha Android notifications, toque em **Use o app OpenClaw no lugar** e depois em **Mostrar um código de configuração**.
3. No app OpenClaw, adicione um Gateway e escaneie o código. Volte ao painel e toque em **Aprovar**.
4. Permita o acesso às notificações quando o app pedir. Depois, ative Forward Notification Events nas configurações do app para que as notificações sejam enviadas assim que chegarem, e não apenas a cada verificação, feita a cada 10 minutos.

No seu próprio computador, pareie o celular no app OpenClaw e execute `assistant connect android`.

## Remover um celular

No painel: abra **Conexões**, toque em Android e depois em **Remover** ao lado do celular. Ele para de enviar na hora, e o que enviou e ainda não foi lido também é removido. O que já chegou continua lá. Para conectar de novo, abra **Notificações do Android** em **Adicionar outro** no app The Machine do celular. Enquanto a página mostrar **Aguardando o celular**, toque em **Tentar de novo** para configurar tudo novamente.

## Celular desconectado

Abra o app The Machine no celular. Se o cartão indicar que o acesso às notificações está desativado, toque novamente em **Permitir acesso às notificações** no app.

Se o celular foi pareado pelo app OpenClaw, abra o app OpenClaw nele. Um celular novo precisa ser pareado primeiro:

- Em uma Machine hospedada: toque em **Mostrar um código de configuração** e escaneie o código no app OpenClaw, como na seção Conectar.
- No seu próprio computador: execute `openclaw qr` em um terminal e escaneie o código no app OpenClaw.

## Desconectar

- No painel: abra **Conexões**, toque em Android, depois em **Detalhes** e em **Desconectar**. Todos os celulares param de enviar.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do celular na página de configuração.

## Remover pelo celular

Desative o acesso às notificações do app The Machine nas configurações do Android, ou do app OpenClaw, ou desfaça o pareamento do celular no app OpenClaw. Para chamadas, desative o acesso ao registro de chamadas do app The Machine.
