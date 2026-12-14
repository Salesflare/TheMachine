---
title: Microsoft OneDrive
area: connections
summary: Reacties, vermeldingen en bijgehouden wijzigingen in je Word-bestanden in OneDrive. Nieuwe documenten en wijzigingen wachten op je OK.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 5f45b6d995af478e
---
## Wat hij leest

**Microsoft OneDrive** leest je Word-bestanden in OneDrive, op een gehoste Machine en op je eigen computer. Outlook hoeft niet gekoppeld te zijn. Zie hieronder voor Google Docs. Hij haalt het volgende op:

- Reacties en antwoorden op je Word-bestanden, en reacties waarin je wordt genoemd.
- Bijgehouden wijzigingen in je Word-bestanden.
- De tekst van de Word-bestanden in je eigen OneDrive, opgeslagen als kennis (zie hieronder).

De eerste synchronisatie haalt 7 dagen terug. Elk item is gekoppeld aan de personen en projecten in je [Graph](graph.md). Een reactie waarvoor jij aan de beurt bent, wordt een to-do.

## Wat hij bewaart

Je Machine bewaart de tekst van je documenten, zodat hij weet wat erin staat wanneer hij aan een to-do werkt. Je hoeft niets in te schakelen.

- Van Microsoft OneDrive: de Word-bestanden, pdf's en tekst-, Markdown- en CSV-bestanden in je eigen OneDrive.
- Van Google Docs: de documenten die je voor je Machine hebt geselecteerd en de documenten die hij heeft gemaakt. De rest van je Drive ziet hij niet. Als hij toegang heeft tot je hele Drive, bewaart hij ook je Sheets (het eerste tabblad) en Slides.

Hij houdt ze actueel: een wijziging wordt opgehaald zodra het document ongeveer 15 minuten niet is gewijzigd. Na de eerste synchronisatie haalt hij ook oudere documenten op, een paar tegelijk.

Van een lang document bewaart hij alles, verdeeld in delen, en hij weet waar elk deel staat: de kop, de pagina van een pdf of de cellen van een spreadsheet. Bij een vraag, het werk aan een to-do en een gekoppelde AI met **Berichten** ingeschakeld, geeft hij het relevante deel, niet alleen het begin.

Je kunt ze vinden met Zoeken. Bij het werk aan een to-do worden alleen documenten uit het eigen gebied gebruikt: Werk of Persoonlijk. Een document wordt nooit vanzelf een to-do.

Als een document wordt verwijderd, naar de prullenbak wordt verplaatst, niet langer met je wordt gedeeld of uit je OneDrive wordt verplaatst, verdwijnen de tekst en reacties van je Machine. Als een controle van je Google-login mislukt, wordt een opgeslagen kopie niet verwijderd.

Bestanden die anderen met je delen in OneDrive, bestanden op gedeelde drives, gescande pdf's en andere soorten bestanden worden niet bewaard. Je Machine leest ze alleen wanneer een to-do ze nodig heeft.

## Bestanden die anderen met je delen

Microsoft stopt in november 2026 met het weergeven van deze bestanden. Gedeelde bestanden en vermeldingen in bestanden van anderen komen dan alleen via e-mails van Microsoft zelf bij je Machine terecht. Koppel ook [Outlook](microsoft.md) en laat die e-mails staan. Een to-do die hieruit voortkomt, opent de e-mail. De knop daarin opent het bestand. Een gedeeld bestand of een vermelding zonder e-mail wordt niet gezien.

## Wat hij kan doen

Als een to-do de tekst van een document nodig heeft, leest je Machine dat document, alleen zolang hij aan die to-do werkt. Hij kan Word-, pdf- en tekstbestanden lezen.

Hij zoekt ook naar allerlei soorten bestanden in je eigen OneDrive en geeft je de link. Hij zoekt niet in SharePoint-sites of in bestanden die met je zijn gedeeld. De tekst van een gescande pdf kan hij niet lezen.

Hij kan een conceptreactie op een reactie maken. In Word kun je niet van buitenaf antwoorden plaatsen, dus kopieer je het concept naar Word.

Hij accepteert nooit een suggestie, lost nooit een reactie op, deelt nooit een bestand en wijzigt nooit een document zonder je OK.

Wil je hem alleen dingen laten doen, schakel dan **Reacties en gedeelde berichten lezen** uit onder **Details**. Hij vindt en leest dan alleen de bestanden die je to-do's nodig hebben en maakt nieuwe bestanden.

## Documenten maken en bewerken

Je Machine kan een nieuw document maken of een document aanpassen waar een to-do over gaat:

