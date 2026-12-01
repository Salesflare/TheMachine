---
title: Microsoft OneDrive
area: connections
summary: Opmerkingen, vermeldingen en bijgehouden wijzigingen in je Word-bestanden op OneDrive. Nieuwe documenten en wijzigingen wachten op je OK.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 0ecdab9852476639
---
## Wat het leest

**Microsoft OneDrive** leest je Word-bestanden in OneDrive, op een gehoste Machine en op je eigen computer. Outlook hoeft niet gekoppeld te zijn. Meer over Google Docs lees je hieronder. Het brengt binnen:

- Opmerkingen en antwoorden op je Word-bestanden, en opmerkingen waarin iemand je vermeldt.
- Bijgehouden wijzigingen in je Word-bestanden.

De eerste synchronisatie gaat 7 dagen terug. Elk item linkt naar de mensen en projecten in je [Graph](graph.md). Een opmerking waarvoor jij iets moet doen, wordt een to-do.

## Bestanden die anderen met je delen

Microsoft toont deze bestanden vanaf november 2026 niet meer in de lijst. Gedeelde bestanden en vermeldingen in bestanden van anderen komen dan alleen als e-mails van Microsoft binnen op je Machine. Koppel ook [Outlook](microsoft.md) en laat die e-mails aanstaan. Een to-do uit zo'n e-mail opent de e-mail; de knop daarin opent het bestand. Een bestand dat is gedeeld of een vermelding zonder e-mail wordt niet gezien.

## Wat het kan doen

Als een to-do de tekst van een document nodig heeft, leest je Machine dat document. Alleen terwijl hij aan die to-do werkt. Hij kan Word-, PDF- en tekstbestanden lezen.

Hij zoekt ook naar bestanden van elk type in je eigen OneDrive en geeft je de link. Hij doorzoekt geen SharePoint-sites of bestanden die met je zijn gedeeld. Hij kan de tekst in een gescande PDF niet lezen.

Hij kan een antwoord op een opmerking opstellen. Word kan geen antwoorden van buitenaf plaatsen, dus kopieer je het concept naar Word.

Hij accepteert nooit een suggestie, lost nooit een opmerking op, deelt nooit een bestand en wijzigt nooit een document zonder je OK.

Als je hem alleen dingen wilt laten doen, zet je **Brengt signalen binnen** uit onder **Details**. Hij zoekt en leest dan alleen bestanden die je to-do's nodig hebben en maakt nieuwe bestanden.

## Documenten maken en bewerken

Je Machine kan een nieuw document schrijven of een document wijzigen waar een to-do over gaat:

- Een nieuw document dat hij meteen maakt als de to-do of een skill daarom vraagt. Het is privé en staat in je eigen OneDrive of Google Drive. De to-do toont **Open het document**. Het delen van het document of versturen van de link wacht op je OK.
- Een wijziging aan een bestaand document bereidt hij alleen voor. Druk op **Wijzigingen nakijken** om elke alinea voor en na de wijziging te zien, en daarna op **Opslaan**. Een wijziging waar je in de chat van de to-do om vraagt, voert hij meteen uit.
- Hij schrijft alleen in het document zoals jij het hebt gezien. Als iemand het intussen heeft gewijzigd, schrijft hij niets en laat de to-do dat weten. Vraag om een nieuw concept.
- In Talk leest hij de hele wijziging hardop voor en wacht hij op een duidelijk ja.
- Als Microsoft of Google het maken van een document weigert, legt de to-do uit waarom en toont hij **Nakijken en maken** om het opnieuw te proberen.

Hij kan tekst vervangen en tekst, alinea's en koppen toevoegen. In Google Docs kan hij ook opmaak toevoegen: vet, cursief, onderstrepen, links, koppen, lijsten met opsommingstekens en genummerde lijsten, een pagina-einde en ruimte na alinea's. Een nieuw Google-document krijgt die ruimte automatisch. **Wijzigingen nakijken** toont elke wijziging.

Als hij tekst schrijft voor de pagina van iemand anders, bijvoorbeeld een item in diens lijst of artikel, leest hij eerst de bestaande items en houdt hij dezelfde koppen, onderdelen, lengte en toon aan. Hij kan geen tabellen maken. Afbeeldingen, bijgehouden wijzigingen en velden blijven ongewijzigd.

Het document bij een Werk-to-do gaat naar de account van dat bedrijf, nooit naar een persoonlijke account. Op je eigen computer kan een Google-account dat voor Gmail is gekoppeld en toegang tot Drive heeft ook nieuwe Google Docs maken. Als geen account geschikt is, vertelt de to-do wat je voor Werk moet koppelen: Microsoft OneDrive of Google Docs, als je Machine dat kan gebruiken.

Als het document niet de laatste stap is, bijvoorbeeld bij een antwoord met de link ernaar, blijft de to-do open en stelt hij die stap op ter goedkeuring.

Bewerken is inbegrepen wanneer je koppelt. Bij een oudere koppeling waarmee je alleen kunt lezen, staat **Bewerken toestaan** onder **Koppelingen**. Druk er één keer op en accepteer.

## Waar het toestemming voor vraagt

Microsoft vraagt één keer om je OK om je bestanden te lezen en te wijzigen, ook bestanden die met je zijn gedeeld. Elke wijziging wacht nog steeds op je OK bij de bijbehorende to-do. Je toegang tot e-mail en agenda verandert niet.

Als je die toestemming later intrekt, toont Microsoft OneDrive **Wacht op je OK om documenten te lezen** onder **Koppelingen**.

## Koppelen

Op een gehoste Machine of op je eigen computer die aan je account is gekoppeld:

