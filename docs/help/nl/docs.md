---
title: Microsoft OneDrive
area: connections
summary: Reacties, vermeldingen en bijgehouden wijzigingen in je Word-bestanden in OneDrive. Nieuwe documenten en bewerkingen wachten op je OK.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 2b9015c35aff0818
---
## Wat er wordt gelezen

**Microsoft OneDrive** leest je Word-bestanden in OneDrive, op een gehoste Machine en op je eigen computer. Outlook hoeft niet gekoppeld te zijn. Voor Google Docs, zie hieronder. Je Machine haalt het volgende op:

- Reacties en antwoorden op je Word-bestanden, en reacties waarin iemand je vermeldt.
- Bijgehouden wijzigingen in je Word-bestanden.

De eerste synchronisatie gaat 7 dagen terug. Elk item linkt naar de mensen en projecten in je [Graph](graph.md). Een reactie waarvoor jij iets moet doen, wordt een to-do.

## Bestanden die anderen met je delen

Microsoft stopt in november 2026 met het weergeven van deze bestanden. Gedeelde bestanden en vermeldingen in bestanden van anderen komen dan alleen nog op je Machine terecht via e-mails van Microsoft zelf. Koppel ook [Outlook](microsoft.md) en laat die e-mails aanstaan. Een to-do die uit zo'n e-mail komt, opent de e-mail. Met de knop daarin open je het bestand. Een gedeeld bestand of een vermelding zonder e-mail wordt niet gezien.

## Wat je Machine kan doen

Als een to-do de tekst van een document nodig heeft, leest je Machine dat document alleen terwijl hij aan die to-do werkt. Hij kan Word-, PDF- en tekstbestanden lezen.

Hij zoekt ook naar bestanden van elk type in je eigen OneDrive en geeft je de link. Hij zoekt niet in SharePoint-sites of in bestanden die met je zijn gedeeld. Hij kan de tekst in een gescande PDF niet lezen.

Hij kan een conceptantwoord op een reactie maken. Word kan geen antwoorden van buitenaf plaatsen, dus kopieer je het concept naar Word.

Hij accepteert nooit een suggestie, lost nooit een reactie op, deelt nooit een bestand en wijzigt nooit een document zonder je OK.

Wil je OneDrive alleen gebruiken om dingen te doen, schakel dan **Reacties en gedeelde berichten lezen** uit onder **Details**. Je Machine zoekt en leest dan alleen de bestanden die je to-do's nodig hebben en maakt nieuwe bestanden.

## Documenten maken en bewerken

Je Machine kan een nieuw document maken of een document wijzigen waar een to-do over gaat:

- Een nieuw document maakt hij meteen als de to-do of een skill daarom vraagt. Het document is privé en staat in je eigen OneDrive of Google Drive. De to-do toont **Open het document**. Het delen van het document of versturen van de link wacht op je OK.
- Een wijziging in een bestaand document bereidt hij alleen voor. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te zien. Druk daarna op **Opslaan**. Een wijziging waar je in de chat van de to-do om vraagt, voert hij meteen uit.
- Hij schrijft alleen in het document zoals jij het hebt gezien. Heeft iemand het intussen gewijzigd, dan wordt er niets opgeslagen en meldt de to-do dat. Vraag om een nieuw concept.
- In Talk leest hij de hele wijziging hardop voor en wacht hij op een duidelijk ja.
- Als Microsoft of Google geen nieuw document wil maken, vertelt de to-do waarom en toont hij **Nakijken en maken**, zodat je het opnieuw kunt proberen.

Hij kan tekst vervangen en tekst, alinea's en koppen toevoegen. In Google Docs kan hij ook opmaak toepassen: vet, cursief, onderstrepen, links, koppen, opsommingstekens en genummerde lijsten, een pagina-einde en ruimte na alinea's. Een nieuw Google-document krijgt die ruimte automatisch. **Wijzigingen nakijken** toont elke wijziging.

Schrijft hij tekst voor de pagina van iemand anders, zoals een item in diens lijst of artikel, dan leest hij eerst de bestaande items en neemt hij de koppen, onderdelen, lengte en toon daarvan over. Hij kan geen tabellen maken. Afbeeldingen, bijgehouden wijzigingen en velden blijven zoals ze zijn.

Het document van een Werk-to-do komt in het account van dat bedrijf terecht, nooit in een persoonlijk account. Op je eigen computer kan een Google-account dat voor Gmail is gekoppeld met Drive-toegang ook nieuwe Google-documenten maken. Is er geen geschikt account, dan vertelt de to-do wat je voor Werk moet koppelen: Microsoft OneDrive, of Google Docs als je Machine dat kan gebruiken.

Is het document niet de laatste stap, bijvoorbeeld omdat je een antwoord met de link moet versturen, dan blijft de to-do open en maakt hij een concept van die stap dat op je OK wacht.

Bewerken is inbegrepen bij het koppelen. Bij een oudere koppeling waarmee je alleen kunt lezen, staat **Bewerken toestaan** onder **Koppelingen**. Druk er één keer op en accepteer.

## Waar het om vraagt

Microsoft vraagt één keer om je OK om je bestanden te lezen en te wijzigen, ook bestanden die met je zijn gedeeld. Elke wijziging wacht nog steeds op je OK bij de bijbehorende to-do. Je toegang tot e-mail en je agenda verandert niet.

Als je die OK later intrekt, toont Microsoft OneDrive **Wacht op je OK om documenten te lezen** onder **Koppelingen**.

## Koppelen

Op een gehoste Machine of op je eigen computer die aan je account is gekoppeld:

