---
title: Microsoft OneDrive
area: connections
summary: Reacties, vermeldingen en bijgehouden wijzigingen in je Word-bestanden in OneDrive. Nieuwe documenten en wijzigingen wachten op je akkoord.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 040927963beb9a14
---
## Wat er wordt gelezen

**Microsoft OneDrive** leest je Word-bestanden in OneDrive, op een gehoste Machine en op je eigen computer. Outlook hoeft niet gekoppeld te zijn. Zie hieronder voor Google Docs. Je Machine haalt het volgende op:

- Reacties en antwoorden op je Word-bestanden, en reacties waarin iemand je vermeldt.
- Bijgehouden wijzigingen in je Word-bestanden.
- De tekst van de Word-bestanden in je eigen OneDrive, die als kennis wordt bewaard (zie hieronder).

De eerste synchronisatie gaat 7 dagen terug. Elk item is gekoppeld aan de personen en projecten in je [Graph](graph.md). Een reactie die om je aandacht vraagt, wordt een to-do.

## Wat er wordt bewaard

Je Machine bewaart de tekst van je documenten, zodat hij weet wat erin staat wanneer hij aan een to-do werkt. Je hoeft niets in te schakelen.

- Van Microsoft OneDrive: de Word-bestanden, pdf's en tekst-, Markdown- en CSV-bestanden in je eigen OneDrive.
- Van Google Docs: de documenten die je voor je Machine hebt geselecteerd en de documenten die hij heeft gemaakt. Hij ziet de rest van je Drive niet. Als hij toegang heeft tot je hele Drive, bewaart hij ook je Sheets (het eerste tabblad) en Slides.

De documenten blijven actueel: een wijziging wordt opgehaald zodra een document ongeveer 15 minuten niet is gewijzigd. Oudere documenten worden na de eerste synchronisatie ook opgehaald, een paar tegelijk.

Lange documenten worden volledig bewaard, in delen. Je Machine weet waar elk deel staat: bij welke kop, op welke pagina van een pdf of in welke cellen van een spreadsheet. Bij een vraag, het werk aan een to-do en een gekoppelde AI met **Berichten** ingeschakeld, krijgt hij het deel dat antwoord geeft, niet alleen het begin.

Je vindt ze via Zoeken. Bij het werk aan een to-do worden alleen documenten uit hetzelfde gebied gebruikt, Werk of Persoonlijk. Een document wordt nooit vanzelf een to-do.

Als een document wordt verwijderd, naar de prullenbak gaat, niet langer met je wordt gedeeld of uit je OneDrive wordt verplaatst, verdwijnen de tekst en reacties van je Machine. Een mislukte controle van je Google-login verwijdert een bewaarde kopie niet.

Bestanden die anderen met je delen in OneDrive, bestanden op gedeelde schijven, gescande pdf's en andere bestandstypen worden niet bewaard. Je Machine leest ze alleen wanneer een to-do ze nodig heeft.

## Bestanden die anderen met je delen

Microsoft stopt in november 2026 met het weergeven van deze bestanden. Gedeelde bestanden en vermeldingen in bestanden van anderen komen dan alleen via de eigen e-mails van Microsoft bij je Machine terecht. Koppel ook [Outlook](microsoft.md) en laat die e-mails ingeschakeld. Een to-do die uit zo'n e-mail komt, opent de e-mail. De knop erin opent het bestand. Een gedeeld bestand of een vermelding zonder e-mail wordt niet gezien.

## Wat je Machine kan doen

Wanneer een to-do de tekst van een document nodig heeft, leest je Machine dat document alleen terwijl hij aan die to-do werkt. Hij kan Word-, pdf- en tekstbestanden lezen.

Hij zoekt ook naar allerlei bestanden in je eigen OneDrive en geeft je de link. Hij zoekt niet in SharePoint-sites of in bestanden die met je zijn gedeeld. Hij kan de tekst van een gescande pdf niet lezen.

Hij kan een antwoord op een reactie opstellen. Word kan antwoorden niet van buitenaf plaatsen, dus kopieer je het concept naar Word.

Hij accepteert nooit een suggestie, lost nooit een reactie op, deelt nooit een bestand en wijzigt nooit een document zonder je akkoord.

