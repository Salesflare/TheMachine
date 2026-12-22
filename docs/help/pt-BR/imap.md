---
title: Outro e-mail (IMAP)
area: connections
summary: E-mails de qualquer provedor com IMAP, como iCloud, Yahoo, Fastmail, Telenet ou do seu próprio domínio.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 6236ae213c0f5607
---
## O que ela lê

Sua caixa de entrada e a pasta Enviados: os últimos 7 dias quando você conecta a conta e, depois, todas as mensagens novas. Os e-mails novos chegam à sua Machine em segundos se o provedor oferecer suporte a isso, como acontece com a maioria. Caso contrário, chegam em até 5 minutos. Os e-mails que você envia também são incluídos, para ela aprender como você escreve e o que prometeu. As outras pastas não são lidas.

Nada muda na sua caixa de e-mail, exceto por uma cópia do que a The Machine envia, que fica na pasta Enviados. Os e-mails não são marcados como lidos.

Ela também guarda como conhecimento, nunca como tarefa, o texto dos arquivos PDF, Word, Excel e PowerPoint anexados aos seus e-mails. Veja [Arquivos nos seus e-mails](gmail.md#files-in-your-email).

## O que ela pode fazer

Ela só envia e-mails com sua aprovação, pelo servidor de e-mail do seu provedor (SMTP), usando a mesma senha. Uma cópia fica na pasta Enviados. As respostas mantêm a conversa, e sua assinatura é a definida em Configurações ou, se não houver uma, a que aparece no fim dos e-mails que você enviou.

Uma reação com emoji do Gmail pode aparecer no e-mail. O IMAP não consegue enviar reações por e-mail.

## Conectar a conta

1. No painel, abra **Conexões**, depois **E-mail** e escolha **Outro e-mail**.
2. Informe seu endereço de e-mail e sua senha.
3. Toque em **Conectar**.

Muitos provedores exigem uma senha de app para aplicativos de e-mail, em vez da sua senha normal. Crie uma nas configurações da sua conta do provedor:

- iCloud: crie uma senha específica para apps em account.apple.com.
- Yahoo: acesse Segurança da conta e selecione Gerar senha de app.
- Fastmail: acesse Configurações, Privacidade e segurança, Senhas de app.
- Telenet: use sua senha normal de e-mail da Telenet.
- Zoho Mail com autenticação de dois fatores: crie uma senha específica para aplicativos na seção Segurança da sua conta Zoho.
- Proton Mail: execute o Proton Mail Bridge no mesmo computador e use a senha exibida pelo Bridge. Ele só funciona com a The Machine nesse mesmo computador. A The Machine mostra a impressão digital do certificado do Bridge e confia apenas nesse certificado.

As configurações do servidor já são preenchidas para a maioria dos provedores. Não encontrou o seu? Abra **Configurações do servidor** e informe os dados que seu provedor fornece para aplicativos de e-mail: os servidores IMAP e SMTP, as portas e o tipo de segurança (SSL/TLS ou STARTTLS). A The Machine nunca se conecta sem TLS.

Usa o Gmail ou o e-mail da Microsoft, mesmo com seu próprio domínio? Escolha **Gmail** ou **Outlook**. O login é feito sem senha. Se você inserir os servidores desses provedores em Configurações do servidor, eles também serão direcionados para essa opção: a Microsoft não aceita mais senhas de aplicativos de e-mail.

Você informou um endereço do Microsoft 365? O formulário identifica isso e mostra **Entrar com a Microsoft** no lugar do campo de senha. Essa opção abre o login do Outlook. Se o endereço não for identificado em alguns segundos, o formulário de senha continuará disponível.

## Quando ela para de funcionar

- **O servidor de e-mail recusou a senha**: você mudou a senha ou a senha de app foi removida. Conecte a conta novamente com a nova senha.
- **O servidor de e-mail recusou a senha para envio**: nenhum e-mail foi enviado. Conecte a conta novamente. Se o servidor continuar recusando, confira o servidor SMTP em Configurações do servidor. Até lá, ela só lê os e-mails.
- Se um envio falhar e indicar um endereço, significa que o servidor recusou o e-mail. Nada foi enviado para ninguém. Corrija ou remova esse endereço e tente enviar novamente.
- **O servidor de e-mail não está aceitando mensagens agora**: ela tentou enviar por uma hora, mas nada foi enviado. Toque em **Enviar novamente** mais tarde.
- **Não foi possível alcançar o servidor de e-mail**: ela tenta novamente automaticamente. Se o problema continuar, confira o nome do servidor em Configurações do servidor.
- O certificado do servidor de e-mail é de outro nome: isso costuma acontecer em hospedagens compartilhadas, que respondem com o próprio nome do servidor. Informe o nome exibido em Configurações do servidor. A The Machine nunca ignora a verificação do certificado.

## Remover a conta

Acesse **Conexões**, abra a conta, toque em **Detalhes** e depois em **Desconectar**. Ela para de ler os e-mails, mas o que já foi importado permanece. Remova também a senha de app no site do seu provedor.
