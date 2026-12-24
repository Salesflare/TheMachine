---
title: Microsoft OneDrive
area: connections
summary: Reacties, vermeldingen en bijgehouden wijzigingen in je Word-bestanden in OneDrive. Nieuwe documenten en wijzigingen wachten op je OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, doc_pages.py, machine/sources/google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: a6b672b8138cbc52
---
## Wat er wordt gelezen

**Microsoft OneDrive** leest je Word-bestanden in OneDrive, op een gehoste Machine en op je eigen computer. Je hoeft Outlook niet te koppelen. Zie hieronder voor Google Docs. Je Machine haalt het volgende op:

- Reacties en antwoorden op je Word-bestanden, en reacties waarin je wordt genoemd.
- Bijgehouden wijzigingen in je Word-bestanden.
- De tekst van de Word-bestanden in je eigen OneDrive, die als kennis wordt bewaard (zie hieronder).

De eerste synchronisatie gaat 7 dagen terug. Elk item wordt gekoppeld aan de mensen en projecten in je [Graph](graph.md). Een reactie waarvoor jij iets moet doen, wordt een to-do.

## Wat er wordt bewaard

Je Machine bewaart de tekst van je documenten, zodat hij weet wat erin staat wanneer hij aan een to-do werkt. Je hoeft niets in te schakelen.

- Uit Microsoft OneDrive: de Word-bestanden, pdf's en tekst-, Markdown- en CSV-bestanden in je eigen OneDrive.
- Uit Google Docs: de documenten die je voor je Machine hebt geselecteerd en de documenten die hij heeft gemaakt. De rest van je Drive ziet hij niet. Als hij toegang heeft tot je hele Drive, ook je Sheets (het eerste tabblad) en Slides.

Je Machine houdt de documenten actueel: een wijziging wordt opgehaald zodra het document ongeveer 15 minuten niet is gewijzigd. Oudere documenten worden na de eerste synchronisatie ook opgehaald, een paar tegelijk.

Lange documenten worden volledig bewaard, in delen. Je Machine weet waar elk deel staat: bij de kop, op een pagina van een pdf of in de cellen van een spreadsheet. Bij een vraag, tijdens het werk aan een to-do en voor een gekoppelde AI met **Berichten** ingeschakeld wordt het deel opgehaald dat antwoord geeft, niet alleen het begin.

Je vindt ze via Zoeken. Tijdens het werk aan een to-do worden alleen documenten uit hetzelfde gebied gebruikt, Werk of Persoonlijk. Een document wordt nooit vanzelf een to-do.

Als een document wordt verwijderd, naar de prullenbak wordt verplaatst, niet meer met je wordt gedeeld of uit je OneDrive wordt verplaatst, verdwijnen de tekst en reacties van je Machine. Als een Google-inlogcontrole mislukt, wordt een opgeslagen kopie niet verwijderd.

Bestanden die anderen met je delen in OneDrive, bestanden in gedeelde stations, gescande pdf's en andere soorten bestanden worden niet bewaard. Je Machine leest ze alleen wanneer dat nodig is voor een to-do.

## Bestanden die anderen met je delen

Microsoft stopt in november 2026 met het weergeven van deze bestanden. Gedeelde bestanden en vermeldingen in bestanden van anderen komen daarna alleen via e-mails van Microsoft bij je Machine terecht. Koppel ook [Outlook](microsoft.md) en laat die e-mails binnenkomen. Een to-do op basis van zo'n e-mail opent de e-mail. De knop daarin opent het bestand. Een gedeeld bestand of vermelding zonder e-mail wordt niet gezien.

## Wat je Machine kan doen

Wanneer een to-do de tekst van een document nodig heeft, leest je Machine dat document, alleen zolang hij aan die to-do werkt. Hij kan Word-, pdf- en tekstbestanden lezen.

Hij zoekt ook naar bestanden van elk type in je eigen OneDrive en geeft je de link. Hij zoekt niet op SharePoint-sites of in bestanden die met je zijn gedeeld. De tekst van een gescande pdf kan hij niet lezen.

Je Machine kan een antwoord op een reactie opstellen. Word kan van buitenaf geen antwoorden plaatsen, dus kopieer het concept naar Word.

Zonder je OK accepteert hij nooit een suggestie, lost hij geen reactie op, deelt hij geen bestand en wijzigt hij geen document.

Wil je je Machine alleen gebruiken om dingen te doen? Schakel dan **Reacties en gedeelde berichten lezen** uit onder **Details**. Hij zoekt en leest dan alleen de bestanden die nodig zijn voor je to-do's en maakt nieuwe bestanden.

## Documenten maken en bewerken

Je Machine kan een nieuw document maken of een document wijzigen waar een to-do over gaat:

