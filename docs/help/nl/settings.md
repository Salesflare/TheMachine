---
title: Instellingen
area: settings
summary: Waar je elke instelling vindt, van de lichte modus tot beveiliging en je account.
covers: settings:general
code: dashboard.html
order: 1
translated: 36a8792ad525d549
---
Open **Instellingen** via het tandwiel bovenaan. De tabbladen:

- **Account**: bovenaan vind je **Je adressen** (de adressen die als jij tellen) en **Uitloggen**. Op een gehoste Machine vind je hier ook je abonnement, facturen, back-ups, Fleet, vrienden, inloggen en gegevens, met helemaal onderaan **Abonnement opzeggen** en **Account verwijderen**. Op een Machine op je eigen computer die aan het Network is gekoppeld, vind je hier je Fleet, gebruikersnaam, vrienden en inloggen. Bij elk onderdeel staat een link naar dat deel van je account, waar je kunt inloggen. Onderaan staat **Account verwijderen**. Nog niet gekoppeld? Bovenaan staat **Word lid van het Network**. Zie [Abonnementen en facturatie](plans-and-billing.md).
- **Algemeen**: taal en regio, dit apparaat, spraakinvoer, de browser van je Machine, je Fleet, exporteren en importeren, en de versie die erop draait. Zonder tabblad Account staat **Word lid van het Network** onderaan.
- **Beveiliging**: Standaard of Voorzichtig. Zie [Beveiligingsniveaus](security-levels.md). Ook **Toegang voor support**, zolang die aanstaat: zie [Hulp vragen](get-support.md#support-access).
- **Activiteit**: alles wat The Machine voor je heeft gedaan, met het nieuwste bovenaan. Zie [Activiteit](activity.md).
- **Meldingen**: wat je waar ontvangt en je werkuren. Zie [Meldingen](notifications.md) en [Werkuren](work-hours.md).
- **Schrijven**: handtekeningen en hoe je schrijft. Zie [Schrijven](writing.md).
- **Skills**: handleidingen die je Machine volgt. Zie [Skills](skills.md).
- **Apps**: de apps van je Machine voor je telefoon en computer, daarna Claude, ChatGPT en andere AI's die je hebt gekoppeld, en wat ze mogen doen. Op een computer staat hier ook de desktop-app voor Windows, Mac en Linux, met **Downloaden** voor Windows en Linux en de **Mac App Store** voor Mac. De app voor **Deze computer** is gemarkeerd. Zie [De mobiele app](mobile-app.md), [De desktopapp](desktop-app.md) en [Andere AI's koppelen](ai-connections.md).
- **Model**: de AI die voor je leest en concepten maakt, en de beperkingen ervan. Zie [Model](model.md). Ook **Codex en Claude Code**: zie [Overdragen aan Claude Code of Codex](hand-to-agent.md). En **Zoeken op betekenis**, hieronder.

Een tabblad zonder inhoud is verborgen.

## Algemeen

- **Taal en regio**: met **Regio** bepaal je hoe datums, tijden en getallen worden weergegeven (24 okt of 24 oktober). Met **Tijdnotatie** kies je voor 12-uursnotatie (2:05 PM) of 24-uursnotatie (14:05). To-do's, Telegram, het overzicht en Fleet-berichten volgen beide instellingen. Een gehoste Machine gebruikt de tijdzone die je bij het aanmelden hebt gekozen.
- **Taal**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 of Русский. De taal is standaard die van je browser. Het dashboard, Help, meldingen, Telegram, het wekelijkse overzicht en de to-do's die je Machine schrijft, veranderen zodra je een taal kiest. Oudere tekst blijft zoals die was. Teamgenoten krijgen vragen over Fleet en Family in hun eigen taal. Concepten voor anderen blijven in de taal van hun gesprek.
- **Dit apparaat**: **App installeren**, **Meldingen** met **Test versturen**, en **Lichte modus**, alleen voor deze browser of telefoon. Zie [Installeer de app en zet meldingen aan](phone-app.md). Op [Omarchy](omarchy.md) staat ook **Omarchy-thema**. Van half december tot begin januari kun je met **Feestdagenlook** de sneeuw en de hoed van de robot uitzetten.
- **Spraakinvoer**: hoe je gesproken woorden tekst worden en welke stem Talk live gebruikt. Zie [Spraakinvoer](voice-input.md) en [Live praten](talk-live.md).
- **De browser van je Machine openen ↗**: de browser die je Machine gebruikt voor sites zoals LinkedIn.
- **Fleet-regels**: zie [Deelregels](sharing-rules.md).
- **Exporteren**:
  - **Alles**: alles wat je Machine weet in één versleuteld bestand, om te verplaatsen of te bewaren. Met **Importeren** importeer je zo'n bestand. Zie [Overzetten naar een andere computer](moving.md).
  - **Kennis voor een andere AI**: wat je Machine heeft geleerd, in bestanden die elke AI kan lezen. Zie [Kennis voor een andere AI](knowledge-export.md).

