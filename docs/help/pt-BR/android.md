---
title: Notificações do Android
area: connections
summary: As notificações e chamadas do seu celular Android, pelo app da The Machine. O app só lê essas informações.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 8eac8c361d85eb41
---
## O que o app lê

As notificações do seu celular Android, pelo app da The Machine. Códigos de uso único não são enviados, nem notificações persistentes, como as de música. O mesmo vale para notificações de novos e-mails e mensagens de chat de um app que sua Machine já lê pela própria conexão, como Gmail, Slack ou Signal, enquanto essa conexão estiver funcionando. Chamadas, lembretes e eventos desses apps ainda são enviados.

Se um app tem várias contas, como Gmail ou Slack, só as notificações da conta conectada não são enviadas, desde que o campo da conta na notificação corresponda exatamente ao endereço ou espaço de trabalho dessa conta. Sem conexão, ou enquanto ela tiver algum problema, as notificações são enviadas. As notificações que já chegaram continuam na sua Machine.

Notificações de outros apps sempre são enviadas, incluindo WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, porque as conexões com esses apps leem apenas parte do que eles notificam ou não conseguem identificar a conta a que a notificação se refere. Pelo app OpenClaw, as notificações de WhatsApp, Telegram, Signal e Discord não são enviadas.

### Chamadas

O app da The Machine também pode receber suas chamadas: recebidas, feitas, perdidas e recusadas. Ele registra o número e o país, se a pessoa ocultou o número, o nome do contato exibido pelo celular, o horário, a duração e o app usado para ligar, se não for o app de telefone do próprio celular.

As chamadas têm uma conexão própria, separada das notificações. No app, abra **Conexões**, depois **Outras**, selecione as chamadas do Android e toque em **Permitir acesso ao registro de chamadas**. O app explica para onde as informações vão. Em seguida, o Android pede acesso ao registro de chamadas. Se o celular enviar apenas chamadas, as notificações aparecem como desativadas, e sua Machine não pede para ativá-las.

Primeiro, são enviadas as chamadas dos últimos 30 dias. Depois, as novas chamadas são enviadas em segundo plano. Elas aparecem na linha do tempo e são vinculadas às pessoas pelo número. Só vão para sua Machine, nunca para a Network.

As chamadas aparecem no cartão do celular em **Conexões**, separadas das notificações. Enquanto o celular enviar chamadas, a opção de chamadas do Android mostrará o status Conectado e o nome do celular. **Abrir o cartão** abre esse cartão. Se você desativar o acesso ao registro de chamadas, o status deixará de mostrar Conectado na próxima vez que o celular se conectar.

Para parar, desative o acesso ao registro de chamadas do app da The Machine nas configurações do Android ou remova o celular. As chamadas que já chegaram continuam na sua Machine.

## O que o app pode fazer

Nada no seu celular. Ele só lê notificações e, depois que você autorizar, suas chamadas.

## Conectar

1. Instale o app da The Machine pelo Google Play e entre na sua conta.
2. No app, abra **Conexões**, depois **Outras**, selecione as notificações do Android e toque em **Permitir acesso às notificações**.
3. Ative The Machine na tela de acesso às notificações do Android e volte ao app. A página mostrará o status Conectado.

As notificações serão enviadas assim que chegarem. Se o celular estiver offline, o app as guarda e envia depois. O cartão tem o nome do modelo do celular e mostra **Aguardando o celular** até que ele envie as primeiras informações.

Se você tiver um relógio Wear OS pareado com o mesmo celular Android, instale The Machine também no relógio para capturar voz, consultar suas tarefas e registrar notas de reuniões. Consulte [Aplicativo para relógios Wear OS](wear-os.md).

### Ou pelo app OpenClaw

Em uma Machine hospedada:

1. Instale o OpenClaw pelo Google Play no celular.
2. No painel, abra **Conexões**, depois **Outras**, selecione as notificações do Android, toque em **Use o app OpenClaw no lugar** e depois em **Mostrar um código de configuração**.
3. No app OpenClaw, adicione um Gateway e escaneie o código. Volte ao painel e toque em **Aprovar**.
4. Quando o app pedir, permita o acesso às notificações. Depois, ative Forward Notification Events nas configurações do app para que as notificações sejam enviadas assim que chegarem, e não apenas na verificação a cada 10 minutos.

No seu próprio computador, pareie o celular no app OpenClaw e depois execute `assistant connect android`.

## Remover um celular

No painel: abra **Conexões**, depois Android e toque em **Remover** ao lado do celular. Ele para de enviar na hora, e as informações que enviou, mas que ainda não foram lidas, também são removidas. O que já chegou continua na sua Machine. Para conectar de novo, abra **Notificações do Android** em **Adicionar outro** no app da The Machine no celular. Enquanto a página mostrar **Aguardando o celular**, toque em **Tentar de novo** para configurar tudo novamente.

## Celular desconectado

Abra o app da The Machine no celular. Se o cartão disser que o acesso às notificações está desativado, toque em **Permitir acesso às notificações** no app novamente.

Se o celular estiver pareado pelo app OpenClaw, abra esse app nele. Um celular novo precisa ser pareado primeiro:

- Em uma Machine hospedada: toque em **Mostrar um código de configuração** e escaneie o código no app OpenClaw, como explicado em Conectar.
- No seu próprio computador: execute `openclaw qr` no terminal e depois escaneie o código no app OpenClaw.

## Remover a conexão

- No painel: abra **Conexões**, depois Android e **Detalhes**, e toque em **Desconectar**. Todos os celulares vão parar de enviar.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do celular na página de configuração.

## Remover no celular

Desative o acesso às notificações do app da The Machine nas configurações do Android, desative o acesso do app OpenClaw ou desemparelhe o celular no app OpenClaw. Para chamadas, desative o acesso ao registro de chamadas do app da The Machine.
