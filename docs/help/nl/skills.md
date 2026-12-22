---
title: Skills
area: getting-started
summary: Instructies die je Machine volgt. Schrijf ze zelf, importeer ze vanuit Claude of ChatGPT of zoek er een op ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: 664eb2f74e585a9b
---
Een skill leert je Machine hoe hij een bepaald soort taak uitvoert, zoals "vragen over prijzen beantwoorden". De skill bevat alleen instructies: hij verandert nooit wat je Machine mag doen.

## Zelf een skill schrijven

Ga naar **Leren** > **Skills** en kies **Nieuwe skill** of **Begin met een voorbeeld**. Vul **Naam**, **Wanneer gebruik je het** en **Instructies** in en kies **Opslaan**.

## Wanneer een skill wordt gebruikt

Je Machine kiest voor elke to-do die hij voorbereidt automatisch de skill die erbij past, zonder dat je erom hoeft te vragen. Dat kan bijvoorbeeld een skill zijn met de volledige naam van het bord, project of de titel. Je andere skills staan er ook bij. Daardoor volgt je Machine ook een skill voor dat soort werk, zoals een antwoord in een bekend soort gesprek of een CRM-update.

## Een skill afzonderlijk uitvoeren

Kies bij een skill **Uitvoeren wanneer…** en geef aan wat de uitvoering start, zoals "een klant meldt een bug". Je kunt ook een ritme instellen, zoals "elke maandag om 9 uur". Met **Testen** open je de skill bij [Routines](routines.md) en test je hem met je eerdere berichten. Kies daar **Probeer het met het nieuwste bericht** om de skill op een van die berichten toe te passen en het resultaat te bekijken. Er wordt niets verstuurd of opgeslagen. Je kunt ook een uitgeschakelde skill testen.

Met **Toevoegen** maak je er een routine van die deze skill altijd volgt. Routines lezen alleen berichten en maken concepten. Eindigt een skill met iets versturen of plaatsen, dan wordt dat een concept voor jou.

Als de routine zelfstandig wordt uitgevoerd, krijg je een concept als to-do met het label **Van je routine**. Andere resultaten vind je op de kaart van de routine in Routines. Kies **Pauzeren** of **Stoppen** in het ⋯-menu van de kaart, of schakel de skill uit om de routine te stoppen. Na twee mislukte uitvoeringen wacht de routine tot de skill weer beschikbaar is. Als je de skill weer inschakelt, wordt dat wachten opgeheven. Een routine die je hebt gepauzeerd, blijft gepauzeerd.

## Een skill gebruiken in een andere AI

Vraag een [gekoppelde AI](ai-connections.md) om je actieve skills weer te geven of er een op naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-commando's tonen. Toegang om te **Lezen** is voldoende.

Elke bron moet binnen het bereik van de koppeling vallen. Dat geldt ook voor gerelateerde berichten die de voorbereiding heeft gelezen, buiten de berichten van de to-do zelf. Een skill die zowel Werk als Persoonlijk omvat, of een skill die je zelf hebt geschreven, heeft toegang tot beide nodig.

Skills die uitgeschakeld zijn, op goedkeuring wachten, op basis van notities zijn gemaakt of op privé-, ontbrekende of niet-opgenomen bronnen zijn gebaseerd, blijven op je Machine. Een antwoord is privé als de bijbehorende thread gekoppeld is aan een project voor **Alleen jij**. Een gekoppelde AI leest instructies die door AI zijn geschreven als gegevens, ook nadat je ze hebt goedgekeurd.

## Importeren

Kies **Importeren**:

- Kies **Van Claude** of **Van ChatGPT** en daarna **Zoek mijn skills**. Er wordt in dat account gezocht, in de browser van je Machine.
- Of importeer zelf een skill: **Upload .skill of .zip**, **Upload een map** of **Plak een SKILL.md**.

Selecteer de skills die je wilt en kies **Selectie importeren**. Alleen instructies worden geïmporteerd, nooit scripts.

## Zoeken op ClawHub

Zoek skills die anderen hebben gepubliceerd. Lees een skill voordat je hem installeert: ze zijn door anderen gemaakt, niet door The Machine.

## Vanuit je notities

Als veel van je notities over hetzelfde soort taak gaan, stelt een to-do een skill voor. Eerst worden je bestaande skills gecontroleerd:

- Voert een skill die taak al uit? Dan toont **Skill bijwerken: <skill>** die skill met wat de notities eraan toevoegen. Wijzigingen zijn gemarkeerd. Alleen **Skill bijwerken** past de skill aan.
- Is een skill verwant, maar toch anders? Dan legt de to-do dat in één regel uit en biedt hij nog steeds **Skill maken** aan.

Met **Niet nu** blijven de notities zoals ze zijn. Skills die je Machine voorstelt in Leren > Skills worden op dezelfde manier gecontroleerd.

## Vanuit een to-do

Vraag in een to-do om een skill en je Machine schrijft die daar. Open **Skill lezen** en kies daarna **Skill maken** of **Skill bijwerken** als je er al een hebt. Er wordt niets geïnstalleerd voordat je dat doet. Heb je de skill in Leren > Skills afgewezen? Dan staat **Skill afgewezen** in de to-do en blijft die open totdat je hem sluit.

## Een skill delen

Deel een skill met een vriend of teamgenoot. Die kan de skill lezen en zelf kiezen of die hem installeert. Als je de skill later bewerkt, krijgt die persoon de wijzigingen alleen als je de skill opnieuw deelt.
