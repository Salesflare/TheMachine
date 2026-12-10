---
title: Browsergeschiedenis
area: connections
summary: De pagina's die je bezoekt en wat je op Google zoekt, via de browserextensie van The Machine. Alleen als context.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: e6667a69321ac2a6
---
## Wat de extensie leest

Het adres en de titel van elke pagina die je bezoekt in een browser met de extensie van The Machine, wanneer je die pagina hebt bezocht en de woorden van je Google-zoekopdrachten. De extensie leest nooit wat er op de pagina's staat.

De extensie slaat het volgende over:

- Incognito- en privévensters.
- Alles na een `?` in een adres, behalve je zoekwoorden op Google en enkele ID's, zoals die van een YouTube-video.
- Delen van een adres die eruitzien als een sleutel, code of lange willekeurige ID, en alles daarna.
- Adressen met een gebruikersnaam of wachtwoord, inlog-, wachtwoord-, uitnodigings- en resetpagina's, bank- en betaalpagina's en lokale adressen.
- Facturerings-, factuur-, betaal- en afrekenpagina's van elke website: alleen de website wordt opgeslagen, zonder titel.
- Titels met een eenmalige code.
- De eigen pagina's van je Machine.
- Websites die je uitsluit en alles zolang de extensie is gepauzeerd.

Deze filters werken zo goed mogelijk, maar kunnen iets privé's missen. Sluit de website uit of verwijder de pagina als dat gebeurt.

Ook bezoeken die je browser synchroniseert vanaf je andere apparaten, zoals Chrome op je telefoon, worden opgeslagen. Schakel **Bezoeken van mijn andere apparaten opnemen die deze browser synchroniseert** uit in de instellingen van de extensie om alleen gegevens van deze browser te versturen. Als twee van je browsers hetzelfde bezoek versturen, wordt het maar één keer opgeslagen.

Na het koppelen worden eerst de afgelopen 7 dagen opgehaald. Daarna komen nieuwe bezoeken om de paar minuten binnen.

## Wat er met de gegevens gebeurt

Bezoeken en zoekopdrachten dienen als context: ze verschijnen in Zoeken, Ask en Talk, en nergens anders. Ze maken nooit een to-do of review aan en geen achtergrondtaak leest ze.

Ze worden versleuteld op je Machine bewaard totdat je ze verwijdert: met **Verwijderen** in de extensie of door ze uit de geschiedenis van je browser te verwijderen (zie hieronder). Op een gehoste Machine gaan ze onderweg via onze servers in de EU.

Als een update verandert hoe je Machine adressen opschoont, moeten je browsers opnieuw koppelen. Elke browser stuurt dan terug wat hij nog heeft, tot maximaal 90 dagen. Geschiedenis die je browser niet meer bewaart, kan niet worden teruggezet.

Je Machine gebruikt deze gegevens alleen met de AI-provider die je hebt gekozen wanneer je zoekt, Ask gebruikt of Talk gebruikt.

De geschiedenis die je deelt, blijft op je Machine. Wanneer je Machine voor een taak browst, gaat wat hij op pagina's leest naar de AI die die taak uitvoert. De gegevens komen nooit in de gedeelde Graph van je team, een Werk-Fleet of bij je familie of vrienden terecht. Ze worden niet opgenomen in de Knowledge-export of meegenomen wanneer je naar een andere Machine verhuist. Koppel de extensie in plaats daarvan aan de nieuwe Machine.

Browsergeschiedenis is persoonlijk. Als je voor je werk browst, wijzig je dit op de kaart naar Werk.

## Wat de extensie kan doen

Niets in je browser. De extensie leest alleen je geschiedenis.

## Koppelen

1. Voeg [The Machine: Browsergeschiedenis](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) toe via de Chrome Web Store. Edge, Brave en Arc installeren de extensie daar ook. De extensie staat nog niet in Firefox Add-ons. Op de eerste pagina staat wat de extensie leest. Er wordt niets gelezen totdat je akkoord gaat. Pas daarna vraagt de extensie je browser om toegang tot je geschiedenis.
2. Open in het dashboard **Koppelingen**, daarna **Andere**, en kies Browsergeschiedenis. Je ziet het adres van je Machine en een code.
3. Voer het adres en de code in de extensie in. De code is 10 minuten geldig en kan één keer worden gebruikt.

Voordat je koppelt, laat de extensie zien naar welke Machine je geschiedenis wordt gestuurd. Een browser stuurt gegevens naar één Machine. Koppel eerst los als je wilt wisselen.

Een Machine op je eigen computer heeft een adres met `https` nodig. Wanneer je koppelt, vraagt de extensie toegang tot dat adres.

Heb je de extensie vóór de beschikbaarheid in de store handmatig uit een zipbestand geïnstalleerd? Verwijder die versie en installeer de versie uit de store. Alleen die versie wordt automatisch bijgewerkt. Koppel daarna opnieuw.

## In de extensie

De knop van de extensie toont de nieuwste pagina's die hij heeft verstuurd. Met **Verwijderen** verwijder je een pagina van je Machine. **Website uitsluiten** voorkomt dat gegevens van die website voortaan worden opgeslagen. Met **Pauzeren** stopt de extensie met lezen totdat je hem weer inschakelt. Bezoeken tijdens het pauzeren worden nooit verstuurd.

Wanneer je geschiedenis in je browser verwijdert, worden dezelfde pagina's ook van je Machine verwijderd. Ze komen nooit terug, ook niet nadat je opnieuw koppelt. Een later bezoek aan de pagina wordt wel opgeslagen. Als je je hele geschiedenis wist, wordt die ook daar verwijderd.

## Een browser verwijderen

Open Browsergeschiedenis in het dashboard via **Koppelingen** en kies daarna **Verwijderen** naast de browser. De browser stopt meteen met versturen. Wat hij al heeft opgehaald, blijft bewaard.

Met **Ontkoppelen** in de extensie doe je hetzelfde vanuit de browser. Als je Machine niet bereikbaar is, laat de extensie dat weten en probeert hij het automatisch opnieuw. Als je Browsergeschiedenis op de kaart ontkoppelt, worden alle browsers losgekoppeld. Dat gebeurt ook als je je Machine herstelt vanuit een back-up. Koppel daarna elke browser opnieuw.
