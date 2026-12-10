---
title: Browsergeschiedenis
area: connections
summary: The Machine voor Chrome laat je Machine browsen in Chrome en kan de pagina’s die je bezoekt als context delen.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 12ab71386ae6aa78
---
## Wat hij leest

Browsergeschiedenis is optioneel. Zet **Browsergeschiedenis delen** aan in de instellingen van de extensie om je geschiedenis te delen. Daarna leest hij het adres en de titel van elke pagina die je bezoekt, wanneer je die hebt bezocht en de woorden van je Google-zoekopdrachten. Hij leest nooit wat er op de pagina’s staat.

Hij laat het volgende weg:

- Incognito- en privévensters.
- Alles na een `?` in een adres, behalve de zoekwoorden van Google en enkele ID’s, zoals die van een YouTube-video.
- Delen van een adres die op een sleutel, code of lange willekeurige ID lijken, en alles daarna.
- Adressen met een gebruikersnaam of wachtwoord, inlogpagina’s, wachtwoordpagina’s, uitnodigingen, resets, bank- en betaalpagina’s en lokale adressen.
- Facturerings-, factuur-, betaal- en afrekenpagina’s van elke site: alleen de site wordt opgenomen, zonder titel.
- Titels met een eenmalige code.
- De eigen pagina’s van je Machine.
- Sites die je uitsluit, en alles terwijl de functie is gepauzeerd.

Deze filters werken zo goed mogelijk, maar kunnen iets privés missen. Sluit de site uit of verwijder de pagina als dat gebeurt.

Bezoeken die je browser synchroniseert vanaf je andere apparaten, zoals Chrome op je telefoon, worden ook opgenomen. Zet **Bezoeken van mijn andere apparaten opnemen, die deze browser synchroniseert** uit in de instellingen van de extensie om alleen bezoeken vanaf deze browser te versturen. Een bezoek dat door twee van je browsers wordt verstuurd, wordt één keer opgenomen.

Als je de functie aanzet, worden eerst de laatste 7 dagen opgehaald en daarna elke paar minuten nieuwe bezoeken. Zet je de functie uit, dan geeft de extensie de toegang tot je geschiedenis terug. Er wordt nooit iets verstuurd uit de periode waarin de functie uit stond.

## Wat hij ermee doet

Bezoeken en zoekopdrachten dienen als context: ze verschijnen in Zoeken, Vragen en Chatten, en nergens anders. Ze leveren nooit een to-do of een nakijktaak op, en geen achtergrondtaak leest ze.

Ze worden versleuteld op je Machine bewaard totdat je ze verwijdert: kies **Verwijderen** in de extensie of verwijder ze uit de geschiedenis van je browser (zie hieronder). Bij een gehoste Machine gaan ze onderweg via onze servers in de EU.

Als een update verandert hoe je Machine adressen opschoont, moeten je browsers opnieuw koppelen. Elke browser stuurt dan terug wat hij nog heeft, tot 90 dagen. Geschiedenis die je browser niet meer bewaart, kan niet worden teruggezet.

Je Machine gebruikt je geschiedenis alleen met de AI-provider die je hebt gekozen wanneer je zoekt, vragen stelt of chat.

De geschiedenis die je deelt, blijft op je Machine. Wanneer je Machine voor een taak browst, gaan de pagina’s die hij leest naar de AI die die taak uitvoert. Ze komen nooit in de gedeelde Graph van je team of een Werk-Fleet terecht, en ook niet bij je familie of vrienden. Ze worden niet opgenomen in de Knowledge-export of bij een overstap naar een andere Machine. Koppel de extensie daarvoor aan de nieuwe Machine.

Browsergeschiedenis is Persoonlijk. Als je voor je werk browst, verander je dit op de kaart naar Werk.

## Wat hij kan doen

Je Machine kan voor een taak in Chrome browsen, terwijl je bent ingelogd. Zie **Browsen voor je Machine** hieronder. Browsergeschiedenis zelf kan alleen lezen.

## Koppelen

