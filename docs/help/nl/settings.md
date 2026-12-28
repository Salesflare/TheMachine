---
title: Instellingen
area: settings
summary: Waar je alle instellingen vindt, van de lichte modus tot beveiliging en je account.
covers: settings:general
code: dashboard.html
order: 1
translated: 5e07aafff603877a
---
Open **Instellingen** met het tandwiel bovenaan. De tabbladen:

- **Account**: bovenaan vind je **Je adressen** (de adressen die als jouw adressen gelden) en **Uitloggen**. Op een gehoste Machine vind je ook je abonnement, facturen, back-ups, Fleet, vrienden, login en gegevens, met helemaal onderaan **Abonnement opzeggen** en **Account verwijderen**. Op een Machine op je eigen computer die gekoppeld is aan het Network vind je je Fleet, gebruikersnaam, vrienden en login. Bij elk onderdeel staat een link die het betreffende deel van je account opent (log daar in). Onderaan staat **Account verwijderen**. Nog niet gekoppeld? Bovenaan staat **Word lid van het Network**. Zie [Abonnementen en facturatie](plans-and-billing.md).
- **Algemeen**: taal en regio, dit apparaat, spraakinvoer, de browser van je Machine, je Fleet, exporteren en importeren, en de versie die erop draait. Zonder tabblad Account staat **Word lid van het Network** onderaan.
- **Beveiliging**: Standaard of Voorzichtig. Zie [Veiligheidsniveaus](security-levels.md). Ook **Toegang voor support**, zolang die aanstaat: zie [Contact opnemen met support](get-support.md#support-access).
- **Activiteit**: alles wat The Machine voor je heeft gedaan, met het nieuwste bovenaan. Zie [Activiteit](activity.md).
- **Meldingen**: welke meldingen je waar ontvangt en wat je werkuren zijn. Zie [Meldingen](notifications.md) en [Werkuren](work-hours.md).
- **Schrijven**: ondertekeningen en je schrijfstijl. Zie [Schrijven](writing.md).
- **Apps**: de apps van The Machine voor je telefoon en computer, daarna Claude, ChatGPT en andere AI's die je hebt gekoppeld, en wat elke app mag doen. Op een computer zie je de desktopapp voor Windows, Mac en Linux, met **Downloaden** voor Windows en Linux en de **Mac App Store** voor Mac. De app voor **Deze computer** is gemarkeerd. Zie [De mobiele app](mobile-app.md), [De desktopapp](desktop-app.md) en [Andere AI’s koppelen](ai-connections.md).
- **Model**: de AI die voor je leest en concepten opstelt, en de beperkingen ervan. Zie [Model](model.md). Ook **Codex en Claude Code**: zie [Overdragen aan Claude Code of Codex](hand-to-agent.md). En hieronder **Zoeken op betekenis**.

Een tabblad zonder inhoud is verborgen.

## Algemeen

- **Taal en regio**: met **Regio** bepaal je hoe datums, tijden en getallen worden weergegeven (24 okt of 24 okt). Met **Tijdnotatie** kies je voor 12-uursnotatie (2:05 PM) of 24-uursnotatie (14:05). To-do's, Telegram, het overzicht en Fleet-berichten volgen deze instellingen. Een gehoste Machine gebruikt de tijdzone die je bij het aanmelden hebt gekozen.
- **Taal**: Engels, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 of Русский. De taal is standaard gebaseerd op de taal van je browser. Het dashboard, Help, meldingen, Telegram, het weekoverzicht en de to-do's die je Machine schrijft, schakelen over zodra je een taal kiest. Oudere teksten blijven zoals ze waren. Teamgenoten krijgen Fleet- en familievraagstukken in hun eigen taal. Concepten voor anderen blijven in de taal van hun gesprek.
- **Dit apparaat**: **App installeren**, **Meldingen** met **Test versturen** en **Lichte modus**, alleen voor deze browser of telefoon. Zie [Installeer de app en zet meldingen aan](phone-app.md). Op [Omarchy](omarchy.md) vind je ook **Omarchy-thema**. Van half december tot begin januari kun je met **Feestdagenlook** de sneeuw en de muts van de robot uitzetten.
- **Spraakinvoer**: hoe wat je zegt wordt omgezet in tekst en welke stem Talk live gebruikt. Zie [Spraakinvoer](voice-input.md) en [Live praten](talk-live.md).
- **De browser van je Machine openen ↗**: de browser die je Machine gebruikt voor websites zoals LinkedIn.
- **Fleet-regels**: zie [Deelregels](sharing-rules.md).
- **Exporteren**:
  - **Alles**: alles wat je Machine weet, in één versleuteld bestand om mee te nemen of te bewaren. Met **Importeren** kun je een bestand importeren. Zie [Overzetten naar een andere computer](moving.md).
  - **Kennis voor een andere AI**: wat je Machine heeft geleerd, in bestanden die elke AI kan lezen. Zie [Kennis voor een andere AI](knowledge-export.md).

## Versie

De release die op je Machine draait. Updates worden automatisch geïnstalleerd. Als er een nieuwere versie klaarstaat op een gehoste Machine, installeert **Nu bijwerken** die meteen. Dat duurt een paar minuten en je gegevens blijven behouden. Met **Broncode** open je de code van de versie die je gebruikt.

Op je eigen computer installeert een nachtelijke taak elke nieuwe, ondertekende release op Linux, Windows en macOS. Bij een mislukte update of als een update meer dan een week achterloopt, krijg je een to-do. Zie [Draai The Machine op je eigen computer](self-hosted-setup.md).

## Zoeken op betekenis

Ga in **Instellingen** naar **Model**. Hiermee vind je e-mails, berichten en notities op basis van hun onderwerp, niet alleen op basis van de woorden erin. Op een gehoste Machine doet een kleine AI op de Machine zelf dit, en er wordt niets verstuurd. De functie staat aan vanaf 8 GB geheugen. Bij 4 GB kun je hem aanzetten met de schakelaar. Hij gebruikt ongeveer een halve gigabyte, dus een drukke Machine kan trager worden. Als de functie uitstaat, zoekt de voorbereiding van een to-do nog steeds op woorden naar verwante berichten.

Op je eigen computer is dit het blok `embeddings` in `config.json`. Start de Machine opnieuw op nadat je iets hebt gewijzigd.

## Op deze Machine

Als je Machine op je eigen computer draait, worden een paar dingen daar in een terminal gedaan:

- Het instellingenbestand, `config.json`: alle instellingen op één plek. Start de Machine opnieuw op nadat je iets hebt gewijzigd.
- `assistant connect`: voeg een bron toe, zoals `assistant connect gmail` of `assistant connect outlook`.
- `assistant telegram on` of `off`: berichten op Telegram. Zie [Telegram](telegram.md).
- `assistant doctor`: controleert alles en geeft voor elk probleem een oplossing. Terwijl de eigen engine van The Machine draait, laat hij ook zien hoeveel werk hij heeft gedaan, wat er is mislukt en, als je OpenClaw gebruikt, wat OpenClaw heeft gedaan. Dat gebeurt alleen met cijfers.

## Je adressen

Elk adres van jou dat de Machine heeft gevonden: je accounts, aliassen van Gmail of Outlook, je agenda en je profielen op Slack en Intercom. E-mails en meetings van al deze adressen gelden als van jou. Klik op **Verwijderen** bij een adres dat niet van jou is.

Een gedeeld adres, zoals info@ of een Google Group, geldt nooit vanzelf als van jou. Een adres waarover de Machine twijfelt, staat onder **Misschien van jou**. Kies een optie:

- **Van mij: alleen ik beantwoord het**: het adres geldt als van jou. E-mails die ernaartoe worden gestuurd, kunnen je to-do's worden.
- **Van het team: anderen beantwoorden het ook**: het adres geldt niet als van jou. E-mails die alleen naar dit adres zijn gestuurd, leveren geen to-do's of concepten voor je op. Ze vullen de Graph wel aan.
- **Niet van mij**: het adres geldt niet als van jou.

Kies op basis van wie het adres nu beantwoordt. Een teamadres zoals support@ is van het team. Een adres zoals partnerships@ dat alleen jij beantwoordt, is van jou. Wijzig dit zodra anderen het ook beantwoorden.

Met **Wijzigen** op de rij kun je dit later aanpassen. Je eigen loginadres is altijd van jou.

### Domeinen van je bedrijf

De domeinen van je eigen adressen gelden als domeinen van je bedrijf. Gebruik je daarnaast nog een ander domein, zoals acme.co naast acme.com? Vul het in bij **Domeinen van je bedrijf** en klik op **Toevoegen**.

Mensen met zo'n domein zijn dan collega's, nooit klanten. Hun gesprekken komen niet in de Team-Graph en er wordt geen organisatie voor aangemaakt. Met **Verwijderen** haal je een domein weer weg. Gratis e-maildomeinen zoals gmail.com kun je niet toevoegen.

Een Gmail-alias van jou kan ook worden gebruikt als **Van** bij een concept, als Gmail bevestigt dat je ermee kunt versturen. Zie [Gmail](gmail.md#what-it-can-send).
