---
title: Microsoft OneDrive
area: connections
summary: Reacties, vermeldingen en bijgehouden wijzigingen in je Word-bestanden in OneDrive. Nieuwe documenten en wijzigingen wachten op je OK.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 295f031ff9bbe8dd
---
## Wat er wordt gelezen

**Microsoft OneDrive** leest je Word-bestanden in OneDrive, op een gehoste Machine en op je eigen computer. Outlook hoeft niet gekoppeld te zijn. Zie hieronder voor Google Docs. De koppeling haalt het volgende op:

- Reacties en antwoorden op je Word-bestanden, en reacties waarin iemand je vermeldt.
- Bijgehouden wijzigingen in je Word-bestanden.
- De tekst van de Word-bestanden in je eigen OneDrive, die als kennis wordt bewaard (zie hieronder).

De eerste synchronisatie gaat 7 dagen terug. Elk item is gekoppeld aan de mensen en projecten in je [Graph](graph.md). Een reactie waarvoor je iets moet doen, wordt een to-do.

## Wat er wordt bewaard

Je Machine bewaart de tekst van je documenten, zodat hij weet wat erin staat wanneer hij aan een to-do werkt. Je hoeft niets aan te zetten.

- Van Microsoft OneDrive: de Word-bestanden, pdf's en tekst-, Markdown- en CSV-bestanden in je eigen OneDrive.
- Van Google Docs: de documenten die je voor je Machine hebt geselecteerd en de documenten die hij heeft gemaakt. De rest van je Drive kan hij niet zien. Als hij toegang heeft tot je hele Drive, bewaart hij ook je Sheets (het eerste tabblad) en Slides.

Je Machine houdt de documenten actueel: een wijziging wordt opgehaald zodra het document ongeveer 15 minuten niet is bewerkt. Oudere documenten worden na de eerste synchronisatie ook opgehaald, steeds een paar tegelijk.

Je vindt ze via Zoeken. Bij het werk aan een to-do worden alleen documenten uit hetzelfde gedeelte gebruikt: Werk of Persoonlijk. Een document wordt nooit vanzelf een to-do.

Als een document wordt verwijderd, naar de prullenbak wordt verplaatst, niet meer met je wordt gedeeld of uit je OneDrive wordt verplaatst, verdwijnen de tekst en reacties van je Machine.

Bestanden die anderen met je delen in OneDrive, bestanden op gedeelde stations, gescande pdf's en andere soorten bestanden worden niet bewaard. Je Machine leest ze alleen wanneer een to-do ze nodig heeft.

## Bestanden die anderen met je delen

Microsoft stopt in november 2026 met het weergeven van deze bestanden. Gedeelde bestanden en vermeldingen in bestanden van anderen komen dan alleen nog via de e-mails van Microsoft zelf bij je Machine binnen. Koppel ook [Outlook](microsoft.md) en laat die e-mails staan. Een to-do die hieruit voortkomt, opent de e-mail en met de knop daarin open je het bestand. Een gedeeld bestand of een vermelding zonder e-mail wordt niet gezien.

## Wat je Machine kan doen

Wanneer een to-do de tekst van een document nodig heeft, leest je Machine dat document alleen terwijl hij aan die to-do werkt. Hij kan Word-, pdf- en tekstbestanden lezen.

Hij zoekt ook naar bestanden van elk type in je eigen OneDrive en geeft je de link. Hij zoekt niet in SharePoint-sites of in bestanden die met je zijn gedeeld. De tekst in een gescande pdf kan hij niet lezen.

Hij kan een conceptantwoord op een reactie maken. Word kan geen antwoorden van buitenaf plaatsen, dus kopieer het concept naar Word.

Hij accepteert nooit een suggestie, lost nooit een reactie op, deelt nooit een bestand en wijzigt nooit een document zonder je OK.

Wil je de koppeling alleen gebruiken om dingen te doen, zet dan **Reacties en gedeelde berichten lezen** uit onder **Details**. Je Machine zoekt en leest dan alleen de bestanden die je to-do's nodig hebben en maakt nieuwe bestanden.

## Documenten maken en bewerken

Je Machine kan een nieuw document maken of een document wijzigen waar een to-do over gaat:

- Hij maakt meteen een nieuw document wanneer de to-do of een skill daarom vraagt. Het document is privé en staat in je eigen OneDrive of Google Drive. De to-do toont **Open het document**. Het document delen of de link versturen wacht op je OK.
- Een wijziging aan een bestaand document bereidt hij alleen voor. Druk op **Wijzigingen nakijken** om elke alinea vóór en na de wijziging te zien en druk daarna op **Opslaan**. Een wijziging waar je in de chat van de to-do om vraagt, voert hij meteen uit.
- Hij schrijft alleen in het document zoals jij het hebt gezien. Als iemand het intussen heeft gewijzigd, wordt er niets geschreven en laat de to-do dat weten. Vraag om een nieuw concept.
- In Talk leest hij de hele wijziging hardop voor en wacht hij op een duidelijk ja.
- Als Microsoft of Google een nieuw document weigert te maken, vertelt de to-do waarom en toont hij **Nakijken en maken** om het opnieuw te proberen.

