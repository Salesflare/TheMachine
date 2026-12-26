---
title: Android-meldingen
area: connections
summary: Meldingen en oproepen van je Android-telefoon, via de app van The Machine. Hij leest alleen mee.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 77c720e88e578ac8
---
## Wat hij leest

De meldingen op je Android-telefoon, via de app van The Machine. Eenmalige codes worden niet doorgestuurd, net als doorlopende meldingen zoals die van muziek. Nieuwe e-mail- en chatmeldingen van apps die je Machine al via een eigen koppeling leest, zoals Gmail, Slack of Signal, worden ook niet doorgestuurd zolang die koppeling werkt. Oproepen, herinneringen en afspraken uit die apps komen wel binnen.

Gebruik je meerdere accounts in een app, zoals Gmail of Slack, dan worden alleen meldingen van het gekoppelde account niet doorgestuurd. De accountregel in de melding moet dan precies het adres of de werkruimte van dat account bevatten. Zonder koppeling, of als de koppeling niet werkt, komen de meldingen wel binnen. Meldingen die al zijn binnengekomen, blijven staan.

Berichten in de chat met de eigen Telegram-bot van je Machine zijn eigen meldingen. Ze worden bewaard, maar nooit gelezen voor to-do's en nooit getoond als bron van een to-do.

Meldingen van andere apps komen altijd binnen, waaronder die van WhatsApp, Teams, LinkedIn, X, Salesflare en Google Calendar. Hun koppelingen lezen maar een deel van wat ze melden, of kunnen niet zien voor welk account een melding is. Via de OpenClaw-app worden meldingen van WhatsApp, Telegram, Signal en Discord niet doorgestuurd.

Mensen die je berichten sturen via Messenger, Instagram of sms tellen ook mee in je Graph, zelfs als alleen je telefoon ze laat zien. Een volledige naam die bij één persoon die je kent past, wordt aan die persoon gekoppeld. Anders staat de chat op zichzelf en kun je hem samenvoegen. Als twee mensen die je kent die naam hebben, wordt de chat aan geen van beiden gekoppeld. Een voornaam, gebruikersnaam of sms van iemand die je niet kent, wordt aan niemand gekoppeld.

Je eigen antwoorden in die apps staan niet in een melding. Je Machine zal dus nooit zeggen dat je daar niet hebt geantwoord.

Meldingen van nieuwe berichten op LinkedIn, X, Teams en Intercom kunnen je Machine vragen om de gekoppelde app eerder te controleren. Als hij een voorbeeldbericht kan koppelen aan een chat op LinkedIn, X of Teams, toont hij het in [Inbox](inbox.md) totdat het volledige bericht binnenkomt.

### Oproepen

De app van The Machine kan ook je oproepen binnenhalen: inkomende, uitgaande, gemiste en geweigerde oproepen. Daarbij worden het nummer en het land vermeld, of de beller het nummer heeft afgeschermd, de contactnaam die je telefoon toont, het tijdstip, de duur en de bel-app als die niet de telefoon-app is.

Oproepen hebben een eigen koppeling, los van meldingen. Open in de app **Koppelingen**, tik op **Andere**, kies Android-oproepen en tik op **Toegang tot oproepgeschiedenis toestaan**. De app legt uit welke gegevens waarheen gaan. Daarna vraagt Android toegang tot de oproepgeschiedenis. Bij een telefoon die alleen oproepen doorstuurt, staan meldingen als uitgeschakeld. Je Machine vraagt je dan niet om ze in te schakelen.

Eerst worden de afgelopen 30 dagen binnengehaald, daarna komen nieuwe oproepen op de achtergrond binnen. Oproepen verschijnen in de tijdlijn en worden op basis van hun nummer aan mensen gekoppeld. Ze gaan alleen naar je Machine, nooit naar de Network.

Oproepen verschijnen op de kaart van je telefoon onder **Koppelingen** en worden apart van de meldingen geteld. Bij Android-oproepen staat Verbonden met de naam van de telefoon zolang die oproepen doorstuurt. Met **Kaart openen** open je die kaart. Schakel je de toegang tot de oproepgeschiedenis uit, dan staat er niet meer Verbonden zodra de telefoon weer verbinding maakt.

