---
title: Microsoft OneDrive
area: connections
summary: Reacties, vermeldingen en bijgehouden wijzigingen in je Word-bestanden in OneDrive. Nieuwe documenten en wijzigingen wachten op je OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 05fd7d06f821e9b9
---
## Wat het leest

**Microsoft OneDrive** leest je Word-bestanden in OneDrive, op een gehoste Machine en op je eigen computer. Outlook hoeft niet gekoppeld te zijn. Zie hieronder voor Google Docs. Het haalt het volgende binnen:

- Reacties en antwoorden op je Word-bestanden, en reacties daarin waarin je wordt genoemd.
- Bijgehouden wijzigingen in je Word-bestanden.
- De tekst van de Word-bestanden in je eigen OneDrive, die als kennis wordt bewaard (zie hieronder).

De eerste synchronisatie kijkt 7 dagen terug. Elk item is gekoppeld aan de mensen en projecten in je [Graph](graph.md). Een reactie waarvoor je iets moet doen, wordt een to-do.

## Wat het bewaart

Je Machine bewaart de tekst van je documenten, zodat hij weet wat erin staat wanneer hij aan een to-do werkt. Je hoeft niets in te schakelen.

- Van Microsoft OneDrive: de Word-bestanden, pdf's en tekst-, Markdown- en CSV-bestanden in je eigen OneDrive.
- Van Google Docs: de documenten die je voor je Machine hebt gekozen en de documenten die hij heeft gemaakt. De rest van je Drive ziet hij niet. Met toegang tot je hele Drive ziet hij ook je Sheets (het eerste tabblad) en Slides.

Hij houdt ze actueel: een wijziging wordt binnengehaald zodra het document ongeveer 15 minuten niet is bewerkt. Oudere documenten worden na de eerste synchronisatie ook binnengehaald, een paar tegelijk.

Lange documenten bewaart hij helemaal, in delen, en hij weet waar elk deel staat: de kop, de pagina van een pdf of de cellen van een spreadsheet. Bij vragen, het werk aan een to-do en een gekoppelde AI met **Berichten** ingeschakeld krijgt hij het deel dat antwoord geeft, niet alleen het begin.

Je vindt ze via Zoeken. Voor het werk aan een to-do worden alleen documenten uit het eigen gebied gebruikt, Werk of Persoonlijk. Een document wordt nooit vanzelf een to-do.

Als een document wordt verwijderd, naar de prullenbak wordt verplaatst, niet meer met je wordt gedeeld of uit je OneDrive wordt verplaatst, verdwijnen de tekst en reacties van je Machine. Als een Google-login niet kan worden gecontroleerd, wordt een bewaarde kopie niet verwijderd.

Bestanden die anderen met je delen in OneDrive, bestanden in gedeelde stations, gescande pdf's en andere soorten bestanden worden niet bewaard. Je Machine leest ze alleen als een to-do ze nodig heeft.

## Bestanden die anderen met je delen

Microsoft stopt in november 2026 met het tonen van deze bestanden. Gedeelde bestanden en vermeldingen in bestanden van anderen bereiken je Machine daarna alleen nog via e-mails van Microsoft. Koppel ook [Outlook](microsoft.md) en laat die e-mails staan. Een to-do die daaruit voortkomt, opent de e-mail. De knop daarin opent het bestand. Een gedeeld bestand of een vermelding zonder e-mail wordt niet gezien.

## Wat het kan doen

Als een to-do de tekst van een document nodig heeft, leest je Machine dat document, alleen zolang hij aan die to-do werkt. Hij kan Word-, pdf- en tekstbestanden lezen.

Hij zoekt ook naar allerlei soorten bestanden in je eigen OneDrive en geeft je de link. Hij zoekt niet op SharePoint-sites of in bestanden die met je zijn gedeeld. De tekst van een gescande pdf kan hij niet lezen.

Hij kan een antwoord op een reactie opstellen. Word kan geen antwoorden van buitenaf plaatsen, dus kopieer je het concept naar Word.

Hij accepteert nooit een suggestie, lost nooit een reactie op, deelt nooit een bestand en wijzigt nooit een document zonder je OK.

