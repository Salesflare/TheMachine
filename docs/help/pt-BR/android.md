---
title: Notificações do Android
area: connections
summary: Notificações e chamadas do seu celular Android, pelo app da The Machine. Ele só lê.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 55399c81b63599d0
---
## O que ela lê

As notificações do seu celular Android, pelo app da The Machine. Códigos de uso único ficam de fora, assim como notificações contínuas, como as de música. Novos e-mails e notificações de chat de um app que sua Machine já lê pela própria conexão também ficam de fora, como Gmail, Slack ou Signal, enquanto essa conexão estiver funcionando. Chamadas, lembretes e eventos desses apps continuam chegando.

Em apps com várias contas, como Gmail ou Slack, só ficam de fora as notificações da conta conectada, quando o campo da conta na notificação corresponde exatamente ao endereço ou espaço de trabalho dessa conta. Sem uma conexão, ou enquanto ela estiver com problemas, as notificações chegam. As que já chegaram continuam disponíveis.

As notificações de outros apps sempre chegam, incluindo WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, porque as conexões desses apps leem apenas parte do que eles notificam ou não conseguem identificar a conta a que uma notificação se refere. Pelo app OpenClaw, as notificações de WhatsApp, Telegram, Signal e Discord ficam de fora.

### Chamadas

O app da The Machine também pode receber suas chamadas: recebidas, feitas, perdidas e recusadas, com o número e o país, se a pessoa ocultou o número, o nome do contato exibido pelo celular, o horário, a duração e o app usado para ligar, se não for o app Telefone. Depois de permitir o acesso às notificações, o app pergunta uma vez, e o Android pede acesso ao registro de chamadas.

Primeiro, são importadas as chamadas dos últimos 30 dias. Depois, as novas chamadas chegam em segundo plano. Elas aparecem na linha do tempo e são vinculadas às pessoas pelo número. As chamadas vão apenas para sua Machine, nunca para a Network.

Para parar, desative o acesso ao registro de chamadas do app da The Machine nas configurações do Android ou remova o celular. As chamadas que já chegaram continuam disponíveis.

## O que ela pode fazer

Nada no seu celular. Ela só lê as notificações e, quando você autoriza, suas chamadas.

## Conectar

1. Instale o app da The Machine pelo Google Play e entre na sua conta.
2. No app, abra **Conexões**, depois **Outras**, escolha Notificações do Android e toque em **Permitir acesso às notificações**.
3. Ative The Machine na tela de acesso às notificações do Android e volte ao app.

As notificações começam a chegar assim que aparecem. Se o celular estiver sem conexão, o app guarda as notificações e as envia mais tarde.

### Ou pelo app OpenClaw

Em uma Machine hospedada:

1. Instale o OpenClaw pelo Google Play no celular.
2. No painel, abra **Conexões**, depois **Outras**, escolha Notificações do Android, toque em **Use o app OpenClaw no lugar** e depois em **Mostrar um código de configuração**.
3. No app OpenClaw, adicione um Gateway e escaneie o código. Volte ao painel e toque em **Aprovar**.
4. Quando o app pedir, permita o acesso às notificações. Depois, ative Forward Notification Events nas configurações do app, para que as notificações cheguem assim que aparecerem, e não apenas durante a verificação a cada 10 minutos.

No seu próprio computador, pareie o celular no app OpenClaw e execute `assistant connect android`.

## Remover um celular

No painel: abra **Conexões**, depois Android e toque em **Remover** ao lado do celular. O envio é interrompido na hora, e o que já foi enviado, mas ainda não foi lido, também é removido. O que já chegou continua disponível.

## Celular desconectado

Abra o app da The Machine no celular. Se o cartão indicar que o acesso às notificações está desativado, toque novamente em **Permitir acesso às notificações** no app.

Se o celular estiver pareado pelo app OpenClaw, abra o app OpenClaw nele. Para parear um celular novo:

- Em uma Machine hospedada: toque em **Mostrar um código de configuração** e escaneie o código no app OpenClaw, como explicado em Conectar.
- No seu próprio computador: execute `openclaw qr` em um terminal e escaneie o código no app OpenClaw.

## Remover a conexão

- No painel: abra **Conexões**, depois Android, **Detalhes** e **Desconectar**. Todos os celulares param de enviar.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do celular na página de configuração.

## Remover no celular

Desative o acesso às notificações do app da The Machine nas configurações do Android, faça o mesmo para o app OpenClaw ou despareie o celular no app OpenClaw. Para chamadas, desative o acesso ao registro de chamadas do app da The Machine.