- Een nieuw document dat hij meteen maakt wanneer de to-do of een skill daarom vraagt. Het is privé en staat in je eigen OneDrive of Google Drive. De to-do toont **Open het document**. Delen of de link versturen wacht op je OK.
- Een wijziging in een bestaand document bereidt hij alleen voor. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te zien en druk daarna op **Opslaan**. Een wijziging waar je in de chat van de to-do om vraagt, voert hij meteen uit.
- Hij schrijft alleen in het document zoals jij het hebt bekeken. Als iemand het intussen heeft gewijzigd, wordt er niets opgeslagen en laat de to-do dat weten. Vraag om een nieuw concept.
- In Talk leest hij de hele wijziging hardop voor en wacht hij op een duidelijk ja.
- Als Microsoft of Google het maken van een document weigert, vertelt de to-do waarom en toont hij **Nakijken en maken**, zodat je het opnieuw kunt proberen.

Hij kan tekst vervangen en tekst, alinea's en koppen toevoegen. In Google Docs kan hij ook de opmaak aanpassen: vet, cursief, onderstrepen, links, koppen, lijsten met opsommingstekens en genummerde lijsten, een pagina-einde en witruimte na alinea's. Een nieuw Google-document krijgt die witruimte automatisch. **Wijzigingen nakijken** toont elke wijziging.

Wanneer hij tekst schrijft voor de pagina van iemand anders, zoals een item in diens lijst of een artikel, leest hij eerst de bestaande items en houdt hij rekening met hun koppen, onderdelen, lengte en toon. Hij kan geen tabellen maken. Afbeeldingen, bijgehouden wijzigingen en velden blijven zoals ze zijn.

Het document van een Werk-to-do komt in het account van dat bedrijf terecht, nooit in een persoonlijk account. Op je eigen computer kan een Google-account dat voor Gmail is gekoppeld en toegang heeft tot Drive ook nieuwe Google-documenten maken. Als geen account geschikt is, vertelt de to-do wat je voor Werk moet koppelen: Microsoft OneDrive of Google Docs, als je Machine dat kan gebruiken.

Als het document niet de laatste stap is, bijvoorbeeld bij een antwoord met de link ernaar, blijft de to-do open en maakt hij een concept van die stap, dat op je OK wacht.

Bewerken is inbegrepen wanneer je koppelt. Bij een oudere koppeling waarmee je alleen kunt lezen, staat **Bewerken toestaan** in **Koppelingen**. Druk erop en geef toestemming.

## Waar hij om vraagt

Microsoft vraagt één keer toestemming om je bestanden te lezen en te wijzigen, ook bestanden die met je zijn gedeeld. Elke wijziging wacht nog steeds op je OK bij de bijbehorende to-do. De toegang tot je e-mail en agenda verandert niet.

Als je die toestemming later intrekt, toont Microsoft OneDrive **Wacht op je OK om documenten te lezen** in **Koppelingen**.

## Koppelen

Op een gehoste Machine of op je eigen computer die aan je account is gekoppeld:

- Open **Koppelingen**, daarna **Documenten en bestanden**, en kies **Microsoft OneDrive**.
- Druk op **Inloggen met Microsoft** en geef toestemming om je bestanden te lezen en te bewerken.

Als Microsoft geen toestemming geeft om te lezen, wordt de koppeling niet toegevoegd. Als je op **Bewerken toestaan** drukt en Microsoft geen toestemming geeft om te bewerken, laat hij dat weten.

## Google Docs

Open op een gehoste Machine **Koppelingen**, daarna **Documenten en bestanden**, en kies **Google Docs**. Google vraagt je toestemming om de documenten die je aanwijst te bekijken en te bewerken, en nieuwe documenten te maken. Gmail hoeft niet gekoppeld te zijn en je Gmail-toegang verandert niet.

Daarna doet je Machine het volgende:

- Hij leest een Google-document waarnaar in berichten van een to-do wordt gelinkt of dat in de chat ervan is geplakt, alleen zolang hij aan die to-do werkt.
- Hij bereidt wijzigingen in dat document voor. Elke wijziging wacht op je OK, zoals hierboven beschreven.
- Hij maakt nieuwe privédocumenten in je Google Drive.

Als er in het gebied van een to-do meer dan één Google Docs-koppeling is, leest en wijzigt hij een bestand via een koppeling die het kan openen en wijzigen.

Hij bewaart de tekst van de documenten die je voor hem hebt geselecteerd en de documenten die hij heeft gemaakt, zoals hierboven beschreven. De rest van je Drive doorzoekt hij niet. Reacties, gedeelde bestanden en suggesties ziet hij alleen in documenten die hij zelf heeft gemaakt. Daarvoor zou hij toegang tot je hele Drive nodig hebben, maar daar vraagt hij niet om.

## Google Sheets en Slides

Als Google Docs onder **Koppelingen** **Toegang geven tot Sheets en Slides** toont, druk erop en geef voor beide toestemming. Google vraagt toestemming om je Machine toegang te geven tot je Sheets- en Slides-bestanden. Hij kan ze niet wijzigen.

