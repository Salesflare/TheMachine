---
title: Browsergeschiedenis
area: connections
summary: Met The Machine voor Chrome kan je Machine in je Chrome browsen en de pagina’s die je bezoekt als context delen.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 75277f64ce968e87
---
## Wat er wordt gelezen

Browsergeschiedenis delen is optioneel. Zet **Browsergeschiedenis delen** aan bij de instellingen van de extensie om je geschiedenis te delen. De extensie leest dan het adres en de titel van elke pagina die je bezoekt, wanneer je die hebt bezocht en de woorden van je Google-zoekopdrachten. De inhoud van pagina’s wordt nooit gelezen.

De extensie slaat het volgende over:

- Incognito- en privévensters.
- Alles na een `?` in een adres, behalve de zoekwoorden van Google en enkele id’s, zoals die van een YouTube-video.
- Delen van een adres die op een sleutel, code of lange willekeurige id lijken, en alles daarna.
- Adressen met een gebruikersnaam of wachtwoord, inlogpagina’s, wachtwoordpagina’s, uitnodigingen, resetpagina’s, bank- en betaalpagina’s en lokale adressen.
- Facturerings-, factuur-, betaal- en afrekenpagina’s van elke site. Alleen de site wordt opgeslagen, zonder titel.
- Titels met een eenmalige code.
- De eigen pagina’s van je Machine.
- Sites die je uitsluit en alles zolang de functie is gepauzeerd.

Deze filters werken zo goed mogelijk, maar kunnen iets privés missen. Sluit de site uit of verwijder de pagina als dat gebeurt.

Bezoeken die je browser synchroniseert vanaf je andere apparaten, zoals Chrome op je telefoon, worden ook meegenomen. Zet **Bezoeken opnemen die deze browser synchroniseert vanaf mijn andere apparaten** uit bij de instellingen van de extensie om alleen bezoeken vanuit deze browser te versturen. Een bezoek dat door twee van je browsers wordt verstuurd, wordt maar één keer opgenomen.

Als je de functie aanzet, worden eerst de afgelopen 7 dagen opgehaald. Daarna worden nieuwe bezoeken om de paar minuten opgehaald. Zet je de functie uit, dan trekt de extensie de toegang tot je geschiedenis in. Er wordt nooit iets verstuurd uit de periode waarin de functie uitstaat.

## Wat ermee gebeurt

Bezoeken en zoekopdrachten maken nooit to-do’s aan en komen niet in reviews terecht.

Ze worden versleuteld op je Machine bewaard totdat je ze verwijdert: kies **Verwijderen** in de extensie of verwijder ze uit de geschiedenis van je browser (zie hieronder). Op een gehoste Machine lopen ze onderweg via onze servers in de EU.

Als een update verandert hoe je Machine adressen opschoont, moeten je browsers opnieuw koppelen. Elke browser stuurt dan terug wat hij nog heeft, tot maximaal 90 dagen. Geschiedenis die je browser niet meer bewaart, kan niet worden teruggezet.

Je Machine gebruikt gedeelde geschiedenis met de AI-provider die je hebt gekozen wanneer je zoekt, vragen stelt of praat. Nadat je de bijgewerkte privacyverklaring in de browserextensie hebt geaccepteerd, kan je Machine ook overeenkomende geschiedenis gebruiken om op de achtergrond to-do’s voor te bereiden. Als je de verklaring overslaat, blijft delen doorgaan.

Geschiedenis gebruiken voor de voorbereiding staat standaard aan zodra je akkoord gaat en je geschiedenis deelt. Je zet dit uit door Browsergeschiedenis te openen bij **Koppelingen** en **Gebruiken om to-do’s voor te bereiden** uit te zetten. De wijziging geldt vanaf de volgende poging, ook voor to-do’s die al klaarstaan of opnieuw worden geprobeerd.

Alleen overeenkomende pagina’s en zoekopdrachten van de afgelopen 30 dagen binnen het eigen gebied van de to-do kunnen helpen bij de voorbereiding. Ze komen niet in reviews of concepten terecht. Als je een pagina verwijdert of de gedeelde geschiedenis verwijdert, wordt die bij de volgende poging niet meer meegenomen.

Gedeelde geschiedenis komt niet in de gedeelde Graph van je team, Werk-Fleets of het delen met familie en vrienden terecht. Ook komt die niet in de Knowledge-export. Wanneer je Machine voor een taak browset, wordt de inhoud die hij op pagina’s leest doorgestuurd naar de AI die de taak uitvoert.

Als je overstapt naar een nieuwe Machine, blijven opgeslagen bezoeken, zoekopdrachten en browserkoppelingen achter. Je gesprekken en transcripten verhuizen mee en kunnen nog sporen van eerder browsen bevatten. Koppel de extensie aan je nieuwe Machine.

