---
title: Android-meldingen
area: connections
summary: De meldingen en oproepen op je Android-telefoon, via de The Machine-app.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/phone_threads.py, machine/sending/phone_reply.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: dfb0dac260bbdbec
---
## Wat wordt gelezen

De meldingen op je Android-telefoon, via de The Machine-app. Eenmalige codes blijven buiten beeld, net als meldingen die blijven terugkomen, zoals muziek. Nieuwe mail- en chatmeldingen van apps die je Machine al via een eigen koppeling leest, blijven ook buiten beeld zolang die koppeling werkt. Denk aan Gmail, Slack of Signal. Oproepen, herinneringen en afspraken van die apps komen wel binnen.

Bij apps met meerdere accounts, zoals Gmail of Slack, blijven alleen meldingen van het gekoppelde account buiten beeld. Daarvoor moet de accountregel in de melding exact het adres of de werkruimte van dat account bevatten. Zonder koppeling, of als er een probleem mee is, komen ze binnen. Meldingen die al binnen zijn gekomen, blijven staan.

Berichten in de chat met de eigen Telegram-bot van je Machine zijn eigen meldingen. Ze worden bewaard, maar nooit gelezen voor to-do's en nooit getoond als bron van een to-do.

Meldingen van andere apps komen altijd binnen, waaronder WhatsApp, Teams, LinkedIn, X, Salesflare en Google Calendar. Hun koppelingen lezen maar een deel van de meldingen of kunnen niet zien voor welk account een melding is. Via de OpenClaw-app blijven WhatsApp, Telegram, Signal en Discord buiten beeld.

Mensen die je een bericht sturen via Messenger, Instagram of sms tellen ook mee in je Graph, zelfs als alleen je telefoon het bericht laat zien. Als een volledige naam bij één persoon past die je kent, wordt het bericht aan die persoon gekoppeld. Anders staat de chat op zichzelf en kun je hem samenvoegen. Als twee mensen die je kent dezelfde naam hebben, wordt het bericht aan geen van beiden gekoppeld. Een voornaam, gebruikersnaam of sms van iemand die je niet kent, wordt aan niemand gekoppeld.

Je eigen antwoorden in die apps staan niet in een melding. Je Machine zegt dus nooit dat je daar niet hebt geantwoord.

Nieuwe berichtmeldingen van LinkedIn, X, Teams en Intercom kunnen je Machine vragen om de gekoppelde app eerder te controleren. Als hij een voorbeeldbericht kan koppelen aan een LinkedIn-, X- of Teams-chat, laat hij het zien in de [Inbox](inbox.md) tot het volledige bericht binnenkomt.

### Oproepen

De The Machine-app kan ook je oproepen binnenhalen: inkomende, uitgaande, gemiste en geweigerde oproepen. Daarbij worden het nummer en het land ervan getoond, of de beller het nummer heeft afgeschermd, de contactnaam die je telefoon weergeeft, het tijdstip, de duur en de belapp als dat niet de telefoonapp is.

Oproepen hebben een eigen koppeling, los van meldingen. Open in de app **Koppelingen**, tik op **Andere**, kies Android-oproepen en tik op **Toegang tot oproepgeschiedenis toestaan**. De app vertelt eerst wat waar terechtkomt. Daarna vraagt Android om toegang tot de oproepgeschiedenis. Bij een telefoon die alleen oproepen verstuurt, staat dat meldingen uitstaan. Je Machine vraagt je dan niet om ze aan te zetten.

Eerst worden de oproepen van de afgelopen 30 dagen binnengehaald, daarna nieuwe oproepen op de achtergrond. Oproepen verschijnen in de tijdlijn en worden op basis van het nummer aan mensen gekoppeld. Ze gaan alleen naar je Machine, nooit naar het Network.

Oproepen verschijnen op de telefoonkaart in **Koppelingen**, apart geteld van de meldingen. Android-oproepen krijgt de status Connected en toont de naam van de telefoon zolang die oproepen verstuurt. Met **Kaart openen** open je die kaart. Als je de toegang tot de oproepgeschiedenis uitzet, verdwijnt de status Connected zodra de telefoon de volgende keer contact maakt.

Je kunt het stoppen door de toegang tot de oproepgeschiedenis voor de The Machine-app uit te zetten in de Android-instellingen, of door de telefoon te verwijderen. Oproepen die al zijn binnengekomen, blijven staan.

## Wat kan de app doen

De app leest meldingen en, als je daarvoor toestemming geeft, ook je oproepen. Hij opent of sluit nooit een melding.

### Messenger- en Instagram-chats

Deze functie wordt getest en is nog niet voor iedereen beschikbaar. Als je hem hebt, open je **Koppelingen** en vervolgens Android in de app op je telefoon. Tik naast Messenger- en Instagram-chats op **Aanzetten**. De app vertelt eerst wat waar terechtkomt.

