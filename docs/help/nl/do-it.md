---
title: Doe het en wat er wordt verstuurd
area: cards
summary: Met Doe het bereidt je Machine het werk voor. Er wordt niets verstuurd, betaald of gewijzigd totdat je die stap goedkeurt.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 1ac3e7b90b2d774d
---
## Wat Doe het doet

**Doe het** vraagt je Machine om de to-do voor te bereiden: een reactie opstellen, iets opzoeken of een formulier invullen. Hij gebruikt je eigen accounts en zijn eigen browser, net als jij.

Bij een to-do om iets te kopen kan **Doe het** [producten zoeken met Shop](shop.md). Je kiest een product en controleert alles voordat je afrekent.

De knop zegt wat hij schrijft: **Reactie schrijven** voor een reactie op een e-mail of chatbericht, **E-mail schrijven** of **Bericht schrijven** voor een nieuw bericht en **Schrijven** voor een document. Voor al het andere, zoals een boeking, betaling of formulier, staat er **Doe het**. Hiermee wordt alles alleen voorbereid: jij controleert het voordat er iets wordt verstuurd.

Een formulier invullen of een wizard doorlopen gaat sneller: een snel model klikt en typt de waarden in, en je Machine controleert het resultaat. Dat model typt nooit een wachtwoord of code in en stopt voordat het ergens op klikt om iets te versturen, betalen of verwijderen.

Terwijl je Machine in zijn browser werkt, zie je die pagina live bij de to-do en in de chat, ook tussen stappen door, tot hij klaar is op die pagina. Klik op de afbeelding om de browser te openen. Bij de to-do wordt de afbeelding groter weergegeven, met **Stoppen**: één keer drukken stopt die uitvoering meteen.

Voordat hij een vervolgactie uitvoert of iets overdraagt, controleert hij of er nieuwere reacties zijn, ook van een teamgenoot. Als iemand het al heeft afgehandeld, staat dat bij de to-do. Als hij een document of pagina heeft gewijzigd, bevat de to-do een link ernaartoe.

Als een lastige taak op een site of in een workflow lukt, bewaart je Machine de stappen als een skill, zonder gegevens van iemand. Latere to-do's op die site krijgen die stappen als leidraad, nooit als toestemming: versturen of betalen moet nog steeds op jouw goedkeuring wachten. Je vindt ze in **Instellingen > Skills** onder **Geleerd van een taak**.

Als de stappen van zo'n skill bij drie to-do's achter elkaar niet meer werken, schakelt je Machine hem uit. Dat blijft zo totdat een latere to-do laat zien wat nu werkt, of totdat je hem weer inschakelt.

## Er wordt niets verstuurd zonder jouw akkoord

- Een reactie wordt als concept teruggegeven. **Nakijken en versturen** opent het concept zodat je het kunt aanpassen. Het wordt pas verstuurd als je op **Nu versturen** drukt.
- Staan er twee of meer e-mails bij één to-do? In de chat staat één knop waarmee je ze allemaal kunt nakijken. Je ziet ze één voor één met **Volgende**. Bij de laatste stap worden ze allemaal verstuurd. Elke e-mail wordt pas als verstuurd weergegeven nadat hij is verstuurd.
- Een e-mail wordt weergegeven zoals hij eruitziet, met vetgedrukte tekst, lijsten en links. Een Slack- of chatbericht is platte tekst.
- Met **Wijzigingen vragen** in hetzelfde venster geef je aan wat er anders moet. Je Machine past het concept aan.
- Een reactie beantwoordt de nieuwste e-mail in de thread. Via de bron van de to-do open je die e-mail.
- Een stap waarmee je iets definitief maakt, zoals verzenden, betalen of boeken, wacht op je bevestiging of totdat je er in de chat om vraagt. Als je één stap bevestigt, blijven de andere wachten: de to-do wordt pas afgesloten als alle stappen zijn afgerond.
- Bij de to-do en in de chat zie je wat zo'n stap verstuurt voordat je erop tikt. Bij een agenda-uitnodiging zie je de titel, tijd, gasten en of er een meetinglink wordt toegevoegd.
- Verbonden agenda's tellen mee als je Machine een tijd zoekt: hij leest je afspraken op die dagen voordat hij tijden voorstelt.
- In de chat van een to-do wordt een concept nooit verstuurd in hetzelfde bericht waarin het is opgesteld.
- Totdat je iets goedkeurt, staat de to-do onder **Voor jou** als **Klaargezet**. In de lijst staat één keer dat er niets wordt verstuurd totdat je het goedkeurt. **Klaargezet** betekent dat een concept of resultaat klaarstaat om goed te keuren. Eindigt het werk zonder resultaat omdat je Machine je nodig heeft voor een beslissing, ontbrekende informatie, een login of een keuze, dan staat er **Wacht op jou**, met een regel waarin staat wat hij nodig heeft. Dat geldt ook als hij alleen antwoord gaf of iets uitlegde ("Beantwoord. Nog niets gedaan."), met **Doe het** als eerste optie. Hetzelfde geldt voor de melding en het ochtendoverzicht. Er staat pas dat een concept is verstuurd nadat dat ook echt is gebeurd.
- Bij een concept dat nog niet kan worden gebruikt, bijvoorbeeld een voorstel zonder prijs, staat ook **Wacht op jou**: de vraag staat in de regel en via **Antwoorden** kun je reageren. Het concept blijft bij de to-do staan, met **Versturen** onder **⋯** of **Concept kopiëren** boven de knoppen. Vul zelf in wat ontbreekt en de status wordt weer **Klaargezet**.
- Bij een tussenbericht dat het werk alleen belooft ("Ik kom bij je terug met de offerte"), staat **Wacht op jou**: "Tussenbericht klaar. Nog te doen: de offerte versturen." **Versturen** staat nog steeds bovenaan en de to-do blijft daarna open.
- Een concept dat zo kan worden verstuurd, blijft **Klaargezet**. Kan één punt nog beter, dan staat dat erbij: "Het concept is klaar. Eén vraag: …".
- Van een lang concept worden de eerste 3 regels getoond. Met **Meer tonen**, of door op de tekst te tikken, open je de rest. **Nakijken en versturen** toont altijd het hele concept.

