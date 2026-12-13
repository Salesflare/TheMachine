---
title: Gmail
area: connections
summary: Lê seus e-mails e prepara rascunhos de resposta no seu estilo. Só envia um e-mail depois da sua aprovação.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e75b65d19ce3d8ac
---
## O que ela lê

Todos os seus e-mails: os dos últimos 7 dias quando você conecta, depois todos os novos, enviados e recebidos. Os novos chegam à sua Machine em cerca de um minuto. Os e-mails que você envia também são considerados, para ela aprender como você escreve e o que prometeu.

Os e-mails que você recebe de um alias de envio aparecem com esse alias como remetente. Quando o Gmail marca como enviado um e-mail desse alias, ele aparece como seu.

E-mails de promoções, newsletters, atualizações e fóruns são analisados rapidamente primeiro: remetente, assunto e algumas palavras, vários de uma vez. Quando algum é importante, ela lê o e-mail inteiro e pode transformá-lo em uma tarefa. Nada passa sem ser visto.

Uma reação com emoji do Gmail aparece como um pequeno emoji abaixo do e-mail ao qual ela reage, não como um e-mail separado. Ela nunca precisa de resposta e nunca vira uma tarefa.

## Arquivos nos seus e-mails

Sua Machine também guarda o texto dos arquivos PDF, Word, Excel e PowerPoint anexados aos seus e-mails, dividido em partes e com a indicação de onde cada parte aparece: uma página, um título, células de uma planilha ou um slide. A execução de uma tarefa, o Ask e uma IA conectada com **Mensagens** ativado recebem a parte que responde à pergunta, junto com o nome do arquivo e o e-mail em que ele veio.

- Um arquivo é conhecimento, nunca uma tarefa por si só.
- Ele acompanha o e-mail: fica na mesma categoria Trabalho ou Pessoal (uma conversa pessoal em uma caixa de trabalho continua como Pessoal), segue as mesmas regras e é removido quando o e-mail é removido. Ele é criptografado quando a proteção de mensagens está ativada.
- O mesmo arquivo em vários e-mails é lido uma só vez. Arquivos com mais de 10 MB, PDFs digitalizados e outros tipos de arquivo não são guardados.
- No Outlook e em outros serviços de e-mail (IMAP), só são lidos arquivos de e-mails dos últimos 30 dias: essas caixas de entrada não informam quando você exclui e-mails mais antigos.
- Os arquivos dos e-mails novos chegam aos poucos, em segundo plano. Depois da primeira análise, chegam os dos e-mails mais antigos. O processo pausa como em [Histórico](history.md). Nenhuma IA lê esses arquivos.

## O que ela pode enviar

Um e-mail a partir de uma tarefa, e só depois da sua aprovação. **Fazer** prepara um rascunho; **Revisar e enviar** abre o e-mail pronto para edição, e nada é enviado até você pressionar **Enviar agora**. **Fazer login com o Google** também pede ao Google permissão para enviar. Com seu próprio app no seu próprio computador, o login dá acesso somente para leitura até você configurar o envio por conta própria.

Em **De**, na tela de revisão, aparece um seletor quando o Gmail permite que essa caixa envie e-mails como um alias seu (um marcado como **Meus** em Configurações, [Seus endereços](settings.md#your-addresses)). A resposta a um e-mail recebido por esse alias começa com ele; um novo e-mail começa com o endereço da sua caixa de entrada. Antes de enviar, o Gmail é consultado novamente: se não confirmar o endereço, nada é enviado.

A resposta fica na conversa do e-mail respondido. Se ela for enviada por outra das suas caixas de entrada, diferente daquela que recebeu o e-mail, a tarefa avisa antes do envio. Mesmo assim, a resposta vai para a conversa original.

Depois que uma resposta é enviada, a conversa sai da sua caixa de entrada e recebe o marcador de adiados por alguns dias (3, a menos que a tarefa indique outro prazo). Depois, ela volta, ou antes se alguém responder. Ela nunca fica fora da caixa de entrada depois do prazo da tarefa: volta no dia útil anterior e, se vence hoje, fica na caixa de entrada. A tela de revisão avisa isso antes do envio. Isso vale para a sua caixa de entrada: uma resposta que só promete realizar o trabalho mantém a tarefa aberta.

Reaja uma vez por aqui a um e-mail direto enviado de um endereço pessoal do Gmail para o seu, quando sua conexão puder enviar. O Gmail envia a reação como uma resposta e não é possível desfazê-la depois da entrega. E-mails em grupo, cópias ocultas e e-mails protegidos não têm seletor de reação.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup.
2. Em **E-mail e calendário**, pressione **Conectar Google** e faça login. A tela do Google identifica a Salesflare, que desenvolve The Machine.
3. O Gmail e o Google Calendar são conectados juntos.

Se você se inscreveu com o Google e permitiu o acesso ao Gmail e ao Calendar nessa tela, eles são conectados automaticamente. O envio só acontece quando você pressiona Enviar.

Ou, no painel: **Conexões**, **E-mail**, selecione Gmail e pressione **Fazer login com o Google**. Quando terminar, você volta ao painel.

No seu próprio computador, depois que ele estiver [pareado com sua conta](friends.md#a-machine-on-your-own-computer):

1. No painel, abra **Conexões**, depois **E-mail** e selecione Gmail.
2. Pressione **Fazer login com o Google** e faça login na guia que abrir. O Gmail e o Google Calendar são conectados juntos.

Se não estiver pareado ou você usar seu próprio cliente OAuth do Google, abra **Usar seu próprio app** nessa tela ou execute `assistant connect gmail`. Pressione **Abrir o Google**, faça login e cole o endereço para o qual o Google redirecionar você. O Google Calendar do mesmo endereço também será conectado.

Talvez um administrador do Google Workspace precise permitir o app primeiro, no Admin Console.

## Remover

- Em uma Machine hospedada: pressione **Desconectar** ao lado do endereço na página de configuração. Isso remove o Gmail e o Calendar desse endereço, e sua Machine esquece o login. Suas outras Machines mantêm os próprios logins. No painel, **Desconectar ↗** em Conexões leva você até lá. **Reconectar** nessa página permite fazer login novamente sem sair do painel.
- No seu próprio computador: abra **Conexões**, selecione Gmail, **Detalhes** e depois **Desconectar**. A leitura é interrompida. O que já foi importado permanece. Quando esse login do Google não for mais usado por nada na Machine, ela o esquece. Suas outras Machines mantêm os próprios logins.

## Desinstalar no Google

Na sua Conta do Google, abra Segurança, depois Suas conexões com apps e serviços de terceiros, e remova a Salesflare (Fazer login com o Google ou hospedada) ou seu próprio app.
