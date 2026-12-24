---
title: Microsoft Teams
area: connections
summary: Teams-chats, meetingchats en meetingnotities voor een werk- of schoolaccount. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, machine/sources/ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: 1bff400d8ba71d9c
---
## Wat het leest

Je 1-op-1-, groeps- en meetingchats in Teams: de laatste 7 dagen op het moment dat je koppelt, daarna elke paar minuten nieuwe berichten. Ongeveer een jaar aan oudere chats en, met toestemming van je beheerder, kanaalthreads wordt later beetje bij beetje ingeladen als [geschiedenis](history.md), zonder dat iets daardoor vertraging oploopt.

Met toestemming van je beheerder leest het ook:

- Kanaalthreads in je teams.
- Meetingtranscripties van meetings die je hebt georganiseerd.
- Meetingnotities en actiepunten van Copilot, als je een Microsoft 365 Copilot-licentie hebt.

Elke transcriptie of set notities verschijnt bij de bijbehorende meeting in je agenda, met het label **Van Teams**. Zonder transcriptie of notities blijft de meetingchat wel beschikbaar.

Berichten van bots, apps en het systeem worden overgeslagen.

## Wat het kan doen

Antwoorden in een 1-op-1-, groeps- of meetingchat waar een to-do vandaan kwam. The Machine stelt het antwoord op. Het wordt pas verstuurd nadat je het hebt gecontroleerd en op **Nu versturen** hebt gedrukt. Het wordt namens jou in die chat verstuurd. The Machine begint nooit een nieuwe chat.

Berichten in kanalen worden niet verstuurd. Als je in een kanaalthread wilt antwoorden, open je die met **Openen in Teams**.

Reacties versturen en intrekken in chats waarin je Teams-koppeling antwoorden kan versturen. Bij kanaalberichten is er geen reactiemenu, omdat de koppeling geen toestemming heeft om daar berichten te versturen.

## Welke machtigingen het vraagt

Microsoft vraagt toestemming om The Machine je chats en profiel te laten lezen en namens jou chatberichten te laten versturen. Daarvoor is geen beheerder nodig.

Als je Teams hebt gekoppeld voordat The Machine antwoorden kon versturen, staat op de kaart **Opnieuw koppelen om antwoorden te versturen.** Druk op **Opnieuw koppelen** en geef opnieuw toestemming. Tot die tijd blijft het concept staan, zodat je het zelf in Teams kunt versturen.

Voor kanalen, transcripties en Copilot-notities moet de beheerder van je organisatie eenmalig toestemming geven. Tot die tijd staat op de Teams-kaart wat The Machine nog niet kan lezen en waarom.

Dit werkt alleen met een Microsoft-werk- of schoolaccount. Met persoonlijke accounts zijn er geen Teams-chats die The Machine op deze manier kan lezen.

## Koppelen

Op een gehoste Machine:

1. Open in het dashboard **Koppelingen** en vervolgens **Chat** voor **Microsoft Teams** of **Meetings** voor **Teams-meetings**. Voor beide gebruik je dezelfde login.
2. Druk op **Inloggen met Microsoft** en geef toestemming. Daarna keer je terug naar het dashboard.
3. Stuur je beheerder de link die op de inlogpagina staat voor kanalen en meetingnotities. Koppel Teams opnieuw nadat je beheerder toestemming heeft gegeven.

Tijdens de installatie staat ook **Microsoft Teams koppelen** op de installatiepagina.

Op je eigen computer, zodra die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen** en vervolgens **Chat** of **Meetings**. Kies **Microsoft Teams** of **Teams-meetings** en druk op **Inloggen met Microsoft**. Daar leest The Machine je chats en meetingchats. Kanalen en meetingnotities zijn daar nog niet beschikbaar.

## Verwijderen

Open in het dashboard **Koppelingen**, open Microsoft Teams, kies **Details** en vervolgens **Ontkoppelen**. Wat The Machine al heeft opgehaald, blijft staan.

## Toegang intrekken in Microsoft

Open myapps.microsoft.com en verwijder The Machine. Als Outlook met hetzelfde adres is gekoppeld, wordt die koppeling ook verwijderd.
