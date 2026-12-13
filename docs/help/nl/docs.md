---
title: Microsoft OneDrive
area: connections
summary: Reacties, vermeldingen en bijgehouden wijzigingen in je Word-bestanden in OneDrive. Nieuwe documenten en wijzigingen wachten op je OK.
covers: connector:docs
code: connectors/docs.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 21ac52a617660d7b
---
## Wat er wordt gelezen

**Microsoft OneDrive** leest je Word-bestanden in OneDrive, op een gehoste Machine en op je eigen computer. Outlook hoeft niet gekoppeld te zijn. Meer over Google Docs lees je verderop. De koppeling haalt het volgende op:

- Reacties en antwoorden op je Word-bestanden, en reacties waarin je wordt vermeld.
- Bijgehouden wijzigingen in je Word-bestanden.
- De tekst van de Word-bestanden in je eigen OneDrive, die als kennis wordt bewaard (zie hieronder).

De eerste synchronisatie haalt gegevens van de afgelopen 7 dagen op. Elk item is gekoppeld aan de mensen en projecten in je [Graph](graph.md). Een reactie die je aandacht nodig heeft, wordt een to-do.

## Wat er wordt bewaard

Je Machine bewaart de tekst van je documenten, zodat hij weet wat erin staat wanneer hij aan een to-do werkt. Je hoeft niets in te schakelen.

- Uit Microsoft OneDrive: de Word-bestanden in je eigen OneDrive.
- Uit Google Docs: de documenten die je voor je Machine hebt gekozen en de documenten die hij heeft gemaakt. De rest van je Drive kan hij niet zien.

De documenten blijven actueel: een wijziging wordt opgehaald zodra een document ongeveer 15 minuten niet is gewijzigd. Na de eerste synchronisatie worden oudere documenten ook opgehaald, een paar tegelijk.

Je vindt ze via Zoeken. Voor een to-do gebruikt je Machine alleen documenten uit het eigen gedeelte, Werk of Privé. Een document wordt nooit vanzelf een to-do.

Als een document wordt verwijderd, naar de prullenbak wordt verplaatst, niet meer met je wordt gedeeld of uit je OneDrive wordt verplaatst, verwijdert je Machine de tekst en reacties.

Word-bestanden die anderen met je delen, documenten op gedeelde drives, Sheets, Slides en pdf's worden niet bewaard. Je Machine leest ze alleen wanneer een to-do ze nodig heeft.

## Bestanden die anderen met je delen

Microsoft stopt in november 2026 met het weergeven van deze bestanden. Gedeelde bestanden en vermeldingen in bestanden van anderen komen dan alleen nog via e-mails van Microsoft bij je Machine terecht. Koppel ook [Outlook](microsoft.md) en laat die e-mails staan. Een to-do die uit zo'n e-mail komt, opent de e-mail. Met de knop daarin open je het bestand. Een gedeeld bestand of vermelding zonder e-mail wordt niet gezien.

## Wat je Machine kan doen

Wanneer een to-do de tekst van een document nodig heeft, leest je Machine dat document alleen terwijl hij aan die to-do werkt. Hij kan Word-, pdf- en tekstbestanden lezen.

Hij zoekt ook naar bestanden van elk type in je eigen OneDrive en geeft je de link. Hij zoekt niet in SharePoint-sites of bestanden die met je zijn gedeeld. De tekst in een gescande pdf kan hij niet lezen.

Hij kan een conceptantwoord op een reactie maken. Word kan geen antwoorden van buitenaf plaatsen, dus kopieer je het concept naar Word.

Hij accepteert nooit een suggestie, lost nooit een reactie op, deelt nooit een bestand en wijzigt nooit een document zonder je OK.

Wil je de koppeling alleen gebruiken om dingen te doen, schakel dan **Reacties en gedeelde berichten lezen** uit onder **Details**. Je Machine zoekt en leest dan alleen de bestanden die je to-do's nodig hebben en maakt nieuwe bestanden.

## Documenten maken en bewerken

Je Machine kan een nieuw document maken of een document wijzigen waar een to-do over gaat:

- Een nieuw document maakt hij meteen wanneer een to-do of skill daarom vraagt. Het document is privé en staat in je eigen OneDrive of Google Drive. De to-do toont **Open het document**. Het document delen of de link versturen wacht op je OK.
- Een wijziging aan een bestaand document bereidt hij alleen voor. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te bekijken en druk daarna op **Opslaan**. Een wijziging waar je in de chat van de to-do om vraagt, voert hij meteen door.
- Hij schrijft alleen in het document zoals jij het hebt gezien. Heeft iemand het ondertussen gewijzigd, dan wordt er niets geschreven en vertelt de to-do dat. Vraag om een nieuw concept.
- In Talk leest hij de hele wijziging hardop voor en wacht hij op een duidelijk ja.
- Als Microsoft of Google het maken van een document weigert, legt de to-do uit waarom en toont hij **Nakijken en maken**, zodat je het opnieuw kunt proberen.

Hij kan tekst vervangen en tekst, alinea's en koppen toevoegen. In Google Docs kan hij ook de opmaak aanpassen: vet, cursief, onderstrepen, links, koppen, lijsten met opsommingstekens en genummerde lijsten, een pagina-einde en ruimte na alinea's. Een nieuw Google-document krijgt die ruimte automatisch. **Wijzigingen nakijken** toont elke wijziging.

Schrijft hij tekst voor de pagina van iemand anders, bijvoorbeeld een item in diens lijst of artikel, dan leest hij eerst de bestaande items en houdt hij dezelfde koppen, onderdelen, lengte en toon aan. Hij kan geen tabellen maken. Afbeeldingen, bijgehouden wijzigingen en velden blijven zoals ze zijn.

Een document bij een Werk-to-do komt in het account van dat bedrijf terecht, nooit in een persoonlijk account. Op je eigen computer kan een Google-account dat voor Gmail is gekoppeld en toegang tot Drive heeft ook nieuwe Google Docs maken. Past geen account, dan vertelt de to-do wat je voor Werk moet koppelen: Microsoft OneDrive, of Google Docs als je Machine dat kan gebruiken.

Als het document niet de laatste stap is, bijvoorbeeld bij een antwoord met een link ernaartoe, blijft de to-do open en maakt je Machine die stap als concept voor je OK.

Bewerken is inbegrepen wanneer je de koppeling maakt. Bij een oudere koppeling die alleen kan lezen, staat **Bewerken toestaan** onder **Koppelingen**. Druk er één keer op en accepteer.

## Waar je toestemming voor geeft

Microsoft vraagt één keer om je OK om je bestanden te lezen en te wijzigen, ook bestanden die met je zijn gedeeld. Elke wijziging wacht nog steeds op je OK bij de bijbehorende to-do. De toegang tot je e-mail en agenda verandert niet.

Als je die toestemming later intrekt, staat er bij Microsoft OneDrive onder **Koppelingen**: **Wacht op je OK om documenten te lezen**.

## Koppelen

Op een gehoste Machine of op je eigen computer die aan je account is gekoppeld:

- Open **Koppelingen**, daarna **Documenten en bestanden**, en kies **Microsoft OneDrive**.
- Druk op **Inloggen met Microsoft** en geef toestemming om je bestanden te lezen en te bewerken.

Als Microsoft lezen niet toestaat, wordt de koppeling niet toegevoegd. Als je op **Bewerken toestaan** drukt en Microsoft bewerken niet toestaat, krijg je dat te zien.

## Google Docs

Open op een gehoste Machine **Koppelingen**, daarna **Documenten en bestanden**, en kies **Google Docs**. Google vraagt je toestemming om de documenten aan te passen die je aanwijst, en om nieuwe documenten te maken. Gmail hoeft niet gekoppeld te zijn en je Gmail-toegang verandert niet.

Daarna kan je Machine:

- Een Google-document lezen dat aan berichten van een to-do is gekoppeld of in de chat ervan is geplakt, maar alleen terwijl hij aan die to-do werkt.
- Wijzigingen aan dat document voorbereiden. Elke wijziging wacht op je OK, zoals hierboven beschreven.
- Nieuwe privédocumenten maken in je Google Drive.

Zijn er meerdere Google Docs-koppelingen in het gedeelte van een to-do, dan leest en wijzigt je Machine een bestand via een koppeling die het kan openen en wijzigen.

Je Machine bewaart de tekst van de documenten die je voor hem hebt gekozen en de documenten die hij heeft gemaakt, zoals hierboven beschreven. De rest van je Drive doorzoekt hij niet. Reacties, gedeelde bestanden en suggesties ziet hij alleen bij documenten die hij zelf heeft gemaakt. Voor meer toegang zou hij toegang tot je hele Drive nodig hebben, maar daar vraagt hij niet om.

