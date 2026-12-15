---
title: Browsergeschiedenis
area: connections
summary: The Machine voor Chrome laat je Machine in Chrome browsen en kan de bezochte pagina's als context delen.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 94cd1becaf24d4f1
---
## Wat wordt er gelezen?

Browsergeschiedenis is optioneel. Zet **Browsergeschiedenis delen** aan bij de instellingen van de extensie om je geschiedenis te delen. Daarna leest de extensie het adres en de titel van elke pagina die je bezoekt, wanneer je die hebt bezocht en de woorden van je Google-zoekopdrachten. De inhoud van pagina's wordt nooit gelezen.

De extensie slaat het volgende over:

- Incognito- en privévensters.
- Alles na een `?` in een adres, behalve de zoekwoorden van Google en een paar ID's, zoals die van een YouTube-video.
- Delen van een adres die eruitzien als een sleutel, code of lange willekeurige ID, en alles daarna.
- Adressen met een gebruikersnaam of wachtwoord, inlogpagina's, wachtwoordpagina's, uitnodigingen, resets, bank- en betaalpagina's en lokale adressen.
- Facturerings-, factuur-, betaal- en afrekenpagina's van websites. Alleen de website wordt opgeslagen, zonder titel.
- Titels met een eenmalige code.
- De eigen pagina's van je Machine.
- Websites die je uitsluit en alles zolang de geschiedenis is gepauzeerd.

Deze filters werken zo goed mogelijk, maar kunnen iets privé's missen. Sluit de website uit of verwijder de pagina als dat gebeurt.

Bezoeken die je browser synchroniseert vanaf je andere apparaten, zoals Chrome op je telefoon, worden ook gedeeld. Zet **Bezoeken van andere apparaten opnemen die door deze browser worden gesynchroniseerd** uit bij de instellingen van de extensie om alleen bezoeken van deze browser te delen. Een bezoek dat door twee van je browsers wordt gedeeld, wordt maar één keer opgeslagen.

Als je de functie aanzet, worden eerst de afgelopen 7 dagen gedeeld. Daarna worden nieuwe bezoeken om de paar minuten gedeeld. Zet je de functie uit, dan trekt de extensie de toegang tot je geschiedenis in. Bezoeken uit de periode dat de functie uit stond, worden nooit gedeeld.

## Wat gebeurt ermee?

Bezoeken en zoekopdrachten maken geen to-do’s aan en worden niet gebruikt voor beoordelingen.

Ze worden versleuteld op je Machine bewaard totdat je ze verwijdert: kies **Verwijderen** in de extensie of verwijder ze uit de geschiedenis van je browser (zie hieronder). Als je Machine gehost wordt, gaan ze onderweg via onze servers in de EU.

Als een update verandert hoe je Machine adressen opschoont, moeten je browsers opnieuw koppelen. Elke browser stuurt dan terug wat hij nog heeft, tot maximaal 90 dagen. Geschiedenis die je browser niet meer bewaart, kan niet worden teruggezet.

Je Machine gebruikt gedeelde geschiedenis met de AI-aanbieder die je hebt gekozen wanneer je zoekt, vragen stelt of praat. Na je akkoord met de bijgewerkte privacyverklaring in de browserextensie kan passende geschiedenis ook op de achtergrond helpen met to-do’s. Sla je de melding over, dan blijft delen aan.

Na je akkoord staat voorbereiding standaard aan wanneer je geschiedenis deelt. Zet **Gebruiken om to-do’s voor te bereiden** uit bij Browsergeschiedenis in **Koppelingen**. Dat geldt vanaf de volgende poging, ook voor wachtende to-do’s en nieuwe pogingen.

Alleen passende pagina’s en zoekopdrachten van de afgelopen 30 dagen uit hetzelfde gebied helpen bij het voorbereiden. Ze blijven uit beoordelingen en concepten. Verwijderde pagina’s en gewiste geschiedenis worden vanaf de volgende poging niet meer gebruikt.

Gedeelde geschiedenis gaat niet naar de Gedeelde Graph, een Werk-Fleet, familie of vrienden. De Knowledge-export bevat die niet. Als je Machine voor een taak browst, gaat wat hij op pagina’s leest naar de AI die de taak uitvoert.

Bij een verhuizing blijven opgeslagen bezoeken, zoekopdrachten en browserkoppelingen achter. Je gesprekken en transcripties gaan mee en kunnen sporen van eerdere browseractiviteiten bevatten. Koppel de extensie aan je nieuwe Machine.

