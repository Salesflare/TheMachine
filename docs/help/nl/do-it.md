---
title: Doe het en wat er wordt verstuurd
area: cards
summary: Met Doe het bereidt je Machine het werk voor. Er wordt niets verstuurd, betaald of gewijzigd totdat je die stap goedkeurt.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 0bb6454852920166
---
## Wat Doe het doet

**Doe het** vraagt je Machine om de to-do voor te bereiden: een antwoord opstellen, iets opzoeken of een formulier invullen. Hij gebruikt je eigen accounts en zijn eigen browser, net als jij.

Bij een to-do om iets te kopen kan **Doe het** [producten zoeken met Shop](shop.md). Je kiest een product en controleert daarna je bestelling en betaalt bij het afrekenen.

De knop zegt wat hij schrijft: **Reactie schrijven** voor een antwoord op een e-mail of chatbericht, **E-mail schrijven** of **Bericht schrijven** voor een nieuw bericht en **Schrijven** voor een document. Voor iets anders, zoals een boeking, betaling of formulier, staat er **Doe het**. Hij bereidt het alleen voor: je controleert het voordat er iets wordt verstuurd.

Een formulier invullen of een stappenwizard doorlopen gaat sneller: een snel model klikt en typt de waarden, en je Machine controleert het resultaat. Dat model typt nooit een wachtwoord of code en stopt voordat hij ergens op klikt om iets te versturen, betalen of verwijderen.

Terwijl hij in zijn browser werkt, toont de to-do en de bijbehorende chat die pagina live, ook tussen stappen door, tot hij daar klaar is. Klik op de afbeelding om de browser te openen. In de to-do wordt de afbeelding groter geopend, met **Stoppen**: één druk beëindigt die uitvoering meteen.

Voordat hij een opvolgbericht verstuurt of iets overdraagt, controleert hij of er nieuwere reacties zijn, ook van een teamgenoot. Als iemand het al heeft afgehandeld, staat dat in de to-do. Als hij een document of pagina heeft gewijzigd, bevat de to-do een link ernaartoe.

Als een moeilijke taak op een site of in een workflow lukt, bewaart je Machine de stappen als skill, zonder iemands gegevens. Latere to-do's op die site krijgen die stappen als leidraad, nooit als toestemming: versturen of betalen wacht nog steeds op jou. Je vindt ze onder **Leren > Skills**, met het label **Geleerd van een taak**.

Als de stappen van zo'n skill bij drie to-do's achter elkaar niet meer werken, schakelt je Machine hem uit. Dat blijft zo tot een latere to-do laat zien wat nu wel werkt, of totdat je hem weer inschakelt.

## Er wordt niets verstuurd voordat je akkoord geeft