Als je hem alleen dingen wilt laten doen, schakel je **Reacties en gedeelde berichten lezen** uit onder **Details**. Hij zoekt en leest dan alleen de bestanden die je to-do's nodig hebben en maakt nieuwe bestanden.

## Documenten maken en bewerken

Je Machine kan een nieuw document maken of een document wijzigen waar een to-do over gaat:

- Een nieuw document maakt hij meteen wanneer de to-do of een skill daarom vraagt. Het is privé en staat in je eigen OneDrive of Google Drive. In de to-do staat **Open het document**. Delen of de link versturen wacht op je OK.
- Een wijziging aan een bestaand document bereidt hij alleen voor. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te zien, en druk daarna op **Opslaan**. Een wijziging waar je in de chat van de to-do om vraagt, voert hij meteen uit.
- Hij schrijft alleen in het document zoals jij het hebt gezien. Als iemand het ondertussen heeft gewijzigd, wordt er niets geschreven en laat de to-do dat weten. Vraag om een nieuw concept.
- In Talk leest hij de hele wijziging hardop voor en wacht hij op een duidelijk ja.
- Als Microsoft of Google een nieuw document weigert, vertelt de to-do waarom en toont hij **Nakijken en maken**, zodat je het opnieuw kunt proberen.

Hij kan tekst vervangen en tekst, alinea's en koppen toevoegen. In Google Docs kan hij ook opmaak toepassen: vet, cursief, onderstrepen, links, koppen, lijsten met opsommingstekens en genummerde lijsten, een pagina-einde en ruimte na alinea's. Een nieuw Google-document krijgt die ruimte automatisch. **Wijzigingen nakijken** toont elke wijziging.

Wanneer hij tekst schrijft voor de pagina van iemand anders, zoals een item in diens lijst of artikel, leest hij eerst de bestaande items en neemt hij de koppen, onderdelen, lengte en toon ervan over. Hij kan geen tabellen maken. Afbeeldingen, bijgehouden wijzigingen en velden blijven zoals ze zijn.

Een document bij een Werk-to-do komt in het account van dat bedrijf, nooit in een persoonlijk account. Op je eigen computer kan een Google-account dat voor Gmail is gekoppeld en toegang tot Drive heeft ook nieuwe Google-documenten maken. Als er geen geschikt account is, vertelt de to-do wat je voor Werk moet koppelen: Microsoft OneDrive of Google Docs, als je Machine dat kan gebruiken.

Als het document niet de laatste stap is, bijvoorbeeld wanneer je een antwoord met de link moet versturen, blijft de to-do open en stelt hij die stap op voor je OK.

Bewerken is inbegrepen wanneer je koppelt. Bij een oudere koppeling die alleen kan lezen, staat **Bewerken toestaan** onder **Koppelingen**. Druk er één keer op en accepteer.

## Waar het om vraagt

Microsoft vraagt één keer om je OK om je bestanden te lezen en te wijzigen, ook bestanden die met je zijn gedeeld. Elke wijziging wacht nog steeds op je OK in de bijbehorende to-do. De toegang tot je e-mail en agenda verandert niet.

Als je die OK later intrekt, staat er bij Microsoft OneDrive **Wacht op je OK om documenten te lezen** onder **Koppelingen**.

## Koppelen

Op een gehoste Machine of op je eigen computer die aan je account is gekoppeld:

- Open **Koppelingen**, ga naar **Documenten en bestanden** en kies **Microsoft OneDrive**.
- Druk op **Inloggen met Microsoft** en geef toestemming om je bestanden te lezen en te bewerken.

Als Microsoft geen toestemming geeft om te lezen, wordt de koppeling niet toegevoegd. Als je op **Bewerken toestaan** drukt en Microsoft geen toestemming geeft om te bewerken, laat Microsoft dat weten.

## Google Docs

Open op een gehoste Machine **Koppelingen**, ga naar **Documenten en bestanden** en kies **Google Docs**. Google vraagt je toestemming om de documenten aan te passen waarnaar je verwijst en nieuwe documenten te maken. Gmail hoeft niet gekoppeld te zijn en de toegang tot je Gmail verandert niet.

