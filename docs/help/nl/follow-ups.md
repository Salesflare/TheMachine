---
title: Opvolgingen
area: graph
summary: Laat automatisch opvolgen als iemand niet reageert, voor een heel bord of één project. Er wordt eerst om je toestemming gevraagd, tenzij je iets anders instelt.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 588cb29f51047e73
---
Als iemand op een bord niet meer reageert, maakt je Machine een concept voor de opvolging, in jouw stijl en in hetzelfde gesprek. Deze functie staat uit tot je die inschakelt. Als een van je skills bij het bord past, houdt het concept zich daaraan, ook aan de volgorde van de inhoud in de e-mail.

## Inschakelen

Tik op **⋯** op een bord, daarna op **Opvolging…** en vink **Opvolgen als er geen antwoord komt** aan. Dit geldt voor elk project op dat bord. Je kunt ook op **Opvolging uit** onder de naam van het bord tikken, of op **Volg ze op** in een fase met projecten waarop al meer dan 10 dagen geen reactie is gekomen.

Tik voor één project op **Opvolging…** in het menu **⋯** op het bord of op de projectpagina. Met **Voor dit project** kies je **Aan**, **Uit** of de instelling van het bord. De eigen instelling van een project heeft voorrang op die van het bord.

## Instellingen

- Standaard wacht de functie 3 tot 7 dagen op een reactie. Na de kortste wachttijd wordt een concept gemaakt en na de langste wachttijd verstuurd, ook als je gebruik bijna op is.
- **Alleen op werkdagen**: op je vrije dagen wordt niets klaargezet of verstuurd (volgens **Instellingen** > **Meldingen** > **Werkuren**). Wat dan aan de beurt is, wacht tot de volgende werkdag. Standaard aan voor Werk en uit voor Persoonlijk.
- Standaard wordt er 1 tot 3 keer opgevolgd. Het minimum wordt altijd verstuurd; de rest wordt als concept klaargezet. Als de functie vindt dat je beter kunt stoppen, staat in het concept waarom ("The Machine zou hier stoppen: 9 onbeantwoorde e-mails sinds augustus"). Het concept is dan niet aangevinkt: verstuur het, sla het over of kies **Opvolgingen hier stoppen**. Het maximum wordt nooit overschreden.
- **Fases**: standaard **Alle open fases**, dus niet de laatste fase van het bord en ook niet Vastgelopen of afgewezen. Met **Aanpassen** zet je fases aan of uit en geef je een fase een eigen wachttijd.
- **Kanalen**: de gekoppelde kanalen waarmee je berichten kunt versturen. Een opvolging gaat via hetzelfde kanaal als het laatste bericht. Met **Ander kanaal als er geen antwoord komt** probeert de functie het volgende toegestane kanaal.
- **Na de laatste naar Vastgelopen of afgewezen verplaatsen**: staat aan als het bord die fase heeft.

## Eerst vragen of automatisch versturen

**Vraag het me voor het versturen** is de standaardinstelling: concepten wachten tussen je to-do's. **Versturen zonder te vragen** geldt als doorlopende toestemming voor dat bord of project, voor e-mails aan mensen die al in het gesprek zitten. Bij iets ongebruikelijks, een fout of een nieuw geadresseerde wacht het bericht alsnog op je. Ook bij het niveau Zorgvuldig wordt altijd eerst om toestemming gevraagd. Een opvolging wordt nooit twee keer verstuurd.

Opvolgingen sturen nooit meldingen, niet via push en niet via e-mail. De concepten wachten in je lijst en in het ochtendoverzicht.

Vlak voor een opvolging wordt verstuurd, controleert de functie de conversatie opnieuw. Als iemand sinds het maken van het concept iets heeft geschreven, wordt het niet verstuurd: "Niet verstuurd: nieuw bericht in de conversatie". De to-do toont dat bericht, wie het heeft geschreven en wanneer, met **Lezen** en **Opnieuw voor dit bericht**. Met die laatste optie vraag je een nieuw concept aan dat rekening houdt met het bericht.

## Opvolgingen nakijken

Opvolgingen voor een bord verschijnen samen in één to-do, niet als losse to-do's per e-mail. Tijdens het maken staat er "3 opvolgingen schrijven…" en daarna "8 opvolgingen klaargezet voor Alpha-testers".

Met **Nakijken** zie je de opvolgingen onder elkaar, elk volledig uitgeschreven, zodat je ze allemaal kunt lezen door te scrollen. **Versturen**, **Bewerken** en **Overslaan** staan bij de huidige opvolging. Op een toetsenbord ga je met j en k (of de pijltjestoetsen) naar de vorige of volgende opvolging. Met Enter verstuur je die, met e bewerk je die, met s sla je die over (nogmaals indrukken maakt dat ongedaan), met x vink je die aan of uit en met c breng je wijzigingen aan. Met **Alle aangevinkte versturen** verstuur je de opvolgingen die nog zijn aangevinkt.