- Een antwoord komt terug als concept. Met **Nakijken en versturen** open je het om het aan te passen. Het wordt pas verstuurd als je op **Nu versturen** drukt (of op Ctrl+Enter, ⌘Enter op een Mac).
- Op de knop staat **Versturen…** terwijl je wijzigingen worden opgeslagen en het versturen begint. Als opslaan mislukt, verschijnt de knop weer en vertelt het venster waarom.
- Staan er twee of meer e-mails in één to-do? Dan kun je ze in de chat van de to-do allemaal met één knop nakijken. Elke e-mail verschijnt na elkaar met **Volgende**. Bij de laatste stap worden ze allemaal verstuurd. Een e-mail wordt pas als verstuurd weergegeven nadat hij is verzonden.
- Een e-mail wordt getoond zoals hij eruitziet, met vetgedrukte tekst, lijsten en links. Een bericht in Slack of een chatbericht is platte tekst.
- Met **Wijzigingen vragen** in hetzelfde venster geef je aan wat je wilt aanpassen. Je Machine maakt dan een nieuw concept.
- Een antwoord beantwoordt de nieuwste e-mail in de thread. De bron van de to-do opent die e-mail.
- Een stap waarmee iets definitief wordt vastgelegd, zoals indienen, betalen of boeken, wacht op je bevestiging of totdat je erom vraagt in de chat. Als je één stap bevestigt, blijven de andere wachten. De to-do wordt pas gesloten als elke stap is afgerond.
- De to-do en de bijbehorende chat laten zien wat zo'n stap verstuurt voordat je erop tikt. Bij een agenda-uitnodiging zie je de titel, tijd, gasten en of er een meetinglink wordt toegevoegd.
- **Al gedaan** boven een stap linkt naar een andere to-do die hetzelfde al heeft gedaan: hetzelfde factuurnummer betaald, dezelfde reservering geboekt of hetzelfde evenement, issue, dezelfde opmerking of hetzelfde document toegevoegd. **Geprobeerd …, uitkomst onbekend** betekent dat een eerdere poging daar niet is bevestigd. Je Machine controleert het voordat hij het opnieuw probeert. Alleen een overeenkomend bedrag, een overeenkomende begunstigde of vergelijkbare tekst is nooit genoeg om dit te tonen. Bij terugkerende to-do's wordt dit ook nooit getoond. Je kunt de stap nog steeds bevestigen.
- Bij het zoeken naar een tijd kijkt hij naar de agenda's die zijn gekoppeld: voordat hij tijden voor die dagen voorstelt, leest hij je afspraken.
- Een concept in de chat van een to-do wordt nooit verstuurd in hetzelfde bericht waarin het is opgesteld.
- Totdat je akkoord geeft, wacht de to-do onder **Voor jou** als **Klaargezet**. In de lijst staat één keer dat er niets wordt verstuurd totdat je akkoord geeft. **Klaargezet** betekent dat een concept of resultaat klaarstaat om goed te keuren. Als het werk eindigt zonder resultaat omdat hij jou nodig heeft, bijvoorbeeld voor een beslissing, ontbrekend gegeven, login of keuze, staat er **Wacht op jou**, met een regel waarin staat wat hij nodig heeft. Dat geldt ook als hij alleen antwoord heeft gegeven of iets heeft uitgelegd ("Beantwoord. Nog niets gedaan."), met **Doe het** als eerste optie. Hetzelfde geldt voor de melding en het ochtendoverzicht. Er staat pas dat een concept is verstuurd nadat dat ook echt is gebeurd.
- Een concept dat nog niet gebruikt kan worden, zoals een voorstel zonder prijs, krijgt ook het label **Wacht op jou**. De vraag staat erbij en **Antwoorden** brengt je ernaartoe. Het concept blijft staan, met **Versturen** onder **⋯** of **Concept kopiëren** boven de knoppen. Vul zelf aan wat ontbreekt en de status wordt weer **Klaargezet**.
- Bij een ontvangstbevestiging die alleen belooft dat het werk nog wordt gedaan ("Ik kom bij je terug met de offerte"), staat **Wacht op jou**: "Ontvangstbevestiging klaar. Nog te doen: de offerte versturen." **Versturen** staat nog steeds vooraan en de to-do blijft daarna open.
- Een concept dat zo verstuurd kan worden, blijft **Klaargezet**. Als één punt nog beter kan, staat dat erbij: "Het concept is klaar. Eén vraag: …".
- Van een lang concept worden de eerste 3 regels getoond. Met **Meer tonen** of door op de tekst te tikken, open je de rest. Met **Nakijken en versturen** zie je altijd alles.

Als twee aanpakken allebei geschikt zijn, kun je onder het concept **Andere aanpak** kiezen om de tweede te lezen. Met **Dit concept gebruiken** vervang je het eerste concept. Daarna kun je het zoals gewoonlijk nakijken, aanpassen of versturen. De meeste concepten hebben maar één aanpak.

Bij **Wijzigingen vragen** staan soms een paar voorgestelde aanpassingen onder het tekstvak. Tik op een suggestie om die meteen aan te vragen, net als wanneer je zelf een instructie typt en opslaat. Typ je eigen instructie als je iets anders wilt vragen. Met geen van beide stappen wordt het bericht verstuurd.

Afhankelijk van de bron kan hij een e-mail, een privébericht in Slack of een bericht in WhatsApp, Telegram, LinkedIn of X versturen. In het artikel over elke koppeling staat wat die kan versturen.

## Een e-mail bewerken

- Gebruik de knoppen boven de tekst, of `Ctrl B` voor vet, `Ctrl I` voor cursief en `Ctrl K` voor een link (`⌘` op een Mac). Er zijn ook knoppen voor een opsomming en een genummerde lijst.
- Een link moet beginnen met https://. Gekopieerde tekst wordt als platte tekst geplakt, zonder kleuren of afbeeldingen.
- Opmaak die een e-mail niet kan behouden, wordt eerst verwijderd. Het bericht laat zien hoe het wordt verstuurd. Druk nogmaals op **Nu versturen** om het te versturen.
- De e-mail wordt precies zo verstuurd als hij wordt getoond, met een kopie in platte tekst voor e-mailapps die geen opmaak weergeven.

## Als het niet lukt

