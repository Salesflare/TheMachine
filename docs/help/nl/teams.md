---
title: Microsoft Teams
area: connections
summary: Teams-chats, meetingchats en meetingnotities voor een werk- of schoolaccount. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:teams
code: connectors/teams.py, teams_send.py, ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: 3fddcd89a70e6d15
---
## Wat The Machine leest

Je 1-op-1-, groeps- en meetingchats in Teams: de laatste 7 dagen op het moment dat je koppelt, en daarna elke paar minuten nieuwe berichten. Ongeveer een jaar aan oudere chats en, met toestemming van je beheerder, kanaalthreads wordt later beetje bij beetje ingeladen als [geschiedenis](history.md), zonder iets te vertragen.

Met toestemming van je beheerder leest The Machine ook:

- Kanaalthreads in je teams.
- Transcripties van meetings die je hebt georganiseerd.
- Meetingnotities en actiepunten van Copilot, als je een Microsoft 365 Copilot-licentie hebt.

Elke transcriptie of set notities wordt bij de bijbehorende meeting in je agenda gezet, met de markering **Van Teams**. Zonder transcriptie of notities blijft de meetingchat wel beschikbaar.

Bots, apps en systeemberichten worden niet meegenomen.

## Wat The Machine kan doen

Antwoorden in een 1-op-1-, groeps- of meetingchat waar een to-do vandaan komt. The Machine maakt een conceptantwoord. Het wordt pas verstuurd nadat je het hebt gecontroleerd en op **Nu versturen** hebt gedrukt. Het wordt dan namens jou in die chat verstuurd. The Machine begint nooit zelf een nieuwe chat.

The Machine plaatst geen berichten in kanalen. Wil je antwoorden in een kanaalthread, open die dan met **Openen in Teams**.

Reacties toevoegen en verwijderen in chats waarin je Teams-koppeling antwoorden kan versturen. Bij kanaalberichten is er geen keuzemenu voor reacties, omdat de koppeling daar geen toestemming heeft om berichten te versturen.

## Waar The Machine toestemming voor vraagt

Microsoft vraagt toestemming om The Machine je chats en profiel te laten lezen en chatberichten namens jou te laten versturen. Daarvoor is geen beheerder nodig.

Als je Teams hebt gekoppeld voordat The Machine antwoorden kon versturen, staat er op de kaart **Opnieuw koppelen om antwoorden te versturen.** Druk op **Opnieuw koppelen** en geef opnieuw toestemming. Tot die tijd blijft het concept staan, zodat je het zelf in Teams kunt versturen.

Voor kanalen, transcripties en Copilot-notities moet de beheerder van je organisatie één keer toestemming geven. Tot die tijd staat op de Teams-kaart wat The Machine nog niet kan lezen en waarom.

Dit werkt alleen met een werk- of schoolaccount van Microsoft. Met persoonlijke accounts zijn Teams-chats niet op deze manier beschikbaar.

## Teams koppelen

Op een gehoste Machine:

1. Open in het dashboard **Koppelingen** en daarna **Chat** voor **Microsoft Teams** of **Meetings** voor **Teams-meetings**. Voor beide gebruik je dezelfde login.
2. Druk op **Inloggen met Microsoft** en geef toestemming. Je komt daarna terug in het dashboard.
3. Stuur voor kanalen en meetingnotities de link van de inlogpagina naar je beheerder. Koppel Teams opnieuw zodra die toestemming heeft gegeven.

Tijdens de installatie staat ook **Microsoft Teams koppelen** op je installatiepagina.

Op je eigen computer, nadat je die [aan je account hebt gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen** en daarna **Chat** of **Meetings**. Kies **Microsoft Teams** of **Teams-meetings** en druk op **Inloggen met Microsoft**. The Machine leest daar je chats en meetingchats. Kanalen en meetingnotities zijn daar nog niet beschikbaar.

## Teams verwijderen

Open in het dashboard **Koppelingen**, open Microsoft Teams, kies **Details** en daarna **Ontkoppelen**. Wat The Machine al heeft binnengehaald, blijft staan.

## Toegang intrekken in Microsoft

Open myapps.microsoft.com en verwijder The Machine. Als Outlook met hetzelfde adres is gekoppeld, wordt Outlook ook ontkoppeld.
