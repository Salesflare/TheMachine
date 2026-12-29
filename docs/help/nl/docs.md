---
title: Microsoft OneDrive
area: connections
summary: Opmerkingen, vermeldingen en bijgehouden wijzigingen in je Word-bestanden in OneDrive. Nieuwe documenten en wijzigingen wachten op je OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 05cce4ed8faa4c7f
---
## Wat het leest

**Microsoft OneDrive** leest je Word-bestanden in OneDrive, op een gehoste Machine en op je eigen computer. Outlook hoeft niet gekoppeld te zijn. Zie hieronder voor Google Docs. Het haalt het volgende op:

- Opmerkingen en antwoorden op je Word-bestanden, en opmerkingen waarin je wordt genoemd.
- Bijgehouden wijzigingen in je Word-bestanden.
- De tekst van de Word-bestanden in je eigen OneDrive, die als kennis wordt bewaard (zie hieronder).

De eerste synchronisatie gaat 7 dagen terug. Elk item is gekoppeld aan de mensen en projecten in je [Graph](graph.md). Een opmerking waar je iets mee moet, wordt een to-do.

## Wat het bewaart

Je Machine bewaart de tekst van je documenten, zodat hij weet wat erin staat wanneer hij aan een to-do werkt. Je hoeft niets aan te zetten.

