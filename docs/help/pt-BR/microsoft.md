---
title: Microsoft Outlook e Calendar
area: connections
summary: E-mails e reuniões do Outlook para Microsoft 365 e Outlook.com. Um e-mail só é enviado depois da sua aprovação.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, machine/people/ms_photos.py, onboarding.py, machine/fleet/mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 7967d8017f8861f9
---
## O que ela lê

- **Outlook**: todos os seus e-mails. Ao conectar, os dos últimos 7 dias e, depois, todas as mensagens novas.
- **Outlook Calendar**: suas reuniões, apenas para leitura.

As mensagens novas geralmente chegam em até um minuto: a Microsoft avisa o serviço de hospedagem que sua caixa de entrada recebeu uma mensagem, sem enviar o conteúdo, e o serviço avisa sua Machine para verificar. Se isso não estiver configurado, sua Machine verifica a cada 5 minutos.

As mensagens em Outros e os boletins informativos são analisados rapidamente primeiro: remetente, assunto e algumas palavras. Quando algo é importante, a mensagem é lida por completo e pode virar uma tarefa.

Ela também guarda o texto de arquivos PDF, Word, Excel e PowerPoint anexados aos seus e-mails como conhecimento, nunca como tarefa. Veja [Arquivos nos seus e-mails](gmail.md#files-in-your-email).

## O que ela pode enviar e alterar

- Um e-mail a partir de uma tarefa, somente depois da sua aprovação. Ele é enviado pelo endereço da própria caixa de e-mail, não por um alias.
- Uma resposta aparece na conversa do Outlook correspondente ao e-mail respondido.
- Os arquivos são anexados, até um total de 18 MB. Se não for possível anexar algum arquivo, nada será enviado.
- Depois que o Outlook confirma a resposta, as mensagens da conversa que estão na Caixa de entrada são movidas para uma pasta de mensagens adiadas por alguns dias (3, a menos que a tarefa indique outro prazo). Elas voltam para a Caixa de entrada depois desse período ou quando alguém responde, e nunca ficam fora dela após o prazo.
- A tarefa continua em **Para você** e mostra **Enviando…** enquanto o Outlook verifica. Não é possível editar a resposta nesse momento. Se o Outlook não confirmar, a conversa permanece onde está e o aviso continua em **Para você**. Confira no Outlook antes de enviar de novo. Quando a resposta for processada, pressione **Marcar como feito**.

O calendário nunca é alterado.

Uma reação com emoji do Gmail pode aparecer no e-mail correspondente. A conexão do Outlook não pode enviar reações a e-mails.

## Fotos de colegas e contatos

A Microsoft também recebe uma solicitação para ler os perfis básicos das pessoas da sua organização (nome, e-mail e foto) e seus contatos do Outlook. Sua Machine usa esses dados apenas para mostrar fotos, cargos e empresas de pessoas que já estão no seu Graph, até 200 fotos por dia. As pessoas sem foto são verificadas novamente após 30 dias.

Talvez o administrador da sua organização precise aprovar as fotos dos colegas. Se isso não acontecer, o Outlook ainda será conectado, mas sem essas fotos. Uma conta conectada antes disso recebe uma tarefa: pressione **Reconectar** ou **Não precisa** para encerrá-la de vez. Uma conta pessoal (Outlook.com, Hotmail) não tem colegas, então a tarefa pede apenas as fotos dos contatos.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup.
2. Pressione **Conectar Microsoft** e entre na sua conta.
3. Se a Microsoft pedir aprovação do administrador, envie o link (**Copiar link**) ao administrador do Microsoft 365. Depois da aprovação, todas as pessoas da sua organização poderão se conectar. Se você for o administrador, pressione **Sou admin: aprovar agora**.

Ou, no painel: **Conexões**, **E-mail**, escolha Outlook e pressione **Entrar com a Microsoft**. O link para o administrador fica logo abaixo do botão.

No seu próprio computador, depois de [parear com sua conta](friends.md#a-machine-on-your-own-computer): abra **Conexões**, depois **E-mail**, escolha Outlook e pressione **Entrar com a Microsoft**. O e-mail e o calendário são conectados juntos. Depois de entrar na Microsoft, você volta para **Conexões** no painel.

Para equipes de TI que têm seu próprio app do Microsoft Entra: abra **Usar seu próprio app** nessa página ou execute `assistant connect outlook`.

## Se sua organização bloquear a conexão

A mensagem **Bloqueado pela sua organização** em Conexões significa que as regras da Microsoft da sua empresa impedem o acesso da The Machine. Tentar conectar de novo não vai resolver. Peça ao administrador para permitir o acesso. Sua Machine tenta novamente a cada 15 minutos e sincroniza as mensagens pendentes automaticamente.

Para o administrador, no Microsoft Entra:

1. Abra os logs de entrada da pessoa e procure o app **The Machine** em logins não interativos.
2. O login com falha indica a política de Acesso Condicional que bloqueou o acesso. Permita o app ou a pessoa nessa política.
3. Não encontrou nenhuma política com esse nome? Confira em Aplicativos empresariais se The Machine está ativada e se a pessoa tem permissão para usá-la.

A The Machine lê seus e-mails no próprio computador ou servidor, não no computador de trabalho. Uma política que exija um dispositivo da empresa ou a rede do escritório impede o acesso.

## Remover a conexão

- Em uma Machine hospedada: pressione **Desconectar** ao lado da conta na página de configuração. **Desconectar ↗** em Conexões leva você até lá.
- No seu próprio computador: abra **Conexões**, selecione a conta, **Detalhes** e depois **Desconectar**.

## Remover o acesso no Microsoft

A Microsoft não permite que a gente revogue um login, então remova o acesso por lá também:

- Conta corporativa ou escolar: myapps.microsoft.com
- Conta pessoal: account.live.com/consent/Manage