Je kunt het doorsturen stoppen door de toegang tot de oproepgeschiedenis voor de app van The Machine uit te schakelen in de Android-instellingen, of door de telefoon te verwijderen. Oproepen die al zijn binnengekomen, blijven staan.

## Wat hij kan doen

Niets op je telefoon. Hij leest alleen meldingen en, nadat je toestemming hebt gegeven, je oproepen.

## Koppelen

1. Installeer de app van The Machine via Google Play en log in.
2. Open in de app **Koppelingen**, tik op **Andere**, kies Android-meldingen en tik op **Toegang tot meldingen toestaan**.
3. Schakel The Machine in op het Android-scherm voor toegang tot meldingen en ga daarna terug naar de app. Op de pagina staat dan Verbonden.

Meldingen komen binnen zodra ze verschijnen. Is je telefoon offline, dan bewaart de app ze en stuurt hij ze later door. De kaart krijgt de naam van het telefoonmodel en toont **Wachten op de telefoon** totdat de telefoon voor het eerst iets doorstuurt.

Als je een Wear OS-horloge aan dezelfde Android-telefoon hebt gekoppeld, installeer je The Machine ook op het horloge voor spraakopnames, je to-do's en meetingnotities. Bekijk [Wear OS-app voor horloges](wear-os.md).

### Of via de OpenClaw-app

Op een gehoste Machine:

1. Installeer OpenClaw via Google Play op je telefoon.
2. Open in het dashboard **Koppelingen**, tik op **Andere**, kies Android-meldingen, tik op **Gebruik in plaats daarvan de OpenClaw-app** en daarna op **Toon een instelcode**.
3. Voeg in de OpenClaw-app een Gateway toe en scan de code. Tik daarna in het dashboard op **Goedkeuren**.
4. Geef de app toegang tot meldingen wanneer daarom wordt gevraagd. Schakel daarna Doorgestuurde meldingsgebeurtenissen in bij de instellingen van de app. Zo komen meldingen binnen zodra ze verschijnen, in plaats van alleen bij de controle om de 10 minuten.

Op je eigen computer koppel je de telefoon in de OpenClaw-app en voer je daarna `assistant connect android` uit.

## Een telefoon verwijderen

Ga in het dashboard naar **Koppelingen**, open Android en tik naast de telefoon op **Verwijderen**. De telefoon stopt meteen met doorsturen. Ook gegevens die hij al heeft verstuurd maar die nog niet zijn gelezen, worden verwijderd. Wat al is binnengekomen, blijft staan. Koppel de telefoon opnieuw door in de app van The Machine op de telefoon **Android-meldingen** te openen onder **Nog een toevoegen**. Staat er **Wachten op de telefoon**, dan stel je de koppeling met **Opnieuw proberen** opnieuw in.

## Telefoon niet verbonden

Open de app van The Machine op de telefoon. Op de kaart staat **Wachten op de telefoon** totdat de telefoon verbinding maakt, meestal binnen enkele minuten. Staat er op de kaart dat toegang tot meldingen is uitgeschakeld, tik dan opnieuw op **Toegang tot meldingen toestaan** in de app.

Is de telefoon gekoppeld via de OpenClaw-app, open die app dan op de telefoon. Een nieuwe telefoon moet eerst worden gekoppeld:

- Op een gehoste Machine: tik op **Toon een instelcode** en scan die in de OpenClaw-app, zoals beschreven bij Koppelen.
- Op je eigen computer: voer `openclaw qr` uit in een terminal en scan daarna de code in de OpenClaw-app.

## De koppeling verwijderen

- In het dashboard: ga naar **Koppelingen**, open Android, tik op **Details** en daarna op **Ontkoppelen**. Alle telefoons stoppen met doorsturen.
- Op een gehoste Machine kun je ook op **Verwijderen** tikken naast de telefoon op je installatiepagina.

## Verwijderen op de telefoon

Schakel in de Android-instellingen de toegang tot meldingen voor de app van The Machine uit. Heb je de telefoon via de OpenClaw-app gekoppeld, schakel de toegang dan voor die app uit of ontkoppel de telefoon daar. Schakel voor oproepen de toegang tot de oproepgeschiedenis voor de app van The Machine uit.
