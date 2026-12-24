---
title: Google Calendar
area: connections
summary: Suas reuniões, para você chegar preparado e fazer follow-up. Nada muda sem seu toque.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: b0a93849ef62743a
---
## O que lê

Seus eventos dos últimos 7 dias até os próximos 30 dias, incluindo eventos recorrentes. Eles aparecem na guia [Calendário](calendar.md) e ajudam com tarefas relacionadas a uma reunião. Arquivos anexados a um convite são guardados apenas com o título e o link.

## O que pode fazer

Nada por conta própria. Nunca responde a convites e só convida as pessoas que você mesmo incluir.

Se o acesso permitir alterações na agenda, você poderá adicionar, alterar ou excluir um evento sem convidados, na sua própria agenda ou em uma agenda compartilhada que possa editar. Cada alteração depende do seu toque: na [Calendário](calendar.md) ou em uma tarefa que ofereça essa opção. Um acesso feito por **Conectar Google** permite apenas leitura.

Na sua própria agenda, você também pode convidar pessoas pelo formulário da [Calendário](calendar.md). O botão informa quantas pessoas receberão um convite, e o Google envia os convites quando você toca nele. Uma tarefa nunca convida ninguém.

## Conectar

Em uma Machine hospedada, a conexão é feita junto com o Gmail: na página de configuração, em **E-mail e Calendário**, toque em **Conectar Google**.

No seu próprio computador, depois de [parear com sua conta](friends.md#a-machine-on-your-own-computer): abra **Conexões**, depois **Calendário**, escolha Google Calendar e toque em **Fazer login com o Google**. A conexão é feita junto com o Gmail.

Com seu próprio app: execute `assistant connect calendar` ou abra **Usar seu próprio app**. Você poderá escolher qual calendário será lido.

## Remover

- Em uma Machine hospedada: toque em **Desconectar** ao lado do endereço na página de configuração. Isso remove o Gmail e o Calendário desse endereço.
- No seu próprio computador: abra **Conexões**, escolha o calendário, toque em **Detalhes** e depois em **Desconectar**.

## Remover no Google

Na sua Conta do Google, abra Segurança, depois Suas conexões com apps e serviços de terceiros e remova o app. Consulte [Gmail](gmail.md).
