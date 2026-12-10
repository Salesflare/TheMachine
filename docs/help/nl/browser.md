---
title: Browsergeschiedenis
area: connections
summary: Met The Machine for Chrome kan je Machine in Chrome browsen en de pagina's die je bezoekt als context delen.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: c80495f13e023e09
---
## Wat The Machine leest

Browsergeschiedenis delen is optioneel. Schakel **Browsergeschiedenis delen** in bij de instellingen van de extensie om je geschiedenis te delen. De extensie leest dan het adres en de titel van elke pagina die je bezoekt, wanneer je die hebt bezocht en de woorden van je Google-zoekopdrachten. De inhoud van de pagina's leest hij nooit.

De extensie slaat het volgende over:

- Incognito- en privévensters.
- Alles na een `?` in een adres, behalve je Google-zoekwoorden en enkele id's, zoals die van een YouTube-video.
- Delen van een adres die op een sleutel, code of lange willekeurige id lijken, en alles daarna.
- Adressen met een gebruikersnaam of wachtwoord, login-, wachtwoord-, uitnodigings- en resetpagina's, bank- en betaalpagina's en lokale adressen.
- Facturerings-, factuur-, betaal- en afrekenpagina's van elke site. Alleen de site wordt opgeslagen, zonder titel.
- Titels met een eenmalige code.
- Pagina's van je Machine zelf.
- Sites die je uitsluit en alles zolang de extensie is gepauzeerd.

Deze filters werken zo goed mogelijk, maar kunnen iets privé's missen. Sluit de site uit of verwijder de pagina als dat gebeurt.

Bezoeken die je browser synchroniseert vanaf je andere apparaten, zoals Chrome op je telefoon, worden ook meegenomen. Schakel **Bezoeken van mijn andere apparaten opnemen die deze browser synchroniseert** uit bij de instellingen van de extensie als je alleen bezoeken vanuit deze browser wilt versturen. Als twee van je browsers hetzelfde bezoek versturen, wordt het maar één keer meegenomen.

Als je de functie inschakelt, worden eerst de bezoeken van de afgelopen 7 dagen opgehaald. Daarna worden nieuwe bezoeken om de paar minuten opgehaald. Schakel de functie uit en de extensie geeft weer toegang tot je geschiedenis. Er wordt nooit iets verstuurd van de periode waarin de functie uitstaat.

## Wat The Machine ermee doet

Bezoeken en zoekopdrachten geven context. Ze verschijnen in Zoeken, Vragen en chat, en nergens anders. Ze leiden nooit tot een to-do of een controle, en er leest geen achtergrondtaak mee.

Ze worden versleuteld op je Machine bewaard totdat je ze verwijdert: met **Verwijderen** in de extensie of door ze uit de geschiedenis van je browser te verwijderen (zie hieronder). Op een gehoste Machine gaan ze onderweg via onze servers in de EU.

Als een update verandert hoe je Machine adressen opschoont, moeten je browsers opnieuw koppelen. Elke browser stuurt dan opnieuw wat er nog in staat, tot maximaal 90 dagen terug. Geschiedenis die je browser niet meer bewaart, kan niet worden teruggehaald.

Je Machine gebruikt je bezoeken alleen met de AI-aanbieder die je hebt gekozen wanneer je zoekt, vragen stelt of chat.

De geschiedenis die je deelt, blijft op je Machine. Wanneer je Machine voor een taak browset, gaat de inhoud die hij op pagina's leest naar de AI die die taak uitvoert. De gegevens komen nooit in de gedeelde Graph van je team of in een Werk-Fleet terecht, en worden ook niet met je familie of vrienden gedeeld. Ze staan niet in de Knowledge-export en gaan niet mee als je overstapt naar een andere Machine. Koppel de extensie in plaats daarvan aan je nieuwe Machine.

Browsergeschiedenis is Persoonlijk. Als je voor je werk browset, wijzig je dit op de kaart naar Werk.

## Wat The Machine ermee kan doen

Je Machine kan voor een taak in Chrome browsen terwijl je bent ingelogd. Zie **Browsen voor je Machine** hieronder. Browsergeschiedenis zelf leest alleen.

## Koppelen

