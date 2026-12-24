---
title: Android-meldingen
area: connections
summary: De meldingen en oproepen op je Android-telefoon, via de app van The Machine. Hij leest alleen.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 77c720e88e578ac8
---
## Wat hij leest

De meldingen op je Android-telefoon, via de app van The Machine. Eenmalige codes komen niet binnen, net als doorlopende meldingen zoals muziek. Nieuwe e-mail- en chatmeldingen van een app die je Machine al via een eigen koppeling leest, zoals Gmail, Slack of Signal, komen ook niet binnen zolang die koppeling werkt. Oproepen, herinneringen en afspraken uit die apps komen wel binnen.

Gebruik je meerdere accounts in een app, zoals Gmail of Slack, dan komen alleen meldingen van het gekoppelde account niet binnen als de accountregel in de melding precies het adres of de werkruimte van dat account vermeldt. Zonder koppeling, of als die niet werkt, komen ze wel binnen. Meldingen die al binnenkwamen, blijven staan.

Berichten in je chat met de eigen Telegram-bot van je Machine zijn aparte meldingen. Ze blijven staan, maar worden niet gelezen voor to-do's en worden nooit getoond als bron van een to-do.

Meldingen van andere apps komen altijd binnen, waaronder WhatsApp, Teams, LinkedIn, X, Salesflare en Google Calendar. Hun koppelingen lezen namelijk maar een deel van de meldingen of kunnen niet zien voor welk account een melding is. Via de OpenClaw-app komen WhatsApp, Telegram, Signal en Discord niet binnen.

Mensen die je berichten sturen via Messenger, Instagram of sms komen ook in je Graph, zelfs als alleen je telefoon die berichten laat zien. Een volledige naam die bij één persoon past die je kent, wordt aan die persoon gekoppeld. Anders blijft de chat op zichzelf staan en kun je die samenvoegen. Als twee mensen die je kent dezelfde naam hebben, wordt de chat aan geen van beiden gekoppeld. Een voornaam, gebruikersnaam of sms van iemand die je niet kent, wordt aan niemand gekoppeld.

Je eigen antwoorden in die apps staan niet in een melding. Je Machine zegt dus nooit dat je daar niet hebt geantwoord.

Nieuwe berichtmeldingen van LinkedIn, X, Teams en Intercom kunnen je Machine vragen om de gekoppelde app eerder te controleren. Als hij een voorbeeldbericht kan koppelen aan een chat in LinkedIn, X of Teams, toont hij het in de [Inbox](inbox.md) tot het volledige bericht binnenkomt.

### Oproepen

De app van The Machine kan ook je oproepen ophalen: inkomende, uitgaande, gemiste en geweigerde oproepen. Daarbij worden het nummer en het land ervan vermeld, of de beller zijn nummer heeft verborgen, de naam van het contact zoals je telefoon die toont, het tijdstip, de duur en de belapp als dat niet de telefoonapp is.

Oproepen hebben een eigen koppeling, los van meldingen. Open in de app **Koppelingen**, tik op **Andere**, kies Android-oproepen en tik op **Toegang tot oproepgeschiedenis toestaan**. De app vertelt waar de gegevens naartoe gaan. Daarna vraagt Android om toegang tot de oproepgeschiedenis. Bij een telefoon die alleen oproepen verstuurt, staan meldingen als uitgeschakeld en vraagt je Machine je niet om ze in te schakelen.

Eerst worden de oproepen van de afgelopen 30 dagen opgehaald, daarna nieuwe oproepen op de achtergrond. Oproepen worden in de tijdlijn getoond en op basis van hun nummer aan personen gekoppeld. Ze gaan alleen naar je Machine, nooit naar de Network.

Oproepen verschijnen op de kaart van je telefoon in **Koppelingen** en worden apart van de meldingen geteld. Bij Android-oproepen staat Verbonden, samen met de naam van de telefoon, zolang die telefoon oproepen verstuurt. Met **Kaart openen** open je die kaart. Als je de toegang tot de oproepgeschiedenis uitschakelt, staat er niet langer Verbonden zodra de telefoon de volgende keer verbinding maakt.

