---
title: Microsoft OneDrive
area: connections
summary: Reacties, vermeldingen en bijgehouden wijzigingen in je Word-bestanden in OneDrive. Nieuwe documenten en wijzigingen wachten op je OK.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: f737759347b1c7d6
---
## Wat er wordt gelezen

**Microsoft OneDrive** leest je Word-bestanden in OneDrive, op een gehoste Machine en op je eigen computer. Outlook hoeft niet gekoppeld te zijn. Meer informatie over Google Docs vind je hieronder. Dit wordt opgehaald:

- Reacties en antwoorden op je Word-bestanden, en reacties waarin iemand je noemt.
- Bijgehouden wijzigingen in je Word-bestanden.
- De tekst van de Word-bestanden in je eigen OneDrive. Die wordt bewaard als kennis (zie hieronder).

De eerste synchronisatie gaat 7 dagen terug. Elk item verwijst naar de personen en projecten in je [Graph](graph.md). Een reactie waarvoor jij iets moet doen, wordt een to-do.

## Wat er wordt bewaard

Je Machine bewaart de tekst van je documenten, zodat hij weet wat erin staat wanneer hij aan een to-do werkt. Je hoeft niets in te schakelen.

- Van Microsoft OneDrive: de Word-bestanden in je eigen OneDrive.
- Van Google Docs: de documenten die je voor je Machine hebt geselecteerd en de documenten die hij heeft gemaakt. De rest van je Drive ziet hij niet.

De documenten blijven actueel: een wijziging wordt opgehaald zodra een document ongeveer 15 minuten niet is aangepast. Oudere documenten worden na de eerste synchronisatie ook opgehaald, een paar tegelijk.

Je vindt ze via Zoeken. Bij het werk aan een to-do worden alleen documenten uit hetzelfde gebied gebruikt: Werk of Persoonlijk. Een document wordt nooit vanzelf een to-do.

Wanneer een document wordt verwijderd, naar de prullenbak wordt verplaatst, niet meer met je wordt gedeeld of uit je OneDrive wordt verplaatst, verdwijnen de tekst en reacties van je Machine.

Word-bestanden die anderen met je delen, documenten in gedeelde drives, Sheets, Slides en pdf's worden niet bewaard. Je Machine leest ze alleen wanneer een to-do ze nodig heeft.

## Bestanden die anderen met je delen

Microsoft stopt in november 2026 met het weergeven van deze bestanden. Gedeelde bestanden en vermeldingen in bestanden van anderen bereiken je Machine daarna alleen nog via e-mails van Microsoft zelf. Koppel ook [Outlook](microsoft.md) en laat die e-mails aanstaan. Een to-do op basis van zo'n e-mail opent de e-mail en de knop daarin opent het bestand. Een gedeeld bestand of vermelding zonder e-mail wordt niet gezien.

## Wat je Machine kan doen

Wanneer een to-do de tekst van een document nodig heeft, leest je Machine dat document alleen terwijl hij aan die to-do werkt. Hij kan Word-, PDF- en tekstbestanden lezen.

Hij zoekt ook naar bestanden van elk type in je eigen OneDrive en geeft je de link. Hij zoekt niet op SharePoint-sites of naar bestanden die met je zijn gedeeld. De tekst in een gescande pdf kan hij niet lezen.

Hij kan een antwoord op een reactie opstellen. Word biedt geen mogelijkheid om van buitenaf op reacties te antwoorden, dus kopieer je het concept naar Word.

Hij accepteert nooit een suggestie, lost nooit een reactie op, deelt nooit een bestand en wijzigt nooit een document zonder je OK.

Wil je hem alleen gebruiken om dingen te doen, schakel dan **Reacties en gedeelde berichten lezen** uit onder **Details**. Hij zoekt en leest dan alleen de bestanden die je to-do's nodig hebben en maakt nieuwe bestanden.

## Documenten maken en bewerken

Je Machine kan een nieuw document maken of een document wijzigen waar een to-do over gaat:

- Een nieuw document dat hij meteen maakt wanneer een to-do of skill daarom vraagt. Het is privé en staat in je eigen OneDrive of Google Drive. De to-do toont **Open het document**. Het delen van het document of versturen van de link wacht op je OK.
- Een wijziging in een bestaand document bereidt hij alleen voor. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te bekijken en druk daarna op **Opslaan**. Een wijziging waar je in de chat van de to-do om vraagt, voert hij meteen uit.
- Hij schrijft alleen in het document zoals jij het hebt bekeken. Als iemand het intussen heeft gewijzigd, wordt er niets geschreven en meldt de to-do dat. Vraag om een nieuw concept.
- In Talk leest hij de volledige wijziging hardop voor en wacht hij op een duidelijk ja.
- Als Microsoft of Google het maken van een nieuw document weigert, legt de to-do uit waarom en toont hij **Nakijken en maken**, zodat je het opnieuw kunt proberen.

