---
title: Notificações do Android
area: connections
summary: As notificações e chamadas do seu celular Android, pelo app da The Machine. Ele só lê.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 6bb4a35c4853bc5d
---
## O que ela lê

As notificações do seu celular Android, pelo app da The Machine. Códigos de uso único ficam de fora, assim como notificações contínuas, como as de música. Também ficam de fora as notificações de novos e-mails e chats de um app que sua Machine já lê pela própria conexão, como Gmail, Slack ou Signal, enquanto essa conexão estiver funcionando. Chamadas, lembretes e eventos desses apps continuam chegando.

Se um app tiver várias contas, como Gmail ou Slack, só ficam de fora as notificações da conta conectada quando a linha da conta na notificação corresponder exatamente ao endereço ou espaço de trabalho dessa conta. Sem uma conexão ou enquanto ela tiver algum problema, as notificações chegam. As que já chegaram continuam na sua Machine.

As notificações de outros apps sempre chegam, inclusive as do WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, porque as conexões desses apps leem só parte do que eles notificam ou não conseguem identificar a conta a que uma notificação se refere. Pelo app OpenClaw, as notificações do WhatsApp, Telegram, Signal e Discord ficam de fora.

### Chamadas

O app da The Machine também pode receber suas chamadas: recebidas, realizadas, perdidas e recusadas, com o número e o país, se a pessoa que ligou ocultou o número, o nome do contato exibido pelo celular, o horário, a duração e o app usado para ligar, se não for o app de telefone do próprio celular.

As chamadas têm uma conexão própria, separada das notificações. No app, abra **Conexões**, depois **Outras**, escolha chamadas do Android e toque em **Permitir acesso ao registro de chamadas**. O app explica para onde vão os dados e, em seguida, o Android pede acesso ao registro de chamadas. Em um celular que envia apenas chamadas, as notificações aparecem como desativadas, e sua Machine não pede para ativá-las.

Primeiro chegam as chamadas dos últimos 30 dias. Depois, as novas chamadas chegam em segundo plano. Elas aparecem na linha do tempo e são associadas às pessoas pelo número. Vão somente para sua Machine, nunca para a Network.

As chamadas aparecem no cartão do celular em **Conexões**, separadas das notificações. Enquanto o celular enviar chamadas, a opção de chamadas do Android aparece como Conectada, com o nome do celular. **Abrir o cartão** abre esse cartão. Se você desativar o acesso ao registro de chamadas, o status deixará de aparecer como Conectado quando o celular se conectar da próxima vez.

Para parar, desative o acesso ao registro de chamadas do app da The Machine nas configurações do Android ou remova o celular. As chamadas que já chegaram continuam na sua Machine.

## O que ela pode fazer

Nada no seu celular. Ela só lê notificações e, depois que você autorizar, suas chamadas.

## Conectar

1. Instale o app da The Machine pelo Google Play e entre na sua conta.
2. No app, abra **Conexões**, depois **Outras**, escolha notificações do Android e toque em **Permitir acesso às notificações**.
3. Ative a The Machine na tela de acesso às notificações do Android e volte ao app. A página vai mostrar Conectada.

As notificações começam a chegar assim que aparecem. Quando o celular estiver offline, o app as guarda e envia depois. O cartão recebe o nome do modelo do celular e mostra Aguardando o celular até ele enviar algo pela primeira vez.

Se você tiver um relógio Wear OS pareado com o mesmo celular Android, instale The Machine também no relógio para capturar voz, ver suas principais tarefas e anotações de reuniões. Consulte [App de relógio para Wear OS](wear-os.md).

### Ou pelo app OpenClaw

Em uma Machine hospedada:

1. Instale OpenClaw no celular pelo Google Play.
2. No painel, abra **Conexões**, depois **Outras**, escolha notificações do Android, toque em **Use o app OpenClaw no lugar** e depois em **Mostrar um código de configuração**.
3. No app OpenClaw, adicione um Gateway e leia o código. Volte ao painel e toque em **Aprovar**.
4. Quando o app pedir, permita o acesso às notificações. Depois, ative Forward Notification Events nas configurações do app para que as notificações cheguem assim que aparecerem, e não apenas durante a verificação a cada 10 minutos.

No seu próprio computador, pareie o celular no app OpenClaw e execute `assistant connect android`.

## Remover um celular

No painel: abra **Conexões**, selecione Android e toque em **Remover** ao lado do celular. Ele para de enviar dados na hora, e os dados enviados que ainda não tinham sido lidos também são removidos. O que já chegou continua na sua Machine. Para conectar o celular novamente, abra **Notificações do Android** em **Adicionar outro** no app da The Machine no celular. Enquanto a página mostrar **Aguardando o celular**, toque em **Tentar de novo** para configurar tudo novamente.

## Celular desconectado

Abra o app da The Machine no celular. Se o cartão indicar que o acesso às notificações está desativado, toque novamente em **Permitir acesso às notificações** no app.

Se o celular estiver pareado pelo app OpenClaw, abra esse app no celular. Para parear um celular novo:

- Em uma Machine hospedada: toque em **Mostrar um código de configuração** e leia o código no app OpenClaw, como explicado em Conectar.
- No seu próprio computador: execute `openclaw qr` em um terminal e leia o código no app OpenClaw.

## Desconectar

- No painel: abra **Conexões**, selecione Android, toque em **Detalhes** e depois em **Desconectar**. Todos os celulares param de enviar dados.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do celular na página de configuração.

## Remover no celular

Desative o acesso às notificações do app da The Machine nas configurações do Android ou do app OpenClaw, ou desfaça o pareamento no app OpenClaw. Para chamadas, desative o acesso ao registro de chamadas do app da The Machine.