Wil je hem alleen dingen laten doen? Schakel dan **Reacties en gedeelde berichten lezen** uit onder **Details**. Je Machine zoekt en leest dan alleen de bestanden die je to-do's nodig hebben, en maakt nieuwe bestanden.

## Documenten maken en bewerken

Je Machine kan een nieuw document maken of een document wijzigen waar een to-do over gaat:

- Hij maakt meteen een nieuw document als de to-do of een skill daarom vraagt. Het document is privé en staat in je eigen OneDrive of Google Drive. Bij de to-do staat **Open het document**. Het delen van het document of de link ernaar versturen wacht op je akkoord.
- Een wijziging aan een bestaand document bereidt hij alleen voor. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te bekijken en druk daarna op **Opslaan**. Een wijziging die je in de chat van de to-do vraagt, voert hij meteen uit.
- Hij schrijft alleen in het document zoals jij het hebt bekeken. Als iemand het intussen heeft gewijzigd, wordt er niets geschreven en laat de to-do dat weten. Vraag om een nieuw concept.
- In Talk leest hij de volledige wijziging hardop voor en wacht hij op een duidelijk ja.
- Als Microsoft of Google een nieuw document niet toestaat, legt de to-do uit waarom en toont hij **Nakijken en maken** om het opnieuw te proberen.

Hij kan tekst vervangen en tekst, alinea's en koppen toevoegen. In Google Docs kan hij ook opmaak toepassen: vet, cursief, onderstrepen, links, koppen, lijsten met opsommingstekens en genummerde lijsten, een pagina-einde en ruimte na alinea's. Een nieuw Google-document krijgt die ruimte automatisch. **Wijzigingen nakijken** toont elke wijziging.

Wanneer hij tekst schrijft voor een pagina van iemand anders, zoals een item in diens lijst of artikel, leest hij eerst de bestaande items en volgt hij de koppen, onderdelen, lengte en toon. Hij kan geen tabellen maken. Afbeeldingen, bijgehouden wijzigingen en velden blijven zoals ze zijn.

Een document voor een Werk-to-do wordt opgeslagen in het account van dat bedrijf, nooit in een persoonlijk account. Op je eigen computer kan een Google-account dat voor Gmail is gekoppeld en toegang heeft tot Drive ook nieuwe Google Docs maken. Als geen account geschikt is, vertelt de to-do wat je voor Werk moet koppelen: Microsoft OneDrive of Google Docs, als je Machine dat kan gebruiken.

Als het document niet de laatste stap is, zoals een antwoord met de link ernaar, blijft de to-do open en stelt hij die stap op voor je akkoord.

Bewerken is inbegrepen wanneer je koppelt. Bij een oudere koppeling waarmee je alleen kunt lezen, staat **Bewerken toestaan** onder **Koppelingen**. Druk er één keer op en accepteer.

## Waar je toestemming voor geeft

Microsoft vraagt één keer je toestemming om je bestanden te lezen en te wijzigen, ook bestanden die met je zijn gedeeld. Elke wijziging wacht nog steeds op je akkoord bij de bijbehorende to-do. De toegang tot je e-mail en agenda verandert niet.

Als je die toestemming later intrekt, staat bij Microsoft OneDrive **Wacht op je OK om documenten te lezen** onder **Koppelingen**.

## Koppelen

Op een gehoste Machine of op je eigen computer die aan je account is gekoppeld:

- Open **Koppelingen**, dan **Documenten en bestanden**, en kies **Microsoft OneDrive**.
- Druk op **Inloggen met Microsoft** en geef toestemming om je bestanden te lezen en te bewerken.

Als Microsoft lezen niet toestaat, wordt de koppeling niet toegevoegd. Als je op **Bewerken toestaan** drukt en Microsoft bewerken niet toestaat, laat Microsoft dat weten.

## Google Docs

Open op een gehoste Machine **Koppelingen**, dan **Documenten en bestanden**, en kies **Google Docs**. Google vraagt je toestemming om de documenten te bekijken die je aanwijst, ze te bewerken en nieuwe documenten te maken. Gmail hoeft niet gekoppeld te zijn en de toegang tot je Gmail verandert niet.

