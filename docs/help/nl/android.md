---
title: Android-meldingen
area: connections
summary: De meldingen en oproepen op je Android-telefoon, via de The Machine-app. De app leest alleen.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 36c16ea3e1e8db54
---
## Wat de app leest

De meldingen op je Android-telefoon, via de The Machine-app. Eenmalige codes blijven buiten beeld, net als doorlopende meldingen zoals muziek. Ook nieuwe e-mail- en chatmeldingen van een app die je Machine al via een eigen koppeling leest, zoals Gmail, Slack of Signal, blijven buiten beeld zolang die koppeling werkt. Oproepen, herinneringen en afspraken uit die apps komen nog wel binnen.

Gebruik je meerdere accounts in een app, zoals Gmail of Slack, dan blijven alleen meldingen van het gekoppelde account buiten beeld. De accountregel van de melding moet dan precies het adres of de werkruimte van dat account bevatten. Zonder koppeling, of als er een probleem mee is, komen ze wel binnen. Meldingen die al zijn binnengekomen, blijven staan.

Berichten in de chat met de eigen Telegram-bot van je Machine zijn eigen meldingen. Ze blijven bewaard, maar worden nooit gelezen om to-do's aan te maken en worden nooit getoond als bron van een to-do.

Meldingen van andere apps komen altijd binnen, waaronder WhatsApp, Teams, LinkedIn, X, Salesflare en Google Calendar. Hun koppelingen lezen namelijk maar een deel van de inhoud waarvan ze je een melding sturen, of kunnen niet zien voor welk account een melding is. Via de OpenClaw-app blijven WhatsApp, Telegram, Signal en Discord buiten beeld.

Mensen die je berichten sturen via Messenger, Instagram of sms, komen ook in je Graph, zelfs als alleen je telefoon ze laat zien. Als een volledige naam bij één persoon past die je kent, wordt die aan die persoon gekoppeld. Anders blijft de chat op zichzelf staan en kun je die samenvoegen. Als twee mensen die je kent dezelfde naam hebben, wordt de chat aan geen van beiden gekoppeld. Een voornaam, gebruikersnaam of sms van iemand die je niet kent, wordt aan niemand gekoppeld.

Je eigen antwoorden in die apps staan niet in een melding, dus je Machine zegt nooit dat je daar niet hebt geantwoord.

Nieuwe berichtmeldingen van LinkedIn, X, Teams en Intercom kunnen je Machine vragen om de gekoppelde app eerder te controleren. Als hij een voorbeeldbericht kan koppelen aan een chat in LinkedIn, X of Teams, toont hij het in de [Inbox](inbox.md) totdat het volledige bericht binnenkomt.

### Oproepen

De The Machine-app kan ook je oproepen binnenhalen: inkomende, uitgaande, gemiste en geweigerde oproepen, met het nummer en het land, of de beller zijn nummer heeft verborgen, de contactnaam die je telefoon toont, het tijdstip, de duur en de bel-app als dat niet de telefoon-app is.

Oproepen hebben een eigen koppeling, los van meldingen. Open in de app **Koppelingen** en daarna **Andere**, kies Android-oproepen en tik op **Toegang tot oproepgeschiedenis toestaan**. De app vertelt wat waar terechtkomt. Daarna vraagt Android om toegang tot je oproepgeschiedenis. Een telefoon die alleen oproepen doorstuurt, toont dat meldingen uitstaan. Je Machine vraagt je niet om die in te schakelen.

Eerst worden de oproepen van de afgelopen 30 dagen binnengehaald, daarna komen nieuwe oproepen op de achtergrond binnen. Oproepen verschijnen in de tijdlijn en worden op basis van hun nummer aan personen gekoppeld. Ze gaan alleen naar je Machine, nooit naar het Network.

Oproepen verschijnen op de telefoonkaart in **Koppelingen** en worden apart van de meldingen geteld. Zolang de telefoon oproepen doorstuurt, staat er bij Android-oproepen ‘Verbonden’ en de naam van de telefoon. Met **Kaart openen** open je die kaart. Als je de toegang tot de oproepgeschiedenis uitzet, verdwijnt ‘Verbonden’ zodra de telefoon de volgende keer verbinding maakt.

