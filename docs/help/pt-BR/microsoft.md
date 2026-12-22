---
title: Microsoft Outlook e Calendário
area: connections
summary: E-mails e reuniões do Outlook, para Microsoft 365 e Outlook.com. Um e-mail só é enviado depois que você aprova.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 4c7e37514a2e0251
---
## O que ela lê

- **Outlook**: todos os seus e-mails dos últimos 7 dias quando você conecta a conta e, depois, todos os novos.
- **Outlook Calendar**: suas reuniões, somente leitura.

Os novos e-mails geralmente chegam em até um minuto: a Microsoft avisa ao serviço de hospedagem que sua caixa de entrada recebeu um e-mail, sem enviar o conteúdo, e o serviço avisa sua Machine para verificar. Se isso não estiver configurado, sua Machine verifica a cada 5 minutos.

Os e-mails em Outros e os boletins informativos são examinados rapidamente primeiro: remetente, assunto e algumas palavras. Quando um deles é importante, ela lê tudo e pode transformá-lo em uma tarefa.

Ela também guarda o texto de arquivos PDF, Word, Excel e PowerPoint anexados aos seus e-mails como conhecimento, nunca como tarefa. Veja [Arquivos nos seus e-mails](gmail.md#files-in-your-email).

## O que ela pode enviar e alterar

- Um e-mail a partir de uma tarefa, somente depois que você aprova. Ele é enviado pelo endereço da própria caixa de e-mail, não por um alias.
- A resposta aparece na conversa do Outlook referente ao e-mail respondido.
- Os arquivos são enviados junto, até um total de 18 MB. Se não for possível anexar algum arquivo, nada será enviado.
- Depois que o Outlook confirma a resposta, as mensagens da conversa na Caixa de entrada vão para a pasta Adiados por alguns dias (3, a menos que a tarefa indique outro prazo). Elas voltam para a Caixa de entrada depois desse período ou quando alguém responde. Nunca ficam fora dela depois do prazo.
- A tarefa continua em **Para você** e mostra **Enviando…** enquanto o Outlook verifica. Não é possível editar a resposta nesse período. Se o Outlook não conseguir confirmar, a conversa fica onde está e o aviso continua em **Para você**. Confira no Outlook antes de enviar de novo. Quando a resposta for enviada, pressione **Marcar como feito**.

O calendário nunca é alterado.

Uma reação com emoji do Gmail pode aparecer no e-mail. A conexão com o Outlook não pode enviar reações por e-mail.

## Fotos de colegas e contatos

A Microsoft também é solicitada a ler os perfis básicos das pessoas da sua organização (nome, e-mail e foto) e seus contatos do Outlook. Sua Machine usa essas informações apenas para mostrar fotos, cargos e empresas de pessoas que já estão no seu Graph, até 200 fotos por dia. Se alguém não tiver foto, ela será verificada novamente após 30 dias.

Talvez o administrador da sua organização precise aprovar as fotos dos colegas. Se isso não acontecer, o Outlook ainda se conecta, mas sem essas fotos. Uma conta conectada antes dessa mudança recebe uma tarefa: pressione **Reconectar** ou **Não precisa** para encerrá-la de vez. Uma conta pessoal (Outlook.com, Hotmail) não tem colegas, então a tarefa pede apenas as fotos dos contatos.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup.
2. Pressione **Conectar Microsoft** e entre na sua conta.
3. Se a Microsoft pedir aprovação de um administrador, envie o link ao administrador do Microsoft 365 (**Copiar link**). Depois que ele aprovar, todas as pessoas da sua organização poderão se conectar. Se você for o administrador, pressione **Sou admin: aprovar agora**.

Ou, no painel: **Conexões**, **E-mail**, escolha Outlook e pressione **Entrar com Microsoft**. O link para o administrador fica logo abaixo do botão.

No seu próprio computador, depois que ele estiver [vinculado à sua conta](friends.md#a-machine-on-your-own-computer): abra **Conexões**, depois **E-mail**, escolha Outlook e pressione **Entrar com Microsoft**. O e-mail e o calendário se conectam juntos. Depois de entrar na Microsoft, você volta para **Conexões** no painel.

Para equipes de TI com seu próprio app do Microsoft Entra: abra **Usar seu próprio app** nessa página ou execute `assistant connect outlook`.

## Se sua organização bloquear a conexão

A mensagem **Bloqueado pela sua organização** em Conexões significa que as regras da Microsoft da sua empresa impedem o acesso da The Machine. Tentar conectar de novo não adianta. Peça ao administrador para permitir o acesso. Sua Machine tenta novamente a cada 15 minutos e se atualiza sozinha.

Para o administrador, no Microsoft Entra:

1. Abra os registros de entrada da pessoa e procure em entradas não interativas pelo app **The Machine**.
2. A entrada malsucedida identifica a política de Acesso Condicional que impediu o acesso. Permita o app ou a pessoa nessa política.
3. Não encontrou nenhuma política com esse nome? Em Aplicativos empresariais, confira se The Machine está ativada e se a pessoa pode usá-la.

The Machine lê seus e-mails no próprio computador ou servidor, não no computador do trabalho. Uma política que exige um dispositivo da empresa ou conexão à rede do escritório impede o acesso.

## Desconectar

- Em uma Machine hospedada: pressione **Desconectar** ao lado da conta na sua página de configuração. **Desconectar ↗** em Conexões leva você até lá.
- No seu próprio computador: abra **Conexões**, selecione a conta, **Detalhes** e depois **Desconectar**.

## Remover o acesso na Microsoft

A Microsoft não permite que a gente revogue uma entrada, então remova o acesso também por lá:

- Conta corporativa ou escolar: myapps.microsoft.com
- Conta pessoal: account.live.com/consent/Manage
