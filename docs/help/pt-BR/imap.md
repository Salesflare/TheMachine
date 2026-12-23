---
title: Outro e-mail (IMAP)
area: connections
summary: E-mails de qualquer provedor com IMAP, como iCloud, Yahoo, Fastmail, Telenet ou seu próprio domínio.
covers: connector:imap
code: imap_mail.py, machine/sending/smtp_mail.py, machine/sources/imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 66c4ef3e3147267a
---
## O que ela lê

Sua caixa de entrada e a pasta Enviados: os últimos 7 dias quando você conecta e, depois, todos os e-mails novos. Os e-mails novos chegam à sua Machine em segundos se o provedor oferecer suporte a isso (a maioria oferece); caso contrário, em até 5 minutos. Os e-mails que você envia também entram nessa conta, para ela aprender como você escreve e o que prometeu. As outras pastas não são lidas.

Nada muda na sua caixa de e-mail, exceto por uma cópia dos e-mails que a The Machine envia, na pasta Enviados. Os e-mails não são marcados como lidos.

Ela também guarda o texto dos arquivos PDF, Word, Excel e PowerPoint anexados aos seus e-mails como conhecimento, nunca como tarefa. Veja [Arquivos no seu e-mail](gmail.md#files-in-your-email).

## O que ela pode fazer

Ela só envia e-mails com sua aprovação, pelo servidor de e-mail do seu provedor (SMTP) e usando a mesma senha. Uma cópia vai para a pasta Enviados. As respostas mantêm a conversa, e ela usa a assinatura definida em Configurações ou, se não houver, a que aparece no fim dos e-mails que você envia.

Uma reação com emoji do Gmail pode aparecer no e-mail correspondente. O IMAP não permite enviar reações por e-mail.

## Conectar

1. No painel, abra **Conexões**, depois **E-mail**, e selecione **Outro e-mail**.
2. Digite seu endereço de e-mail e sua senha.
3. Clique em **Conectar**.

Muitos provedores exigem uma senha de app para aplicativos de e-mail, em vez da sua senha normal. Crie uma nas configurações da sua conta no provedor:

- iCloud: uma senha específica para apps em account.apple.com.
- Yahoo: Segurança da conta, Gerar senha de app.
- Fastmail: Configurações, Privacidade e segurança, Senhas de app.
- Telenet: sua senha normal de e-mail da Telenet.
- Zoho Mail com autenticação de dois fatores: uma senha específica para apps na seção Segurança da sua conta Zoho.
- Proton Mail: execute o Proton Mail Bridge no mesmo computador e use a senha que ele mostra. Só funciona com a The Machine nesse mesmo computador. A The Machine mostra a impressão digital do certificado do Bridge e confia somente nesse certificado.

As configurações do servidor já vêm preenchidas para a maioria dos provedores. Não encontrou o seu? Abra **Configurações do servidor** e digite os dados que seu provedor fornece para aplicativos de e-mail: os servidores IMAP e SMTP, as portas e a segurança (SSL/TLS ou STARTTLS). A The Machine nunca se conecta sem TLS.

Usa o Gmail ou o e-mail da Microsoft, inclusive no seu próprio domínio? Selecione **Gmail** ou **Outlook**. O acesso é feito sem senha. Se você informar os servidores deles em Configurações do servidor, também será direcionado para essas opções: a Microsoft não aceita mais senhas de aplicativos de e-mail.

Digitou um endereço do Microsoft 365? O formulário informa isso e mostra **Entrar com a Microsoft** no lugar do campo de senha. A tela de acesso do Outlook será aberta. Se o endereço não for identificado em alguns segundos, o formulário de senha continua disponível.

## Quando algo para de funcionar

- **O servidor de e-mail recusou a senha**: você mudou a senha ou a senha de app foi removida. Conecte a conta novamente com a senha nova.
- **O servidor de e-mail recusou a senha para envio**: nada foi enviado. Conecte a conta novamente. Se a senha continuar sendo recusada, confira o servidor SMTP em Configurações do servidor. Até resolver isso, ela só lê os e-mails.
- Se um erro de envio indicar um endereço, o servidor de e-mail recusou esse endereço, então nada foi enviado para ninguém. Corrija ou remova o endereço e tente enviar novamente.
- **O servidor de e-mail não está aceitando o envio agora**: ela tentou por uma hora e nada foi enviado. Toque em **Enviar novamente** mais tarde.
- **Não foi possível alcançar o servidor de e-mail**: ela tenta novamente automaticamente. Se continuar falhando, confira o nome do servidor em Configurações do servidor.
- **O certificado do servidor de e-mail corresponde a** outro nome: em hospedagens compartilhadas, o servidor costuma responder com o próprio nome. Digite o nome mostrado em Configurações do servidor. A The Machine nunca ignora a verificação do certificado.

## Remover a conta

**Conexões**, abra a conta, **Detalhes** e **Desconectar**. Ela para de ler os e-mails, mas o que já trouxe continua disponível. Remova também a senha de app no seu provedor.