- Een nieuw document maakt hij meteen wanneer de to-do of een skill daarom vraagt. Het is privé en staat in je eigen OneDrive of Google Drive. In de to-do staat **Open het document**. Het document delen of de link versturen wacht op je OK.
- Een wijziging aan een bestaand document bereidt hij alleen voor. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te zien, en druk daarna op **Opslaan**. Een wijziging die je in de chat van de to-do vraagt, voert hij meteen uit.
- Hij schrijft alleen in het document zoals jij het hebt gezien. Als iemand het intussen heeft gewijzigd, wordt er niets geschreven en meldt de to-do dat. Vraag om een nieuw concept.
- In Talk leest hij de hele wijziging hardop voor en wacht hij op een duidelijk ja.
- Als Microsoft of Google een nieuw document weigert, vertelt de to-do waarom en toont hij **Nakijken en maken** om het opnieuw te proberen.

Je Machine kan tekst vervangen en tekst, alinea's en koppen toevoegen. In Google Docs kan hij ook tekst opmaken: vet, cursief en onderstrepen, links, koppen, lijsten met opsommingstekens en genummerde lijsten, een pagina-einde en ruimte na alinea's. Die ruimte wordt automatisch toegevoegd aan een nieuw Google-document. **Wijzigingen nakijken** toont elke wijziging.

Wanneer hij tekst schrijft voor de pagina van iemand anders, bijvoorbeeld een item in diens lijst of artikel, leest hij eerst de bestaande items en sluit hij aan bij de koppen, onderdelen, lengte en toon. Hij kan geen tabellen maken. Afbeeldingen, bijgehouden wijzigingen en velden blijven zoals ze zijn.

Een document voor een Werk-to-do komt in het account van dat bedrijf terecht, nooit in een persoonlijk account. Op je eigen computer kan een Google-account dat voor Gmail is gekoppeld en toegang tot Drive heeft ook nieuwe Google Docs maken. Als er geen geschikt account is, vertelt de to-do wat je voor Werk moet koppelen: Microsoft OneDrive of Google Docs, als je Machine dat kan gebruiken.

Als het document niet de laatste stap is, bijvoorbeeld een antwoord met de link ernaar, blijft de to-do open en stelt hij die stap op voor je OK.

Bewerken is inbegrepen wanneer je verbinding maakt. Bij een oudere koppeling waarmee je alleen kunt lezen, staat **Bewerken toestaan** onder **Koppelingen**. Druk er één keer op en accepteer.

## Waar je Machine om vraagt

Microsoft vraagt je één keer om toestemming om je bestanden te lezen en te wijzigen, ook bestanden die met je zijn gedeeld. Elke wijziging wacht nog steeds op je OK bij de bijbehorende to-do. De toegang tot je e-mail en agenda verandert niet.

Als je die toestemming later intrekt, staat bij Microsoft OneDrive **Wacht op je OK om documenten te lezen** onder **Koppelingen**.

## Koppelen

Op een gehoste Machine of op je eigen computer die aan je account is gekoppeld:

- Open **Koppelingen**, dan **Documenten en bestanden**, en kies **Microsoft OneDrive**.
- Druk op **Inloggen met Microsoft** en geef toestemming om je bestanden te lezen en te bewerken.

Als Microsoft lezen niet toestaat, wordt de koppeling niet toegevoegd. Als je op **Bewerken toestaan** drukt en Microsoft bewerken niet toestaat, krijg je daar bericht van.

## Google Docs

Open op een gehoste Machine **Koppelingen**, dan **Documenten en bestanden**, en kies **Google Docs**. Google vraagt je toestemming om de documenten te bekijken die je aanwijst en ze te bewerken, en om nieuwe documenten te maken. Je hoeft Gmail niet te koppelen en de toegang tot Gmail verandert niet.

Daarna doet je Machine het volgende:

- Hij leest een Google-document waarnaar wordt gelinkt in de berichten van een to-do of dat in de chat ervan is geplakt, alleen zolang hij aan die to-do werkt.
- Hij bereidt wijzigingen aan dat document voor. Elke wijziging wacht op je OK, zoals hierboven beschreven.
- Hij maakt nieuwe privédocumenten in je Google Drive.

Als er in het gebied van een to-do meer dan één Google Docs-koppeling is, leest en wijzigt je Machine een bestand via een koppeling waarmee hij het kan openen en wijzigen.

Hij bewaart de tekst van de documenten die je voor hem hebt geselecteerd en de documenten die hij heeft gemaakt, zoals hierboven beschreven. De rest van je Drive doorzoekt hij niet. Reacties, gedeelde bestanden en suggesties ziet hij alleen in documenten die hij zelf heeft gemaakt. Voor meer toegang zou hij je hele Drive moeten kunnen gebruiken, maar daar vraagt hij niet om.

## Google Sheets en Slides

Staat **Toegang geven aan Sheets en Slides** bij Google Docs onder **Toegang geven tot Sheets en Slides**? Druk erop en geef voor beide toestemming. Google vraagt of je Machine je Sheets- en Slides-bestanden mag bekijken. Hij kan ze niet wijzigen.