Daarna doet je Machine het volgende:

- Hij leest een Google-document waarnaar wordt gelinkt in de berichten van een to-do, of dat in de chat is geplakt, alleen terwijl hij aan die to-do werkt.
- Hij bereidt wijzigingen aan dat document voor. Elke wijziging wacht op je akkoord, zoals hierboven beschreven.
- Hij maakt nieuwe privédocumenten in je Google Drive.

Als er in het gebied van een to-do meer dan één Google Docs-koppeling is, leest en wijzigt hij een bestand via een koppeling waarmee hij het kan openen en wijzigen.

Hij bewaart de tekst van de documenten die je voor hem hebt geselecteerd en de documenten die hij heeft gemaakt, zoals hierboven beschreven. Hij zoekt niet in de rest van je Drive. Hij ziet reacties, gedeelde bestanden en suggesties alleen in documenten die hij heeft gemaakt. Daarvoor zou hij toegang tot je hele Drive nodig hebben, maar daar vraagt hij niet om.

## Google Sheets en Slides

Als bij Google Docs onder **Koppelingen** **Toegang geven tot Sheets en Slides** staat, druk erop en geef toegang tot beide. Google vraagt toestemming om je Machine je Sheets- en Slides-bestanden te laten bekijken. Hij kan ze niet wijzigen.

Daarna leest je Machine ook een Google Sheets- of Slides-bestand waarnaar wordt gelinkt in de berichten van een to-do, of dat in de chat is geplakt, alleen terwijl hij aan die to-do werkt:

- Uit een spreadsheet leest hij eerst het gekoppelde tabblad of de gekoppelde cellen, daarna de andere tabbladen, tot maximaal 2.000 cellen. Een formule wordt weergegeven als de waarde ervan. Verborgen tabbladen worden alleen gelezen als ernaar wordt gelinkt of om wordt gevraagd.
- Uit presentaties leest hij de tekst en de sprekersnotities, op volgorde. Afbeeldingen en grafieken worden niet gelezen.

### Sheets en Slides bewerken

Zodra je Machine ze heeft gelezen, kan hij ook een Sheets- of Slides-bestand wijzigen waarnaar wordt gelinkt in een to-do of dat in de chat is geplakt. Dat werkt net als bij een document wijzigen: hij bereidt de wijziging alleen voor, **Wijzigingen nakijken** toont de wijziging en er wordt niets opgeslagen voordat je op **Opslaan** drukt.

Google staat hem alleen toe de bestanden te wijzigen die je voor hem selecteert. De eerste keer staat er bij de to-do **Toegang geven**. Druk erop, kies het bestand in het venster van Google, ga terug en druk op **Opslaan**. Dit moet je één keer per bestand doen.

- In een spreadsheet: nieuwe celwaarden in een tabblad, rijen toevoegen onder de laatste rij of een nieuw tabblad maken. Bij elke cel zie je de oude en nieuwe waarde. Waarden worden als tekst toegevoegd. Een formule wordt alleen als formule toegevoegd als de to-do dat zegt.
- In presentaties: tekst op één dia vervangen, met de oude en nieuwe tekst, of een nieuwe dia met een titel en tekst maken.
- Hij schrijft alleen in het bestand zoals jij het hebt bekeken. Als iemand die cellen of dia's intussen heeft gewijzigd, wordt er niets opgeslagen en laat de to-do dat weten.

Opmaak, grafieken, afbeeldingen en Excel- of PowerPoint-bestanden blijven zoals ze zijn.

Vraag in de chat naar het tabblad, de cellen of de dia's die je bedoelt als het om een groot bestand gaat. Als een bestand privé is van iemand anders, is verwijderd of een Excel- of PowerPoint-bestand is, laat de to-do dat weten. Een Google Drive-link werkt op dezelfde manier als het om een Google Docs-, Sheets- of Slides-bestand gaat.

## Google Docs op je eigen computer