- Open **Koppelingen**, daarna **Documenten en bestanden**, en kies **Microsoft OneDrive**.
- Druk op **Inloggen met Microsoft** en geef toestemming om je bestanden te lezen en te bewerken.

Als Microsoft lezen niet toestaat, wordt de koppeling niet toegevoegd. Druk je op **Bewerken toestaan** en staat Microsoft bewerken niet toe, dan meldt Microsoft dat.

## Google Docs

Open op een gehoste Machine **Koppelingen**, daarna **Documenten en bestanden**, en kies **Google Docs**. Google vraagt of je Machine de documenten mag bekijken die je aanwijst, ze mag bewerken en nieuwe documenten mag maken. Gmail hoeft niet gekoppeld te zijn en je Gmail-toegang verandert niet.

Je Machine doet dan het volgende:

- Hij leest een Google-document waarnaar wordt gelinkt in de berichten van een to-do of dat in de chat ervan is geplakt, maar alleen terwijl hij aan die to-do werkt.
- Hij bereidt wijzigingen in dat document voor. Elke wijziging wacht op je OK, zoals hierboven beschreven.
- Hij maakt nieuwe privédocumenten in je Google Drive.

Zijn er meerdere Google Docs-koppelingen in de omgeving van een to-do, dan leest en wijzigt je Machine een bestand via een koppeling waarmee hij het kan openen en mogelijk wijzigen.

Hij zoekt niet in je Drive. Hij ziet reacties, gedeelde bestanden en suggesties alleen in documenten die hij zelf heeft gemaakt. Daarvoor zou hij toegang tot je hele Drive nodig hebben, en daar vraagt hij niet om.

## Google Sheets en Slides

Toont Google Docs onder **Koppelingen** de optie **Toegang geven tot Sheets en Slides**, druk er dan op en geef voor beide toestemming. Google vraagt of je Machine je Sheets- en Slides-bestanden mag bekijken. Hij kan die niet wijzigen.

Je Machine leest dan ook een Google Sheets- of Slides-bestand waarnaar wordt gelinkt in de berichten van een to-do of dat in de chat ervan is geplakt, maar alleen terwijl hij aan die to-do werkt:

- In een spreadsheet leest hij eerst het gekoppelde tabblad of de gekoppelde cellen, en daarna de andere tabbladen, tot maximaal 2.000 cellen. Een formule wordt als de bijbehorende waarde weergegeven. Verborgen tabbladen leest hij alleen als ernaar wordt gelinkt of om wordt gevraagd.
- In presentaties leest hij de tekst en sprekersnotities, in volgorde. Afbeeldingen en grafieken worden niet gelezen.

### Sheets en Slides bewerken

Zodra je Machine ze kan lezen, toont Google Docs mogelijk ook **Bewerkingen in Sheets en Slides toestaan**. Druk erop en geef voor beide toestemming. Je Machine kan dan een Sheets- of Slides-bestand wijzigen waarnaar wordt gelinkt in een to-do of dat in de chat ervan is geplakt. Hij doet dat op dezelfde manier als bij een document: hij bereidt de wijziging alleen voor, **Wijzigingen nakijken** toont die en er wordt niets opgeslagen totdat je op **Opslaan** drukt.

- In een spreadsheet: nieuwe celwaarden in een tabblad, rijen onder de laatste rij of een nieuw tabblad. Voor elke cel zie je de oude en nieuwe waarde. Waarden worden als tekst ingevuld. Een formule wordt alleen als formule ingevuld als de to-do dat aangeeft.
- In presentaties: tekst op één dia vervangen, met de oude en nieuwe tekst, of een nieuwe dia met een titel en tekst.
- Hij schrijft alleen in het bestand zoals jij het hebt gezien. Heeft iemand intussen die cellen of dia's gewijzigd, dan wordt er niets opgeslagen en meldt de to-do dat.

Opmaak, grafieken, afbeeldingen en Excel- of PowerPoint-bestanden blijven zoals ze zijn.

Vraag in de chat naar het tabblad, de cellen of de dia's die je bedoelt als het bestand groot is. Is een bestand privé voor iemand anders, verwijderd of een Excel- of PowerPoint-bestand, dan meldt de to-do dat. Een Google Drive-link werkt op dezelfde manier als die naar een Google Docs-, Sheets- of Slides-bestand verwijst.

## Google Docs op je eigen computer

Op je eigen computer kan je Machine een nieuw Google-document maken in een Gmail-account waarop je daar bent ingelogd en dat al Drive-toegang heeft. Hij leest je andere Google-documenten of de reacties daarop niet. Onder **Documenten en bestanden** staat het account vermeld bij Google Docs. Je Machine kan daar ook een document wijzigen dat hij voor een to-do heeft gemaakt.

Hij leest ook een Google Sheets- of Slides-bestand waarnaar wordt gelinkt in een to-do of dat in de chat ervan is geplakt, als dat Google-account al toegang heeft tot Drive, Sheets of Slides. Hij vraagt Google nooit om meer toegang en wijzigt die bestanden daar niet. Als Google weigert, schakel dan de Google Sheets- of Slides-API in bij het eigen Google-project van dat account.

## Werk of persoonlijk

Je Machine volgt het label Werk of Persoonlijk van de koppeling, net als bij e-mail. Werkdocumenten kunnen volgens je [deelregels](sharing-rules.md) terechtkomen in de Graph van je team. Persoonlijke documenten komen daar nooit terecht.

## Ontkoppelen

Open **Koppelingen**, kies Microsoft OneDrive of Google Docs, open **Details** en druk op **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft staan. Op een gehoste Machine opent **Ontkoppelen ↗** je installatiepagina, waar de login wordt bewaard.
