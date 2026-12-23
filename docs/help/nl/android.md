---
title: Android-meldingen
area: connections
summary: De meldingen en oproepen op je Android-telefoon, via de The Machine-app. Hij leest alleen.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: b9149214f3273260
---
## Wat hij leest

De meldingen op je Android-telefoon, via de The Machine-app. Eenmalige codes komen er niet in, net als doorlopende meldingen zoals muziek. Nieuwe e-mail- en chatmeldingen van een app die je Machine al via een eigen koppeling leest, zoals Gmail, Slack of Signal, komen er ook niet in zolang die koppeling werkt. Oproepen, herinneringen en afspraken van die apps komen wel binnen.

Gebruik je meerdere accounts in een app, zoals Gmail of Slack, dan komen alleen meldingen van het gekoppelde account er niet in. De accountregel van de melding moet dan precies het adres of de werkruimte van dat account bevatten. Zonder koppeling, of als er een probleem mee is, komen de meldingen wel binnen. Meldingen die al zijn binnengekomen, blijven staan.

Berichten in de chat met de eigen Telegram-bot van je Machine zijn eigen meldingen. Ze worden bewaard, maar nooit gelezen voor to-do's en nooit getoond als bron van een to-do.

Meldingen van andere apps komen altijd binnen, waaronder WhatsApp, Teams, LinkedIn, X, Salesflare en Google Calendar. Hun koppelingen lezen namelijk maar een deel van wat ze melden, of kunnen niet zien voor welk account een melding is. Via de OpenClaw-app komen meldingen van WhatsApp, Telegram, Signal en Discord er niet in.

Meldingen over nieuwe berichten van LinkedIn, X, Teams en Intercom kunnen je Machine vragen de gekoppelde app eerder te controleren. Als hij een voorbeeldbericht kan koppelen aan een chat op LinkedIn, X of Teams, toont hij het in de [Inbox](inbox.md) totdat het volledige bericht binnenkomt.

### Oproepen

De The Machine-app kan ook je oproepen binnenhalen: inkomende, uitgaande, gemiste en geweigerde oproepen. Daarbij worden het nummer en het land, of de beller het nummer heeft verborgen, de contactnaam die je telefoon toont, het tijdstip, de duur en de belapp vermeld als dat niet de telefoonapp zelf is.

Oproepen hebben een eigen koppeling, los van meldingen. Open in de app **Koppelingen**, tik op **Andere**, kies Android-oproepen en tik op **Toegang tot oproepgeschiedenis toestaan**. De app laat zien waar de gegevens naartoe gaan. Daarna vraagt Android om toegang tot de oproepgeschiedenis. Bij een telefoon die alleen oproepen verstuurt, staan meldingen als uitgeschakeld en vraagt je Machine je niet om ze in te schakelen.

Eerst worden de oproepen van de afgelopen 30 dagen binnengehaald, daarna nieuwe oproepen op de achtergrond. Oproepen verschijnen in de tijdlijn en worden op basis van hun nummer aan personen gekoppeld. Ze gaan alleen naar je Machine, nooit naar de Network.

Oproepen verschijnen op de kaart van je telefoon in **Koppelingen**, apart geteld van de meldingen. Bij Android-oproepen staat Verbonden met de naam van de telefoon zolang die zijn oproepen verstuurt. **Kaart openen** opent die kaart. Als je de toegang tot de oproepgeschiedenis uitschakelt, verdwijnt de status Verbonden zodra de telefoon de volgende keer contact maakt.

Wil je stoppen? Schakel dan in de Android-instellingen de toegang tot de oproepgeschiedenis voor de The Machine-app uit, of verwijder de telefoon. Oproepen die al zijn binnengekomen, blijven staan.

## Wat hij kan doen

Niets op je telefoon. Hij leest alleen meldingen en, als je daarvoor toestemming geeft, je oproepen.

## Koppelen

1. Installeer de The Machine-app vanuit Google Play en log in.
2. Open in de app **Koppelingen**, tik op **Andere**, kies Android-meldingen en tik op **Toegang tot meldingen toestaan**.
3. Schakel The Machine in op het Android-scherm voor toegang tot meldingen en ga daarna terug naar de app. Op de pagina staat dan Verbonden.

Meldingen komen binnen zodra ze verschijnen. Als de telefoon offline is, bewaart de app ze en verstuurt hij ze later. De kaart krijgt de naam van het telefoonmodel en toont **Wachten op de telefoon** totdat de telefoon voor het eerst iets verstuurt.

Als je een Wear OS-horloge met dezelfde Android-telefoon hebt gekoppeld, installeer je The Machine ook op het horloge voor spraakopname, je to-do's en meetingnotities. Bekijk de [Wear OS-app voor je horloge](wear-os.md).

### Of via de OpenClaw-app

Op een gehoste Machine:

1. Installeer OpenClaw vanuit Google Play op je telefoon.
2. Open in het dashboard **Koppelingen**, tik op **Andere**, kies Android-meldingen, tik op **Gebruik in plaats daarvan de OpenClaw-app** en daarna op **Toon een instelcode**.
3. Voeg in de OpenClaw-app een Gateway toe en scan de code. Tik daarna in het dashboard op **Goedkeuren**.
4. Geef toegang tot meldingen wanneer de app daarom vraagt. Schakel daarna **Meldingsgebeurtenissen doorsturen** in bij de instellingen van de app, zodat meldingen binnenkomen zodra ze verschijnen en niet alleen bij de controle om de 10 minuten.

Op je eigen computer koppel je de telefoon in de OpenClaw-app en voer je daarna `assistant connect android` uit.

## Een telefoon verwijderen

In het dashboard: open **Koppelingen**, open Android en tik naast de telefoon op **Verwijderen**. De telefoon stopt meteen met versturen en ook de gegevens die hij heeft verstuurd maar die nog niet zijn gelezen, worden verwijderd. Wat al is binnengehaald, blijft staan. Wil je de telefoon opnieuw koppelen, open dan **Android-meldingen** onder **Nog een toevoegen** in de The Machine-app op de telefoon. Als op de pagina **Wachten op de telefoon** staat, stelt **Opnieuw proberen** de koppeling opnieuw in.

## Telefoon niet verbonden

Open de The Machine-app op de telefoon. Op de kaart staat **Wachten op de telefoon** totdat hij contact maakt, meestal binnen een paar minuten. Staat op de kaart dat toegang tot meldingen is uitgeschakeld, tik dan opnieuw op **Toegang tot meldingen toestaan** in de app.

Een telefoon die via de OpenClaw-app is gekoppeld: open de OpenClaw-app op de telefoon. Een nieuwe telefoon moet eerst worden gekoppeld:

- Op een gehoste Machine: tik op **Toon een instelcode** en scan de code in de OpenClaw-app, zoals beschreven bij Koppelen.
- Op je eigen computer: voer `openclaw qr` uit in een terminal en scan daarna de code in de OpenClaw-app.

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, open Android, tik op **Details** en daarna op **Ontkoppelen**. Alle telefoons stoppen met versturen.
- Op een gehoste Machine kun je ook op je installatiepagina naast de telefoon op **Verwijderen** tikken.

## De koppeling op de telefoon verwijderen

Schakel in de Android-instellingen de toegang tot meldingen voor de The Machine-app uit, schakel die toegang uit voor de OpenClaw-app of ontkoppel de telefoon in de OpenClaw-app. Schakel voor oproepen de toegang tot de oproepgeschiedenis voor de The Machine-app uit.