Hij kan tekst vervangen en tekst, alinea's en koppen toevoegen. In Google Docs kan hij ook opmaak toevoegen: vet, cursief, onderstrepen, links, koppen, opsommingen en genummerde lijsten, een pagina-einde en ruimte na alinea's. Een nieuw Google-document krijgt die ruimte automatisch. **Wijzigingen nakijken** toont elke wijziging.

Wanneer hij tekst schrijft voor de pagina van iemand anders, zoals een item in diens lijst of artikel, leest hij eerst de bestaande items en houdt hij rekening met de koppen, onderdelen, lengte en toon. Hij kan geen tabellen maken. Afbeeldingen, bijgehouden wijzigingen en velden blijven ongewijzigd.

Een document van een Werk-to-do wordt opgeslagen in het account van dat bedrijf, nooit in een persoonlijk account. Op je eigen computer kan een Google-account dat voor Gmail is gekoppeld en toegang heeft tot Drive ook nieuwe Google Docs maken. Als geen account geschikt is, vertelt de to-do wat je voor Werk moet koppelen: Microsoft OneDrive of Google Docs, als je Machine dat kan gebruiken.

Als het document niet de laatste stap is, bijvoorbeeld als je een antwoord met de link moet versturen, blijft de to-do open en maakt hij die stap klaar voor je OK.

Bewerken is inbegrepen wanneer je de koppeling maakt. Bij een oudere koppeling waarmee je alleen kunt lezen, staat **Bewerken toestaan** onder **Koppelingen**. Druk erop en accepteer.

## Waar je toestemming voor geeft

Microsoft vraagt één keer om toestemming om je bestanden te lezen en te wijzigen, ook bestanden die met je zijn gedeeld. Elke wijziging wacht nog steeds op je OK bij de bijbehorende to-do. De toegang tot je e-mail en agenda verandert niet.

Als je die toestemming later intrekt, toont Microsoft OneDrive **Wacht op je OK om documenten te lezen** onder **Koppelingen**.

## Koppelen

Op een gehoste Machine of op je eigen computer die aan je account is gekoppeld:

- Open **Koppelingen**, daarna **Documenten en bestanden**, en kies **Microsoft OneDrive**.
- Druk op **Inloggen met Microsoft** en geef toestemming om je bestanden te lezen en te bewerken.

Als Microsoft lezen niet toestaat, wordt de koppeling niet toegevoegd. Als je op **Bewerken toestaan** drukt en Microsoft bewerken niet toestaat, laat hij dat weten.

## Google Docs

Open op een gehoste Machine **Koppelingen**, daarna **Documenten en bestanden**, en kies **Google Docs**. Google vraagt toestemming om de documenten aan te kijken die je aanwijst, ze te bewerken en nieuwe documenten te maken. Gmail hoeft niet gekoppeld te zijn en je Gmail-toegang verandert niet.

Je Machine doet daarna het volgende:

- Hij leest een Google-document waarnaar in berichten van een to-do wordt gelinkt of dat in de chat is geplakt, alleen terwijl hij aan die to-do werkt.
- Hij bereidt wijzigingen aan dat document voor. Elke wijziging wacht op je OK, zoals hierboven beschreven.
- Hij maakt nieuwe privédocumenten in je Google Drive.

Zijn er meerdere Google Docs-koppelingen in het gedeelte van een to-do, dan leest en wijzigt hij een bestand via een koppeling waarmee hij het kan openen en wijzigen.

Hij bewaart de tekst van de documenten die je voor hem hebt geselecteerd en de documenten die hij zelf heeft gemaakt, zoals hierboven beschreven. Hij zoekt niet in de rest van je Drive. Hij ziet reacties, gedeelde bestanden en suggesties alleen in documenten die hij zelf heeft gemaakt. Daarvoor zou hij toegang tot je hele Drive nodig hebben, en daar vraagt hij niet om.

## Google Sheets en Slides

Als Google Docs onder **Koppelingen** de optie **Toegang geven tot Sheets en Slides** toont, druk je erop en geef je voor beide toestemming. Google vraagt of je Machine je Sheets- en Slides-bestanden mag bekijken. Hij kan ze niet wijzigen.

Je Machine leest daarna ook een Google Sheet- of Slides-bestand waarnaar in berichten van een to-do wordt gelinkt of dat in de chat is geplakt, alleen terwijl hij aan die to-do werkt:

