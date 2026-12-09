---
title: Gmail
area: connections
summary: Lê seus e-mails e escreve rascunhos de resposta no seu estilo. Só envia um e-mail depois da sua aprovação.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 49def3a68bd6bd92
---
## O que lê

Todos os seus e-mails: os dos últimos 7 dias quando você conecta e, depois, todos os novos, enviados e recebidos. Os novos e-mails chegam à sua Machine em cerca de um minuto. Os e-mails que você envia também são considerados, para que ela aprenda como você escreve e o que prometeu.

E-mails de promoções, newsletters, Atualizações e Fóruns são analisados rapidamente primeiro: remetente, assunto e algumas palavras, vários de uma vez. Quando algum é importante, ele é lido por completo e pode virar uma tarefa. Nada passa despercebido.

Uma reação com emoji do Gmail aparece como um pequeno emoji abaixo do e-mail ao qual reage, e não como um e-mail separado. Nunca precisa de resposta e nunca vira uma tarefa.

## O que pode enviar

Um e-mail criado a partir de uma tarefa, e só depois da sua aprovação. **Fazer** prepara um rascunho; **Revisar e enviar** abre o rascunho pronto para edição, e nada é enviado até você pressionar **Enviar agora**. **Fazer login com Google** também solicita ao Google permissão para enviar. Ao usar seu próprio app no seu computador, o login permite apenas a leitura até você configurar o envio por conta própria.

A opção **De** durante a revisão é um seletor que aparece quando o Gmail permite enviar e-mails desta caixa de entrada como um alias seu, marcado como **Meus** nas Configurações, em [Seus endereços](settings.md#your-addresses). Uma resposta a um e-mail recebido nesse alias é enviada por ele; um novo e-mail é enviado pelo endereço da sua caixa de entrada. Logo antes do envio, o Gmail é consultado novamente. Se ele não confirmar o endereço, nada é enviado.

Uma resposta é adicionada à conversa do e-mail ao qual responde. Se for enviada de outra das suas caixas de entrada, e não daquela em que o e-mail chegou, a tarefa avisa antes do envio. Mesmo assim, a resposta aparece na conversa original.

Depois que uma resposta é enviada, a conversa sai da caixa de entrada e fica com o marcador **Adiados** por alguns dias (3, a menos que a tarefa indique outro prazo). Depois, ela volta, ou antes, se alguém responder. Ela nunca fica fora da caixa de entrada depois do prazo da tarefa: volta no dia útil anterior. Se vence hoje, fica na caixa de entrada. A revisão avisa antes do envio. Essa é a sua caixa de entrada: uma resposta que apenas promete fazer o trabalho não conclui a tarefa.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup.
2. Em **E-mail e agenda**, pressione **Conectar Google** e faça login. Na tela do Google, Salesflare aparece como responsável pela The Machine.
3. O Gmail e o Google Calendar são conectados juntos.

Se você se cadastrou com o Google e permitiu o acesso ao Gmail e ao Calendar nessa tela, eles se conectam automaticamente. Um e-mail só é enviado quando você pressiona Enviar.

Ou, no painel: **Conexões**, **E-mail**, escolha Gmail e pressione **Fazer login com Google**. Quando terminar, você volta ao painel.

No seu computador, depois que sua Machine estiver [conectada à sua conta](friends.md#a-machine-on-your-own-computer):

1. No painel, abra **Conexões**, depois **E-mail**, e escolha Gmail.
2. Pressione **Fazer login com Google** e faça login na aba que abrir. O Gmail e o Google Calendar são conectados juntos.

Se sua Machine não estiver conectada ou você estiver usando seu próprio cliente OAuth do Google, abra **Usar seu próprio app** nessa tela ou execute `assistant connect gmail`. Pressione **Abrir o Google**, faça login e cole o endereço para o qual o Google redirecionar você. O Google Calendar da mesma conta também será conectado.

Talvez um administrador do Google Workspace precise permitir o app primeiro no Admin console.

## Remover

- Em uma Machine hospedada: pressione **Desconectar** ao lado do endereço na sua página de configuração. Isso remove o Gmail e o Calendar desse endereço, e sua Machine esquece o login. Suas outras Machines mantêm os próprios logins. No painel, **Desconectar ↗** em Conexões leva você até lá. **Reconectar** nessa página permite fazer login novamente sem sair do painel.
- No seu computador: abra **Conexões**, selecione Gmail, **Detalhes** e **Desconectar**. A leitura é interrompida. O que já foi importado continua lá. Quando nenhum outro serviço usar esse login do Google, ele será esquecido. Suas outras Machines mantêm os próprios logins.

## Desinstalar no Google

Na sua Conta do Google, abra Segurança, depois Suas conexões com apps e serviços de terceiros, e remova Salesflare (Fazer login com Google ou hospedado) ou seu próprio app.
