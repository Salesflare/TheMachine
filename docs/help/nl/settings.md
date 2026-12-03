---
title: Instellingen
area: settings
summary: Waar je elke instelling vindt, van de lichte modus tot beveiliging en je account.
covers: settings:general
code: dashboard.html
order: 1
translated: 62218b60d81798f7
---
Open **Instellingen** met het tandwiel bovenaan. De tabbladen:

- **Account**: bovenaan vind je **Je adressen** (de adressen die als jou tellen) en **Uitloggen**. Op een gehoste Machine staan onderaan ook je abonnement, facturen, Fleet, vrienden, inloggen en gegevens, met **Abonnement opzeggen** en **Account verwijderen**. Op een Machine op je eigen computer die aan het Network is gekoppeld, vind je je Fleet, gebruikersnaam, vrienden en inloggen. Elk onderdeel heeft een link naar dat deel van je account (log daar in), en onderaan staat **Account verwijderen**. Nog niet gekoppeld? Bovenaan staat **Word lid van het Network**. Zie [Abonnementen en facturatie](plans-and-billing.md).
- **Algemeen**: taal en regio, dit apparaat, spraakinvoer, de browser van je Machine, je Fleet, exporteren en importeren, en de versie die erop draait. Zonder tabblad Account staat **Word lid van het Network** onderaan.
- **Beveiliging**: Standaard of Voorzichtig. Zie [Beveiligingsniveaus](security-levels.md). Ook **Toegang voor support**, zolang die is ingeschakeld: zie [Hulp vragen](get-support.md#support-access).
- **Activiteit**: alles wat The Machine voor je heeft gedaan, met het nieuwste bovenaan. Zie [Activiteit](activity.md).
- **Meldingen**: wat je waar ontvangt en je werkuren. Zie [Meldingen](notifications.md) en [Werkuren](work-hours.md).
- **Schrijven**: handtekeningen en je schrijfstijl. Zie [Schrijven](writing.md).
- **Skills**: handleidingen die je Machine volgt. Zie [Skills](skills.md).
- **Apps**: de apps van The Machine voor je telefoon en computer, gevolgd door Claude, ChatGPT en andere AI's die je hebt gekoppeld, en wat elke app mag doen. Op een computer staat ook de desktopapp voor Windows, Mac en Linux. **Downloaden** staat bij Windows en Linux, en **Mac App Store** bij Mac. De app voor **Deze computer** is gemarkeerd. Zie [De mobiele app](mobile-app.md), [De desktopapp](desktop-app.md) en [Andere AI’s koppelen](ai-connections.md).
- **Model**: de AI die voor je leest en concepten opstelt, en de beperkingen ervan. Zie [Model](model.md). Ook **Codex en Claude Code**: zie [Overdragen aan Claude Code of Codex](hand-to-agent.md). En **Zoeken op betekenis**, hieronder.

Een tabblad zonder inhoud is verborgen.

## Algemeen

- **Taal en regio**: met **Regio** stel je in hoe datums, tijden en getallen worden weergegeven (24 okt of 24 oktober). Met **Tijdnotatie** kies je voor 12 uur (2:05 PM) of 24 uur (14:05). To-do's, Telegram, het overzicht en Fleet-berichten volgen beide instellingen. Een gehoste Machine gebruikt standaard de tijdzone die je bij het aanmelden hebt gekozen.
- **Taal**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 of Русский. De taal wordt standaard overgenomen uit je browser. Het dashboard, Help, meldingen, Telegram, het wekelijkse overzicht en de to-do's die je Machine schrijft, schakelen meteen over zodra je een taal kiest. Eerdere tekst blijft zoals die was. Teamgenoten krijgen vragen over Fleet en Familie in hun eigen taal, en concepten voor anderen blijven in de taal van het gesprek.
- **Dit apparaat**: **App installeren**, **Meldingen** met **Test versturen** en **Lichte modus**, alleen voor deze browser of telefoon. Zie [Installeer de app en zet meldingen aan](phone-app.md). Op [Omarchy](omarchy.md) staat ook **Omarchy-thema**.
- **Spraakinvoer**: hoe wat je zegt wordt omgezet in tekst en welke stem Talk live gebruikt. Zie [Spraakinvoer](voice-input.md) en [Live praten](talk-live.md).
- **De browser van je Machine openen ↗**: de browser die je Machine gebruikt voor sites zoals LinkedIn.
- **Fleet-regels**: zie [Deelregels](sharing-rules.md).
- **Exporteren**:
  - **Alles**: alles wat je Machine weet in één versleuteld bestand, om mee te nemen of te bewaren, en **Importeren** om zo'n bestand te importeren. Zie [Verplaatsen naar een andere computer](moving.md).
  - **Kennis voor een andere AI**: wat je Machine heeft geleerd, in bestanden die elke AI kan lezen. Zie [Kennis voor een andere AI](knowledge-export.md).

## Versie

De release waarop je Machine draait. Updates worden automatisch geïnstalleerd. Als er een nieuwere versie klaarstaat op een gehoste Machine, installeert **Nu bijwerken** die meteen. Dat duurt een paar minuten en je gegevens blijven behouden.

Op je eigen computer installeert een dagelijkse timer elke nieuwe, ondertekende release op Linux. Zie [Gebruik The Machine op je eigen computer](self-hosted-setup.md).

## Zoeken op betekenis

Ga in **Instellingen** naar **Model**. Hiermee vind je e-mails, berichten en notities op basis van hun inhoud, niet alleen op basis van de woorden. Op een gehoste Machine doet een kleine AI dit op de Machine zelf. Er wordt niets ergens anders naartoe gestuurd. De functie staat aan vanaf 8 GB geheugen. Op een Machine met 4 GB kun je de functie inschakelen met de schakelaar. De functie gebruikt ongeveer een halve gigabyte, waardoor een drukke Machine trager kan worden. Als de functie uitstaat, zoekt de voorbereiding van een to-do nog steeds naar verwante berichten op basis van woorden.

Op je eigen computer is dit het blok `embeddings` in `config.json`. Start de Machine opnieuw op nadat je iets hebt gewijzigd.

## Op deze Machine

Als je Machine op je eigen computer draait, voer je een paar dingen daar uit, in een terminal:

- Het instellingenbestand, `config.json`: alle instellingen op één plek. Start de Machine opnieuw op nadat je iets hebt gewijzigd.
- `assistant connect`: een bron toevoegen, zoals `assistant connect gmail` of `assistant connect outlook`.
- `assistant telegram on` of `off`: berichten op Telegram. Zie [Telegram](telegram.md).
- `assistant doctor`: controleert alles en geeft voor elk probleem een oplossing.

## Je adressen

Alle adressen van jou die de Machine heeft gevonden: je accounts, aliassen van Gmail of Outlook, je agenda en je profielen op Slack en Intercom. E-mail en meetings van al die adressen tellen als van jou. Kies **Verwijderen** voor een adres dat niet van jou is.

Een gedeeld adres, zoals info@ of een Google Group, telt nooit vanzelf mee. Een adres waarover de Machine twijfelt, staat onder **Misschien van jou**. Kies een van deze opties:

- **Van mij: alleen ik beantwoord het**: het telt als jouw adres. E-mail die ernaartoe wordt gestuurd, kan je to-do's opleveren.
- **Van het team: anderen beantwoorden het ook**: het is niet van jou. E-mail die alleen naar dat adres is gestuurd, levert jou geen to-do's of concepten op. De e-mail wordt wel in de Graph verwerkt.
- **Niet van mij**: het telt niet als jouw adres.

Kies op basis van wie het adres nu beantwoordt. Een teaminbox zoals support@ is van het team. Een adres zoals partnerships@ dat alleen jij beantwoordt, is van jou. Wijzig de instelling zodra anderen het ook beantwoorden.

Met **Wijzigen** op de regel pas je dit later aan. Je eigen inlogadres is altijd van jou.

### Domeinen van je bedrijf

De domeinen van je eigen adressen tellen als domeinen van je bedrijf. Gebruik je ook een ander domein, zoals acme.co naast acme.com? Typ het onder **Domeinen van je bedrijf** en druk op **Toevoegen**.

Mensen met die domeinen zijn dan collega's, geen klanten. Hun gesprekken komen niet in de Team-Graph en er wordt geen organisatie voor aangemaakt. Met **Verwijderen** haal je een domein weer weg. Gratis e-maildomeinen zoals gmail.com kun je niet toevoegen.

Een alias van je Gmail-account kan ook als **Van**-adres van een concept worden gebruikt, als Gmail bevestigt dat je als dat adres kunt versturen. Zie [Gmail](gmail.md#what-it-can-send).
