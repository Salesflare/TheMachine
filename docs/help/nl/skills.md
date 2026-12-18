---
title: Skills
area: getting-started
summary: How-to’s die je Machine volgt. Schrijf er zelf een, importeer ze vanuit Claude of ChatGPT, of zoek er een op ClawHub.
covers: learning:skills
code: skills.py, dashboard.html
order: 5
translated: 7b057a259adbf84c
---
Een skill leert je Machine hoe hij een bepaald soort taak uitvoert, zoals ‘vragen over prijzen beantwoorden’. Een skill bevat alleen instructies: hij verandert nooit wat je Machine mag doen.

## Zelf een skill schrijven

Ga naar **Leren** > **Skills** en kies **Nieuwe skill** of **Begin met een voorbeeld**. Vul **Naam**, **Wanneer gebruik je het** en **Instructies** in en kies **Opslaan**.

## Wanneer een skill wordt gebruikt

Je Machine koppelt automatisch de skill die past bij elke to-do die hij voorbereidt. De naam van die skill komt volledig overeen met die van het bord, project of de titel. Je andere skills worden er ook bij gebruikt. Zo volgt je Machine ook een skill voor dat soort werk, zoals antwoorden in een bepaald soort thread of een update in een CRM.

## Een skill zelfstandig uitvoeren

Kies bij een skill **Uitvoeren wanneer…** en geef aan waardoor de skill start, bijvoorbeeld ‘een klant meldt een bug’. Een vast ritme werkt ook, zoals ‘elke maandag om 9 uur’. Met **Testen** open je de skill in [Routines](routines.md) en test je hem met je eerdere berichten. Daar kun je **Probeer het met het nieuwste bericht** kiezen om de skill op een van je nieuwste berichten uit te voeren en het resultaat te bekijken. Er wordt niets verstuurd of opgeslagen. Je kunt ook een uitgeschakelde skill testen.

Met **Toevoegen** bewaar je de skill als routine die hem altijd volgt. Routines lezen alleen en bereiden concepten voor. Eindigt een skill met iets versturen of plaatsen, dan stopt hij bij een concept dat je zelf kunt versturen of plaatsen.

Als de routine zelfstandig is uitgevoerd, verschijnt een concept als to-do met het label **Van je routine**. Alle andere resultaten staan op de bijbehorende kaart in Routines. Kies **Pauzeren** of **Stoppen** in het ⋯-menu op de kaart, of schakel de skill uit om hem te stoppen.

## Een skill in een andere AI gebruiken

Vraag een [gekoppelde AI](ai-connections.md) om je actieve skills op te sommen of een skill op naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slashopdrachten tonen. Toegang om **Lezen** is voldoende.

Elke bron moet binnen het bereik van de koppeling vallen. Dat geldt ook voor gerelateerde berichten die tijdens de voorbereiding zijn gelezen, naast de berichten van de to-do zelf. Een skill die zowel Werk als Persoonlijk omvat, of een skill die je zelf hebt geschreven, heeft toegang tot beide nodig.

Uitgeschakelde skills, skills die op goedkeuring wachten, skills die op basis van notities zijn gemaakt en skills die op privé-, ontbrekende of niet-geregistreerde bronnen zijn gebaseerd, blijven op je Machine. Een antwoord is privé als de thread is gekoppeld aan een project met het label **Alleen jij**. Een gekoppelde AI leest door AI geschreven instructies als gegevens, ook nadat je ze hebt goedgekeurd.

## Importeren

Kies **Importeren**:

- Kies **Van Claude** of **Van ChatGPT** en daarna **Zoek mijn skills**. Er wordt in dat account gezocht, in de browser van je Machine.
- Of importeer zelf een skill: **Upload .skill of .zip**, **Upload een map** of **Plak een SKILL.md**.

Selecteer de skills die je wilt en kies **Selectie importeren**. Alleen instructies worden geïmporteerd, nooit scripts.

## Zoeken op ClawHub

Zoek skills die anderen hebben gepubliceerd. Lees een skill voordat je die installeert: ze zijn gemaakt door anderen, niet door The Machine.

## Vanuit je notities

Als veel van je notities over hetzelfde soort taak gaan, stelt een to-do een skill voor. Je Machine controleert eerst je bestaande skills:

- Voert een bestaande skill die taak al uit? **<skill> bijwerken** toont die skill met wat de notities eraan toevoegen. Wijzigingen zijn gemarkeerd. Alleen **Skill bijwerken** past de skill aan.
- Is een skill verwant, maar toch anders? De to-do legt in één regel uit hoe, en biedt ook **Skill maken** aan.

Met **Niet nu** laat je de notities zoals ze zijn. Skills die je Machine voorstelt in Leren > Skills worden op dezelfde manier gecontroleerd.

## Vanuit een to-do

Vraag in een to-do om een skill en je Machine schrijft die daar. Open **Skill lezen** en kies daarna **Skill maken** (of **Skill bijwerken** als je er al een hebt). Er wordt niets geïnstalleerd voordat je dat doet. Heb je de skill in Leren > Skills afgewezen? Dan toont de to-do **Skill afgewezen** en blijft die open totdat je hem sluit.

## Een skill delen

Deel een skill met een vriend of collega. Die kan de skill lezen en zelf kiezen of hij hem installeert. Latere wijzigingen zijn alleen beschikbaar als je de skill opnieuw deelt.