Hij kan tekst vervangen en tekst, alinea's en koppen toevoegen. In Google Docs kan hij ook opmaak toevoegen: vet, cursief, onderstrepen, links, koppen, lijsten met opsommingstekens en genummerde lijsten, een pagina-einde en witruimte na alinea's. Een nieuw Google-document krijgt die witruimte automatisch. **Wijzigingen nakijken** toont elke wijziging.

Wanneer hij tekst schrijft voor de pagina van iemand anders, bijvoorbeeld een item in hun lijst of een artikel, leest hij eerst de bestaande items en houdt hij rekening met de koppen, onderdelen, lengte en toon. Tabellen maken kan hij niet. Afbeeldingen, bijgehouden wijzigingen en velden blijven zoals ze zijn.

Een document van een Werk-to-do komt in het account van dat bedrijf, nooit in een persoonlijk account. Op je eigen computer kan een Google-account dat voor Gmail is gekoppeld en toegang heeft tot Drive ook nieuwe Google-documenten maken. Past er geen account bij, dan vertelt de to-do wat je voor Werk moet koppelen: Microsoft OneDrive, of Google Docs als je Machine dat kan gebruiken.

Wanneer het document niet de laatste stap is, bijvoorbeeld een antwoord met de link ernaar, blijft de to-do open en stelt hij die stap op ter goedkeuring.

Bewerken is inbegrepen wanneer je de koppeling maakt. Een oudere koppeling waarmee je alleen kunt lezen, toont **Bewerken toestaan** onder **Koppelingen**. Druk er één keer op en accepteer.

## Waar toestemming voor wordt gevraagd

Microsoft vraagt je één keer toestemming om je bestanden te lezen en te wijzigen, ook bestanden die met je zijn gedeeld. Elke wijziging wacht nog steeds op je OK bij de bijbehorende to-do. De toegang tot je e-mail en agenda verandert niet.

Als je die toestemming later intrekt, toont Microsoft OneDrive **Wacht op je OK om documenten te lezen** onder **Koppelingen**.

## Koppelen

Op een gehoste Machine of op je eigen computer die aan je account is gekoppeld:

- Open **Koppelingen**, ga naar **Documenten en bestanden** en kies **Microsoft OneDrive**.
- Druk op **Inloggen met Microsoft** en geef toestemming om je bestanden te lezen en te bewerken.

Als Microsoft lezen niet toestaat, wordt de koppeling niet toegevoegd. Als je op **Bewerken toestaan** drukt en Microsoft bewerken niet toestaat, meldt hij dat.

## Google Docs

Open op een gehoste Machine **Koppelingen**, ga naar **Documenten en bestanden** en kies **Google Docs**. Google vraagt je toestemming om de documenten aan te kijken die je aanwijst en te bewerken, en om nieuwe documenten te maken. Gmail hoeft niet gekoppeld te zijn en je Gmail-toegang verandert niet.

Daarna kan je Machine:

- Een Google-document lezen dat aan berichten van een to-do is gekoppeld of in de chat ervan is geplakt, alleen terwijl hij aan die to-do werkt.
- Wijzigingen in dat document voorbereiden. Elke wijziging wacht op je OK, zoals hierboven beschreven.
- Nieuwe privédocumenten maken in je Google Drive.

Als er meerdere Google Docs-koppelingen zijn in het gebied van een to-do, leest en wijzigt hij een bestand via een koppeling waarmee hij het kan openen en wijzigen.

Hij bewaart de tekst van de documenten die je voor hem hebt geselecteerd en de documenten die hij heeft gemaakt, zoals hierboven beschreven. De rest van je Drive doorzoekt hij niet. Reacties, gedeelde items en suggesties ziet hij alleen bij documenten die hij zelf heeft gemaakt. Daarvoor zou hij toegang tot je hele Drive nodig hebben, maar daar vraagt hij niet om.

## Google Sheets en Slides

Als Google Docs onder **Koppelingen** de optie **Toegang geven tot Sheets en Slides** toont, druk erop en geef toestemming voor beide. Google vraagt je toestemming om je Machine toegang te geven tot je Sheets- en Slides-bestanden. Hij kan ze niet wijzigen.

Daarna leest je Machine ook een Google Sheet- of Slides-bestand dat aan berichten van een to-do is gekoppeld of in de chat ervan is geplakt, alleen terwijl hij aan die to-do werkt:

