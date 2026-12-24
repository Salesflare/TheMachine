---
title: Microsoft OneDrive
area: connections
summary: Reacties, vermeldingen en bijgehouden wijzigingen in je Word-bestanden in OneDrive. Nieuwe documenten en wijzigingen wachten op je OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 77eac7638ae7410b
---
## Wat er wordt gelezen

**Microsoft OneDrive** leest je Word-bestanden in OneDrive, op een gehoste Machine en op je eigen computer. Outlook hoeft niet gekoppeld te zijn. Google Docs komt hieronder aan bod. Het haalt het volgende op:

- Reacties en antwoorden op je Word-bestanden, en reacties waarin iemand je vermeldt.
- Bijgehouden wijzigingen in je Word-bestanden.
- De tekst van de Word-bestanden in je eigen OneDrive, die als kennis wordt bewaard (zie hieronder).

De eerste synchronisatie gaat 7 dagen terug. Elk item is gekoppeld aan de mensen en projecten in je [Graph](graph.md). Een reactie waarvoor jij iets moet doen, wordt een to-do.

## Wat er wordt bewaard

Je Machine bewaart de tekst van je documenten, zodat hij weet wat erin staat wanneer hij aan een to-do werkt. Je hoeft niets in te schakelen.

- Uit Microsoft OneDrive: de Word-bestanden, pdf's en tekst-, Markdown- en CSV-bestanden in je eigen OneDrive.
- Uit Google Docs: de documenten die je voor je Machine hebt geselecteerd en de documenten die hij heeft gemaakt. De rest van je Drive kan hij niet zien. Als hij toegang heeft tot je hele Drive, ziet hij ook je Sheets (het eerste tabblad) en Slides.

De documenten blijven actueel: een wijziging wordt opgehaald zodra het document ongeveer 15 minuten niet is bewerkt. Oudere documenten worden na de eerste synchronisatie ook opgehaald, een paar tegelijk.

Lange documenten worden volledig bewaard, in delen. Je Machine weet waar elk deel staat: bij welke kop, op welke pagina van een pdf of in welke cellen van een spreadsheet. Bij een vraag, het werk aan een to-do en een gekoppelde AI met **Berichten** ingeschakeld krijgt hij het relevante deel, niet alleen het begin.

Je vindt de documenten via Zoeken. Bij het werk aan een to-do worden alleen documenten uit hetzelfde gebied gebruikt, Werk of Persoonlijk. Een document wordt nooit vanzelf een to-do.

Als een document wordt verwijderd, naar de prullenbak wordt verplaatst, niet meer met je wordt gedeeld of uit je OneDrive wordt verplaatst, verdwijnen de tekst en reacties ervan van je Machine. Als een Google-inlogcontrole mislukt, wordt een bewaarde kopie niet verwijderd.

Bestanden die anderen met je delen in OneDrive, bestanden in gedeelde stations, gescande pdf's en andere soorten bestanden worden niet bewaard. Je Machine leest ze alleen als een to-do ze nodig heeft.

## Bestanden die anderen met je delen

Microsoft stopt in november 2026 met het weergeven van deze bestanden. Gedeelde bestanden en vermeldingen in bestanden van anderen komen daarna alleen nog als e-mails van Microsoft bij je Machine terecht. Koppel ook [Outlook](microsoft.md) en laat die e-mails staan. Een to-do die uit zo'n e-mail voortkomt, opent de e-mail. De knop daarin opent het bestand. Een gedeeld bestand of een vermelding zonder e-mail wordt niet gezien.

## Wat ermee kan

Wanneer een to-do de tekst van een document nodig heeft, leest je Machine dat document, alleen terwijl hij aan die to-do werkt. Hij kan Word-, pdf- en tekstbestanden lezen.

Hij zoekt ook naar allerlei soorten bestanden in je eigen OneDrive en geeft je de link. Hij zoekt niet in SharePoint-sites of in bestanden die met je zijn gedeeld. De tekst in een gescande pdf kan hij niet lezen.

Hij kan een conceptantwoord op een reactie schrijven. Word kan geen antwoorden van buitenaf plaatsen, dus kopieer je het concept naar Word.

Hij accepteert nooit een suggestie, lost nooit een reactie op, deelt nooit een bestand en wijzigt nooit een document zonder jouw OK.

Wil je hem alleen gebruiken om dingen te doen, schakel dan **Reacties en gedeelde berichten lezen** uit onder **Details**. Hij zoekt en leest dan alleen bestanden die nodig zijn voor je to-do's, en maakt nieuwe bestanden.

## Documenten maken en bewerken

Je Machine kan een nieuw document schrijven of een document wijzigen waar een to-do over gaat:

