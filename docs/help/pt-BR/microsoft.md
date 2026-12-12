---
title: Microsoft Outlook e Calendar
area: connections
summary: E-mails e reuniões do Outlook, para Microsoft 365 e Outlook.com. Só envia um e-mail depois da sua aprovação.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 8db2a21219893604
---
## O que ela lê

- **Outlook**: todos os seus e-mails dos últimos 7 dias quando você conecta a conta e, depois, todos os novos.
- **Outlook Calendar**: suas reuniões, apenas para leitura.

Os novos e-mails geralmente chegam em até um minuto: a Microsoft avisa o serviço de hospedagem que sua caixa de entrada recebeu um e-mail, sem enviar o conteúdo, e o serviço avisa sua Machine para verificar. Se isso não estiver configurado, sua Machine verifica a cada 5 minutos.

Os e-mails em Outros e as newsletters são analisados rapidamente primeiro: remetente, assunto e algumas palavras. Quando algum é importante, ele é lido na íntegra e pode virar uma tarefa.

## O que ela pode enviar e alterar

- Um e-mail criado a partir de uma tarefa, somente depois da sua aprovação. Ele é enviado pelo endereço da própria caixa de e-mail, não por um alias.
- A resposta é incluída na conversa do Outlook do e-mail respondido.
- Depois que uma resposta é enviada, as mensagens da conversa vão para uma pasta de adiados no Outlook por alguns dias (3, a menos que a tarefa diga outra coisa) e voltam para a Caixa de Entrada nesse momento, ou antes, se alguém responder. Elas nunca ficam fora da Caixa de Entrada depois do prazo da tarefa. A revisão avisa você antes do envio.

O calendário nunca é alterado.

Uma reação com emoji do Gmail pode aparecer no e-mail. A conexão com o Outlook não pode enviar reações por e-mail.

## Fotos de colegas e contatos

A Microsoft também recebe uma solicitação para ler os perfis básicos das pessoas da sua organização (nome, e-mail e foto) e seus contatos do Outlook. Sua Machine usa essas informações apenas para mostrar fotos, cargos e empresas de pessoas que já estão no seu Graph, até 200 fotos por dia. Se alguém não tiver foto, a verificação é feita novamente depois de 30 dias.

Talvez o administrador da sua organização precise aprovar as fotos dos colegas. Se isso não acontecer, o Outlook ainda será conectado, mas sem essas fotos. Uma conta conectada antes dessa mudança recebe uma tarefa: pressione **Reconectar** ou **Não precisa** para encerrá-la de vez. Uma conta pessoal (Outlook.com, Hotmail) não tem colegas, então a tarefa pede apenas as fotos dos contatos.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup.
2. Pressione **Conectar Microsoft** e entre na sua conta.
3. Se a Microsoft pedir aprovação do administrador, envie o link ao administrador do Microsoft 365 (**Copiar link**). Depois da aprovação, todas as pessoas da sua organização poderão se conectar. Se você for o administrador, pressione **Sou admin: aprovar agora**.

Ou, no painel: **Conexões**, **E-mail**, escolha Outlook e pressione **Entrar com a Microsoft**. O link para o administrador fica logo abaixo do botão.

No seu próprio computador, depois de [parear com sua conta](friends.md#a-machine-on-your-own-computer): abra **Conexões**, depois **E-mail**, escolha Outlook e pressione **Entrar com a Microsoft**. O e-mail e o calendário são conectados juntos. Depois de entrar na Microsoft, você volta para **Conexões** no painel.

Para equipes de TI que usam seu próprio app da Microsoft Entra: abra **Usar seu próprio app** ali ou execute `assistant connect outlook`.

## Remover a conexão

- Em uma Machine hospedada: pressione **Desconectar** ao lado da conta na página de configuração. **Desconectar ↗** em Conexões leva você até lá.
- No seu próprio computador: **Conexões**, abra a conta, **Detalhes** e depois **Desconectar**.

## Desinstalar na Microsoft

A Microsoft não permite que a gente revogue uma conexão, então remova o acesso por lá também:

- Conta corporativa ou escolar: myapps.microsoft.com
- Conta pessoal: account.live.com/consent/Manage
