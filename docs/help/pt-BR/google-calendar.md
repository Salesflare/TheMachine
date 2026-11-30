---
title: Google Calendar
area: connections
summary: Suas reuniões, para você se preparar e fazer follow-up. Nada muda sem você tocar.
covers: connector:calendar
code: onboarding.py, google_api.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 61cfc2dcb28df876
---
## O que ela lê

Seus eventos dos últimos 7 dias até os próximos 30 dias, incluindo eventos recorrentes. Eles aparecem na guia [Calendário](calendar.md) e ajudam a criar tarefas relacionadas a reuniões. Arquivos anexados a um convite são armazenados apenas com o título e o link.

## O que ela pode fazer

Nada por conta própria. Ela nunca responde a um convite e só convida pessoas que você mesmo listar.

Se o login permitir alterações em calendários, você pode adicionar, alterar ou excluir eventos sem convidados, no seu calendário ou em um calendário compartilhado que possa editar. Você precisa tocar para confirmar cada alteração: no [Calendário](calendar.md) ou em uma tarefa que ofereça essa opção. Um login feito por **Conectar Google** só permite leitura.

No seu próprio calendário, você também pode convidar pessoas pelo formulário do [Calendário](calendar.md). O botão informa quantas pessoas receberão um convite, e o Google envia os convites quando você toca nele. Uma tarefa nunca convida ninguém.

## Conectar

Em uma Machine hospedada, a conexão é feita junto com o Gmail: na página de configuração, em **E-mail e calendário**, toque em **Conectar Google**.

No seu próprio computador, depois de [parear com sua conta](friends.md#a-machine-on-your-own-computer): abra **Conexões**, depois **Calendário**, escolha Google Calendar e toque em **Fazer login com o Google**. A conexão é feita junto com o Gmail.

Com seu próprio app: execute `assistant connect calendar` ou abra **Usar seu próprio app**. O app pergunta qual calendário deve ler.

## Remover

- Em uma Machine hospedada: toque em **Desconectar** ao lado do endereço na página de configuração. Isso remove o Gmail e o Calendário desse endereço.
- No seu próprio computador: abra **Conexões**, depois o calendário, toque em **Detalhes** e em **Desconectar**.

## Desinstalar no Google

Na sua Conta do Google, abra Segurança, depois Suas conexões com apps e serviços de terceiros e remova o app. Consulte [Gmail](gmail.md).
