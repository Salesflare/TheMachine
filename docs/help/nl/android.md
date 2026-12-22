---
title: Android-meldingen
area: connections
summary: De meldingen en oproepen op je Android-telefoon, via de The Machine-app. Hij leest alleen mee.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: e266ad36d7db15d7
---
## Wat hij leest

De meldingen op je Android-telefoon, via de The Machine-app. Eenmalige codes en doorlopende meldingen, zoals muziek, worden niet ingelezen. Nieuwe e-mail- en chatmeldingen van een app die je Machine al via een eigen koppeling leest, zoals Gmail, Slack of Signal, worden ook niet ingelezen zolang die koppeling werkt. Oproepen, herinneringen en afspraken van die apps komen wel binnen.

Bij apps met meerdere accounts, zoals Gmail of Slack, worden alleen meldingen van het gekoppelde account niet ingelezen als de accountregel in de melding precies het adres of de werkruimte van dat account bevat. Zonder koppeling, of als er een probleem mee is, komen ze wel binnen. Meldingen die al zijn binnengekomen, blijven staan.

Berichten in de chat met de eigen Telegram-bot van je Machine zijn eigen meldingen. Ze worden bewaard, maar nooit gelezen voor to-do's en nooit getoond als bron van een to-do.

Meldingen van andere apps komen altijd binnen, waaronder WhatsApp, Teams, LinkedIn, X, Salesflare en Google Calendar. Hun koppelingen lezen namelijk maar een deel van de meldingen of kunnen niet zien voor welk account een melding is. Via de OpenClaw-app worden WhatsApp, Telegram, Signal en Discord niet ingelezen.

Nieuwe berichtmeldingen van LinkedIn, X, Teams en Intercom kunnen je Machine vragen de gekoppelde app eerder te controleren. Als hij een voorbeeld aan een LinkedIn-, X- of Teams-chat kan koppelen, toont hij het in de [Inbox](inbox.md) totdat het volledige bericht binnenkomt.

### Oproepen

De The Machine-app kan ook je oproepen doorsturen: inkomende, uitgaande, gemiste en geweigerde oproepen, met het nummer en het land, of de beller het nummer heeft afgeschermd, de contactnaam die je telefoon toont, het tijdstip, de duur en de bel-app als dat niet de telefoon-app zelf is.

Oproepen hebben een eigen koppeling, los van meldingen. Open in de app **Koppelingen**, tik op **Andere**, kies Android-oproepen en tik op **Toegang tot oproepgeschiedenis toestaan**. De app legt uit welke gegevens waarheen gaan. Daarna vraagt Android om toegang tot de oproepgeschiedenis. Bij een telefoon die alleen oproepen doorstuurt, staan de meldingen als uitgeschakeld. Je Machine vraagt je dan niet om ze in te schakelen.

Eerst worden de oproepen van de afgelopen 30 dagen opgehaald, daarna komen nieuwe oproepen op de achtergrond binnen. Oproepen verschijnen in de tijdlijn en worden op basis van hun nummer aan personen gekoppeld. Ze gaan alleen naar je Machine, nooit naar het Network.

Oproepen verschijnen op de kaart van je telefoon in **Koppelingen**, apart geteld van de meldingen. Bij Android-oproepen staat Verbonden, met de naam van de telefoon, zolang die telefoon oproepen doorstuurt. Met **Kaart openen** open je die kaart. Als je de toegang tot de oproepgeschiedenis uitschakelt, verdwijnt de status Verbonden zodra de telefoon de volgende keer verbinding maakt.

Stoppen kan door de toegang tot de oproepgeschiedenis voor de The Machine-app uit te schakelen in de Android-instellingen, of door de telefoon te verwijderen. Oproepen die al zijn binnengekomen, blijven staan.

## Wat hij kan doen

Niets op je telefoon. Hij leest alleen meldingen en, zodra je toestemming geeft, je oproepen.

## Koppelen

1. Installeer de The Machine-app vanuit Google Play en log in.
2. Open in de app **Koppelingen**, tik op **Andere**, kies Android-meldingen en tik op **Toegang tot meldingen toestaan**.
3. Schakel The Machine in op het scherm voor toegang tot meldingen van Android en ga terug naar de app. Op de pagina staat dan Verbonden.

Meldingen komen binnen zodra ze verschijnen. Als de telefoon offline is, bewaart de app ze en stuurt hij ze later door. De kaart krijgt de naam van het telefoonmodel en vermeldt Wachten op de telefoon totdat de telefoon voor het eerst iets doorstuurt.

Als je een Wear OS-horloge aan dezelfde Android-telefoon hebt gekoppeld, installeer je The Machine ook op het horloge voor spraakopnames, je to-do's en meetingnotities. Zie [Wear OS-app voor je horloge](wear-os.md).

### Of via de OpenClaw-app

Op een gehoste Machine:

1. Installeer OpenClaw vanuit Google Play op je telefoon.
2. Open in het dashboard **Koppelingen**, tik op **Andere**, kies Android-meldingen, tik op **Gebruik in plaats daarvan de OpenClaw-app** en daarna op **Toon een instelcode**.
3. Voeg in de OpenClaw-app een Gateway toe en scan de code. Tik daarna in het dashboard op **Goedkeuren**.
4. Geef toegang tot meldingen als de app daarom vraagt. Schakel daarna Meldingsgebeurtenissen doorsturen in bij de instellingen van de app, zodat meldingen binnenkomen zodra ze verschijnen en niet alleen bij de controle om de 10 minuten.

Op je eigen computer koppel je de telefoon in de OpenClaw-app en voer je daarna `assistant connect android` uit.

## Een telefoon verwijderen

In het dashboard: open **Koppelingen**, open Android en tik naast de telefoon op **Verwijderen**. De telefoon stopt meteen met doorsturen. Ook de gegevens die hij heeft verstuurd maar die nog niet zijn ingelezen, worden verwijderd. Wat al is binnengekomen, blijft staan. Om de telefoon opnieuw te koppelen, open je **Android-meldingen** onder **Nog een toevoegen** in de The Machine-app op de telefoon. Staat er **Wachten op de telefoon**, dan stelt **Opnieuw proberen** de koppeling opnieuw in.

## Telefoon niet verbonden

Open de The Machine-app op de telefoon. Staat er op de kaart dat toegang tot meldingen is uitgeschakeld, tik dan opnieuw op **Toegang tot meldingen toestaan** in de app.

Een telefoon die via de OpenClaw-app is gekoppeld: open de OpenClaw-app op de telefoon. Een nieuwe telefoon moet eerst worden gekoppeld:

- Op een gehoste Machine: tik op **Toon een instelcode** en scan die in de OpenClaw-app, zoals beschreven bij Koppelen.
- Op je eigen computer: voer `openclaw qr` uit in een terminal en scan daarna de code in de OpenClaw-app.

## Verbinding verwijderen

- In het dashboard: open **Koppelingen**, open Android, tik op **Details** en daarna op **Ontkoppelen**. Geen enkele telefoon stuurt dan nog gegevens door.
- Op een gehoste Machine kun je ook naast de telefoon op **Verwijderen** tikken op je installatiepagina.

## Verwijderen op de telefoon

Schakel toegang tot meldingen voor de The Machine-app uit in de Android-instellingen, of doe hetzelfde voor de OpenClaw-app. Je kunt de telefoon ook ontkoppelen in de OpenClaw-app. Schakel voor oproepen de toegang tot de oproepgeschiedenis voor de The Machine-app uit.
