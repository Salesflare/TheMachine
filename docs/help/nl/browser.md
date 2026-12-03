---
title: Browsergeschiedenis
area: connections
summary: De pagina's die je bezoekt en wat je op Google zoekt, via de browserextensie van The Machine. Alleen voor context.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: 8b0e59b2c86bae17
---
## Wat wordt gelezen

Het adres en de titel van elke pagina die je bezoekt in een browser met de extensie van The Machine, wanneer je die pagina bezocht en de woorden van je Google-zoekopdrachten. De inhoud van de pagina's wordt nooit gelezen.

Dit wordt niet meegenomen:

- Incognito- en privévensters.
- Alles na een `?` in een adres, behalve je Google-zoekwoorden en enkele ID's, zoals die van een YouTube-video.
- Delen van een adres die eruitzien als een sleutel, code of lange willekeurige ID, en alles daarna.
- Adressen met een gebruikersnaam of wachtwoord, inlog-, wachtwoord-, uitnodigings- en resetpagina's, bank- en betaalpagina's en lokale adressen.
- Facturatie-, factuur-, betaal- en afrekenpagina's van een site: alleen de site wordt meegenomen, zonder titel.
- Titels met een eenmalige code.
- Pagina's van je Machine zelf.
- Sites die je uitsluit en alles zolang de extensie is gepauzeerd.

Deze filters doen hun best, maar kunnen iets privés missen. Sluit de site uit of verwijder de pagina als dat gebeurt.

Bezoeken die je browser vanaf je andere apparaten synchroniseert, zoals Chrome op je telefoon, worden ook meegenomen. Schakel **Ook bezoeken van mijn andere apparaten meenemen die deze browser synchroniseert** uit in de instellingen van de extensie om alleen bezoeken van deze browser te versturen. Een bezoek dat door twee van je browsers wordt verstuurd, wordt maar één keer meegenomen.

Als je koppelt, worden eerst de afgelopen 7 dagen opgehaald. Daarna komen er om de paar minuten nieuwe bezoeken binnen.

## Wat ermee gebeurt

Bezoeken en zoekopdrachten dienen als context: ze verschijnen in Zoeken, Ask en Talk, en nergens anders. Ze leveren nooit een to-do of terugblik op, en geen achtergrondtaak leest ze.

Ze worden afgeschermd op je Machine bewaard totdat je ze verwijdert: via **Verwijderen** in de extensie of door ze uit de geschiedenis van je browser te wissen (zie hieronder). Op een gehoste Machine lopen ze onderweg via onze servers in de EU.

Je Machine gebruikt ze met de AI-aanbieder die je hebt gekozen, maar alleen als je zoekt of Ask of Talk gebruikt. Ze komen nooit in de Gedeelde Graph van je team of een Werk-Fleet, bij je familie of vrienden, of bij een gekoppelde AI terecht. Ze worden niet opgenomen in de kennisexport en gaan niet mee als je overstapt naar een andere Machine. Koppel de extensie dan aan je nieuwe Machine.

Browsergeschiedenis is Persoonlijk. Als je voor je werk surft, zet je dit via de kaart op Werk.

## Wat de extensie kan doen

Niets in je browser. De extensie leest alleen je geschiedenis.

## Koppelen

1. Installeer de browserextensie van The Machine in Chrome, Edge of Firefox (tot de extensie in de store staat, zie hieronder bij Voordat de extensie in de store staat). Op de eerste pagina staat wat de extensie leest. Er wordt niets gelezen voordat je akkoord gaat. Pas daarna vraagt de extensie je browser om toegang tot je geschiedenis.
2. Open in het dashboard **Koppelingen**, daarna **Andere**, en kies Browsergeschiedenis. Je ziet het adres van je Machine en een code.
3. Voer in de extensie het adres en de code in. De code is 10 minuten geldig en kan één keer worden gebruikt.

Voordat je koppelt, laat de extensie zien naar welke Machine je geschiedenis wordt verstuurd. Een browser verstuurt gegevens naar één Machine. Ontkoppel eerst om over te stappen.

Een Machine op je eigen computer heeft een `https`-adres nodig. Wanneer je koppelt, vraagt de extensie om toegang tot dat adres.

## Voordat de extensie in de store staat

Tot de extensie in de Chrome Web Store staat, installeer je die handmatig in Chrome of Edge:

1. Download `the-machine-browser-extension-<version>.zip` van de nieuwste release op [GitHub](https://github.com/Salesflare/TheMachine/releases) en pak het bestand uit.
2. Open `chrome://extensions` (in Edge `edge://extensions`) en schakel de ontwikkelaarsmodus in.
3. Klik op Uitgepakte extensie laden en selecteer de uitgepakte map.

De extensie wordt niet automatisch bijgewerkt. Stap daarom over op de versie uit de store zodra die beschikbaar is. Firefox installeert alleen ondertekende extensies, dus daar kun je de extensie alleen via de store installeren.

## In de extensie

De knop van de extensie toont de nieuwste pagina's die zijn verstuurd. Met **Verwijderen** haal je een pagina van je Machine. **Site uitsluiten** zorgt ervoor dat een site vanaf dat moment niet meer wordt meegenomen. **Pauzeren** stopt het lezen totdat je de extensie weer inschakelt. Bezoeken tijdens de pauze worden nooit verstuurd.

Als je de geschiedenis in je browser wist, worden dezelfde pagina's ook van je Machine verwijderd. Ze komen nooit terug, ook niet als je opnieuw koppelt. Een later bezoek aan de pagina wordt wel meegenomen. Als je alle geschiedenis wist, wordt die ook van je Machine verwijderd.

## Een browser verwijderen

Open in het dashboard **Koppelingen**, open Browsergeschiedenis en klik naast de browser op **Verwijderen**. De browser verstuurt dan meteen niets meer. Wat al is meegenomen, blijft staan.

Met **Ontkoppelen** in de extensie doe je hetzelfde vanuit de browser. Als je Machine niet bereikbaar is, laat de extensie dat weten en probeert ze het vanzelf opnieuw. Als je Browsergeschiedenis via de kaart ontkoppelt, worden alle browsers ontkoppeld. Hetzelfde geldt als je je Machine herstelt vanaf een back-up: koppel elke browser opnieuw.
