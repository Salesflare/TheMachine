---
title: Microsoft Outlook e Calendar
area: connections
summary: E-mails e reuniões do Outlook para Microsoft 365 e Outlook.com. Um e-mail só é enviado depois que você aprova.
covers: connector:outlook, connector:outlook_calendar
code: machine/sources/ms_graph.py, machine/people/ms_photos.py, onboarding.py, machine/fleet/mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 05bc995e7eb32531
---
## O que ela lê

- **Outlook**: todos os seus e-mails, os dos últimos 7 dias quando você conecta a conta e, depois, todos os novos.
- **Outlook Calendar**: suas reuniões, apenas para leitura.

Os novos e-mails geralmente chegam em até um minuto: a Microsoft avisa o serviço de hospedagem que há e-mails novos na sua caixa de entrada, sem compartilhar o conteúdo. O serviço de hospedagem avisa sua Machine para verificar. Se isso não estiver configurado, sua Machine verifica a cada 5 minutos.

Os e-mails em Outros e os boletins informativos são analisados rapidamente primeiro: remetente, assunto e algumas palavras. Se algum for importante, ele é lido por inteiro e pode virar uma tarefa.

Ela também guarda, como conhecimento, o texto de arquivos PDF, Word, Excel e PowerPoint anexados aos seus e-mails. Esses arquivos nunca viram tarefas. Consulte [Arquivos nos seus e-mails](gmail.md#files-in-your-email).

## O que ela pode enviar e alterar

- Um e-mail de uma tarefa, somente depois que você aprovar. Ele é enviado pelo endereço da própria caixa de e-mail, não por um alias.
- A resposta é adicionada à conversa do Outlook do e-mail ao qual responde.
- Os arquivos são enviados junto, até um total de 18 MB. Se não for possível adicionar algum arquivo, nada será enviado.
- Depois que o Outlook confirma o envio da resposta, as mensagens da conversa que estão na Caixa de entrada vão para a pasta Adiados por alguns dias (3, a menos que a tarefa indique outro prazo). Elas voltam para a Caixa de entrada depois desse período ou quando alguém responde, e nunca ficam fora dela além do prazo.
- A tarefa continua em **Para você** e mostra **Enviando…** enquanto o Outlook verifica o envio. Não é possível editar a resposta durante esse tempo. Se o Outlook não confirmar, a conversa continua onde está e o aviso permanece em **Para você**. Confira no Outlook antes de tentar enviar novamente. Quando a resposta estiver resolvida, pressione **Marcar como feita**.

O calendário nunca é alterado.

Uma reação com emoji do Gmail pode aparecer no e-mail correspondente. A conexão com o Outlook não pode enviar reações por e-mail.

## Fotos de colegas e contatos

A Microsoft também recebe uma solicitação para ler os perfis básicos das pessoas da sua organização (nome, e-mail e foto) e seus contatos do Outlook. Sua Machine usa essas informações apenas para mostrar fotos, cargos e empresas de pessoas que já estão no seu Graph, até 200 fotos por dia. Os perfis sem foto são verificados novamente depois de 30 dias.

O administrador da sua organização talvez precise aprovar o acesso às fotos dos colegas. Se isso não acontecer, o Outlook ainda será conectado, mas sem essas fotos. Se uma conta foi conectada antes disso, você receberá uma tarefa: pressione **Reconectar** ou **Não precisa** para encerrá-la de vez. Contas pessoais (Outlook.com, Hotmail) não têm colegas, então a tarefa pede apenas acesso às fotos dos contatos.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup.
2. Pressione **Conectar Microsoft** e entre na sua conta.
3. Se a Microsoft pedir aprovação do administrador, envie o link ao administrador do Microsoft 365 (**Copiar link**). Depois da aprovação, todos na sua organização poderão conectar suas contas. Se você for o administrador, pressione **Sou o administrador: aprovar agora**.

Ou, no painel: **Conexões**, **E-mail**, escolha Outlook e pressione **Entrar com a Microsoft**. O link para o administrador fica logo abaixo do botão.

No seu próprio computador, depois que ela estiver [conectada à sua conta](friends.md#a-machine-on-your-own-computer), abra **Conexões**, depois **E-mail**, escolha Outlook e pressione **Entrar com a Microsoft**. O e-mail e o calendário são conectados juntos. Depois de entrar na Microsoft, você volta para **Conexões** no painel.

Para equipes de TI com seu próprio aplicativo Microsoft Entra: abra **Usar seu próprio app** nessa página ou execute `assistant connect outlook`.

## Se sua organização bloquear o acesso

A mensagem **Bloqueado pela sua organização** em Conexões significa que as regras da Microsoft da sua empresa impedem o acesso da The Machine. Tentar conectar novamente não resolve. Peça ao administrador para permitir o acesso. Sua Machine tenta novamente a cada 15 minutos e sincroniza o que falta automaticamente.

Para o administrador, no Microsoft Entra:

1. Abra os logs de entrada da pessoa e procure o aplicativo **The Machine** em entradas não interativas.
2. A tentativa de entrada que falhou indica a política de Acesso Condicional que a bloqueou. Permita o aplicativo ou a pessoa nessa política.
3. Se nenhuma política aparecer, verifique em Aplicativos empresariais se a The Machine está ativada e se a pessoa tem permissão para usá-la.

A The Machine lê seus e-mails pelo próprio computador ou servidor, não pelo computador do trabalho. Uma política que exige um dispositivo da empresa ou acesso pela rede do escritório impede a conexão.

## Remover a conexão

- Em uma Machine hospedada: pressione **Desconectar** ao lado da conta na página de configuração. **Desconectar ↗** em Conexões leva você até lá.
- No seu próprio computador: abra **Conexões**, selecione a conta, pressione **Detalhes** e depois **Desconectar**.

## Remover o acesso na Microsoft

A Microsoft não permite que a gente revogue uma autorização de acesso, então remova-a também por lá:

- Conta corporativa ou escolar: myapps.microsoft.com
- Conta pessoal: account.live.com/consent/Manage
