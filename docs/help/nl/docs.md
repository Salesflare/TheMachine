---
title: Microsoft OneDrive
area: connections
summary: Reacties, vermeldingen en bijgehouden wijzigingen in je Word-bestanden in OneDrive. Nieuwe documenten en wijzigingen wachten op je OK.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, machine/sources/google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 3294287640404a79
---
## Wat het leest

**Microsoft OneDrive** leest je Word-bestanden in OneDrive, op een gehoste Machine en op je eigen computer. Outlook hoeft niet gekoppeld te zijn. Meer over Google Docs lees je hieronder. Het haalt het volgende op:

- Reacties en antwoorden op je Word-bestanden, en reacties waarin iemand je vermeldt.
- Bijgehouden wijzigingen in je Word-bestanden.
- De tekst van de Word-bestanden in je eigen OneDrive, die als kennis wordt bewaard (zie hieronder).

De eerste synchronisatie gaat 7 dagen terug. Elk item verwijst naar de mensen en projecten in je [Graph](graph.md). Een reactie waarvoor je iets moet doen, wordt een to-do.

## Wat het bewaart

Je Machine bewaart de tekst van je documenten, zodat hij weet wat erin staat wanneer hij aan een to-do werkt. Je hoeft niets in te schakelen.

- Uit Microsoft OneDrive: de Word-bestanden, pdf's en tekst-, Markdown- en CSV-bestanden in je eigen OneDrive.
- Uit Google Docs: de documenten die je voor je Machine hebt geselecteerd en de documenten die hij heeft gemaakt. De rest van je Drive kan hij niet zien. Als hij toegang heeft tot je hele Drive, ook je Sheets (het eerste tabblad) en Slides.

De documenten blijven actueel: een wijziging wordt opgehaald zodra een document ongeveer 15 minuten ongewijzigd is gebleven. Oudere documenten worden na de eerste synchronisatie ook opgehaald, steeds een paar tegelijk.

Lange documenten worden volledig bewaard, in delen. Je Machine weet waar elk deel staat: bij welke kop, op welke pagina van een pdf of in welke cellen van een sheet. Bij een vraag, tijdens het werk aan een to-do en voor een gekoppelde AI waarvoor **Berichten** is ingeschakeld, haalt hij het deel op dat antwoord geeft, niet alleen het begin.

Je vindt ze met Zoeken. Bij het werk aan een to-do worden alleen documenten uit het eigen gebied gebruikt: Werk of Persoonlijk. Een document wordt nooit vanzelf een to-do.

Als een document wordt verwijderd, naar de prullenbak wordt verplaatst, niet meer met je wordt gedeeld of uit je OneDrive wordt verplaatst, verdwijnen de tekst en reacties van je Machine. Een mislukte controle van je Google-login verwijdert een opgeslagen kopie niet.

Bestanden die anderen met je delen in OneDrive, bestanden op gedeelde schijven, gescande pdf's en andere soorten bestanden worden niet bewaard. Je Machine leest ze alleen als een to-do ze nodig heeft.

## Bestanden die anderen met je delen

Microsoft stopt in november 2026 met het tonen van deze bestanden. Gedeelde bestanden en vermeldingen in bestanden van anderen komen daarna alleen bij je Machine aan via e-mails van Microsoft zelf. Koppel ook [Outlook](microsoft.md) en laat die e-mails staan. Een to-do op basis van zo'n e-mail opent de e-mail en de knop daarin opent het bestand. Een gedeeld bestand of een vermelding zonder e-mail wordt niet gezien.

## Wat het kan doen

Als een to-do de tekst van een document nodig heeft, leest je Machine dat document, alleen zolang hij aan die to-do werkt. Hij kan Word-, pdf- en tekstbestanden lezen.

Hij zoekt ook naar bestanden van elk type in je eigen OneDrive en geeft je de link. Hij zoekt niet op SharePoint-sites of in bestanden die met je worden gedeeld. De tekst van een gescande pdf kan hij niet lezen.

Hij kan een antwoord op een reactie opstellen. Word biedt geen mogelijkheid om van buitenaf antwoorden te plaatsen, dus kopieer je het concept naar Word.

Hij accepteert nooit een suggestie, lost nooit een reactie op, deelt nooit een bestand en wijzigt nooit een document zonder je OK.

Wil je dit alleen gebruiken om dingen uit te voeren? Schakel dan **Reacties en gedeelde berichten lezen** uit onder **Details**. Je Machine zoekt en leest dan alleen de bestanden die je to-do's nodig hebben en maakt nieuwe bestanden.

## Documenten maken en bewerken

Je Machine kan een nieuw document schrijven of een document wijzigen waar een to-do over gaat:

