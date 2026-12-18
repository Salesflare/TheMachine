---
title: Outro e-mail (IMAP)
area: connections
summary: E-mail de qualquer provedor com IMAP, como iCloud, Yahoo, Fastmail, Telenet ou seu próprio domínio.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: f2c704a3ee11c221
---
## O que ela lê

Sua caixa de entrada e a pasta Enviados: os últimos 7 dias quando você conecta, depois todas as mensagens novas. As mensagens novas chegam à sua Machine em segundos quando seu provedor oferece esse recurso (a maioria oferece); caso contrário, em até 5 minutos. As mensagens que você envia também contam, para ela aprender como você escreve e o que prometeu. As outras pastas não são lidas.

Nada na sua caixa de e-mail é alterado, exceto uma cópia do que sua Machine envia, que fica na pasta Enviados. As mensagens não são marcadas como lidas.

Ela também guarda o texto dos arquivos PDF, Word, Excel e PowerPoint anexados aos seus e-mails como conhecimento, nunca como tarefa. Veja [Arquivos no seu e-mail](gmail.md#files-in-your-email).

## O que ela pode fazer

Ela envia e-mails somente com sua aprovação, pelo servidor de e-mail do seu provedor (SMTP), usando a mesma senha. Uma cópia fica na pasta Enviados. As respostas mantêm a conversa, e sua assinatura é a das Configurações ou, se não houver, a que aparece no fim dos e-mails que você enviou.

Uma reação com emoji do Gmail pode aparecer no e-mail. O IMAP não envia reações por e-mail.

## Conectar

1. No painel, abra **Conexões**, depois **E-mail**, e escolha **Outro e-mail**.
2. Digite seu endereço de e-mail e sua senha.
3. Pressione **Conectar**.

Muitos provedores exigem uma senha de app para aplicativos de e-mail, em vez da sua senha normal. Crie uma nas configurações da conta do provedor:

- iCloud: crie uma senha específica para apps em account.apple.com.
- Yahoo: acesse Account security e escolha Generate app password.
- Fastmail: acesse Settings, Privacy and security e App passwords.
- Telenet: use sua senha normal do Telenet Mail.
- Zoho Mail com autenticação de dois fatores: crie uma senha específica para aplicativos na seção Security da sua conta Zoho.
- Proton Mail: execute o Proton Mail Bridge no mesmo computador e use a senha exibida pelo Bridge. Só funciona com sua Machine nesse mesmo computador. A The Machine mostra a impressão digital do certificado do Bridge e confia apenas nele.

As configurações do servidor são preenchidas automaticamente para a maioria dos provedores. Não encontrou o seu? Abra **Configurações do servidor** e digite os dados que seu provedor fornece para aplicativos de e-mail: os servidores IMAP e SMTP, as portas e o tipo de segurança (SSL/TLS ou STARTTLS). A The Machine nunca se conecta sem TLS.

Usa o Gmail ou o e-mail da Microsoft, inclusive em um domínio próprio? Escolha **Gmail** ou **Outlook**. O acesso é feito sem senha. Se você digitar os servidores deles em Configurações do servidor, esses dados também serão usados: a Microsoft não aceita mais senhas de aplicativos de e-mail.

Digitou um endereço do Microsoft 365? O formulário identifica isso e mostra **Entrar com a Microsoft** no lugar do campo de senha. Ele abre a página de acesso do Outlook. Se não encontrar a conta em alguns segundos, o formulário de senha continua disponível.

## Quando a conexão para de funcionar

- **O servidor de e-mail recusou a senha**: você alterou a senha ou a senha de app foi removida. Conecte a conta novamente com a nova senha.
- **O servidor de e-mail recusou a senha para envio**: nada foi enviado. Conecte a conta novamente. Se a senha continuar sendo recusada, confira o servidor SMTP em Configurações do servidor. Até lá, ela só lê as mensagens.
- **Não foi possível alcançar o servidor de e-mail**: a conexão é tentada novamente automaticamente. Se continuar falhando, confira o nome do servidor em Configurações do servidor.
- **O certificado do servidor de e-mail é de** outro nome: em hospedagens compartilhadas, o servidor costuma responder com o próprio nome. Digite o nome exibido em Configurações do servidor. A The Machine nunca ignora a verificação do certificado.

## Remover a conexão

**Conexões**, abra a conta, **Detalhes** e depois **Desconectar**. Ela para de ler as mensagens, mas o que já trouxe continua disponível. Remova também a senha de app no site do provedor.