1. Voeg [The Machine for Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) toe via de Chrome Web Store. Edge, Brave en Arc installeren de extensie daar ook. Hij staat nog niet in Firefox Add-ons. Op de eerste pagina staat hoe hij werkt. Er gebeurt niets totdat je akkoord gaat.
2. Open in het dashboard **Koppelingen**, kies **Andere** en selecteer Browsergeschiedenis. Je ziet het adres van je Machine en een code.
3. Voer het adres en de code in de extensie in. De code is 10 minuten geldig en kan één keer worden gebruikt.
4. Zet **Browsergeschiedenis delen** aan in de instellingen van de extensie als je ook je geschiedenis wilt delen. Je browser vraagt dan toegang tot je geschiedenis.

Heb je je geschiedenis al gedeeld voordat de extensie The Machine for Chrome heette? Na de update vraagt hij je één keer om akkoord te gaan met de nieuwe toestemming voor browsen. Totdat je dit doet op de extensiepagina van Chrome, houdt Chrome de extensie uitgeschakeld. Er gaat niets verloren: zodra de extensie weer aanstaat, verstuurt hij de bezoeken uit de periode waarin hij uit stond.

Wil je je Machine hier ook laten browsen? Druk op **Nakijken** in de knop van de extensie en ga akkoord. Had je de extensie eerder alleen voor je geschiedenis gekoppeld? Voer dan een nieuwe code in bij **Koppelingen** in de instellingen van de extensie. Browsen krijgt een eigen sleutel. De sleutel van je geschiedenis kan browsen niet inschakelen.

Voordat je koppelt, laat de extensie zien naar welke Machine je geschiedenis wordt verstuurd. Een browser verstuurt gegevens naar één Machine. Wil je wisselen, koppel de browser dan eerst los.

Een Machine op je eigen computer heeft een `https`-adres nodig. Wanneer je koppelt, vraagt de extensie toegang tot dat adres.

Heb je de extensie handmatig vanuit een zipbestand geladen voordat hij in de store stond? Verwijder die versie en installeer de versie uit de store. Alleen die versie wordt automatisch bijgewerkt. Koppel hem daarna opnieuw.

## In de extensie

De knop van de extensie toont de meest recente pagina’s die hij heeft verstuurd. Met **Verwijderen** haal je een pagina van je Machine. **Site uitsluiten** zorgt ervoor dat een site voortaan buiten de geschiedenis blijft. Met **Pauzeren** stop je het lezen totdat je de functie weer aanzet. Bezoeken tijdens het pauzeren worden nooit verstuurd. Kan je Machine verwijderingen niet verwerken omdat hij te oud is, dan staat er in de instellingen ‘Je Machine moet worden bijgewerkt’. De verwijderingen worden verwerkt zodra er een update is.

Als je een pagina uit de geschiedenis van je browser verwijdert, wordt die ook van je Machine verwijderd en komt hij nooit meer terug, ook niet nadat je opnieuw koppelt. Een later bezoek aan de pagina wordt wel opgenomen. Als je je hele geschiedenis wist, wordt die ook daar gewist. Het wissen van een periode wordt niet volledig doorgegeven aan je Machine: Chrome meldt alleen pagina’s waarvoor geen bezoeken meer over zijn. Gebruik daarna **Gedeelde browsergeschiedenis verwijderen**.

Dit werkt alleen als **Browsergeschiedenis delen** aanstaat. Geschiedenis die je verwijdert terwijl de functie uitstaat, wordt niet doorgegeven aan je Machine. Verwijder die geschiedenis daar: open **Koppelingen**, selecteer Browsergeschiedenis en kies **Gedeelde browsergeschiedenis verwijderen**. Alles wat je browsers tot dan toe hebben gedeeld, wordt verwijderd en komt niet meer terug. Latere bezoeken worden wel weer opgenomen.

## Browsen voor je Machine

Wanneer je Machine voor een taak een website nodig heeft, kan hij je Chrome gebruiken terwijl je bent ingelogd:

