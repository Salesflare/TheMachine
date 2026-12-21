---
title: Notificações do Android
area: connections
summary: As notificações e ligações do seu celular Android, pelo app da The Machine. Ela só lê.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 760428889144c288
---
## O que ela lê

As notificações do seu celular Android, pelo app da The Machine. Códigos de uso único ficam de fora, assim como notificações contínuas, como as de música. Notificações de novos e-mails e chats de um app que sua Machine já lê pela própria conexão, como Gmail, Slack ou Signal, também ficam de fora enquanto essa conexão estiver funcionando. Ligações, lembretes e eventos desses apps continuam chegando.

Para um app com várias contas, como Gmail ou Slack, só ficam de fora as notificações da conta conectada, quando a linha da conta na notificação corresponde exatamente ao endereço ou espaço de trabalho dessa conta. Sem uma conexão, ou enquanto ela estiver com algum problema, essas notificações chegam. As que já chegaram continuam lá.

Notificações de outros apps sempre chegam, incluindo WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, porque as conexões desses apps leem apenas parte do que eles notificam ou não conseguem identificar a conta relacionada à notificação. Pelo app OpenClaw, notificações do WhatsApp, Telegram, Signal e Discord ficam de fora.

Notificações de novas mensagens do LinkedIn, X, Teams e Intercom podem pedir à sua Machine que verifique o app conectado antes. Quando ela consegue associar uma prévia a um chat do LinkedIn, X ou Teams, mostra a prévia na [Caixa de entrada](inbox.md) até a mensagem completa chegar.

### Ligações

O app da The Machine também pode receber suas ligações: recebidas, feitas, perdidas e recusadas, com o número e o país, se a pessoa que ligou ocultou o número, o nome do contato exibido pelo celular, o horário, a duração e o app de chamadas, se não for o próprio app do celular.

As ligações têm uma conexão própria, separada das notificações: no app, abra **Conexões**, depois **Outras**, escolha ligações do Android e toque em **Permitir acesso ao registro de chamadas**. O app informa o que será enviado e para onde. Em seguida, o Android pede acesso ao registro de chamadas. Um celular que envia apenas as ligações mostra as notificações como desativadas, e sua Machine não pede para ativá-las.

Primeiro chegam as ligações dos últimos 30 dias; depois, as novas ligações chegam em segundo plano. Elas aparecem na linha do tempo e são associadas às pessoas pelo número. Vão apenas para sua Machine, nunca para a Network.

As ligações aparecem no cartão do celular em **Conexões**, separadas das notificações. A opção de ligações do Android mostra Conectado, com o nome do celular, enquanto ele envia as ligações. **Abrir o cartão** abre esse cartão. Se você desativar o acesso ao registro de chamadas, a indicação Conectado deixa de aparecer quando o celular se conectar novamente.

Para parar, desative o acesso ao registro de chamadas do app da The Machine nas configurações do Android ou remova o celular. As ligações que já chegaram continuam lá.

## O que ela pode fazer

Nada no seu celular. Ela só lê as notificações e, quando você autoriza, suas ligações.

## Conectar

1. Instale o app da The Machine pelo Google Play e entre na sua conta.
2. No app, abra **Conexões**, depois **Outras**, escolha notificações do Android e toque em **Permitir acesso às notificações**.
3. Ative a The Machine na tela de acesso às notificações do Android e volte ao app. A página mostrará Conectado.

As notificações chegam assim que são recebidas. Quando o celular está offline, o app as guarda e envia depois. O cartão recebe o nome do modelo do celular e mostra **Aguardando o celular** até que ele envie algo pela primeira vez.

Se um relógio Wear OS estiver pareado com o mesmo celular Android, instale também a The Machine no relógio para capturar voz, acessar suas tarefas e fazer anotações de reuniões. Veja [App da The Machine para relógios Wear OS](wear-os.md).

### Ou pelo app OpenClaw

Em uma Machine hospedada:

1. Instale o OpenClaw pelo Google Play no celular.
2. No painel, abra **Conexões**, depois **Outras**, escolha notificações do Android, toque em **Use o app OpenClaw no lugar** e depois em **Mostrar um código de configuração**.
3. No app OpenClaw, adicione um Gateway e escaneie o código. Volte ao painel e toque em **Aprovar**.
4. Permita o acesso às notificações quando o app pedir. Depois, ative Encaminhar eventos de notificação nas configurações do app para que as notificações cheguem assim que forem recebidas, e não apenas na verificação a cada 10 minutos.

No seu próprio computador, pareie o celular pelo app OpenClaw e execute `assistant connect android`.

## Remover um celular

No painel: abra **Conexões**, depois Android, e toque em **Remover** ao lado do celular. Ele para de enviar na hora, e o que enviou e ainda não foi lido também é removido. O que já chegou continua lá. Para conectar de novo, abra **Notificações do Android** em **Adicionar outro** no app da The Machine no celular. Enquanto a página mostrar **Aguardando o celular**, **Tentar de novo** configura tudo novamente.

## Celular não conectado

Abra o app da The Machine no celular. Se o cartão indicar que o acesso às notificações está desativado, toque novamente em **Permitir acesso às notificações** no app.

Se o celular estiver pareado pelo app OpenClaw, abra esse app nele. Um celular novo precisa ser pareado primeiro:

- Em uma Machine hospedada: toque em **Mostrar um código de configuração** e escaneie o código no app OpenClaw, como na seção Conectar.
- No seu próprio computador: execute `openclaw qr` em um terminal e escaneie o código no app OpenClaw.

## Remover a conexão

- No painel: abra **Conexões**, depois Android, **Detalhes** e **Desconectar**. Todos os celulares param de enviar.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do celular na página de configuração.

## Remover no celular

Desative o acesso às notificações do app da The Machine nas configurações do Android, ou do app OpenClaw, ou desfaça o pareamento do celular no app OpenClaw. Para as ligações, desative o acesso ao registro de chamadas do app da The Machine.
