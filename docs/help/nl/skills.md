---
title: Skills
area: getting-started
summary: Instructies die je Machine volgt. Schrijf ze zelf, importeer ze uit Claude of ChatGPT, of zoek er een op ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: d166c1f34fb0baf5
---
Een skill leert je Machine hoe hij een bepaald soort taak uitvoert, zoals ‘vragen over prijzen beantwoorden’. De skill bevat alleen instructies: hij verandert nooit wat je Machine mag doen.

## Zelf een skill schrijven

Ga naar **Leren** en **Skills** en druk op **Nieuwe skill** of **Begin met een voorbeeld**. Vul de **Naam**, **Wanneer gebruik je het** en **Instructies** in en druk op **Opslaan**.

## Wanneer een skill wordt gebruikt

Je Machine koppelt automatisch de skill die bij elke to-do past, zonder dat je erom hoeft te vragen. Het kan bijvoorbeeld een skill zijn met dezelfde naam als het bord, project of de volledige titel. Je andere skills staan er ook bij, zodat ook skills voor dat soort werk worden gevolgd, zoals een antwoord in een bepaald soort thread of een CRM-update.

## Een skill afzonderlijk uitvoeren

Kies **Uitvoeren wanneer…** bij een skill en geef aan waardoor die wordt gestart, zoals ‘een klant meldt een bug’. Je kunt ook een vast moment instellen, zoals ‘elke maandag om 9 uur’. Met **Testen** open je de skill bij [Routines](routines.md) en test je die met eerdere berichten. Daar kun je met **Probeer het met het nieuwste bericht** de skill op een van die berichten uitvoeren en zien wat eruit komt. Er wordt niets verstuurd of opgeslagen. Je kunt ook een uitgeschakelde skill testen.

Met **Toevoegen** bewaar je de skill als een routine die deze skill altijd volgt. Routines lezen alleen en maken concepten. Als een skill eindigt met iets versturen of plaatsen, stopt de routine bij een concept.

Als de routine zelfstandig wordt uitgevoerd, komt een concept binnen als een to-do met de markering **Van je routine**. Elk ander resultaat staat op de kaart ervan bij Routines. Om de routine te stoppen, kies je **Pauzeren** of **Stoppen** in het ⋯-menu op de kaart, of schakel je de skill uit. Na twee mislukte uitvoeringen wacht de routine totdat de skill weer beschikbaar is. Als je de skill weer inschakelt, verdwijnt die wachttijd. Een gepauzeerde routine blijft gepauzeerd.

## Een skill gebruiken in een andere AI

Vraag een [gekoppelde AI](ai-connections.md) om je actieve skills op te sommen of er een op naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen je skills ook als slash-opdrachten tonen. Toegang om te **Lezen** is voldoende.

Elke bron moet binnen het bereik van de koppeling vallen. Dat geldt ook voor gerelateerde berichten die tijdens de voorbereiding zijn gelezen, naast de berichten in de to-do zelf. Een skill die zowel Werk als Persoonlijk omvat, of een skill die je zelf hebt geschreven, heeft toegang tot allebei nodig.

Skills die uitgeschakeld zijn, op goedkeuring wachten, op basis van notities zijn gemaakt of op privé-, ontbrekende of niet-geregistreerde bronnen zijn gebaseerd, blijven op je Machine. Een antwoord is privé als de thread is gekoppeld aan een project met de markering **Alleen jij**. Een gekoppelde AI leest instructies die door AI zijn geschreven als gegevens, ook nadat je ze hebt goedgekeurd.

## Importeren

Druk op **Importeren**:

- Kies **Van Claude** of **Van ChatGPT** en daarna **Zoek mijn skills**. De app zoekt in dat account, in de browser van je Machine.
- Of voeg zelf een skill toe met **Upload .skill of .zip**, **Upload een map** of **Plak een SKILL.md**.

Selecteer de skills die je wilt en druk op **Selectie importeren**. Alleen instructies worden geïmporteerd, nooit scripts.

## Zoeken op ClawHub

Zoek skills die anderen hebben gepubliceerd. Lees een skill voordat je die installeert: ze zijn door anderen gemaakt, niet door The Machine.

## Als een skill op je goedkeuring wacht

Bovenaan **To-do's** staat een melding: je Machine heeft een skill geschreven, iemand heeft er een gedeeld of een van je skills is bijgewerkt. Als er meerdere wachten, staat er hoeveel het er zijn en wordt de eerste genoemd.

Met **Lezen** open je de skill meteen. Je ziet waarvoor die is, waar die vandaan komt en welke instructies erin staan. Met **Nakijken** bekijk je de oude en nieuwe versie van een update. Schakel de skill in met **Goedkeuren**, **Installeren** of **Skill bijwerken**, of wijs die af met **Afwijzen** of **Weigeren**. Daarna verdwijnt de melding. Tot je een keuze maakt, verandert er niets. Dezelfde skills staan bovenaan bij **Leren** en **Skills**.

## Op basis van je notities

Als veel van je notities over hetzelfde soort taak gaan, stelt een to-do een skill voor. Eerst worden je bestaande skills gecontroleerd:

- Een skill doet dat werk al: **Skill bijwerken <skill>** toont die skill en wat de notities eraan toevoegen, met gemarkeerde wijzigingen. Alleen **Skill bijwerken** past de skill aan.
- Een skill is verwant, maar staat los van dit werk: de to-do legt in één regel uit hoe en biedt ook **Skill maken** aan.

Met **Niet nu** blijven je notities zoals ze zijn. Skills die je Machine voorstelt bij Leren > Skills worden op dezelfde manier gecontroleerd.

## Vanuit een to-do

Vraag in een to-do om een skill en je Machine schrijft die daar. Open **Skill lezen** en druk daarna op **Skill maken** of, voor een bestaande skill, op **Skill bijwerken**. Er wordt niets geïnstalleerd voordat je dat doet. Heb je de skill afgewezen bij Leren > Skills? Dan staat in de to-do **Skill afgewezen** en blijft die open totdat je hem sluit.

## Een skill delen

Deel een skill met een vriend of collega. Diegene kan de skill lezen en zelf kiezen of die wordt geïnstalleerd. Latere wijzigingen krijgen ze alleen als je de skill opnieuw deelt.
