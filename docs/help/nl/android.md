---
title: Android-meldingen
area: connections
summary: Meldingen en oproepen van je Android-telefoon, via de The Machine-app. De app leest alleen.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: bda1a3e8b2a76951
---
## Wat de app leest

Meldingen op je Android-telefoon, via de The Machine-app. Eenmalige codes komen niet binnen, net als doorlopende meldingen zoals die van muziek. Nieuwe e-mail- en chatmeldingen van een app die je Machine al via een eigen koppeling leest, zoals Gmail, Slack of Signal, komen ook niet binnen zolang die koppeling werkt. Oproepen, herinneringen en afspraken van die apps komen wel binnen.

Als een app meerdere accounts heeft, zoals Gmail of Slack, komen alleen meldingen van het gekoppelde account niet binnen. De accountregel in de melding moet dan precies het adres of de werkruimte van dat account tonen. Zonder koppeling, of als er een probleem mee is, komen de meldingen wel binnen. Meldingen die al zijn binnengekomen, blijven staan.

Berichten in de chat met de eigen Telegram-bot van je Machine zijn eigen meldingen. Ze blijven bewaard, maar worden nooit gelezen om to-do's te maken en worden nooit getoond als bron van een to-do.

Meldingen van andere apps komen altijd binnen, waaronder WhatsApp, Teams, LinkedIn, X, Salesflare en Google Calendar. Hun koppelingen lezen namelijk maar een deel van de informatie waarover ze een melding sturen, of kunnen niet zien voor welk account een melding is. Via de OpenClaw-app komen meldingen van WhatsApp, Telegram, Signal en Discord niet binnen.

Meerdere berichten achter elkaar in één chat komen allemaal binnen, tot maximaal de laatste 30 regels, ook als de melding alleen het nieuwste bericht toont.

Mensen die je een bericht sturen via Messenger, Instagram of sms komen ook in je Graph, ook als alleen je telefoon het bericht toont. Een volledige naam die bij één persoon die je kent past, wordt aan die persoon gekoppeld. Anders staat de chat op zichzelf en kun je hem samenvoegen. Als twee mensen die je kent dezelfde naam hebben, wordt de chat aan geen van beiden gekoppeld. Een voornaam, gebruikersnaam of sms van iemand die je niet kent, wordt aan niemand gekoppeld.

Je eigen antwoorden in die apps staan niet in een melding, dus je Machine zegt nooit dat je daar niet hebt geantwoord.

Nieuwe berichtmeldingen van LinkedIn, X, Teams en Intercom kunnen je Machine vragen de gekoppelde app eerder te controleren. Als hij een voorbeeldbericht kan koppelen aan een chat op LinkedIn, X of Teams, toont hij het in de [Inbox](inbox.md) totdat het volledige bericht binnenkomt.

### Oproepen

De The Machine-app kan ook je oproepen binnenhalen: inkomende, uitgaande, gemiste en geweigerde oproepen, met het nummer en de landcode, of de beller zijn nummer heeft afgeschermd, de contactnaam die je telefoon toont, het tijdstip, de duur en de belapp als dat niet de telefoonapp is.

Oproepen hebben een eigen koppeling, los van meldingen. Open in de app **Koppelingen**, tik op **Andere**, kies Android-oproepen en tik op **Toegang tot oproepgeschiedenis toestaan**. De app vertelt wat waarheen gaat. Daarna vraagt Android om toegang tot de oproepgeschiedenis. Op een telefoon die alleen oproepen verstuurt, staan de meldingen als uitgeschakeld en vraagt je Machine niet om ze in te schakelen.

Eerst komen de oproepen van de afgelopen 30 dagen binnen, daarna nieuwe oproepen op de achtergrond. Oproepen verschijnen op de tijdlijn en worden op basis van hun nummer aan personen gekoppeld. Ze gaan alleen naar je Machine, nooit naar de Network.

Een oproep wordt maar één keer getoond, ook nadat je de app opnieuw installeert, een nieuwe telefoon in gebruik neemt of een tweede telefoon koppelt. Als een oproep meerdere keren in de lijst stond, wordt die vanzelf samengevoegd.

Oproepen komen binnen via de kaart van je telefoon in **Koppelingen** en worden apart van de meldingen geteld. Android-oproepen heeft de status Gekoppeld en toont de naam van de telefoon zolang die zijn oproepen verstuurt. Met **Kaart openen** open je die kaart. Als je de toegang tot de oproepgeschiedenis uitschakelt, verdwijnt de status Gekoppeld zodra de telefoon de volgende keer verbinding maakt.

