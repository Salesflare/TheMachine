---
title: Microsoft Teams
area: connections
summary: Teams-chats, meetingchats en meetingnotities voor een werk- of schoolaccount. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, machine/sources/ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: b60338585f792a6a
---
## Wat The Machine leest

Je een-op-een-, groeps- en meetingchats in Teams: de laatste 7 dagen op het moment dat je koppelt, en daarna om de paar minuten nieuwe berichten. Ongeveer een jaar aan oudere chats en kanaalthreads (met toestemming van je beheerder) wordt later beetje bij beetje opgehaald als [geschiedenis](history.md), zonder dat iets vertraging oploopt.

Met toestemming van je beheerder leest hij ook:

- Kanaalthreads in je teams.
- Meetingtranscripten van meetings die je hebt georganiseerd.
- Copilot-meetingnotities en actiepunten, als je een Microsoft 365 Copilot-licentie hebt.

Elk transcript of elke set notities komt bij de meeting in je Kalender te staan, met de markering **Van Teams**. Ook zonder die informatie blijft de meetingchat beschikbaar.

Bots, apps en systeemberichten worden overgeslagen.

## Wat The Machine kan doen

Reageren in een een-op-een-, groeps- of meetingchat waar een to-do vandaan kwam. The Machine maakt een conceptreactie. Hij verstuurt die pas nadat je hem hebt gecontroleerd en op **Nu versturen** hebt gedrukt. De reactie wordt namens jou in die chat verstuurd. Hij begint nooit een nieuwe chat.

Hij plaatst niets in kanalen. Om in een kanaalthread te reageren, open je die met **Openen in Teams**.

Reacties toevoegen en intrekken in chats waarin je Teams-koppeling antwoorden kan versturen. Bij kanaalberichten is er geen keuzemenu voor reacties, omdat de koppeling daar geen toestemming heeft om berichten te versturen.

## Waar The Machine toestemming voor vraagt

Microsoft vraagt toestemming om The Machine je chats en profiel te laten lezen en namens jou chatberichten te laten versturen. Daarvoor is geen toestemming van een beheerder nodig.

Als je Teams hebt gekoppeld voordat The Machine antwoorden kon versturen, staat er op de kaart **Opnieuw koppelen om antwoorden te versturen.** Druk op **Opnieuw koppelen** en geef opnieuw toestemming. Tot die tijd blijft het concept staan, zodat je het zelf in Teams kunt versturen.

Je organisatiebeheerder moet eenmalig toestemming geven voor kanalen, transcripten en Copilot-notities. Tot die tijd staat op de Teams-kaart wat The Machine nog niet kan lezen en waarom.

Dit werkt alleen met een Microsoft-account voor werk of school. Met persoonlijke accounts zijn er geen Teams-chats die The Machine op deze manier kan lezen.

## Koppelen

Op een gehoste Machine:

1. Open in het dashboard **Koppelingen** en daarna **Chat** voor **Microsoft Teams** of **Meetings** voor **Teams-meetings**. Voor beide gebruik je dezelfde login.
2. Druk op **Inloggen met Microsoft** en geef toestemming. Je keert terug naar het dashboard.
3. Stuur voor kanalen en meetingnotities de link van de inlogpagina naar je beheerder. Koppel Teams opnieuw zodra die toestemming heeft gegeven.

Tijdens de installatie staat op je installatiepagina ook **Microsoft Teams koppelen**.

Op je eigen computer, zodra die is [gekoppeld aan je account](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, daarna **Chat** of **Meetings**, kies **Microsoft Teams** of **Teams-meetings** en druk op **Inloggen met Microsoft**. Daar leest The Machine je chats en meetingchats. Kanalen en meetingnotities zijn daar nog niet beschikbaar.

## Verwijderen

Open in het dashboard **Koppelingen**, open Microsoft Teams en kies **Details** en daarna **Ontkoppelen**. Op een gehoste Machine opent **Verwijderen ↗** de koppeling op je installatiepagina. Druk daar op **Verwijderen**. Wat The Machine al heeft opgehaald, blijft staan.

## Toestemming intrekken bij Microsoft

Open myapps.microsoft.com en verwijder The Machine. Als Outlook met hetzelfde adres is gekoppeld, wordt die koppeling ook verbroken.
