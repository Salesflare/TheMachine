---
title: Doe het en wat er wordt verstuurd
area: cards
summary: Doe het zet het werk klaar. Er wordt niets verstuurd, betaald of gewijzigd tot je die stap goedkeurt.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: f0e9ce0406ead846
---
## Wat Doe het doet

**Doe het** vraagt je Machine om de to-do voor te bereiden: een antwoord opstellen, iets opzoeken of een formulier invullen. Hij gebruikt je eigen accounts en zijn eigen browser, zoals jij dat zou doen.

Bij een to-do om iets te kopen kan **Doe het** [producten zoeken met Shop](shop.md). Jij kiest een product en bekijkt de bestelling en betaalt bij het afrekenen.

De knop zegt wat hij schrijft: **Reactie schrijven** voor een antwoord op een e-mail of chatbericht, **E-mail schrijven** of **Bericht schrijven** voor een nieuw bericht en **Schrijven** voor een document. Bij al het andere, zoals een reservering, betaling of formulier, staat **Doe het**. De knop bereidt het alleen voor: je controleert het voordat er iets wordt verstuurd.

Werk in de browser gaat snel: een snel model zoekt, klikt, leest pagina's en vult formulieren in. Je Machine controleert wat eruit komt. Dat model typt nooit een wachtwoord of code en stopt voordat het ergens op klikt om iets te versturen, betalen of verwijderen.

