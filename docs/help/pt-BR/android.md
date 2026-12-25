---
title: Notificações do Android
area: connections
summary: As notificações e chamadas do seu celular Android, pelo app da The Machine.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/phone_threads.py, machine/sending/phone_reply.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: dfb0dac260bbdbec
---
## O que ela lê

As notificações do seu celular Android, pelo app da The Machine. Códigos de uso único não chegam, nem notificações contínuas, como as de música. O mesmo vale para notificações de novos e-mails e chats de um app que sua Machine já lê pela própria conexão, como Gmail, Slack ou Signal, enquanto essa conexão estiver funcionando. Chamadas, lembretes e eventos desses apps continuam chegando.

Se um app tiver várias contas, como Gmail ou Slack, só não chegam as notificações da conta conectada, quando o endereço ou espaço de trabalho na notificação corresponde exatamente a essa conta. Se não houver conexão ou ela estiver com problemas, as notificações chegam. As que já chegaram continuam lá.

As mensagens no chat com o bot próprio da sua Machine no Telegram são avisos dela. Elas são mantidas, mas nunca são lidas como tarefas nem aparecem como origem de uma tarefa.

As notificações de outros apps sempre chegam, incluindo WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, porque as conexões desses apps leem apenas parte do que eles notificam ou não conseguem identificar a conta a que uma notificação se refere. Pelo app OpenClaw, as notificações de WhatsApp, Telegram, Signal e Discord não chegam.

As pessoas que falam com você pelo Messenger, Instagram ou mensagem de texto também entram no seu Graph, mesmo quando só o celular mostra isso. Se o nome completo corresponder a uma única pessoa que você conhece, a conversa será associada a ela. Caso contrário, o chat fica separado, mas você pode mesclá-lo. Se duas pessoas que você conhece tiverem esse nome, a conversa não será associada a nenhuma delas. Um primeiro nome, um nome de usuário ou uma mensagem de alguém novo não será associado a ninguém.

Suas próprias respostas nesses apps não aparecem em uma notificação, então sua Machine nunca diz que você não respondeu por lá.

Novas notificações de mensagens do LinkedIn, X, Teams e Intercom podem pedir para sua Machine verificar o app conectado antes. Quando ela consegue associar uma prévia a um chat do LinkedIn, X ou Teams, ela a mostra na [Caixa de entrada](inbox.md) até a mensagem completa chegar.

### Chamadas

O app da The Machine também pode receber suas chamadas: recebidas, realizadas, perdidas e recusadas, com o número e o país, se a pessoa ocultou o número, o nome do contato exibido pelo celular, o horário, a duração e o app usado para ligar, caso não seja o app de telefone do celular.

As chamadas têm uma conexão própria, separada das notificações: no app, abra **Conexões**, depois **Outras**, escolha chamadas do Android e toque em **Permitir acesso ao registro de chamadas**. O app explica o que será compartilhado e, em seguida, o Android pede acesso ao registro de chamadas. Em um celular que envia apenas chamadas, as notificações aparecem como desativadas, e sua Machine não pede para ativá-las.

As chamadas dos últimos 30 dias chegam primeiro, seguidas pelas novas chamadas em segundo plano. Elas aparecem na linha do tempo e são associadas às pessoas pelo número. Só vão para sua Machine, nunca para a Network.

As chamadas aparecem no cartão do celular em **Conexões**, separadas das notificações. Chamadas do Android aparece como Conectado, junto com o nome do celular, enquanto ele estiver enviando chamadas. **Abrir o cartão** abre esse cartão. Se você desativar o acesso ao registro de chamadas, o status deixará de aparecer como Conectado na próxima vez que o celular se conectar.

Para parar, desative o acesso ao registro de chamadas para o app da The Machine nas configurações do Android ou remova o celular. As chamadas que já chegaram continuam lá.

## O que ela pode fazer

Ela lê notificações e, depois que você autoriza, suas chamadas. Nunca abre nem descarta uma notificação.

### Chats do Messenger e Instagram

Esse recurso está em fase de testes e ainda não está disponível para todo mundo. Se estiver disponível, abra **Conexões**, depois Android, no app do celular e toque em **Ativar** ao lado de chats do Messenger e Instagram. Primeiro, o app explica o que será compartilhado.

