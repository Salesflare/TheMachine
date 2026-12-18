---
title: Gmail
area: connections
summary: Lê seus e-mails e prepara respostas no seu estilo. Só envia um e-mail depois da sua aprovação.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e1941700fbd0e372
---
## O que a integração lê

Todos os seus e-mails: os dos últimos 7 dias quando você conecta, e depois todos os novos, enviados e recebidos. Os novos e-mails chegam à sua Machine em cerca de um minuto. Os e-mails que você envia também são considerados, para que ela aprenda como você escreve e o que prometeu.

Os e-mails que você recebe por um alias de envio aparecem com esse alias como remetente. Quando o Gmail marca um e-mail desse alias como enviado, ele aparece como seu.

E-mails de promoções, newsletters, atualizações e fóruns são examinados rapidamente primeiro: remetente, assunto e algumas palavras, vários de uma vez. Quando algum é importante, ele é lido por inteiro e pode virar uma tarefa. Nenhum passa despercebido.

Uma reação com emoji do Gmail aparece como um pequeno emoji abaixo do e-mail ao qual ela reage, não como um e-mail separado. Ela nunca precisa de resposta e nunca vira uma tarefa.

## Arquivos nos seus e-mails

Sua Machine também guarda o texto dos arquivos PDF, Word, Excel e PowerPoint anexados aos seus e-mails, dividido em partes e com a localização de cada uma: uma página, um título, as células de uma planilha ou um slide. O trabalho de uma tarefa, o **Perguntar** e uma IA conectada com **Mensagens** ativado recebem a parte que responde à pergunta, junto com o nome do arquivo e o e-mail em que ele chegou.

- Um arquivo é conhecimento, nunca uma tarefa por si só.
- Ele acompanha o e-mail: fica na mesma categoria Trabalho ou Pessoal (uma conversa pessoal em uma caixa de e-mail de trabalho continua Pessoal), segue as mesmas regras e é removido quando o e-mail é removido. É criptografado quando a proteção de mensagens está ativada.
- O mesmo arquivo em vários e-mails é lido uma só vez. Arquivos com mais de 10 MB, PDFs digitalizados e outros tipos de arquivo não são guardados.
- No Outlook e em outros serviços de e-mail (IMAP), só são lidos arquivos de e-mails dos últimos 30 dias: essas caixas de e-mail não informam quando você exclui e-mails mais antigos.
- Os arquivos dos e-mails novos chegam aos poucos, em segundo plano, e depois vêm os dos e-mails mais antigos, após a primeira análise. O processo é pausado como em [Histórico](history.md). Nenhuma IA lê esses arquivos.

## O que pode enviar

Um e-mail de uma tarefa, e só depois que você aprovar. **Fazer** prepara um rascunho; **Revisar e enviar** abre o rascunho pronto para edição, e nada é enviado até você clicar em **Enviar agora**. **Fazer login com o Google** também pede ao Google permissão para enviar. Se você usar seu próprio app no seu próprio computador, o login é somente para leitura até que você configure o envio por conta própria.

O campo **De** na revisão mostra um seletor pequeno quando o Gmail permite que essa caixa envie como um alias seu (marcado como **Meus** em Configurações, [Seus endereços](settings.md#your-addresses)). Uma resposta a um e-mail recebido por esse alias começa por ele; um e-mail novo começa pelo endereço da sua caixa. Antes de enviar, o Gmail é consultado novamente: se não confirmar o endereço, nada é enviado.

A resposta entra na conversa do e-mail ao qual responde. Se ela for enviada de outra caixa sua, diferente daquela em que o e-mail chegou, a tarefa avisa antes do envio. Mesmo assim, a resposta entra na conversa original.

Depois que uma resposta é enviada, a conversa sai da sua caixa de entrada e recebe o marcador Adiado por alguns dias (3, a menos que a tarefa indique outro prazo). Depois, ela volta, ou volta antes se alguém responder. Ela nunca fica fora da caixa de entrada depois do prazo da tarefa: volta no dia útil anterior e, se vence hoje, fica na sua caixa de entrada. A revisão avisa antes do envio. Essa é uma regra da sua caixa de e-mail: se a resposta apenas promete que o trabalho será feito, a tarefa continua aberta.

Reaja uma vez por aqui a um e-mail direto enviado de um endereço pessoal do Gmail para o seu, quando sua conexão puder enviar. O Gmail entrega a reação como resposta e não é possível desfazê-la depois da entrega. E-mails de grupo, cópias ocultas e e-mails protegidos não têm seletor.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup.
2. Em **E-mail e agenda**, clique em **Conectar Google** e faça login. Na tela do Google, aparece Salesflare, responsável pela The Machine.
3. O Gmail e o Google Calendar são conectados juntos.

Se você se cadastrou com o Google e permitiu o acesso ao Gmail e ao Calendar nessa tela, eles são conectados automaticamente. Os e-mails só são enviados com sua aprovação.

Você também pode fazer isso no painel: **Conexões**, **E-mail**, selecione Gmail e clique em **Fazer login com o Google**. Ao terminar, você volta ao painel.

No seu próprio computador, depois que ele estiver [conectado à sua conta](friends.md#a-machine-on-your-own-computer):

1. No painel, abra **Conexões**, depois **E-mail**, e selecione Gmail.
2. Clique em **Fazer login com o Google** e entre na conta na aba que abrir. O Gmail e o Google Calendar são conectados juntos.

A conexão vincula a Machine à sua conta. O Gmail ainda precisa do próprio login do Google. Se uma conexão com o Gmail mostrar **Ainda não configurado**, clique em **Conectar Gmail** para autorizar o acesso. Até lá, ela fica aguardando e não é considerada uma sincronização com falha.

Se a Machine não estiver conectada à sua conta, ou se você estiver usando seu próprio cliente OAuth do Google, abra **Usar seu próprio app** nessa página ou execute `assistant connect gmail`. Clique em **Abrir o Google**, faça login e cole o endereço para o qual o Google redirecionar você. O Google Calendar do mesmo endereço também será conectado.

Talvez um administrador do Google Workspace precise permitir o app primeiro no Admin Console.

## Remover a conexão

- Em uma Machine hospedada: clique em **Desconectar** ao lado do endereço na sua página de configuração. Isso remove o Gmail e o Calendar desse endereço, e sua Machine esquece o login. Suas outras Machines mantêm as conexões. No painel, **Desconectar ↗** em Conexões leva você até essa página. **Reconectar** nessa página permite fazer login novamente sem sair do painel.
- No seu próprio computador: abra **Conexões**, selecione Gmail, clique em **Detalhes** e depois em **Desconectar**. A leitura é interrompida. O que já foi importado continua disponível. Quando nenhum outro serviço usar esse login do Google, ele será esquecido. Suas outras Machines mantêm as conexões.

## Desinstalar no Google

Na sua Conta do Google, abra Segurança, depois Suas conexões com apps e serviços de terceiros, e remova Salesflare (Fazer login com o Google ou hospedado) ou seu próprio app.
