---
title: Google Agenda
area: connections
summary: Suas reuniões, para você se preparar e fazer follow-up. Nada muda sem você tocar.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 6fa8137b21e893e8
---
## O que ele lê

Seus eventos dos últimos 7 dias até os próximos 30 dias, incluindo eventos recorrentes. Os dias seguintes só são lidos quando você os abre ou pergunta sobre eles. Um evento adicionado pela The Machine aparece na hora. Eles aparecem na guia [Calendário](calendar.md) e ajudam nas tarefas sobre uma reunião. Arquivos anexados a um convite são mantidos apenas como título e link.

## O que ele pode fazer

Nada por conta própria. Ele nunca responde a um convite e só convida pessoas depois que você aprova cada uma pelo nome e endereço.

Se a conexão permitir alterações em calendários, você poderá adicionar, alterar ou excluir eventos sem convidados, no seu calendário ou em um calendário compartilhado que possa editar. Cada alteração depende de um toque seu: na [Calendário](calendar.md) ou em uma tarefa que ofereça essa opção.

**Conectar Google**, **Entrar com o Google** e `assistant connect calendar` pedem ao Google apenas acesso de leitura. No seu computador, uma conexão com `gog` à qual você tenha dado acesso para alterar calendários poderá fazer alterações.

No seu computador, uma tarefa também pode oferecer uma alteração em outro calendário da sua conta do Google, que não esteja em **Conexões**. Ela informa o nome do calendário e da conta e nada muda até você tocar. Quando você pede a alteração diretamente, sua Machine também pode fazer isso na hora.

Com um login que permite fazer alterações, você também pode convidar pessoas pelo formulário de [Calendário](calendar.md). O botão informa quem receberá um convite, ou quantas pessoas, e o Google envia os convites quando você toca nele.

### Convidar pessoas por uma tarefa

Isso exige um login que permita fazer alterações. Peça isso em uma tarefa, por exemplo: “coloque isso na quinta-feira às 3 e convide Sam”. A tarefa mostra cada convidado com nome e endereço, e o botão informa quem ou quantas pessoas: **Adicionar e convidar Sam** ou **Adicionar e convidar 2**.

O Google envia o convite por e-mail depois que você aprova, não antes. Se os convidados, o horário ou o título do evento tiverem mudado desde então, nenhum convite será enviado: a tarefa informa isso, e você precisa pedir de novo.

- Ela também pode adicionar convidados a um evento que você organiza ou removê-los. Se um evento já tiver convidados, uma tarefa não fará mais nenhuma alteração nele.
- **Editar** permite [adicionar convidados ou removê-los](calendar.md) antes que qualquer convite seja enviado. Você também pode pedir isso no chat da tarefa, por exemplo: “convide Kim também”.
- Diga quem quer convidar do jeito que costuma falar: “convide Sam”, “convide minha filha também”. O endereço vem do seu [Graph](graph.md), então você não precisa informá-lo. Se houver vários endereços, ela usa aquele para o qual você já convidou essa pessoa antes. Se não houver, usa o endereço que vocês mais usam.
- Se várias pessoas puderem corresponder a um nome, ela escolhe alguém da sua família ou a pessoa de quem você claramente é mais próximo. Se ainda não tiver certeza, pergunta uma vez a quem você se refere e, enquanto isso, deixa o evento pronto com as outras pessoas.
- Vários eventos de uma vez, até 12, aparecem em uma única lista com um botão, por exemplo, **Adicionar 9 eventos e convidar 2**. A lista informa a data de cada evento. Se não for possível fazer algo, a linha correspondente explica o motivo, e o botão oferece tentar novamente só para esse evento.
- Se o evento já estiver no seu calendário com alguns desses convidados, ela oferece adicionar os demais para que ninguém receba o convite duas vezes.
- Em [Falar](talk-live.md), a pergunta informa os convidados, e você responde sim. Se houver mais de cinco convidados, eles ficam aguardando na tela.
- Funciona no seu calendário. Em um calendário compartilhado com você, ela oferece o evento sem convidados e avisa disso. Não é possível alterar calendários do Outlook pela The Machine.

## Conectar

Em uma Machine hospedada, a conexão é feita junto com o Gmail. Na página de configuração, em **E-mail e calendário**, toque em **Conectar Google**.

No seu computador, depois que ela estiver [pareada com sua conta](friends.md#a-machine-on-your-own-computer), abra **Conexões**, depois **Calendário**, escolha Google Agenda e toque em **Entrar com o Google**. A conexão é feita junto com o Gmail.

Com seu próprio app: execute `assistant connect calendar` ou abra **Usar seu próprio app**. O app perguntará qual calendário deve ler.

## Remover

- Em uma Machine hospedada: abra essa conexão em **Conexões**, toque em **Detalhes** e depois em **Desconectar**. Isso também remove o Gmail e o Calendário associados a esse endereço.
- No seu computador: abra **Conexões**, escolha o calendário, toque em **Detalhes** e depois em **Desconectar**.

## Desinstalar no Google

Na sua Conta do Google, abra Segurança, depois Suas conexões com apps e serviços de terceiros e remova o app. Consulte [Gmail](gmail.md).
