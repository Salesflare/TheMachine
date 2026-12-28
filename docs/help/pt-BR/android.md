---
title: Notificações do Android
area: connections
summary: As notificações e chamadas do seu celular Android, pelo app da The Machine. Ele só lê.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: bda1a3e8b2a76951
---
## O que ela lê

As notificações do seu celular Android, pelo app da The Machine. Códigos de uso único não chegam, assim como notificações contínuas, como as de música. O mesmo vale para notificações de novos e-mails e chats de um app que sua Machine já lê pela própria conexão, como Gmail, Slack ou Signal, enquanto essa conexão estiver funcionando. Chamadas, lembretes e eventos desses apps continuam chegando.

Em apps com várias contas, como Gmail ou Slack, só deixam de chegar as notificações da conta conectada, quando a linha da conta na notificação corresponde exatamente ao endereço ou espaço de trabalho dessa conta. Sem uma conexão ou enquanto ela estiver com problemas, as notificações chegam. As que já chegaram continuam lá.

As mensagens no chat com o próprio bot do Telegram da sua Machine são notificações dela. Elas são mantidas, mas nunca são lidas para criar tarefas nem aparecem como origem de uma tarefa.

As notificações de outros apps sempre chegam, incluindo WhatsApp, Teams, LinkedIn, X, Salesflare e Google Agenda, porque as conexões desses apps leem apenas parte do que eles notificam ou não conseguem identificar a conta a que uma notificação se refere. Pelo app OpenClaw, as notificações de WhatsApp, Telegram, Signal e Discord não chegam.

Várias mensagens seguidas no mesmo chat chegam, até o limite das últimas 30 linhas, mesmo quando a notificação mostra apenas a mais recente.

As pessoas que escrevem para você pelo Messenger, Instagram ou mensagem de texto também entram no seu Graph, mesmo quando só aparecem no celular. Se o nome completo corresponder a uma única pessoa que você conhece, a conversa será vinculada a ela. Caso contrário, a conversa fica separada, mas você pode mesclá-la. Se duas pessoas que você conhece tiverem esse nome, a conversa não será vinculada a nenhuma delas. Um primeiro nome, um nome de usuário ou uma mensagem de alguém novo não será vinculado a ninguém.

Suas próprias respostas nesses apps não aparecem em uma notificação, então sua Machine nunca diz que você não respondeu por lá.

Notificações de novas mensagens do LinkedIn, X, Teams e Intercom podem pedir para sua Machine verificar o app conectado antes. Quando ela consegue associar uma prévia a uma conversa do LinkedIn, X ou Teams, ela a mostra na [Caixa de entrada](inbox.md) até a mensagem completa chegar.

### Chamadas

O app da The Machine também pode receber suas chamadas: recebidas, realizadas, perdidas e recusadas, com o número e o país, a indicação de que a pessoa ocultou o número, o nome do contato exibido no celular, o horário, a duração e o app usado para ligar, se não for o próprio app de telefone.

As chamadas têm uma conexão própria, separada das notificações. No app, abra **Conexões**, depois **Outras**, selecione as chamadas do Android e toque em **Permitir acesso ao registro de chamadas**. O app explica para onde cada dado vai e, em seguida, o Android pede acesso ao registro de chamadas. Em um celular que só envia chamadas, as notificações aparecem como desativadas, e sua Machine não pede para ativá-las.

As chamadas dos últimos 30 dias chegam primeiro. Depois, as novas chamadas são recebidas em segundo plano. Elas aparecem na linha do tempo e são vinculadas às pessoas pelo número. Vão apenas para sua Machine, nunca para a Network.

Cada chamada aparece uma única vez, inclusive depois que você reinstala o app, troca de celular ou conecta um segundo aparelho. Se uma chamada aparecer mais de uma vez na lista, ela é unificada automaticamente.

As chamadas aparecem no cartão do celular em **Conexões**, separadas das notificações. O status de Chamadas do Android aparece como Conectado, junto com o nome do celular, enquanto ele estiver enviando chamadas. **Abrir o cartão** abre esse cartão. Se você desativar o acesso ao registro de chamadas, o status deixa de aparecer como Conectado assim que o celular se conectar novamente.

Para parar, desative o acesso ao registro de chamadas do app da The Machine nas configurações do Android ou remova o celular. As chamadas que já chegaram continuam lá.

## O que ela pode fazer

Nada no seu celular. Ela só lê notificações e, depois que você autorizar, suas chamadas.

## Conectar

1. Instale o app da The Machine pelo Google Play e entre na sua conta.
2. No app, abra **Conexões**, depois **Outras**, selecione Notificações do Android e toque em **Permitir acesso às notificações**.
3. Ative a The Machine na tela de acesso às notificações do Android e volte ao app. A página mostrará Conectado.

As notificações chegam assim que aparecem. Quando o celular está offline, o app as guarda e envia depois. O cartão tem o nome do modelo do celular e mostra Aguardando o celular até que ele envie os primeiros dados.

Se você tiver um relógio Wear OS pareado com o mesmo celular Android, instale também a The Machine no relógio para usar a captura de voz, suas tarefas e as notas de reuniões. Veja [App de relógio para Wear OS](wear-os.md).

### Ou pelo app OpenClaw

Isso só funciona em uma Machine que ainda usa OpenClaw. Em todos os outros casos, use o app da The Machine.

Em uma Machine hospedada:

1. Instale o OpenClaw pelo Google Play no celular.
2. No painel, abra **Conexões**, depois **Outras**, selecione Notificações do Android, toque em **Use o app OpenClaw no lugar** e depois em **Mostrar um código de configuração**.
3. No app OpenClaw, adicione um Gateway e escaneie o código. Volte ao painel e toque em **Aprovar**.
4. Quando o app pedir, permita o acesso às notificações. Depois, ative Encaminhar eventos de notificação nas configurações do app para que elas cheguem assim que aparecerem, e não apenas na verificação a cada 10 minutos.

No seu próprio computador, pareie o celular no app OpenClaw e execute `assistant connect android`.

## Remover um celular

No painel: abra **Conexões**, selecione Android e toque em **Remover** ao lado do celular. Ele para de enviar imediatamente, e os dados que enviou, mas ainda não foram lidos, também são removidos. O que já chegou continua lá. Para conectá-lo novamente, abra **Notificações do Android** em **Adicionar outro** no app da The Machine no celular. Enquanto a página mostrar **Aguardando o celular**, toque em **Tentar de novo** para configurar tudo novamente.

## Celular desconectado

Abra o app da The Machine no celular. O cartão mostra **Aguardando o celular** até ele se conectar, geralmente em poucos minutos. Se o cartão disser que o acesso às notificações está desativado, toque novamente em **Permitir acesso às notificações** no app.

Para um celular pareado pelo app OpenClaw, abra o app OpenClaw nele. Um celular novo precisa ser pareado primeiro:

- Em uma Machine hospedada: toque em **Mostrar um código de configuração** e escaneie o código no app OpenClaw, como explicado em Conectar.
- No seu próprio computador: execute `openclaw qr` em um terminal e escaneie o código no app OpenClaw.

## Remover a conexão

- No painel: abra **Conexões**, selecione Android, toque em **Detalhes** e depois em **Desconectar**. Todos os celulares param de enviar.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do celular na página de configuração.

## Remover no celular

Desative o acesso às notificações do app da The Machine nas configurações do Android. Se você conectou o celular pelo app OpenClaw, desative o acesso nesse app ou desfaça o pareamento por lá. Para chamadas, desative o acesso ao registro de chamadas do app da The Machine.
