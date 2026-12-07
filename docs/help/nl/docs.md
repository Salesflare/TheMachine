---
title: Microsoft OneDrive
area: connections
summary: Reacties, vermeldingen en bijgehouden wijzigingen in je Word-bestanden in OneDrive. Nieuwe documenten en wijzigingen wachten op je OK.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: cf10ef848664125c
---
## Wat er wordt gelezen

**Microsoft OneDrive** leest je Word-bestanden in OneDrive, op een gehoste Machine en op je eigen computer. Outlook hoeft niet gekoppeld te zijn. Zie hieronder voor Google Docs. Het haalt het volgende op:

- Reacties en antwoorden op je Word-bestanden, en reacties waarin iemand je vermeldt.
- Bijgehouden wijzigingen in je Word-bestanden.

De eerste synchronisatie gaat 7 dagen terug. Elk item verwijst naar de mensen en projecten in je [Graph](graph.md). Een reactie waarvoor je iets moet doen, wordt een to-do.

## Bestanden die anderen met je delen

Microsoft stopt in november 2026 met het tonen van deze bestanden in de lijst. Gedeelde bestanden en vermeldingen in bestanden van anderen komen dan alleen via e-mails van Microsoft bij je Machine terecht. Koppel ook [Outlook](microsoft.md) en laat die e-mails staan. Een to-do die daaruit voortkomt, opent de e-mail en de knop ervan opent het bestand. Een gedeeld bestand of vermelding zonder e-mail wordt niet gezien.

## Wat ermee kan

Wanneer een to-do de tekst van een document nodig heeft, leest je Machine dat document alleen terwijl hij aan die to-do werkt. Hij kan Word-, PDF- en tekstbestanden lezen.

Hij zoekt ook naar bestanden van alle soorten in je eigen OneDrive en geeft je de link. Hij doorzoekt geen SharePoint-sites of bestanden die met je zijn gedeeld. Hij kan de tekst in een gescande PDF niet lezen.

Hij kan een antwoord op een reactie opstellen. Word kan geen antwoorden van buitenaf plaatsen, dus kopieer je het concept naar Word.

Hij accepteert nooit een suggestie, lost nooit een reactie op, deelt nooit een bestand en wijzigt nooit een document zonder je OK.

Wil je dit alleen gebruiken om dingen uit te voeren, schakel dan **Reacties en gedeelde berichten lezen** uit onder **Details**. Je Machine vindt en leest dan alleen de bestanden die nodig zijn voor je to-do's en maakt nieuwe bestanden.

## Documenten maken en bewerken

Je Machine kan een nieuw document schrijven of een document wijzigen waar een to-do over gaat:

- Een nieuw document maakt hij meteen wanneer de to-do of een skill daarom vraagt. Het is privé en staat in je eigen OneDrive of Google Drive. De to-do toont **Open het document**. Delen of de link versturen wacht op je OK.
- Een wijziging in een bestaand document bereidt hij alleen voor. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te bekijken en druk daarna op **Opslaan**. Een wijziging waar je in de chat van de to-do om vraagt, voert hij meteen uit.
- Hij schrijft alleen in het document zoals jij het zag. Als iemand het intussen heeft gewijzigd, wordt er niets opgeslagen en meldt de to-do dat. Vraag om een nieuw concept.
- In Talk leest hij de hele wijziging hardop voor en wacht hij op een duidelijk ja.
- Als Microsoft of Google het maken van een document weigert, legt de to-do uit waarom en toont hij **Nakijken en maken** om het opnieuw te proberen.

Hij kan tekst vervangen en tekst, alinea's en koppen toevoegen. In Google Docs kan hij ook opmaak toepassen: vet, cursief, onderstrepen, links, koppen, lijsten met opsommingstekens en genummerde lijsten, een pagina-einde en ruimte na alinea's. Een nieuw Google-document krijgt die ruimte automatisch. **Wijzigingen nakijken** toont elke wijziging.

Wanneer hij tekst schrijft voor de pagina van iemand anders, zoals een item in diens lijst of artikel, leest hij eerst de bestaande items en volgt hij de koppen, onderdelen, lengte en toon daarvan. Hij kan geen tabellen maken. Afbeeldingen, bijgehouden wijzigingen en velden blijven zoals ze zijn.

Het document van een Werk-to-do komt in het account van dat bedrijf terecht, nooit in een persoonlijk account. Op je eigen computer kan een Google-account dat voor Gmail is gekoppeld en Drive-toegang heeft ook nieuwe Google-documenten maken. Als er geen geschikt account is, vertelt de to-do wat je voor Werk moet koppelen: Microsoft OneDrive of Google Docs, als je Machine dat kan gebruiken.

Als het document niet de laatste stap is, bijvoorbeeld omdat er een antwoord met de link bij hoort, blijft de to-do open en stelt hij die stap op voor je OK.

Bewerken is beschikbaar zodra je koppelt. Bij een oudere koppeling die alleen kan lezen, staat **Bewerken toestaan** in **Koppelingen**. Druk erop en accepteer.

## Waar het om vraagt

Microsoft vraagt één keer je OK om je bestanden te lezen en te wijzigen, ook bestanden die met je zijn gedeeld. Elke wijziging wacht nog steeds op je OK bij de bijbehorende to-do. Je toegang tot e-mail en agenda verandert niet.

Als je die OK later intrekt, toont Microsoft OneDrive **Wacht op je OK om documenten te lezen** in **Koppelingen**.

## Koppelen

Op een gehoste Machine of op je eigen computer die aan je account is gekoppeld:

