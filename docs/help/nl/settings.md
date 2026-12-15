---
title: Instellingen
area: settings
summary: Waar je alle instellingen vindt, van de lichte modus tot beveiliging en je account.
covers: settings:general
code: dashboard.html
order: 1
translated: 67bbd4f54042fb32
---
Open **Instellingen** via het tandwiel bovenaan. De tabbladen:

- **Account**: **Je adressen** (adressen die als van jou tellen) en **Uitloggen** staan bovenaan. Op een gehoste Machine vind je hier ook je abonnement, facturen, Fleet, vrienden, login en gegevens, met **Abonnement opzeggen** en **Account verwijderen** helemaal onderaan. Op een Machine op je eigen computer die aan het Network is gekoppeld, vind je hier je Fleet, gebruikersnaam, vrienden en login. Bij elk onderdeel staat een link naar dat deel van je account (waar je daar kunt inloggen). Onderaan staat **Account verwijderen**. Nog niet gekoppeld? Bovenaan staat **Word lid van het Network**. Zie [Abonnementen en facturatie](plans-and-billing.md).
- **Algemeen**: taal en regio, dit apparaat, spraakinvoer, de browser van je Machine, je Fleet, exporteren en importeren, en de versie die erop draait. Zonder tabblad Account staat **Word lid van het Network** onderaan.
- **Beveiliging**: Standaard of Voorzichtig. Zie [Beveiligingsniveaus](security-levels.md). Ook **Toegang voor support**, zolang die is ingeschakeld: zie [Hulp vragen](get-support.md#support-access).
- **Activiteit**: alles wat The Machine voor je heeft gedaan, met het nieuwste bovenaan. Zie [Activiteit](activity.md).
- **Meldingen**: wat je waar ontvangt en je werkuren. Zie [Meldingen](notifications.md) en [Werkuren](work-hours.md).
- **Schrijven**: handtekeningen en je schrijfstijl. Zie [Schrijven](writing.md).
- **Skills**: handleidingen die je Machine volgt. Zie [Skills](skills.md).
- **Apps**: de apps van The Machine voor je telefoon en computer, daarna Claude, ChatGPT en andere AI's die je hebt gekoppeld, en wat elke app mag doen. Op een computer zie je de desktopapp voor Windows, Mac en Linux. Daar kun je **Downloaden** voor Windows en Linux kiezen en de **Mac App Store** voor Mac. De app voor **Deze computer** is aangegeven. Zie [De mobiele app](mobile-app.md), [De desktopapp](desktop-app.md) en [Andere AI's koppelen](ai-connections.md).
- **Model**: de AI die voor je leest en concepten schrijft, en de beperkingen ervan. Zie [Model](model.md). Ook **Codex en Claude Code**: zie [Overdragen aan Claude Code of Codex](hand-to-agent.md). En **Zoeken op betekenis**, hieronder.

Een tabblad zonder inhoud wordt verborgen.

## Algemeen

- **Taal en regio**: met **Regio** bepaal je hoe datums, tijden en getallen worden weergegeven (24 okt of 24 oktober). Met **Tijdnotatie** kies je voor 12-uursnotatie (2:05 PM) of 24-uursnotatie (14:05). To-do's, Telegram, het overzicht en Fleet-berichten gebruiken beide instellingen. Een gehoste Machine gebruikt standaard de tijdzone die je bij het aanmelden hebt gekozen.
- **Taal**: Engels, Nederlands, Frans, Duits, Spaans, Italiaans, Portugees (Brazilië), 简体中文, 日本語, 한국어 of Русский. De taal wordt standaard ingesteld op basis van die van je browser. Het dashboard, Help, meldingen, Telegram, het weekoverzicht en de to-do's die je Machine schrijft, schakelen over zodra je de taal kiest. Oudere teksten blijven ongewijzigd. Teamgenoten krijgen vragen over Fleet en Family in hun eigen taal. Concepten voor anderen blijven in de taal van het gesprek.
- **Dit apparaat**: **App installeren**, **Meldingen** met **Test versturen** en **Lichte modus**, alleen voor deze browser of telefoon. Zie [Installeer de app en zet meldingen aan](phone-app.md). Op [Omarchy](omarchy.md) staat ook **Omarchy-thema**.
- **Spraakinvoer**: hoe wat je zegt wordt omgezet in tekst en welke stem Talk live gebruikt. Zie [Spraakinvoer](voice-input.md) en [Live praten](talk-live.md).
- **De browser van je Machine openen ↗**: de browser die je Machine gebruikt voor sites zoals LinkedIn.
- **Fleet-regels**: zie [Deelregels](sharing-rules.md).
- **Exporteren**:
  - **Alles**: alles wat je Machine weet in één versleuteld bestand, om mee te nemen of te bewaren. Met **Importeren** kun je een bestand importeren. Zie [Overzetten naar een andere computer](moving.md).
  - **Kennis voor een andere AI**: wat je Machine heeft geleerd, in bestanden die elke AI kan lezen. Zie [Kennis voor een andere AI](knowledge-export.md).

