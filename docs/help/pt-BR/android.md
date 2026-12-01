---
title: Notificações do Android
area: connections
summary: Veja as notificações e chamadas do seu celular Android pelo app da The Machine. Ele só lê.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 33d9fe97e6b7740f
---
## O que ela lê

As notificações do seu celular Android, pelo app da The Machine. Códigos de uso único não são enviados, assim como notificações contínuas, como as de música. O mesmo vale para notificações de novos e-mails e chats de um app que sua Machine já lê pela própria conexão, como Gmail, Slack ou Signal, enquanto essa conexão estiver funcionando. Chamadas, lembretes e eventos desses apps continuam sendo enviados.

Se um app tiver várias contas, como Gmail ou Slack, as notificações da conta conectada não são enviadas somente quando o endereço ou espaço de trabalho na notificação corresponder exatamente à conta. Sem uma conexão, ou enquanto ela estiver com problemas, as notificações são enviadas. As notificações que já chegaram continuam lá.

As notificações de outros apps sempre são enviadas, incluindo WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, porque as conexões desses apps só leem parte do que eles notificam ou não conseguem identificar a conta a que uma notificação se refere. Pelo app OpenClaw, as notificações de WhatsApp, Telegram, Signal e Discord não são enviadas.

### Chamadas

O app da The Machine também pode enviar suas chamadas: recebidas, feitas, perdidas e recusadas, com o número e o país, se a pessoa que ligou ocultou o número, o nome do contato exibido no celular, o horário, a duração e o app usado para ligar, se não foi o app de telefone padrão.

As chamadas têm uma conexão própria, separada das notificações. No app, abra **Conexões**, toque em **Outras**, selecione chamadas do Android e toque em **Permitir acesso ao registro de chamadas**. O app explica o que será enviado e, em seguida, o Android pede acesso ao registro de chamadas. Se o celular enviar apenas chamadas, as notificações aparecem como desativadas, e sua Machine não pede que você as ative.

Primeiro, são enviadas as chamadas dos últimos 30 dias. Depois, as novas chamadas são enviadas em segundo plano. Elas aparecem na linha do tempo e são vinculadas às pessoas pelo número. Vão somente para sua Machine, nunca para a Network.

Para parar, desative o acesso ao registro de chamadas do app da The Machine nas configurações do Android ou remova o celular. As chamadas que já chegaram continuam lá.

## O que ela pode fazer

Nada no seu celular. Ela só lê notificações e, depois que você autorizar, suas chamadas.

## Conectar

1. Instale o app da The Machine pela Google Play e entre na sua conta.
2. No app, abra **Conexões**, toque em **Outras**, selecione notificações do Android e toque em **Permitir acesso às notificações**.
3. Ative a The Machine na tela de acesso às notificações do Android e volte ao app. A página mostrará Conectada.

As notificações chegam assim que são recebidas. Quando o celular estiver sem conexão, o app as guarda e envia mais tarde. O cartão tem o nome do modelo do celular e mostra Aguardando o celular até que ele envie algo pela primeira vez.

### Ou pelo app OpenClaw

Em uma Machine hospedada:

1. Instale o OpenClaw pela Google Play no celular.
2. No painel, abra **Conexões**, toque em **Outras**, selecione notificações do Android, toque em **Use o app OpenClaw no lugar** e, em seguida, em **Mostrar um código de configuração**.
3. No app OpenClaw, adicione um Gateway e escaneie o código. Volte ao painel e toque em **Aprovar**.
4. Permita o acesso às notificações quando o app pedir. Depois, ative Encaminhar eventos de notificação nas configurações do app para que as notificações cheguem assim que forem recebidas, e não apenas durante a verificação a cada 10 minutos.

No seu próprio computador, pareie o celular no app OpenClaw e execute `assistant connect android`.

## Remover um celular

No painel, abra **Conexões**, selecione Android e toque em **Remover** ao lado do celular. Ele para de enviar na hora, e também são removidos os dados que enviou e que ainda não foram lidos. O que já chegou continua lá.

## Celular desconectado

Abra o app da The Machine no celular. Se o cartão indicar que o acesso às notificações está desativado, toque novamente em **Permitir acesso às notificações** no app.

Se o celular estiver pareado pelo app OpenClaw, abra esse app no celular. Um celular novo precisa ser pareado primeiro:

- Em uma Machine hospedada: toque em **Mostrar um código de configuração** e escaneie o código no app OpenClaw, como explicado em Conectar.
- No seu próprio computador: execute `openclaw qr` no terminal e escaneie o código no app OpenClaw.

## Remover a conexão

- No painel, abra **Conexões**, selecione Android, toque em **Detalhes** e depois em **Desconectar**. Todos os celulares param de enviar.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do celular na página de configuração.

## Remover no celular

Desative o acesso às notificações do app da The Machine nas configurações do Android, desative-o para o app OpenClaw ou desemparelhe o celular no app OpenClaw. Para chamadas, desative o acesso ao registro de chamadas do app da The Machine.
