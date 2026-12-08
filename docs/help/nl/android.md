---
title: Android-meldingen
area: connections
summary: De meldingen en oproepen op je Android-telefoon via de app van The Machine. The Machine leest alleen mee.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 6bb4a35c4853bc5d
---
## Wat The Machine leest

De meldingen op je Android-telefoon via de app van The Machine. Eenmalige codes blijven buiten beeld, net als doorlopende meldingen zoals muziek. Nieuwe e-mail- en chatmeldingen van een app die je Machine al via zijn eigen koppeling leest, zoals Gmail, Slack of Signal, blijven ook buiten beeld zolang die koppeling werkt. Oproepen, herinneringen en afspraken van die apps komen wel door.

Bij apps met meerdere accounts, zoals Gmail of Slack, blijven alleen meldingen van het gekoppelde account buiten beeld als de accountregel in de melding precies het e-mailadres of de werkruimte van dat account vermeldt. Zonder koppeling of als er een probleem is, komen ze wel door. Meldingen die al zijn binnengekomen, blijven staan.

Meldingen van andere apps komen altijd door, waaronder WhatsApp, Teams, LinkedIn, X, Salesflare en Google Calendar. Hun koppelingen lezen namelijk maar een deel van de meldingen of kunnen niet zien voor welk account een melding is. Via de OpenClaw-app blijven WhatsApp, Telegram, Signal en Discord buiten beeld.

### Oproepen

De app van The Machine kan ook je oproepen doorgeven: inkomende, uitgaande, gemiste en geweigerde oproepen. Daarbij worden het nummer en het land ervan, of de beller het nummer heeft afgeschermd, de contactnaam die je telefoon toont, het tijdstip, de duur en de bel-app vermeld, als dat niet de standaard telefoonapp is.

Oproepen hebben een eigen koppeling, los van meldingen. Open in de app **Koppelingen**, tik op **Andere**, kies Android-oproepen en tik op **Toegang tot oproepgeschiedenis toestaan**. De app legt uit wat er wordt doorgestuurd. Daarna vraagt Android toegang tot de oproepgeschiedenis. Een telefoon die alleen oproepen doorstuurt, toont meldingen als uitgeschakeld. Je Machine vraagt dan niet om die in te schakelen.

Eerst worden de oproepen van de afgelopen 30 dagen doorgestuurd, daarna nieuwe oproepen op de achtergrond. Oproepen verschijnen in de tijdlijn en worden op basis van het nummer aan personen gekoppeld. Ze gaan alleen naar je Machine, nooit naar de Network.

Oproepen verschijnen op de kaart van je telefoon in **Koppelingen**, apart van de meldingen. Bij Android-oproepen staat Verbonden, samen met de naam van de telefoon, zolang die telefoon oproepen doorstuurt. Met **Kaart openen** open je die kaart. Als je de toegang tot de oproepgeschiedenis uitschakelt, staat er Verbonden zodra de telefoon de volgende keer verbinding maakt niet meer.

Stop met doorsturen door de toegang tot de oproepgeschiedenis voor de app van The Machine uit te schakelen in de Android-instellingen, of door de telefoon te verwijderen. Oproepen die al zijn binnengekomen, blijven staan.

## Wat de app kan doen

Niets op je telefoon. De app leest alleen meldingen en, zodra je toestemming geeft, je oproepen.

## Koppelen

1. Installeer de app van The Machine via Google Play en log in.
2. Open in de app **Koppelingen**, tik op **Andere**, kies Android-meldingen en tik op **Toegang tot meldingen toestaan**.
3. Schakel The Machine in op het Android-scherm voor toegang tot meldingen en ga daarna terug naar de app. Op de pagina staat dan Verbonden.

Meldingen worden vanaf dat moment doorgestuurd zodra ze binnenkomen. Als de telefoon offline is, bewaart de app ze en stuurt ze later door. De kaart krijgt de modelnaam van de telefoon en toont Wachten op de telefoon totdat de telefoon voor het eerst iets doorstuurt.

Als je een Wear OS-horloge aan dezelfde Android-telefoon hebt gekoppeld, installeer The Machine dan ook op het horloge voor spraakopname, je belangrijkste to-do's en meetingnotities. Bekijk de [Wear OS-app voor je horloge](wear-os.md).

### Of via de OpenClaw-app

Op een gehoste Machine:

1. Installeer OpenClaw via Google Play op je telefoon.
2. Open in het dashboard **Koppelingen**, tik op **Andere**, kies Android-meldingen, tik op **Gebruik in plaats daarvan de OpenClaw-app** en daarna op **Toon een instelcode**.
3. Voeg in de OpenClaw-app een Gateway toe en scan de code. Tik daarna in het dashboard op **Goedkeuren**.
4. Geef de app toegang tot meldingen wanneer daarom wordt gevraagd. Schakel daarna in de instellingen van de app Meldingen doorsturen in, zodat meldingen binnenkomen zodra ze verschijnen en niet alleen tijdens de controle om de 10 minuten.

Op je eigen computer koppel je de telefoon in de OpenClaw-app en voer je daarna `assistant connect android` uit.

## Een telefoon verwijderen

In het dashboard: open **Koppelingen**, open Android en tik naast de telefoon op **Verwijderen**. De telefoon stopt meteen met doorsturen. Ook niet-gelezen gegevens die hij heeft doorgestuurd, worden verwijderd. Wat al is binnengekomen, blijft staan. Open **Android-meldingen** onder **Nog een toevoegen** in de app van The Machine op je telefoon om deze opnieuw te koppelen. Staat er **Wachten op de telefoon**, dan begint **Opnieuw proberen** de installatie opnieuw.

## Telefoon niet verbonden

Open de app van The Machine op je telefoon. Staat er op de kaart dat toegang tot meldingen is uitgeschakeld, tik dan opnieuw op **Toegang tot meldingen toestaan**.

Een telefoon die via de OpenClaw-app is gekoppeld: open de OpenClaw-app op die telefoon. Een nieuwe telefoon moet eerst worden gekoppeld:

- Op een gehoste Machine: tik op **Toon een instelcode** en scan die code in de OpenClaw-app, zoals beschreven bij Koppelen.
- Op je eigen computer: voer `openclaw qr` uit in een terminal en scan daarna de code in de OpenClaw-app.

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, open Android, tik op **Details** en daarna op **Ontkoppelen**. Alle telefoons stoppen met doorsturen.
- Op een gehoste Machine kun je ook op **Verwijderen** naast de telefoon tikken op je installatiepagina.

## De koppeling op je telefoon verwijderen

Schakel toegang tot meldingen voor de app van The Machine uit in de Android-instellingen, of doe dit voor de OpenClaw-app. Je kunt de telefoon ook ontkoppelen in de OpenClaw-app. Schakel voor oproepen de toegang tot de oproepgeschiedenis voor de app van The Machine uit.