Wil je stoppen, zet dan de toegang tot de oproepgeschiedenis voor de The Machine-app uit in de Android-instellingen, of verwijder de telefoon. Oproepen die al zijn binnengekomen, blijven staan.

## Wat de app kan doen

Niets op je telefoon. De app leest alleen meldingen en, als je daarvoor toestemming geeft, je oproepen.

## Koppelen

1. Installeer de The Machine-app via Google Play en log in.
2. Open in de app **Koppelingen** en daarna **Andere**, kies Android-meldingen en tik op **Toegang tot meldingen toestaan**.
3. Schakel The Machine in op het Android-scherm voor toegang tot meldingen en ga daarna terug naar de app. Op de pagina staat dan ‘Verbonden’.

Meldingen komen binnen zodra ze verschijnen. Als de telefoon offline is, bewaart de app ze en stuurt ze later door. De kaart krijgt de naam van het telefoonmodel en toont **Wachten op de telefoon** totdat de telefoon voor het eerst iets doorstuurt.

Als je een Wear OS-horloge aan dezelfde Android-telefoon hebt gekoppeld, installeer je The Machine ook op het horloge voor spraakopname, je to-do's en meetingnotities. Bekijk de [Wear OS-app voor horloges](wear-os.md).

### Of via de OpenClaw-app

Op een gehoste Machine:

1. Installeer OpenClaw via Google Play op je telefoon.
2. Open in het dashboard **Koppelingen** en daarna **Andere**, kies Android-meldingen, tik op **Gebruik in plaats daarvan de OpenClaw-app** en daarna op **Toon een instelcode**.
3. Voeg in de OpenClaw-app een Gateway toe en scan de code. Tik daarna in het dashboard op **Goedkeuren**.
4. Sta toegang tot meldingen toe wanneer de app daarom vraagt. Schakel daarna in de instellingen van de app ‘Forward Notification Events’ in, zodat meldingen binnenkomen zodra ze verschijnen en niet alleen bij de controle om de 10 minuten.

Op je eigen computer koppel je de telefoon in de OpenClaw-app en voer je daarna `assistant connect android` uit.

## Een telefoon verwijderen

Open in het dashboard **Koppelingen**, open Android en tik naast de telefoon op **Verwijderen**. De telefoon stopt meteen met doorsturen. Ook doorgestuurde informatie die nog niet is gelezen, wordt verwijderd. Wat al is binnengehaald, blijft staan. Koppel de telefoon opnieuw door in de The Machine-app op de telefoon **Android-meldingen** te openen onder **Nog een toevoegen**. Als de pagina **Wachten op de telefoon** toont, stel je alles opnieuw in met **Opnieuw proberen**.

## Telefoon niet verbonden

Open de The Machine-app op de telefoon. Op de kaart staat **Wachten op de telefoon** totdat de telefoon verbinding maakt, meestal binnen een paar minuten. Als op de kaart staat dat toegang tot meldingen uitstaat, tik dan opnieuw op **Toegang tot meldingen toestaan** in de app.

Is de telefoon gekoppeld via de OpenClaw-app? Open die app dan op de telefoon. Een nieuwe telefoon moet eerst worden gekoppeld:

- Op een gehoste Machine: tik op **Toon een instelcode** en scan de code in de OpenClaw-app, zoals beschreven bij Koppelen.
- Op je eigen computer: voer `openclaw qr` uit in een terminal en scan daarna de code in de OpenClaw-app.

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, open Android en kies **Details**. Tik daarna op **Ontkoppelen**. Alle telefoons stoppen met doorsturen.
- Op een gehoste Machine kun je ook op je installatiepagina naast de telefoon op **Verwijderen** tikken.

## De koppeling op de telefoon verwijderen

Zet de toegang tot meldingen voor de The Machine-app uit in de Android-instellingen, of voor de OpenClaw-app, of ontkoppel de telefoon in de OpenClaw-app. Zet voor oproepen de toegang tot de oproepgeschiedenis voor de The Machine-app uit.