## Versie

De versie die je Machine gebruikt. Updates worden automatisch geïnstalleerd. Is er een nieuwere versie klaar op een gehoste Machine, dan installeert **Nu bijwerken** die meteen. Dat duurt een paar minuten. Je gegevens blijven behouden.

Op je eigen computer installeert een nachtelijke taak elke nieuwe, ondertekende versie op Linux, Windows en macOS. Als een update mislukt of een week achterloopt, krijg je daar een to-do over. Zie [Gebruik The Machine op je eigen computer](self-hosted-setup.md).

## Zoeken op betekenis

Ga in **Instellingen** naar **Model**. Zo vindt je Machine e-mails, berichten en notities op basis van het onderwerp, niet alleen op basis van de woorden. Op een gehoste Machine doet een kleine AI op de Machine zelf dit werk. Er wordt niets verstuurd. De functie staat aan vanaf 8 GB geheugen. Bij 4 GB kun je die aanzetten met de schakelaar. De functie gebruikt ongeveer een halve gigabyte, waardoor een drukke Machine trager kan worden. Staat de functie uit, dan zoekt de voorbereiding van een to-do nog steeds naar verwante berichten op basis van woorden.

Op je eigen computer is dit het blok `embeddings` in `config.json`. Start de Machine opnieuw op nadat je iets hebt gewijzigd.

## Op deze Machine

Als je Machine op je eigen computer draait, voer je een paar dingen daar uit, in een terminal:

- Het instellingenbestand, `config.json`: alle instellingen op één plek. Start de Machine opnieuw op nadat je iets hebt gewijzigd.
- `assistant connect`: een bron toevoegen, zoals `assistant connect gmail` of `assistant connect outlook`.
- `assistant telegram on` of `off`: berichten op Telegram. Zie [Telegram](telegram.md).
- `assistant doctor`: controleert alles en geeft voor elk probleem een oplossing.

## Je adressen

Alle adressen van jou die je Machine heeft gevonden: je accounts, aliassen van Gmail of Outlook, je agenda en je profielen op Slack en Intercom. E-mails en meetings vanaf al deze adressen tellen als van jou. **Verwijderen** een adres dat niet van jou is.

Een gedeeld adres, zoals info@ of een Google Group, telt nooit automatisch als van jou. Een adres waarover je Machine twijfelt, staat onder **Misschien van jou**. Kies een van deze opties:

- **Van mij: alleen ik beantwoord het**: het adres telt als van jou. E-mail naar dit adres kan een to-do voor je worden.
- **Van het team: anderen beantwoorden het ook**: het adres is niet van jou. E-mail die alleen naar dit adres is gestuurd, maakt geen to-do's of concepten voor je. De e-mail wordt wel opgenomen in de Graph.
- **Niet van mij**: het adres telt niet als van jou.

Kies op basis van wie het adres nu beantwoordt. Een teamadres zoals support@ is van het team. Een adres zoals partnerships@ dat alleen jij beantwoordt, is van jou. Wijzig de instelling zodra anderen het ook beantwoorden.

Met **Wijzigen** op de regel pas je dit later aan. Je eigen inlogadres is altijd van jou.

### Domeinen van je bedrijf

De domeinen van je eigen adressen tellen als domeinen van je bedrijf. Gebruik je ook een ander domein, zoals acme.co naast acme.com? Typ het onder **Domeinen van je bedrijf** en druk op **Toevoegen**.

Mensen met zo'n domein zijn dan collega's, nooit klanten: hun gesprekken komen niet in de Team-Graph en er wordt geen organisatie voor aangemaakt. Met **Verwijderen** haal je het domein weer weg. Gratis e-maildomeinen zoals gmail.com kun je niet toevoegen.

Een alias van je Gmail-account kan ook als **From** van een concept worden gebruikt, als Gmail bevestigt dat je ermee kunt versturen. Zie [Gmail](gmail.md#what-it-can-send).