Browsergeschiedenis is Persoonlijk. Als je voor je werk browset, wijzig je dit op de bijbehorende kaart naar Werk.

## Wat ermee kan

Je Machine kan voor een taak in je Chrome browsen, ingelogd als jij. Zie **Browsen voor je Machine** hieronder. Browsergeschiedenis zelf leest alleen.

## Koppelen

1. Installeer [The Machine voor Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) via de Chrome Web Store. Edge, Brave en Arc installeren de extensie daar ook. De extensie staat nog niet in Firefox Add-ons. Op de eerste pagina staat hoe hij werkt. Er gebeurt niets totdat je akkoord gaat.
2. Open in het dashboard **Koppelingen**, kies **Andere** en selecteer Browsergeschiedenis. Je ziet het adres van je Machine en een code.
3. Voer het adres en de code in de extensie in. De code is 10 minuten geldig en kan één keer worden gebruikt.
4. Zet **Browsergeschiedenis delen** aan bij de instellingen van de extensie om ook je geschiedenis te delen. Je browser vraagt dan om toegang tot je geschiedenis.

Deelde je je geschiedenis al voordat de extensie The Machine voor Chrome heette? Na de update wordt je één keer gevraagd de nieuwe toestemming voor browsen te accepteren. Tot je dat doet op de pagina met Chrome-extensies, houdt Chrome de extensie uitgeschakeld. Er gaat niets verloren: zodra de extensie weer aanstaat, verstuurt hij de bezoeken uit de periode waarin hij uitstond.

Druk op **Nakijken** in de knop van de extensie en ga akkoord om je Machine ook hier te laten browsen. Eerder alleen gekoppeld voor je geschiedenis? Voer dan een nieuwe code uit **Koppelingen** in bij de instellingen van de extensie. Browsen heeft een eigen sleutel. De sleutel voor je geschiedenis kan browsen niet inschakelen.

Voordat je koppelt, laat de extensie zien naar welke Machine je geschiedenis wordt verstuurd. Een browser verstuurt gegevens naar één Machine. Wil je wisselen, koppel de browser dan eerst los.

Een Machine op je eigen computer heeft een `https`-adres nodig. De extensie vraagt om toegang tot dat adres wanneer je koppelt.

Heb je de extensie handmatig vanuit een zipbestand geladen voordat hij in de Store stond? Verwijder die versie en installeer de versie uit de Store. Alleen die versie wordt automatisch bijgewerkt. Koppel hem daarna opnieuw.

## In de extensie

De knop van de extensie toont de nieuwste pagina’s die hij heeft verstuurd. Met **Verwijderen** haal je een pagina van je Machine. Met **Site uitsluiten** stop je het delen van die site en de bijbehorende subdomeinen en verwijder je alle eerder gedeelde bezoeken en zoekopdrachten ervan, ook als die niet meer in de lijst staan.

Met **Pauzeren** stop je het lezen totdat je de functie weer aanzet. Bezoeken tijdens het pauzeren worden nooit verstuurd. Zolang de extensie gekoppeld is, bewaart hij verwijderingen waarvoor je Machine nog moet worden bijgewerkt.

Als je de verbinding verbreekt of de toegang intrekt voordat een oudere Machine een uitgesloten site kan verwijderen, wordt de browser toch losgekoppeld. De extensie laat weten of er mogelijk nog oude geschiedenis aanwezig is. Verwijder die door Browsergeschiedenis te openen bij **Koppelingen** en **Gedeelde browsergeschiedenis verwijderen** te kiezen. Hiermee verwijder je alle gedeelde geschiedenis.

Als je een pagina uit de geschiedenis van je browser verwijdert, wordt die ook van je Machine verwijderd en komt die nooit terug, ook niet nadat je opnieuw koppelt. Een later bezoek aan die pagina wordt wel opgenomen. Als je je volledige geschiedenis wist, wordt die ook daar verwijderd. Een periode wissen verwijdert de geschiedenis op je Machine niet helemaal: Chrome geeft alleen pagina’s door waarvoor geen bezoeken meer over zijn. Gebruik daarna **Gedeelde browsergeschiedenis verwijderen**.

Dit werkt zolang **Browsergeschiedenis delen** aanstaat. Geschiedenis die je verwijdert terwijl de functie uitstaat, wordt niet van je Machine verwijderd. Verwijder die daar in plaats daarvan: open **Koppelingen**, open Browsergeschiedenis en kies **Gedeelde browsergeschiedenis verwijderen**. Alles wat je browsers tot dat moment hebben gedeeld, wordt verwijderd en komt niet terug. Latere bezoeken worden wel opgenomen.