- Een nieuw document maakt hij meteen als de to-do of een skill daarom vraagt. Het is privé en staat in je eigen OneDrive of Google Drive. Bij de to-do staat **Open het document**. Het document delen of de link versturen wacht op je OK.
- Een wijziging aan een bestaand document bereidt hij alleen voor. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te zien, en druk daarna op **Opslaan**. Een wijziging waar je in de chat van de to-do om vraagt, voert hij meteen uit.
- Hij schrijft alleen in het document zoals jij het hebt gezien. Als iemand het intussen heeft gewijzigd, wordt er niets geschreven en meldt de to-do dat. Vraag om een nieuw concept.
- In Talk leest hij de volledige wijziging hardop voor en wacht hij op een duidelijk ja.
- Als Microsoft of Google weigert een nieuw document te maken, legt de to-do uit waarom en toont hij **Nakijken en maken**, zodat je het opnieuw kunt proberen.

Hij kan tekst vervangen en tekst, alinea's en koppen toevoegen. In Google Docs kan hij ook tekst opmaken: vet, cursief, onderstrepen, links, koppen, opsommingen en genummerde lijsten, een pagina-einde en ruimte na alinea's. In een nieuw Google-document wordt die ruimte automatisch toegevoegd. **Wijzigingen nakijken** toont elke wijziging.

Als hij tekst schrijft voor de pagina van iemand anders, bijvoorbeeld een item in diens lijst of artikel, leest hij eerst de bestaande items en neemt hij de koppen, onderdelen, lengte en toon daarvan over. Hij kan geen tabellen maken. Afbeeldingen, bijgehouden wijzigingen en velden blijven zoals ze zijn.

Een document voor een Werk-to-do komt in het account van dat bedrijf, nooit in een persoonlijk account. Op je eigen computer kan een Google-account dat voor Gmail is gekoppeld en toegang tot Drive heeft, ook nieuwe Google-documenten ontvangen. Als geen account geschikt is, vertelt de to-do wat je voor Werk moet koppelen: Microsoft OneDrive of Google Docs, als je Machine dat kan gebruiken.

Als het document niet de laatste stap is, bijvoorbeeld omdat je nog een antwoord met de link moet versturen, blijft de to-do open en stelt hij die stap op voor je OK.

Bewerken is inbegrepen wanneer je de koppeling maakt. Bij een oudere koppeling die alleen leesrechten heeft, staat **Bewerken toestaan** onder **Koppelingen**. Druk er eenmaal op en geef toestemming.

## Waar het om vraagt

Microsoft vraagt je één keer toestemming om je bestanden te lezen en te wijzigen, ook bestanden die met je worden gedeeld. Elke wijziging wacht nog steeds op je OK bij de bijbehorende to-do. Je toegang tot e-mail en agenda verandert niet.

Als je die toestemming later intrekt, toont Microsoft OneDrive **Wacht op je OK om documenten te lezen** onder **Koppelingen**.

## Koppelen

Op een gehoste Machine of op je eigen computer die aan je account is gekoppeld:

- Open **Koppelingen**, daarna **Documenten en bestanden**, en kies **Microsoft OneDrive**.
- Druk op **Inloggen met Microsoft** en geef toestemming om je bestanden te lezen en te bewerken.

Als Microsoft geen toestemming geeft om bestanden te lezen, wordt de koppeling niet toegevoegd. Als je op **Bewerken toestaan** drukt en Microsoft geen toestemming geeft om bestanden te bewerken, meldt Microsoft dat.

## Google Docs

Op een gehoste Machine open je **Koppelingen**, daarna **Documenten en bestanden**, en kies je **Google Docs**. Google vraagt toestemming om de documenten te bekijken en te bewerken die je aanwijst, en om nieuwe documenten te maken. Gmail hoeft niet gekoppeld te zijn en je Gmail-toegang verandert niet.

Daarna doet je Machine het volgende:

- Hij leest een Google-document waarnaar in berichten van een to-do wordt gelinkt of dat in de chat van de to-do is geplakt, alleen zolang hij aan die to-do werkt.
- Hij bereidt wijzigingen aan dat document voor. Elke wijziging wacht op je OK, zoals hierboven beschreven.
- Hij maakt nieuwe privédocumenten in je Google Drive.

Als er in het gebied van een to-do meer dan één Google Docs-koppeling is, leest en wijzigt je Machine een bestand via een koppeling waarmee hij het kan openen en mogelijk wijzigen.

Hij bewaart de tekst van de documenten die je voor hem hebt geselecteerd en de documenten die hij heeft gemaakt, zoals hierboven beschreven. De rest van je Drive doorzoekt hij niet. Reacties, gedeelde bestanden en suggesties ziet hij alleen bij documenten die hij zelf heeft gemaakt. Daarvoor zou hij toegang tot je hele Drive nodig hebben, maar die vraagt hij niet.

## Google Sheets en Slides

Als bij Google Docs onder **Koppelingen** **Toegang geven tot Sheets en Slides** staat, druk je erop en geef je voor beide toestemming. Google vraagt toestemming om je Machine toegang te geven tot je Sheets- en Slides-bestanden. Hij kan ze niet wijzigen.

