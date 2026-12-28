---
title: Outro e-mail (IMAP)
area: connections
summary: E-mails de qualquer provedor com IMAP, como iCloud, Yahoo, Fastmail, Telenet ou do seu próprio domínio.
covers: connector:imap
code: machine/sources/imap_mail.py, machine/sending/smtp_mail.py, machine/sources/imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 317aed59bd1697b4
---
## O que ela lê

Sua caixa de entrada e a pasta de enviados: os últimos 7 dias quando você conecta a conta e, depois, todas as mensagens novas. Os novos e-mails chegam à sua Machine em segundos quando o provedor oferece esse recurso, como a maioria, ou em até 5 minutos. Os e-mails que você envia também são considerados, para que ela aprenda como você escreve e o que prometeu. As outras pastas não são lidas.

Nada é alterado na sua caixa de e-mail, exceto por uma cópia do que a The Machine envia na sua pasta de enviados. Os e-mails não são marcados como lidos.

Ela também guarda o texto dos arquivos PDF, Word, Excel e PowerPoint anexados aos seus e-mails como conhecimento, nunca como tarefa. Veja [Arquivos nos seus e-mails](gmail.md#files-in-your-email).

## O que ela pode fazer

Ela só envia e-mails com sua aprovação, pelo servidor de e-mail do seu provedor (SMTP), usando a mesma senha. Uma cópia fica na sua pasta de enviados. As respostas mantêm a conversa, e sua assinatura é a que está em Configurações ou, se não houver, a que aparece no fim dos e-mails que você enviou.

Uma reação com emoji do Gmail pode aparecer no e-mail. O IMAP não consegue enviar reações a e-mails.

## Conectar

1. No painel, abra **Conexões**, depois **E-mail** e escolha **Outro e-mail**.
2. Informe seu endereço de e-mail e sua senha.
3. Selecione **Conectar**.

Muitos provedores exigem uma senha de app para aplicativos de e-mail, em vez da sua senha normal. Crie uma nas configurações da sua conta no provedor:

- iCloud: crie uma senha específica para apps em account.apple.com.
- Yahoo: acesse Account security e selecione Generate app password.
- Fastmail: acesse Settings, Privacy and security e App passwords.
- Telenet: use sua senha normal de e-mail da Telenet.
- Zoho Mail com autenticação de dois fatores: crie uma senha específica para aplicativos na seção Security da sua conta Zoho.
- Proton Mail: execute o Proton Mail Bridge no mesmo computador e use a senha exibida pelo Bridge. Só funciona com a The Machine nesse mesmo computador. A The Machine mostra a impressão digital do certificado do Bridge e confia somente nele.

As configurações do servidor são preenchidas automaticamente para a maioria dos provedores. Não encontrou o seu? Abra **Configurações do servidor** e informe os dados fornecidos pelo seu provedor para aplicativos de e-mail: os servidores IMAP e SMTP, as portas e o tipo de segurança (SSL/TLS ou STARTTLS). A The Machine nunca se conecta sem TLS.

Você usa Gmail ou e-mail da Microsoft, inclusive em um domínio próprio? Escolha **Gmail** ou **Outlook**. O login não exige senha. Se você informar os servidores deles em Configurações do servidor, também irá para esse login: a Microsoft não aceita mais senhas de aplicativos de e-mail.

Você informou um endereço do Microsoft 365? O formulário avisa e mostra **Entrar com a Microsoft** no lugar da senha. Essa opção abre o login do Outlook. Se isso não for detectado em alguns segundos, o formulário de senha continua disponível.

## Quando para de funcionar

- **O servidor de e-mail recusou a senha**: você mudou a senha ou a senha de app foi removida. Conecte a conta novamente usando a nova senha.
- **O servidor de e-mail recusou a senha para envio**: nada foi enviado. Conecte a conta novamente. Se a senha continuar sendo recusada, confira o servidor SMTP em Configurações do servidor. Até lá, a conta só lê e-mails.
- Se o erro ao enviar indicar um endereço, significa que o servidor de e-mail recusou esse endereço. Nada foi enviado para ninguém. Corrija ou remova o endereço e tente enviar novamente.
- **O servidor de e-mail não está aceitando mensagens agora**: ela tentou por uma hora, mas nada foi enviado. Toque em **Enviar novamente** mais tarde.
- **Não foi possível alcançar o servidor de e-mail**: ela tentará novamente automaticamente. Se o problema continuar, confira o nome do servidor em Configurações do servidor.
- **O certificado do servidor de e-mail é para** outro nome: em hospedagens compartilhadas, o servidor costuma responder com o próprio nome. Informe o nome exibido em Configurações do servidor. A The Machine nunca ignora a verificação do certificado.

## Remover a conta

Abra **Conexões**, selecione a conta e toque em **Detalhes** e depois em **Desconectar**. A conta para de ler e os dados que ela já trouxe continuam disponíveis. Remova também a senha de app no seu provedor.
