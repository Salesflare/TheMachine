---
title: Gmail
area: connections
summary: Lê seus e-mails e prepara rascunhos de resposta no seu estilo. Só envia um e-mail depois que você aprova.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 267a128db9a7acef
---
## O que ela lê

Todos os seus e-mails: os dos últimos 7 dias quando você conecta, depois todos os novos, enviados e recebidos. Os novos chegam à sua Machine em cerca de um minuto. Os e-mails que você envia também contam, assim ela aprende como você escreve e o que prometeu.

Os e-mails que você recebe por um alias de envio mostram esse alias como remetente. Quando o Gmail marca como enviado um e-mail desse alias, ele aparece como seu.

E-mails de Promoções, newsletters, Atualizações e Fóruns são examinados primeiro de forma rápida: remetente, assunto e algumas palavras, vários de uma vez. Quando algum é importante, ele é lido por inteiro e pode virar uma tarefa. Nada passa sem ser visto.

Uma reação com emoji do Gmail aparece como um emoji pequeno abaixo do e-mail a que ela reage, não como um e-mail separado. Ela nunca precisa de resposta e nunca vira uma tarefa.

## O que ela pode enviar

Um e-mail criado a partir de uma tarefa, e só depois que você aprova. **Fazer** prepara um rascunho; **Revisar e enviar** abre o rascunho para edição, e nada é enviado até você tocar em **Enviar agora**. **Fazer login com o Google** também pede ao Google permissão para enviar. Com seu próprio app no seu próprio computador, o acesso é somente para leitura até você mesmo adicionar a permissão de envio.

Em **De**, na tela de revisão, há um seletor quando o Gmail permite que essa caixa envie como um alias seu (marcado como **Meus** em Configurações, [Seus endereços](settings.md#your-addresses)). Uma resposta a um e-mail recebido por esse alias começa por ele; um novo e-mail começa pelo endereço da sua caixa de entrada. Antes de enviar, o Gmail confirma o endereço novamente. Se não confirmar, nada é enviado.

Uma resposta vai para a conversa do e-mail a que responde. Se ela for enviada por outra das suas caixas de e-mail, diferente daquela que recebeu o e-mail, a tarefa avisa antes do envio. Ainda assim, a resposta vai para a conversa original.

Depois que uma resposta é enviada, a conversa sai da caixa de entrada e recebe o marcador Adiada por alguns dias (3, a menos que a tarefa indique outro prazo). Ela volta depois desse período ou antes, se alguém responder. Nunca fica fora até depois do prazo da tarefa: volta no dia útil anterior e, se vence hoje, fica na caixa de entrada. A revisão avisa isso antes do envio. Essa é a sua caixa de e-mail: uma resposta que apenas promete fazer o trabalho mantém a tarefa aberta.

Reaja uma vez por aqui a um e-mail direto de um endereço pessoal do Gmail para o seu, quando sua conexão puder enviar. O Gmail entrega a reação como uma resposta, e não é possível retirá-la depois que ela chega. E-mails de grupo, com cópia oculta ou protegidos não têm seletor.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup.
2. Em **E-mail e Agenda**, toque em **Conectar Google** e faça login. A tela do Google identifica a Salesflare, responsável pela The Machine.
3. O Gmail e o Google Calendar são conectados juntos.

Se você se cadastrou com o Google e autorizou o Gmail e o Calendar nessa tela, eles se conectam automaticamente. Os e-mails só são enviados quando você toca em **Enviar**.

Ou, no painel: **Conexões**, **E-mail**, escolha Gmail e toque em **Fazer login com o Google**. Quando terminar, você voltará ao painel.

No seu próprio computador, depois que ele estiver [emparelhado com sua conta](friends.md#a-machine-on-your-own-computer):

1. No painel, abra **Conexões**, depois **E-mail**, e escolha Gmail.
2. Toque em **Fazer login com o Google** e faça login na guia que abrir. O Gmail e o Google Calendar são conectados juntos.

Se não estiver emparelhado ou se você estiver usando seu próprio cliente OAuth do Google, abra **Usar seu próprio app** ali ou execute `assistant connect gmail`. Toque em **Abrir o Google**, faça login e cole o endereço para o qual o Google redirecionar você. O Google Calendar do mesmo endereço também será conectado.

Talvez um administrador do Google Workspace precise permitir o app primeiro, no Admin console.

## Remover

- Em uma Machine hospedada: toque em **Desconectar** ao lado do endereço na sua página de configuração. Isso remove o Gmail e o Calendar desse endereço, e sua Machine esquece o acesso. Suas outras Machines mantêm o acesso delas. No painel, **Desconectar ↗** em Conexões leva você até lá. **Reconectar** nessa página permite fazer login novamente sem sair do painel.
- No seu próprio computador: abra **Conexões**, escolha Gmail, toque em **Detalhes** e depois em **Desconectar**. A leitura é interrompida. O que já foi importado permanece. Quando nenhum outro serviço usar esse acesso do Google, sua Machine o esquecerá. Suas outras Machines mantêm o acesso delas.

## Desinstalar no Google

Na sua Conta do Google, abra Segurança, depois Suas conexões com apps e serviços de terceiros, e remova Salesflare (Fazer login com o Google ou hospedada) ou seu próprio app.