- Open **Koppelingen**, daarna **Documenten en bestanden**, en kies **Microsoft OneDrive**.
- Druk op **Inloggen met Microsoft** en geef toestemming om je bestanden te lezen en te bewerken.

Als Microsoft lezen niet toestaat, wordt de koppeling niet toegevoegd. Als je op **Bewerken toestaan** drukt en Microsoft bewerken niet toestaat, meldt hij dat.

## Google Docs

Open op een gehoste Machine **Koppelingen**, daarna **Documenten en bestanden**, en kies **Google Docs**. Google vraagt toestemming om de documenten aan te kijken die je opgeeft, ze te bewerken en nieuwe documenten te maken. Gmail hoeft niet gekoppeld te zijn en je Gmail-toegang verandert niet.

Je Machine doet daarna het volgende:

- Hij leest een Google-document waarnaar wordt verwezen in berichten van een to-do of dat in de chat ervan is geplakt, alleen terwijl hij aan die to-do werkt.
- Hij bereidt wijzigingen in dat document voor. Elke wijziging wacht op je OK, zoals hierboven beschreven.
- Hij maakt nieuwe privédocumenten in je Google Drive.

Als er in een gebied van een to-do meerdere Google Docs-koppelingen zijn, leest en wijzigt hij een bestand via een koppeling waarmee hij het kan openen en wijzigen.

Hij doorzoekt je Drive niet. Hij ziet reacties, gedeelde bestanden en suggesties alleen in documenten die hij zelf heeft gemaakt. Daarvoor zou hij toegang tot je hele Drive nodig hebben, en daar vraagt hij niet om.

## Google Sheets en Slides

Als Google Docs onder **Koppelingen** de optie **Toegang geven tot Sheets en Slides** toont, druk erop en geef voor beide toestemming. Google vraagt toestemming om je Machine je Sheets- en Slides-bestanden te laten bekijken. Hij kan ze niet wijzigen.

Je Machine leest dan ook een Google Sheet- of Slides-bestand waarnaar wordt verwezen in berichten van een to-do of dat in de chat ervan is geplakt, alleen terwijl hij aan die to-do werkt:

- Uit een sheet leest hij eerst het gekoppelde tabblad of de gekoppelde cellen, daarna de andere tabbladen, tot maximaal 2.000 cellen. Een formule wordt als waarde weergegeven. Verborgen tabbladen leest hij alleen als ernaar wordt verwezen of erom wordt gevraagd.
- Uit slides leest hij de tekst en de sprekersnotities, in volgorde. Afbeeldingen en grafieken worden niet gelezen.

### Sheets en Slides bewerken

Als je Machine ze eenmaal kan lezen, kan hij ook een Sheet- of Slides-bestand wijzigen waarnaar wordt verwezen in een to-do of dat in de chat ervan is geplakt. Dat werkt net als bij een document: hij bereidt de wijziging alleen voor, **Wijzigingen nakijken** toont die en er wordt niets opgeslagen voordat je op **Opslaan** drukt.

Google laat hem alleen de bestanden wijzigen die je daarvoor selecteert. De eerste keer toont de to-do **Toegang geven**. Druk erop, selecteer het bestand in het Google-venster, ga terug en druk op **Opslaan**. Dit moet je voor elk bestand één keer doen.

- In een sheet: nieuwe waarden voor cellen op een tabblad, rijen onder de laatste rij of een nieuw tabblad. Elke cel toont de oude en nieuwe waarde. Waarden worden als tekst ingevoerd. Een formule wordt alleen als formule ingevoerd als de to-do dat vraagt.
- In slides: tekst op één slide vervangen, met de oude en nieuwe tekst, of een nieuwe slide met een titel en tekst.
- Hij schrijft alleen in het bestand zoals jij het zag. Als iemand intussen die cellen of slides heeft gewijzigd, wordt er niets opgeslagen en meldt de to-do dat.

De opmaak, grafieken, afbeeldingen en Excel- of PowerPoint-bestanden blijven zoals ze zijn.

Vraag in de chat bij grote bestanden om het specifieke tabblad, de cellen of de slides. Als een bestand privé is voor iemand anders, is verwijderd of een Excel- of PowerPoint-bestand is, meldt de to-do dat. Een Google Drive-link werkt op dezelfde manier als die naar een Google Docs-, Sheets- of Slides-bestand verwijst.

## Google Docs op je eigen computer

Op je eigen computer kan je Machine een nieuw Google-document maken in een Gmail-account dat daar is ingelogd en al Drive-toegang heeft. Hij leest je andere Google-documenten of de reacties daarop niet. **Documenten en bestanden** toont dit als Google Docs bij dat account. Hij kan ook een document wijzigen dat hij daar voor een to-do heeft gemaakt.

Hij leest ook een Google Sheet- of Slides-bestand waarnaar wordt verwezen in een to-do of dat in de chat ervan is geplakt, als dat Google-account al toegang heeft tot Drive, Sheets of Slides. Hij vraagt Google nooit om meer toegang en wijzigt die bestanden daar niet. Als Google weigert, schakel je de Google Sheets- of Slides-API in het eigen Google-project van dat account in.

## Werk of persoonlijk

Hij volgt het label Werk of Persoonlijk van de koppeling, net als bij e-mail. Werkdocumenten kunnen terechtkomen in de Graph van je team, volgens je [deelregels](sharing-rules.md). Persoonlijke documenten komen daar nooit terecht.

## Ontkoppelen

Open **Koppelingen**, daarna Microsoft OneDrive of Google Docs, **Details** en **Ontkoppelen**. Hij stopt met lezen. Wat hij al heeft opgehaald, blijft staan. Op een gehoste Machine opent **Ontkoppelen ↗** je installatiepagina, waar de login wordt bewaard.
