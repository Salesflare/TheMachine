---
title: Microsoft Outlook e Calendário
area: connections
summary: E-mails e reuniões do Outlook, para Microsoft 365 e Outlook.com. Os e-mails só são enviados depois que você aprova.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 1681f8a64162c0f7
---
## O que ela lê

- **Outlook**: todos os seus e-mails dos últimos 7 dias quando você conecta a conta e, depois, todas as mensagens novas.
- **Outlook Calendar**: suas reuniões, apenas para leitura.

As mensagens novas geralmente chegam em até um minuto: a Microsoft avisa o serviço de hospedagem que há mensagens novas na sua caixa de entrada, sem compartilhar o conteúdo, e o serviço avisa sua Machine para verificar. Se isso não estiver configurado, sua Machine verifica a cada 5 minutos.

As mensagens em Outros e os boletins informativos são analisados rapidamente primeiro: remetente, assunto e algumas palavras. Quando uma mensagem é importante, ela é lida por completo e pode virar uma tarefa.

Ela também guarda o texto dos arquivos PDF, Word, Excel e PowerPoint anexados aos seus e-mails como conhecimento, nunca como tarefa. Veja [Arquivos nos seus e-mails](gmail.md#files-in-your-email).

## O que ela pode enviar e alterar

- Um e-mail a partir de uma tarefa, só depois que você aprovar. Ele é enviado pelo endereço da própria caixa de e-mail, não por um alias.
- A resposta é incluída na conversa do Outlook da mensagem respondida.
- Depois que o Outlook confirma o envio da resposta, as mensagens da conversa que estão na Caixa de entrada são movidas para uma pasta de mensagens adiadas por alguns dias (3, a menos que a tarefa indique outro prazo). Elas voltam para a Caixa de entrada após esse período ou quando alguém responde, e nunca ficam fora dela depois do prazo.
- A tarefa continua em **Para você** e mostra **Enviando…** enquanto o Outlook verifica. Nesse período, não é possível editar a resposta. Se o Outlook não confirmar, a conversa permanece onde está e o aviso continua em **Para você**. Confira no Outlook antes de enviar de novo. Quando a resposta for enviada, pressione **Marcar como concluída**.

O calendário nunca é alterado.

Uma reação com emoji do Gmail pode aparecer no e-mail correspondente. A conexão com Outlook não pode enviar reações por e-mail.

## Fotos de colegas e contatos

Também pedimos à Microsoft que leia os perfis básicos das pessoas da sua organização (nome, e-mail e foto) e seus contatos do Outlook. Sua Machine usa essas informações apenas para mostrar fotos, cargos e empresas de pessoas que já estão no seu Graph, até 200 fotos por dia. Se alguém não tiver foto, a verificação é refeita após 30 dias.

Talvez o administrador da sua organização precise aprovar as fotos dos colegas. Se isso não acontecer, o Outlook ainda será conectado, mas sem essas fotos. Uma conta conectada antes disso recebe uma tarefa: pressione **Reconectar** ou **Não precisa** para encerrá-la de vez. Uma conta pessoal (Outlook.com, Hotmail) não tem colegas, então a tarefa pede apenas as fotos dos contatos.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup.
2. Pressione **Conectar Microsoft** e entre na sua conta.
3. Se a Microsoft pedir aprovação do administrador, envie o link ao administrador do Microsoft 365 (**Copiar link**). Depois da aprovação, todos na sua organização poderão conectar suas contas. Se você for o administrador, pressione **Sou o administrador: aprovar agora**.

Ou, no painel: **Conexões**, **E-mail**, escolha Outlook e pressione **Entrar com a Microsoft**. O link para o administrador fica logo abaixo do botão.

No seu próprio computador, depois que ele estiver [conectado à sua conta](friends.md#a-machine-on-your-own-computer): abra **Conexões**, depois **E-mail**, escolha Outlook e pressione **Entrar com a Microsoft**. O e-mail e o calendário são conectados juntos. Depois de entrar na Microsoft, você volta para **Conexões** no painel.

Para equipes de TI que usam seu próprio app do Microsoft Entra: abra **Usar seu próprio app** nessa tela ou execute `assistant connect outlook`.

## Remover

- Em uma Machine hospedada: pressione **Desconectar** ao lado da conta na página de configuração. **Desconectar ↗** em Conexões leva você até lá.
- No seu próprio computador: abra **Conexões**, selecione a conta, pressione **Detalhes** e depois **Desconectar**.

## Desinstalar no Microsoft

A Microsoft não permite revogar uma autorização de acesso, então remova-a por lá também:

- Conta corporativa ou escolar: myapps.microsoft.com
- Conta pessoal: account.live.com/consent/Manage
