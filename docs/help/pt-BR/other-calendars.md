---
title: iCloud e outros calendários (CalDAV)
area: connections
summary: Reuniões do iCloud Calendar ou de qualquer calendário CalDAV, como Fastmail, Nextcloud ou Zoho. Somente leitura.
covers: connector:icloud_calendar, connector:caldav
code: machine/sources/caldav_calendar.py, machine/sources/ical.py, machine/sources/calendar_setup.py
order: 14
translated: 265ca7be3a970814
---
## O que é lido

Suas reuniões, com participantes, salas e observações: a semana anterior e o mês seguinte à conexão e, depois, todas as alterações. Elas aparecem no Calendário e na preparação para reuniões, como as reuniões do Google ou do Outlook. Todos os calendários da conta são lidos, ou apenas aquele que você indicar.

A conexão é somente para leitura: ela nunca adiciona, move ou remove reuniões.

## Conectar ao iCloud Calendar

1. Crie uma senha específica para apps em [appleid.apple.com](https://appleid.apple.com), em **Início de sessão e segurança**. A senha que você criou para o iCloud Mail também funciona.
2. No painel, abra **Conexões**, depois **Calendário**, e escolha **iCloud Calendar**.
3. Informe seu ID Apple e a senha específica para apps. Depois, toque em **Conectar**.

## Conectar outro calendário

1. Abra **Conexões**, depois **Calendário**, e escolha **Outro calendário**.
2. Informe seu endereço de e-mail e sua senha. Muitos provedores exigem uma senha de app, criada nas configurações da sua conta.
3. Toque em **Conectar**.

O servidor é detectado automaticamente no Fastmail, Yahoo, Zoho e em servidores que anunciam o próprio endereço. Se o seu não for encontrado, abra **Configurações do servidor** e informe o endereço CalDAV, como `nextcloud.example.com/remote.php/dav`. A opção **Só este calendário** lê apenas o calendário com o nome informado.

Para calendários do Google ou da Microsoft, escolha **Google Agenda** ou **Outlook Calendar**.

## Quando parar de funcionar

- **O servidor de calendário recusou a senha**: você alterou a senha ou a senha de app foi removida. Conecte o calendário novamente com uma nova senha.
- **Não foi possível alcançar o servidor de calendário**: a conexão é tentada novamente automaticamente. Se continuar falhando, confira o endereço em **Configurações do servidor**.

## Remover o calendário

Abra **Conexões**, escolha o calendário e toque em **Detalhes** e depois em **Desconectar**. O que já foi importado permanece. Remova também a senha de app no site do provedor.
