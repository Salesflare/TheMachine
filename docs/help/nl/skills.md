---
title: Skills
area: getting-started
summary: Praktische instructies die je Machine volgt. Schrijf ze zelf, importeer ze uit Claude of ChatGPT, of zoek ze op ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: abcea988767e59ea
---
Een skill leert je Machine hoe hij een bepaald soort taak uitvoert, zoals ‘vragen over prijzen beantwoorden’. Een skill bevat alleen instructies: hij verandert nooit wat je Machine mag doen.

## Zelf een skill schrijven

Ga naar **Leren** > **Skills** en klik op **Nieuwe skill** of **Begin met een voorbeeld**. Vul **Naam**, **Wanneer je hem gebruikt** en **Instructies** in en klik op **Opslaan**.

## Wanneer een skill wordt gebruikt

Bij elke to-do die je Machine voorbereidt, hoort automatisch de skill die erbij past. Dat is een skill met dezelfde naam als het bijbehorende bord, project of de volledige titel. Je andere skills worden er ook bij vermeld. Daardoor wordt ook een skill gevolgd voor dat soort werk, zoals een antwoord in een bekend type chat of een CRM-update.

## Een skill zelfstandig uitvoeren

Kies bij een skill **Uitvoeren wanneer…** en geef aan wat de uitvoering start, bijvoorbeeld ‘een klant meldt een bug’. Je kunt ook een vast ritme instellen, zoals ‘elke maandag om 9 uur’. Met **Testen** open je de skill bij [Routines](routines.md) en test je die met je eerdere berichten. Daar kun je met **Probeer het bij de laatste** de skill op een van die berichten toepassen en het resultaat bekijken. Er wordt niets verstuurd of opgeslagen. Je kunt ook een uitgeschakelde skill testen.

Met **Toevoegen** maak je er een routine van die deze skill altijd volgt. Routines lezen alleen en maken concepten klaar. Als een skill eindigt met iets versturen of plaatsen, maakt de routine alleen een concept voor je.

Als een routine zelfstandig is uitgevoerd, verschijnt een concept als to-do met de markering **Uit je routine**. Andere resultaten staan op de kaart van de routine op Routines. Kies **Pauzeren** of **Stoppen** in het menu ⋯ op de kaart, of schakel de skill uit om de routine te stoppen. Na twee mislukte uitvoeringen wacht de routine tot de skill weer beschikbaar is. Als je de skill weer inschakelt, wordt dat wachten opgeheven. Een routine die je hebt gepauzeerd, blijft gepauzeerd.

## Een skill gebruiken in een andere AI

Vraag een [gekoppelde AI](ai-connections.md) om je actieve skills op te sommen of er een op naam te gebruiken. Apps met ondersteuning voor MCP-prompts kunnen ze ook als slashopdrachten tonen. Toegang om **Lezen** is voldoende.

Elke bron moet binnen het bereik van de koppeling vallen. Dat geldt ook voor gerelateerde berichten die tijdens de voorbereiding zijn gelezen, naast de berichten van de to-do zelf. Een skill die zowel Werk als Persoonlijk omvat, of een skill die je zelf hebt geschreven, heeft toegang tot beide nodig.

Uitgeschakelde skills, skills die op goedkeuring wachten, skills die op basis van notities zijn gemaakt en skills die gebaseerd zijn op privébronnen, ontbrekende bronnen of niet-opgenomen bronnen blijven op je Machine. Een antwoord is privé als de chat gekoppeld is aan een project met **Alleen jij**. Een gekoppelde AI behandelt door AI geschreven instructies als gegevens, ook nadat je ze hebt goedgekeurd.

## Importeren

Klik op **Importeren**:

- Klik op **Van Claude** of **Van ChatGPT** en daarna op **Zoek mijn skills**. De skills worden opgehaald uit dat account in de browser van je Machine.
- Of voeg zelf een skill toe: **Upload .skill of .zip**, **Upload een map** of **Plak een SKILL.md**.

Selecteer de skills die je wilt en klik op **Selectie importeren**. Alleen instructies worden geïmporteerd, geen scripts.

## Zoeken op ClawHub

Zoek naar skills die anderen publiceren. Lees een skill voordat je hem installeert: skills zijn gemaakt door anderen, niet door The Machine. Zonder OpenClaw worden alleen de instructies van een skill geïmporteerd, nooit de scripts. De skill wordt toegevoegd aan je eigen skills, waar je hem kunt bewerken.

## Als een skill op je goedkeuring wacht

Bovenaan **To-do's** staat een melding: je Machine heeft een skill geschreven, iemand heeft er een gedeeld of een van je skills heeft een update. Als er meerdere wachten, zie je hoeveel het er zijn en wordt de eerste genoemd.

Met **Lezen** open je de skill meteen. Je ziet waarvoor die is, waar die vandaan komt en welke instructies erin staan. Met **Nakijken** zie je een update vóór en na de wijziging. Schakel de skill in met **Goedkeuren**, **Installeren** of **Skill bijwerken**. Je kunt ook **Afwijzen** of **Weigeren**. Daarna verdwijnt de melding. Tot je een keuze maakt, verandert er niets. Dezelfde skills staan bovenaan bij **Leren** > **Skills**.

## Vanuit je notities

Als veel van je notities over hetzelfde soort taak gaan, stelt een to-do een skill voor. Eerst worden je bestaande skills gecontroleerd:

- Een skill doet dat werk al: **Skill <skill> bijwerken** toont die skill met de inzichten uit je notities. Wijzigingen zijn gemarkeerd. Alleen **Skill bijwerken** past de skill aan.
- Een skill is verwant, maar doet iets anders: in de to-do staat in één regel hoe dat zit. **Skill maken** blijft ook beschikbaar.

Met **Niet nu** blijven je notities zoals ze zijn. Skills die je Machine voorstelt in Leren > Skills worden op dezelfde manier gecontroleerd.

## Vanuit een to-do

Vraag in een to-do om een skill en je Machine schrijft die daar. Open **Skill lezen** en klik daarna op **Skill maken** of, voor een bestaande skill, op **Skill bijwerken**. Er wordt niets geïnstalleerd voordat je dit doet. Daarna is de to-do **Gedaan**, tenzij er nog iets anders op wacht, zoals een antwoord dat verstuurd moet worden. In dat geval blijft de to-do open.

Heb je de skill in Leren > Skills afgewezen? De to-do vermeldt **Skill afgewezen** en blijft open, zodat je die zelf kunt afsluiten.

## Een skill delen

Deel een skill met een vriend of teamgenoot. Die kan de skill lezen en zelf kiezen of die deze installeert. Latere wijzigingen zijn alleen zichtbaar als je de skill opnieuw deelt.