## Versie

De versie waarop je Machine draait. Updates worden automatisch geïnstalleerd. Staat er een nieuwere versie klaar op een gehoste Machine? Met **Nu bijwerken** installeer je die meteen. Dat duurt een paar minuten en je gegevens blijven behouden.

Op je eigen computer installeert een nachtelijke taak elke nieuwe ondertekende release op Linux, Windows en macOS. Je krijgt een to-do als een update mislukt of een week achterloopt. Zie [The Machine op je eigen computer gebruiken](self-hosted-setup.md).

## Zoeken op betekenis

In **Instellingen**, onder **Model**. Hiermee vind je e-mails, berichten en notities op basis van waar ze over gaan, niet alleen op basis van de woorden. Op een gehoste Machine zoekt een kleine AI op de Machine zelf, zonder iets ergens naartoe te sturen. Vanaf 8 GB geheugen staat deze functie aan. Op 4 GB kun je de functie inschakelen met de schakelaar. De functie gebruikt ongeveer een halve gigabyte, waardoor een drukke Machine trager kan worden. Als de functie uitstaat, zoekt de voorbereiding van een to-do nog steeds naar relevante berichten op basis van woorden.

Op je eigen computer is dit het blok `embeddings` in `config.json`. Start de Machine opnieuw op nadat je iets wijzigt.

## Op deze Machine

Als je Machine op je eigen computer draait, voer je een paar dingen daar uit, in een terminal:

- Het instellingenbestand, `config.json`: alle instellingen op één plek. Start de Machine opnieuw op nadat je iets wijzigt.
- `assistant connect`: voeg een bron toe, zoals `assistant connect gmail` of `assistant connect outlook`.
- `assistant telegram on` of `off`: berichten op Telegram. Zie [Telegram](telegram.md).
- `assistant doctor`: controleert alles en geeft voor elk probleem een oplossing.

## Je adressen

Alle adressen van jou die je Machine heeft gevonden: je accounts, aliassen van Gmail of Outlook, je agenda en je profielen op Slack en Intercom. Mail en meetings van al deze adressen tellen als van jou. Kies **Verwijderen** voor een adres dat niet van jou is.

Een gedeeld adres, zoals info@ of een Google Group, telt nooit vanzelf mee. Een adres waarover je Machine twijfelt, staat onder **Misschien van jou**. Kies een van deze opties:

- **Van mij: alleen ik beantwoord het**: het adres telt als van jou. Mail die ernaartoe wordt gestuurd, kan je to-do's opleveren.
- **Van het team: anderen beantwoorden het ook**: het adres is niet van jou. Mail die alleen naar dit adres is gestuurd, levert jou geen to-do's of concepten op. Het vult de Graph wel aan.
- **Niet van mij**: het adres telt niet als van jou.

Kies de optie op basis van wie het adres nu beantwoordt. Een teaminbox zoals support@ is van het team. Een adres zoals partnerships@ dat alleen jij beantwoordt, is van jou. Wijzig de keuze zodra anderen het ook beantwoorden.

Met **Wijzigen** op de rij kun je de keuze later aanpassen. Je eigen loginadres is altijd van jou.

### Domeinen van je bedrijf

De domeinen van je eigen adressen tellen als domeinen van je bedrijf. Gebruik je ook een ander domein, zoals acme.co naast acme.com? Typ het onder **Domeinen van je bedrijf** en druk op **Toevoegen**.

Mensen met zo'n domein zijn dan collega's, geen klanten. Hun gesprekken komen niet in de Team-Graph en er wordt geen organisatie voor aangemaakt. Met **Verwijderen** haal je het domein weer weg. Gratis e-maildomeinen zoals gmail.com kun je niet toevoegen.

Een Gmail-alias van jou kan ook worden gebruikt als **Van** bij een concept, als Gmail bevestigt dat je ermee kunt versturen. Zie [Gmail](gmail.md#what-it-can-send).
