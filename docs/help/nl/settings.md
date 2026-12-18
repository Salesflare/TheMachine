---
title: Instellingen
area: settings
summary: Waar je alle instellingen vindt, van de lichte modus tot beveiliging en je account.
covers: settings:general
code: dashboard.html
order: 1
translated: 25c91cae69b14b0e
---
Open **Instellingen** via het tandwiel bovenaan. De tabbladen:

- **Account**: bovenaan vind je **Je adressen** (de adressen die als die van jou tellen) en **Uitloggen**. Op een gehoste Machine vind je hier ook je abonnement, facturen, back-ups, Fleet, vrienden, inloggen en gegevens, met helemaal onderaan **Abonnement opzeggen** en **Account verwijderen**. Op een Machine op je eigen computer die gekoppeld is aan het Network, vind je hier je Fleet, gebruikersnaam, vrienden en inloggen. Bij elk onderdeel staat een link naar dat deel van je account (log daar in). Onderaan staat **Account verwijderen**. Nog niet gekoppeld? Bovenaan staat **Word lid van het Network**. Zie [Abonnementen en facturatie](plans-and-billing.md).
- **Algemeen**: taal en regio, dit apparaat, spraakinvoer, de browser van je Machine, je Fleet, exporteren en importeren, en de versie die erop draait. Zonder tabblad Account staat **Word lid van het Network** onderaan.
- **Beveiliging**: Standaard of Voorzichtig. Zie [Beveiligingsniveaus](security-levels.md). Ook **Toegang voor support**, zolang die is ingeschakeld: zie [Hulp vragen](get-support.md#support-access).
- **Activiteit**: alles wat The Machine voor je heeft gedaan, met het nieuwste bovenaan. Zie [Activiteit](activity.md).
- **Meldingen**: welke meldingen je waar ontvangt en je werkuren. Zie [Meldingen](notifications.md) en [Werkuren](work-hours.md).
- **Schrijven**: ondertekeningen en je schrijfstijl. Zie [Schrijven](writing.md).
- **Apps**: de apps van The Machine voor je telefoon en computer, gevolgd door Claude, ChatGPT en andere AI's die je hebt gekoppeld, en wat elke app mag doen. Op een computer staan hier de desktop-apps voor Windows, Mac en Linux. Je kunt **Downloaden** voor Windows en Linux en de **Mac App Store** voor Mac gebruiken. De app voor **Deze computer** is gemarkeerd. Zie [De mobiele app](mobile-app.md), [De desktopapp](desktop-app.md) en [Andere AI's koppelen](ai-connections.md).
- **Model**: de AI die voor je leest en concepten opstelt, en de beperkingen ervan. Zie [Model](model.md). Ook **Codex en Claude Code**: zie [Overdragen aan Claude Code of Codex](hand-to-agent.md). En **Zoeken op betekenis**, hieronder.

Een tabblad zonder inhoud is verborgen.

## Algemeen

- **Taal en regio**: met **Regio** bepaal je hoe datums, tijden en getallen worden weergegeven (24 okt of 24 oktober). Met **Tijdnotatie** kies je voor 12-uursnotatie (2:05 PM) of 24-uursnotatie (14:05). To-do's, Telegram, het overzicht en Fleet-berichten volgen beide instellingen. Een gehoste Machine gebruikt de tijdzone die je bij het aanmelden hebt gekozen.
- **Taal**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 of Русский. Standaard wordt de taal van je browser gebruikt. Het dashboard, Help, meldingen, Telegram, de wekelijkse terugblik en de to-do's die je Machine schrijft, veranderen zodra je een taal kiest. Eerdere tekst blijft zoals die was. Teamgenoten krijgen Fleet- en Family-vragen in hun eigen taal. Concepten voor anderen blijven in de taal van hun gesprek.
- **Dit apparaat**: **App installeren**, **Meldingen** met **Test versturen**, en **Lichte modus**, alleen voor deze browser of telefoon. Zie [Installeer de app en zet meldingen aan](phone-app.md). Op [Omarchy](omarchy.md) vind je ook **Omarchy-thema**. Van half december tot begin januari schakelt **Feestdagenlook** de sneeuw en de hoed van de robot uit.
- **Spraakinvoer**: hoe je gesproken woorden tekst worden en welke stem Talk live gebruikt. Zie [Spraakinvoer](voice-input.md) en [Live praten](talk-live.md).
- **De browser van je Machine openen ↗**: de browser die je Machine gebruikt voor websites zoals LinkedIn.
- **Fleet-regels**: zie [Deelregels](sharing-rules.md).
- **Exporteren**:
  - **Alles**: alles wat je Machine weet, in één versleuteld bestand om over te zetten of te bewaren, en **Importeren** om zo'n bestand te importeren. Zie [Overzetten naar een andere computer](moving.md).
  - **Kennis voor een andere AI**: wat je Machine heeft geleerd, in bestanden die elke AI kan lezen. Zie [Kennis voor een andere AI](knowledge-export.md).

