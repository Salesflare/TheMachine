---
title: Gmail
area: connections
summary: Lê seus e-mails e escreve rascunhos de resposta no seu estilo. Só envia um e-mail depois da sua aprovação.
covers: connector:gmail
code: onboarding.py, machine/sources/google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: bb09c7c8220a3648
---
## O que ela lê

Todos os seus e-mails: os dos últimos 7 dias quando você conecta, e depois todos os novos, enviados e recebidos. Os novos e-mails chegam à sua Machine em cerca de um minuto. Os e-mails que você envia também são considerados, para ela aprender como você escreve e o que prometeu.

Os e-mails que você recebe por um alias de envio mostram esse alias como remetente. Quando o Gmail marca como enviado um e-mail desse alias, ele aparece como seu.

E-mails de promoções, newsletters, atualizações e fóruns são examinados rapidamente primeiro: remetente, assunto e algumas palavras, vários de uma vez. Quando algum é importante, ele é lido por inteiro e pode virar uma tarefa. Nada é ignorado sem ser visto.

Uma reação com emoji do Gmail aparece como um pequeno emoji abaixo do e-mail ao qual ela reage, não como um e-mail separado. Nunca precisa de resposta e nunca vira uma tarefa.

## Arquivos nos seus e-mails

Sua Machine também guarda o texto dos arquivos PDF, Word, Excel e PowerPoint anexados aos seus e-mails, dividido em partes e com a indicação de onde cada parte aparece: uma página, um título, as células de uma planilha ou um slide. O trabalho de uma tarefa, o recurso Pergunte e uma IA conectada com **Mensagens** ativado recebem a parte que contém a resposta, junto com o nome do arquivo e o e-mail em que ele chegou.

- Um arquivo é uma fonte de informação, nunca uma tarefa por si só.
- Ele acompanha o e-mail: mantém a mesma classificação, Trabalho ou Pessoal (uma conversa pessoal em uma caixa de entrada de trabalho continua sendo Pessoal), segue as mesmas regras e é removido quando o e-mail é removido. É criptografado quando a proteção de mensagens está ativada.
- O mesmo arquivo em vários e-mails é lido uma só vez. Arquivos com mais de 10 MB, PDFs digitalizados e outros tipos de arquivo não são guardados.
- No Outlook e em outros serviços de e-mail (IMAP), só são lidos arquivos anexados a e-mails dos últimos 30 dias: essas caixas de entrada não informam quando você exclui e-mails mais antigos.
- Os arquivos dos novos e-mails são processados aos poucos em segundo plano. Depois da primeira análise, o mesmo acontece com os arquivos de e-mails mais antigos. O processo faz pausas, como em [Histórico](history.md). Nenhuma IA os lê.

## O que ela pode enviar

Um e-mail de uma tarefa, e só depois da sua aprovação. **Fazer** prepara um rascunho; **Revisar e enviar** abre o e-mail para você editar, e nada é enviado até você pressionar **Enviar agora**. **Fazer login com o Google** também pede ao Google permissão para enviar. Se você usar seu próprio app no seu próprio computador, o acesso é somente para leitura até você configurar o envio por conta própria.

O campo **De** durante a revisão mostra um seletor quando o Gmail permite que essa caixa de entrada envie e-mails usando um alias seu (marcado como **Meus** em **Configurações**, em [Seus endereços](settings.md#your-addresses)). Uma resposta a um e-mail recebido por esse alias começa com ele; e-mails novos começam com o endereço da sua caixa de entrada. Antes de enviar, o Gmail é consultado novamente. Se ele não confirmar o endereço, nada será enviado.

Uma resposta vai para a conversa do e-mail ao qual ela responde. Se ela for enviada de outra caixa de entrada sua, diferente daquela em que o e-mail chegou, a tarefa avisa antes do envio. Mesmo assim, a resposta vai para a conversa original.

Depois que uma resposta é enviada, a conversa sai da sua caixa de entrada e fica com o marcador Adiado por alguns dias (3, a menos que a tarefa indique outro período). Depois, ela volta, ou volta antes se alguém responder. Ela nunca fica fora da caixa de entrada depois do prazo da tarefa: volta no dia útil anterior e, se vencer hoje, permanece na caixa de entrada. A revisão avisa isso antes do envio. Essa é a sua caixa de entrada: se uma resposta apenas promete que o trabalho será feito, a tarefa continua aberta.

Envie uma reação por aqui, uma única vez, a um e-mail direto de um endereço pessoal do Gmail para o seu, quando sua conexão permitir o envio. O Gmail entrega a reação como uma resposta e não é possível desfazê-la depois da entrega. E-mails de grupo, com cópia oculta ou protegidos não têm seletor.

## Conectar

Em uma Machine hospedada:

1. Acesse sua página de configuração em app.themachine.computer/setup.
2. Em **E-mail e Agenda**, pressione **Conectar Google** e faça login. Na tela do Google, aparece Salesflare, a empresa que criou The Machine.
3. O Gmail e o Google Calendar são conectados juntos.

Se você se cadastrou com o Google e permitiu o acesso ao Gmail e ao Calendar nessa tela, eles serão conectados automaticamente. O envio só acontece com sua aprovação.

Ou, no painel: **Conexões**, **E-mail**, escolha Gmail e pressione **Fazer login com o Google**. Quando terminar, você voltará ao painel.

No seu próprio computador, depois que a Machine estiver [vinculada à sua conta](friends.md#a-machine-on-your-own-computer):

1. No painel, abra **Conexões**, depois **E-mail**, e escolha Gmail.
2. Pressione **Fazer login com o Google** e entre na conta na guia que abrir. O Gmail e o Google Calendar são conectados juntos.

A vinculação conecta a Machine à sua conta. O Gmail ainda precisa do próprio login do Google. Se uma conexão do Gmail mostrar **Ainda não configurado**, pressione **Conectar Gmail** para autorizar o acesso. Até lá, ela aguarda e não conta como uma sincronização com falha.

Se a Machine não estiver vinculada, ou se você usar seu próprio cliente OAuth do Google, abra **Usar seu próprio app** nessa página ou execute `assistant connect gmail`. Pressione **Abrir o Google**, faça login e cole o endereço para o qual o Google redirecionar você. O Google Calendar do mesmo endereço também será conectado.

Talvez um administrador do Google Workspace precise permitir o app primeiro, no Admin console.

## Desconectar

- Em uma Machine hospedada: pressione **Desconectar** ao lado do endereço na sua página de configuração. Isso remove o Gmail e o Calendar desse endereço, e sua Machine esquece o login. Suas outras Machines mantêm o acesso. No painel, **Desconectar ↗** em Conexões leva você até lá. **Reconectar** nessa página permite fazer login novamente sem sair do painel.
- No seu próprio computador: abra **Conexões**, selecione Gmail, depois **Detalhes** e **Desconectar**. A Machine para de ler os e-mails, mas mantém o que já importou. Ela esquece o login quando nenhuma outra conexão o estiver usando. Suas outras Machines mantêm o acesso.

## Remover o app no Google

Na sua Conta do Google, abra Segurança, depois Suas conexões com apps e serviços de terceiros, e remova Salesflare (Fazer login com o Google ou hospedado) ou seu próprio app.
