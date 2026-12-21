---
title: Android-meldingen
area: connections
summary: De meldingen en oproepen op je Android-telefoon, via de The Machine-app. Hij leest alleen mee.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 0f4453c2579c9e1d
---
## Wat wordt gelezen

De meldingen op je Android-telefoon, via de The Machine-app. Eenmalige codes worden niet doorgestuurd, net als meldingen die blijven terugkomen, zoals muziek. Nieuwe e-mail- en chatmeldingen van apps die je Machine al via een eigen koppeling leest, zoals Gmail, Slack of Signal, worden ook niet doorgestuurd zolang die koppeling werkt. Oproepen, herinneringen en afspraken van die apps komen wel binnen.

Bij apps met meerdere accounts, zoals Gmail of Slack, worden alleen meldingen van het gekoppelde account niet doorgestuurd als het accountadres of de werkruimte in de melding precies overeenkomt met dat account. Zonder koppeling, of als er een probleem mee is, komen ze wel binnen. Meldingen die al zijn binnengekomen, blijven staan.

Meldingen van andere apps komen altijd binnen, ook die van WhatsApp, Teams, LinkedIn, X, Salesflare en Google Calendar. Hun koppelingen lezen namelijk maar een deel van de meldingen, of kunnen niet zien voor welk account een melding is. Via de OpenClaw-app worden meldingen van WhatsApp, Telegram, Signal en Discord niet doorgestuurd.

Nieuwe berichtmeldingen van LinkedIn, X, Teams en Intercom kunnen je Machine vragen om de gekoppelde app eerder te controleren. Als hij een voorbeeldbericht kan koppelen aan een chat in LinkedIn, X of Teams, toont hij het in de [Inbox](inbox.md) totdat het volledige bericht binnenkomt.

### Oproepen

De The Machine-app kan ook je oproepen doorsturen: inkomende, uitgaande, gemiste en geweigerde oproepen, met het nummer en het land, of de beller zijn nummer heeft afgeschermd, de contactnaam die je telefoon toont, het tijdstip, de duur en de bel-app als dat niet de telefoonapp zelf is.

Oproepen hebben een eigen koppeling, los van meldingen. Open in de app **Koppelingen**, tik op **Andere**, kies Android-oproepen en tik op **Toegang tot oproepgeschiedenis toestaan**. De app legt uit wat waarheen wordt gestuurd. Daarna vraagt Android om toegang tot de oproepgeschiedenis. Een telefoon die alleen oproepen doorstuurt, toont meldingen als uitgeschakeld. Je Machine vraagt je niet om die in te schakelen.

Eerst worden de oproepen van de afgelopen 30 dagen doorgestuurd, daarna komen nieuwe oproepen op de achtergrond binnen. Oproepen verschijnen in de tijdlijn en worden op basis van hun nummer aan personen gekoppeld. Ze gaan alleen naar je Machine, nooit naar het Network.

Oproepen verschijnen op de kaart van je telefoon in **Koppelingen**, apart van de meldingen. Bij Android-oproepen staat Verbonden, samen met de naam van de telefoon, zolang die telefoon oproepen doorstuurt. Met **Kaart openen** open je die kaart. Als je de toegang tot de oproepgeschiedenis uitschakelt, staat er niet meer Verbonden zodra de telefoon de volgende keer contact maakt.

Je kunt het stoppen door de toegang tot de oproepgeschiedenis voor de The Machine-app uit te schakelen in de Android-instellingen, of door de telefoon te verwijderen. Oproepen die al zijn binnengekomen, blijven staan.

## Wat kan de app doen?

Niets op je telefoon. Hij leest alleen meldingen en, nadat je toestemming geeft, je oproepen.

## Koppelen

1. Installeer de The Machine-app via Google Play en log in.
2. Open in de app **Koppelingen**, tik op **Andere**, kies Android-meldingen en tik op **Toegang tot meldingen toestaan**.
3. Schakel The Machine in op het Android-scherm voor toegang tot meldingen en ga daarna terug naar de app. Op de pagina staat dan Verbonden.

Meldingen komen binnen zodra ze verschijnen. Als de telefoon offline is, bewaart de app ze en stuurt ze later door. De kaart krijgt de naam van het telefoonmodel en toont Wachten op de telefoon totdat de telefoon voor het eerst iets doorstuurt.

Als je een Wear OS-horloge aan dezelfde Android-telefoon hebt gekoppeld, installeer je The Machine ook op het horloge voor spraakopnames, je to-do's en meetingnotities. Zie [Wear OS-app voor je horloge](wear-os.md).

### Of via de OpenClaw-app

Op een gehoste Machine:

1. Installeer OpenClaw via Google Play op je telefoon.
2. Open in het dashboard **Koppelingen**, tik op **Andere**, kies Android-meldingen, tik op **Gebruik in plaats daarvan de OpenClaw-app** en daarna op **Toon een instelcode**.
3. Voeg in de OpenClaw-app een Gateway toe en scan de code. Tik daarna in het dashboard op **Goedkeuren**.
4. Geef de app toegang tot meldingen wanneer daarom wordt gevraagd. Schakel daarna Doorschakelen van meldingsgebeurtenissen in via de instellingen van de app, zodat meldingen binnenkomen zodra ze verschijnen en niet pas bij de controle om de 10 minuten.

Op je eigen computer koppel je de telefoon in de OpenClaw-app en voer je daarna `assistant connect android` uit.

## Een telefoon verwijderen

In het dashboard: open **Koppelingen**, open Android en tik naast de telefoon op **Verwijderen**. De telefoon stopt meteen met doorsturen. Ook alles wat al is doorgestuurd maar nog niet is gelezen, wordt verwijderd. Wat al is binnengekomen, blijft staan. Om de telefoon opnieuw te koppelen, open je op de telefoon in de The Machine-app onder **Nog een toevoegen** de optie **Android-meldingen**. Staat er **Wachten op de telefoon**, dan kun je met **Opnieuw proberen** de telefoon opnieuw instellen.

## Telefoon niet gekoppeld

Open de The Machine-app op de telefoon. Staat er op de kaart dat toegang tot meldingen is uitgeschakeld, tik dan opnieuw op **Toegang tot meldingen toestaan** in de app.

Een telefoon die via de OpenClaw-app is gekoppeld: open de OpenClaw-app op die telefoon. Een nieuwe telefoon moet eerst worden gekoppeld:

- Op een gehoste Machine: tik op **Toon een instelcode** en scan de code in de OpenClaw-app, zoals beschreven bij Koppelen.
- Op je eigen computer: voer `openclaw qr` uit in een terminal en scan daarna de code in de OpenClaw-app.

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, open Android, tik op **Details** en daarna op **Ontkoppelen**. Alle telefoons stoppen met doorsturen.
- Op een gehoste Machine kun je ook op je installatiepagina naast de telefoon op **Verwijderen** tikken.

## De koppeling op de telefoon verwijderen

Schakel in de Android-instellingen de toegang tot meldingen voor de The Machine-app uit, of doe dit voor de OpenClaw-app. Je kunt de telefoon ook ontkoppelen in de OpenClaw-app. Schakel voor oproepen de toegang tot de oproepgeschiedenis voor de The Machine-app uit.