- Van Microsoft OneDrive: de Word-bestanden, pdf's en tekst-, Markdown- en CSV-bestanden in je eigen OneDrive.
- Van Google Docs: de documenten die je voor je Machine hebt gekozen en de documenten die hij heeft gemaakt. De rest van je Drive ziet hij niet. Met toegang tot je hele Drive kan hij al je Google Docs lezen, en ook je Sheets (het eerste tabblad) en Slides. Zie [Google Docs op je eigen computer](docs.md#google-docs-on-your-own-computer) als je je eigen computer gebruikt.

Hij houdt ze actueel: een wijziging wordt opgehaald zodra het document ongeveer 15 minuten ongewijzigd is gebleven. Na de eerste synchronisatie worden oudere documenten ook opgehaald, een paar tegelijk.

Lange documenten bewaart hij helemaal, in delen, en hij weet waar elk deel staat: de kop, de pagina van een pdf of de cellen van een spreadsheet. Bij Zoeken, het werk aan een to-do en een gekoppelde AI met **Berichten** aan wordt alleen het deel opgehaald dat antwoord geeft, niet alleen het begin.

Je vindt ze met Zoeken. Bij het werk aan een to-do worden alleen documenten uit hetzelfde gebied gebruikt, Werk of Persoonlijk. Een document wordt nooit vanzelf een to-do.

Wanneer een document wordt verwijderd, naar de prullenbak gaat, niet langer met je wordt gedeeld of uit je OneDrive wordt verplaatst, verdwijnen de tekst en opmerkingen van je Machine. Als een Google-logincontrole mislukt, wordt een opgeslagen kopie niet verwijderd.

Bestanden die anderen met je delen in OneDrive, bestanden in gedeelde drives, gescande pdf's en andere soorten bestanden worden niet bewaard. Je Machine leest ze alleen wanneer een to-do ze nodig heeft.

## Bestanden die anderen met je delen

Microsoft stopt in november 2026 met het weergeven van deze bestanden. Gedeelde bestanden en vermeldingen in bestanden van anderen komen dan alleen nog via de eigen e-mails van Microsoft bij je Machine terecht. Koppel ook [Outlook](microsoft.md) en laat die e-mails aanstaan. Een to-do die uit zo'n e-mail komt, opent de e-mail. De knop daarin opent het bestand. Een gedeeld bestand of een vermelding zonder e-mail wordt niet gezien.

## Wat het kan doen

Wanneer een to-do de tekst van een document nodig heeft, leest je Machine dat document, alleen terwijl hij aan die to-do werkt. Hij kan Word-, pdf- en tekstbestanden lezen.

Hij zoekt ook naar bestanden van elk type in je eigen OneDrive en geeft je de link. Hij doorzoekt geen SharePoint-sites of bestanden die met je zijn gedeeld. De tekst van een gescande pdf kan hij niet lezen.

Hij kan een antwoord op een opmerking opstellen. Word kan geen antwoorden van buitenaf plaatsen, dus kopieer je het concept naar Word.

Hij accepteert nooit een suggestie, lost nooit een opmerking op, deelt nooit een bestand en wijzigt nooit een document zonder je OK.

Wil je hem alleen dingen laten doen, zet dan **Opmerkingen en gedeelde documenten lezen** uit onder **Details**. Hij zoekt en leest dan alleen de bestanden die je to-do's nodig hebben en maakt nieuwe bestanden.

## Documenten maken en bewerken

Je Machine kan een nieuw document maken of een document wijzigen waar een to-do over gaat:

- Een nieuw document dat hij meteen maakt wanneer een to-do of skill daarom vraagt. Het is privé en staat in je eigen OneDrive of Google Drive. De to-do toont **Open het document**. Delen of de link versturen wacht op je OK. Moet er daarna nog iets gebeuren, zoals het versturen van een antwoord met de link, dan werkt de to-do verder totdat ook dat klaar is.
- Een wijziging aan een bestaand document bereidt hij alleen voor. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te zien en druk daarna op **Opslaan**. Een wijziging waar je in de chat van de to-do om vraagt, voert hij meteen uit.
- Hij schrijft alleen in het document zoals jij dat hebt gezien. Heeft iemand het intussen gewijzigd, dan wordt er niets geschreven en laat de to-do dat weten. Vraag om een nieuw concept.
- In Talk leest hij de hele wijziging hardop voor en wacht hij op een duidelijk ja.
- Weigert Microsoft of Google een nieuw document te maken, dan legt de to-do uit waarom en toont hij **Nakijken en maken** om het opnieuw te proberen.

Hij kan tekst vervangen en tekst, alinea's en koppen toevoegen. In Google Docs kan hij ook opmaak toepassen: vet, cursief, onderstrepen, links, koppen, lijsten met opsommingstekens en genummerde lijsten, een pagina-einde en witruimte na alinea's. In een nieuw Google-document wordt die witruimte automatisch toegevoegd. **Wijzigingen nakijken** toont elke wijziging.

Wanneer hij tekst schrijft voor de pagina van iemand anders, bijvoorbeeld een item in diens lijst of artikel, leest hij eerst de bestaande items en houdt hij dezelfde koppen, onderdelen, lengte en toon aan. Hij kan geen tabellen maken. Afbeeldingen, bijgehouden wijzigingen en velden blijven ongewijzigd.

Een document bij een Werk-to-do wordt opgeslagen in het account van dat bedrijf, nooit in een persoonlijk account. Op je eigen computer kan een Google-account dat voor Gmail is gekoppeld en toegang heeft tot Drive ook nieuwe Google-documenten opslaan. Is er geen geschikt account, dan laat de to-do weten wat je voor Werk moet koppelen: Microsoft OneDrive of Google Docs als je Machine dat kan gebruiken.

Is het document niet de laatste stap, bijvoorbeeld omdat je ook een antwoord met de link moet versturen, dan blijft de to-do open en maakt hij een concept van die stap dat op je OK wacht.

Bewerken is inbegrepen wanneer je iets koppelt. Bij een oudere koppeling die alleen kan lezen, staat **Bewerken toestaan** onder **Koppelingen**. Druk er één keer op en accepteer.

## Waar het om vraagt

Microsoft vraagt één keer je OK om je bestanden te lezen en te wijzigen, ook bestanden die met je zijn gedeeld. Elke wijziging wacht nog steeds op je OK bij de bijbehorende to-do. De toegang tot je mail en agenda verandert niet.

Als je die toestemming later intrekt, staat er bij Microsoft OneDrive onder **Koppelingen**: **Wacht op je OK om documenten te lezen**.

## Koppelen

Op een gehoste Machine of op je eigen computer die aan je account is gekoppeld:

- Open **Koppelingen**, daarna **Documenten en bestanden**, en kies **Microsoft OneDrive**.
- Druk op **Inloggen met Microsoft** en geef toestemming om je bestanden te lezen en te bewerken.

Als Microsoft lezen niet toestaat, wordt de koppeling niet toegevoegd. Als je op **Bewerken toestaan** drukt en Microsoft bewerken niet toestaat, laat hij dat weten.

## Google Docs

Open op een gehoste Machine **Koppelingen**, daarna **Documenten en bestanden**, en kies **Google Docs**. Google vraagt je toestemming om de documenten die je aanwijst te bekijken en te bewerken, en om nieuwe documenten te maken. Gmail hoeft niet gekoppeld te zijn en je Gmail-toegang verandert niet.

Daarna doet je Machine het volgende:

- Hij leest een Google-document dat in berichten van een to-do is gelinkt of in de chat ervan is geplakt, alleen terwijl hij aan die to-do werkt.
- Hij bereidt wijzigingen aan dat document voor. Elke wijziging wacht op je OK, zoals hierboven beschreven.
- Hij maakt nieuwe privédocumenten in je Google Drive.

Zijn er meerdere Google Docs-koppelingen in het gebied van een to-do, dan leest en wijzigt hij een bestand via een koppeling waarmee hij het kan openen en wijzigen.

Hij bewaart de tekst van de documenten die je voor hem hebt gekozen en de documenten die hij heeft gemaakt, zoals hierboven beschreven. De rest van je Drive doorzoekt hij niet. Opmerkingen, gedeelde bestanden en suggesties ziet hij alleen bij documenten die hij zelf heeft gemaakt. Voor meer toegang zou hij toegang tot je hele Drive nodig hebben, maar daar vraagt hij niet om.

## Google Sheets en Slides

Staat bij Google Docs onder **Koppelingen** de optie **Toegang geven tot Sheets en Slides**, druk er dan op en geef voor beide toestemming. Google vraagt of je Machine je Sheets- en Slides-bestanden mag bekijken. Hij kan ze niet wijzigen.

Daarna leest je Machine ook een Google Sheet- of Slides-bestand dat in berichten van een to-do is gelinkt of in de chat ervan is geplakt, maar alleen terwijl hij aan die to-do werkt:

- Uit een sheet leest hij eerst het gelinkte tabblad of de gelinkte cellen, daarna de andere tabbladen, tot maximaal 2,000 cellen. Een formule wordt weergegeven als de waarde ervan. Verborgen tabbladen leest hij alleen als ernaar wordt gelinkt of erom wordt gevraagd.
- Uit Slides leest hij de tekst en de sprekersnotities, in volgorde. Afbeeldingen en grafieken leest hij niet.

### Sheets en Slides bewerken

Zodra je Machine ze kan lezen, kan hij ook een Sheet- of Slides-bestand wijzigen dat in een to-do is gelinkt of in de chat ervan is geplakt. Dat werkt net als bij een document: hij bereidt de wijziging alleen voor, **Wijzigingen nakijken** toont de wijziging en er wordt niets opgeslagen totdat je op **Opslaan** drukt.

Google laat hem alleen de bestanden wijzigen die je voor hem kiest. De eerste keer toont de to-do **Toegang geven**. Druk erop, kies het bestand in het venster van Google, ga daarna terug en druk op **Opslaan**. Dit moet je voor elk bestand één keer doen.

- In een sheet: nieuwe celwaarden op een tabblad, rijen onder de laatste rij of een nieuw tabblad. Elke cel toont de oude en nieuwe waarde. Waarden worden als tekst ingevoerd. Een formule wordt alleen als formule ingevoerd als de to-do dat aangeeft.
- In Slides: tekst vervangen op één dia, met de oude en nieuwe tekst, of een nieuwe dia met een titel en tekst.
- Hij schrijft alleen in het bestand zoals jij dat hebt gezien. Heeft iemand intussen die cellen of dia's gewijzigd, dan wordt er niets geschreven en laat de to-do dat weten.

Opmaak, grafieken, afbeeldingen en Excel- of PowerPoint-bestanden blijven ongewijzigd.

Vraag in de chat naar het tabblad, de cellen of de dia's die je bedoelt als het om een groot bestand gaat. Is een bestand privé van iemand anders, verwijderd of een Excel- of PowerPoint-bestand, dan laat de to-do dat weten. Een Google Drive-link werkt op dezelfde manier als het om een Google-document, Sheet- of Slides-bestand gaat.

## Google Docs op je eigen computer

Op je eigen computer kan je Machine een nieuw Google-document maken in een Gmail-account dat daar is ingelogd en al toegang heeft tot Drive. **Documenten en bestanden** toont het als Google Docs bij dat account. Hij kan ook een document wijzigen dat hij daar voor een to-do heeft gemaakt.

Als die login je Drive al kan lezen, kan je Machine ook je Google Docs lezen:

1. Open **Koppelingen**, daarna **Documenten en bestanden**.
2. Druk onder Google Docs op **Mijn Google Docs lezen** bij het account dat je wilt gebruiken.

Je hoeft niet opnieuw in te loggen en Google wordt niet om nieuwe toestemming gevraagd. Staat de knop er niet, dan kan die login je Drive niet lezen.

- Hij bewaart de tekst van je Docs, Sheets (het eerste tabblad) en Slides, ook van bestanden die met je zijn gedeeld. De nieuwste staan bovenaan. Bestanden in gedeelde drives worden niet meegenomen.
- Hij leest daar alleen bestanden. Opmerkingen, vermeldingen en gedeelde bestanden haalt hij niet op, dus die worden geen to-do.
- Het valt onder Werk of Persoonlijk, net als het Gmail-account waar het vandaan komt. Verander je het ene, dan verandert het andere ook.
- Wil je stoppen, open dan daar Google Docs en kies **Details** en **Ontkoppelen**. Gmail blijft gekoppeld en wat al is opgehaald, blijft bewaard.
- Als je dat Gmail-account ontkoppelt, stopt ook Google Docs. Je krijgt daar bericht van voordat je bevestigt.
- Een bestand dat Google niet kan exporteren omdat het te groot is, wordt overgeslagen totdat het verandert.

Hij leest ook een Google Sheet- of Slides-bestand dat in een to-do is gelinkt of in de chat ervan is geplakt, als die Google-login al toegang heeft tot Drive, Sheets of Slides. Hij vraagt Google nooit om meer toegang en wijzigt de bestanden daar niet. Als Google weigert, schakel je de Google Sheets- of Slides-API in bij het eigen Google-project van die login.

## Mensen en projecten

Op de pagina van een persoon, organisatie of project staat een lijst met **Documenten**, met de nieuwste bovenaan. Elk document opent in de bijbehorende app. Een bijlage opent het bericht waarin die is binnengekomen. Een notitie zonder link opent hier.

Documenten uit je berichten, zonder extra toegang:

- Links naar Google Docs, Sheets, Slides en Drive-bestanden, OneDrive- en SharePoint-bestanden en pagina's in Notion, Figma en Dropbox, in e-mails, chats en meetinguitnodigingen.
- Bestanden die aan een bericht zijn toegevoegd: pdf-, Word-, Excel- en PowerPoint-bestanden en dergelijke. Afbeeldingen en logo's staan niet in de lijst.
- Bestanden die met je zijn gedeeld via de eigen e-mails van Google of Microsoft, onder de persoon die ze heeft gedeeld.

Een document hoort bij iemand als diegene het naar je heeft gestuurd, of als jij het naar diegene en maximaal vier anderen hebt gestuurd. In Cc staan telt niet mee. Nieuwsbrieven, automatische e-mails en e-mails aan meer dan 20 personen tellen ook niet mee. Bestanden van een meeting horen bij de organisator en bij de deelnemers als er maximaal vijf zijn.

Elk document staat er maar één keer, met wie het als laatste heeft gedeeld en wanneer. Staat in je berichten niet hoe het heet, dan zie je waar het is verstuurd, bijvoorbeeld **In: Q1 renewal**. Heeft het ook geen onderwerp, dan staat het niet in de lijst.

Documenten die je Machine bewaart, zoals je Word-bestanden, gekozen Google Docs, [Notion](notion.md)-pagina's en [Obsidian](obsidian.md)-notities:

- Staan op de pagina van de persoon die het document bezit of het als laatste heeft bewerkt, en op de pagina van diens organisatie.
- Staan op de pagina van degene over wie het document gaat: de titel of map noemt die persoon, of de tekst verwijst herhaaldelijk naar die persoon. Alleen een voornaam is niet genoeg. Als twee mensen dezelfde naam hebben en het document niet vermeldt om wie het gaat, staat het op geen van beide pagina's.
- Staan op de pagina van een project als berichten over dat project naar het Google-document linken, of als het document naar het project is vernoemd of erover gaat.
- Kunnen ook zonder de naam van het project op de projectpagina staan, zodra dit is ingeschakeld voor je Machine: een document dat nauw aansluit bij de berichten over het project en iemand ervan noemt, of dat bij een document past dat er al staat, bijvoorbeeld omdat het in dezelfde map staat. Er staat waarom het daar is opgenomen. Met **Weghalen** verwijder je het definitief. Zo wordt niet alles gevonden: veel documenten blijven buiten de lijst, vooral documenten waarin niemand van het project wordt genoemd.

Hiervoor wordt geen AI gebruikt en het kost niets extra. Na een update worden je oudere berichten en notities stukje bij beetje gelezen. Daardoor kan het een paar uur duren voordat een pagina volledig is.

Voorbereidingen voor een to-do gebruiken de bewaarde documenten van de mensen die erbij horen of die ze hebben bewerkt, en de documenten van het project.

Alleen documenten die je zelf kunt openen, staan in de lijst. Een Persoonlijk document of notitie verschijnt nooit op een Werk-pagina, en een Werk-document nooit op een Persoonlijk-pagina. Documenten worden niet toegevoegd aan de Graph van je team en een gekoppelde AI krijgt deze lijst niet.

## Werk of Persoonlijk

Net als bij e-mail volgt een document het label Werk of Persoonlijk van de koppeling. Werkdocumenten kunnen volgens je [deelregels](sharing-rules.md) in de Graph van je team terechtkomen. Persoonlijke documenten nooit.

## Ontkoppelen

Open **Koppelingen**, kies Microsoft OneDrive of Google Docs, daarna **Details** en **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft bewaard. Open op een gehoste Machine **Verwijderen ↗** om de bijbehorende rij op je installatiepagina te openen. Druk daar op **Verwijderen**.
