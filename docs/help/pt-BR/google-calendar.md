---
title: Google Agenda
area: connections
summary: Suas reuniões, para você se preparar e fazer follow-up. Nada muda sem você tocar.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 1f6790b2877df070
---
## O que ela lê

Seus eventos dos últimos 7 dias e dos próximos 30 dias, incluindo eventos recorrentes. Eles aparecem na guia [Calendário](calendar.md) e ajudam nas tarefas sobre reuniões. Arquivos anexados a um convite são mantidos apenas como título e link.

## O que ela pode fazer

Nada por conta própria. Ela nunca responde a um convite e só convida pessoas depois que você aprova cada uma pelo nome e endereço.

Se o login tiver permissão para alterar agendas, você pode adicionar, alterar ou excluir um evento sem convidados, na sua agenda ou em uma agenda compartilhada que você possa editar. Cada alteração depende do seu toque: na seção [Calendário](calendar.md) ou em uma tarefa que ofereça essa opção. Um login feito por **Conectar Google** só permite leitura.

No seu próprio computador, uma tarefa também pode sugerir uma alteração em outra agenda dessa conta do Google, que não esteja em **Conexões**. Ela informa o nome da agenda e da conta, e nada muda até você tocar. Quando você pede a alteração, sua Machine também pode fazer isso diretamente.

Na sua própria agenda, você também pode convidar pessoas pelo formulário de [Calendário](calendar.md). O botão informa quantas pessoas receberão o convite, e o Google envia os convites quando você toca nele.

### Convidar pessoas por uma tarefa

Peça isso em uma tarefa, por exemplo: "coloque isso na quinta-feira às 3 e convide Sam". A tarefa mostra cada convidado com nome e endereço, e o botão informa quantos serão convidados: **Adicionar e convidar 2**. O Google envia o convite por e-mail depois que você aprova, nunca antes. Se os convidados, o horário ou o título do evento tiverem mudado, nada será enviado: a tarefa avisa, e você precisa pedir novamente.

- Ela também pode adicionar convidados a um evento que você organiza ou removê-los. Se um evento já tiver convidados, nenhuma outra alteração será feita por uma tarefa.
- Os convidados são pessoas das mensagens da tarefa ou alguém cujo nome ou endereço você informar. Se alguém tiver dois endereços ou duas pessoas tiverem o mesmo nome, ela pergunta qual você quer.
- Se o evento já estiver na sua agenda com alguns desses convidados, ela oferece a opção de adicionar os demais, para que ninguém receba o convite duas vezes.
- Em [Conversa](talk-live.md), a pergunta informa quem são os convidados, e você responde sim. Mais de cinco convidados ficam aguardando na tela.
- Isso funciona na sua própria agenda, quando o login tem permissão para alterá-la. Em uma agenda compartilhada com você, ela oferece o evento sem convidados e avisa. Não é possível alterar agendas do Outlook pela The Machine.

## Conectar

Em uma Machine hospedada, a conexão é feita junto com o Gmail: na página de configuração, em **E-mail e Calendário**, toque em **Conectar Google**.

No seu próprio computador, depois que ela estiver [vinculada à sua conta](friends.md#a-machine-on-your-own-computer), abra **Conexões**, depois **Calendário**, escolha Google Agenda e toque em **Fazer login com o Google**. A conexão é feita junto com o Gmail.

Com seu próprio app: execute `assistant connect calendar` ou abra **Usar seu próprio app**. Ela pergunta qual agenda deve ler.

## Remover

- Em uma Machine hospedada: toque em **Desconectar** ao lado do endereço na página de configuração. Isso remove o Gmail e o Calendário desse endereço.
- No seu próprio computador: abra **Conexões**, escolha a agenda, toque em **Detalhes** e depois em **Desconectar**.

## Desinstalar no Google

Na sua Conta do Google, abra Segurança, depois Suas conexões com apps e serviços de terceiros e remova o app. Consulte [Gmail](gmail.md).
