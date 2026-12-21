---
title: Android-meldingen
area: connections
summary: De meldingen en oproepen op je Android-telefoon, via de The Machine-app. De app leest alleen mee.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 760428889144c288
---
## Wat de app leest

De meldingen op je Android-telefoon, via de The Machine-app. Eenmalige codes blijven buiten beeld, net als doorlopende meldingen zoals muziek. Nieuwe e-mail- en chatmeldingen van apps die je Machine al via een eigen koppeling leest, zoals Gmail, Slack of Signal, blijven ook buiten beeld zolang die koppeling werkt. Oproepen, herinneringen en afspraken van die apps komen wel binnen.

Bij apps met meerdere accounts, zoals Gmail of Slack, blijven alleen meldingen van het gekoppelde account buiten beeld als de accountregel in de melding exact het adres of de werkruimte van dat account vermeldt. Zonder koppeling, of als er een probleem mee is, komen ze binnen. Meldingen die al zijn binnengekomen, blijven staan.

Meldingen van andere apps komen altijd binnen. Dat geldt ook voor WhatsApp, Teams, LinkedIn, X, Salesflare en Google Calendar, omdat hun koppelingen maar een deel lezen van wat ze melden of niet kunnen bepalen voor welk account een melding is. Via de OpenClaw-app blijven WhatsApp, Telegram, Signal en Discord buiten beeld.

Nieuwe berichtmeldingen van LinkedIn, X, Teams en Intercom kunnen je Machine vragen om de gekoppelde app eerder te controleren. Als hij een voorbeeldbericht kan koppelen aan een LinkedIn-, X- of Teams-chat, toont hij het in [Inbox](inbox.md) tot het volledige bericht binnenkomt.

### Oproepen

De The Machine-app kan ook je oproepen binnenhalen: inkomende, uitgaande, gemiste en geweigerde oproepen, met het nummer en het land, of de beller het nummer heeft verborgen, de contactnaam die je telefoon toont, het tijdstip, de duur en de belapp als dat niet de telefoonapp zelf is.

Oproepen hebben een eigen koppeling, los van meldingen. Open in de app **Koppelingen**, dan **Andere**, kies Android-oproepen en tik op **Toegang tot oproepgeschiedenis toestaan**. De app vertelt wat waarheen gaat. Daarna vraagt Android om toegang tot de oproepgeschiedenis. Een telefoon die alleen oproepen doorstuurt, toont meldingen als uitgeschakeld. Je Machine vraagt je niet om die in te schakelen.

Eerst worden de afgelopen 30 dagen binnengehaald, daarna komen nieuwe oproepen op de achtergrond binnen. Oproepen staan in de tijdlijn en worden op basis van hun nummer aan personen gekoppeld. Ze gaan alleen naar je Machine, nooit naar de Network.

Oproepen verschijnen op de kaart van je telefoon in **Koppelingen**, apart geteld van de meldingen. Bij Android-oproepen staat Verbonden, met de naam van de telefoon, zolang die telefoon oproepen doorstuurt. Met **Kaart openen** open je die kaart. Als je de toegang tot de oproepgeschiedenis uitschakelt, staat er niet meer Verbonden zodra de telefoon de volgende keer verbinding maakt.

Stoppen kan door de toegang tot de oproepgeschiedenis voor de The Machine-app uit te schakelen in de Android-instellingen, of door de telefoon te verwijderen. Oproepen die al zijn binnengekomen, blijven staan.

## Wat de app kan doen

Niets op je telefoon. De app leest alleen meldingen en, als je toestemming geeft, je oproepen.

## Koppelen

1. Installeer de The Machine-app via Google Play en log in.
2. Open in de app **Koppelingen**, dan **Andere**, kies Android-meldingen en tik op **Toegang tot meldingen toestaan**.
3. Schakel The Machine in op het scherm voor meldingstoegang van Android en ga terug naar de app. Op de pagina staat dan Verbonden.

Meldingen komen binnen zodra ze verschijnen. Als de telefoon offline is, bewaart de app ze en stuurt ze later door. De kaart krijgt de naam van het telefoonmodel en toont **Wachten op de telefoon** tot de telefoon voor het eerst iets doorstuurt.

Als je een Wear OS-horloge aan dezelfde Android-telefoon hebt gekoppeld, installeer dan ook The Machine op het horloge voor spraakopname, je to-do's en meetingnotities. Bekijk [Wear OS-app voor je horloge](wear-os.md).

### Of via de OpenClaw-app

Op een gehoste Machine:

1. Installeer OpenClaw via Google Play op je telefoon.
2. Open in het dashboard **Koppelingen**, dan **Andere**, kies Android-meldingen, tik op **Gebruik in plaats daarvan de OpenClaw-app** en daarna op **Toon een instelcode**.
3. Voeg in de OpenClaw-app een Gateway toe en scan de code. Tik daarna in het dashboard op **Goedkeuren**.
4. Geef toegang tot meldingen wanneer de app daarom vraagt. Schakel daarna in de instellingen van de app Meldingsevenementen doorsturen in, zodat meldingen binnenkomen zodra ze verschijnen en niet alleen bij de controle om de 10 minuten.

Op je eigen computer koppel je de telefoon in de OpenClaw-app en voer je daarna `assistant connect android` uit.

## Een telefoon verwijderen

In het dashboard: open **Koppelingen**, open Android en tik naast de telefoon op **Verwijderen**. De telefoon stopt meteen met doorsturen. Ook gegevens die hij heeft doorgestuurd maar die nog niet zijn gelezen, worden verwijderd. Wat al is binnengehaald, blijft staan. Om de telefoon opnieuw te koppelen, open je **Android-meldingen** onder **Nog een toevoegen** in de The Machine-app op de telefoon. Als de pagina **Wachten op de telefoon** toont, stelt **Opnieuw proberen** alles opnieuw in.

## Telefoon niet verbonden

Open de The Machine-app op de telefoon. Als op de kaart staat dat meldingstoegang is uitgeschakeld, tik dan opnieuw op **Toegang tot meldingen toestaan** in de app.

Een telefoon die via de OpenClaw-app is gekoppeld: open de OpenClaw-app op de telefoon. Een nieuwe telefoon moet je eerst koppelen:

- Op een gehoste Machine: tik op **Toon een instelcode** en scan die in de OpenClaw-app, zoals beschreven bij Koppelen.
- Op je eigen computer: voer `openclaw qr` uit in een terminal en scan daarna de code in de OpenClaw-app.

## De koppeling verwijderen

- In het dashboard: open **Koppelingen**, open Android, tik op **Details** en daarna op **Ontkoppelen**. Alle telefoons stoppen met doorsturen.
- Op een gehoste Machine kun je ook naast de telefoon op je installatiepagina op **Verwijderen** tikken.

## De koppeling op de telefoon verwijderen

Schakel in de Android-instellingen meldingstoegang voor de The Machine-app of de OpenClaw-app uit, of ontkoppel de telefoon in de OpenClaw-app. Schakel voor oproepen de toegang tot de oproepgeschiedenis voor de The Machine-app uit.
