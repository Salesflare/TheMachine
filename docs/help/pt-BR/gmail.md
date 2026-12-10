---
title: Gmail
area: connections
summary: Lê seus e-mails e escreve rascunhos de resposta no seu estilo. Só envia um e-mail depois que você aprova.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 4ed5381c46e23c62
---
## O que ela lê

Todos os seus e-mails: os dos últimos 7 dias quando você conecta, depois todos os novos, enviados e recebidos. Os novos chegam à sua Machine em cerca de um minuto. Os e-mails que você envia também contam, para ela aprender como você escreve e o que prometeu.

Os e-mails que você recebe de um alias de envio aparecem com o alias como remetente. Quando o Gmail marca como enviado um e-mail desse alias, ele aparece como seu.

E-mails de promoções, newsletters, atualizações e fóruns recebem uma olhada rápida primeiro: remetente, assunto e algumas palavras, vários de uma vez. Quando algum é importante, ele é lido por inteiro e pode virar uma tarefa. Nenhum passa despercebido.

Uma reação com emoji do Gmail aparece como um emoji pequeno abaixo do e-mail ao qual reage, não como um e-mail separado. Nunca precisa de resposta e nunca vira uma tarefa.

## O que ela pode enviar

Um e-mail a partir de uma tarefa, e só depois que você aprova. **Fazer** prepara um rascunho; **Revisar e enviar** abre o rascunho pronto para edição, e nada é enviado até você clicar em **Enviar agora**. **Fazer login com o Google** também pede ao Google permissão para enviar. Com seu próprio app no seu próprio computador, o acesso é só para leitura até você habilitar o envio.

O campo **De** na revisão mostra um seletor quando o Gmail permite que essa caixa de entrada envie e-mails como um alias seu (um marcado como **Meus** em Configurações, [Seus endereços](settings.md#your-addresses)). Uma resposta a um e-mail recebido por esse alias começa por ele; um novo e-mail começa pelo endereço da sua caixa de entrada. Logo antes do envio, o Gmail é consultado novamente. Se ele não confirmar o endereço, nada é enviado.

Uma resposta vai para a conversa do e-mail ao qual responde. Se ela for enviada por outra das suas caixas de entrada, e não pela que recebeu o e-mail, a tarefa avisa antes do envio. Mesmo assim, a resposta aparece na conversa original.

Depois que uma resposta é enviada, a conversa sai da sua caixa de entrada e recebe o rótulo Adiados por alguns dias (3, a menos que a tarefa indique outro prazo). Ela volta depois desse período ou antes, se alguém responder. Nunca fica fora da caixa de entrada depois do prazo da tarefa: volta no dia útil anterior e, se vence hoje, permanece na sua caixa de entrada. A revisão avisa antes do envio. Essa é a sua caixa de entrada: uma resposta que só promete fazer o trabalho mantém a tarefa aberta.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup.
2. Em **E-mail e Calendário**, clique em **Conectar Google** e faça login. A tela do Google identifica a Salesflare, que desenvolve The Machine.
3. O Gmail e o Google Calendar são conectados juntos.

Se você se cadastrou com o Google e permitiu o acesso ao Gmail e ao Calendar nessa tela, eles se conectam automaticamente. O envio só acontece quando você clica em Enviar.

Ou, no painel: **Conexões**, **E-mail**, selecione Gmail e clique em **Fazer login com o Google**. Quando terminar, você volta ao painel.

No seu próprio computador, depois que ele estiver [conectado à sua conta](friends.md#a-machine-on-your-own-computer):

1. No painel, abra **Conexões**, depois **E-mail**, e selecione Gmail.
2. Clique em **Fazer login com o Google** e faça login na aba que abrir. O Gmail e o Google Calendar são conectados juntos.

Se o computador não estiver conectado à sua conta ou se você estiver usando seu próprio cliente OAuth do Google: abra **Usar seu próprio app** nessa tela ou execute `assistant connect gmail`. Clique em **Abrir o Google**, faça login e cole o endereço para o qual o Google redirecionar você. O Google Calendar do mesmo endereço também será conectado.

Talvez um administrador do Google Workspace precise permitir o app primeiro, no Console do administrador.

## Desconectar

- Em uma Machine hospedada: clique em **Desconectar** ao lado do endereço na sua página de configuração. Isso desconecta o Gmail e o Calendar desse endereço, e sua Machine esquece os dados de login. Suas outras Machines mantêm os próprios dados. No painel, **Desconectar ↗** em Conexões leva você até lá. **Reconectar** nessa página permite fazer login novamente sem sair do painel.
- No seu próprio computador: abra **Conexões**, selecione Gmail, clique em **Detalhes** e depois em **Desconectar**. A leitura é interrompida. O que já foi importado permanece. Quando nenhum outro recurso usa esse login do Google, ele é esquecido. Suas outras Machines mantêm os próprios dados.

## Desinstalar no Google

Na sua Conta do Google, abra Segurança, depois Suas conexões com apps e serviços de terceiros, e remova Salesflare (Fazer login com o Google ou hospedado) ou seu próprio app.
