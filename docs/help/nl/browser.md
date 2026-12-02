---
title: Browsergeschiedenis
area: connections
summary: De pagina's die je bezoekt en wat je op Google zoekt, via de browserextensie van The Machine. Alleen als context.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: 213d6c607baab4f3
---
## Wat er wordt gelezen

Het adres en de titel van elke pagina die je bezoekt in een browser met de extensie van The Machine, wanneer je die hebt bezocht en de woorden van je Google-zoekopdrachten. De inhoud van de pagina's wordt nooit gelezen.

Dit wordt overgeslagen:

- Incognito- en privévensters.
- Alles na een `?` in een adres, behalve de zoekwoorden van Google en enkele ID's, zoals die van een YouTube-video.
- Delen van een adres die op een sleutel, code of lange willekeurige ID lijken, en alles erna.
- Adressen met een gebruikersnaam of wachtwoord, pagina's voor inloggen, wachtwoorden, uitnodigingen, resets, banken en betalingen, en lokale adressen.
- Facturerings-, factuur-, betaal- en afrekenpagina's van elke site: alleen de site wordt opgeslagen, zonder titel.
- Titels met een eenmalige code.
- De eigen pagina's van je Machine.
- Sites die je uitsluit en alles zolang de extensie is gepauzeerd.

Deze filters werken zo goed mogelijk, maar kunnen iets privés missen. Sluit de site uit of verwijder de pagina als dat gebeurt.

Bezoeken die je browser synchroniseert vanaf je andere apparaten, zoals Chrome op je telefoon, worden ook toegevoegd. Schakel **Bezoeken opnemen die deze browser synchroniseert vanaf mijn andere apparaten** uit in de instellingen van de extensie om alleen bezoeken van deze browser te versturen. Als twee van je browsers hetzelfde bezoek versturen, wordt het maar één keer toegevoegd.

Wanneer je koppelt, worden eerst de afgelopen 7 dagen toegevoegd. Daarna worden nieuwe bezoeken om de paar minuten opgehaald.

## Wat ermee gebeurt

Bezoeken en zoekopdrachten dienen als context: ze verschijnen in Zoeken, bij vragen stellen en in gesprekken, en nergens anders. Ze maken nooit een to-do of review aan en worden niet door een achtergrondtaak gelezen.

Ze worden een jaar lang versleuteld bewaard op je Machine. Bij een gehoste Machine gaan ze onderweg via onze servers in de EU.

Je Machine gebruikt ze alleen met de AI-provider die je hebt gekozen wanneer je zoekt, vragen stelt of een gesprek voert. Ze komen nooit in de gedeelde Graph of een Werk-Fleet van je team, bij je familie of vrienden, of bij een gekoppelde AI terecht. Ze blijven buiten de Knowledge-export en worden niet meegenomen als je overstapt naar een andere Machine. Koppel de extensie daarvoor aan de nieuwe Machine.

Browsergeschiedenis is persoonlijk. Als je voor je werk browst, wijzig je dit op de bijbehorende kaart naar Werk.

## Wat ermee kan

Er gebeurt niets in je browser. De extensie leest alleen je geschiedenis.

## Koppelen

1. Installeer de browserextensie van The Machine in Chrome, Edge of Firefox. Op de eerste pagina staat wat de extensie leest. Er wordt pas iets gelezen nadat je akkoord bent gegaan. Daarna vraagt de extensie je browser om toegang tot je geschiedenis.
2. Open in het dashboard **Koppelingen**, daarna **Andere**, en kies Browsergeschiedenis. Je ziet het adres van je Machine en een code.
3. Vul het adres en de code in de extensie in. De code is 10 minuten geldig en kan één keer worden gebruikt.

Voordat je koppelt, laat de extensie zien naar welke Machine je geschiedenis wordt gestuurd. Een browser stuurt gegevens naar één Machine. Als je wilt overstappen, moet je eerst ontkoppelen.

Een Machine op je eigen computer heeft een `https`-adres nodig. Wanneer je koppelt, vraagt de extensie om toegang tot dat adres.

## In de extensie

De knop van de extensie toont de nieuwste pagina's die zijn verstuurd. Met **Verwijderen** haal je een pagina van je Machine. Met **Site uitsluiten** zorg je dat een site voortaan wordt overgeslagen. Met **Pauzeren** stopt het lezen totdat je het weer inschakelt. Bezoeken terwijl de extensie is gepauzeerd, worden nooit verstuurd.

Wanneer je je browsergeschiedenis verwijdert, verdwijnen dezelfde pagina's ook van je Machine. Ze komen nooit terug, ook niet nadat je opnieuw koppelt. Een later bezoek aan de pagina wordt wel toegevoegd. Als je je hele geschiedenis wist, wordt die ook op je Machine gewist.

## Een browser verwijderen

Ga in het dashboard naar **Koppelingen**, open Browsergeschiedenis en kies **Verwijderen** naast de browser. De browser stopt meteen met versturen. Wat al is toegevoegd, blijft staan.

In de extensie doet **Ontkoppelen** hetzelfde vanaf de browser. Als je Machine niet bereikbaar is, laat de extensie dat weten en probeert hij het automatisch opnieuw. Als je Browsergeschiedenis op de bijbehorende kaart ontkoppelt, worden alle browsers ontkoppeld. Dat gebeurt ook als je je Machine herstelt vanaf een back-up: koppel elke browser opnieuw.
