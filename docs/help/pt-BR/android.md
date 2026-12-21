---
title: Notificações do Android
area: connections
summary: As notificações e chamadas do seu celular Android, pelo app da The Machine. Ele só lê.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 0f4453c2579c9e1d
---
## O que ela lê

As notificações do seu celular Android, pelo app da The Machine. Códigos de uso único não são enviados, nem notificações contínuas, como as de música. O mesmo vale para notificações de novos e-mails e chats de um app que sua Machine já lê pela própria conexão, como Gmail, Slack ou Signal, enquanto essa conexão estiver funcionando. Chamadas, lembretes e eventos desses apps ainda são enviados.

Se um app tiver várias contas, como Gmail ou Slack, as notificações da conta conectada não são enviadas somente quando a linha da conta na notificação corresponde exatamente ao endereço ou espaço de trabalho dessa conta. Sem uma conexão, ou se ela estiver com algum problema, as notificações são enviadas. As notificações que já chegaram permanecem.

As notificações de outros apps sempre são enviadas, incluindo WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, porque as conexões desses apps leem apenas parte do que eles notificam ou não conseguem identificar a conta a que uma notificação se refere. Pelo app OpenClaw, as notificações de WhatsApp, Telegram, Signal e Discord não são enviadas.

Notificações de novas mensagens do LinkedIn, X, Teams e Intercom podem pedir para sua Machine verificar o app conectado antes. Quando ela consegue associar uma prévia a um chat do LinkedIn, X ou Teams, ela aparece na [Caixa de entrada](inbox.md) até a mensagem completa chegar.

### Chamadas

O app da The Machine também pode receber suas chamadas: recebidas, feitas, perdidas e recusadas, com o número e o país, se a pessoa que ligou ocultou o número, o nome do contato exibido pelo celular, o horário, a duração e o app usado para ligar, se não for o app de telefone do próprio celular.

As chamadas têm uma conexão própria, separada das notificações: no app, abra **Conexões**, depois **Outras**, selecione as chamadas do Android e toque em **Permitir acesso ao registro de chamadas**. O app explica o que será enviado e, em seguida, o Android pede acesso ao registro de chamadas. Um celular que envia apenas chamadas mostra as notificações como desativadas, e sua Machine não pede para ativá-las.

As chamadas dos últimos 30 dias são enviadas primeiro. Depois, as novas chamadas são enviadas em segundo plano. Elas aparecem na linha do tempo e são vinculadas às pessoas pelo número. São enviadas apenas para sua Machine, nunca para a Network.

As chamadas aparecem no cartão do celular em **Conexões**, separadas das notificações. A conexão de chamadas do Android aparece como Conectada, com o nome do celular, enquanto ele estiver enviando chamadas. **Abrir o cartão** abre esse cartão. Se você desativar o acesso ao registro de chamadas, a conexão deixa de aparecer como Conectada quando o celular se conectar novamente.

Para parar, desative o acesso ao registro de chamadas do app da The Machine nas configurações do Android ou remova o celular. As chamadas que já chegaram permanecem.

## O que ela pode fazer

Nada no seu celular. Ela só lê notificações e, depois que você autorizar, suas chamadas.

## Conectar

1. Instale o app da The Machine pela Google Play e entre na sua conta.
2. No app, abra **Conexões**, depois **Outras**, selecione as notificações do Android e toque em **Permitir acesso às notificações**.
3. Ative a The Machine na tela de acesso às notificações do Android e volte ao app. A página mostrará Conectada.

As notificações serão enviadas assim que chegarem. Se o celular estiver sem conexão, o app as guarda e envia depois. O cartão recebe o nome do modelo do celular e mostra **Aguardando o celular** até ele enviar algo pela primeira vez.

Se você tiver um relógio Wear OS pareado com o mesmo celular Android, instale o The Machine também no relógio para capturar voz, acessar suas tarefas e fazer anotações de reuniões. Consulte o [App da The Machine para relógios Wear OS](wear-os.md).

### Ou pelo app OpenClaw

Em uma Machine hospedada:

1. Instale o OpenClaw pela Google Play no celular.
2. No painel, abra **Conexões**, depois **Outras**, selecione as notificações do Android, toque em **Use o app OpenClaw no lugar** e depois em **Mostrar um código de configuração**.
3. No app OpenClaw, adicione um Gateway e escaneie o código. Volte ao painel e toque em **Aprovar**.
4. Permita o acesso às notificações quando o app pedir. Depois, ative Forward Notification Events nas configurações do app para que as notificações sejam enviadas assim que chegarem, e não apenas na verificação feita a cada 10 minutos.

No seu próprio computador, pareie o celular no app OpenClaw e execute `assistant connect android`.

## Remover um celular

No painel: abra **Conexões**, selecione Android e toque em **Remover** ao lado do celular. Ele para de enviar imediatamente, e as notificações que enviou mas que ainda não foram lidas também são removidas. O que já chegou permanece. Para conectá-lo novamente, abra **Notificações do Android** em **Adicionar outro** no app da The Machine no celular. Enquanto a página mostrar **Aguardando o celular**, toque em **Tentar de novo** para configurar tudo novamente.

## Celular não conectado

Abra o app da The Machine no celular. Se o cartão indicar que o acesso às notificações está desativado, toque novamente em **Permitir acesso às notificações** no app.

Celular pareado pelo app OpenClaw: abra o app OpenClaw nele. Um celular novo precisa ser pareado primeiro:

- Em uma Machine hospedada: toque em **Mostrar um código de configuração** e escaneie o código no app OpenClaw, como em Conectar.
- No seu próprio computador: execute `openclaw qr` em um terminal e escaneie o código no app OpenClaw.

## Desconectar

- No painel: abra **Conexões**, selecione Android, toque em **Detalhes** e depois em **Desconectar**. Todos os celulares param de enviar.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do celular na página de configuração.

## Remover no celular

Desative o acesso às notificações do app da The Machine nas configurações do Android, ou do app OpenClaw, ou desfaça o pareamento do celular no app OpenClaw. Para chamadas, desative o acesso ao registro de chamadas do app da The Machine.