Je kunt stoppen door de toegang tot de oproepgeschiedenis voor de The Machine-app uit te schakelen in de Android-instellingen, of door de telefoon te verwijderen. Oproepen die al zijn binnengekomen, blijven staan.

## Wat de app kan doen

Niets op je telefoon. De app leest alleen meldingen en, nadat je toestemming hebt gegeven, je oproepen.

## Koppelen

1. Installeer de The Machine-app via Google Play en log in.
2. Open in de app **Koppelingen**, tik op **Andere**, kies Android-meldingen en tik op **Toegang tot meldingen toestaan**.
3. Schakel The Machine in op het Android-scherm voor toegang tot meldingen en ga daarna terug naar de app. Op de pagina staat dan Verbonden.

Meldingen komen binnen zodra ze verschijnen. Is je telefoon offline, dan bewaart de app ze en verstuurt ze later. De kaart krijgt de naam van het telefoonmodel en toont **Wachten op de telefoon** totdat de telefoon voor het eerst iets verstuurt.

Als je een Wear OS-horloge aan dezelfde Android-telefoon hebt gekoppeld, installeer je The Machine ook op het horloge voor spraakopnames, je to-do's en meetingnotities. Bekijk de [Wear OS-app voor horloges](wear-os.md).

### Of via de OpenClaw-app

Dit werkt alleen op een Machine die nog OpenClaw gebruikt. Op alle andere plekken gebruik je de The Machine-app.

Op een gehoste Machine:

1. Installeer OpenClaw via Google Play op je telefoon.
2. Open in het dashboard **Koppelingen**, tik op **Andere**, kies Android-meldingen, tik op **Gebruik in plaats daarvan de OpenClaw-app** en daarna op **Toon een instelcode**.
3. Voeg in de OpenClaw-app een Gateway toe en scan de code. Tik daarna in het dashboard op **Goedkeuren**.
4. Geef toegang tot meldingen wanneer de app daarom vraagt. Schakel daarna Forward Notification Events in bij de instellingen van de app, zodat meldingen binnenkomen zodra ze verschijnen en niet alleen tijdens de controle om de 10 minuten.

Op je eigen computer koppel je de telefoon in de OpenClaw-app en voer je daarna `assistant connect android` uit.

## Een telefoon verwijderen

In het dashboard: open **Koppelingen**, open Android en tik naast de telefoon op **Verwijderen**. De telefoon stopt meteen met versturen. Ook meldingen die al zijn verstuurd maar nog niet zijn gelezen, worden verwijderd. Wat al is binnengekomen, blijft staan. Wil je de telefoon opnieuw koppelen, open dan **Android-meldingen** onder **Nog een toevoegen** in de The Machine-app op je telefoon. Terwijl de pagina **Wachten op de telefoon** toont, kun je met **Opnieuw proberen** alles opnieuw instellen.

## Telefoon niet verbonden

Open de The Machine-app op je telefoon. De kaart toont **Wachten op de telefoon** totdat de telefoon verbinding maakt, meestal binnen een paar minuten. Als de kaart aangeeft dat toegang tot meldingen is uitgeschakeld, tik dan opnieuw op **Toegang tot meldingen toestaan** in de app.

Een telefoon die via de OpenClaw-app is gekoppeld: open de OpenClaw-app op die telefoon. Een nieuwe telefoon moet eerst worden gekoppeld:

- Op een gehoste Machine: tik op **Toon een instelcode** en scan die in de OpenClaw-app, zoals beschreven bij Koppelen.
- Op je eigen computer: voer `openclaw qr` uit in een terminal en scan daarna de code in de OpenClaw-app.

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, open Android, tik op **Details** en daarna op **Ontkoppelen**. Alle telefoons stoppen met versturen.
- Op een gehoste Machine kun je ook op je installatiepagina naast de telefoon op **Verwijderen** tikken.

## Verwijderen op de telefoon

Schakel de toegang tot meldingen voor de The Machine-app uit in de Android-instellingen. Als je de telefoon via de OpenClaw-app hebt gekoppeld, schakel je de toegang voor die app uit of ontkoppel je de telefoon daar. Schakel voor oproepen de toegang tot de oproepgeschiedenis voor de The Machine-app uit.
