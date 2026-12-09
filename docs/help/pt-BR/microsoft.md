---
title: Microsoft Outlook e Calendário
area: connections
summary: E-mails e reuniões do Outlook, para Microsoft 365 e Outlook.com. Um e-mail só é enviado depois da sua aprovação.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: b22dcb908b65ee63
---
## O que ela lê

- **Outlook**: todos os seus e-mails dos últimos 7 dias quando você conecta, e depois tudo que chegar.
- **Outlook Calendar**: suas reuniões, somente para leitura.

Novos e-mails geralmente chegam em até um minuto: a Microsoft avisa o serviço de hospedagem que há novos e-mails na sua caixa de entrada, sem enviar o conteúdo deles. Então, o serviço de hospedagem avisa sua Machine para verificar. Se isso não estiver configurado, sua Machine verifica a cada 5 minutos.

E-mails na pasta Outros e newsletters são analisados rapidamente primeiro: remetente, assunto e algumas palavras. Quando algo é importante, o e-mail é lido por completo e pode virar uma tarefa.

## O que ela pode enviar e alterar

- Um e-mail criado a partir de uma tarefa, somente depois da sua aprovação. Ele é enviado pelo endereço da própria caixa de e-mail, não por um alias.
- A resposta é adicionada à conversa do Outlook do e-mail ao qual ela responde.
- Depois que uma resposta é enviada, as mensagens da conversa são movidas para uma pasta de itens adiados no Outlook por alguns dias (3, a menos que a tarefa indique outro prazo) e voltam para a Caixa de entrada depois disso, ou antes, se alguém responder. Elas nunca ficam fora da Caixa de entrada depois do prazo da tarefa. A revisão avisa isso antes do envio.

O calendário nunca é alterado.

## Fotos de colegas e contatos

A Microsoft também recebe uma solicitação para ler perfis básicos de pessoas da sua organização (nome, e-mail e foto) e seus contatos do Outlook. Sua Machine usa essas informações apenas para mostrar fotos, cargos e empresas de pessoas que já estão no seu Graph, até 200 fotos por dia. Se alguém não tiver foto, ela será verificada novamente depois de 30 dias.

Talvez o administrador da sua organização precise aprovar o acesso às fotos dos colegas. Se isso não acontecer, o Outlook ainda será conectado, mas sem essas fotos. Uma conta conectada antes dessa mudança recebe uma tarefa: pressione **Reconectar** ou **Não precisa** para encerrá-la de vez. Uma conta pessoal (Outlook.com, Hotmail) não tem colegas, então a tarefa pede apenas acesso às fotos dos contatos.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup.
2. Pressione **Conectar Microsoft** e entre na sua conta.
3. Se a Microsoft pedir aprovação do administrador, envie o link ao administrador do Microsoft 365 (**Copiar link**). Depois da aprovação, todas as pessoas da sua organização poderão conectar suas contas. Se você for o administrador, pressione **Sou o administrador: aprovar agora**.

Ou, no painel: abra **Conexões**, **E-mail**, escolha Outlook e pressione **Entrar com a Microsoft**. O link para o administrador fica logo abaixo do botão.

No seu próprio computador, depois de [pareá-lo com sua conta](friends.md#a-machine-on-your-own-computer): abra **Conexões**, depois **E-mail**, escolha Outlook e pressione **Entrar com a Microsoft**. O e-mail e o calendário são conectados juntos. Depois de entrar na Microsoft, você volta para **Conexões** no painel.

Para equipes de TI com um app Microsoft Entra próprio: abra **Usar seu próprio app** nessa página ou execute `assistant connect outlook`.

## Remover

- Em uma Machine hospedada: pressione **Desconectar** ao lado da conta na página de configuração. **Desconectar ↗** em Conexões leva você até lá.
- No seu próprio computador: abra **Conexões**, selecione a conta, **Detalhes** e depois **Desconectar**.

## Desinstalar na Microsoft

A Microsoft não permite que a gente revogue uma autorização de entrada. Por isso, remova o app também por lá:

- Conta corporativa ou escolar: myapps.microsoft.com
- Conta pessoal: account.live.com/consent/Manage
