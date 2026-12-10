---
title: Skills
area: settings
summary: How-to's die je Machine volgt. Schrijf ze zelf, importeer ze vanuit Claude of ChatGPT, of zoek er een op ClawHub.
covers: settings:skills
code: skills.py, dashboard.html
order: 4
translated: 20150e81b7e700f7
---
Een skill leert je Machine hoe hij een bepaald soort taak uitvoert, zoals ‘vragen over prijzen beantwoorden’. Een skill bevat alleen instructies. Hij verandert nooit wat je Machine mag doen.

## Schrijf er een

Ga naar **Instellingen** > **Skills** en klik op **Nieuwe skill** of **Begin met een voorbeeld**. Vul **Naam**, **Wanneer gebruik je het** en **Instructies** in en klik op **Opslaan**.

## Wanneer een skill wordt gebruikt

Voor elke to-do die je Machine voorbereidt, kiest hij automatisch de skill die erbij past. Dat kan een skill zijn met precies de naam van het bord, project of de to-do. Je andere skills staan er ook bij, zodat je Machine ook die volgt als ze bij het werk passen, bijvoorbeeld een reactie in een bepaald soort thread of een update in een CRM.

## Een skill gebruiken in een andere AI

Vraag een [gekoppelde AI](ai-connections.md) om je actieve skills te tonen of een skill bij naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-opdrachten tonen. Toegang om te **Lezen** is genoeg.

Elke bron moet binnen het bereik van de koppeling vallen. Dat geldt ook voor gerelateerde berichten die tijdens de voorbereiding zijn gelezen, buiten de berichten van de to-do zelf. Een skill die zowel Werk als Persoonlijk beslaat, of een skill die je rechtstreeks in Instellingen hebt geschreven, heeft toegang tot beide nodig.

Skills die uitstaan, nog op goedkeuring wachten, op basis van notities zijn gemaakt of afhangen van privébronnen, ontbrekende bronnen of niet-opgenomen bronnen, blijven op je Machine. Een reactie is privé als de thread gekoppeld is aan een project voor **Alleen jij**. Een gekoppelde AI leest instructies die door AI zijn geschreven als gegevens, ook nadat je ze hebt goedgekeurd.

## Importeren

Klik op **Importeren**:

- Klik op **Van Claude** of **Van ChatGPT** en daarna op **Zoek mijn skills**. De app zoekt in dat account, in de browser van je Machine.
- Of importeer zelf een skill: **Upload .skill of .zip**, **Upload een map** of **Plak een SKILL.md**.

Selecteer de skills die je wilt en klik op **Selectie importeren**. Alleen instructies worden geïmporteerd, geen scripts.

## Zoeken op ClawHub

Zoek naar skills die anderen hebben gepubliceerd. Lees een skill voordat je hem installeert. Hij is gemaakt door iemand anders, niet door The Machine.

## Vanuit je notities

Als veel van je notities over hetzelfde soort taak gaan, stelt een to-do een skill voor. Eerst controleert hij je bestaande skills:

- Een bestaande skill doet dat werk al: **Update <skill>** toont die skill met wat de notities eraan toevoegen. Wijzigingen zijn gemarkeerd. Alleen **Skill bijwerken** past de skill aan.
- Een bestaande skill is verwant, maar doet iets anders: in de to-do staat in één zin hoe dat zit. Je kunt nog steeds **Skill maken** kiezen.

Met **Niet nu** blijven de notities zoals ze zijn. Skills die je Machine voorstelt via Instellingen > Skills worden op dezelfde manier gecontroleerd.

## Vanuit een to-do

Vraag in een to-do om een skill en je Machine schrijft die daar. Open **Skill lezen** en klik daarna op **Skill maken** of, als je de skill al hebt, op **Skill bijwerken**. Er wordt niets geïnstalleerd voordat je dat doet. Heb je de skill afgewezen via Instellingen > Skills? Dan staat er **Skill afgewezen** in de to-do. Die blijft open totdat je hem sluit.

## Een skill delen

Deel een skill met een vriend of collega. Die kan hem lezen en zelf kiezen of hij hem installeert. Latere wijzigingen worden alleen gedeeld als je de skill opnieuw deelt.
