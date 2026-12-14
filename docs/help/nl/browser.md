---
title: Browsergeschiedenis
area: connections
summary: Met The Machine voor Chrome kan je Machine browsen in Chrome en de pagina’s die je bezoekt als context delen.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 825b342f6bd1f8d1
---
## Wat hij leest

Browsergeschiedenis delen is optioneel. Schakel **Browsergeschiedenis delen** in bij de instellingen van de extensie om je geschiedenis te delen. De extensie leest dan het adres en de titel van elke pagina die je bezoekt, wanneer je die hebt bezocht en de zoekwoorden van je Google-zoekopdrachten. De inhoud van pagina’s leest hij nooit.

Hij laat het volgende buiten beschouwing:

- Incognito- en privévensters.
- Alles na een `?` in een adres, behalve de zoekwoorden van Google en enkele ID’s, zoals die van een YouTube-video.
- Delen van een adres die op een sleutel, code of lange willekeurige ID lijken, en alles daarna.
- Adressen met een gebruikersnaam of wachtwoord, inlogpagina’s, wachtwoordpagina’s, uitnodigingen, pagina’s om iets opnieuw in te stellen, bankpagina’s en betaalpagina’s, en lokale adressen.
- Facturerings-, factuur-, betaal- en afrekenpagina’s van elke site. Alleen de site wordt gedeeld, zonder titel.
- Titels met een eenmalige code.
- Pagina’s van je eigen Machine.
- Sites die je uitsluit, en alles zolang de functie is gepauzeerd.

Deze filters werken zo goed mogelijk, maar kunnen iets privé’s missen. Sluit de site uit of verwijder de pagina als dat gebeurt.

Bezoeken die je browser synchroniseert vanaf je andere apparaten, zoals Chrome op je telefoon, worden ook meegenomen. Schakel **Bezoeken van mijn andere apparaten die deze browser synchroniseert meenemen** uit bij de instellingen van de extensie om alleen bezoeken van deze browser te versturen. Een bezoek dat door twee van je browsers wordt verstuurd, wordt maar één keer toegevoegd.

Als je de functie inschakelt, worden eerst de afgelopen 7 dagen toegevoegd. Daarna worden nieuwe bezoeken om de paar minuten toegevoegd. Schakel de functie uit en de extensie geeft de toegang tot je geschiedenis weer op. Er wordt nooit iets verstuurd uit de periode dat de functie uitstaat.

## Wat hij ermee doet

Bezoeken en zoekopdrachten zijn context. Ze verschijnen in Zoeken, Ask en Talk, en nergens anders. Ze maken nooit een to-do of een review aan, en geen achtergrondtaak leest ze.

Ze worden versleuteld op je Machine bewaard totdat je ze verwijdert: met **Verwijderen** in de extensie of door ze uit de geschiedenis van je browser te verwijderen (zie hieronder). Op een gehoste Machine gaan ze onderweg via onze servers in de EU.

Als een update verandert hoe je Machine adressen opschoont, moeten je browsers opnieuw koppelen. Elke browser stuurt dan terug wat hij nog heeft, tot maximaal 90 dagen. Geschiedenis die je browser niet meer bewaart, kan niet worden teruggezet.

Je Machine gebruikt de geschiedenis alleen met de AI-aanbieder die je hebt gekozen wanneer je zoekt, Ask of Talk gebruikt.

De geschiedenis die je deelt, blijft op je Machine. Als je Machine voor een taak browst, gaat wat hij op pagina’s leest naar de AI die die taak uitvoert. De geschiedenis komt nooit in de gedeelde Graph van je team of een Werk-Fleet terecht, en wordt niet gedeeld met je familie of vrienden. De geschiedenis wordt niet opgenomen in de Knowledge-export en gaat niet mee als je overstapt naar een andere Machine. Koppel de extensie in plaats daarvan aan de nieuwe Machine.

Browsergeschiedenis is Persoonlijk. Als je browst voor je werk, wijzig je dit naar Werk op de bijbehorende kaart.

## Wat hij kan doen

Je Machine kan voor een taak browsen in Chrome, terwijl je bent ingelogd. Zie **Browsen met je Machine** hieronder. Browsergeschiedenis zelf kan alleen lezen.

## Koppelen