Browsergeschiedenis is Persoonlijk. Browse je voor je werk, zet de instelling dan op Werk op de kaart.

## Wat kan de functie doen?

Je Machine kan voor een taak browsen in Chrome, terwijl je bent ingelogd. Zie hieronder **Browsen voor je Machine**. Browsergeschiedenis zelf leest alleen.

## Koppelen

1. Voeg [The Machine voor Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) toe vanuit de Chrome Web Store. Je kunt de extensie ook vanuit de Chrome Web Store installeren in Edge, Brave en Arc. Hij staat nog niet in Firefox Add-ons. Op de eerste pagina staat hoe de extensie werkt. Er gebeurt niets voordat je akkoord gaat.
2. Open **Koppelingen** in het dashboard, kies **Andere** en selecteer Browsergeschiedenis. Je ziet het adres van je Machine en een code.
3. Vul het adres en de code in de extensie in. De code is 10 minuten geldig en kan één keer worden gebruikt.
4. Zet **Browsergeschiedenis delen** aan bij de instellingen van de extensie als je je geschiedenis ook wilt delen. Je browser vraagt dan om toegang tot je geschiedenis.

Deelde je je geschiedenis al voordat de extensie The Machine voor Chrome heette? Na de update vraagt de extensie één keer om toestemming voor de nieuwe browsemachtiging. Totdat je die toestemming geeft via de extensiepagina van Chrome, houdt Chrome de extensie uitgeschakeld. Je raakt niets kwijt. Zodra de extensie weer actief is, deelt hij de bezoeken uit de periode dat hij uit stond.

Wil je je Machine hier ook laten browsen, druk dan op **Nakijken** in de knop van de extensie en ga akkoord. Had je de extensie eerder alleen voor je geschiedenis gekoppeld? Voer dan een nieuwe code in bij de instellingen van de extensie onder **Koppelingen**. Browsen heeft een eigen sleutel. Met de sleutel voor je geschiedenis kun je browsen niet inschakelen.

Voordat je koppelt, laat de extensie zien naar welke Machine je geschiedenis wordt gestuurd. Een browser stuurt gegevens naar één Machine. Wil je overschakelen, koppel dan eerst de huidige browser los.

Een Machine op je eigen computer heeft een `https`-adres nodig. Wanneer je koppelt, vraagt de extensie om toegang tot dat adres.

Heb je de extensie handmatig vanuit een zipbestand geladen voordat hij in de winkel stond? Verwijder die versie en installeer de versie uit de winkel. Alleen die versie wordt automatisch bijgewerkt. Koppel de extensie daarna opnieuw.

## In de extensie

De knop van de extensie toont de laatst gedeelde pagina’s. Met **Verwijderen** haal je er een van je Machine. **Website uitsluiten** stopt delen voor die site en zijn subdomeinen en verwijdert alle eerder gedeelde bezoeken en zoekopdrachten, ook als ze niet meer op de lijst staan.

Met **Pauzeren** stopt het lezen tot je het weer aanzet. Bezoeken tijdens de pauze worden niet gedeeld. Kan je Machine een verwijdering nog niet verwerken, dan bewaart de extensie die tot de Machine is bijgewerkt.

Verwijder je een pagina uit de geschiedenis van je browser, dan wordt die ook van je Machine verwijderd. De pagina komt nooit terug, ook niet nadat je opnieuw koppelt. Een later bezoek aan de pagina wordt wel gedeeld. Wis je je hele geschiedenis, dan wordt die ook op je Machine gewist. Als je een periode wist, wordt niet alles van je Machine verwijderd: Chrome meldt alleen pagina's waar geen bezoeken meer van zijn. Gebruik daarna **Gedeelde browsergeschiedenis verwijderen**.

Dit werkt zolang **Browsergeschiedenis delen** aanstaat. Geschiedenis die je verwijdert terwijl de functie uitstaat, wordt niet van je Machine verwijderd. Verwijder die in plaats daarvan daar: ga naar **Koppelingen**, open Browsergeschiedenis en kies **Gedeelde browsergeschiedenis verwijderen**. Alles wat je browsers tot dat moment hebben gedeeld, wordt verwijderd en komt niet terug. Latere bezoeken worden wel gedeeld.

## Browsen voor je Machine

Als je Machine voor een taak een website nodig heeft, kan hij Chrome gebruiken terwijl je bent ingelogd:

