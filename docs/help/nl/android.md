---
title: Android-meldingen
area: connections
summary: Meldingen en oproepen op je Android-telefoon, via de app van The Machine. Die leest alleen.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 33d9fe97e6b7740f
---
## Wat wordt gelezen

De meldingen op je Android-telefoon, via de app van The Machine. Eenmalige codes komen niet binnen, en doorlopende meldingen zoals muziek ook niet. Nieuwe e-mail- en chatmeldingen van een app die je Machine al via een eigen koppeling uitleest, zoals Gmail, Slack of Signal, komen ook niet binnen zolang die koppeling werkt. Oproepen, herinneringen en agenda-items van die apps komen wel binnen.

Heeft een app meerdere accounts, zoals Gmail of Slack, dan komen alleen meldingen van het gekoppelde account niet binnen als de accountregel in de melding precies het adres of de werkruimte van dat account vermeldt. Zonder koppeling, of als er een probleem mee is, komen ze wel binnen. Meldingen die al zijn binnengekomen, blijven staan.

Meldingen van andere apps komen altijd binnen, waaronder WhatsApp, Teams, LinkedIn, X, Salesflare en Google Calendar. Hun koppelingen lezen namelijk maar een deel van wat die apps melden, of kunnen niet zien voor welk account een melding is. Via de OpenClaw-app komen meldingen van WhatsApp, Telegram, Signal en Discord niet binnen.

### Oproepen

De app van The Machine kan ook je oproepen doorsturen: inkomende, uitgaande, gemiste en geweigerde oproepen, met het nummer en de landcode, of de beller het nummer heeft afgeschermd, de contactnaam die je telefoon toont, het tijdstip, de duur en de bel-app als dat niet de telefoon-app is.

Oproepen hebben een eigen koppeling, los van meldingen: open in de app **Koppelingen**, tik op **Andere**, kies Android-oproepen en tik op **Toegang tot oproepgeschiedenis toestaan**. De app legt uit wat waarheen gaat. Daarna vraagt Android om toegang tot de oproepgeschiedenis. Op een telefoon die alleen oproepen doorstuurt, staat dat meldingen uitstaan. Je Machine vraagt je dan niet om die in te schakelen.

Eerst worden de oproepen van de afgelopen 30 dagen doorgestuurd, daarna komen nieuwe oproepen op de achtergrond binnen. Oproepen staan in de tijdlijn en worden op basis van hun nummer aan personen gekoppeld. Ze gaan alleen naar je Machine, nooit naar de Network.

Je kunt het stoppen door in de Android-instellingen de toegang tot de oproepgeschiedenis voor de app van The Machine uit te zetten, of door de telefoon te verwijderen. Oproepen die al zijn binnengekomen, blijven staan.

## Wat kan de app doen

Niets op je telefoon. Hij leest alleen meldingen en, als je toestemming geeft, je oproepen.

## Koppelen

1. Installeer de app van The Machine via Google Play en log in.
2. Open in de app **Koppelingen**, tik op **Andere**, kies Android-meldingen en tik op **Toegang tot meldingen toestaan**.
3. Schakel The Machine in op het Android-scherm voor toegang tot meldingen en ga daarna terug naar de app. Op de pagina staat dan Verbonden.

Meldingen komen daarna binnen zodra ze verschijnen. Als de telefoon offline is, bewaart de app ze en verstuurt ze later. De kaart krijgt de naam van het telefoonmodel en toont Wachten op de telefoon totdat de telefoon voor het eerst iets verstuurt.

### Of via de OpenClaw-app

Op een gehoste Machine:

1. Installeer OpenClaw via Google Play op je telefoon.
2. Open in het dashboard **Koppelingen**, tik op **Andere**, kies Android-meldingen, tik op **Gebruik in plaats daarvan de OpenClaw-app** en daarna op **Toon een instelcode**.
3. Voeg in de OpenClaw-app een Gateway toe en scan de code. Tik daarna in het dashboard op **Goedkeuren**.
4. Geef toegang tot meldingen wanneer de app daarom vraagt. Schakel daarna **Meldingsgebeurtenissen doorsturen** in bij de instellingen van de app. Zo komen meldingen binnen zodra ze verschijnen, en niet alleen tijdens de controle om de 10 minuten.

Op je eigen computer koppel je de telefoon in de OpenClaw-app en voer je daarna `assistant connect android` uit.

## Een telefoon verwijderen

Open in het dashboard **Koppelingen**, open Android en tik naast de telefoon op **Verwijderen**. De telefoon stopt meteen met versturen. Ook de gegevens die hij heeft verstuurd maar die nog niet zijn gelezen, worden verwijderd. Wat al is binnengekomen, blijft staan.

## Telefoon niet verbonden

Open de app van The Machine op je telefoon. Staat er op de kaart dat toegang tot meldingen uitstaat, tik dan opnieuw op **Toegang tot meldingen toestaan** in de app.

Een telefoon die via de OpenClaw-app is gekoppeld: open de OpenClaw-app op die telefoon. Een nieuwe telefoon moet eerst worden gekoppeld:

- Op een gehoste Machine: tik op **Toon een instelcode** en scan die in de OpenClaw-app, zoals beschreven bij Koppelen.
- Op je eigen computer: voer `openclaw qr` uit in een terminal en scan daarna de code in de OpenClaw-app.

## Koppeling verwijderen

- Open in het dashboard **Koppelingen**, open Android, tik op **Details** en daarna op **Ontkoppelen**. Alle telefoons stoppen met versturen.
- Op een gehoste Machine kun je ook naast de telefoon op je installatiepagina op **Verwijderen** tikken.

## Koppeling op de telefoon verwijderen

Zet in de Android-instellingen de toegang tot meldingen uit voor de app van The Machine of de OpenClaw-app, of ontkoppel de telefoon in de OpenClaw-app. Zet voor oproepen de toegang tot de oproepgeschiedenis voor de app van The Machine uit.
