---
title: Gmail
area: connections
summary: Lê seus e-mails e prepara respostas no seu tom. Só envia um e-mail depois da sua aprovação.
covers: connector:gmail
code: onboarding.py, machine/sources/google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: c7d1546a0af4a304
---
## O que ela lê

Todos os seus e-mails: os dos últimos 7 dias quando você conecta, depois todas as mensagens novas, enviadas e recebidas. As mensagens novas chegam à sua Machine em cerca de um minuto. Os e-mails que você envia também contam, assim ela aprende como você escreve e o que prometeu.

Os e-mails que você recebe de um alias de envio aparecem com o alias como remetente. Quando o Gmail marca um e-mail desse alias como enviado, ele aparece como seu.

E-mails de Promoções, newsletters, Atualizações e Fóruns são analisados rapidamente primeiro: remetente, assunto e algumas palavras, vários de uma vez. Quando um deles é importante, ele é lido por inteiro e pode virar uma tarefa. Nenhum passa despercebido.

Uma reação com emoji do Gmail aparece como um emoji pequeno abaixo do e-mail ao qual ela se refere, não como um e-mail separado. Ela nunca precisa de resposta e nunca vira uma tarefa.

## Arquivos nos seus e-mails

Sua Machine também guarda o texto de arquivos PDF, Word, Excel e PowerPoint anexados aos seus e-mails, dividido em partes e com a localização de cada parte: uma página, um título, as células de uma planilha ou um slide. O trabalho de uma tarefa, Perguntar e uma IA conectada com **Mensagens** ativadas recebem a parte que responde à pergunta, junto com o nome do arquivo e o e-mail ao qual ele veio anexado.

- Um arquivo é uma fonte de conhecimento, nunca uma tarefa por si só.
- Ele acompanha o e-mail: mantém a mesma classificação, Trabalho ou Pessoal (uma conversa pessoal em uma caixa de e-mails de trabalho continua como Pessoal), segue as mesmas regras e é removido junto com o e-mail. É criptografado quando a proteção de mensagens está ativada.
- O mesmo arquivo recebido em vários e-mails é lido uma só vez. Arquivos com mais de 10 MB, PDFs digitalizados e outros tipos de arquivo não são guardados.
- Do Outlook e de outros serviços de e-mail (IMAP), só são lidos arquivos de e-mails dos últimos 30 dias: essas caixas de e-mail não informam quando você apaga mensagens mais antigas.
- Os arquivos dos e-mails novos chegam aos poucos, em segundo plano. Depois da primeira análise, chegam os arquivos dos e-mails mais antigos. A leitura é pausada como em [Histórico](history.md). Nenhuma IA lê esses arquivos.

## O que ela pode enviar

Um e-mail de uma tarefa, e só depois da sua aprovação. **Fazer** prepara um rascunho; **Revisar e enviar** abre o e-mail pronto para edição, e nada é enviado até você tocar em **Enviar agora**. **Entrar com o Google** também pede ao Google permissão para enviar. Se você usar seu próprio app no seu próprio computador, o login permite apenas a leitura até você configurar o envio por conta própria.

Em **De**, na tela de revisão, há um seletor quando o Gmail permite que essa caixa de e-mails envie mensagens por um alias seu (um marcado como **Meus** em Configurações, [Seus endereços](settings.md#your-addresses)). Uma resposta a um e-mail recebido por esse alias começa por ele; um e-mail novo começa pelo endereço da sua caixa de e-mails. Logo antes do envio, o Gmail é consultado novamente. Se não confirmar o endereço, nada será enviado.

A resposta fica na conversa do e-mail ao qual ela responde. Se for enviada de outra caixa de e-mails sua, e não daquela em que o e-mail chegou, a tarefa avisa antes do envio. Mesmo assim, a resposta fica na conversa da outra pessoa.

Depois que uma resposta é enviada, a conversa sai da sua caixa de entrada e recebe o marcador Adiada por alguns dias (3, a menos que a tarefa diga outra coisa). Ela volta depois desse prazo ou antes, se alguém responder. Ela nunca fica fora da caixa de entrada depois do prazo da tarefa: volta no dia útil anterior. Se vence hoje, fica na sua caixa de entrada. A tela de revisão avisa antes do envio. Isso vale para a sua caixa de e-mails: uma resposta que apenas promete fazer o trabalho mantém a tarefa aberta.

Reaja uma vez por aqui a um e-mail direto de um endereço pessoal do Gmail para o seu, quando sua conexão puder enviar. O Gmail envia a reação como resposta, e não é possível desfazê-la depois do envio. E-mails em grupo, com cópia oculta ou protegidos não têm seletor.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup.
2. Em **E-mail e agenda**, toque em **Conectar Google** e faça login. A tela do Google identifica Salesflare, responsável pela The Machine.
3. O Gmail e o Google Agenda são conectados juntos.

Se você se cadastrou com o Google e permitiu o acesso ao Gmail e ao Calendar nessa tela, eles se conectam automaticamente. O envio só acontece com a sua aprovação.

Ou, no painel: **Conexões**, **E-mail**, escolha Gmail e toque em **Entrar com o Google**. Quando terminar, você volta ao painel.

No seu próprio computador, depois de [parear sua Machine com sua conta](friends.md#a-machine-on-your-own-computer):

1. No painel, abra **Conexões**, depois **E-mail**, e escolha Gmail.
2. Toque em **Entrar com o Google** e faça login na aba que abrir. O Gmail e o Google Agenda são conectados juntos.

O pareamento vincula sua Machine à sua conta. O Gmail ainda precisa de um login próprio do Google. Se uma conexão do Gmail mostrar **Ainda não configurado**, toque em **Conectar Gmail** nela para conceder acesso. Até lá, ela fica aguardando e não conta como uma sincronização com falha.

Prefere não parear? Use seu próprio cliente OAuth do Google: abra **Usar seu próprio app** ali ou execute `assistant connect gmail`. Toque em **Abrir o Google** e faça login. O Google Agenda do mesmo endereço também é conectado.

No app da The Machine, no celular ou computador, e em um navegador no próprio computador da Machine, a conexão é feita automaticamente depois que você permite o acesso.

Em outro navegador, toque em **Abrir no app da The Machine**. A configuração continua por lá, e a página que você deixou continua automaticamente. Não tem o app neste dispositivo? Toque em **Baixar o app** ou em **Colar um endereço**. Permita o acesso, copie o endereço da página que não abriu e cole no painel.

Fechou a página do Google ou voltou tarde? A configuração ainda está aberta. Toque em **Abrir o Google de novo**.

Talvez um administrador do Google Workspace precise permitir o app primeiro, no Admin console.

## Desconectar

- Em uma Machine hospedada: toque em **Desconectar** ao lado do endereço na página de configuração. Isso remove o Gmail e o Calendar desse endereço, e sua Machine esquece o login. Suas outras Machines continuam conectadas. No painel, **Desconectar ↗** em Conexões leva você até lá. **Reconectar**, também em Conexões, permite fazer login de novo sem sair do painel.
- No seu próprio computador: abra **Conexões**, selecione Gmail, toque em **Detalhes** e depois em **Desconectar**. A leitura é interrompida. O que já foi importado continua disponível. Quando nenhum outro serviço usar esse login do Google, ele será esquecido. Suas outras Machines continuam conectadas.

## Desinstalar no Google

Na sua Conta do Google, abra Segurança, depois Suas conexões com apps e serviços de terceiros, e remova Salesflare (se você usou Fazer login com o Google ou tem uma Machine hospedada) ou seu próprio app.