Daarna leest je Machine ook een Google Sheet- of Slides-bestand waarnaar in berichten van een to-do wordt gelinkt of dat in de chat ervan is geplakt, alleen zolang hij aan die to-do werkt:

- Uit een Sheet leest hij eerst het gekoppelde tabblad of de gekoppelde cellen en daarna de andere tabbladen, tot maximaal 2.000 cellen. Een formule wordt weergegeven als de bijbehorende waarde. Verborgen tabbladen leest hij alleen als ernaar wordt gelinkt of erom wordt gevraagd.
- Uit Slides leest hij de tekst en de sprekersnotities, in volgorde. Afbeeldingen en grafieken leest hij niet.

### Sheets en Slides bewerken

Zodra je Machine ze kan lezen, kan hij ook een Sheet- of Slides-bestand wijzigen waarnaar in een to-do wordt gelinkt of dat in de chat ervan is geplakt. Dat werkt net als bij het wijzigen van een document: hij bereidt de wijziging alleen voor, **Wijzigingen nakijken** toont die en er wordt niets opgeslagen tot je op **Opslaan** drukt.

Google staat hem alleen toe de bestanden te wijzigen die je voor hem selecteert. De eerste keer toont de to-do **Toegang geven**. Druk erop, selecteer het bestand in het venster van Google, ga daarna terug en druk op **Opslaan**. Dit hoeft maar één keer per bestand.

- In een Sheet: nieuwe celwaarden in een tabblad, rijen onder de laatste rij of een nieuw tabblad. Voor elke cel zie je de oude en nieuwe waarde. Waarden worden als tekst ingevoerd. Een formule wordt alleen als formule ingevoerd als de to-do dat aangeeft.
- In Slides: tekst op één slide vervangen, met de oude en nieuwe tekst, of een nieuwe slide met een titel en tekst.
- Hij schrijft alleen in het bestand zoals jij het hebt bekeken. Als iemand intussen die cellen of slides heeft gewijzigd, wordt er niets opgeslagen en laat de to-do dat weten.

Opmaak, grafieken, afbeeldingen en Excel- of PowerPoint-bestanden blijven zoals ze zijn.

Vraag in de chat naar het tabblad, de cellen of de slides die je bedoelt als het om een groot bestand gaat. Als een bestand privé is voor iemand anders, verwijderd is of een Excel- of PowerPoint-bestand is, laat de to-do dat weten. Een Google Drive-link werkt op dezelfde manier als die naar een Google-document, Sheet of Slides-bestand verwijst.

## Google Docs op je eigen computer

Op je eigen computer kan je Machine een nieuw Google-document maken in een Gmail-account waarop je bent ingelogd en dat al toegang heeft tot Drive. Hij leest je andere Google-documenten en de reacties daarop niet. **Documenten en bestanden** toont Google Docs voor dat account. Hij kan ook een document wijzigen dat hij daar voor een to-do heeft gemaakt.

Hij leest ook een Google Sheet- of Slides-bestand waarnaar in een to-do wordt gelinkt of dat in de chat ervan is geplakt, als je Google-login al toegang heeft tot Drive, Sheets of Slides. Hij vraagt Google nooit om meer toegang en wijzigt die bestanden daar niet. Als Google geen toegang geeft, schakel dan de Google Sheets- of Slides-API in binnen het eigen Google-project van die login.

## Personen en projecten

Bij elk document dat hij bewaart, zie je ook waar het bij hoort:

- Op de pagina van de eigenaar of de persoon die het als laatste heeft bewerkt, en op de pagina van diens organisatie. Je Machine haalt die namen uit het bestand zelf, nooit uit de lijst met mensen met wie het is gedeeld.
- Op de pagina van een project als berichten daarin naar het Google-document linken, of als de titel van het document de projectnaam is. Word-bestanden worden alleen op basis van hun titel aan een project gekoppeld.
- In de voorbereiding van een to-do als die over die personen of dat project gaat.

Op de pagina van een item staan ze onder **Documenten**, met de meest recente wijziging bovenaan. Elk item opent in Google Docs of Word.

Een Persoonlijk document wordt nooit weergegeven op een Werk-pagina en komt nooit bij een Werk-to-do terecht. Een Werk-document wordt nooit weergegeven op een Persoonlijke pagina. Documenten komen niet in de Graph van je team.

## Werk of persoonlijk

Hij volgt het Werk- of Persoonlijk-label van de koppeling, net als e-mail. Werkdocumenten kunnen volgens je [deelregels](sharing-rules.md) in de Graph van je team terechtkomen. Persoonlijke documenten nooit.

## Ontkoppelen

Open **Koppelingen**, daarna Microsoft OneDrive of Google Docs, **Details** en **Ontkoppelen**. Hij stopt met lezen. Wat hij al heeft opgehaald, blijft bewaard. Op een gehoste Machine opent **Ontkoppelen ↗** je installatiepagina, waar je login staat.