Je Machine kan een e-mail, een Slack-privébericht of een bericht via WhatsApp, Telegram, LinkedIn of X versturen, afhankelijk van de bron. In het artikel over elke koppeling staat wat die kan versturen.

## Een e-mail bewerken

- Gebruik de knoppen boven de tekst, of `Ctrl B` voor vet, `Ctrl I` voor cursief en `Ctrl K` voor een link (`⌘` op een Mac). Er zijn ook knoppen voor een lijst met opsommingstekens en een genummerde lijst.
- Een link moet een adres hebben dat begint met https://. Tekst die je plakt, wordt als platte tekst ingevoegd, zonder kleuren of afbeeldingen.
- Opmaak die niet in een e-mail past, wordt eerst verwijderd. Je ziet hoe het bericht wordt verstuurd. Druk nogmaals op **Nu versturen** om het te versturen.
- De e-mail wordt precies zo verstuurd als hij wordt weergegeven, met een kopie in platte tekst voor e-mailapps die geen opmaak tonen.

## Als het niet lukt

- "Dit kan niet vanaf hier worden verstuurd." betekent dat je het concept met **Concept kopiëren** kopieert en zelf verstuurt.
- Staat er **Wacht op jou** zonder dat er iets klaarstaat om te versturen, openen of lezen? Dan staat **Antwoorden** bovenaan: vertel wat er nodig is, dan gaat je Machine verder. Bij een stap die je alleen zelf kunt uitvoeren, zoals een betaling via je bank, staat **Als gedaan markeren**.
- **Heeft je hulp nodig** betekent dat je Machine een vraag heeft: **Antwoorden**. **Vastgelopen** betekent dat hij zonder vraag is gestopt. Bij de to-do staat waarom.
- Heb je meer dan één vraag gekregen? Elke vraag heeft eigen keuzes of een kort invoerveld, soms alvast ingevuld met je vorige antwoord. Met **Antwoorden** verstuur je alle antwoorden tegelijk.
- Heeft iemand je om informatie of bestanden gevraagd? Je Machine stelt een antwoord op met wat hij heeft gevonden en vraagt je alleen om de rest.
- Ontbreekt er iets dat alleen jij hebt? Dan vraagt je Machine erom en stelt hij alleen een concept op dat zonder die informatie kan, zoals een reactie waarin je een datum bevestigt. Hij stelt geen reactie op die alleen belooft dat die nog komt.
- Met **Opnieuw proberen** voert je Machine de to-do nog een keer uit. Met **Wijzigingen vragen** vraag je om iets anders. Bij een vastgelopen to-do staat **Opnieuw proberen** bovenaan. Met **Details** zie je wat hij heeft geprobeerd.
- Is de uitvoering zelf mislukt en daarom de to-do vastgelopen? Nadat je Machine is bijgewerkt, probeert hij die to-do vanzelf nog een keer.
- Je Machine probeert een mislukte uitvoering maximaal twee keer vanzelf opnieuw. Daarna wacht hij op iets nieuws, zoals een nieuw bericht of wat je in de chat schrijft, of totdat je op **Opnieuw proberen** drukt.
- Tijdens de voorbereiding staat er in een korte regel wat je Machine doet, zoals "De e-mail lezen", "De PDF lezen" of "Het concept schrijven". De gedetailleerde stappen staan in de chat van de to-do.
- Een to-do met de status **Aan het voorbereiden…** begint binnen enkele seconden. Moet hij wachten, dan staat erbij waarom en ongeveer hoelang, zoals "Begint zodra de huidige klaar is".
- Een to-do die je Machine alvast voorbereidt voordat je erom vraagt, kan wachten terwijl hij gebruik bespaart. Er staat nog steeds **Doe het**: druk erop om meteen te beginnen, vóór de andere to-do's. Er wordt niets verstuurd zonder jouw akkoord. Als de gebruikslimiet van je AI-abonnement is bereikt, laat Doe het dat weten. De voorbereiding begint zodra de limiet wordt gereset.
- Wil een site dat je inlogt? Druk op **Inloggen**, of op **Browser openen** en log daar in. Daarna gaat je Machine vanzelf verder. Doet hij dat niet, druk dan op **Doorgaan**: je Machine kijkt eerst opnieuw in zijn browser. Als de site daar nog steeds om inloggen vraagt, laat hij dat weten in plaats van opnieuw te beginnen.
- Een code die naar je telefoon is gestuurd of een ontbrekende machtiging stopt je Machine. Bij de to-do staat wat hij nodig heeft, met **Doorgaan** of **Opnieuw proberen**. Is een bron niet gekoppeld, zoals Slack? Via **Slack koppelen** bij de to-do koppel je Slack. Zodra dat is gebeurd, gaat je Machine vanzelf verder.
