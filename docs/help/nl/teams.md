---
title: Microsoft Teams
area: connections
summary: Teams-chats, meetingchats en meetingnotities voor een werk- of schoolaccount. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: ed251e9c4aa37cfd
---
## Wat The Machine leest

Je 1-op-1-, groeps- en meetingchats in Teams: de afgelopen 7 dagen zodra je koppelt, en daarna elke paar minuten nieuwe berichten. Ongeveer een jaar aan oudere chats en channelthreads komt later binnen als [geschiedenis](history.md), beetje bij beetje en zonder vertraging. Voor channelthreads is daarvoor toestemming van je beheerder nodig.

Met toestemming van je beheerder leest The Machine ook:

- Channelthreads in je teams.
- Transcripties van meetings die je hebt georganiseerd.
- Meetingnotities en actiepunten van Copilot, als je een Microsoft 365 Copilot-licentie hebt.

Elke transcriptie of set notities verschijnt bij de bijbehorende meeting in je Agenda, met het label **Van Teams**. Ook zonder transcriptie of notities blijft de meetingchat beschikbaar.

Bots, apps en systeemberichten worden niet meegenomen.

## Wat The Machine kan doen

Antwoorden in een 1-op-1-, groeps- of meetingchat waar een to-do vandaan kwam. The Machine maakt een conceptantwoord. Het wordt pas verstuurd nadat je het hebt gecontroleerd en op **Nu versturen** hebt gedrukt. Het wordt namens jou in die chat verstuurd. The Machine begint nooit een nieuwe chat.

The Machine plaatst geen berichten in kanalen. Als je in een channelthread wilt antwoorden, open je die met **Openen in Teams**.

Reacties plaatsen en verwijderen in chats waarin je Teams-koppeling antwoorden kan versturen. Bij kanaalberichten is geen reactiekiezer beschikbaar, omdat de koppeling daar geen toestemming heeft om berichten te versturen.

## Welke toestemming The Machine nodig heeft

Microsoft vraagt toestemming om The Machine je chats en profiel te laten lezen en namens jou chatberichten te laten versturen. Daarvoor is geen toestemming van een beheerder nodig.

Als je Teams hebt gekoppeld voordat The Machine antwoorden kon versturen, staat op de kaart **Opnieuw koppelen om antwoorden te versturen.** Druk op **Opnieuw koppelen** en geef opnieuw toestemming. Tot die tijd blijft het concept staan, zodat je het zelf in Teams kunt versturen.

Voor kanalen, transcripties en Copilot-notities moet de beheerder van je organisatie eenmalig toestemming geven. Tot die tijd staat op de Teams-kaart wat The Machine nog niet kan lezen en waarom.

Dit werkt alleen met een Microsoft-account voor werk of school. Met persoonlijke accounts kan The Machine op deze manier geen Teams-chats lezen.

## Koppelen

Op een gehoste Machine:

1. Open in het dashboard **Koppelingen** en kies **Chat** voor **Microsoft Teams**, of **Meetings** voor **Teams-meetings**. Voor beide gebruik je dezelfde login.
2. Druk op **Inloggen met Microsoft** en geef toestemming. Daarna keer je terug naar het dashboard.
3. Stuur voor kanalen en meetingnotities de link van de loginpagina naar je beheerder. Zodra die toestemming heeft gegeven, koppel je Teams opnieuw.

Tijdens de installatie staat op de installatiepagina ook **Microsoft Teams koppelen**.

Op je eigen computer, zodra die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen** en daarna **Chat** of **Meetings**, kies **Microsoft Teams** of **Teams-meetings** en druk op **Inloggen met Microsoft**. Daar leest The Machine je chats en meetingchats. Kanalen en meetingnotities zijn daar nog niet beschikbaar.

## Loskoppelen

Open in het dashboard **Koppelingen**, open Microsoft Teams, kies **Details** en daarna **Ontkoppelen**. Wat The Machine al heeft opgehaald, blijft behouden.

## Toegang intrekken in Microsoft

Open myapps.microsoft.com en verwijder The Machine. Als Outlook met hetzelfde adres is gekoppeld, wordt dat ook losgekoppeld.
