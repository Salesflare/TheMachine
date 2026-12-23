---
title: Notificações do Android
area: connections
summary: As notificações e chamadas do seu celular Android, pelo app da The Machine. O app só lê.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: b9149214f3273260
---
## O que ela lê

As notificações do seu celular Android, pelo app da The Machine. Códigos de uso único ficam de fora, assim como notificações contínuas, como as de música. Novos e-mails e notificações de chat de apps que sua Machine já lê pela própria conexão também ficam de fora, como Gmail, Slack ou Signal, enquanto essa conexão estiver funcionando. Chamadas, lembretes e eventos desses apps continuam chegando.

Se um app tiver várias contas, como Gmail ou Slack, só ficam de fora as notificações da conta conectada, e apenas quando a linha da conta na notificação corresponder exatamente ao endereço ou espaço de trabalho dessa conta. Sem uma conexão, ou enquanto ela estiver com problemas, as notificações chegam. As que já chegaram continuam lá.

As mensagens no chat com o próprio bot do Telegram da sua Machine são notificações próprias. Elas são mantidas, mas nunca são lidas para identificar tarefas nem exibidas como origem de uma tarefa.

As notificações de outros apps sempre chegam, incluindo WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, porque as conexões desses apps leem apenas parte do que eles notificam ou não conseguem identificar a conta a que uma notificação se refere. Pelo app OpenClaw, as notificações de WhatsApp, Telegram, Signal e Discord ficam de fora.

Novas notificações de mensagem do LinkedIn, X, Teams e Intercom podem pedir para sua Machine verificar o app conectado antes. Quando ela consegue associar uma prévia a um chat do LinkedIn, X ou Teams, ela mostra a prévia na [Caixa de entrada](inbox.md) até a mensagem completa chegar.

### Chamadas

O app da The Machine também pode receber suas chamadas: recebidas, feitas, perdidas e recusadas, com o número e o país, se a pessoa ocultou o número, o nome do contato exibido pelo celular, o horário, a duração e o app usado para ligar, se não for o próprio app de telefone.

As chamadas têm uma conexão própria, separada das notificações. No app, abra **Conexões**, depois **Outras**, escolha as chamadas do Android e toque em **Permitir acesso ao registro de chamadas**. O app explica o que será enviado e, em seguida, o Android pede acesso ao registro de chamadas. Um celular que envia apenas chamadas mostra as notificações como desativadas, e sua Machine não pede para ativá-las.

As chamadas dos últimos 30 dias chegam primeiro. Depois, as novas chamadas são enviadas em segundo plano. Elas aparecem na linha do tempo e são associadas às pessoas pelo número. São enviadas apenas para sua Machine, nunca para a Network.

As chamadas aparecem no cartão do celular em **Conexões**, separadas das notificações. A conexão de chamadas do Android mostra Conectado, junto com o nome do celular, enquanto ele envia as chamadas. **Abrir o cartão** abre esse cartão. Se você desativar o acesso ao registro de chamadas, a conexão deixará de mostrar Conectado na próxima vez que o celular se conectar.

Para interromper o envio, desative o acesso ao registro de chamadas do app da The Machine nas configurações do Android ou remova o celular. As chamadas que já chegaram continuam lá.

## O que ela pode fazer

Nada no seu celular. Ela só lê as notificações e, depois que você autorizar, suas chamadas.

## Conectar

1. Instale o app da The Machine pelo Google Play e entre na sua conta.
2. No app, abra **Conexões**, depois **Outras**, escolha notificações do Android e toque em **Permitir acesso às notificações**.
3. Ative a The Machine na tela de acesso às notificações do Android e volte ao app. A página mostrará Conectado.

As notificações começam a chegar assim que aparecem. Se o celular estiver off-line, o app as guarda e envia depois. O cartão usa o modelo do celular como nome e mostra Aguardando o celular até o primeiro envio.

Se você tiver um relógio Wear OS pareado com o mesmo celular Android, instale The Machine também no relógio para gravar mensagens de voz, acessar suas tarefas e registrar notas de reunião. Veja [App da The Machine para Wear OS](wear-os.md).

### Ou pelo app OpenClaw

Em uma Machine hospedada:

1. Instale OpenClaw pelo Google Play no celular.
2. No painel, abra **Conexões**, depois **Outras**, escolha notificações do Android, toque em **Use o app OpenClaw no lugar** e depois em **Mostrar um código de configuração**.
3. No app OpenClaw, adicione um Gateway e leia o código. De volta ao painel, toque em **Aprovar**.
4. Permita o acesso às notificações quando o app pedir. Depois, ative Encaminhar eventos de notificação nas configurações do app para que as notificações cheguem assim que aparecerem, e não apenas na verificação feita a cada 10 minutos.

No seu próprio computador, pareie o celular no app OpenClaw e execute `assistant connect android`.

## Remover um celular

No painel: abra **Conexões**, depois Android, e toque em **Remover** ao lado do celular. O envio é interrompido na hora, e o que já foi enviado, mas ainda não foi lido, também é removido. O que já chegou continua lá. Para conectar o celular de novo, abra **Notificações do Android** em **Adicionar outro** no app da The Machine no celular. Enquanto a página mostrar **Aguardando o celular**, tocar em **Tentar de novo** configura tudo novamente.

## Celular não conectado

Abra o app da The Machine no celular. O cartão mostra **Aguardando o celular** até ele se conectar, geralmente em poucos minutos. Se o cartão indicar que o acesso às notificações está desativado, toque novamente em **Permitir acesso às notificações** no app.

Se o celular estiver pareado pelo app OpenClaw, abra o app OpenClaw nele. Um celular novo precisa ser pareado primeiro:

- Em uma Machine hospedada: toque em **Mostrar um código de configuração** e leia o código no app OpenClaw, como explicado em Conectar.
- No seu próprio computador: execute `openclaw qr` em um terminal e leia o código no app OpenClaw.

## Remover a conexão

- No painel: abra **Conexões**, depois Android, toque em **Detalhes** e em **Desconectar**. Todos os celulares deixam de enviar dados.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do celular na página de configuração.

## Remover no celular

Desative o acesso às notificações do app da The Machine nas configurações do Android ou do app OpenClaw, ou despareie o celular no app OpenClaw. Para chamadas, desative o acesso ao registro de chamadas do app da The Machine.