- Een nieuw document dat hij meteen maakt wanneer een to-do of skill daarom vraagt. Het is privé en staat in je eigen OneDrive of Google Drive. Bij de to-do staat **Open het document**. Het document delen of de link versturen wacht op je OK.
- Een wijziging aan een bestaand document wordt alleen voorbereid. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te zien en druk daarna op **Opslaan**. Een wijziging waar je in de chat van de to-do om vraagt, voert hij meteen uit.
- Hij schrijft alleen in het document zoals jij het hebt bekeken. Als iemand het ondertussen heeft gewijzigd, wordt er niets geschreven en laat de to-do dat weten. Vraag om een nieuw concept.
- In Talk leest hij de volledige wijziging hardop voor en wacht hij op een duidelijk ja.
- Als Microsoft of Google weigert een nieuw document te maken, vertelt de to-do waarom en verschijnt **Nakijken en maken** om het opnieuw te proberen.

Hij kan tekst vervangen en tekst, alinea's en koppen toevoegen. In Google Docs kan hij ook de opmaak aanpassen: vet, cursief, onderstrepen, links, koppen, lijsten met opsommingstekens en genummerde lijsten, een pagina-einde en ruimte na alinea's. Bij een nieuw Google-document wordt die ruimte automatisch toegevoegd. **Wijzigingen nakijken** toont elke wijziging.

Als hij tekst schrijft voor de pagina van iemand anders, zoals een item in diens lijst of een artikel, leest hij eerst de bestaande items en neemt hij de koppen, onderdelen, lengte en toon over. Tabellen maken kan hij niet. Afbeeldingen, bijgehouden wijzigingen en velden blijven ongewijzigd.

Het document van een Werk-to-do komt in het account van dat bedrijf terecht, nooit in een persoonlijk account. Op je eigen computer kan een Google-account dat voor Gmail is gekoppeld en toegang heeft tot Drive ook nieuwe Google Docs maken. Als geen account geschikt is, vertelt de to-do wat je voor Werk moet koppelen: Microsoft OneDrive of Google Docs, als je Machine dat kan gebruiken.

Als het document niet de laatste stap is, bijvoorbeeld bij een antwoord met de link ernaar, blijft de to-do open en maakt hij een concept van die stap dat op je OK wacht.

Bewerken is beschikbaar zodra je de koppeling maakt. Bij een oudere koppeling waarmee alleen lezen mogelijk is, staat **Bewerken toestaan** onder **Koppelingen**. Druk er één keer op en accepteer.

## Waar het om vraagt

Microsoft vraagt één keer om je OK om je bestanden te lezen en te wijzigen, ook bestanden die met je zijn gedeeld. Elke wijziging wacht nog steeds op je OK bij de bijbehorende to-do. Je toegang tot e-mail en agenda verandert niet.

Als je die toestemming later intrekt, staat bij Microsoft OneDrive onder **Koppelingen**: **Wacht op je OK om documenten te lezen**.

## Koppelen

Op een gehoste Machine of op je eigen computer die aan je account is gekoppeld:

- Open **Koppelingen**, daarna **Documenten en bestanden**, en kies **Microsoft OneDrive**.
- Druk op **Inloggen met Microsoft** en geef toestemming om je bestanden te lezen en te bewerken.

Als Microsoft lezen niet toestaat, wordt de koppeling niet toegevoegd. Als je op **Bewerken toestaan** drukt en Microsoft bewerken niet toestaat, laat Microsoft dat weten.

## Google Docs

Open op een gehoste Machine **Koppelingen**, daarna **Documenten en bestanden**, en kies **Google Docs**. Google vraagt je om toegang te geven tot de documenten die je aanwijst, zodat ze kunnen worden bekeken en bewerkt, en om nieuwe documenten te maken. Gmail hoeft niet gekoppeld te zijn en je Gmail-toegang verandert niet.

Daarna kan je Machine:

- Een Google-document lezen dat is gekoppeld in de berichten van een to-do of in de chat ervan is geplakt, alleen terwijl hij aan die to-do werkt.
- Wijzigingen aan dat document voorbereiden. Elke wijziging wacht op je OK, zoals hierboven beschreven.
- Nieuwe privédocumenten maken in je Google Drive.

Als er in het gebied van een to-do meerdere Google Docs-koppelingen zijn, leest en wijzigt hij een bestand via een koppeling waarmee hij het kan openen en wijzigen.

Hij bewaart de tekst van de documenten die je voor hem hebt geselecteerd en de documenten die hij heeft gemaakt, zoals hierboven beschreven. De rest van je Drive doorzoekt hij niet. Reacties, gedeelde bestanden en suggesties ziet hij alleen bij documenten die hij zelf heeft gemaakt. Daarvoor zou hij toegang tot je hele Drive nodig hebben, maar daar vraagt hij niet om.

## Google Sheets en Slides

Als bij Google Docs onder **Koppelingen** **Toegang geven tot Sheets en Slides** staat, druk je erop en geef je toegang tot beide. Google vraagt om je Machine toegang te geven tot je Sheets- en Slides-bestanden. Hij kan die niet wijzigen.