Daarna leest je Machine ook een Google Sheet- of Slides-bestand waarnaar wordt gelinkt in de berichten van een to-do of dat in de chat ervan is geplakt, alleen zolang hij aan die to-do werkt:

- Uit een sheet leest hij eerst het gekoppelde tabblad of de gekoppelde cellen, daarna de andere tabbladen, tot 2.000 cellen. Een formule wordt als de waarde ervan weergegeven. Verborgen tabbladen worden alleen gelezen als ernaar wordt gelinkt of erom wordt gevraagd.
- Uit slides leest hij de tekst en sprekersnotities, in volgorde. Afbeeldingen en grafieken worden niet gelezen.

### Sheets en Slides bewerken

Zodra je Machine ze kan lezen, kan hij ook een Sheet- of Slides-bestand wijzigen waarnaar wordt gelinkt in een to-do of dat in de chat ervan is geplakt. Dat werkt hetzelfde als bij een document: hij bereidt de wijziging alleen voor, **Wijzigingen nakijken** toont de wijziging en er wordt niets geschreven voordat je op **Opslaan** drukt.

Google staat hem alleen toe de bestanden te wijzigen die je voor hem selecteert. De eerste keer staat in de to-do **Toegang geven**. Druk erop, kies het bestand in het venster van Google, ga terug en druk op **Opslaan**. Dit hoef je maar één keer per bestand te doen.

- In een sheet: nieuwe waarden voor cellen op een tabblad, rijen onder de laatste rij of een nieuw tabblad. Voor en na worden voor elke cel getoond. Waarden worden als tekst ingevoerd. Een formule wordt alleen als formule ingevoerd als de to-do dat zegt.
- In slides: tekst op één slide vervangen, met de tekst voor en na de wijziging, of een nieuwe slide met een titel en tekst.
- Hij schrijft alleen in het bestand zoals jij het hebt gezien. Als iemand intussen de cellen of slides heeft gewijzigd, wordt er niets geschreven en meldt de to-do dat.

De opmaak en grafieken, afbeeldingen en Excel- of PowerPoint-bestanden blijven zoals ze zijn.

Vraag in de chat om het tabblad, de cellen of de slides die je bedoelt als het om een groot bestand gaat. Als een bestand privé is voor iemand anders, is verwijderd of een Excel- of PowerPoint-bestand is, vertelt de to-do dat. Een Google Drive-link werkt op dezelfde manier als het om een Google-document, Sheet of Slides-bestand gaat.

## Google Docs op je eigen computer

Op je eigen computer kan je Machine een nieuw Google-document maken in een Gmail-account dat daar is ingelogd en al toegang tot Drive heeft. Hij leest je andere Google-documenten of de reacties daarop niet. Onder **Documenten en bestanden** staat Google Docs voor dat account. Hij kan ook een document wijzigen dat hij daar voor een to-do heeft gemaakt.

Je Machine leest ook een Google Sheet- of Slides-bestand waarnaar wordt gelinkt in een to-do of dat in de chat ervan is geplakt, als die Google-login al toegang heeft tot Drive, Sheets of Slides. Hij vraagt Google nooit om meer toegang en wijzigt die bestanden daar niet. Als Google dit niet toestaat, schakel je de Google Sheets- of Slides-API in bij het eigen Google-project van die login.

## Mensen en projecten

Elk document dat je Machine bewaart, laat ook zien waar het bij hoort:

- Op de pagina van de persoon die het document bezit of als laatste heeft bewerkt, en op de pagina van diens organisatie. Je Machine haalt die namen uit het bestand zelf, nooit uit de lijst met mensen met wie het is gedeeld.
- Op de pagina van een project als de berichten daar naar het Google-document linken, of als de titel van het document de projectnaam is. Word-bestanden worden alleen op basis van de titel aan een project gekoppeld.
- In de voorbereiding van een to-do als die to-do over die mensen of dat project gaat.

Op de pagina van een record staan de documenten onder **Documenten**, met de nieuwste bewerking bovenaan. Elk document wordt geopend in Google Docs of Word.

Een persoonlijk document verschijnt nooit op een Werk-pagina en komt nooit bij een Werk-to-do terecht. Een Werk-document verschijnt nooit op een persoonlijke pagina. Documenten komen niet in de Graph van je team.

## Werk of persoonlijk

Je Machine volgt het label Werk of Persoonlijk van de koppeling, net als bij e-mail. Werkdocumenten kunnen volgens je [deelregels](sharing-rules.md) in de Graph van je team terechtkomen. Persoonlijke documenten komen daar nooit in.

## Ontkoppelen

Open **Koppelingen**, dan Microsoft OneDrive of Google Docs, **Details** en **Ontkoppelen**. Je Machine leest dan geen bestanden meer. Wat hij al heeft opgehaald, blijft bewaard. Op een gehoste Machine opent **Ontkoppelen ↗** je installatiepagina, waar de login staat.