1. Voeg [The Machine for Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) toe vanuit de Chrome Web Store. Je kunt de extensie ook vanuit daar installeren in Edge, Brave en Arc. Hij staat nog niet in Firefox Add-ons. Op de eerste pagina lees je hoe hij werkt. Er gebeurt niets voordat je akkoord gaat.
2. Open **Koppelingen** in het dashboard, kies **Andere** en selecteer Browsergeschiedenis. Je ziet het adres van je Machine en een code.
3. Vul het adres en de code in de extensie in. De code is 10 minuten geldig en kan één keer worden gebruikt.
4. Schakel **Browsergeschiedenis delen** in bij de instellingen van de extensie als je ook je geschiedenis wilt delen. Je browser vraagt dan om toegang tot je geschiedenis.

Deelde je je geschiedenis al voordat de extensie The Machine for Chrome heette? Na de update vraagt de extensie één keer toestemming voor de nieuwe browserfunctie. Chrome houdt de extensie uitgeschakeld totdat je toestemming geeft op de extensiepagina van Chrome. Er gaat niets verloren. Zodra de extensie weer actief is, verstuurt hij de bezoeken uit de periode dat hij uitgeschakeld was.

Druk op **Nakijken** bij de knop van de extensie en ga akkoord om je Machine hier ook te laten browsen. Had je de extensie eerder alleen voor je geschiedenis gekoppeld? Voer dan een nieuwe code in bij **Koppelingen** in de instellingen van de extensie. Browsen krijgt een eigen sleutel. De sleutel voor je geschiedenis kan browsen niet inschakelen.

Voordat je koppelt, laat de extensie zien naar welke Machine je geschiedenis wordt verstuurd. Een browser verstuurt gegevens naar één Machine. Koppel de browser eerst los als je wilt overstappen.

Een Machine op je eigen computer heeft een adres dat begint met `https`. De extensie vraagt bij het koppelen om toegang tot dat adres.

Heb je de extensie handmatig vanuit een zipbestand geladen voordat hij in de store stond? Verwijder die versie en voeg de versie uit de store toe. Alleen die versie wordt automatisch bijgewerkt. Koppel hem daarna opnieuw.

## In de extensie

De knop van de extensie toont de nieuwste pagina's die hij heeft verstuurd. Met **Verwijderen** haal je een pagina van je Machine. Met **Site uitsluiten** zorg je ervoor dat een site vanaf dat moment wordt overgeslagen. Met **Pauzeren** stopt het lezen totdat je de functie weer inschakelt. Bezoeken tijdens het pauzeren worden nooit verstuurd. Kan je Machine verwijderingen nog niet verwerken, dan staat er bij de instellingen 'Je Machine moet worden bijgewerkt'. De verwijderingen worden verwerkt zodra dat is gebeurd.

Als je een pagina uit de geschiedenis van je browser verwijdert, wordt die ook van je Machine verwijderd en komt hij niet terug, ook niet nadat je opnieuw koppelt. Een later bezoek aan de pagina wordt wel meegenomen. Als je je hele geschiedenis wist, wordt die ook daar gewist. Als je een periode wist, wordt die niet volledig van je Machine verwijderd: Chrome meldt alleen pagina's waarvoor geen bezoeken meer over zijn. Gebruik daarna **Gedeelde browsergeschiedenis verwijderen**.

Dit werkt zolang **Browsergeschiedenis delen** is ingeschakeld. Geschiedenis die je verwijdert terwijl de functie uitstaat, wordt niet van je Machine verwijderd. Verwijder die daar in plaats daarvan: open Browsergeschiedenis bij **Koppelingen** en kies **Gedeelde browsergeschiedenis verwijderen**. Alles wat je browsers tot dat moment hebben gedeeld, wordt verwijderd en komt niet terug. Latere bezoeken worden wel meegenomen.

## Browsen voor je Machine

Wanneer je Machine voor een taak een website nodig heeft, kan hij Chrome gebruiken terwijl je bent ingelogd:

