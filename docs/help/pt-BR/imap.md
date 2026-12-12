---
title: Outro e-mail (IMAP)
area: connections
summary: E-mails de qualquer provedor com IMAP, como iCloud, Yahoo, Fastmail, Telenet ou do seu próprio domínio.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 94d50e5b6f908354
---
## O que ela lê

Sua caixa de entrada e a pasta Enviados: os últimos 7 dias quando você conecta a conta e, depois, todos os e-mails novos. Os novos e-mails chegam à sua Machine em segundos quando o provedor oferece suporte (a maioria oferece). Caso contrário, chegam em até 5 minutos. Os e-mails que você envia também são considerados, assim ela aprende como você escreve e o que prometeu. As outras pastas não são lidas.

Nada muda na sua caixa de e-mail, exceto por uma cópia do que a The Machine envia na pasta Enviados. Os e-mails não são marcados como lidos.

## O que ela pode fazer

Ela só envia e-mails depois que você toca em **Enviar**, pelo servidor de e-mail do seu provedor (SMTP), usando a mesma senha. Uma cópia fica na pasta Enviados. As respostas mantêm a conversa, e sua assinatura é a de **Configurações** ou, se não houver uma, a que aparece no fim dos e-mails que você enviou.

Uma reação com emoji do Gmail pode aparecer no e-mail. O IMAP não permite enviar reações por e-mail.

## Conectar

1. No painel, abra **Conexões**, depois **E-mail**, e escolha **Outro e-mail**.
2. Digite seu endereço de e-mail e sua senha.
3. Toque em **Conectar**.

Muitos provedores exigem uma senha de app para aplicativos de e-mail, em vez da sua senha normal. Crie uma nas configurações da conta do provedor:

- iCloud: uma senha específica para apps em account.apple.com.
- Yahoo: Account security, Generate app password.
- Fastmail: Settings, Privacy and security, App passwords.
- Telenet: sua senha normal de e-mail da Telenet.
- Zoho Mail com autenticação de dois fatores: uma senha específica para aplicativos na seção Security da sua conta Zoho.
- Proton Mail: execute o Proton Mail Bridge no mesmo computador e use a senha exibida pelo Bridge. Só funciona com a The Machine nesse mesmo computador. A The Machine mostra a impressão digital do certificado do Bridge e confia apenas nele.

As configurações do servidor já vêm preenchidas para a maioria dos provedores. Não encontrou o seu? Abra **Configurações do servidor** e digite as informações fornecidas pelo provedor para aplicativos de e-mail: os servidores IMAP e SMTP, as portas e o tipo de segurança (SSL/TLS ou STARTTLS). A The Machine nunca se conecta sem TLS.

Usa Gmail ou e-mail da Microsoft, inclusive em um domínio próprio? Escolha **Gmail** ou **Outlook**. O acesso é feito sem senha. Se você preencher os servidores deles em **Configurações do servidor**, eles também serão usados: a Microsoft não aceita mais senhas de aplicativos de e-mail.

Digitou um endereço do Microsoft 365? O formulário identifica isso e mostra **Entrar com a Microsoft** no lugar do campo de senha. A tela de acesso do Outlook será aberta. Se o endereço não for reconhecido em alguns segundos, o formulário de senha continuará disponível.

## Quando ela para de funcionar

- **O servidor de e-mail recusou a senha**: você mudou a senha ou a senha de app foi removida. Conecte a conta novamente com a senha nova.
- **O servidor de e-mail recusou a senha para envio**: nada foi enviado. Conecte a conta novamente. Se a senha continuar sendo recusada, confira o servidor SMTP em **Configurações do servidor**. Até lá, ela só lê os e-mails.
- **Não foi possível alcançar o servidor de e-mail**: ela tenta de novo automaticamente. Se continuar falhando, confira o nome do servidor em **Configurações do servidor**.
- **O certificado do servidor de e-mail é de** outro nome: em hospedagens compartilhadas, o servidor costuma responder com o próprio nome. Digite o nome mostrado em **Configurações do servidor**. A The Machine nunca ignora a verificação do certificado.

## Remover

Abra **Conexões**, escolha a conta, toque em **Detalhes** e depois em **Desconectar**. Ela para de ler os e-mails, mas o que já trouxe continua lá. Remova também a senha de app no provedor.