1. Voeg [The Machine voor Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) toe via de Chrome Web Store. Je kunt de extensie daar ook installeren voor Edge, Brave en Arc. Hij staat nog niet in Firefox Add-ons. Op de eerste pagina lees je hoe de extensie werkt. Er begint niets voordat je akkoord gaat.
2. Open in het dashboard **Koppelingen**, daarna **Andere**, en kies Browsergeschiedenis. Je ziet het adres van je Machine en een code.
3. Vul het adres en de code in de extensie in. De code is 10 minuten geldig en kan één keer worden gebruikt.
4. Schakel **Browsergeschiedenis delen** in bij de instellingen van de extensie als je je geschiedenis ook wilt delen. Je browser vraagt dan om toegang tot je geschiedenis.

Deelde je je geschiedenis al voordat de extensie The Machine voor Chrome heette? Na de update wordt je één keer gevraagd akkoord te gaan met de nieuwe toestemming voor browsen. Chrome houdt de extensie uitgeschakeld totdat je akkoord gaat op de pagina met Chrome-extensies. Er gaat niets verloren. Zodra de extensie weer is ingeschakeld, verstuurt hij ook de bezoeken uit de periode dat hij uit stond.

Wil je je Machine hier ook laten browsen? Druk dan op **Nakijken** op de knop van de extensie en ga akkoord. Was je al gekoppeld, maar alleen voor je geschiedenis? Vul dan een nieuwe code uit **Koppelingen** in bij de instellingen van de extensie. Browsen krijgt een eigen sleutel. De sleutel voor je geschiedenis kan browsen niet inschakelen.

Voordat je koppelt, laat de extensie zien naar welke Machine je geschiedenis wordt verstuurd. Een browser verstuurt gegevens naar één Machine. Koppel de browser eerst los als je wilt overstappen.

Een Machine op je eigen computer heeft een adres met `https` nodig. Wanneer je koppelt, vraagt de extensie om toegang tot dat adres.

Heb je de extensie vóór de release in de store handmatig vanuit een zipbestand geladen? Verwijder die versie en voeg de versie uit de store toe. Alleen die versie wordt automatisch bijgewerkt. Koppel de extensie daarna opnieuw.

## In de extensie

De knop van de extensie toont de nieuwste pagina’s die hij heeft verstuurd. Met **Verwijderen** haal je een pagina van je Machine. Met **Site uitsluiten** zorg je dat een site vanaf dat moment buiten de geschiedenis blijft. Met **Pauzeren** stopt het lezen totdat je de functie weer inschakelt. Bezoeken tijdens het pauzeren worden nooit verstuurd. Kan je Machine verwijderingen niet verwerken omdat hij te oud is, dan staat er bij de instellingen ‘Je Machine moet worden bijgewerkt’. De verwijderingen worden verwerkt zodra je Machine is bijgewerkt.

Als je een pagina uit de geschiedenis van je browser verwijdert, wordt die ook van je Machine verwijderd en komt hij nooit meer terug, ook niet nadat je opnieuw koppelt. Een later bezoek aan de pagina wordt wel toegevoegd. Als je je hele geschiedenis wist, wordt die ook op je Machine gewist. Als je een periode wist, wordt niet alles op je Machine verwijderd. Chrome geeft alleen door welke pagina’s geen bezoeken meer hebben. Gebruik daarna **Gedeelde browsergeschiedenis verwijderen**.

Dit werkt zolang **Browsergeschiedenis delen** is ingeschakeld. Geschiedenis die je verwijdert terwijl de functie uitstaat, wordt niet doorgegeven aan je Machine. Verwijder die geschiedenis dan rechtstreeks op je Machine: open **Koppelingen**, open Browsergeschiedenis en kies **Gedeelde browsergeschiedenis verwijderen**. Alles wat je browsers tot dat moment hebben gedeeld, wordt verwijderd en komt niet terug. Latere bezoeken worden wel toegevoegd.

## Browsen met je Machine

Als je Machine voor een taak een website nodig heeft, kan hij Chrome gebruiken terwijl je bent ingelogd:

