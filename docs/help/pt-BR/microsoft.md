---
title: Microsoft Outlook e calendário
area: connections
summary: E-mails e reuniões do Outlook para Microsoft 365 e Outlook.com. Um e-mail só é enviado depois da sua aprovação.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 0d97bc7babdbf595
---
## O que ela lê

- **Outlook**: todos os seus e-mails dos últimos 7 dias quando você conecta a conta e, depois, todas as mensagens novas.
- **Outlook Calendar**: suas reuniões, apenas para leitura.

As mensagens novas geralmente chegam em até um minuto: a Microsoft avisa o serviço de hospedagem que sua caixa de entrada recebeu uma nova mensagem, sem enviar o conteúdo dela, e o serviço avisa sua Machine para verificar. Se isso não estiver configurado, sua Machine verifica a cada 5 minutos.

E-mails na pasta Outros e newsletters são analisados rapidamente primeiro: remetente, assunto e algumas palavras. Quando algo é importante, o e-mail é lido por inteiro e pode virar uma tarefa.

## O que ela pode enviar e alterar

- Um e-mail a partir de uma tarefa, somente depois da sua aprovação. Ele é enviado pelo endereço da própria caixa de e-mail, não por um alias.
- A resposta vai para a conversa do Outlook correspondente ao e-mail respondido.
- Depois que o Outlook confirma o envio da resposta, as mensagens da conversa que estão na Caixa de Entrada são movidas para uma pasta de mensagens adiadas por alguns dias (3, a menos que a tarefa indique outro prazo). Elas voltam para a Caixa de Entrada depois desse período ou quando alguém responde, e nunca ficam fora dela depois do prazo.
- A tarefa continua em **Para você** e mostra **Enviando…** enquanto o Outlook verifica. Não é possível editar a resposta nesse período. Se o Outlook não confirmar o envio, a conversa continua onde está e o aviso permanece em **Para você**. Confira no Outlook antes de tentar enviar de novo. Quando a resposta for processada, pressione **Marcar como feito**.

O calendário nunca é alterado.

Uma reação com emoji do Gmail pode aparecer no e-mail correspondente. A conexão com o Outlook não pode enviar reações a e-mails.

## Fotos de colegas e contatos

A Microsoft também recebe uma solicitação para ler os perfis básicos das pessoas da sua organização (nome, e-mail e foto) e seus contatos do Outlook. Sua Machine usa essas informações apenas para mostrar fotos, cargos e empresas de pessoas que já estão no seu Graph, com limite de 200 fotos por dia. Se alguém não tiver foto, a verificação é feita de novo depois de 30 dias.

O administrador da sua organização talvez precise aprovar o acesso às fotos dos colegas. Se isso não acontecer, o Outlook ainda vai se conectar, mas sem essas fotos. Uma conta conectada antes dessa mudança recebe uma tarefa: pressione **Reconectar** ou **Não precisa** para encerrá-la de vez. Uma conta pessoal (Outlook.com, Hotmail) não tem colegas, então a tarefa pede apenas as fotos dos contatos.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup.
2. Pressione **Conectar Microsoft** e entre na sua conta.
3. Se a Microsoft pedir aprovação do administrador, envie o link ao administrador do Microsoft 365 (**Copiar link**). Depois da aprovação, todas as pessoas da sua organização poderão se conectar. Se você for o administrador, pressione **Sou o administrador: aprovar agora**.

Ou, no painel: **Conexões**, **E-mail**, selecione Outlook e pressione **Entrar com a Microsoft**. O link para o administrador fica logo abaixo do botão.

No seu próprio computador, depois de [pareá-lo com sua conta](friends.md#a-machine-on-your-own-computer), abra **Conexões**, depois **E-mail**, selecione Outlook e pressione **Entrar com a Microsoft**. O e-mail e o calendário são conectados juntos. Depois de entrar na Microsoft, você volta para **Conexões** no painel.

Para equipes de TI com um app próprio do Microsoft Entra: abra **Usar seu próprio app** nessa página ou execute `assistant connect outlook`.

## Desconectar

- Em uma Machine hospedada: pressione **Desconectar** ao lado da conta na página de configuração. **Desconectar ↗** em Conexões leva você até lá.
- No seu próprio computador: abra **Conexões**, selecione a conta, pressione **Detalhes** e depois **Desconectar**.

## Desinstalar no Microsoft

A Microsoft não permite revogar uma autorização de acesso, então remova-a também por lá:

- Conta corporativa ou escolar: myapps.microsoft.com
- Conta pessoal: account.live.com/consent/Manage