Daarna leest je Machine ook een Google Sheet- of Slides-bestand waarnaar in berichten van een to-do wordt gelinkt of dat in de chat van de to-do is geplakt, alleen zolang hij aan die to-do werkt:

- In een sheet leest hij eerst het gekoppelde tabblad of de gekoppelde cellen en daarna de andere tabbladen, tot 2.000 cellen. Een formule wordt als de waarde ervan weergegeven. Verborgen tabbladen worden alleen gelezen als ernaar wordt gelinkt of om wordt gevraagd.
- In Slides leest hij de tekst en sprekersnotities, in volgorde. Afbeeldingen en grafieken worden niet gelezen.

### Sheets en Slides bewerken

Zodra je Machine ze kan lezen, kan hij ook een Sheet- of Slides-bestand wijzigen waarnaar in een to-do wordt gelinkt of dat in de chat ervan is geplakt. Dat werkt net als bij een document: hij bereidt de wijziging alleen voor, **Wijzigingen nakijken** toont de wijziging en er wordt niets opgeslagen voordat je op **Opslaan** drukt.

Google laat hem alleen de bestanden wijzigen die je voor hem selecteert. De eerste keer toont de to-do **Toegang geven**. Druk erop, kies het bestand in het Google-venster, ga daarna terug en druk op **Opslaan**. Dit hoef je maar één keer per bestand te doen.

- In een sheet: nieuwe celwaarden in een tabblad, rijen onder de laatste rij of een nieuw tabblad. Per cel zie je de oude en nieuwe waarde. Waarden worden als tekst ingevoerd. Een formule wordt alleen als formule ingevoerd als dat in de to-do staat.
- In Slides: tekst op één slide vervangen, met de oude en nieuwe tekst, of een nieuwe slide met een titel en tekst.
- Hij schrijft alleen in het bestand zoals jij het hebt gezien. Als iemand intussen die cellen of slides heeft gewijzigd, wordt er niets opgeslagen en meldt de to-do dat.

Opmaak, grafieken, afbeeldingen en Excel- of PowerPoint-bestanden blijven zoals ze zijn.

Vraag in de chat naar het tabblad, de cellen of de slides die je bedoelt als het om een groot bestand gaat. Als een bestand privé is voor iemand anders, is verwijderd of een Excel- of PowerPoint-bestand is, meldt de to-do dat. Een Google Drive-link werkt hetzelfde als die naar een Google-document, Sheet of Slides-bestand verwijst.

## Google Docs op je eigen computer

Op je eigen computer kan je Machine een nieuw Google-document maken in een Gmail-account dat daar is ingelogd en al toegang tot Drive heeft. Hij leest je andere Google-documenten en de reacties daarop niet. Onder **Documenten en bestanden** staat Google Docs bij dat account. Hij kan ook een document wijzigen dat hij daar voor een to-do heeft gemaakt.

Hij leest ook een Google Sheet- of Slides-bestand waarnaar in een to-do wordt gelinkt of dat in de chat ervan is geplakt, als die Google-login al toegang heeft tot Drive, Sheets of Slides. Hij vraagt Google nooit om meer toegang en wijzigt die bestanden daar niet. Als Google geen toegang geeft, schakel je de Google Sheets- of Slides-API in binnen het eigen Google-project van die login.

## Mensen en projecten

Bij elk document dat hij bewaart, zie je ook waar het thuishoort:

- Op de pagina van de persoon die het document bezit of het als laatste heeft bewerkt, en op de pagina van diens organisatie. Je Machine haalt die namen uit het bestand zelf, nooit uit de lijst met mensen met wie het is gedeeld.
- Op de pagina van een project als de berichten ervan naar het Google-document linken of als de titel van het document de projectnaam is. Word-bestanden worden alleen op basis van hun titel aan een project gekoppeld.
- Bij de voorbereiding van een to-do als die over die mensen of dat project gaat.

Op de pagina van een record staan de documenten onder **Documenten**, met de meest recente bewerking bovenaan. Elk document opent in Google Docs of Word.

Een Persoonlijk document staat nooit op een Werk-pagina en komt nooit bij een Werk-to-do terecht. Een Werk-document staat nooit op een Persoonlijke pagina. Documenten komen niet in de Graph van je team.

## Werk of persoonlijk

De documenten volgen het label Werk of Persoonlijk van hun koppeling, net als e-mail. Werkdocumenten kunnen volgens je [deelregels](sharing-rules.md) in de Graph van je team terechtkomen. Persoonlijke documenten komen daar nooit in.

## Koppeling verwijderen

Open **Koppelingen**, kies Microsoft OneDrive of Google Docs, open **Details** en kies **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft bewaard. Op een gehoste Machine opent **Ontkoppelen ↗** je installatiepagina, waar de login staat.