Bij elke opvolging hoort een concept. Als er geen concept kan worden gemaakt, staat erbij wat er eerst nodig is ("Geen concept. Eerst nodig: de geadresseerde."). De opvolging is dan niet aangevinkt. Met **Schrijven** vraag je toch om een concept. Als een concept meerdere mogelijke ontvangers heeft, staat er "Geadresseerde: kies bij Versturen". Met **Versturen** kies je vervolgens een ontvanger.

Met **Overslaan** haal je het vinkje bij een concept weg en verplaats je het naar onderaan. Het krijgt het label Overgeslagen en de optie **Ongedaan maken**. Als je de controle afsluit, wordt het definitief overgeslagen. Je kunt een overgeslagen opvolging terughalen met **Terughalen** bij de opvolgingen van het project of bij de to-do in **Gedaan**, zolang er geen nieuwere opvolging is gekomen. Een opvolging voor één project is een gewone to-do.

Met **Wijzigingen vragen…** herschrijf je alle aangevinkte concepten of alleen het huidige, volgens jouw instructies. Er wordt niets verstuurd en met **Wijziging ongedaan maken** herstel je de oude tekst. Zolang het invoerveld open is of een tekst opnieuw wordt geschreven, kan er niets worden verstuurd. Een aangepast concept wordt opnieuw getoond voordat het kan worden verstuurd.

Als er meerdere opvolgingen na elkaar worden verstuurd, ook met Versturen zonder te vragen, verstuurt elke mailbox er één per 30 tot 45 seconden. In de to-do zie je hoever het proces is: "3 van de 8 versturen…". Met **Stop met versturen** stop je de rest. Een bericht dat al onderweg is, wordt nog verstuurd. De overige berichten komen als concept terug in de controle, zodat je ze later kunt versturen ("Gestopt. 1 verstuurd, 11 bewaard als concept.").

## E-mails verstuurd voordat je Machine ze las

Ook e-mails die je vanuit een andere app hebt verstuurd voordat je Machine die mailbox las, tellen mee. De functie leest het gesprek zelf, of, als dat niet lukt, de eerdere e-mails die in je laatste bericht zijn geciteerd. Drie e-mails zonder reactie tellen dus als drie, en "Geen reactie sinds" wordt berekend vanaf de eerste e-mail. Als je het maximum al hebt bereikt, wordt er geen nieuw concept gemaakt.

## Wanneer de opvolging stopt

De opvolging stopt als de ontvanger reageert, als het project is gewonnen, verloren, gearchiveerd of naar een gesloten fase is verplaatst, en als je de opvolging snoozet of overslaat. Voordat er een concept wordt gemaakt, controleert je Machine het gesprek op nieuwe berichten. Zo wordt iemand die ergens anders al heeft geantwoord niet lastiggevallen.

Een opvolging wordt ook afgesloten als iemand al opnieuw in hetzelfde gesprek heeft geschreven. Een opvolging van een ander project telt niet mee. Als je Machine om een andere reden vindt dat opvolgen niet nodig is, blijft de to-do open en staat erbij waarom. Jij beslist wat er gebeurt.

Met **Pauzeren** in **Opvolging…** pauzeer je de opvolging voor een bord of project zonder die uit te zetten. Er worden geen concepten gemaakt of verstuurd, er wordt geen ronde afgesloten en openstaande opvolgingen blijven open. Kies een dag waarop de opvolging wordt hervat of tik op **Hervatten** wanneer je er klaar voor bent. De wachttijd gaat verder waar die was gebleven en wat al aan de beurt was, komt één voor één terug. Ondertussen staat er **Gepauzeerd**.

Na de laatste opvolging zonder reactie toont het project "Geen reactie na 3 opvolgingen". Als die optie aanstaat, wordt het project verplaatst naar Vastgelopen of afgewezen. Als de opvolging stopt voordat er iets is verstuurd, staat er "Opvolgingen gestopt" en blijft het project in dezelfde fase.

Als de e-mail is teruggestuurd en de ontvanger een ander adres heeft, gaat de opvolging daarheen ("Teruggestuurd, nu naar <address>"). Als het adres van een concept teruggestuurd wordt voordat het bericht is verstuurd, wordt het vastgehouden: "Niet verstuurd: <address> is teruggestuurd". De opvolging wordt klaargezet voor het andere adres, zodat je die kunt versturen.

Als er geen ander adres is, wordt de opvolging verplaatst naar LinkedIn of WhatsApp als dat is toegestaan en je daar contact hebt. Anders stopt de opvolging met "E-mail teruggestuurd". Als het project belangrijk is, krijg je een to-do om een nieuw adres te zoeken.

## Waar je het ziet

In de kop van het bord staat "Opvolging aan, volgende do". Bij een project op het bord zie je wanneer de volgende opvolging komt of dat die klaarstaat. Op de projectpagina staan de verstuurde opvolgingen, ook de opvolgingen die automatisch zijn verstuurd.

Opvolgingen wachten als je Machine bezig is of bijna aan de gebruikslimiet zit, en worden later ingehaald. Met Included AI delen ze de maandelijkse ruimte voor concepten met to-do's die vooraf zijn klaargezet. Zo raken ze die ruimte nooit op. Op een gedeeld bord volgt alleen de Machine van de projecteigenaar op.
