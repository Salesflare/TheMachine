---
title: Browsergeschiedenis
area: connections
summary: De pagina’s die je bezoekt en wat je op Google zoekt, via de browserextensie van The Machine. Alleen ter context.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: fd2806f76ccce09e
---
## Wat hij leest

Het adres en de titel van elke pagina die je bezoekt in een browser met de extensie van The Machine, wanneer je die hebt bezocht en de woorden van je Google-zoekopdrachten. Hij leest nooit wat er op de pagina’s staat.

Hij laat het volgende buiten beschouwing:

- Incognito- en privévensters.
- Alles na een `?` in een adres, behalve je zoekwoorden op Google en een paar id’s, zoals die van een YouTube-video.
- Delen van een adres die eruitzien als een sleutel, code of lange willekeurige id, en alles wat daarna komt.
- Adressen met een gebruikersnaam of wachtwoord, pagina’s voor inloggen, wachtwoorden, uitnodigingen, opnieuw instellen, bankzaken en betalingen, en lokale adressen.
- Facturerings-, factuur-, betalings- en afrekenpagina’s van alle sites: alleen de site wordt opgeslagen, zonder titel.
- Titels met een eenmalige code.
- De eigen pagina’s van je Machine.
- Sites die je uitsluit en alles zolang de extensie is gepauzeerd.

Deze filters werken zo goed mogelijk, maar kunnen iets privés missen. Sluit de site uit of verwijder de pagina als dat gebeurt.

Bezoeken die je browser synchroniseert vanaf je andere apparaten, zoals Chrome op je telefoon, worden ook opgeslagen. Schakel **Bezoeken opnemen die deze browser vanaf mijn andere apparaten synchroniseert** uit in de instellingen van de extensie om alleen bezoeken van deze browser te versturen. Als twee van je browsers hetzelfde bezoek versturen, wordt het maar één keer opgeslagen.

Wanneer je de extensie koppelt, worden eerst de bezoeken van de afgelopen 7 dagen opgehaald. Daarna worden nieuwe bezoeken om de paar minuten opgehaald.

## Wat hij ermee doet

Bezoeken en zoekopdrachten zijn context: ze verschijnen in Zoeken, Vraag en Praat, en nergens anders. Ze maken nooit een to-do of review aan en geen achtergrondtaak leest ze.

Ze worden versleuteld op je Machine bewaard tot je ze verwijdert: met **Verwijderen** in de extensie of door ze uit de browsergeschiedenis te verwijderen (zie hieronder). Op een gehoste Machine gaan ze onderweg via onze servers in de EU.

Je Machine gebruikt ze alleen met de AI-provider die je hebt gekozen wanneer je zoekt, Vraag gebruikt of Praat gebruikt. Ze komen nooit in de gedeelde Graph of een Werk-Fleet van je team, bij je familie of vrienden, of bij een gekoppelde AI terecht. Ze worden niet meegenomen in de Knowledge-export of wanneer je naar een andere Machine overstapt: koppel de extensie aan de nieuwe Machine.

Browsergeschiedenis is Persoonlijk. Als je voor je werk surft, wijzig je dit op de bijbehorende kaart naar Werk.

## Wat hij kan doen

Niets in je browser. Hij leest alleen je geschiedenis.

## Koppelen

1. Voeg [The Machine: Browsergeschiedenis](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) toe via de Chrome Web Store. Edge, Brave en Arc installeren de extensie daar ook. Hij staat nog niet in Firefox Add-ons. Op de eerste pagina staat wat de extensie leest. Er wordt niets gelezen voordat je akkoord gaat. Pas daarna vraagt de extensie je browser om toegang tot je geschiedenis.
2. Open in het dashboard **Koppelingen** en vervolgens **Andere**. Kies Browsergeschiedenis. Je ziet het adres van je Machine en een code.
3. Voer het adres en de code in de extensie in. De code is 10 minuten geldig en kan één keer worden gebruikt.

Voordat je koppelt, laat de extensie zien naar welke Machine je geschiedenis wordt gestuurd. Een browser stuurt gegevens naar één Machine. Koppel de extensie eerst los als je wilt overstappen.

Een Machine op je eigen computer heeft een adres van het type `https` nodig. Wanneer je koppelt, vraagt de extensie om toegang tot dat adres.

Heb je de extensie handmatig uit een zipbestand geladen voordat hij in de store stond? Verwijder die versie en installeer de versie uit de store: alleen die wordt automatisch bijgewerkt. Koppel hem daarna opnieuw.

## In de extensie

De knop van de extensie toont de meest recente pagina’s die hij heeft verstuurd. Met **Verwijderen** haal je een pagina van je Machine. Met **Site uitsluiten** worden bezoeken aan een site voortaan buiten beschouwing gelaten. Met **Pauzeren** stopt het lezen totdat je het weer inschakelt. Bezoeken tijdens het pauzeren worden nooit verstuurd.

Wanneer je geschiedenis in je browser verwijdert, worden dezelfde pagina’s ook van je Machine verwijderd en komen ze nooit terug, ook niet nadat je opnieuw koppelt. Een later bezoek aan de pagina wordt wel opgeslagen. Als je je volledige geschiedenis wist, wordt die daar ook gewist.

## Een browser verwijderen

Open in het dashboard **Koppelingen**, open Browsergeschiedenis en kies **Verwijderen** naast de browser. De browser verstuurt meteen geen gegevens meer. Wat hij al heeft opgeslagen, blijft bewaard.

Met **Ontkoppelen** in de extensie doe je hetzelfde vanuit de browser. Als je Machine niet bereikbaar is, laat de extensie dat weten en probeert hij het zelf opnieuw. Als je Browsergeschiedenis op de bijbehorende kaart ontkoppelt, worden alle browsers ontkoppeld. Dat gebeurt ook wanneer je je Machine terugzet vanaf een back-up: koppel elke browser opnieuw.