## Versie

De versie waarop je Machine draait. Updates worden automatisch geïnstalleerd. Is er een nieuwere versie beschikbaar op een gehoste Machine? Met **Nu bijwerken** installeer je die meteen. Dat duurt een paar minuten en je gegevens blijven behouden.

Op je eigen computer installeert een nachtelijke taak elke nieuwe ondertekende versie op Linux, Windows en macOS. Als een update mislukt of een week achterloopt, krijg je daar een to-do over. Zie [Gebruik The Machine op je eigen computer](self-hosted-setup.md).

## Zoeken op betekenis

Ga in **Instellingen** naar **Model**. Hiermee vind je e-mails, berichten en notities op basis van hun onderwerp, niet alleen op basis van de gebruikte woorden. Op een gehoste Machine doet een kleine AI op de Machine zelf dit werk. Er wordt niets ergens anders naartoe gestuurd. Vanaf 8 GB geheugen is deze functie ingeschakeld. Met 4 GB kun je de functie inschakelen met de schakelaar. De functie gebruikt ongeveer een halve gigabyte geheugen, waardoor een drukke Machine trager kan worden. Staat de functie uit, dan zoekt de voorbereiding van een to-do nog steeds naar gerelateerde berichten op basis van woorden.

Op je eigen computer is dit het blok `embeddings` in `config.json`. Start de Machine opnieuw op nadat je iets hebt gewijzigd.

## Op deze Machine

Als je Machine op je eigen computer draait, voer je een paar dingen daar uit, in een terminal:

- Het instellingenbestand, `config.json`: alle instellingen op één plek. Start de Machine opnieuw op nadat je iets hebt gewijzigd.
- `assistant connect`: een bron toevoegen, zoals `assistant connect gmail` of `assistant connect outlook`.
- `assistant telegram on` of `off`: berichten op Telegram. Zie [Telegram](telegram.md).
- `assistant doctor`: controleert alles en geeft voor elk probleem een oplossing.

## Je adressen

Alle adressen van jou die de Machine heeft gevonden: je accounts, Gmail- of Outlook-aliassen, je agenda en je Slack- en Intercom-profielen. E-mails en meetings van al deze adressen tellen als van jou. Kies **Verwijderen** voor een adres dat niet van jou is.

Een gedeeld adres, zoals info@ of een Google Group, telt nooit vanzelf mee. Bij een adres waarover de Machine twijfelt, staat **Misschien van jou**. Kies een optie:

- **Van mij: alleen ik beantwoord het**: het adres telt als van jou. E-mail eraan kan een to-do voor je worden.
- **Van het team: anderen beantwoorden het ook**: het adres is niet van jou. E-mail die alleen naar dit adres is gestuurd, levert geen to-do's of concepten voor je op. De e-mail wordt wel meegenomen in de Graph.
- **Niet van mij**: het adres telt niet als van jou.

Kies op basis van wie het adres vandaag beantwoordt. Een teaminbox zoals support@ is van het team. Een adres zoals partnerships@ dat alleen jij beantwoordt, is van jou. Verander de keuze zodra anderen het ook beantwoorden.

Met **Wijzigen** op de bijbehorende regel pas je de keuze later aan. Je eigen inlogadres is altijd van jou.

### Domeinen van je bedrijf

De domeinen van je eigen adressen tellen als die van je bedrijf. Gebruik je er nog een, zoals acme.co naast acme.com? Vul het in bij **Domeinen van je bedrijf** en druk op **Toevoegen**.

Mensen op die domeinen zijn dan collega's, nooit klanten. Hun gesprekken komen niet in de Team-Graph terecht en er wordt geen organisatie voor aangemaakt. Met **Verwijderen** haal je een domein weer weg. Gratis e-maildomeinen zoals gmail.com kun je niet toevoegen.

Een Gmail-alias van jou kan ook als **Van** voor een concept worden gebruikt, als Gmail bevestigt dat je ermee kunt versturen. Zie [Gmail](gmail.md#what-it-can-send).