Op je eigen computer kan je Machine een nieuw Google-document maken in een Gmail-account dat daar is ingelogd en al toegang heeft tot Drive. Hij leest je andere Google Docs of de reacties daarop niet. Onder **Documenten en bestanden** staat de koppeling als Google Docs, voor dat account. Hij kan ook een document wijzigen dat hij daar voor een to-do heeft gemaakt.

Hij leest ook een Google Sheets- of Slides-bestand waarnaar wordt gelinkt in een to-do of dat in de chat is geplakt, als die Google-login al toegang heeft tot Drive, Sheets of Slides. Hij vraagt Google nooit om meer toegang en wijzigt die bestanden daar niet. Als Google dit niet toestaat, schakel je de Google Sheets- of Slides-API in bij het eigen Google-project van die login.

## Personen en projecten

Op de pagina van een persoon, organisatie of project staan de **Documenten**, met de nieuwste bovenaan. Elk document opent in de bijbehorende app. Een bijlage opent het bericht waarin die is ontvangen. Een notitie zonder link opent hier.

Documenten uit je berichten, waarvoor geen extra toegang nodig is:

- Links naar Google Docs-, Sheets-, Slides- en Drive-bestanden, OneDrive- en SharePoint-bestanden en pagina's in Notion, Figma en Dropbox, in e-mails, chats en uitnodigingen voor meetings.
- Bestanden als bijlage bij een bericht: pdf, Word, Excel, PowerPoint en dergelijke. Afbeeldingen en logo's worden niet weergegeven.
- Bestanden die met je zijn gedeeld via de eigen e-mails van Google of Microsoft, onder de persoon die ze heeft gedeeld.

Een document hoort bij iemand als die persoon het naar je heeft gestuurd, of als jij het naar die persoon en hooguit vier anderen hebt gestuurd. Iemand in Cc telt niet mee. Nieuwsbrieven, automatische e-mails en e-mails aan meer dan 20 personen tellen ook niet mee. Bestanden van een meeting horen bij de organisator en bij de deelnemers als er hooguit vijf zijn.

Elk document staat er één keer, met wie het het laatst heeft gedeeld en wanneer. Als uit je berichten niet blijkt hoe het heet, zie je waar het is verstuurd, zoals **In: Q1 renewal**. Als er ook geen onderwerp is, wordt het niet weergegeven.

Documenten die je Machine bewaart, zoals je Word-bestanden, geselecteerde Google Docs, [Notion](notion.md)-pagina's en [Obsidian](obsidian.md)-notities:

- Staan op de pagina van de persoon die eigenaar is van een document of het als laatste heeft bewerkt, en op de pagina van diens organisatie.
- Staan op de pagina van degene over wie een document gaat: die persoon wordt genoemd in de titel of mapnaam, of komt steeds terug in de tekst. Alleen een voornaam is niet genoeg. Als twee personen dezelfde naam hebben en het document niet duidelijk maakt over wie het gaat, staat het op geen van beide pagina's.
- Staan op de pagina van een project als de berichten ernaar linken, of als het document naar het project is genoemd of erover gaat.

Hiervoor is geen AI nodig en het kost niets extra. Na een update worden je oudere berichten en notities beetje bij beetje gelezen, dus een pagina kan zich over een paar uur vullen.

Bij het voorbereiden van een to-do worden de bewaarde documenten gebruikt van de personen die erbij horen en die de documenten bezitten of hebben bewerkt, en de documenten van het project.

Alleen documenten die je zelf kunt openen, worden weergegeven. Een persoonlijk document of een persoonlijke notitie wordt nooit op een Werk-pagina getoond. Een Werk-document wordt nooit op een Persoonlijk-pagina getoond. Documenten komen niet in de Graph van je team terecht en een gekoppelde AI krijgt deze lijst niet.

## Werk of persoonlijk

De documenten volgen het label Werk of Persoonlijk van hun koppeling, net als e-mail. Werkdocumenten kunnen volgens je [deelregels](sharing-rules.md) in de Graph van je team terechtkomen. Persoonlijke documenten nooit.

## Ontkoppelen

Open **Koppelingen**, kies Microsoft OneDrive of Google Docs, open **Details** en kies **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft staan. Op een gehoste Machine opent **Ontkoppelen ↗** je installatiepagina, waar de login is opgeslagen.
