---
title: Notificações do Android
area: connections
summary: Notificações e chamadas do seu celular Android, pelo app da The Machine. Ela só lê essas informações.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 36c16ea3e1e8db54
---
## O que ela lê

As notificações do seu celular Android, pelo app da The Machine. Códigos de uso único não são incluídos, nem notificações contínuas, como as de música. O mesmo vale para notificações de novos e-mails e de chat de um app que sua Machine já lê pela própria conexão, como Gmail, Slack ou Signal, enquanto essa conexão estiver funcionando. Chamadas, lembretes e eventos desses apps ainda são recebidos.

Se um app tiver várias contas, como Gmail ou Slack, só as notificações da conta conectada ficam de fora, quando a linha da conta na notificação corresponde exatamente ao endereço ou espaço de trabalho dessa conta. Sem uma conexão, ou enquanto ela tiver algum problema, essas notificações são recebidas. As notificações que já chegaram continuam disponíveis.

As mensagens no chat com o bot próprio da sua Machine no Telegram são notificações da própria Machine. Elas são mantidas, mas nunca são lidas como tarefas nem exibidas como origem de uma tarefa.

As notificações de outros apps sempre são recebidas, incluindo WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, porque as conexões desses apps só leem parte do que eles notificam ou não conseguem identificar a conta a que uma notificação se refere. Pelo app OpenClaw, as notificações de WhatsApp, Telegram, Signal e Discord ficam de fora.

As pessoas que escrevem para você pelo Messenger, Instagram ou por mensagem de texto também entram no seu Graph, mesmo quando só aparecem no celular. Um nome completo que corresponde a uma única pessoa que você conhece é associado a ela. Caso contrário, o chat fica separado, mas você pode mesclá-lo. Se duas pessoas que você conhece tiverem esse nome, o chat não será associado a nenhuma delas. Um primeiro nome, um nome de usuário ou uma mensagem de alguém novo não é associado a ninguém.

Suas próprias respostas nesses apps não aparecem em uma notificação, então sua Machine nunca diz que você não respondeu por lá.

Novas notificações de mensagens do LinkedIn, X, Teams e Intercom podem pedir à sua Machine que confira o app conectado antes. Quando ela consegue associar uma prévia a um chat do LinkedIn, X ou Teams, ela a mostra na [Caixa de entrada](inbox.md) até a mensagem completa chegar.

### Chamadas

O app da The Machine também pode receber suas chamadas: recebidas, feitas, perdidas e recusadas. Ele registra o número e o país, se a pessoa que ligou ocultou o número, o nome do contato exibido pelo celular, o horário, a duração e o app usado para ligar, caso não seja o próprio app de telefone.

As chamadas têm uma conexão própria, separada das notificações. No app, abra **Conexões**, depois **Outras**, escolha as chamadas do Android e toque em **Permitir acesso ao registro de chamadas**. O app explica o que será compartilhado e, em seguida, o Android pede acesso ao registro de chamadas. Se um celular enviar apenas chamadas, as notificações aparecerão como desativadas, e sua Machine não pedirá que você as ative.

Primeiro são recebidas as chamadas dos últimos 30 dias. Depois, as novas chamadas são recebidas em segundo plano. Elas aparecem na linha do tempo e são associadas às pessoas pelo número. São enviadas apenas para sua Machine, nunca para a Network.

As chamadas aparecem no cartão do seu celular em **Conexões**, separadas das notificações. O status das chamadas do Android mostra Conectado, junto com o nome do celular, enquanto ele estiver enviando chamadas. **Abrir o cartão** abre esse cartão. Se você desativar o acesso ao registro de chamadas, o status deixará de mostrar Conectado quando o celular se conectar novamente.

Para parar, desative o acesso ao registro de chamadas do app da The Machine nas configurações do Android ou remova o celular. As chamadas que já chegaram continuam disponíveis.

## O que ela pode fazer

Nada no seu celular. Ela só lê notificações e, depois que você autorizar, suas chamadas.

## Conectar

1. Instale o app da The Machine pelo Google Play e entre na sua conta.
2. No app, abra **Conexões**, depois **Outras**, escolha as notificações do Android e toque em **Permitir acesso às notificações**.
3. Ative a The Machine na tela de acesso às notificações do Android e volte ao app. A página mostrará Conectado.

As notificações serão recebidas assim que chegarem. Se o celular estiver offline, o app as mantém e envia depois. O cartão recebe o nome do modelo do celular e mostra Aguardando o celular até o primeiro envio.

Se você tiver um relógio Wear OS pareado com o mesmo celular Android, instale o The Machine também no relógio para usar a captura de voz, suas tarefas e as anotações de reuniões. Veja [App de relógio para Wear OS](wear-os.md).

### Ou pelo app OpenClaw

Em uma Machine hospedada:

1. Instale o OpenClaw pelo Google Play no celular.
2. No painel, abra **Conexões**, depois **Outras**, escolha as notificações do Android, toque em **Use o app OpenClaw no lugar** e depois em **Mostrar um código de configuração**.
3. No app OpenClaw, adicione um Gateway e leia o código. Volte ao painel e toque em **Aprovar**.
4. Quando o app pedir, permita o acesso às notificações. Depois, ative Encaminhar eventos de notificação nas configurações do app para que as notificações sejam recebidas assim que chegarem, e não apenas na verificação feita a cada 10 minutos.

No seu próprio computador, pareie o celular no app OpenClaw e execute `assistant connect android`.

## Remover um celular

No painel: abra **Conexões**, depois Android, e toque em **Remover** ao lado do celular. Ele para de enviar imediatamente, e o que enviou e ainda não foi lido também é removido. O que já foi recebido continua disponível. Para conectá-lo novamente, abra **Notificações do Android** em **Adicionar outro** no app da The Machine no celular. Enquanto a página mostrar **Aguardando o celular**, tocar em **Tentar de novo** configura tudo novamente.

## Celular desconectado

Abra o app da The Machine no celular. O cartão mostra **Aguardando o celular** até ele se conectar, geralmente em alguns minutos. Se o cartão disser que o acesso às notificações está desativado, toque novamente em **Permitir acesso às notificações** no app.

Para um celular pareado pelo app OpenClaw, abra o app OpenClaw nele. Um celular novo precisa ser pareado primeiro:

- Em uma Machine hospedada: toque em **Mostrar um código de configuração** e leia o código no app OpenClaw, como em Conectar.
- No seu próprio computador: execute `openclaw qr` em um terminal e leia o código no app OpenClaw.

## Desconectar

- No painel: abra **Conexões**, depois Android, toque em **Detalhes** e em **Desconectar**. Todos os celulares param de enviar.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do celular na página de configuração.

## Remover no celular

Desative o acesso às notificações do app da The Machine nas configurações do Android, ou do app OpenClaw, ou desfaça o pareamento do celular no app OpenClaw. Para chamadas, desative o acesso ao registro de chamadas do app da The Machine.
