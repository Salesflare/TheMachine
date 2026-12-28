---
title: Exchange Server
area: connections
summary: Reuniões de um Exchange Server da sua empresa (2013 a 2019 ou Subscription Edition). Somente leitura.
covers: connector:exchange
code: machine/sources/ews_calendar.py, machine/sources/calendar_setup.py
order: 16
translated: 13b3e249b4e7a640
---
## O que ele lê

Suas reuniões, com convidados, salas e anotações: a semana passada e o próximo mês quando você conecta, e depois cada alteração. Elas aparecem no Calendário e na preparação para reuniões.

É somente leitura: nunca adiciona, move ou remove reuniões. Ainda não lê e-mails do Exchange Server.

## Microsoft 365 ou Exchange Server?

O Exchange Server é executado na sua empresa. O Microsoft 365 (Exchange Online) é a nuvem da Microsoft: escolha **Outlook Calendar** para ele.

Digite seu endereço primeiro. Se ele estiver no Microsoft 365, o formulário informa isso e mostra **Entrar com a Microsoft** no lugar do campo de senha. A tela de entrada do Outlook Calendar é aberta, sem pedir senha. Se não encontrar em alguns segundos ou sua empresa tiver um servidor próprio, o formulário de senha continuará aparecendo.

## Conectar

1. No painel, abra **Conexões**, depois **Calendário**, e escolha **Exchange Server**.
2. Preencha seu endereço de e-mail de trabalho e sua senha do Windows.
3. Clique em **Conectar**.

O servidor é encontrado pelo seu endereço (Autodiscover). Não encontrou? Abra **Configurações do servidor** e digite o servidor que sua equipe de TI informa para o Outlook, como `mail.example.com`. Se você entrar com um nome diferente do seu endereço, digite-o como `DOMAIN\name` em **Nome de usuário**.

A conexão usa NTLM ou Basic, somente por https.

## Quando parar de funcionar

- **O servidor de calendário recusou a senha**: sua senha do Windows mudou. Conecte novamente.
- **Uma caixa de correio do Microsoft 365**: sua caixa de correio foi transferida para o Microsoft 365. Desconecte esta conta e conecte **Outlook Calendar**.
- **Não foi possível alcançar o servidor de calendário**: a conexão tenta novamente automaticamente. Alguns servidores só podem ser acessados pela rede da empresa ou por VPN.

## Remover

Abra **Conexões**, selecione o calendário, toque em **Detalhes** e depois em **Desconectar**. O que já foi importado continua lá.