- Uit een spreadsheet leest hij eerst het gekoppelde tabblad of de gekoppelde cellen en daarna de andere tabbladen, tot maximaal 2.000 cellen. Een formule wordt weergegeven als de bijbehorende waarde. Verborgen tabbladen worden alleen gelezen als ernaar wordt verwezen of om wordt gevraagd.
- Uit presentaties leest hij de tekst en sprekersnotities, op volgorde. Afbeeldingen en grafieken worden niet gelezen.

### Sheets en Slides bewerken

Zodra je Machine ze kan lezen, kan hij ook een Sheet- of Slides-bestand wijzigen dat aan een to-do is gekoppeld of in de chat ervan is geplakt. Dat werkt net als bij een document: hij bereidt de wijziging alleen voor, **Wijzigingen nakijken** toont de wijziging en er wordt niets opgeslagen totdat je op **Opslaan** drukt.

Google staat hem alleen toe de bestanden te wijzigen die je voor hem selecteert. De eerste keer toont de to-do **Toegang geven**. Druk erop, kies het bestand in het venster van Google, ga daarna terug en druk op **Opslaan**. Dit moet je voor elk bestand één keer doen.

- In een spreadsheet: nieuwe waarden voor cellen op een tabblad, rijen onder de laatste rij of een nieuw tabblad. Elke cel toont de oude en de nieuwe waarde. Waarden worden als tekst ingevoerd. Een formule wordt alleen als formule ingevoerd wanneer de to-do dat aangeeft.
- In presentaties: tekst op één dia vervangen, met de oude en nieuwe tekst, of een nieuwe dia met een titel en tekst.
- Hij schrijft alleen in het bestand zoals jij het hebt bekeken. Als iemand intussen die cellen of dia's heeft gewijzigd, wordt er niets geschreven en meldt de to-do dat.

Opmaak, grafieken, afbeeldingen en Excel- of PowerPoint-bestanden blijven zoals ze zijn.

Vraag in de chat bij een groot bestand naar het tabblad, de cellen of de dia's die je bedoelt. Als een bestand privé is voor iemand anders, is verwijderd of een Excel- of PowerPoint-bestand is, meldt de to-do dat. Een Google Drive-link werkt op dezelfde manier wanneer die naar een Google-document, Sheet of Slides-bestand verwijst.

## Google Docs op je eigen computer

Op je eigen computer kan je Machine een nieuw Google-document maken in een Gmail-account dat daar is ingelogd en al toegang heeft tot Drive. Hij leest je andere Google-documenten of de reacties daarop niet. Onder **Documenten en bestanden** wordt het weergegeven als Google Docs, bij dat account. Hij kan daar ook een document wijzigen dat hij voor een to-do heeft gemaakt.

Hij leest ook een Google Sheet- of Slides-bestand dat aan een to-do is gekoppeld of in de chat ervan is geplakt, als die Google-login al toegang heeft tot Drive, Sheets of Slides. Hij vraagt Google nooit om meer toegang en wijzigt die bestanden daar niet. Als Google weigert, schakel je de Google Sheets- of Slides-API in bij het Google-project van die login.

## Personen en projecten

Elk document dat hij bewaart, toont ook waar het bij hoort:

- Op de pagina van de eigenaar of de persoon die het als laatste heeft bewerkt, en op de pagina van diens organisatie. Je Machine haalt die namen uit het bestand zelf, nooit uit de lijst met mensen met wie het is gedeeld.
- Op de pagina van een project wanneer berichten in het project naar het Google-document verwijzen, of wanneer de titel van het document de naam van het project is. Word-bestanden worden alleen op basis van hun titel aan een project gekoppeld.
- In de voorbereiding van een to-do wanneer die to-do over de betreffende personen of het project gaat.

Op de pagina van een item staan de documenten onder **Documenten**, met de nieuwste wijziging bovenaan. Elk document wordt geopend in Google Docs of Word.

Een persoonlijk document wordt nooit weergegeven op een Werk-pagina en komt nooit bij een Werk-to-do terecht. Een Werk-document wordt nooit weergegeven op een persoonlijke pagina. Documenten komen niet in de Graph van je team.

## Werk of persoonlijk

De documenten krijgen het label Werk of Persoonlijk van hun koppeling, net als e-mail. Werkdocumenten kunnen volgens je [deelregels](sharing-rules.md) in de Graph van je team terechtkomen. Persoonlijke documenten komen daar nooit in.

## Koppeling verwijderen

Open **Koppelingen**, kies Microsoft OneDrive of Google Docs, ga naar **Details** en kies **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft staan. Op een gehoste Machine opent **Ontkoppelen ↗** je installatiepagina, waar de login staat.
