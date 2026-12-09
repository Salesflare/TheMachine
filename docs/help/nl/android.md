---
title: Android-meldingen
area: connections
summary: De meldingen en oproepen op je Android-telefoon, via de app van The Machine. Hij leest alleen mee.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 8eac8c361d85eb41
---
## Wat hij leest

De meldingen op je Android-telefoon, via de app van The Machine. Eenmalige codes blijven buiten beeld, net als doorlopende meldingen zoals muziek. Ook nieuwe e-mail- en chatmeldingen van apps die je Machine al via een eigen koppeling leest, zoals Gmail, Slack of Signal, blijven buiten beeld zolang die koppeling werkt. Oproepen, herinneringen en afspraken van die apps komen wel binnen.

Bij apps met meerdere accounts, zoals Gmail of Slack, blijven alleen de meldingen van het gekoppelde account buiten beeld als de accountregel in de melding exact het e-mailadres of de werkruimte van dat account bevat. Zonder koppeling, of als er een probleem mee is, komen ze wel binnen. Meldingen die al binnen zijn gekomen, blijven staan.

Meldingen van andere apps komen altijd binnen, waaronder WhatsApp, Teams, LinkedIn, X, Salesflare en Google Calendar. Hun koppelingen lezen maar een deel van wat ze melden, of kunnen niet zien voor welk account een melding is. Via de OpenClaw-app blijven meldingen van WhatsApp, Telegram, Signal en Discord buiten beeld.

### Oproepen

De app van The Machine kan ook je oproepen doorsturen: inkomende, uitgaande, gemiste en geweigerde oproepen. Daarbij staan het nummer en het land, of de beller het nummer heeft verborgen, de contactnaam die je telefoon toont, het tijdstip, de duur en de belapp als dat niet de telefoonapp is.

Oproepen hebben een eigen koppeling, los van meldingen: open in de app **Koppelingen**, tik op **Andere**, kies Android-oproepen en tik op **Toegang tot oproepgeschiedenis toestaan**. De app vertelt wat waarheen gaat. Daarna vraagt Android toegang tot de oproepgeschiedenis. Een telefoon die alleen oproepen doorstuurt, toont dat meldingen uitstaan. Je Machine vraagt dan niet om die in te schakelen.

Eerst komen de oproepen van de afgelopen 30 dagen binnen, daarna nieuwe oproepen op de achtergrond. Oproepen verschijnen in de tijdlijn en worden op basis van hun nummer aan personen gekoppeld. Ze gaan alleen naar je Machine, nooit naar de Network.

Oproepen staan op de kaart van je telefoon in **Koppelingen**, apart geteld van de meldingen. Android-oproepen krijgt de status Verbonden, met de naam van de telefoon, zolang die telefoon oproepen doorstuurt. Met **Kaart openen** open je die kaart. Als je de toegang tot de oproepgeschiedenis uitzet, verdwijnt de status Verbonden zodra de telefoon de volgende keer verbinding maakt.

Stoppen kan door de toegang tot de oproepgeschiedenis voor de app van The Machine uit te zetten in de Android-instellingen, of door de telefoon te verwijderen. Oproepen die al binnen zijn, blijven staan.

## Wat hij kan doen

Niets op je telefoon. Hij leest alleen meldingen en, als je daarvoor toestemming geeft, je oproepen.

## Koppelen

1. Installeer de app van The Machine via Google Play en log in.
2. Open in de app **Koppelingen**, tik op **Andere**, kies Android-meldingen en tik op **Toegang tot meldingen toestaan**.
3. Schakel The Machine in op het Android-scherm voor toegang tot meldingen en ga daarna terug naar de app. De pagina toont dan Verbonden.

Meldingen komen binnen zodra ze verschijnen. Als je telefoon offline is, bewaart de app ze en stuurt ze later door. De kaart krijgt de naam van het telefoonmodel en toont Wachten op de telefoon totdat de telefoon voor het eerst iets doorstuurt.

Als je een Wear OS-horloge aan dezelfde Android-telefoon hebt gekoppeld, installeer dan ook The Machine op het horloge voor spraakopnames, je to-do's en meetingnotities. Bekijk [Wear OS-app voor je horloge](wear-os.md).

### Of via de OpenClaw-app

Op een gehoste Machine:

1. Installeer OpenClaw via Google Play op je telefoon.
2. Open in het dashboard **Koppelingen**, tik op **Andere**, kies Android-meldingen, tik op **Gebruik in plaats daarvan de OpenClaw-app** en daarna op **Toon een instelcode**.
3. Voeg in de OpenClaw-app een Gateway toe en scan de code. Tik daarna in het dashboard op **Goedkeuren**.
4. Geef toegang tot meldingen wanneer de app daarom vraagt. Schakel daarna Forward Notification Events in bij de instellingen van de app, zodat meldingen binnenkomen zodra ze verschijnen en niet alleen tijdens de controle om de 10 minuten.

Op je eigen computer koppel je de telefoon in de OpenClaw-app en voer je daarna `assistant connect android` uit.

## Een telefoon verwijderen

In het dashboard: open **Koppelingen**, open Android en tik naast de telefoon op **Verwijderen**. De telefoon stopt meteen met doorsturen. Ook wat hij heeft doorgestuurd maar nog niet is gelezen, wordt verwijderd. Wat al is binnengekomen, blijft staan. Om de telefoon opnieuw te koppelen, open je **Android-meldingen** onder **Nog een toevoegen** in de app van The Machine op de telefoon. Als de pagina **Wachten op de telefoon** toont, kun je met **Opnieuw proberen** de installatie opnieuw uitvoeren.

## Telefoon niet verbonden

Open de app van The Machine op de telefoon. Als op de kaart staat dat toegang tot meldingen uitstaat, tik je in de app opnieuw op **Toegang tot meldingen toestaan**.

Een telefoon die via de OpenClaw-app is gekoppeld: open de OpenClaw-app op de telefoon. Een nieuwe telefoon moet je eerst koppelen:

- Op een gehoste Machine: tik op **Toon een instelcode** en scan de code in de OpenClaw-app, zoals beschreven bij Koppelen.
- Op je eigen computer: voer `openclaw qr` uit in een terminal en scan daarna de code in de OpenClaw-app.

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, open Android, tik op **Details** en daarna op **Ontkoppelen**. Alle telefoons stoppen met doorsturen.
- Op een gehoste Machine kun je ook op je installatiepagina naast de telefoon op **Verwijderen** tikken.

## De koppeling op de telefoon verwijderen

Zet de toegang tot meldingen voor de app van The Machine uit in de Android-instellingen, of voor de OpenClaw-app, of ontkoppel de telefoon in de OpenClaw-app. Zet voor oproepen de toegang tot de oproepgeschiedenis voor de app van The Machine uit.