- "Dit kan hier niet worden verstuurd." betekent dat je het concept met **Concept kopiëren** kopieert en zelf verstuurt.
- Bij een concept voor een webpagina, zoals een formulier of bericht, staat **Doe het**: je Machine vult de pagina in zijn browser in en dient het formulier in nadat je erop tikt.
- Bij **Wacht op jou** zonder iets dat al verstuurd, geopend of gelezen kan worden, staat **Antwoorden** vooraan. Vertel wat er nodig is, dan gaat hij verder. Bij een stap die je alleen zelf kunt uitvoeren, zoals een betaling bij je bank, staat **Als gedaan markeren**.
- **Heeft je hulp nodig** betekent dat hij een vraag heeft: **Antwoorden**. **Vastgelopen** betekent dat hij zonder vraag is gestopt. In de to-do staat waarom.
- Heb je meer dan één ding gevraagd? Elke vraag heeft eigen opties of een kort veld, soms al ingevuld met je antwoord van de vorige keer. Met **Antwoorden** verstuur je ze allemaal tegelijk.
- Heeft iemand je om informatie of bestanden gevraagd? Dan maakt hij een conceptantwoord met wat hij heeft gevonden en vraagt hij je alleen om de rest.
- Ontbreekt er iets waar alleen jij toegang toe hebt? Dan vraagt hij je erom en maakt hij alleen een concept van wat zonder dat gegeven verstuurd kan worden, zoals een antwoord waarin je een datum bevestigt. Hij maakt geen antwoord dat alleen zegt dat het nog komt.
- Met **Opnieuw proberen** voert hij de taak nog een keer uit. Met **Wijzigingen vragen** vraag je om iets anders. Bij een vastgelopen to-do staat **Opnieuw proberen** vooraan. Met **Details** zie je wat hij heeft geprobeerd.
- Is hij vastgelopen omdat de uitvoering zelf mislukte? Nadat je Machine is bijgewerkt, probeert hij die to-do automatisch nog een keer.
- Een mislukte uitvoering probeert hij maximaal twee keer automatisch opnieuw. Daarna wacht hij op iets nieuws, zoals een nieuw bericht of iets wat je in zijn chat zegt, of op **Opnieuw proberen**.
- Als de AI-dienst overbelast is of even niet reageert, staat dat in de to-do. Hij gaat verder met een werkende terugvaloptie die je hebt ingesteld. Zonder zo'n optie probeert hij het binnen enkele seconden opnieuw en daarna met langere tussenpozen, tot zes uur lang, zonder de gebruikelijke nieuwe pogingen. Lukt verdergaan dan nog steeds niet, gebruik dan **Opnieuw proberen**.
- Tijdens de voorbereiding staat er in de to-do in gewone taal wat je Machine doet, bijvoorbeeld "E-mail lezen", "Pdf lezen", "Denken" of "Concept schrijven". De gedetailleerde stappen blijven in de chat van de to-do.
- Een to-do met de status **Aan het voorbereiden…** start binnen enkele seconden. Als hij moet wachten, staat erbij waarom en ongeveer wanneer hij start, bijvoorbeeld "Start na de huidige taak".
- Je Machine houdt de belangrijkste to-do's die aan de voorwaarden voldoen klaar onder **Voor jou**, als het gebruik dat toelaat. Als je het dashboard opent, maakt hij meer concepten, in de volgorde van de lijst. Concepten wachten terwijl je **Doe het** gebruikt of iets vraagt in de chat van een to-do. Er wordt niets verstuurd voordat je akkoord geeft.
- **Doe het** krijgt voorrang op concepten die op de achtergrond worden gemaakt. Als de gebruikslimiet van je AI-abonnement is bereikt, meldt **Doe het** dat en start hij zodra de limiet is gereset.
- Vraagt een site je om in te loggen? Druk op **Inloggen**, of op **Browser openen** en log daar in. Daarna gaat hij vanzelf verder. Doet hij dat niet, druk dan op **Doorgaan**: je Machine bekijkt eerst opnieuw zijn browser. Als de site daar nog steeds de login toont, meldt hij dat in plaats van opnieuw te beginnen.
- Een code die naar je telefoon is gestuurd of een ontbrekende toestemming houdt hem tegen. In de to-do staat wat hij nodig heeft, met daarna **Doorgaan** of **Opnieuw proberen**. Is een bron niet gekoppeld, zoals Slack? Dan staat **Slack koppelen** in de to-do. Hij gaat vanzelf verder zodra Slack is gekoppeld.