- Je Machine kan pagina's lezen en acties uitvoeren in de tabbladen die hij opent.
- Hij opent eigen tabbladen in een venster en tabbladgroep met de naam **Je Machine gebruikt Chrome**. Hij gebruikt alleen die tabbladen, nooit je andere tabbladen. Sleep een tabblad uit de groep om het weer zelf te gebruiken.
- Pagina's die hij opent, worden niet als je browsergeschiedenis gedeeld. Als geschiedenis delen is ingeschakeld, worden ze ook uit je Chrome-geschiedenis verwijderd, tenzij je ze zelf ook hebt bezocht.
- Wat hij in zijn tabbladen ziet, zoals pagin tekst, titels, berichten en schermafbeeldingen, gaat voor de taak naar je Machine en vandaar naar de AI-aanbieder die voor die taak is ingesteld. Dat gebeurt ook als geschiedenis delen uitstaat. Webadressen in browsergegevens worden ingekort. Dit kan van alles zijn wat je accounts daar tonen, zoals berichten, gezondheidsgegevens of financiële gegevens.
- Sites behouden in zijn tabbladen de toegang die je ze al in Chrome hebt gegeven, zoals toegang tot bestanden die een site mag openen, je camera of je locatie. Je Machine kan de cookieopslag van Chrome niet gebruiken, zelf geen bestanden op je computer kiezen en de instellingen van Chrome niet wijzigen. Dezelfde goedkeuringsregels gelden als in zijn eigen browser.
- Hij kan geen pagina's op deze computer of je eigen netwerk openen, zoals die van je router of printer. Schakel **Privésites** in bij de instellingen van de extensie om dat toe te staan. Hij kan apparaten op je netwerk mogelijk nog wel via openbare namen bereiken. Ook kunnen opgeslagen gegevens van een site en achtergrondprocessen in Chrome nog steeds worden gelezen of gebruikt. Als Privésites uitstaat, openen zijn tabbladen geen WebSockets.
- De site-toegang van de extensie moet in Chrome op **Op alle sites** staan. Beperk die toegang en browsen stopt meteen. De tabbladen sluiten totdat je de instelling terugzet.
- Hij kan je klembord niet lezen of aanpassen, ook niet op een site die je toegang hebt gegeven.
- Terwijl hij een tabblad gebruikt, toont Chrome de melding dat The Machine for Chrome is begonnen met het debuggen van deze browser. Dat is normaal. Sluit je de melding, dan stopt je Machine.
- Op de badge van de extensie staat AAN. Met **Stoppen** bij de knop beëindig je de sessie meteen: de tabbladen sluiten en de taak gaat verder in de eigen browser van je Machine. Met **Hier laten browsen** schakel je dit weer in. Als je de verbinding verbreekt of de toegang intrekt, sluiten de tabbladen ook. Wanneer Chrome de extensie opnieuw start, sluiten de tabbladen en gaat de taak verder in een nieuw venster.
- In het venster staan alleen zijn eigen tabbladen. Elk ander tabblad dat daar staat, wordt meteen gesloten. Sleep een tabblad uit het venster om het te behouden. Je Machine gebruikt dat tabblad daarna niet meer.
- Met **Browsen met** in de extensie of op de kaart kies je **Liever deze computer** om Chrome te gebruiken zodra het open is. Met **Liever mijn Machine** gebruik je de eigen browser van je Machine en alleen Chrome als je daar om vraagt. Als Google de login van je Machine weigert, kun je in het loginvenster kiezen om het in Chrome te proberen. Terwijl je Machine voor die taak Chrome gebruikt, gebruikt elke chat die op hetzelfde moment browset ook Chrome.
- In de stappen van een taak staat wanneer die van de ene browser naar de andere is overgeschakeld.

Dit werkt in Chrome, Edge, Brave en Arc, maar niet in Firefox.

## Een browser verwijderen

Open Browsergeschiedenis bij **Koppelingen** in het dashboard en kies **Verwijderen** naast de browser. De browser stopt meteen met versturen. Wat hij al heeft opgehaald, blijft staan.

Met **Ontkoppelen** in de extensie doe je hetzelfde vanuit de browser. Als je Machine niet bereikbaar is, meldt de extensie dat en probeert hij het automatisch opnieuw. Als je Browsergeschiedenis op de kaart ontkoppelt, worden alle browsers ontkoppeld. Dat gebeurt ook als je je Machine vanuit een back-up herstelt. Koppel daarna elke browser opnieuw.