- O que chega: as mensagens incluídas em uma notificação do Messenger ou Instagram, com quem escreveu e quando, incluindo suas próprias respostas. Mensagens antigas, fotos e arquivos não chegam.
- Respostas: uma resposta que você aprovar é enviada pela notificação do chat no celular, usando sua própria conta. Apenas texto.
- Quando não funciona: se a notificação desaparecer porque você leu o chat ou a dispensou, não será possível enviar uma resposta por aqui. Sua Machine dirá que nada foi enviado e oferecerá a opção de abrir o Messenger ou Instagram. O mesmo vale se o celular estiver desligado ou fora de alcance. Uma Machine hospedada por você, sem nosso relay, não consegue ativar seu celular: mantenha o app aberto nele ao enviar uma mensagem. Caso contrário, nada será enviado e a tarefa avisará isso.

Toque em **Desativar** no mesmo lugar para parar. As mensagens que já chegaram continuam lá. Isso desativa o recurso apenas neste celular. O cartão mostra o nome de outro celular que ainda envia os chats.

## Conectar

1. Instale o app da The Machine pelo Google Play e entre na sua conta.
2. No app, abra **Conexões**, depois **Outras**, escolha notificações do Android e toque em **Permitir acesso às notificações**.
3. Ative The Machine na tela de acesso às notificações do Android e volte ao app. A página mostrará o status Conectado.

As notificações chegam conforme aparecem. Se o celular estiver offline, o app as guarda e envia depois. O cartão usa o modelo do celular como nome e mostra Aguardando o celular até ele enviar algo pela primeira vez.

Se você pareou um relógio Wear OS com o mesmo celular Android, instale também The Machine no relógio para capturar voz, ver suas tarefas e acessar notas de reuniões. Veja [App de relógio para Wear OS](wear-os.md).

### Ou pelo app OpenClaw

Em uma Machine hospedada:

1. Instale OpenClaw pelo Google Play no celular.
2. No painel, abra **Conexões**, depois **Outras**, escolha notificações do Android, toque em **Use o app OpenClaw no lugar** e depois em **Mostrar um código de configuração**.
3. No app OpenClaw, adicione um Gateway e escaneie o código. Volte ao painel e toque em **Aprovar**.
4. Permita o acesso às notificações quando o app pedir. Depois, ative Encaminhar eventos de notificação nas configurações do app, para que as notificações cheguem assim que aparecerem, e não apenas na verificação a cada 10 minutos.

No seu próprio computador, pareie o celular no app OpenClaw e execute `assistant connect android`.

## Remover um celular

No painel: abra **Conexões**, depois Android, e toque em **Remover** ao lado do celular. Ele para de enviar imediatamente, e também são removidos os dados que enviou e que ainda não foram lidos. O que já chegou continua lá. Para conectar de novo, abra **Notificações do Android** em **Adicionar outro** no app da The Machine no celular. Enquanto a página mostrar **Aguardando o celular**, toque em **Tentar de novo** para configurar tudo novamente.

## Celular não conectado

Abra o app da The Machine no celular. O cartão mostra **Aguardando o celular** até ele se conectar, geralmente em alguns minutos. Se o cartão disser que o acesso às notificações está desativado, toque novamente em **Permitir acesso às notificações** no app.

Se o celular estiver pareado pelo app OpenClaw, abra esse app nele. Um celular novo precisa ser pareado primeiro:

- Em uma Machine hospedada: toque em **Mostrar um código de configuração** e escaneie o código no app OpenClaw, como explicado em Conectar.
- No seu próprio computador: execute `openclaw qr` em um terminal e escaneie o código no app OpenClaw.

## Remover a conexão

- No painel: abra **Conexões**, depois Android, **Detalhes** e toque em **Desconectar**. Todos os celulares param de enviar.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do celular na página de configuração.

## Remover no celular

Desative o acesso às notificações do app da The Machine nas configurações do Android. Se você conectou pelo app OpenClaw, desative o acesso para esse app ou desfaça o pareamento do celular por lá. Para chamadas, desative o acesso ao registro de chamadas do app da The Machine.