Wil je iets toevoegen terwijl hij bezig is, schrijf het dan in de chat van de to-do. Hij neemt het mee (zie [Chat over een to-do](card-chat.md#add-something-while-it-works)).

Terwijl je Machine in zijn browser werkt, zie je die pagina live bij de to-do en in de chat, ook tussen stappen door, tot het werk daar klaar is. Klik op de afbeelding om de browser te openen. Bij de to-do opent hij groter, met **Stoppen**: met één druk beëindig je die uitvoering meteen.

In die browser werken jij en je Machine om de beurt: terwijl jij klikt of typt, wacht hij. Hij gaat ongeveer 10 seconden nadat je stopt weer verder, of zodra je de weergave sluit. Als hij vraagt om te klikken op de plek waar je wilt typen, doe dat dan eerst.

Voordat hij een vervolg of overdracht doet, controleert hij of er nieuwere antwoorden zijn, ook van een teamgenoot. Als iemand het al heeft afgehandeld, staat dat bij de to-do. Als hij een document of pagina heeft gewijzigd, bevat de to-do een link ernaartoe.

Als een lastige taak op een website of in een workflow lukt, bewaart je Machine de stappen als een skill, zonder gegevens van iemand. Latere to-do's op die website krijgen die stappen als leidraad, nooit als toestemming: versturen of betalen wacht nog steeds op jou. Je vindt ze onder **Leren > Skills**, met het label **Geleerd van een taak**.

Als de stappen van zo'n skill bij drie to-do's achter elkaar niet meer werken, zet je Machine de skill uit. Dat blijft zo tot een latere to-do laat zien wat nu werkt, of tot je hem weer aanzet.

## Er gaat niets uit voordat je akkoord geeft

- Een antwoord wordt als concept klaargezet. Met **Nakijken en versturen** open je het om het te bewerken. Het wordt pas verstuurd als je op **Nu versturen** drukt (of op Ctrl+Enter, ⌘Enter op een Mac).
- Tijdens het opslaan van je wijzigingen en het starten van het versturen staat er **Versturen…** op de knop. Als opslaan mislukt, verschijnt de knop weer en zie je in het venster waarom.
- Twee of meer e-mails bij één to-do? In de chat van de to-do kun je ze allemaal met één knop nakijken. Ze verschijnen één voor één met **Volgende**. Bij de laatste stap worden ze allemaal verstuurd. Elke e-mail wordt pas als verstuurd weergegeven zodra hij is verzonden.
- Een e-mail wordt getoond zoals hij eruitziet, met vetgedrukte tekst, lijsten en links. Een Slack- of chatbericht is platte tekst.
- Met **Wijzigingen vragen** in hetzelfde venster geef je aan wat je wilt aanpassen. Je Machine maakt dan een nieuw concept.
- Een antwoord reageert op de nieuwste e-mail in de thread. De bron van de to-do opent die e-mail.
- Een stap waarmee iets definitief wordt gemaakt, zoals indienen, betalen of boeken, wacht op je bevestiging of tot je erom vraagt in de chat. Als je één stap bevestigt, blijven de andere stappen wachten. De to-do wordt pas gesloten als elke stap is afgerond. Als het bericht ook om iets anders vroeg, of als ze op jouw antwoord wachten, blijft de to-do open met dat antwoord klaar om te versturen.
- De to-do en de chat laten zien wat zo'n stap verstuurt voordat je erop tikt. Bij een agenda-uitnodiging zie je de titel, het tijdstip, de gasten en of er een meetinglink wordt toegevoegd.
- **Al gedaan** boven een stap linkt naar een andere to-do die hetzelfde al heeft gedaan: dezelfde factuur betaald, dezelfde reservering geboekt of hetzelfde evenement, issue, commentaar of document toegevoegd. **Geprobeerd …, resultaat onbekend** betekent dat een eerdere poging daar niet is bevestigd. Je Machine controleert het voordat hij het opnieuw probeert. Alleen een overeenkomend bedrag, een overeenkomende ontvanger of vergelijkbare tekst is niet genoeg. Bij een terugkerende to-do verschijnt dit nooit. Je kunt de stap nog steeds bevestigen.
- Verbonden agenda's tellen mee wanneer er een tijdstip wordt gezocht: hij leest je meetings voor die dagen voordat hij tijdstippen voorstelt. Als een bericht een dag noemt, zoals "vrijdag om 11 uur" of "volgende week", weet hij meteen wat er dan in je agenda staat.
- In de chat van een to-do wordt een concept nooit verstuurd in hetzelfde bericht waarin het is opgesteld.
- Tot je akkoord geeft, staat de to-do onder **Voor jou** als **Klaargezet**. In de lijst staat ook dat er niets wordt verstuurd voordat je akkoord geeft. **Klaargezet** betekent dat een concept of resultaat klaarstaat om goed te keuren. Als het werk eindigt zonder resultaat omdat hij jou nodig heeft, bijvoorbeeld voor een beslissing, ontbrekend gegeven, login of keuze, staat er **Wacht op jou**, met een regel die vertelt wat hij nodig heeft. Dat geldt ook als hij alleen antwoord heeft gegeven of iets heeft uitgelegd ("Beantwoord. Nog niets gedaan."), met **Doe het** ervoor. Hetzelfde geldt voor de melding en het ochtendoverzicht. Er staat pas dat een concept is verstuurd als dat ook echt is gebeurd.
- Een concept dat nog niet kan worden gebruikt, bijvoorbeeld een voorstel zonder prijs, staat ook op **Wacht op jou**. De vraag staat erbij en **Antwoorden** brengt je ernaartoe. Het concept blijft bij de to-do staan, met **Versturen** onder **⋯** of **Concept kopiëren** boven de knoppen. Vul zelf in wat ontbreekt en de status wordt weer **Klaargezet**.
- Bij een ontvangstbevestiging die alleen belooft dat het werk nog wordt gedaan ("Ik stuur je de offerte later"), staat **Wacht op jou**: "Ontvangstbevestiging klaar. Nog te doen: de offerte versturen." **Versturen** staat nog steeds vooraan en de to-do blijft daarna open.
- Een concept dat zo verstuurd kan worden, blijft **Klaargezet**. Als één punt nog beter kan, staat dat erbij: "Het concept is klaar. Eén vraag: …".
- Van een lang concept worden de eerste 3 regels getoond. Met **Meer tonen** of door op de tekst te tikken, open je de rest. Met **Nakijken en versturen** zie je altijd alles.

Als twee manieren allebei goed zijn, kun je met **Andere aanpak** onder het concept de tweede lezen. **Dit concept gebruiken** vervangt het eerste concept. Daarna kun je het zoals gewoonlijk nakijken, bewerken of versturen. De meeste concepten hebben maar één aanpak.

Bij **Wijzigingen vragen** verschijnen soms een paar voorgestelde aanpassingen onder het tekstvak. Tik op een voorstel om het meteen aan te vragen, net als wanneer je zelf iets typt en opslaat. Wil je iets anders vragen, typ dan zelf een instructie. Geen van beide stappen verstuurt het bericht.

Afhankelijk van de bron kan je Machine een e-mail, een Slack-directbericht of een bericht via WhatsApp, Telegram, LinkedIn of X versturen. In het artikel over elke koppeling staat wat die kan versturen.

## Een e-mail bewerken

- Gebruik de knoppen boven de tekst, of `Ctrl B` voor vet, `Ctrl I` voor cursief en `Ctrl K` voor een link (`⌘` op een Mac). Er zijn ook knoppen voor een lijst met opsommingstekens en een genummerde lijst.
- Een link moet een adres hebben dat begint met https://. Geplakte tekst wordt zonder opmaak toegevoegd, dus zonder kleuren of afbeeldingen.
- Opmaak die niet in een e-mail kan worden meegenomen, wordt eerst verwijderd. Je ziet hoe het bericht wordt verstuurd. Druk opnieuw op **Nu versturen** om het te versturen.
- De e-mail wordt precies verstuurd zoals hij wordt getoond, met een kopie in platte tekst voor e-mailapps die geen opmaak weergeven.

## Als het niet kan

- "Dit kan niet vanaf hier worden verstuurd." betekent dat je het concept met **Concept kopiëren** kopieert en zelf verstuurt.
- Bij een concept voor een webpagina, zoals een formulier of bericht, staat **Doe het** in plaats daarvan. Je Machine vult de pagina in zijn browser in en verzendt het formulier nadat je erop tikt.
- Bij **Wacht op jou** zonder iets dat al verstuurd, geopend of gelezen kan worden, staat **Antwoorden** vooraan. Vertel wat er nodig is, dan gaat hij verder. Bij een stap die alleen jij zelf kunt doen, zoals een betaling via je bank, staat **Als gedaan markeren**.
- **Heeft je hulp nodig** betekent dat hij een vraag heeft: **Antwoorden**. **Vastgelopen** betekent dat hij zonder vraag is gestopt. Bij de to-do staat waarom.
- Heb je om meer dan één ding gevraagd? Elke vraag heeft eigen keuzes of een kort veld, soms alvast ingevuld met het antwoord van de vorige keer. Met **Antwoorden** verstuur je ze allemaal tegelijk.
- Vraagt iemand om informatie of bestanden? Je Machine stelt een antwoord op met wat hij heeft gevonden en vraagt jou alleen om de rest.
- Ontbreekt er iets waar alleen jij toegang toe hebt? Dan vraagt hij erom en stelt hij alleen een antwoord op dat ook zonder dat gegeven kan worden verstuurd, zoals een antwoord waarin je een datum bevestigt. Hij stelt geen antwoord op dat alleen zegt dat het nog komt.
- Met **Opnieuw proberen** wordt de to-do nog een keer uitgevoerd. Met **Wijzigingen vragen** vraag je iets anders. Bij een vastgelopen to-do staat **Opnieuw proberen** vooraan. Met **Details** zie je wat hij heeft geprobeerd.
- **Dit duurt langer dan normaal. Opnieuw proberen.** betekent dat de eerste poging te lang duurde. De tweede poging gaat verder met wat de eerste heeft gevonden. Als ook die niet klaar is, laat de to-do dat weten en wacht hij op jou.
- Vastgelopen omdat de uitvoering zelf is mislukt? Nadat je Machine is bijgewerkt, probeert hij die to-do automatisch nog een keer.
- Hij probeert een mislukte uitvoering maximaal twee keer automatisch opnieuw. Daarna wacht hij op iets nieuws, zoals een nieuw bericht, jouw bericht in de chat of **Opnieuw proberen**.
- Als de AI-dienst overbelast is of tijdelijk niet reageert, laat de to-do dat weten en gaat hij verder met een werkende reserveoptie die je hebt ingesteld. Als je die niet hebt ingesteld, probeert hij het binnen enkele seconden opnieuw en daarna met steeds langere tussenpozen, tot zes uur lang, zonder de gewone nieuwe pogingen te gebruiken. Kan hij daarna nog steeds niet verder, gebruik dan **Opnieuw proberen**.
- Tijdens het voorbereiden staat bij de to-do in een korte regel wat je Machine doet, zoals "E-mail lezen", "PDF lezen", "Nadenken" of "Concept schrijven". De robot ernaast doet hetzelfde: hij leest, typt of denkt. Als hij iets van je nodig heeft, staat hij naast de vraag met een uitroepteken. Als het niet lukt, kijkt hij verontschuldigend naast de reden. Hij blijft stilstaan als je apparaat is ingesteld op minder beweging. De gedetailleerde stappen staan in de chat van de to-do.
- Terwijl hij een bericht schrijft, zie je het concept groeien, bij de to-do en in de chat. De knoppen om het te versturen verschijnen zodra hij het heeft gecontroleerd en opgeslagen. De uiteindelijke tekst kan een beetje afwijken van wat je zag.
- Een to-do met de status **Aan het voorbereiden…** begint binnen enkele seconden. Als hij moet wachten, staat erbij waarom en ongeveer wanneer hij begint, bijvoorbeeld "Begint na de huidige".
- Je Machine houdt de bovenste to-do's die in aanmerking komen klaar onder **Voor jou**, zolang het gebruik dat toelaat. Als je het dashboard opent, maakt hij in volgorde van de lijst meer concepten. Concepten wachten zolang je **Doe het** gebruikt of iets vraagt in de chat van een to-do. Er gaat niets uit voordat je akkoord geeft.
- **Doe het** krijgt voorrang op concepten die op de achtergrond worden klaargezet. Is de gebruikslimiet van je AI-abonnement bereikt, dan laat **Doe het** dat weten. De taak begint zodra de limiet wordt gereset, of zodra een andere AI het kan overnemen. Druk bij een to-do op **Doe het** of schrijf in de chat ervan, en The Machine probeert het meteen opnieuw, maximaal één keer per minuut.
- Wil een website dat je inlogt? Druk op **Inloggen**, of op **Browser openen** en log daar in. Je Machine gaat daarna vanzelf verder. Doet hij dat niet, druk dan op **Doorgaan**. Je Machine kijkt eerst opnieuw in zijn browser. Als de website daar nog steeds de inlogpagina toont, laat hij dat weten in plaats van opnieuw te beginnen.
- Een code die naar je telefoon is gestuurd of een ontbrekende toestemming stopt de uitvoering. Bij de to-do staat wat hij nodig heeft, met **Doorgaan** of **Opnieuw proberen**. Is een bron niet gekoppeld, zoals Slack? Dan staat er **Slack koppelen** bij de to-do. Zodra Slack is gekoppeld, gaat je Machine vanzelf verder.
