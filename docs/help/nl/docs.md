---
title: Microsoft OneDrive
area: connections
summary: Reacties, vermeldingen en bijgehouden wijzigingen in je Word-bestanden in OneDrive. Nieuwe documenten en wijzigingen wachten op je OK.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 4d804b8bc6d22791
---
## Wat het leest

**Microsoft OneDrive** leest je Word-bestanden in OneDrive, op een gehoste Machine en op je eigen computer. Outlook hoeft niet gekoppeld te zijn. Zie hieronder voor Google Docs. Het haalt het volgende op:

- Reacties en antwoorden op je Word-bestanden, en reacties waarin je wordt genoemd.
- Bijgehouden wijzigingen in je Word-bestanden.
- De tekst van de Word-bestanden in je eigen OneDrive, die als kennis wordt opgeslagen (zie hieronder).

De eerste synchronisatie gaat 7 dagen terug. Elk item linkt naar de mensen en projecten in je [Graph](graph.md). Een reactie waarvoor jij iets moet doen, wordt een to-do.

## Wat het bewaart

Je Machine bewaart de tekst van je documenten, zodat hij weet wat erin staat wanneer hij aan een to-do werkt. Je hoeft niets in te schakelen.

- Van Microsoft OneDrive: de Word-bestanden, pdf's en tekst-, Markdown- en CSV-bestanden in je eigen OneDrive.
- Van Google Docs: de documenten die je voor je Machine hebt geselecteerd en de documenten die hij heeft gemaakt. Hij ziet de rest van je Drive niet. Als hij toegang heeft tot je hele Drive, bewaart hij ook je Sheets (het eerste tabblad) en Slides.

Hij houdt ze up-to-date: een wijziging wordt opgehaald zodra een document ongeveer 15 minuten niet is gewijzigd. Ook oudere documenten worden opgehaald, beetje bij beetje, na de eerste synchronisatie.

Hij bewaart een lang document in delen en weet waar elk deel staat: de kop, de pagina van een pdf of de cellen van een spreadsheet. Bij vragen, het werk aan een to-do en een gekoppelde AI met **Berichten** ingeschakeld krijgt hij het deel dat antwoord geeft, niet alleen het begin.

Je vindt ze met Zoeken. Voor het werk aan een to-do worden alleen documenten uit het eigen gebied gebruikt, Werk of Persoonlijk. Een document wordt nooit vanzelf een to-do.

Als een document wordt verwijderd, naar de prullenbak wordt verplaatst, niet meer met je wordt gedeeld of uit je OneDrive wordt verplaatst, verdwijnen de tekst en reacties van je Machine.

Bestanden die anderen met je delen in OneDrive, bestanden in gedeelde drives, gescande pdf's en andere soorten bestanden worden niet bewaard. Je Machine leest ze alleen wanneer een to-do ze nodig heeft.

## Bestanden die anderen met je delen

Microsoft stopt in november 2026 met het weergeven van deze bestanden. Gedeelde bestanden en vermeldingen in bestanden van anderen bereiken je Machine daarna alleen nog via e-mails van Microsoft. Koppel ook [Outlook](microsoft.md) en laat die e-mails aanstaan. Een to-do die uit zo'n e-mail komt, opent de e-mail en de knop ervan opent het bestand. Een gedeeld bestand of vermelding zonder e-mail wordt niet gezien.

## Wat het kan doen

Wanneer een to-do de tekst van een document nodig heeft, leest je Machine dat document alleen terwijl hij aan die to-do werkt. Hij kan Word-, pdf- en tekstbestanden lezen.

Hij zoekt ook naar bestanden van elk type in je eigen OneDrive en geeft je de link. Hij zoekt niet op SharePoint-sites of in bestanden die met je zijn gedeeld. De tekst van een gescande pdf kan hij niet lezen.

Hij kan een antwoord op een reactie opstellen. Word kan reacties niet van buitenaf plaatsen, dus kopieer je het concept naar Word.

Hij accepteert nooit een suggestie, lost nooit een reactie op, deelt nooit een bestand en wijzigt nooit een document zonder je OK.

Wil je hem alleen gebruiken om dingen te doen, schakel dan **Reacties en gedeelde berichten lezen** uit onder **Details**. Hij vindt en leest dan alleen de bestanden die je to-do's nodig hebben en maakt nieuwe bestanden.

## Documenten maken en bewerken

Je Machine kan een nieuw document schrijven of een document wijzigen waar een to-do over gaat:

