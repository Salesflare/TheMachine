---
title: Outro e-mail (IMAP)
area: connections
summary: E-mails de qualquer provedor com IMAP, como iCloud, Yahoo, Fastmail, Telenet ou do seu próprio domínio.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: f1b7e47f23568b5a
---
## O que ela lê

Sua caixa de entrada e a pasta Enviados: as mensagens dos últimos 7 dias quando você conecta a conta e, depois, todas as novas mensagens. As novas mensagens chegam à sua Machine em segundos se o provedor oferecer suporte a isso, como a maioria oferece. Caso contrário, chegam em até 5 minutos. As mensagens que você envia também contam, para que ela aprenda como você escreve e o que prometeu. As outras pastas não são lidas.

Nada muda na sua caixa de e-mail, exceto pela cópia das mensagens que a The Machine envia, na pasta Enviados. As mensagens não são marcadas como lidas.

Ela também guarda o texto dos arquivos PDF, Word, Excel e PowerPoint anexados aos seus e-mails como conhecimento, nunca como tarefa. Veja [Arquivos no seu e-mail](gmail.md#files-in-your-email).

## O que ela pode fazer

Ela só envia e-mails depois que você clica em Enviar, pelo servidor de e-mail do seu provedor (SMTP) e usando a mesma senha. Uma cópia fica na pasta Enviados. As respostas mantêm a conversa, e sua assinatura é a de Configurações ou, se não houver uma, a que aparece no final das mensagens que você enviou.

Uma reação com emoji do Gmail pode aparecer no e-mail correspondente. O IMAP não permite enviar reações a e-mails.

## Conectar

1. No painel, abra **Conexões**, depois **E-mail**, e escolha **Outro e-mail**.
2. Informe seu endereço de e-mail e sua senha.
3. Clique em **Conectar**.

Muitos provedores exigem uma senha de app para aplicativos de e-mail, em vez da sua senha normal. Crie uma nas configurações da sua conta no provedor:

- iCloud: uma senha específica para apps em account.apple.com.
- Yahoo: Segurança da conta, Gerar senha de app.
- Fastmail: Configurações, Privacidade e segurança, Senhas de app.
- Telenet: sua senha normal de e-mail da Telenet.
- Zoho Mail com autenticação de dois fatores: crie uma senha específica para aplicativos na sua conta Zoho, em Segurança.
- Proton Mail: execute o Proton Mail Bridge no mesmo computador e use a senha exibida pelo Bridge. Isso só funciona com a The Machine nesse mesmo computador. A The Machine mostra a impressão digital do certificado do Bridge e confia apenas nesse certificado.

As configurações do servidor são preenchidas automaticamente para a maioria dos provedores. Não encontrou o seu? Abra **Configurações do servidor** e informe os dados fornecidos pelo seu provedor para aplicativos de e-mail: os servidores IMAP e SMTP, as portas e o tipo de segurança (SSL/TLS ou STARTTLS). A The Machine nunca se conecta sem TLS.

Usa Gmail ou e-mail da Microsoft, inclusive em um domínio próprio? Escolha **Gmail** ou **Outlook**. Essas opções permitem entrar sem senha. As configurações de servidor que você informar em Configurações do servidor também serão usadas nelas: a Microsoft não aceita mais senhas de aplicativos de e-mail.

Informou um endereço do Microsoft 365? O formulário identifica isso e mostra **Entrar com a Microsoft** no lugar da senha. Essa opção abre a tela de entrada do Outlook. Se não identificar o endereço em alguns segundos, o campo de senha continua disponível.

## Quando a conexão é interrompida

- **O servidor de e-mail recusou a senha**: você alterou a senha ou a senha de app foi removida. Conecte a conta novamente com a nova senha.
- **O servidor de e-mail recusou a senha para envio**: nada foi enviado. Conecte a conta novamente. Se a senha continuar sendo recusada, confira o servidor SMTP em Configurações do servidor. Até lá, ela só vai ler seus e-mails.
- **Não foi possível alcançar o servidor de e-mail**: a The Machine tenta novamente automaticamente. Se continuar sem conseguir se conectar, confira o nome do servidor em Configurações do servidor.
- **O certificado do servidor de e-mail é de** outro nome: em hospedagens compartilhadas, é comum o servidor responder com o próprio nome. Informe o nome exibido em Configurações do servidor. A The Machine nunca ignora a verificação do certificado.

## Remover a conexão

**Conexões**, abra a conta, **Detalhes** e depois **Desconectar**. A The Machine para de ler os e-mails, mas mantém o que já importou. Remova também a senha de app no seu provedor.
