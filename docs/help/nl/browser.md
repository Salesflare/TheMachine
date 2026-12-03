---
title: Browsergeschiedenis
area: connections
summary: De pagina's die je bezoekt en je Google-zoekopdrachten, via de browserextensie van The Machine. Alleen als context.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: e35eb132cafc2148
---
## Wat wordt er gelezen?

Het adres en de titel van elke pagina die je bezoekt in een browser met de extensie van The Machine, wanneer je die bezocht en de woorden van je Google-zoekopdrachten. De inhoud van de pagina's wordt nooit gelezen.

Deze gegevens worden weggelaten:

- Incognito- en privévensters.
- Alles na een `?` in een adres, behalve de zoekwoorden van Google en enkele ID's, zoals die van een YouTube-video.
- Delen van een adres die op een sleutel, code of lange willekeurige ID lijken, en alles wat daarna komt.
- Adressen met een gebruikersnaam of wachtwoord, login-, wachtwoord-, uitnodigings- en resetpagina's, bank- en betaalpagina's en lokale adressen.
- Facturerings-, factuur-, betaal- en afrekenpagina's van elke site: alleen de site wordt opgeslagen, zonder titel.
- Titels met een eenmalige code.
- De eigen pagina's van je Machine.
- Sites die je uitsluit en alles zolang de extensie is gepauzeerd.

Deze filters werken zo goed mogelijk, maar kunnen iets privés missen. Sluit de site uit of verwijder de pagina als dat gebeurt.

Bezoeken die je browser synchroniseert vanaf je andere apparaten, zoals Chrome op je telefoon, worden ook toegevoegd. Zet **Bezoeken opnemen van mijn andere apparaten die deze browser synchroniseert** uit in de instellingen van de extensie als je alleen gegevens van deze browser wilt versturen. Als twee van je browsers hetzelfde bezoek versturen, wordt het maar één keer toegevoegd.

Na het koppelen worden eerst de laatste 7 dagen toegevoegd. Daarna komen er om de paar minuten nieuwe bezoeken bij.

## Wat gebeurt ermee?

Bezoeken en zoekopdrachten dienen als context. Ze verschijnen in zoekresultaten en bij Vragen en Praten, en nergens anders. Ze maken nooit een to-do of een review aan en worden niet door een achtergrondtaak gelezen.

Ze worden een jaar lang versleuteld bewaard op je Machine. Op een gehoste Machine gaan ze onderweg via onze servers in de EU.

Je Machine gebruikt ze alleen met de AI-provider die je hebt gekozen wanneer je zoekt, Vragen stelt of Praat. Ze komen nooit terecht in de gedeelde Graph van je team, een Werk-Fleet, bij je familie of vrienden of bij een gekoppelde AI. Ze worden niet opgenomen in de kennisexport en gaan niet mee als je naar een andere Machine overstapt. Koppel de extensie aan de nieuwe Machine.

Browsergeschiedenis is Persoonlijk. Browse je voor je werk, wijzig dit dan op de kaart in Werk.

## Wat kan de extensie doen?

Niets in je browser. De extensie leest alleen je geschiedenis.

## Koppelen

1. Installeer de browserextensie van The Machine in Chrome, Edge of Firefox. Tot de extensie in de store staat, volg je de stappen onder ‘Voordat de extensie in de store staat’. Op de eerste pagina staat wat de extensie leest. Er wordt niets gelezen voordat je akkoord gaat. Pas daarna vraagt de extensie je browser om toegang tot je geschiedenis.
2. Open in het dashboard **Koppelingen** en daarna **Andere**. Kies Browsergeschiedenis. Je ziet het adres van je Machine en een code.
3. Vul het adres en de code in de extensie in. De code is 10 minuten geldig en kan één keer worden gebruikt.

Voordat je koppelt, laat de extensie zien naar welke Machine je geschiedenis wordt verstuurd. Een browser verstuurt gegevens naar één Machine. Wil je wisselen, koppel dan eerst de huidige Machine los.

Een Machine op je eigen computer heeft een adres `https` nodig. Wanneer je koppelt, vraagt de extensie toegang tot dat adres.

## Voordat de extensie in de store staat

Zolang de extensie niet in de Chrome Web Store staat, installeer je die handmatig in Chrome of Edge:

1. Download `the-machine-browser-extension-<version>.zip` van de nieuwste release op [GitHub](https://github.com/Salesflare/TheMachine/releases) en pak het bestand uit.
2. Open `chrome://extensions` (in Edge: `edge://extensions`) en schakel Ontwikkelaarsmodus in.
3. Klik op **Uitgepakte extensie laden** en selecteer de uitgepakte map.

De extensie wordt niet automatisch bijgewerkt. Stap daarom over op de versie uit de store zodra die beschikbaar is. Firefox installeert alleen ondertekende extensies, dus daar kun je de extensie alleen uit de store installeren.

## In de extensie

De knop van de extensie toont de nieuwste pagina's die zijn verstuurd. Met **Verwijderen** haal je een pagina van je Machine. Met **Site uitsluiten** worden bezoeken aan een site voortaan weggelaten. Met **Pauzeren** stop je het lezen totdat je de extensie weer aanzet. Bezoeken tijdens het pauzeren worden nooit verstuurd.

Als je geschiedenis in je browser verwijdert, worden dezelfde pagina's ook van je Machine verwijderd. Ze komen nooit terug, ook niet nadat je opnieuw koppelt. Een later bezoek aan de pagina wordt wel toegevoegd. Als je je volledige geschiedenis wist, wordt die daar ook gewist.

## Een browser verwijderen

Open in het dashboard **Koppelingen**, open Browsergeschiedenis en klik naast de browser op **Verwijderen**. De browser verstuurt meteen geen gegevens meer. Wat eerder is toegevoegd, blijft staan.

Met **Ontkoppelen** in de extensie doe je hetzelfde vanuit de browser. Als je Machine niet bereikbaar is, meldt de extensie dat en probeert hij het vanzelf opnieuw. Als je Browsergeschiedenis op de kaart ontkoppelt, worden alle browsers losgekoppeld. Dat gebeurt ook als je je Machine terugzet vanaf een back-up. Koppel daarna elke browser opnieuw.
