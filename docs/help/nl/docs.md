---
title: Microsoft OneDrive
area: connections
summary: Reacties, vermeldingen en bijgehouden wijzigingen in je Word-bestanden in OneDrive. Nieuwe documenten en wijzigingen wachten op je OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 1ea856aa8e3cc6af
---
## Wat het leest

**Microsoft OneDrive** leest je Word-bestanden in OneDrive, op een gehoste Machine en op je eigen computer. Outlook hoeft niet gekoppeld te zijn. Zie hieronder voor Google Docs. Het haalt het volgende op:

- Reacties en antwoorden op je Word-bestanden, en reacties waarin je wordt genoemd.
- Bijgehouden wijzigingen in je Word-bestanden.
- De tekst van de Word-bestanden in je eigen OneDrive, die als kennis wordt bewaard (zie hieronder).

De eerste synchronisatie gaat 7 dagen terug. Elk item is gekoppeld aan de personen en projecten in je [Graph](graph.md). Een reactie waarvoor je iets moet doen, wordt een to-do.

## Wat het bewaart

Je Machine bewaart de tekst van je documenten, zodat hij weet wat erin staat wanneer hij aan een to-do werkt. Je hoeft niets aan te zetten.

- Vanuit Microsoft OneDrive: de Word-bestanden, pdf's en tekst-, Markdown- en CSV-bestanden in je eigen OneDrive.
- Vanuit Google Docs: de documenten die je voor je Machine hebt geselecteerd en de documenten die hij heeft gemaakt. De rest van je Drive kan hij niet zien. Met toegang tot je hele Drive kan hij al je Google Docs zien, en ook je Sheets (het eerste tabblad) en Slides. Zie [Google Docs op je eigen computer](docs.md#google-docs-on-your-own-computer) voor je eigen computer.

Hij houdt ze actueel: een wijziging wordt opgehaald zodra het document ongeveer 15 minuten ongewijzigd is gebleven. Oudere documenten worden na de eerste synchronisatie ook opgehaald, steeds een paar tegelijk.

Hij bewaart een lang document helemaal, in delen, en weet waar elk deel staat: de kop, de pagina van een pdf of de cellen van een spreadsheet. Vraag stellen, werken aan een to-do en een gekoppelde AI met **Berichten** ingeschakeld krijgen het deel dat antwoord geeft, niet alleen het begin.

Je kunt ze vinden met Zoeken. Bij het werk aan een to-do worden alleen documenten uit het eigen gebied gebruikt, Werk of Persoonlijk. Een document wordt nooit vanzelf een to-do.

Als een document wordt verwijderd, naar de prullenbak wordt verplaatst, niet meer met je wordt gedeeld of uit je OneDrive wordt verplaatst, verdwijnen de tekst en reacties ervan uit je Machine. Als een Google-inlogcontrole mislukt, wordt een bewaarde kopie niet verwijderd.

Bestanden die anderen met je delen in OneDrive, bestanden op gedeelde stations, gescande pdf's en andere soorten bestanden worden niet bewaard. Je Machine leest ze alleen wanneer een to-do ze nodig heeft.

## Bestanden die anderen met je delen

Microsoft stopt in november 2026 met het tonen van deze bestanden. Gedeelde bestanden en vermeldingen in bestanden van anderen bereiken je Machine dan alleen nog via e-mails van Microsoft zelf. Koppel ook [Outlook](microsoft.md) en laat die e-mails staan. Een to-do die daaruit voortkomt, opent de e-mail en de knop daarin opent het bestand. Een gedeeld bestand of een vermelding zonder e-mail wordt niet gezien.

## Wat het kan doen

Wanneer een to-do de tekst van een document nodig heeft, leest je Machine dat document, alleen zolang hij aan die to-do werkt. Hij kan Word-, pdf- en tekstbestanden lezen.

Hij zoekt ook naar bestanden van elk type in je eigen OneDrive en geeft je de link. Hij zoekt niet op SharePoint-sites of in bestanden die met je zijn gedeeld. De tekst van een gescande pdf kan hij niet lezen.

Hij kan een conceptantwoord op een reactie schrijven. Word kan geen antwoorden van buitenaf plaatsen, dus kopieer je het concept naar Word.

Hij accepteert nooit een suggestie, lost nooit een reactie op, deelt nooit een bestand en wijzigt nooit een document zonder je OK.

Wil je hem alleen gebruiken om dingen te doen, schakel dan **Reacties en gedeelde berichten lezen** uit onder **Details**. Hij zoekt en leest dan alleen de bestanden die je to-do's nodig hebben, en maakt nieuwe bestanden.

## Documenten maken en bewerken

Je Machine kan een nieuw document schrijven of een document wijzigen waar een to-do over gaat:

- Hij maakt meteen een nieuw document wanneer een to-do of skill daarom vraagt. Het document is privé, in je eigen OneDrive of Google Drive. De to-do toont **Open het document**. Delen of de link versturen wacht op je OK.
- Een wijziging in een bestaand document bereidt hij alleen voor. Druk op **Wijzigingen nakijken** om elke alinea voor en na te zien en druk daarna op **Opslaan**. Een wijziging waar je in de chat van de to-do om vraagt, voert hij meteen uit.
- Hij schrijft alleen in het document zoals jij het hebt gezien. Als iemand het intussen heeft gewijzigd, wordt er niets geschreven en meldt de to-do dat. Vraag om een nieuw concept.
- In Talk leest hij de hele wijziging hardop voor en wacht hij op een duidelijk ja.
- Als Microsoft of Google het maken van een nieuw document weigert, legt de to-do uit waarom en toont hij **Nakijken en maken**, zodat je het opnieuw kunt proberen.

Hij kan tekst vervangen en tekst, alinea's en koppen toevoegen. In Google Docs kan hij ook opmaak toepassen: vet, cursief, onderstrepen, links, koppen, lijsten met opsommingstekens en genummerde lijsten, een pagina-einde en ruimte na alinea's. Een nieuw Google-document krijgt die ruimte automatisch. **Wijzigingen nakijken** toont elke wijziging.

Wanneer hij tekst schrijft voor de pagina van iemand anders, zoals een item in diens lijst of artikel, leest hij eerst de bestaande items en volgt hij de koppen, onderdelen, lengte en toon daarvan. Hij kan geen tabellen maken. Afbeeldingen, bijgehouden wijzigingen en velden blijven zoals ze zijn.

Een document van een Werk-to-do komt in het account van dat bedrijf, nooit in een persoonlijk account. Op je eigen computer kan een Google-account dat voor Gmail is gekoppeld en toegang heeft tot Drive ook nieuwe Google Docs maken. Als geen account geschikt is, vertelt de to-do wat je voor Werk moet koppelen: Microsoft OneDrive of Google Docs, als je Machine dat kan gebruiken.

Als het document niet de laatste stap is, bijvoorbeeld een antwoord met de link, blijft de to-do open en maakt hij een concept voor die stap, dat op je OK wacht.

Bewerken is inbegrepen wanneer je de koppeling maakt. Bij een oudere koppeling met alleen leestoegang staat **Bewerken toestaan** onder **Koppelingen**. Druk er één keer op en accepteer.

## Waar het om vraagt

Microsoft vraagt één keer om je OK om je bestanden te lezen en te wijzigen, ook bestanden die met je zijn gedeeld. Elke wijziging wacht nog steeds op je OK bij de bijbehorende to-do. Je toegang tot e-mail en agenda verandert niet.

Als je die toestemming later intrekt, toont Microsoft OneDrive **Wacht op je OK om documenten te lezen** onder **Koppelingen**.

## Koppelen

Op een gehoste Machine of op je eigen computer die aan je account is gekoppeld:

- Open **Koppelingen**, daarna **Documenten en bestanden**, en kies **Microsoft OneDrive**.
- Druk op **Inloggen met Microsoft** en geef toestemming om je bestanden te lezen en te bewerken.

Als Microsoft lezen niet toestaat, wordt de koppeling niet toegevoegd. Als je op **Bewerken toestaan** drukt en Microsoft bewerken niet toestaat, meldt hij dat.

## Google Docs

Open op een gehoste Machine **Koppelingen**, daarna **Documenten en bestanden**, en kies **Google Docs**. Google vraagt je toestemming om de documenten te zien die je aanwijst en te bewerken, en om nieuwe te maken. Gmail hoeft niet gekoppeld te zijn en je Gmail-toegang verandert niet.

Je Machine doet daarna het volgende:

- Hij leest een Google-document waarnaar in de berichten van een to-do wordt gelinkt, of dat in de chat ervan is geplakt, alleen zolang hij aan die to-do werkt.
- Hij bereidt wijzigingen in dat document voor. Elke wijziging wacht op je OK, zoals hierboven beschreven.
- Hij maakt nieuwe privédocumenten in je Google Drive.

Als er meerdere Google Docs-koppelingen zijn in het gebied van een to-do, leest en wijzigt hij een bestand via een koppeling waarmee hij het kan openen en wijzigen.

Hij bewaart de tekst van de documenten die je voor hem hebt geselecteerd en de documenten die hij heeft gemaakt, zoals hierboven beschreven. De rest van je Drive doorzoekt hij niet. Hij ziet reacties, gedeelde bestanden en suggesties alleen in documenten die hij zelf heeft gemaakt. Daarvoor zou toegang tot je hele Drive nodig zijn, maar daar vraagt hij niet om.

## Google Sheets en Slides

Als bij Google Docs onder **Koppelingen** **Toegang geven tot Sheets en Slides** staat, druk er dan op en geef toestemming voor beide. Google vraagt toestemming zodat je Machine je Sheets- en Slides-bestanden kan zien. Hij kan ze niet wijzigen.

Je Machine leest daarna ook een Google Sheet- of Slides-bestand waarnaar in de berichten van een to-do wordt gelinkt, of dat in de chat ervan is geplakt, maar alleen zolang hij aan die to-do werkt:

- Uit een Sheet leest hij eerst het gekoppelde tabblad of de gekoppelde cellen, daarna de andere tabbladen, tot maximaal 2.000 cellen. Een formule wordt als de bijbehorende waarde weergegeven. Verborgen tabbladen worden alleen gelezen als ernaar wordt gelinkt of als erom wordt gevraagd.
- Uit Slides leest hij de tekst en sprekersnotities, in volgorde. Afbeeldingen en grafieken worden niet gelezen.

### Sheets en Slides bewerken

Zodra je Machine ze kan lezen, kan hij ook een Sheet- of Slides-bestand wijzigen waarnaar in een to-do wordt gelinkt of dat in de chat ervan is geplakt. Dat werkt hetzelfde als bij een document: hij bereidt de wijziging alleen voor, **Wijzigingen nakijken** toont de wijziging en er wordt niets geschreven totdat je op **Opslaan** drukt.

Google laat hem alleen de bestanden wijzigen die je voor hem selecteert. De eerste keer toont de to-do **Toegang geven**. Druk erop, kies het bestand in het venster van Google, ga daarna terug en druk op **Opslaan**. Dit moet je voor elk bestand één keer doen.

- In een Sheet: nieuwe celwaarden op een tabblad, rijen onder de laatste rij of een nieuw tabblad. Elke cel toont de oude en nieuwe waarde. Waarden worden als tekst ingevoerd. Een formule wordt alleen als formule ingevoerd wanneer de to-do dat zegt.
- In Slides: tekst op één dia vervangen, met de oude en nieuwe tekst, of een nieuwe dia met een titel en tekst.
- Hij schrijft alleen in het bestand zoals jij het hebt gezien. Als iemand intussen de cellen of dia's heeft gewijzigd, wordt er niets geschreven en meldt de to-do dat.

Opmaak, grafieken, afbeeldingen en Excel- of PowerPoint-bestanden blijven zoals ze zijn.

Vraag in de chat naar het tabblad, de cellen of de dia's die je bedoelt als het bestand groot is. Als een bestand privé is voor iemand anders, verwijderd is of een Excel- of PowerPoint-bestand is, meldt de to-do dat. Een Google Drive-link werkt hetzelfde wanneer die naar een Google-document, Sheet of Slides-bestand verwijst.

## Google Docs op je eigen computer

Op je eigen computer kan je Machine een nieuw Google-document maken in een Gmail-account dat daar is ingelogd en al toegang heeft tot Drive. Onder **Documenten en bestanden** wordt dat account weergegeven als Google Docs. Hij kan ook een document wijzigen dat hij daar voor een to-do heeft gemaakt.

Als die login je Drive al kan lezen, kan je Machine ook je Google Docs lezen:

1. Open **Koppelingen**, daarna **Documenten en bestanden**.
2. Druk onder Google Docs bij het account dat je wilt gebruiken op **Mijn Google Docs lezen**.

Je hoeft niet nog een keer in te loggen en Google wordt nergens anders om gevraagd. Als de knop niet wordt getoond, kan die login je Drive niet lezen.

- Hij bewaart de tekst van je Docs, Sheets (het eerste tabblad) en Slides, ook die met je zijn gedeeld, met de nieuwste eerst. Bestanden op gedeelde stations worden niet meegenomen.
- Hij leest ze alleen. Hij haalt geen reacties, vermeldingen of gedeelde bestanden op, dus die worden geen to-do.
- Ze vallen onder Werk of Persoonlijk, net als het Gmail-account waar ze vandaan komen. Wijzig je de ene, dan verandert de andere ook.
- Open Google Docs daar en daarna **Details** en **Ontkoppelen** om te stoppen. Gmail blijft gekoppeld en wat al is opgehaald, blijft staan.
- Als je dat Gmail-account ontkoppelt, stopt ook de koppeling met Google Docs. Je krijgt een melding voordat je bevestigt.
- Een bestand dat Google niet kan exporteren omdat het te groot is, wordt overgeslagen totdat het verandert.

Je Machine leest ook een Google Sheet- of Slides-bestand waarnaar in een to-do wordt gelinkt of dat in de chat ervan is geplakt, als die Google-login al toegang heeft tot Drive, Sheets of Slides. Hij vraagt Google nooit om meer toegang en wijzigt die bestanden daar niet. Als Google weigert, schakel dan de Google Sheets- of Slides-API in bij het eigen Google-project van die login.

## Bij personen en projecten

Op de pagina van een persoon, organisatie of project staan de **Documenten**, met de nieuwste eerst. Elk document opent in de bijbehorende app. Een bijlage opent het bericht waarin die is ontvangen. Een notitie zonder link opent hier.

Documenten uit je berichten, zonder extra toegang:

- Links naar Google Docs-, Sheets-, Slides- en Drive-bestanden, OneDrive- en SharePoint-bestanden en pagina's in Notion, Figma en Dropbox, in e-mails, chats en uitnodigingen voor meetings.
- Bestanden die aan een bericht zijn toegevoegd, zoals pdf-, Word-, Excel- en PowerPoint-bestanden. Afbeeldingen en logo's worden niet getoond.
- Bestanden die met je zijn gedeeld via e-mails van Google of Microsoft zelf, onder de persoon die ze heeft gedeeld.

Een document hoort bij iemand als die persoon het naar je heeft gestuurd, of als jij het naar die persoon en maximaal vier anderen hebt gestuurd. In Cc staan telt niet mee, net als nieuwsbrieven, automatische e-mails of e-mails aan meer dan 20 mensen. Bestanden van een meeting horen bij de organisator en bij de deelnemers als er maximaal vijf zijn.

Elk document staat er één keer, met wie het het laatst heeft gedeeld en wanneer. Als je berichten niet vermelden hoe het heet, zie je waar het is verstuurd, bijvoorbeeld **In: Q1 renewal**. Als er ook geen onderwerp is, wordt het niet getoond.

Documenten die je Machine bewaart, zoals je Word-bestanden, geselecteerde Google Docs, pagina's in [Notion](notion.md) en notities in [Obsidian](obsidian.md):

- Op de pagina van de persoon die eigenaar is van een document of het als laatste heeft bewerkt, en op de pagina van diens organisatie.
- Op de pagina van de persoon over wie een document gaat: de titel of mapnamen verwijzen naar die persoon, of de tekst gaat steeds weer over die persoon. Alleen een voornaam is niet genoeg. Als twee mensen dezelfde naam hebben en het document niet duidelijk maakt over wie het gaat, staat het op geen van beide pagina's.
- Op de pagina van een project als de berichten ernaar linken, of als het document ernaar is vernoemd of erover gaat.

Hiervoor is geen AI nodig en het kost niets extra. Na een update worden je oudere berichten en notities stukje bij beetje gelezen, dus een pagina kan zich in een paar uur vullen.

Bij het voorbereiden van een to-do worden de bewaarde documenten gebruikt die eigendom zijn van de personen bij die to-do of door hen zijn bewerkt, en de documenten op de projectpagina.

Alleen documenten die je zelf kunt openen, worden getoond. Een persoonlijk document of een persoonlijke notitie wordt nooit op een Werk-pagina getoond, en een Werk-document nooit op een persoonlijke pagina. Documenten komen niet in de Graph van je team terecht en een gekoppelde AI krijgt deze lijst niet.

## Werk of persoonlijk

Een document krijgt het label Werk of Persoonlijk van de bijbehorende koppeling, net als e-mail. Werk-documenten kunnen volgens je [deelregels](sharing-rules.md) in de Graph van je team terechtkomen. Persoonlijke documenten nooit.

## Ontkoppelen

Open **Koppelingen**, daarna Microsoft OneDrive of Google Docs, **Details** en **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft staan. Open op een gehoste Machine met **Verwijderen ↗** de bijbehorende regel op je installatiepagina en druk daar op **Verwijderen**.