- Een nieuw document dat hij meteen maakt wanneer een to-do of skill daarom vraagt. Het is privé en staat in je eigen OneDrive of Google Drive. De to-do toont **Open het document**. Het delen ervan of de link versturen wacht op je OK.
- Een wijziging aan een bestaand document bereidt hij alleen voor. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te zien en druk daarna op **Opslaan**. Een wijziging waar je in de chat van de to-do om vraagt, voert hij meteen door.
- Hij schrijft alleen in het document zoals jij het hebt gezien. Als iemand het intussen heeft gewijzigd, wordt er niets geschreven en meldt de to-do dat. Vraag om een nieuw concept.
- In Talk leest hij de hele wijziging hardop voor en wacht hij op een duidelijk ja.
- Als Microsoft of Google weigert een nieuw document te maken, vertelt de to-do waarom en toont hij **Nakijken en maken**, zodat je het opnieuw kunt proberen.

Hij kan tekst vervangen en tekst, alinea's en koppen toevoegen. In Google Docs kan hij ook opmaak toepassen: vet, cursief, onderstrepen, links, koppen, opsommingen en genummerde lijsten, een pagina-einde en ruimte na alinea's. Een nieuw Google-document krijgt die ruimte automatisch. **Wijzigingen nakijken** toont elke wijziging.

Wanneer hij tekst schrijft voor een pagina van iemand anders, zoals een item in diens lijst of artikel, leest hij eerst de bestaande items en neemt hij de koppen, onderdelen, lengte en toon ervan over. Hij kan geen tabellen maken. Afbeeldingen, bijgehouden wijzigingen en velden blijven zoals ze zijn.

Een document van een Werk-to-do komt in het account van dat bedrijf, nooit in een persoonlijk account. Op je eigen computer kan een Google-account dat voor Gmail is gekoppeld met Drive-toegang ook nieuwe Google Docs maken. Als geen account geschikt is, vertelt de to-do wat je voor Werk moet koppelen: Microsoft OneDrive, of Google Docs als je Machine die kan gebruiken.

Als het document niet de laatste stap is, bijvoorbeeld een antwoord met de link ernaar, blijft de to-do open en stelt hij die stap op voor je OK.

Bewerken is beschikbaar zodra je koppelt. Bij een oudere koppeling waarmee alleen lezen mogelijk is, wordt **Bewerken toestaan** getoond in **Koppelingen**. Druk er eenmaal op en accepteer.

## Waar het om vraagt

Microsoft vraagt je één keer om toestemming om je bestanden te lezen en te wijzigen, ook bestanden die met je zijn gedeeld. Elke wijziging wacht nog steeds op je OK bij de bijbehorende to-do. Je toegang tot e-mail en agenda verandert niet.

Als je die toestemming later intrekt, toont Microsoft OneDrive **Wacht op je OK om documenten te lezen** in **Koppelingen**.

## Koppelen

Op een gehoste Machine of op je eigen computer die aan je account is gekoppeld:

- Open **Koppelingen**, daarna **Documenten en bestanden**, en kies **Microsoft OneDrive**.
- Druk op **Inloggen met Microsoft** en geef toestemming om je bestanden te lezen en te bewerken.

Als Microsoft lezen niet toestaat, wordt de koppeling niet toegevoegd. Als je op **Bewerken toestaan** drukt en Microsoft bewerken niet toestaat, meldt hij dat.

## Google Docs

Open op een gehoste Machine **Koppelingen**, daarna **Documenten en bestanden**, en kies **Google Docs**. Google vraagt je toestemming om de documenten aan te zien en te bewerken die je aanwijst, en om nieuwe documenten te maken. Gmail hoeft niet gekoppeld te zijn en je Gmail-toegang verandert niet.

Daarna kan je Machine:

- Een Google-document lezen dat in de berichten van een to-do is gelinkt of in de chat ervan is geplakt, maar alleen terwijl hij aan die to-do werkt.
- Wijzigingen aan dat document voorbereiden. Elke wijziging wacht op je OK, zoals hierboven beschreven.
- Nieuwe privédocumenten maken in je Google Drive.

Als er in het gebied van een to-do meer dan één Google Docs-koppeling is, leest en wijzigt hij een bestand via een koppeling waarmee hij het kan openen en wijzigen.

Hij bewaart de tekst van de documenten die je voor hem hebt geselecteerd en de documenten die hij heeft gemaakt, zoals hierboven beschreven. Hij zoekt niet in de rest van je Drive. Reacties, gedeelde bestanden en suggesties ziet hij alleen bij documenten die hij zelf heeft gemaakt. Voor meer toegang zou hij toegang tot je hele Drive nodig hebben, maar daar vraagt hij niet om.

## Google Sheets en Slides

Als bij Google Docs onder **Koppelingen** **Toegang geven tot Sheets en Slides** staat, druk er dan op en geef toestemming voor beide. Google vraagt je Machine toegang tot je Sheets- en Slides-bestanden te geven. Hij kan ze niet wijzigen.

Daarna leest je Machine ook een Google Sheet- of Slides-bestand dat in de berichten van een to-do is gelinkt of in de chat ervan is geplakt, maar alleen terwijl hij aan die to-do werkt:

- Uit een spreadsheet leest hij eerst het gelinkte tabblad of de gelinkte cellen en daarna de andere tabbladen, tot maximaal 2.000 cellen. Een formule wordt als de bijbehorende waarde weergegeven. Verborgen tabbladen worden alleen gelezen als ernaar wordt gelinkt of om wordt gevraagd.
- Uit presentaties leest hij de tekst en sprekersnotities, in volgorde. Afbeeldingen en grafieken worden niet gelezen.

### Sheets en Slides bewerken

Zodra je Machine ze heeft gelezen, kan hij ook een Sheet- of Slides-bestand wijzigen dat in een to-do is gelinkt of in de chat ervan is geplakt. Dat werkt hetzelfde als bij een document: hij bereidt de wijziging alleen voor, **Wijzigingen nakijken** toont die en er wordt niets geschreven totdat je op **Opslaan** drukt.

Google staat hem alleen toe de bestanden te wijzigen die je voor hem selecteert. De eerste keer toont de to-do **Toegang geven**. Druk erop, kies het bestand in het venster van Google, ga terug en druk op **Opslaan**. Dit moet je één keer per bestand doen.

- In een spreadsheet: nieuwe celwaarden in een tabblad, rijen onder de laatste rij of een nieuw tabblad. Per cel zie je de oude en nieuwe waarde. Waarden worden als tekst ingevoerd. Een formule wordt alleen als formule ingevoerd wanneer de to-do dat aangeeft.
- In presentaties: tekst vervangen op één dia, met de oude en nieuwe tekst, of een nieuwe dia met een titel en tekst.
- Hij schrijft alleen in het bestand zoals jij het hebt gezien. Als iemand intussen die cellen of dia's heeft gewijzigd, wordt er niets geschreven en meldt de to-do dat.

De opmaak, grafieken, afbeeldingen en Excel- of PowerPoint-bestanden blijven zoals ze zijn.

Vraag in de chat naar het tabblad, de cellen of de dia's die je bedoelt als het om een groot bestand gaat. Als een bestand privé is voor iemand anders, is verwijderd of een Excel- of PowerPoint-bestand is, meldt de to-do dat. Een Google Drive-link werkt op dezelfde manier als die naar een Google-document, Sheet of Slides-bestand verwijst.

## Google Docs op je eigen computer

Op je eigen computer kan je Machine een nieuw Google-document maken in een Gmail-account dat daar is ingelogd en al Drive-toegang heeft. Hij leest je andere Google Docs of de reacties daarop niet. Onder **Documenten en bestanden** staat Google Docs voor dat account. Hij kan ook een document wijzigen dat hij daar voor een to-do heeft gemaakt.

Hij leest ook een Google Sheet- of Slides-bestand dat in een to-do is gelinkt of in de chat ervan is geplakt, als die Google-login al toegang heeft tot Drive, Sheets of Slides. Hij vraagt Google nooit om meer toegang en wijzigt die bestanden daar niet. Als Google dit niet toestaat, schakel je de Google Sheets- of Slides-API in binnen het eigen Google-project van die login.

## Mensen en projecten

Bij elk document dat hij bewaart, staat ook waar het thuishoort:

- Op de pagina van de persoon die het document bezit of het als laatste heeft bewerkt, en op de pagina van diens organisatie. Je Machine haalt die namen rechtstreeks uit het bestand, nooit uit de lijst met mensen met wie het is gedeeld.
- Op de pagina van een project als de berichten ervan naar het Google-document linken, of als de titel van het document de projectnaam is. Word-bestanden worden alleen op basis van hun titel aan een project gekoppeld.
- In de voorbereiding van een to-do als die over de betreffende mensen of dat project gaat.

Op de pagina van een record staan ze onder **Documenten**, met de meest recente bewerking bovenaan. Elk document opent in Google Docs of Word.

Een persoonlijk document verschijnt nooit op een Werk-pagina en komt nooit bij een Werk-to-do terecht. Een Werk-document verschijnt nooit op een persoonlijke pagina. Documenten komen niet in de Graph van je team.

## Werk of persoonlijk

De documenten volgen de Werk- of Persoonlijk-aanduiding van hun koppeling, net als e-mail. Werkdocumenten kunnen volgens je [deelregels](sharing-rules.md) in de Graph van je team terechtkomen. Persoonlijke documenten nooit.

## Ontkoppelen

Open **Koppelingen**, daarna Microsoft OneDrive of Google Docs, **Details** en **Ontkoppelen**. Je Machine stopt met lezen. Alles wat hij al heeft opgehaald, blijft bewaard. Op een gehoste Machine opent **Ontkoppelen ↗** je installatiepagina, waar de login staat.
