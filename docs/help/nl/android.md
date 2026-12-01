---
title: Android-meldingen
area: connections
summary: De meldingen en oproepen op je Android-telefoon, via de The Machine-app. Hij leest alleen.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 55399c81b63599d0
---
## Wat hij leest

De meldingen op je Android-telefoon, via de The Machine-app. Eenmalige codes blijven buiten beeld, net als doorlopende meldingen, zoals muziek. Ook nieuwe mail- en chatmeldingen van een app die je Machine al via een eigen koppeling leest, zoals Gmail, Slack of Signal, blijven buiten beeld zolang die koppeling werkt. Oproepen, herinneringen en afspraken uit die apps komen wel binnen.

Gebruik je meerdere accounts in een app, zoals Gmail of Slack? Dan blijven alleen meldingen van het gekoppelde account buiten beeld, als het accountadres of de workspace in de melding precies overeenkomt met dat account. Zonder koppeling, of als er een probleem mee is, komen ze binnen. Meldingen die al zijn binnengekomen, blijven staan.

Meldingen van andere apps komen altijd binnen, waaronder WhatsApp, Teams, LinkedIn, X, Salesflare en Google Calendar. Hun koppelingen lezen maar een deel van wat ze melden, of kunnen niet zien voor welk account een melding is. Via de OpenClaw-app blijven WhatsApp, Telegram, Signal en Discord buiten beeld.

### Oproepen

De The Machine-app kan ook je oproepen doorgeven: inkomende, uitgaande, gemiste en geweigerde oproepen. Daarbij geeft hij het nummer en het land ervan door, of de beller het nummer heeft verborgen, de naam van het contact zoals je telefoon die weergeeft, het tijdstip, de duur en de bel-app als dat niet de telefoon-app zelf is. Nadat je toegang tot meldingen hebt gegeven, vraagt de app dit één keer. Daarna vraagt Android toegang tot je oproeplogboek.

Eerst worden de oproepen van de afgelopen 30 dagen doorgegeven, daarna nieuwe oproepen op de achtergrond. Oproepen verschijnen in de tijdlijn en worden op basis van hun nummer aan personen gekoppeld. Ze gaan alleen naar je Machine, nooit naar de Network.

Je kunt dit stoppen door in de Android-instellingen toegang tot het oproeplogboek voor de The Machine-app uit te zetten, of door de telefoon te verwijderen. Oproepen die al zijn binnengekomen, blijven staan.

## Wat hij kan doen

Niets op je telefoon. Hij leest alleen meldingen en, nadat je toestemming hebt gegeven, je oproepen.

## Koppelen

1. Installeer de The Machine-app via Google Play en log in.
2. Open in de app **Koppelingen** en daarna **Andere**. Kies Android-meldingen en tik op **Toegang tot meldingen toestaan**.
3. Zet The Machine aan op het Android-scherm voor toegang tot meldingen en ga daarna terug naar de app.

Meldingen komen binnen zodra ze verschijnen. Is je telefoon offline, dan bewaart de app ze en verstuurt hij ze later.

### Of via de OpenClaw-app

Op een gehoste Machine:

1. Installeer OpenClaw via Google Play op je telefoon.
2. Open in het dashboard **Koppelingen** en daarna **Andere**. Kies Android-meldingen, tik op **Gebruik in plaats daarvan de OpenClaw-app** en daarna op **Toon een instelcode**.
3. Voeg in de OpenClaw-app een Gateway toe en scan de code. Tik daarna in het dashboard op **Goedkeuren**.
4. Geef toegang tot meldingen als de app daarom vraagt. Zet daarna Forward Notification Events aan in de instellingen van de app, zodat meldingen binnenkomen zodra ze verschijnen, en niet alleen bij de controle om de 10 minuten.

Op je eigen computer koppel je de telefoon in de OpenClaw-app en voer je daarna `assistant connect android` uit.

## Een telefoon verwijderen

Open in het dashboard **Koppelingen**, open Android en tik naast de telefoon op **Verwijderen**. De telefoon stopt meteen met versturen. Wat hij heeft verstuurd maar nog niet is gelezen, wordt ook verwijderd. Wat al is binnengekomen, blijft staan.

## Telefoon niet gekoppeld

Open de The Machine-app op je telefoon. Staat op de kaart dat toegang tot meldingen uitstaat, tik dan opnieuw op **Toegang tot meldingen toestaan** in de app.

Een telefoon die via de OpenClaw-app is gekoppeld: open de OpenClaw-app op die telefoon. Een nieuwe telefoon moet je eerst koppelen:

- Op een gehoste Machine: tik op **Toon een instelcode** en scan de code in de OpenClaw-app, zoals beschreven bij Koppelen.
- Op je eigen computer: voer `openclaw qr` uit in een terminal en scan daarna de code in de OpenClaw-app.

## De koppeling verwijderen

- Open in het dashboard **Koppelingen**, open Android, tik op **Details** en daarna op **Ontkoppelen**. Geen enkele telefoon verstuurt dan nog meldingen.
- Op een gehoste Machine kun je ook op je installatiepagina naast de telefoon op **Verwijderen** tikken.

## De koppeling op je telefoon verwijderen

Zet in de Android-instellingen toegang tot meldingen voor de The Machine-app uit, of voor de OpenClaw-app, of ontkoppel de telefoon in de OpenClaw-app. Zet voor oproepen toegang tot het oproeplogboek voor de The Machine-app uit.