- Je Machine kan pagina’s lezen en acties uitvoeren in de tabbladen die hij opent.
- Hij opent eigen tabbladen in een venster en tabbladgroep met de naam **Je Machine gebruikt Chrome**. Hij gebruikt alleen die tabbladen, nooit je andere tabbladen. Sleep een tabblad uit de groep om het weer zelf te gebruiken.
- Alles wat hij in zijn tabbladen ziet, zoals pagin tekst, titels, berichten en schermafbeeldingen, gaat voor de taak naar je Machine en van daaruit naar de AI-provider die voor die taak is ingesteld. Dat gebeurt ook als het delen van je geschiedenis uitstaat. Webadressen in browsergegevens worden ingekort. De gegevens kunnen alles omvatten wat je accounts daar tonen, zoals berichten, gezondheidsgegevens of financiële gegevens.
- Sites in zijn tabbladen behouden de toegang die je ze al in Chrome hebt gegeven, bijvoorbeeld tot bestanden die een site mag openen, je camera of je locatie. Hij kan de cookieopslag van Chrome niet gebruiken, zelf bestanden op je computer selecteren of de instellingen van Chrome wijzigen. De goedkeuringsregels zijn hetzelfde als in zijn eigen browser.
- Hij kan geen pagina’s op deze computer of op je eigen netwerk openen, zoals die van je router of printer. Zet **Privésites** aan in de instellingen van de extensie om dat toe te staan. Hij kan apparaten op je netwerk mogelijk nog steeds via openbare namen bereiken, en opgeslagen gegevens en achtergrondprocessen van een site in Chrome kunnen nog steeds worden gelezen of gebruikt. Als Privésites uitstaat, openen zijn tabbladen geen WebSockets.
- De sitetoegang van de extensie moet in Chrome op **Op alle sites** staan. Beperk de toegang en browsen stopt meteen. De tabbladen blijven gesloten totdat je de instelling terugzet.
- Hij kan je klembord niet lezen of wijzigen, ook niet op een site die je toestemming hebt gegeven.
- Terwijl hij een tabblad gebruikt, toont Chrome een balk met de melding dat The Machine for Chrome is begonnen met het debuggen van deze browser. Dat is normaal. Als je de balk sluit, stop je je Machine.
- Het icoon van de extensie toont ON. Met **Stoppen** in de knop stop je je Machine meteen: zijn tabbladen sluiten en de taak gaat verder in de eigen browser van je Machine. Met **Laat hem hier browsen** sta je dit weer toe. Ook bij ontkoppelen en intrekken van toestemming sluiten zijn tabbladen. Wanneer Chrome de extensie opnieuw start, sluiten zijn tabbladen en gaat de taak verder in een nieuw venster.
- In het venster staan alleen zijn eigen tabbladen. Elk ander tabblad dat daar staat, sluit meteen. Sleep een tabblad uit het venster om het te bewaren. Je Machine gebruikt dat tabblad daarna niet meer.
- **Browsen met** in de extensie of op de kaart: met **Liever deze computer** gebruikt je Machine Chrome wanneer die openstaat. Met **Liever mijn Machine** gebruikt hij de eigen browser van je Machine, en alleen op jouw verzoek Chrome. Als Google weigert je Machine in te laten loggen, biedt het inlogvenster aan om het in Chrome te proberen. Zolang je Machine Chrome voor die taak gebruikt, gebruikt elke chat die tegelijkertijd browst ook Chrome.
- In de stappen van een taak staat wanneer die van de ene browser naar de andere is overgeschakeld.

Dit werkt in Chrome, Edge, Brave en Arc, maar niet in Firefox.

## Een browser verwijderen

Open in het dashboard **Koppelingen**, selecteer Browsergeschiedenis en kies **Verwijderen** naast de browser. De browser stopt meteen met versturen. Wat hij al heeft aangeleverd, blijft staan.

Kies **Ontkoppelen** in de extensie om hetzelfde vanuit de browser te doen. Als je Machine niet bereikbaar is, meldt de extensie dat en probeert hij het vanzelf opnieuw. Als je Browsergeschiedenis op de kaart ontkoppelt, worden alle browsers losgekoppeld. Dat gebeurt ook als je je Machine terugzet vanaf een back-up. Koppel daarna elke browser opnieuw.