- Je Machine kan pagina's lezen en ermee werken in de tabbladen die hij opent.
- Hij opent eigen tabbladen in een venster en tabbladgroep met de naam **Je Machine gebruikt Chrome**. Hij gebruikt alleen die tabbladen, nooit je andere tabbladen. Sleep een tabblad uit de groep om het weer zelf te gebruiken.
- Kan Chrome een van die tabbladen niet klaarzetten om veilig te browsen, dan wordt dat tabblad gesloten.
- Pagina's die hij opent, worden niet als je geschiedenis gedeeld. Als het delen van je geschiedenis aanstaat, worden ze ook uit je Chrome-geschiedenis verwijderd, tenzij je ze zelf ook hebt bezocht.
- Wat hij in zijn tabbladen ziet, zoals tekst op een pagina, titels, berichten en schermafbeeldingen, gaat naar je Machine voor de taak en vervolgens naar de AI-aanbieder die voor die taak is ingesteld. Dat gebeurt ook als het delen van je geschiedenis uitstaat. Webadressen in browsergegevens worden ingekort. De gegevens kunnen bijvoorbeeld bestaan uit berichten en gezondheids- of financiële gegevens die in je accounts staan.
- Websites in zijn tabbladen houden de machtigingen die je ze al in Chrome hebt gegeven, zoals toegang tot bestanden die een website kan openen, je camera of je locatie. Je Machine kan de cookieopslag van Chrome niet gebruiken, zelf geen bestanden op je computer kiezen en de instellingen van Chrome niet wijzigen. De goedkeuringsregels zijn hetzelfde als in zijn eigen browser.
- Je Machine opent nooit pagina's op je eigen computer of thuisnetwerk.
- Een verzoek naar een openbare domeinnaam kan een apparaat op je netwerk toch bereiken voordat Chrome het adres controleert. Opgeslagen gegevens van websites en achtergrondprocessen in Chrome kunnen nog steeds worden gelezen of gebruikt. De tabbladen van je Machine openen geen WebSocket- of WebTransport-verbindingen.
- De toegang van de extensie tot websites moet in Chrome op **Op alle sites** staan. Beperk je die toegang, dan stopt het browsen meteen en worden de tabbladen gesloten totdat je de instelling terugzet.
- Je Machine kan je klembord niet lezen of aanpassen, ook niet op een website die je daarvoor toestemming hebt gegeven.
- Wanneer je Machine een tabblad gebruikt, toont Chrome een balk met de melding dat The Machine voor Chrome is begonnen met het debuggen van deze browser. Dat is normaal. Sluit je de balk, dan stopt je Machine.
- Op het badge van de extensie staat AAN. Met **Stoppen** in de knop van de extensie stop je de functie meteen: de tabbladen worden gesloten en de taak gaat verder in de eigen browser van je Machine. Met **Hier laten browsen** schakel je de functie weer in. Ook bij Ontkoppelen en Intrekken worden de tabbladen gesloten. Wanneer Chrome de extensie opnieuw start, worden de tabbladen gesloten en gaat de taak verder in een nieuw venster.
- In het venster staan alleen de eigen tabbladen van je Machine. Elk ander tabblad wordt meteen gesloten. Sleep een tabblad uit het venster om het te behouden. Je Machine gebruikt dat tabblad daarna niet meer.
- Met **Browsen met** in de extensie of op de kaart kies je hoe je Machine browst. **Liever deze computer** gebruikt Chrome wanneer die openstaat. **Liever mijn Machine** gebruikt de eigen browser van je Machine en alleen Chrome als je daarom vraagt. Als Google je Machine niet laat inloggen, kun je in het inlogvenster kiezen om het in Chrome te proberen. Terwijl je Machine voor die taak Chrome gebruikt, maakt elke chat die tegelijkertijd browst ook gebruik van Chrome.
- In de stappen van een taak staat wanneer die van de ene browser naar de andere is overgeschakeld.

Dit werkt in Chrome, Edge, Brave en Arc, maar niet in Firefox.

## Een browser verwijderen

Ga in het dashboard naar **Koppelingen**, open Browsergeschiedenis en kies **Verwijderen** naast de browser. De browser stopt meteen met gegevens sturen. Wat hij al heeft gedeeld, blijft staan.

Met **Ontkoppelen** in de extensie doe je hetzelfde vanuit de browser. Kan de extensie je Machine niet bereiken, dan krijg je daar een melding van en probeert hij het automatisch opnieuw. Als je Browsergeschiedenis op de kaart loskoppelt, worden alle browsers losgekoppeld. Dat gebeurt ook als je je Machine terugzet vanaf een back-up. Koppel elke browser daarna opnieuw.