Je kunt dit stoppen door de toegang tot de oproepgeschiedenis voor de app van The Machine uit te schakelen in de Android-instellingen, of door de telefoon te verwijderen. Oproepen die al binnen zijn, blijven staan.

## Wat hij kan doen

Niets op je telefoon. Hij leest alleen meldingen en, als je daar toestemming voor geeft, je oproepen.

## Koppelen

1. Installeer de app van The Machine via Google Play en log in.
2. Open in de app **Koppelingen**, tik op **Andere**, kies Android-meldingen en tik op **Toegang tot meldingen toestaan**.
3. Schakel The Machine in op het Android-scherm voor toegang tot meldingen en ga terug naar de app. Op de pagina staat dan Verbonden.

Meldingen komen binnen zodra ze verschijnen. Als je telefoon offline is, bewaart de app ze en verstuurt hij ze later. De kaart krijgt de naam van het telefoonmodel en toont **Wachten op de telefoon** totdat de telefoon voor het eerst iets verstuurt.

Als je een Wear OS-horloge aan dezelfde Android-telefoon hebt gekoppeld, installeer je The Machine ook op het horloge voor spraakopnames, je to-do's en meetingnotities. Bekijk de [Wear OS-app voor horloges](wear-os.md).

### Of via de OpenClaw-app

Op een gehoste Machine:

1. Installeer OpenClaw via Google Play op je telefoon.
2. Open in het dashboard **Koppelingen**, tik op **Andere**, kies Android-meldingen, tik op **Gebruik in plaats daarvan de OpenClaw-app** en vervolgens op **Toon een instelcode**.
3. Voeg in de OpenClaw-app een Gateway toe en scan de code. Tik daarna in het dashboard op **Goedkeuren**.
4. Sta toegang tot meldingen toe wanneer de app erom vraagt. Schakel daarna Doormelden van meldingsgebeurtenissen in via de instellingen van de app. Zo komen meldingen binnen zodra ze verschijnen, en niet alleen bij de controle om de 10 minuten.

Op je eigen computer koppel je de telefoon in de OpenClaw-app en voer je daarna `assistant connect android` uit.

## Een telefoon verwijderen

In het dashboard: open **Koppelingen**, open Android en tik naast de telefoon op **Verwijderen**. De telefoon stopt meteen met versturen. Ook gegevens die hij verstuurd heeft maar die nog niet zijn gelezen, worden verwijderd. Wat al is opgehaald, blijft staan. Wil je de telefoon opnieuw koppelen, open dan **Android-meldingen** onder **Nog een toevoegen** in de app van The Machine op de telefoon. Terwijl de pagina **Wachten op de telefoon** toont, stelt **Opnieuw proberen** de koppeling opnieuw in.

## Telefoon niet verbonden

Open de app van The Machine op de telefoon. Op de kaart staat **Wachten op de telefoon** totdat hij verbinding maakt, meestal binnen een paar minuten. Als op de kaart staat dat toegang tot meldingen is uitgeschakeld, tik dan opnieuw op **Toegang tot meldingen toestaan** in de app.

Een telefoon die via de OpenClaw-app is gekoppeld: open de OpenClaw-app op die telefoon. Een nieuwe telefoon moet eerst worden gekoppeld:

- Op een gehoste Machine: tik op **Toon een instelcode** en scan de code in de OpenClaw-app, zoals beschreven bij Koppelen.
- Op je eigen computer: voer `openclaw qr` uit in een terminal en scan daarna de code in de OpenClaw-app.

## Ontkoppelen

- In het dashboard: open **Koppelingen**, open Android en tik op **Details** en daarna op **Ontkoppelen**. Alle telefoons stoppen met versturen.
- Op een gehoste Machine kun je ook op je installatiepagina naast de telefoon op **Verwijderen** tikken.

## Verwijderen op de telefoon

Schakel in de Android-instellingen de toegang tot meldingen voor de app van The Machine uit. Als je de telefoon via de OpenClaw-app hebt gekoppeld, schakel je die toegang uit voor die app of ontkoppel je de telefoon daar. Schakel voor oproepen de toegang tot de oproepgeschiedenis voor de app van The Machine uit.
