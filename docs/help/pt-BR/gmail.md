---
title: Gmail
area: connections
summary: Lê seus e-mails e prepara respostas no seu estilo. Só envia um e-mail depois da sua aprovação.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e7ded62932a048af
---
## O que ela lê

Todos os seus e-mails: os dos últimos 7 dias quando você conecta a conta e, depois, todas as mensagens novas, recebidas e enviadas. Os e-mails novos chegam à sua Machine em cerca de um minuto. Os e-mails que você envia também são considerados, para que ela aprenda como você escreve e o que prometeu.

Os e-mails de Promoções, newsletters, Atualizações e Fóruns são analisados rapidamente primeiro: remetente, assunto e algumas palavras, vários de uma vez. Quando algum importa, ele é lido por completo e pode virar uma tarefa. Nada passa sem ser visto.

## O que ela pode enviar

Um e-mail a partir de uma tarefa, e somente depois da sua aprovação. **Fazer** prepara um rascunho; **Revisar e enviar** abre o rascunho para você editar, e nada é enviado até você pressionar **Enviar agora**. **Fazer login com o Google** também pede autorização ao Google para enviar e-mails. No seu próprio computador, usando seu próprio app, o acesso é somente para leitura até você configurar o envio.

Em **De**, durante a revisão, há um seletor quando o Gmail permite que essa caixa de e-mail envie mensagens como um alias seu (marcado como **Meus** em **Configurações**, [Seus endereços](settings.md#your-addresses)). Uma resposta a um e-mail recebido nesse alias começa por ele; um novo e-mail começa pelo endereço da sua caixa de e-mail. Logo antes do envio, o Gmail é consultado novamente: se não confirmar o endereço, nada é enviado.

Uma resposta vai para a conversa do e-mail ao qual responde. Se ela for enviada por outra das suas caixas de e-mail, diferente daquela que recebeu a mensagem, a tarefa avisa antes do envio. Mesmo assim, a resposta vai para a conversa original.

Depois que uma resposta é enviada, a conversa sai da caixa de entrada e recebe o marcador **Adiados** por alguns dias (3, a menos que a tarefa indique outro prazo). Depois, ela volta, ou antes, se alguém responder. Ela nunca fica fora da caixa de entrada depois do prazo da tarefa: volta no dia útil anterior e, se vence hoje, permanece na caixa de entrada. A revisão avisa você antes do envio. Isso acontece na sua caixa de e-mail: uma resposta que apenas promete fazer o trabalho mantém a tarefa aberta.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup.
2. Em **E-mail e agenda**, pressione **Conectar Google** e faça login. Na tela do Google, aparece o nome Salesflare, que desenvolve The Machine.
3. O Gmail e o Google Agenda são conectados juntos.

Se você se cadastrou com o Google e autorizou o Gmail e o Agenda nessa tela, eles se conectam automaticamente. O envio só acontece quando você pressiona **Enviar**.

Ou, no painel: **Conexões**, **E-mail**, escolha Gmail e pressione **Fazer login com o Google**. Quando terminar, você volta ao painel.

No seu próprio computador, depois que ele estiver [conectado à sua conta](friends.md#a-machine-on-your-own-computer):

1. No painel, abra **Conexões**, depois **E-mail**, e escolha Gmail.
2. Pressione **Fazer login com o Google** e entre na conta na guia que abrir. O Gmail e o Google Agenda são conectados juntos.

Se o computador não estiver conectado à sua conta ou se você estiver usando seu próprio cliente OAuth do Google, abra **Usar seu próprio app** nessa tela ou execute `assistant connect gmail`. Pressione **Abrir o Google**, faça login e cole o endereço para o qual o Google redirecionar você. O Google Agenda da mesma conta também será conectado.

Talvez um administrador do Google Workspace precise permitir o app primeiro, no Admin Console.

## Remover

- Em uma Machine hospedada: pressione **Desconectar** ao lado do endereço na página de configuração. Isso remove o Gmail e o Agenda dessa conta, e sua Machine apaga os dados de login. Suas outras Machines continuam com os próprios dados. No painel, **Desconectar ↗**, em Conexões, leva você até lá. **Reconectar** nessa página permite fazer login novamente sem sair do painel.
- No seu próprio computador: abra **Conexões**, selecione Gmail, **Detalhes** e depois **Desconectar**. A leitura é interrompida. O que já foi importado permanece. Quando nenhum outro serviço usa esse login do Google, ela apaga os dados de login. Suas outras Machines continuam com os próprios dados.

## Desinstalar no Google

Na sua Conta do Google, abra Segurança e depois Suas conexões com apps e serviços de terceiros. Remova Salesflare (Fazer login com o Google ou hospedada) ou seu próprio app.
