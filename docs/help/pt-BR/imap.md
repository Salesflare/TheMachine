---
title: Outro e-mail (IMAP)
area: connections
summary: E-mails de qualquer provedor com IMAP, como iCloud, Yahoo, Fastmail, Telenet ou do seu próprio domínio.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: c79df568c98adee5
---
## O que ela lê

Sua caixa de e-mail e a pasta Enviados: os últimos 7 dias ao conectar e, depois, todas as mensagens novas. As mensagens novas chegam à sua Machine em segundos quando o provedor oferece suporte a isso (a maioria oferece); caso contrário, em até 5 minutos. As mensagens que você envia também contam, para que ela aprenda como você escreve e o que prometeu. As outras pastas não são lidas.

Nada muda na sua caixa de e-mail, exceto por uma cópia do que a Machine envia na pasta Enviados. As mensagens não são marcadas como lidas.

## O que ela pode fazer

Ela envia e-mails somente depois que você toca em Enviar, pelo servidor de e-mail do seu provedor (SMTP) e com a mesma senha. Uma cópia fica na pasta Enviados. As respostas mantêm a conversa, e sua assinatura é a definida em Configurações ou, se não houver, a que aparece no fim dos e-mails enviados.

## Conectar

1. No painel, abra **Conexões**, depois **E-mail** e escolha **Outro e-mail**.
2. Informe seu endereço de e-mail e sua senha.
3. Toque em **Conectar**.

Muitos provedores exigem uma senha de aplicativo para apps de e-mail, em vez da sua senha normal. Crie uma nas configurações da conta do provedor:

- iCloud: crie uma senha específica para apps em account.apple.com.
- Yahoo: Segurança da conta, Gerar senha de aplicativo.
- Fastmail: Configurações, Privacidade e segurança, Senhas de aplicativos.
- Telenet: use sua senha normal do Telenet Mail.
- Zoho Mail com autenticação de dois fatores: crie uma senha específica para aplicativos na sua conta Zoho, em Segurança.
- Proton Mail: execute o Proton Mail Bridge no mesmo computador e use a senha que ele exibe. Isso só funciona com a The Machine nesse mesmo computador. Sua Machine mostra a impressão digital do certificado do Bridge e só confia nesse certificado.

As configurações do servidor são preenchidas automaticamente para a maioria dos provedores. Não encontrou as do seu provedor? Abra **Configurações do servidor** e informe os dados fornecidos para apps de e-mail: os servidores IMAP e SMTP, as portas e a segurança (SSL/TLS ou STARTTLS). A conexão com o servidor nunca é feita sem TLS.

Usa Gmail ou e-mail da Microsoft, inclusive no seu próprio domínio? Escolha **Gmail** ou **Outlook**. O acesso é feito sem senha. Os servidores informados em **Configurações do servidor** também são usados nesse caso: a Microsoft não aceita mais senhas de apps de e-mail.

Informou um endereço do Microsoft 365? O formulário avisa e mostra **Entrar com a Microsoft** no lugar da senha. Essa opção abre a tela de acesso do Outlook. Se o endereço não for encontrado em alguns segundos, o formulário de senha continua disponível.

## Quando para de funcionar

- **O servidor de e-mail recusou a senha**: você mudou a senha ou a senha de aplicativo foi removida. Conecte a conta novamente com a nova senha.
- **O servidor de e-mail recusou a senha para envio**: nada foi enviado. Conecte a conta novamente. Se a senha continuar sendo recusada, confira o servidor SMTP em Configurações do servidor. Até lá, a conta só lê mensagens.
- **Não foi possível alcançar o servidor de e-mail**: a conexão é tentada novamente automaticamente. Se continuar falhando, confira o nome do servidor em Configurações do servidor.
- **O certificado do servidor de e-mail é de** outro nome: em hospedagens compartilhadas, o servidor costuma responder com o próprio nome. Informe o nome exibido em Configurações do servidor. A Machine nunca ignora a verificação do certificado.

## Remover a conta

Abra **Conexões**, selecione a conta, toque em **Detalhes** e depois em **Desconectar**. A conta para de ler mensagens, mas o que ela já trouxe continua lá. Remova também a senha de aplicativo no provedor.