Daarna doet je Machine het volgende:

- Hij leest een Google-document waarnaar in berichten van een to-do wordt gelinkt of dat in de chat ervan is geplakt, alleen zolang hij aan die to-do werkt.
- Hij bereidt wijzigingen aan dat document voor. Elke wijziging wacht op je OK, zoals hierboven beschreven.
- Hij maakt nieuwe privédocumenten in je Google Drive.

Als er in het gebied van een to-do meerdere Google Docs-koppelingen zijn, leest en wijzigt hij een bestand via een koppeling waarmee hij het kan openen en wijzigen.

Hij bewaart de tekst van de documenten die je voor hem hebt gekozen en de documenten die hij heeft gemaakt, zoals hierboven beschreven. De rest van je Drive doorzoekt hij niet. Reacties, gedeelde bestanden en suggesties ziet hij alleen in documenten die hij heeft gemaakt. Daarvoor zou hij toegang tot je hele Drive nodig hebben, maar daar vraagt hij niet om.

## Google Sheets en Slides

Als onder **Koppelingen** bij Google Docs **Toegang geven tot Sheets en Slides** staat, druk je erop en geef je voor beide toestemming. Google vraagt toestemming om je Machine je Sheets- en Slides-bestanden te laten zien. Hij kan ze niet wijzigen.

Daarna leest je Machine ook een Google Sheet- of Slides-bestand waarnaar in berichten van een to-do wordt gelinkt of dat in de chat ervan is geplakt, alleen zolang hij aan die to-do werkt:

- Van een spreadsheet eerst het gekoppelde tabblad of de gekoppelde cellen, daarna de andere tabbladen, tot maximaal 2.000 cellen. Een formule wordt als de waarde ervan weergegeven. Verborgen tabbladen worden alleen gelezen als ernaar wordt gelinkt of om wordt gevraagd.
- Van presentaties de tekst en sprekersnotities, in volgorde. Afbeeldingen en grafieken worden niet gelezen.

### Sheets en Slides bewerken

Zodra je Machine ze kan lezen, kan hij ook een Sheet- of Slides-bestand wijzigen waarnaar in een to-do wordt gelinkt of dat in de chat ervan is geplakt. Dat werkt net als bij een document: hij bereidt de wijziging alleen voor, **Wijzigingen nakijken** toont de wijziging en er wordt niets opgeslagen totdat je op **Opslaan** drukt.

Google laat hem alleen de bestanden wijzigen die je voor hem kiest. De eerste keer staat er in de to-do **Toegang geven**. Druk erop, kies het bestand in het Google-venster, ga daarna terug en druk op **Opslaan**. Dit moet je voor elk bestand één keer doen.

- In een spreadsheet: nieuwe celwaarden op een tabblad, rijen onder de laatste rij of een nieuw tabblad. Bij elke cel zie je de oude en nieuwe waarde. Waarden worden als tekst ingevoerd. Een formule wordt alleen als formule ingevoerd als dat in de to-do staat.
- In presentaties: tekst op één dia vervangen, met de oude en nieuwe tekst erbij, of een nieuwe dia met een titel en tekst.
- Hij schrijft alleen in het bestand zoals jij het hebt gezien. Als iemand ondertussen die cellen of dia's heeft gewijzigd, wordt er niets geschreven en laat de to-do dat weten.

Opmaak, grafieken, afbeeldingen en Excel- of PowerPoint-bestanden blijven zoals ze zijn.

Vraag in de chat bij een groot bestand naar het tabblad, de cellen of de dia's die je bedoelt. Als een bestand privé is voor iemand anders, verwijderd is of een Excel- of PowerPoint-bestand is, laat de to-do dat weten. Een Google Drive-link werkt op dezelfde manier als het om een Google-document, Sheet of Slides-bestand gaat.

## Google Docs op je eigen computer

Op je eigen computer kan je Machine een nieuw Google-document maken in een Gmail-account dat daar is ingelogd en al toegang tot Drive heeft. Hij leest je andere Google-documenten en de reacties daarop niet. Onder **Documenten en bestanden** staat het als Google Docs bij dat account. Hij kan ook een document wijzigen dat hij daar voor een to-do heeft gemaakt.

