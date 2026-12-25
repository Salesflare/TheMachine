---
title: Google Calendar
area: connections
summary: Suas reuniões, para você se preparar e fazer follow-up. Nada muda sem você tocar na tela.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 8c52314dfe5009eb
---
## O que ela lê

Seus eventos dos últimos 7 dias até os próximos 30, incluindo eventos recorrentes. Eles aparecem na aba [Calendário](calendar.md) e ajudam a criar tarefas relacionadas a uma reunião. Arquivos anexados a um convite são mantidos apenas como título e link.

## O que ela pode fazer

Nada por conta própria. Ela nunca responde a um convite e só convida as pessoas que você indicar.

Se o login tiver permissão para editar agendas, você poderá adicionar, alterar ou excluir um evento sem convidados, na sua própria agenda ou em uma agenda compartilhada que possa editar. Você precisa tocar para confirmar cada alteração: na [Calendário](calendar.md) ou em uma tarefa que ofereça essa opção. Um login feito por **Conectar Google** só permite a leitura.

No seu próprio computador, uma tarefa também pode oferecer a opção de alterar outro calendário nessa conta do Google, que não esteja em **Conexões**. Ela informa o nome do calendário e da conta, e nada muda até você tocar na tela. Quando você pedir a alteração, sua Machine também poderá fazê-la diretamente.

Na sua própria agenda, você também pode convidar pessoas pelo formulário de [Calendário](calendar.md). O botão informa quantas pessoas receberão um convite, e o Google envia os convites quando você toca nele. Uma tarefa nunca convida ninguém.

## Conectar

Em uma Machine hospedada, ela se conecta junto com o Gmail: na página de configuração, em **E-mail e calendário**, toque em **Conectar Google**.

No seu próprio computador, depois que ela estiver [pareada com sua conta](friends.md#a-machine-on-your-own-computer), abra **Conexões**, depois **Calendário**, selecione Google Calendar e toque em **Fazer login com o Google**. Ela se conecta junto com o Gmail.

Com seu próprio app: execute `assistant connect calendar` ou abra **Usar seu próprio app**. Ela perguntará qual calendário deve ler.

## Remover

- Em uma Machine hospedada: toque em **Desconectar** ao lado do endereço na página de configuração. Isso remove o Gmail e o Calendário desse endereço.
- No seu próprio computador: abra **Conexões**, selecione o calendário, toque em **Detalhes** e depois em **Desconectar**.

## Desinstalar no Google

Na sua Conta do Google, abra Segurança, depois Suas conexões com apps e serviços de terceiros e remova o app. Consulte [Gmail](gmail.md).
