---
title: Gmail
area: connections
summary: Lê seus e-mails e prepara rascunhos de resposta no seu jeito. Só envia um e-mail depois da sua aprovação.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 90401dd20d64c705
---
## O que ela lê

Todos os seus e-mails: os últimos 7 dias quando você conecta, depois tudo o que chegar ou for enviado. Os novos e-mails chegam à sua Machine em cerca de um minuto. Os e-mails que você envia também contam, assim ela aprende como você escreve e o que prometeu.

Os e-mails que você recebe por um alias de envio aparecem com o alias como remetente. Quando o Gmail marca como enviado um e-mail desse alias, ele aparece como seu.

E-mails de promoções, newsletters, atualizações e fóruns recebem uma olhada rápida primeiro: remetente, assunto e algumas palavras, vários de uma vez. Quando algum importa, ele é lido por completo e pode virar uma tarefa. Nada passa sem ser visto.

Uma reação com emoji do Gmail aparece como um pequeno emoji abaixo do e-mail ao qual ela reage, não como um e-mail separado. Ela nunca precisa de resposta e nunca vira uma tarefa.

## Arquivos nos seus e-mails

Sua Machine também guarda o texto de arquivos PDF, Word, Excel e PowerPoint anexados aos seus e-mails, dividido em partes e com a localização de cada parte: uma página, um título, as células de uma planilha ou um slide. O trabalho de uma tarefa, **Fazer** e uma IA conectada com **Mensagens** ativadas recebem a parte que responde à pergunta, junto com o nome do arquivo e o e-mail ao qual ele veio anexado.

- Um arquivo é conteúdo de referência, nunca uma tarefa por si só.
- Ele acompanha o e-mail: fica na mesma categoria, Trabalho ou Pessoal (uma conversa pessoal em uma caixa de trabalho continua como Pessoal), segue as mesmas regras e é removido quando o e-mail é removido. É criptografado quando a proteção de mensagens está ativada.
- O mesmo arquivo em vários e-mails é lido uma só vez. Arquivos com mais de 10 MB, PDFs digitalizados e outros tipos de arquivo não são armazenados.
- No Outlook e em outros serviços de e-mail (IMAP), só são lidos arquivos anexados a e-mails dos últimos 30 dias: essas caixas de e-mail não informam quando você apaga e-mails mais antigos.
- Os arquivos de e-mails novos chegam aos poucos, em segundo plano. Depois da primeira análise, chegam os dos e-mails mais antigos. A sincronização pausa como em [Histórico](history.md). Nenhuma IA lê esses arquivos.

## O que ela pode enviar

Um e-mail de uma tarefa, e só depois da sua aprovação. **Fazer** prepara um rascunho; **Revisar e enviar** abre o e-mail pronto para edição, e nada é enviado até você pressionar **Enviar agora**. **Fazer login com o Google** também pede ao Google permissão para enviar. Se você usar seu próprio app no seu computador, o acesso fica limitado à leitura até você configurar o envio por conta própria.

Em **De**, na tela de revisão, aparece um seletor quando o Gmail permite que essa caixa envie e-mails usando um alias seu (marcado como **Meus** em Configurações, em [Seus endereços](settings.md#your-addresses)). Uma resposta a um e-mail recebido por esse alias começa por ele; um novo e-mail começa pelo endereço da sua caixa de e-mail. Antes do envio, o Gmail é consultado novamente: se não confirmar o endereço, nada é enviado.

Uma resposta vai para a conversa do e-mail ao qual ela responde. Se ela for enviada por outra das suas caixas de e-mail, diferente daquela em que o e-mail chegou, a tarefa avisa antes do envio. Mesmo assim, a resposta vai para a conversa original.

Depois que uma resposta é enviada, a conversa sai da caixa de entrada e fica com o marcador Adiados por alguns dias (3, a menos que a tarefa indique outro prazo). Depois, ela volta, ou antes se alguém responder. Ela nunca fica fora da caixa de entrada depois do prazo da tarefa: volta no dia útil anterior e, se vencer hoje, permanece na caixa de entrada. A tela de revisão avisa isso antes do envio. Essa é a sua caixa de e-mail: uma resposta que só promete fazer o trabalho mantém a tarefa aberta.

Reaja por aqui a um e-mail direto de um endereço pessoal do Gmail para o seu, desde que sua conexão possa enviar. O Gmail envia a reação como resposta, e não é possível desfazê-la depois da entrega. E-mails em grupo, com cópia oculta ou protegidos não têm seletor.

## Conectar

Em uma Machine hospedada:

1. Acesse sua página de configuração em app.themachine.computer/setup.
2. Em **E-mail e calendário**, pressione **Conectar Google** e faça login. A tela do Google identifica a Salesflare, que desenvolve a The Machine.
3. O Gmail e o Google Calendar são conectados juntos.

Se você se inscreveu com o Google e permitiu o acesso ao Gmail e ao Calendar nessa tela, eles se conectam automaticamente. O envio só acontece quando você pressiona Enviar.

Ou, no painel: **Conexões**, **E-mail**, escolha Gmail e pressione **Fazer login com o Google**. Quando terminar, você voltará ao painel.

No seu próprio computador, depois que a Machine estiver [conectada à sua conta](friends.md#a-machine-on-your-own-computer):

1. No painel, abra **Conexões**, depois **E-mail**, e escolha Gmail.
2. Pressione **Fazer login com o Google** e entre na conta na guia que abrir. O Gmail e o Google Calendar são conectados juntos.

A conexão vincula a Machine à sua conta. O Gmail ainda precisa do próprio login do Google. Se uma conexão do Gmail mostrar **Ainda não configurado**, pressione **Conectar Gmail** para permitir o acesso. Até lá, ela fica aguardando e não conta como uma sincronização com falha.

Se a Machine não estiver conectada à sua conta ou se você estiver usando seu próprio cliente OAuth do Google, abra **Usar seu próprio app** nessa tela ou execute `assistant connect gmail`. Pressione **Abrir o Google**, faça login e cole o endereço para o qual o Google redirecionar você. O Google Calendar do mesmo endereço também será conectado.

Talvez um administrador do Google Workspace precise permitir o app primeiro, no Admin console.

## Remover a conexão

- Em uma Machine hospedada: pressione **Desconectar** ao lado do endereço na página de configuração. Isso remove o Gmail e o Calendar desse endereço, e sua Machine apaga os dados de login. As outras Machines mantêm os próprios dados. No painel, **Desconectar ↗** em Conexões leva você até essa página. **Reconectar** nessa página permite fazer login novamente sem sair do painel.
- No seu próprio computador: abra **Conexões**, selecione Gmail, **Detalhes** e **Desconectar**. A leitura é interrompida. O que já foi importado permanece. Quando nenhum outro serviço usar esse login do Google, ele será apagado. As outras Machines mantêm os próprios dados.

## Desinstalar no Google

Na sua Conta do Google, abra Segurança, depois Suas conexões com apps e serviços de terceiros, e remova Salesflare (Fazer login com o Google ou hospedada) ou seu próprio app.