## Google Sheets en Slides

Staat bij Google Docs onder **Koppelingen** de optie **Toegang geven tot Sheets en Slides**, druk daar dan op en geef voor beide toestemming. Google vraagt of je Machine je Sheets- en Slides-bestanden mag bekijken. Hij kan ze niet wijzigen.

Daarna leest je Machine ook een Google Sheet- of Slides-bestand dat aan berichten van een to-do is gekoppeld of in de chat ervan is geplakt, maar alleen terwijl hij aan die to-do werkt:

- Uit een sheet leest hij eerst het gekoppelde tabblad of de gekoppelde cellen, daarna de andere tabbladen, tot maximaal 2.000 cellen. Een formule wordt weergegeven als de uitkomst. Verborgen tabbladen leest hij alleen als ernaar wordt verwezen of om wordt gevraagd.
- Uit slides leest hij de tekst en sprekersnotities, in volgorde. Afbeeldingen en grafieken leest hij niet.

### Sheets en Slides bewerken

Zodra je Machine ze kan lezen, kan hij ook een Sheet- of Slides-bestand wijzigen dat aan een to-do is gekoppeld of in de chat ervan is geplakt. Dat werkt hetzelfde als bij een document: hij bereidt de wijziging alleen voor, **Wijzigingen nakijken** toont die en er wordt niets opgeslagen totdat je op **Opslaan** drukt.

Google staat toe dat je Machine alleen bestanden wijzigt die je voor hem kiest. De eerste keer toont de to-do **Toegang geven**. Druk erop, kies het bestand in het venster van Google, ga terug en druk op **Opslaan**. Dit moet je één keer per bestand doen.

- In een sheet: nieuwe celwaarden op een tabblad, rijen onder de laatste rij of een nieuw tabblad. Voor elke cel zie je de oude en nieuwe waarde. Waarden worden als tekst ingevoerd. Een formule wordt alleen als formule ingevoerd als dat in de to-do staat.
- In slides: tekst op één slide vervangen, met de oude en nieuwe tekst, of een nieuwe slide met een titel en tekst.
- Je Machine schrijft alleen in het bestand zoals jij het hebt gezien. Heeft iemand ondertussen de betreffende cellen of slides gewijzigd, dan wordt er niets geschreven en vertelt de to-do dat.

De opmaak, grafieken, afbeeldingen en Excel- of PowerPoint-bestanden blijven zoals ze zijn.

Gaat het om een groot bestand, vraag dan in de chat naar het tabblad, de cellen of de slides die je bedoelt. Is een bestand privé voor iemand anders, verwijderd of een Excel- of PowerPoint-bestand, dan vertelt de to-do dat. Een Google Drive-link werkt op dezelfde manier als het om een Google-document, Sheet of Slides-bestand gaat.

## Google Docs op je eigen computer

Op je eigen computer kan je Machine een nieuw Google-document maken in een Gmail-account dat daar is ingelogd en al toegang tot Drive heeft. Hij leest je andere Google Docs of de reacties daarop niet. Onder **Documenten en bestanden** staat de koppeling als Google Docs, voor dat account. Hij kan daar ook een document wijzigen dat hij voor een to-do heeft gemaakt.

Je Machine leest ook een Google Sheet- of Slides-bestand dat aan een to-do is gekoppeld of in de chat ervan is geplakt, als die Google-login al toegang heeft tot Drive, Sheets of Slides. Hij vraagt Google nooit om meer toegang en wijzigt die bestanden daar niet. Als Google de toegang weigert, schakel je de Google Sheets- of Slides-API in bij het eigen Google-project van die login.

## Werk of privé

Je Machine volgt het label Werk of Privé van de koppeling, net als bij e-mail. Werkdocumenten kunnen volgens je [deelregels](sharing-rules.md) in de Graph van je team terechtkomen. Privédocumenten nooit.

## Ontkoppelen

Open **Koppelingen**, kies Microsoft OneDrive of Google Docs, open **Details** en druk op **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft opgehaald, blijft bewaard. Op een gehoste Machine opent **Ontkoppelen ↗** je installatiepagina, waar de login wordt bewaard.
