---
title: Gmail
area: connections
summary: Lê seus e-mails e escreve rascunhos de resposta no seu estilo. Só envia depois da sua aprovação.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 4c90de9b9bc34fd8
---
## O que ela lê

Todos os seus e-mails: os dos últimos 7 dias quando você conecta a conta e, depois, todos os novos, enviados e recebidos. Os novos e-mails chegam à sua Machine em cerca de um minuto. Os e-mails que você envia também contam, para que ela aprenda como você escreve e o que prometeu.

Os e-mails que você recebe por um alias de envio mostram o alias como remetente. Quando o Gmail marca como enviado um e-mail desse alias, ele aparece como enviado por você.

E-mails de promoções, newsletters, atualizações e fóruns são analisados rapidamente primeiro: remetente, assunto e algumas palavras, vários de uma vez. Quando algum é importante, ele é lido por completo e pode virar uma tarefa. Nada passa despercebido.

Uma reação com emoji do Gmail aparece como um emoji pequeno abaixo do e-mail ao qual ela reage, não como um e-mail separado. Ela nunca precisa de resposta e nunca vira uma tarefa.

## Arquivos nos seus e-mails

Sua Machine também guarda o texto dos arquivos PDF, Word, Excel e PowerPoint anexados aos seus e-mails, dividido em partes e com a localização de cada uma: uma página, um título, as células de uma planilha ou um slide. O trabalho de uma tarefa, o recurso Perguntar e uma IA conectada com **Mensagens** ativado recebem a parte que responde à pergunta, junto com o nome do arquivo e o e-mail ao qual ele veio anexado.

- Um arquivo é uma fonte de informação, nunca uma tarefa por si só.
- Ele acompanha o e-mail: fica na mesma categoria, Trabalho ou Pessoal (uma conversa pessoal em uma caixa de e-mail de trabalho continua como Pessoal), segue as mesmas regras e é removido quando o e-mail é removido. É criptografado quando a proteção de mensagens está ativada.
- O mesmo arquivo anexado a vários e-mails é lido uma só vez. Arquivos com mais de 10 MB, PDFs digitalizados e outros tipos de arquivo não são guardados.
- Do Outlook e de outros serviços de e-mail (IMAP), só são lidos os arquivos anexados a e-mails dos últimos 30 dias: essas caixas de e-mail não informam quando você apaga e-mails mais antigos.
- Os arquivos dos e-mails novos são processados aos poucos em segundo plano. Depois da primeira análise, os arquivos dos e-mails mais antigos são processados. O processo faz pausas, como em [Histórico](history.md). Nenhuma IA os lê.

## O que ela pode enviar

Um e-mail a partir de uma tarefa, e só depois da sua aprovação. **Fazer** prepara um rascunho; **Revisar e enviar** abre o e-mail pronto para edição, e nada é enviado até você pressionar **Enviar agora**. **Fazer login com o Google** também solicita ao Google permissão para enviar. No seu próprio computador, usando seu próprio app, o acesso é somente para leitura até você configurar o envio.

Em **De**, na tela de revisão, aparece um seletor quando o Gmail permite que essa caixa de e-mail envie mensagens usando um alias seu (marcado como **Meus** em Configurações, em [Seus endereços](settings.md#your-addresses)). Uma resposta a um e-mail recebido por esse alias é enviada por ele; um novo e-mail é enviado pelo endereço da sua caixa de e-mail. Logo antes do envio, o Gmail é consultado novamente. Se ele não confirmar o endereço, nada é enviado.

A resposta fica na mesma conversa do e-mail ao qual responde. Se ela for enviada por outra das suas caixas de e-mail, diferente daquela que recebeu o e-mail, a tarefa avisa antes do envio. Mesmo assim, a resposta aparece na conversa original.

Depois que uma resposta é enviada, a conversa sai da caixa de entrada por alguns dias, com o marcador Adiada (3 dias, a menos que a tarefa indique outro prazo), e volta depois desse período ou antes, se alguém responder. Ela nunca fica fora da caixa de entrada depois do prazo da tarefa: volta no dia útil anterior. Se vence hoje, continua na caixa de entrada. A tela de revisão avisa antes do envio. Essa é a sua caixa de e-mail: uma resposta que apenas promete fazer o trabalho mantém a tarefa aberta.

Reaja uma vez, por aqui, a um e-mail direto de uma conta pessoal do Gmail para a sua, quando sua conexão puder enviar. O Gmail envia a reação como resposta, e não é possível desfazê-la depois que ela é entregue. E-mails de grupo, com cópia oculta ou protegidos não têm seletor.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup.
2. Em **E-mail e calendário**, pressione **Conectar Google** e faça login. A tela do Google identifica a Salesflare, empresa que criou The Machine.
3. O Gmail e o Google Calendar são conectados juntos.

Se você se cadastrou com o Google e autorizou o Gmail e o Calendar nessa tela, eles são conectados automaticamente. O envio só acontece com a sua aprovação.

Ou, no painel: **Conexões**, **E-mail**, escolha Gmail e pressione **Fazer login com o Google**. Quando terminar, você volta ao painel.

No seu próprio computador, depois que ele estiver [vinculado à sua conta](friends.md#a-machine-on-your-own-computer):

1. No painel, abra **Conexões**, depois **E-mail**, e escolha Gmail.
2. Pressione **Fazer login com o Google** e faça login na guia que abrir. O Gmail e o Google Calendar são conectados juntos.

O vínculo conecta a Machine à sua conta. O Gmail ainda exige um login próprio do Google. Se uma conexão do Gmail mostrar **Ainda não configurado**, pressione **Conectar Gmail** para dar acesso. Até lá, ela fica aguardando e não conta como uma sincronização com falha.

Se a Machine não estiver vinculada ou se você estiver usando seu próprio cliente OAuth do Google, abra **Usar seu próprio app** nessa tela ou execute `assistant connect gmail`. Pressione **Abrir o Google**, faça login e cole o endereço para o qual o Google redirecionar você. O Google Calendar do mesmo endereço também será conectado.

Talvez um administrador do Google Workspace precise permitir o app primeiro, no Admin console.

## Remover a conexão

- Em uma Machine hospedada: pressione **Desconectar** ao lado do endereço na sua página de configuração. Isso remove o Gmail e o Calendar desse endereço, e sua Machine apaga os dados de login. Suas outras Machines mantêm as próprias conexões. No painel, **Desconectar ↗** em Conexões leva você até essa página. **Reconectar** nessa página permite fazer login novamente sem sair do painel.
- No seu próprio computador: abra **Conexões**, selecione Gmail, **Detalhes** e, depois, **Desconectar**. A leitura é interrompida, mas o que já foi importado continua na Machine. Quando nenhuma outra conexão estiver usando esse login do Google, ela o apaga. Suas outras Machines mantêm as próprias conexões.

## Desinstalar no Google

Na sua Conta do Google, abra Segurança e depois Suas conexões com apps e serviços de terceiros. Remova a Salesflare (Fazer login com o Google ou versão hospedada) ou seu próprio app.