- Uit een Sheet leest hij eerst het gekoppelde tabblad of de gekoppelde cellen en daarna de andere tabbladen, tot maximaal 2.000 cellen. Een formule wordt als waarde weergegeven. Verborgen tabbladen leest hij alleen als ernaar wordt gelinkt of erom wordt gevraagd.
- Uit Slides leest hij de tekst en de sprekersnotities, in volgorde. Afbeeldingen en grafieken leest hij niet.

### Sheets en Slides bewerken

Zodra je Machine ze kan lezen, kan hij ook een Sheet- of Slides-bestand wijzigen waarnaar in een to-do wordt gelinkt of dat in de chat is geplakt. Dat werkt hetzelfde als bij een document: hij bereidt de wijziging alleen voor, **Wijzigingen nakijken** toont die en er wordt niets opgeslagen voordat je op **Opslaan** drukt.

Google staat hem alleen toe de bestanden te wijzigen die je voor hem selecteert. De eerste keer toont de to-do **Toegang geven**. Druk erop, selecteer het bestand in het venster van Google, ga terug en druk op **Opslaan**. Dit moet je één keer per bestand doen.

- In een Sheet: nieuwe waarden voor cellen in een tabblad, rijen onder de laatste rij of een nieuw tabblad. Voor elke cel zie je de oude en nieuwe waarde. Waarden worden als tekst ingevoerd. Een formule wordt alleen als formule ingevoerd als dat in de to-do staat.
- In Slides: tekst vervangen op één dia, met de oude en nieuwe tekst, of een nieuwe dia met een titel en tekst.
- Hij schrijft alleen in het bestand zoals jij het hebt gezien. Als iemand de cellen of dia's intussen heeft gewijzigd, wordt er niets geschreven en laat de to-do dat weten.

Opmaak, grafieken, afbeeldingen en Excel- of PowerPoint-bestanden blijven ongewijzigd.

Vraag bij een groot bestand in de chat naar het tabblad, de cellen of de dia's die je bedoelt. Als een bestand privé is voor iemand anders, is verwijderd of een Excel- of PowerPoint-bestand is, laat de to-do dat weten. Een Google Drive-link werkt op dezelfde manier wanneer die naar een Google-document, Sheet of Slides-bestand verwijst.

## Google Docs op je eigen computer

Op je eigen computer kan je Machine een nieuw Google-document maken in een Gmail-account dat daar is ingelogd en al toegang heeft tot Drive. Hij leest je andere Google Docs of de reacties daarop niet. **Documenten en bestanden** toont de koppeling als Google Docs, voor dat account. Hij kan daar ook een document wijzigen dat hij voor een to-do heeft gemaakt.

Hij leest ook een Google Sheet- of Slides-bestand waarnaar in een to-do wordt gelinkt of dat in de chat is geplakt, als dat Google-account al toegang heeft tot Drive, Sheets of Slides. Hij vraagt Google nooit om meer toegang en wijzigt die bestanden daar niet. Als Google dit weigert, zet je de Google Sheets- of Slides-API aan in het eigen Google-project van dat account.

## Mensen en projecten

Elk document dat hij bewaart, laat ook zien waar het bij hoort:

- Op de pagina van de persoon die het document bezit of het als laatste heeft bewerkt, en op de pagina van diens organisatie. Je Machine haalt die namen rechtstreeks uit het bestand, nooit uit de lijst met mensen met wie het is gedeeld.
- Op de pagina van een project als er in de berichten van dat project naar het Google-document wordt gelinkt, of als de titel van het document de projectnaam is. Word-bestanden worden alleen op basis van hun titel aan een project gekoppeld.
- In de voorbereiding van een to-do wanneer die to-do over die mensen of dat project gaat.

Op de pagina van een item staan ze onder **Documenten**, met de nieuwste wijziging bovenaan. Elk document opent in Google Docs of Word.

Een persoonlijk document wordt nooit getoond op een Werk-pagina en komt nooit bij een Werk-to-do terecht. Een Werk-document wordt nooit getoond op een Persoonlijk-pagina. Documenten komen niet in de Graph van je team.

## Werk of persoonlijk

De koppeling volgt het label Werk of Persoonlijk, net als bij e-mail. Werk-documenten kunnen in de Graph van je team terechtkomen volgens je [regels voor delen](sharing-rules.md). Persoonlijke documenten komen daar nooit in terecht.

## De koppeling verwijderen

Open **Koppelingen**, kies Microsoft OneDrive of Google Docs, daarna **Details** en **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft bewaard. Op een gehoste Machine opent **Ontkoppelen ↗** je installatiepagina, waar de login is opgeslagen.