## Browsen voor je Machine

Wanneer je Machine voor een taak een website nodig heeft, kan hij je Chrome gebruiken, ingelogd als jij:

- Je Machine kan pagina’s in de tabbladen die hij opent lezen en ermee werken.
- Hij opent eigen tabbladen in een venster en tabbladgroep met de naam **Je Machine gebruikt Chrome**. Hij gebruikt alleen die tabbladen, nooit je andere tabbladen. Sleep een tabblad uit de groep om het weer zelf te gebruiken.
- Als Chrome een van die tabbladen niet gereed kan maken om veilig te browsen, wordt dat tabblad gesloten.
- Pagina’s die hij opent, worden niet als je geschiedenis gedeeld. Als geschiedenis delen aanstaat, worden ze ook uit je Chrome-geschiedenis verwijderd, tenzij je ze zelf ook hebt bezocht.
- Wat hij in zijn tabbladen ziet, zoals pagin tekst, titels, berichten en schermafbeeldingen, wordt naar je Machine gestuurd voor de taak en vandaar naar de AI-provider die voor die taak is ingesteld. Dit gebeurt ook als geschiedenis delen uitstaat. Webadressen in browsergegevens worden ingekort. De gegevens kunnen alles omvatten wat je accounts daar tonen, zoals berichten, gezondheidsgegevens of financiële gegevens.
- Sites behouden in zijn tabbladen de toegang die je ze al in Chrome hebt gegeven, zoals bestanden die een site kan openen, je camera of je locatie. Hij kan de cookiebewaarplaats van Chrome niet gebruiken, zelf bestanden op je computer kiezen of de instellingen van Chrome wijzigen. De goedkeuringsregels zijn hetzelfde als in zijn eigen browser.
- Je Machine opent nooit pagina’s op je eigen computer of thuisnetwerk.
- Een verzoek aan een openbare naam kan nog steeds een apparaat op je netwerk bereiken voordat Chrome het adres controleert. Opgeslagen gegevens van een site en achtergrondprocessen in Chrome kunnen nog steeds worden gelezen of gebruikt. De tabbladen van je Machine openen geen WebSocket- of WebTransport-verbindingen.
- De site-toegang van de extensie moet in Chrome op **Op alle sites** staan. Beperk de toegang en browsen wordt meteen uitgeschakeld. De tabbladen worden gesloten totdat je de instelling terugzet.
- Je Machine kan je klembord niet lezen of wijzigen, ook niet op een site die je toestemming hebt gegeven.
- Wanneer hij een tabblad gebruikt, toont Chrome een balk met de melding dat The Machine voor Chrome is begonnen met het debuggen van deze browser. Dat is normaal. Als je de balk sluit, stop je je Machine.
- De badge van de extensie toont AAN. Met **Stoppen** in de knop stop je de functie meteen: de tabbladen worden gesloten en de taak gaat verder in de eigen browser van je Machine. Met **Hier laten browsen** zet je de functie weer aan. Loskoppelen en toegang intrekken sluiten de tabbladen ook. Wanneer Chrome de extensie opnieuw start, worden de tabbladen gesloten en gaat de taak verder in een nieuw venster.
- In het venster staan alleen de eigen tabbladen. Alle andere tabbladen daarin worden meteen gesloten. Sleep een tabblad uit het venster om het te behouden. Je Machine gebruikt dat tabblad daarna niet meer.
- **Browsen met** in de extensie of op de kaart: met **Liever deze computer** gebruikt je Machine je Chrome wanneer die openstaat. Met **Liever mijn Machine** gebruikt hij de eigen browser van je Machine en alleen je Chrome wanneer je daarom vraagt. Als Google de login van je Machine weigert, biedt het inlogvenster aan om het in je Chrome te proberen. Terwijl je Machine voor die taak je Chrome gebruikt, gebruikt elke chat die tegelijk browset ook je Chrome.
- In de stappen van een taak staat wanneer die van de ene browser naar de andere is overgeschakeld.

Dit werkt in Chrome, Edge, Brave en Arc, maar niet in Firefox.

## Een browser verwijderen

Open in het dashboard **Koppelingen**, open Browsergeschiedenis en kies **Verwijderen** naast de browser. De browser stopt meteen met versturen. Wat al is opgehaald, blijft staan.

Met **Ontkoppelen** in de extensie doe je hetzelfde vanuit de browser. Als je Machine niet bereikbaar is, laat de extensie dat weten en probeert hij het automatisch opnieuw. Als je Browsergeschiedenis op de bijbehorende kaart loskoppelt, worden alle browsers losgekoppeld. Dat gebeurt ook als je je Machine herstelt vanuit een back-up. Koppel elke browser daarna opnieuw.