Hij leest ook een Google Sheet- of Slides-bestand waarnaar in een to-do wordt gelinkt of dat in de chat ervan is geplakt, als die Google-login al toegang heeft tot Drive, Sheets of Slides. Hij vraagt Google nooit om meer toegang en wijzigt die bestanden daar niet. Als Google toestemming weigert, schakel je de Google Sheets- of Slides-API in bij het eigen Google-project van die login.

## Mensen en projecten

Op de pagina van een persoon, organisatie of project staan de bijbehorende **Documenten**, met de nieuwste bovenaan. Elk document opent in de bijbehorende app. Een bijlage opent het bericht waarin die is ontvangen. Een notitie zonder link opent hier.

Documenten uit je berichten, zonder extra toegang:

- Links naar Google Docs, Sheets, Slides en Drive-bestanden, OneDrive- en SharePoint-bestanden en pagina's in Notion, Figma en Dropbox, in e-mails, chats en meetinguitnodigingen.
- Bestanden als bijlage bij een bericht: pdf, Word, Excel, PowerPoint en vergelijkbare bestanden. Afbeeldingen en logo's worden niet getoond.
- Bestanden die met je zijn gedeeld via de eigen e-mails van Google of Microsoft, bij de persoon die ze heeft gedeeld.

Een document hoort bij iemand als diegene het naar je heeft gestuurd, of als jij het naar diegene en hooguit vier anderen hebt gestuurd. Mensen in Cc tellen niet mee, net als nieuwsbrieven, automatische e-mails en e-mails aan meer dan 20 mensen. Bestanden van een meeting horen bij de organisator en bij de deelnemers als er hooguit vijf zijn.

Elk document staat er maar één keer, met wie het het laatst heeft gedeeld en wanneer. Als je berichten niet aangeven hoe het heet, zie je waar het is verstuurd, zoals **In: Q1 renewal**. Als er ook geen onderwerp is, wordt het niet getoond.

Documenten die je Machine bewaart, zoals je Word-bestanden, gekozen Google-documenten, [Notion](notion.md)-pagina's en [Obsidian](obsidian.md)-notities:

- Op de pagina van de persoon die een document bezit of het als laatste heeft bewerkt, en op de pagina van diens organisatie.
- Op de pagina van degene over wie een document gaat: diens naam staat in de titel of mapnamen, of de tekst verwijst steeds weer naar die persoon. Alleen een voornaam is niet genoeg. Als twee mensen dezelfde naam hebben en het document niet aangeeft om wie het gaat, staat het op geen van beide pagina's.
- Op de pagina van een project als berichten daarheen linken naar het Google-document, of als het document naar het project is genoemd of erover gaat.

Hiervoor is geen AI nodig en het kost niets extra. Na een update worden je oudere berichten en notities beetje bij beetje gelezen, waardoor een pagina in de loop van een paar uur gevuld kan raken.

Bij de voorbereiding van een to-do gebruikt hij de bewaarde documenten van de mensen die erbij horen, die zij bezitten of als laatste hebben bewerkt, en de documenten van het project.

Alleen documenten die je zelf kunt openen, worden getoond. Een persoonlijk document of notitie wordt nooit getoond op een Werk-pagina, en een Werk-document nooit op een Persoonlijk-pagina. Documenten komen niet in de Graph van je team en een gekoppelde AI krijgt deze lijst niet.

## Werk of persoonlijk

Hij volgt het label Werk of Persoonlijk van de koppeling, net als bij e-mail. Werkdocumenten kunnen volgens je [regels voor delen](sharing-rules.md) in de Graph van je team terechtkomen. Persoonlijke documenten nooit.

## Ontkoppelen

Open **Koppelingen**, ga naar Microsoft OneDrive of Google Docs en kies **Details** en **Ontkoppelen**. Hij stopt met lezen. Wat hij al heeft binnengehaald, blijft bewaard. Open op een gehoste Machine **Verwijderen ↗** om de bijbehorende rij op je installatiepagina te openen. Druk daar op **Verwijderen**.