- Open **Koppelingen**, daarna **Documenten en bestanden**, en kies **Microsoft OneDrive**.
- Druk op **Inloggen met Microsoft** en geef toestemming om je bestanden te lezen en te bewerken.

Als Microsoft lezen niet toestaat, wordt de koppeling niet toegevoegd. Als je op **Bewerken toestaan** drukt en Microsoft bewerken niet toestaat, laat hij dat weten.

## Google Docs

Open op een gehoste Machine **Koppelingen**, daarna **Documenten en bestanden**, en kies **Google Docs**. Google vraagt of je Machine de documenten waar je naar verwijst mag bekijken en bewerken, en nieuwe documenten mag maken. Gmail hoeft niet gekoppeld te zijn en je toegang tot Gmail verandert niet.

Je Machine:

- Leest een Google-document dat is gelinkt in berichten van een to-do of in de chat ervan is geplakt, alleen terwijl hij aan die to-do werkt.
- Bereidt wijzigingen aan dat document voor. Elke wijziging wacht op je OK, zoals hierboven beschreven.
- Maakt nieuwe privédocumenten in je Google Drive.

Als er in het gebied van een to-do meerdere Google Docs-koppelingen zijn, leest en wijzigt hij een bestand via een koppeling waarmee hij het kan openen en mogelijk wijzigen.

Hij doorzoekt je Drive niet. Hij ziet opmerkingen, gedeelde bestanden en suggesties alleen bij documenten die hij zelf heeft gemaakt. Voor meer toegang zou hij toegang tot je hele Drive nodig hebben, en daar vraagt hij niet om.

## Google Sheets en Slides

Als Google Docs onder **Koppelingen** **Toegang geven tot Sheets en Slides** toont, druk je erop en geef je voor beide toestemming. Google vraagt of je Machine je Sheets- en Slides-bestanden mag bekijken. Hij kan ze niet wijzigen.

Daarna leest je Machine ook een Google Sheet- of Slides-bestand dat is gelinkt in berichten van een to-do of in de chat ervan is geplakt, alleen terwijl hij aan die to-do werkt:

- In een spreadsheet leest hij eerst het gekoppelde tabblad of de gekoppelde cellen, daarna de andere tabbladen, tot maximaal 2.000 cellen. Een formule wordt als de uitkomst weergegeven. Verborgen tabbladen worden alleen gelezen als ernaar wordt gelinkt of om wordt gevraagd.
- In presentaties leest hij de tekst en sprekersnotities op volgorde. Afbeeldingen en grafieken worden niet gelezen.

### Sheets en Slides bewerken

Nadat je Machine ze heeft gelezen, kan Google Docs ook **Bewerkingen in Sheets en Slides toestaan** tonen. Druk erop en geef voor beide toestemming. Je Machine kan dan een Sheet- of Slides-bestand wijzigen dat aan een to-do is gelinkt of in de chat ervan is geplakt. Net als bij documenten bereidt hij de wijziging alleen voor. **Wijzigingen nakijken** toont de wijziging en er wordt niets opgeslagen totdat je op **Opslaan** drukt.

- In een spreadsheet: nieuwe celwaarden in een tabblad, rijen onder de laatste rij of een nieuw tabblad. Elke cel toont de oude en nieuwe waarde. Waarden worden als tekst ingevoerd. Een formule wordt alleen als formule ingevoerd als de to-do dat zegt.
- In presentaties: tekst op één dia vervangen, met de oude en nieuwe tekst, of een nieuwe dia met een titel en tekst.
- Hij schrijft alleen in het bestand zoals jij het hebt gezien. Als iemand die cellen of dia's intussen heeft gewijzigd, schrijft hij niets en laat de to-do dat weten.

Opmaak, grafieken, afbeeldingen en Excel- of PowerPoint-bestanden blijven ongewijzigd.

Vraag bij een groot bestand in de chat naar het tabblad, de cellen of de dia's die je bedoelt. Als een bestand privé is voor iemand anders, verwijderd is of een Excel- of PowerPoint-bestand is, laat de to-do dat weten. Een Google Drive-link werkt op dezelfde manier als het om een Google Docs-, Sheet- of Slides-bestand gaat.

## Google Docs op je eigen computer

Op je eigen computer kan je Machine een nieuw Google-document maken in een Gmail-account dat daar is ingelogd en al toegang tot Drive heeft. Hij leest je andere Google Docs of de opmerkingen daarin niet. Onder **Documenten en bestanden** staat het als Google Docs bij dat account. Hij kan ook een document wijzigen dat hij daar voor een to-do heeft gemaakt.

Hij leest ook een Google Sheet- of Slides-bestand dat aan een to-do is gelinkt of in de chat ervan is geplakt, als die Google-login al toegang heeft tot Drive, Sheets of Slides. Hij vraagt Google nooit om meer toegang en wijzigt die bestanden daar niet. Als Google weigert, schakel je de Google Sheets- of Slides-API in bij het eigen Google-project van die login.

## Werk of persoonlijk

Hij volgt het label Werk of Persoonlijk van de koppeling, net als bij e-mail. Werkdocumenten kunnen terechtkomen in de Graph van je team, volgens je [deelregels](sharing-rules.md). Persoonlijke documenten komen daar nooit terecht.

## Ontkoppelen

Open **Koppelingen**, daarna Microsoft OneDrive of Google Docs, **Details** en **Ontkoppelen**. Hij stopt met lezen. Wat hij al heeft binnengebracht, blijft staan. Op een gehoste Machine opent **Ontkoppelen ↗** je installatiepagina, waar de login wordt bewaard.