- Je Machine kan pagina’s lezen en acties uitvoeren in de tabbladen die hij opent.
- Hij opent eigen tabbladen in een venster en tabbladgroep met de naam **Je Machine gebruikt Chrome**. Hij gebruikt alleen die tabbladen, nooit je andere tabbladen. Sleep een tabblad uit de groep om het weer zelf te gebruiken.
- Pagina’s die hij opent, worden niet gedeeld als onderdeel van je geschiedenis. Als geschiedenis delen is ingeschakeld, worden deze pagina’s ook uit je Chrome-geschiedenis verwijderd, tenzij je ze zelf ook hebt bezocht.
- Wat hij in zijn tabbladen ziet, zoals pagin tekst, titels, berichten en schermafbeeldingen, gaat naar je Machine voor de taak en vandaar naar de AI-aanbieder die voor die taak is ingesteld. Dit gebeurt ook als geschiedenis delen uitstaat. Webadressen in browsergegevens worden ingekort. De gegevens kunnen alles bevatten wat je accounts daar tonen, zoals berichten en gezondheids- of financiële gegevens.
- In zijn tabbladen behouden sites de toegang die je ze al in Chrome hebt gegeven, zoals toegang tot bestanden die een site kan openen, je camera of je locatie. Je Machine kan de cookiebewaarplaats van Chrome niet gebruiken, zelf bestanden op je computer kiezen of de instellingen van Chrome wijzigen. De regels voor toestemming zijn hetzelfde als in zijn eigen browser.
- Je Machine opent nooit pagina’s op je eigen computer of thuisnetwerk.
- Een verzoek aan een openbare naam kan nog steeds een apparaat op je netwerk bereiken voordat Chrome het adres controleert. Opgeslagen gegevens van een site en achtergrondprocessen van sites in Chrome kunnen nog steeds worden gelezen of gebruikt. De tabbladen van je Machine openen geen WebSocket- of WebTransport-verbindingen.
- De toegang tot sites voor de extensie moet in Chrome zijn ingesteld op **Op alle sites**. Beperk je die toegang, dan stopt het browsen meteen en worden de tabbladen gesloten totdat je de instelling terugzet.
- Je Machine kan je klembord niet lezen of wijzigen, ook niet op een site die je toestemming hebt gegeven.
- Terwijl hij een tabblad gebruikt, toont Chrome een balk met de melding dat The Machine voor Chrome is begonnen met het debuggen van deze browser. Dat is normaal. Als je de balk sluit, stop je je Machine.
- Op de badge van de extensie staat AAN. Met **Stoppen** op de knop van de extensie stop je je Machine meteen: zijn tabbladen worden gesloten en de taak gaat verder in de eigen browser van je Machine. Met **Hier laten browsen** kan hij weer browsen. **Ontkoppelen** en **Intrekken** sluiten zijn tabbladen ook. Wanneer Chrome de extensie opnieuw start, worden zijn tabbladen gesloten en gaat de taak verder in een nieuw venster.
- In het venster staan alleen zijn eigen tabbladen. Andere tabbladen in dat venster worden meteen gesloten. Sleep een tabblad uit het venster om het te behouden. Je Machine gebruikt dat tabblad daarna niet meer.
- Met **Browsen met** in de extensie of op de kaart kies je **Liever deze computer** om Chrome te gebruiken wanneer het open is. Met **Liever mijn Machine** gebruikt je Machine zijn eigen browser en alleen Chrome als je daarom vraagt. Als Google de login van je Machine weigert, kun je in het inlogvenster kiezen om het in Chrome te proberen. Terwijl je Machine Chrome voor die taak gebruikt, gebruikt elke chat die tegelijk browst ook Chrome.
- In de stappen van een taak staat wanneer hij van de ene browser naar de andere is overgeschakeld.

Dit werkt in Chrome, Edge, Brave en Arc, maar niet in Firefox.

## Een browser verwijderen

Open in het dashboard **Koppelingen**, open Browsergeschiedenis en kies **Verwijderen** naast de browser. Het versturen stopt meteen. Wat de browser al heeft toegevoegd, blijft staan.

Met **Ontkoppelen** in de extensie doe je hetzelfde vanuit de browser. Als je Machine niet bereikbaar is, meldt de extensie dat en probeert hij het zelf opnieuw. Als je Browsergeschiedenis op de kaart ontkoppelt, worden alle browsers ontkoppeld. Dat gebeurt ook als je je Machine terugzet vanaf een back-up. Koppel elke browser daarna opnieuw.
