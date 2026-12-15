---
title: Skills
area: settings
summary: How-to's die je Machine volgt. Schrijf ze zelf, importeer ze vanuit Claude of ChatGPT, of zoek er een op ClawHub.
covers: settings:skills
code: skills.py, dashboard.html
order: 4
translated: 4c609a7b052d0a1f
---
Een skill leert je Machine hoe hij een bepaald soort taak uitvoert, zoals "vragen over prijzen beantwoorden". Een skill bevat alleen instructies: hij verandert nooit wat je Machine mag doen.

## Zelf een skill schrijven

Ga naar **Instellingen** en **Skills** en kies **Nieuwe skill** of **Begin met een voorbeeld**. Vul **Naam**, **Wanneer gebruik je het** en **Instructies** in en kies **Opslaan**.

## Wanneer een skill wordt gebruikt

Je Machine koppelt automatisch de skill die past bij elke to-do die hij voorbereidt, zonder dat je erom hoeft te vragen: een skill met dezelfde naam als het bord, project of de volledige titel. Je andere skills worden ook meegenomen. Zo volgt je Machine bijvoorbeeld ook een skill voor een antwoord in een bepaald soort gespreksthread of voor een update in je CRM.

## Een skill afzonderlijk uitvoeren

Kies **Uitvoeren wanneer…** bij een skill en geef aan wat de uitvoering start, zoals "een klant meldt een bug". Je kunt ook een vast ritme instellen, zoals "elke maandag om 9 uur". Met **Testen** open je de skill bij [Routines](routines.md) en test je hem aan de hand van eerdere berichten. Kies daar **Probeer het met het nieuwste bericht** om de skill op een van die berichten toe te passen en het resultaat te bekijken. Er wordt niets verstuurd of opgeslagen. Je kunt ook een uitgeschakelde skill testen.

Met **Toevoegen** maak je er een routine van die deze skill altijd volgt. Routines lezen alleen en maken concepten klaar. Eindigt een skill met iets versturen of plaatsen, dan maakt hij alleen een concept voor je.

Als een routine zelfstandig is uitgevoerd, verschijnt een concept als to-do met het label **Van je routine**. Elk ander resultaat staat op de bijbehorende kaart bij Routines. Je kunt de routine stoppen via **Pauzeren** of **Stoppen** in het ⋯-menu op de kaart, of door de skill uit te schakelen.

## Een skill gebruiken in een andere AI

Vraag een [gekoppelde AI](ai-connections.md) om je actieve skills op te sommen of een skill op naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-commando's tonen. Toegang om te **Lezen** is voldoende.

Elke bron moet binnen het bereik van de koppeling vallen. Dat geldt ook voor gerelateerde berichten die de voorbereiding heeft gelezen, naast de berichten van de to-do zelf. Een skill die zowel Werk als Persoonlijk omvat, of een skill die je rechtstreeks in Instellingen hebt geschreven, heeft toegang tot beide nodig.

Skills die uitgeschakeld zijn, nog op goedkeuring wachten, op basis van notities zijn gemaakt of afhangen van privé-, ontbrekende of niet-opgenomen bronnen, blijven op je Machine. Een antwoord is privé als de thread is gekoppeld aan een project met het label **Alleen jij**. Een gekoppelde AI leest instructies die door AI zijn geschreven als gegevens, ook nadat je ze hebt goedgekeurd.

## Importeren

Kies **Importeren**:

- Kies **Van Claude** of **Van ChatGPT** en daarna **Zoek mijn skills**. De functie zoekt in dat account, in de browser van je Machine.
- Of importeer zelf een skill: **Upload .skill of .zip**, **Upload een map** of **Plak een SKILL.md**.

Selecteer de skills die je wilt en kies **Selectie importeren**. Alleen instructies worden geïmporteerd, nooit scripts.

## Zoeken op ClawHub

Zoek naar skills die anderen hebben gepubliceerd. Lees een skill voordat je hem installeert: ze zijn gemaakt door anderen, niet door The Machine.

## Vanuit je notities

Als veel van je notities over hetzelfde soort taak gaan, stelt een to-do een skill voor. Eerst worden je bestaande skills gecontroleerd:

- Een skill doet dit werk al: met **Update <skill>** bekijk je die skill en wat de notities eraan toevoegen. Wijzigingen zijn gemarkeerd. Alleen **Skill bijwerken** past de skill aan.
- Een skill sluit erbij aan, maar doet iets anders: de to-do legt in één regel uit hoe en biedt ook **Skill maken** aan.

Met **Niet nu** blijven de notities ongewijzigd. Skills die je Machine voorstelt via Instellingen > Skills worden op dezelfde manier gecontroleerd.

## Vanuit een to-do

Vraag in een to-do om een skill en je Machine schrijft hem daarin. Open **Skill lezen** en kies daarna **Skill maken** of, voor een bestaande skill, **Skill bijwerken**. Er wordt niets geïnstalleerd voordat je dat doet. Heb je de skill in plaats daarvan afgewezen via Instellingen > Skills? Dan staat er **Skill afgewezen** in de to-do, die open blijft totdat je hem sluit.

## Een skill delen

Deel een skill met een vriend of teamgenoot. Die kan hem lezen en zelf kiezen of hij de skill installeert. Latere wijzigingen krijgen ze alleen te zien als je de skill opnieuw deelt.
