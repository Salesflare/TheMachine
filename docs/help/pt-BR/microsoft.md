---
title: Microsoft Outlook e Calendar
area: connections
summary: E-mails e reuniões do Outlook para Microsoft 365 e Outlook.com. Um e-mail só é enviado depois da sua aprovação.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: e2801111e1a33fd1
---
## O que ela lê

- **Outlook**: todos os seus e-mails. Ao conectar, os dos últimos 7 dias e, depois, todos os novos.
- **Outlook Calendar**: suas reuniões, apenas para leitura.

Os novos e-mails geralmente chegam em até um minuto: a Microsoft avisa o serviço de hospedagem que há novos e-mails na sua caixa de entrada, sem enviar o conteúdo. Então, o serviço de hospedagem avisa sua Machine para verificar. Se isso não estiver configurado, sua Machine verifica a cada 5 minutos.

Os e-mails em Outros e os boletins informativos são analisados rapidamente primeiro: remetente, assunto e algumas palavras. Quando algum é importante, ele é lido por inteiro e pode virar uma tarefa.

Ela também guarda o texto dos arquivos PDF, Word, Excel e PowerPoint anexados aos seus e-mails como conhecimento, nunca como tarefa. Veja [Arquivos nos seus e-mails](gmail.md#files-in-your-email).

## O que ela pode enviar e alterar

- Um e-mail de uma tarefa, somente depois da sua aprovação. Ele é enviado pelo endereço da própria caixa de e-mail, não por um alias.
- A resposta é adicionada à conversa do Outlook correspondente ao e-mail respondido.
- Os arquivos são enviados junto, até o limite total de 18 MB. Se algum deles não puder ser anexado, nada será enviado.
- Depois que o Outlook confirma a resposta, as mensagens da conversa que estão na Caixa de Entrada vão para a pasta Adiados por alguns dias (3, a menos que a tarefa diga outra coisa). Elas voltam depois desse período ou quando alguém responde, e nunca ficam adiadas além do prazo.
- A tarefa continua em **Para você** e mostra **Enviando…** enquanto o Outlook verifica. Não é possível editar a resposta nesse período. Se o Outlook não conseguir confirmar, a conversa continua onde está e o aviso permanece em **Para você**. Confira no Outlook antes de enviar de novo. Quando a resposta for processada, pressione **Marcar como feita**.

O calendário nunca é alterado.

Uma reação com emoji do Gmail pode aparecer no e-mail correspondente. A conexão com o Outlook não pode enviar reações a e-mails.

## Fotos de colegas e contatos

A Microsoft também recebe uma solicitação para ler os perfis básicos da sua organização (nome, e-mail e foto) e seus contatos do Outlook. Sua Machine usa essas informações apenas para mostrar fotos, cargos e empresas de pessoas que já estão no seu Graph, até 200 fotos por dia. Se alguém não tiver foto, ela será verificada novamente depois de 30 dias.

Talvez o administrador da sua organização precise aprovar as fotos dos colegas. Se isso não acontecer, o Outlook ainda será conectado, mas sem essas fotos. Uma conta conectada antes disso recebe uma tarefa: pressione **Reconectar** ou **Não precisa** para encerrá-la de vez. Uma conta pessoal (Outlook.com, Hotmail) não tem colegas, então a tarefa pede apenas as fotos dos contatos.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup.
2. Pressione **Conectar Microsoft** e entre na sua conta.
3. Se a Microsoft pedir aprovação do administrador, envie o link ao administrador do Microsoft 365 (**Copiar link**). Depois da aprovação, todos na sua organização poderão conectar suas contas. Se você for o administrador, pressione **Sou o administrador: aprovar agora**.

Ou, no painel: **Conexões**, **E-mail**, escolha Outlook e pressione **Entrar com Microsoft**. O link para o administrador fica logo abaixo do botão.

No seu próprio computador, depois que ela estiver [pareada com sua conta](friends.md#a-machine-on-your-own-computer): abra **Conexões**, depois **E-mail**, escolha Outlook e pressione **Entrar com Microsoft**. O e-mail e o calendário são conectados juntos. Depois de entrar na Microsoft, você volta para **Conexões** no painel.

Para equipes de TI que têm seu próprio app Microsoft Entra: abra **Usar seu próprio app** nessa página ou execute `assistant connect outlook`.

## Remover a conexão

- Em uma Machine hospedada: pressione **Desconectar** ao lado da conta na página de configuração. **Desconectar ↗** em Conexões leva você até lá.
- No seu próprio computador: abra **Conexões**, selecione a conta, **Detalhes** e depois **Desconectar**.

## Desinstalar no Microsoft

A Microsoft não permite que a gente revogue uma autorização de acesso, então remova-a por lá também:

- Conta corporativa ou escolar: myapps.microsoft.com
- Conta pessoal: account.live.com/consent/Manage
