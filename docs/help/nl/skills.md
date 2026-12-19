---
title: Skills
area: getting-started
summary: Handleidingen die je Machine volgt. Schrijf er zelf een, importeer er een van Claude of ChatGPT, of zoek er een op ClawHub.
covers: learning:skills
code: skills.py, dashboard.html
order: 5
translated: aa49a6397bc05fb4
---
Een skill leert je Machine hoe hij een bepaald soort taak uitvoert, zoals ‘vragen over prijzen beantwoorden’. Een skill bevat alleen instructies: hij verandert nooit wat je Machine mag doen.

## Zelf een skill schrijven

Druk in **Leren** op **Skills** en kies **Nieuwe skill** of **Begin met een voorbeeld**. Geef de skill een **Naam**, beschrijf **Wanneer gebruik je het** en voeg de **Instructies** toe. Druk daarna op **Opslaan**.

## Wanneer een skill wordt gebruikt

Je Machine voegt automatisch de skill toe die past bij elke to-do die hij voorbereidt, zonder dat je erom hoeft te vragen. Dat is een skill waarvan de naam volledig overeenkomt met het bord, project of de titel. Je andere skills worden ook toegevoegd. Zo volgt je Machine ook een skill voor dat soort werk, zoals een reactie in een bepaald soort gesprek of een update in een CRM.

## Een skill afzonderlijk uitvoeren

Kies **Uitvoeren wanneer…** bij een skill en geef aan wat de uitvoering start, zoals ‘een klant meldt een bug’. Je kunt ook een vast ritme instellen, zoals ‘elke maandag om 9 uur’. Met **Testen** open je de skill bij [Routines](routines.md) en test je hem met je eerdere berichten. Daar volgt **Probeer het met het nieuwste bericht** de skill voor een van die berichten en zie je het resultaat. Er wordt niets verstuurd of opgeslagen. Je kunt ook een uitgeschakelde skill testen.

Met **Toevoegen** bewaar je de skill als een routine die deze skill altijd volgt. Routines lezen alleen en maken concepten. Als een skill iets verstuurt of plaatst, stopt de routine bij een concept dat je zelf kunt versturen of plaatsen.

Als een routine zelfstandig wordt uitgevoerd, verschijnt een concept als to-do met de markering **From your routine**. Elk ander resultaat staat op de kaart van de routine. Kies **Pauzeren** of **Stoppen** in het ⋯-menu van de kaart, of schakel de skill uit om de routine te stoppen. Na twee mislukte uitvoeringen wacht de routine tot de skill weer beschikbaar is. Als je de skill weer inschakelt, wordt dat wachten opgeheven. Een routine die je hebt gepauzeerd, blijft gepauzeerd.

## Een skill gebruiken in een andere AI

Vraag een [gekoppelde AI](ai-connections.md) om je actieve skills op te sommen of er een op naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-opdrachten tonen. Toegang tot **Lezen** is voldoende.

Elke bron moet binnen het bereik van de koppeling vallen. Dat geldt ook voor gerelateerde berichten die tijdens de voorbereiding zijn gelezen, buiten de berichten van de to-do zelf. Een skill die zowel Werk als Privé omvat, of een skill die je zelf hebt geschreven, vereist toegang tot beide.

Skills die uitgeschakeld zijn, op goedkeuring wachten, op basis van notities zijn gemaakt of gebaseerd zijn op privébronnen, ontbrekende bronnen of niet-geregistreerde bronnen, blijven op je Machine. Een reactie is privé als de bijbehorende thread aan een project met **Alleen jij** is gekoppeld. Een gekoppelde AI leest instructies die door AI zijn geschreven als gegevens, ook nadat je ze hebt goedgekeurd.

## Importeren

Druk op **Importeren**:

- Kies **Van Claude** of **Van ChatGPT** en daarna **Zoek mijn skills**. De app zoekt in dat account, in de browser van je Machine.
- Je kunt ook zelf een skill toevoegen: **Upload .skill of .zip**, **Upload een map** of **Plak een SKILL.md**.

Selecteer de skills die je wilt en druk op **Selectie importeren**. Alleen instructies worden geïmporteerd, nooit scripts.

## Zoeken op ClawHub

Zoek skills die anderen hebben gepubliceerd. Lees een skill voordat je die installeert. Ze zijn door anderen gemaakt, niet door The Machine.

## Vanuit je notities

Als veel van je notities over hetzelfde soort taak gaan, stelt een to-do een skill voor. Je Machine controleert eerst je skills:

- Voert een bestaande skill die taak al uit? Dan toont **Update <skill>** die skill met wat de notities eraan toevoegen. Wijzigingen zijn gemarkeerd. Alleen **Skill bijwerken** past de skill aan.
- Heeft een skill ermee te maken, maar is het een aparte taak? Dan legt de to-do in één regel uit hoe dat zit en biedt hij nog steeds **Skill maken** aan.

Met **Niet nu** blijven de notities zoals ze zijn. Skills die je Machine voorstelt via Leren > Skills, worden op dezelfde manier gecontroleerd.

## Vanuit een to-do

Vraag in een to-do om een skill en je Machine schrijft die daar. Open **Skill lezen** en druk op **Skill maken** (of op **Skill bijwerken** als je er al een hebt). Er wordt niets geïnstalleerd voordat je dat doet. Heb je de skill afgewezen via Leren > Skills? Dan toont de to-do **Skill afgewezen** en blijft hij open totdat je hem sluit.

## Een skill delen

Deel een skill met een vriend of teamgenoot. Die kan de skill lezen en zelf kiezen of die hem installeert. Latere wijzigingen krijgen ze alleen als je de skill opnieuw deelt.