- Wat binnenkomt: de berichten in een Messenger- of Instagram-melding, met de afzender en het tijdstip. Je eigen antwoorden staan er ook bij. Oudere berichten, foto's en bestanden blijven buiten beeld.
- Antwoorden: een antwoord dat je goedkeurt, wordt via de chatmelding op je telefoon verstuurd, vanaf je eigen account. Alleen tekst.
- Als het niet lukt: zodra de melding verdwenen is omdat je de chat hebt gelezen of weggeveegd, kan er vanaf hier geen antwoord meer worden verstuurd. Je Machine zegt dan dat er niets is verstuurd en biedt aan om in plaats daarvan Messenger of Instagram te openen. Hetzelfde geldt als je telefoon uitstaat of buiten bereik is. Een Machine die je zelf host, kan je telefoon niet wakker maken zonder onze relay. Houd de app open op je telefoon wanneer je iets verstuurt, anders wordt er niets verstuurd en staat dat bij de to-do.

Tik op dezelfde plek op **Uitzetten** om te stoppen. Berichten die al zijn binnengekomen, blijven staan. Dit stopt alleen op deze telefoon. Op de kaart zie je welke andere telefoon de chats nog verstuurt.

## Koppelen

1. Installeer de The Machine-app via Google Play en log in.
2. Open in de app **Koppelingen**, tik op **Andere**, kies Android-meldingen en tik op **Toegang tot meldingen toestaan**.
3. Zet The Machine aan in het scherm voor meldingstoegang van Android en ga daarna terug naar de app. Op de pagina staat nu Connected.

Meldingen komen binnen zodra ze verschijnen. Als de telefoon offline is, bewaart de app ze en verstuurt ze later. De kaart krijgt de naam van het telefoonmodel en toont **Wachten op de telefoon** tot de telefoon voor het eerst iets verstuurt.

Als je een Wear OS-horloge aan dezelfde Android-telefoon hebt gekoppeld, installeer je The Machine ook op het horloge voor spraakopnames, je to-do's en meetingnotities. Bekijk de [Wear OS-app voor horloges](wear-os.md).

### Of via de OpenClaw-app

Op een gehoste Machine:

1. Installeer OpenClaw via Google Play op je telefoon.
2. Open in het dashboard **Koppelingen**, tik op **Andere**, kies Android-meldingen, tik op **Gebruik in plaats daarvan de OpenClaw-app** en vervolgens op **Toon een instelcode**.
3. Voeg in de OpenClaw-app een Gateway toe en scan de code. Tik daarna in het dashboard op **Goedkeuren**.
4. Geef toegang tot meldingen wanneer de app daarom vraagt. Zet daarna Forward Notification Events aan in de instellingen van de app, zodat meldingen binnenkomen zodra ze verschijnen en niet alleen tijdens de controle om de 10 minuten.

Op je eigen computer koppel je de telefoon in de OpenClaw-app en voer je daarna `assistant connect android` uit.

## Een telefoon verwijderen

Open in het dashboard **Koppelingen**, open Android en tik naast de telefoon op **Verwijderen**. De telefoon stopt meteen met versturen. Berichten die hij heeft verstuurd maar die nog niet zijn gelezen, worden ook verwijderd. Berichten die al zijn binnengekomen, blijven staan. Koppel de telefoon opnieuw via **Android-meldingen** onder **Nog een toevoegen** in de The Machine-app op je telefoon. Als de pagina **Wachten op de telefoon** toont, stel je de koppeling opnieuw in met **Opnieuw proberen**.

## Telefoon niet verbonden

Open de The Machine-app op je telefoon. Op de kaart staat **Wachten op de telefoon** tot hij contact maakt, meestal binnen een paar minuten. Als op de kaart staat dat toegang tot meldingen uitstaat, tik je in de app opnieuw op **Toegang tot meldingen toestaan**.

Een telefoon die via de OpenClaw-app is gekoppeld: open de OpenClaw-app op die telefoon. Een nieuwe telefoon moet eerst worden gekoppeld:

- Op een gehoste Machine: tik op **Toon een instelcode** en scan die in de OpenClaw-app, zoals beschreven bij Koppelen.
- Op je eigen computer: voer `openclaw qr` uit in een terminal en scan daarna de code in de OpenClaw-app.

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, open Android en tik op **Details** en vervolgens op **Ontkoppelen**. Alle telefoons stoppen met versturen.
- Op een gehoste Machine kun je op je installatiepagina ook naast de telefoon op **Verwijderen** tikken.

## De koppeling op de telefoon verwijderen

Zet de toegang tot meldingen voor de The Machine-app uit in de Android-instellingen. Als je de telefoon via de OpenClaw-app hebt gekoppeld, zet je de toegang voor die app uit of ontkoppel je de telefoon daar. Zet voor oproepen de toegang tot de oproepgeschiedenis voor de The Machine-app uit.