Daarna leest je Machine ook een Google Sheet- of Slides-bestand dat is gekoppeld in de berichten van een to-do of in de chat ervan is geplakt, alleen terwijl hij aan die to-do werkt:

- Uit een Sheet leest hij eerst het gekoppelde tabblad of de gekoppelde cellen en daarna de andere tabbladen, tot maximaal 2.000 cellen. Een formule wordt weergegeven als de bijbehorende waarde. Verborgen tabbladen worden alleen gelezen als ernaar wordt verwezen of om wordt gevraagd.
- Uit Slides leest hij de tekst en sprekersnotities, op volgorde. Afbeeldingen en grafieken worden niet gelezen.

### Sheets en Slides bewerken

Zodra je Machine ze kan lezen, kan hij ook een Sheet- of Slides-bestand wijzigen dat is gekoppeld aan een to-do of in de chat ervan is geplakt. Dat werkt hetzelfde als bij een document: hij bereidt de wijziging alleen voor, **Wijzigingen nakijken** toont de wijziging en er wordt niets opgeslagen totdat je op **Opslaan** drukt.

Google staat hem alleen toe de bestanden te wijzigen die je voor hem selecteert. De eerste keer staat bij de to-do **Toegang geven**. Druk erop, selecteer het bestand in het Google-venster, ga terug en druk op **Opslaan**. Dit moet je één keer per bestand doen.

- In een Sheet: nieuwe celwaarden in een tabblad, rijen onder de laatste rij of een nieuw tabblad. Voor elke cel zie je de oude en nieuwe waarde. Waarden worden als tekst ingevoerd. Een formule wordt alleen als formule ingevoerd als de to-do daarom vraagt.
- In Slides: tekst op één dia vervangen, met de oude en nieuwe tekst, of een nieuwe dia met een titel en tekst.
- Hij schrijft alleen in het bestand zoals jij het hebt bekeken. Als iemand de cellen of dia's ondertussen heeft gewijzigd, wordt er niets geschreven en laat de to-do dat weten.

De opmaak, grafieken en afbeeldingen blijven ongewijzigd. Excel- en PowerPoint-bestanden blijven ook ongewijzigd.

Vraag in de chat naar het tabblad, de cellen of de dia's die je bedoelt als het om een groot bestand gaat. Als een bestand privé is van iemand anders, is verwijderd of een Excel- of PowerPoint-bestand is, laat de to-do dat weten. Een Google Drive-link werkt hetzelfde als het om een Google Docs-, Sheets- of Slides-bestand gaat.

## Google Docs op je eigen computer

Op je eigen computer kan je Machine een nieuw Google-document maken in een Gmail-account dat daar is ingelogd en al toegang heeft tot Drive. Hij leest je andere Google Docs of de reacties daarop niet. Onder **Documenten en bestanden** staat het als Google Docs bij dat account. Hij kan ook een document wijzigen dat hij daar voor een to-do heeft gemaakt.

Hij leest ook een Google Sheet- of Slides-bestand dat aan een to-do is gekoppeld of in de chat ervan is geplakt, als die Google-inlogsessie al toegang heeft tot Drive, Sheets of Slides. Hij vraagt Google nooit om meer toegang en wijzigt die bestanden daar niet. Als Google geen toegang geeft, schakel je de Google Sheets- of Slides-API in bij het eigen Google-project van die inlogsessie.

## Mensen en projecten

Bij elk document dat hij bewaart, staat ook waar het bij hoort:

- Op de pagina van de persoon die het document bezit of het laatst heeft bewerkt, en op de pagina van diens organisatie. Je Machine haalt die namen uit het bestand zelf, nooit uit de lijst met mensen met wie het is gedeeld.
- Op de pagina van een project als de berichten van dat project naar het Google-document linken of als de titel van het document de naam van het project is. Word-bestanden worden alleen op basis van hun titel aan een project gekoppeld.
- In de voorbereiding van een to-do als die to-do over die mensen of dat project gaat.

Op de pagina van een item staan de documenten onder **Documenten**, met de nieuwste bewerking bovenaan. Elk document wordt geopend in Google Docs of Word.

Een Persoonlijk document verschijnt nooit op een Werk-pagina en komt nooit bij een Werk-to-do terecht. Een Werk-document verschijnt nooit op een Persoonlijke pagina. Documenten komen niet in de Graph van je team terecht.

## Werk of persoonlijk

De documenten volgen het label Werk of Persoonlijk van de koppeling, net als e-mail. Werk-documenten kunnen volgens je [deelregels](sharing-rules.md) in de Graph van je team terechtkomen. Persoonlijke documenten komen daar nooit in.

## Verwijderen

Open **Koppelingen**, daarna Microsoft OneDrive of Google Docs, **Details** en **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft bewaard. Op een gehoste Machine opent **Ontkoppelen ↗** je installatiepagina, waar de inlogsessie staat.
