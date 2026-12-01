---
title: Android-meldingen
area: connections
summary: De meldingen en oproepen op je Android-telefoon, via de The Machine-app. Hij leest alleen.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: c3462cc43df079d3
---
## Wat hij leest

De meldingen op je Android-telefoon, via de The Machine-app. Eenmalige codes blijven buiten beeld, net als doorlopende meldingen, bijvoorbeeld van muziek. Ook nieuwe e-mail- en chatmeldingen van een app die je Machine al via een eigen koppeling leest, zoals Gmail, Slack of Signal, blijven buiten beeld zolang die koppeling werkt. Oproepen, herinneringen en afspraken uit die apps komen nog wel binnen.

Bij een app met meerdere accounts, zoals Gmail of Slack, blijven alleen meldingen van het gekoppelde account buiten beeld als de accountregel in de melding precies het adres of de werkruimte van dat account bevat. Zonder koppeling, of als er een probleem mee is, komen ze binnen. Meldingen die al zijn binnengekomen, blijven staan.

Meldingen van andere apps komen altijd binnen, waaronder WhatsApp, Teams, LinkedIn, X, Salesflare en Google Calendar. Hun koppelingen lezen namelijk maar een deel van de meldingen of kunnen niet zien voor welk account een melding is. Via de OpenClaw-app blijven meldingen van WhatsApp, Telegram, Signal en Discord buiten beeld.

### Oproepen

De The Machine-app kan ook je oproepen ophalen: inkomende, uitgaande, gemiste en geweigerde oproepen, met het nummer en het bijbehorende land, of de beller het nummer heeft afgeschermd, de contactnaam die je telefoon toont, het tijdstip, de duur en de bel-app als dat niet de telefoon-app zelf is.

Oproepen hebben een eigen koppeling, los van meldingen: open in de app **Koppelingen**, tik op **Andere**, kies Android-oproepen en tik op **Toegang tot oproepgeschiedenis toestaan**. De app vertelt wat waar terechtkomt. Daarna vraagt Android om toegang tot de oproepgeschiedenis. Een telefoon die alleen oproepen doorstuurt, toont dat meldingen uitstaan. Je Machine vraagt je dan niet om die in te schakelen.

Eerst worden de afgelopen 30 dagen opgehaald, daarna komen nieuwe oproepen op de achtergrond binnen. Oproepen verschijnen in de tijdlijn en worden op basis van hun nummer gekoppeld aan personen. Ze gaan alleen naar je Machine, nooit naar Network.

Oproepen komen binnen via de kaart van je telefoon in **Koppelingen** en worden apart van de meldingen geteld. Bij Android-oproepen staat Verbonden, met de naam van de telefoon, zolang die telefoon oproepen doorstuurt. Met **Kaart openen** open je die kaart. Als je toegang tot de oproepgeschiedenis uitschakelt, staat er niet meer Verbonden zodra de telefoon de volgende keer verbinding maakt.

Je kunt stoppen door in de Android-instellingen de toegang tot de oproepgeschiedenis voor de The Machine-app uit te schakelen of de telefoon te verwijderen. Oproepen die al zijn binnengekomen, blijven staan.

## Wat hij kan doen

Niets op je telefoon. Hij leest alleen meldingen en, als je toestemming geeft, je oproepen.

## Koppelen

1. Installeer de The Machine-app via Google Play en log in.
2. Open in de app **Koppelingen**, tik op **Andere**, kies Android-meldingen en tik op **Toegang tot meldingen toestaan**.
3. Schakel The Machine in op het scherm voor toegang tot meldingen van Android en ga terug naar de app. Op de pagina staat daarna Verbonden.

Meldingen komen binnen zodra ze verschijnen. Als de telefoon offline is, bewaart de app ze en stuurt hij ze later door. De kaart krijgt de naam van het telefoonmodel en toont **Wachten op de telefoon** totdat de telefoon voor het eerst iets verstuurt.

### Of via de OpenClaw-app

Op een gehoste Machine:

1. Installeer OpenClaw via Google Play op je telefoon.
2. Open in het dashboard **Koppelingen**, tik op **Andere**, kies Android-meldingen, tik op **Gebruik in plaats daarvan de OpenClaw-app** en vervolgens op **Toon een instelcode**.
3. Voeg in de OpenClaw-app een Gateway toe en scan de code. Tik daarna in het dashboard op **Goedkeuren**.
4. Geef de app toegang tot meldingen wanneer hij daarom vraagt. Schakel daarna in de instellingen van de app Forward Notification Events in, zodat meldingen binnenkomen zodra ze verschijnen en niet alleen bij de controle om de 10 minuten.

Koppel de telefoon op je eigen computer in de OpenClaw-app en voer daarna `assistant connect android` uit.

## Een telefoon verwijderen

Open in het dashboard **Koppelingen**, open Android en tik naast de telefoon op **Verwijderen**. De telefoon stopt meteen met versturen en ook de gegevens die hij heeft verstuurd maar die nog niet zijn gelezen, worden verwijderd. Wat al is binnengekomen, blijft staan. Open **Android-meldingen** onder **Nog een toevoegen** in de The Machine-app op je telefoon om hem opnieuw te koppelen. Als de pagina **Wachten op de telefoon** toont, stelt **Opnieuw proberen** alles opnieuw in.

## Telefoon niet verbonden

Open de The Machine-app op je telefoon. Als op de kaart staat dat toegang tot meldingen uitstaat, tik dan opnieuw op **Toegang tot meldingen toestaan** in de app.

Een telefoon die via de OpenClaw-app is gekoppeld: open de OpenClaw-app op die telefoon. Een nieuwe telefoon moet eerst worden gekoppeld:

- Op een gehoste Machine: tik op **Toon een instelcode** en scan die in de OpenClaw-app, zoals beschreven bij Koppelen.
- Op je eigen computer: voer `openclaw qr` uit in een terminal en scan daarna de code in de OpenClaw-app.

## De verbinding verbreken

- In het dashboard: open **Koppelingen**, open Android, tik op **Details** en daarna op **Ontkoppelen**. Alle telefoons stoppen met versturen.
- Op een gehoste Machine kun je op je installatiepagina ook naast de telefoon op **Verwijderen** tikken.

## De verbinding verbreken op de telefoon

Schakel in de Android-instellingen de toegang tot meldingen voor de The Machine-app uit, of doe dit voor de OpenClaw-app. Je kunt de telefoon ook ontkoppelen in de OpenClaw-app. Schakel voor oproepen de toegang tot de oproepgeschiedenis voor de The Machine-app uit.
