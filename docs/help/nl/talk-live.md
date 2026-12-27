---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Het werkt in de chat van de to-do en verstuurt een concept pas nadat je ja hebt gezegd.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 0dc851a2fcac51b7
---
## Een gesprek starten

Tik in de chat van een to-do op de golf naast de microfoon en geef toegang tot je microfoon als daarom wordt gevraagd. Zodra de balk **Live** aangeeft, kun je praten alsof je aan het bellen bent. The Machine antwoordt hardop. Praat erdoorheen om hem te onderbreken.

The Machine kent deze to-do: de berichten, het concept en de chat. Ook kan hij andere to-do's voor je opzoeken. Zeg bijvoorbeeld ‘markeer dit als gedaan’, ‘snooze dit tot morgen om 9 uur’ of ‘niet nodig’ en hij voert het uit. Zeg direct daarna ‘nee, niet dat’ om het ongedaan te maken. ‘Morgen’ betekent morgen, ook in het weekend. The Machine vertelt je op welke dag de to-do terugkomt. Tijden volgen de tijdzone van je [Werkuren](work-hours.md).

The Machine luistert in de taal van de app en in de talen die je browser vermeldt. Op een gehoste Machine met de nieuwere stem spreekt hij één taal: de taal die is ingesteld bij Spraakinvoer, of anders de taal van de app. Vraag om een andere taal en hij schakelt over. Op hoesten, lawaai en andere talen reageert hij niet. Die komen ook niet in het transcript.

De balk bevat **Dempen** en **Stoppen**. Zeg gedag en het gesprek wordt vanzelf beëindigd. Een gesprek duurt maximaal 10 minuten. In de laatste minuut zie je een aftelling. Start opnieuw om verder te gaan.

## Al je to-do's bespreken

Tik op **Praten** in de zijbalk (op een telefoon in het menu). The Machine vertelt hoeveel to-do's er zijn en neemt de to-do's onder **Voor jou** een voor een door, in de volgorde van je lijst. Hij laat weten wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Praten heeft een eigen pagina. De to-do waar je mee bezig bent staat bovenaan, met het bijbehorende concept en **Chat openen**. Terwijl je Machine aan die to-do werkt, zie je hem onderaan. Daaronder staat wat hij doet, zoals ‘Het concept schrijven’.

Vraag hem een concept voor te lezen of te wijzigen, een to-do te snoozen, als gedaan te markeren of naar de volgende te gaan. Wat je over een to-do zegt, komt in de bijbehorende chat terecht. Tijdens een pauze vertelt hij over nieuwe to-do's. Zeg ‘voeg een to-do toe om...’ om er een toe te voegen zonder je plek te verliezen.

Bij het opruimen van spam of nieuwsbrieven noemt hij elke e-mail in een paar woorden en vraagt hij wat hij ermee moet doen. Antwoord zoals je tegen iemand zou doen: ‘allemaal spam’, ‘bewaar de tweede’ of ‘overslaan’ om hem te laten liggen. Hij leest je keuzes voor en slaat ze pas op nadat je duidelijk ja hebt gezegd, bijvoorbeeld met **Keuzes bewaren**. Daarvoor verandert er niets.

Een stap die hij niet met je stem kan uitvoeren, zoals **Bewaren** of **Annuleren** bij abonnementen, inloggen of een concept om te kopiëren, laat hij op het scherm doen en hij gaat verder. To-do's als gedaan markeren en snoozen kan wel.

Vraag naar een persoon, organisatie, project, meeting of belofte en hij zoekt die op en laat hem zien. Hij kan lezen wat er vlak voor en na een bericht kwam, of berichten op een rij zetten met de afzender en het tijdstip. Ook kan hij to-do's als niet nodig markeren, hernoemen of opnieuw openen, ook to-do's onder **Gedaan / afgewezen**. Voor al het andere geeft hij je vraag door aan de chat van een nieuwe to-do en vertelt hij je het antwoord.

Hij onthoudt eerdere gesprekken met jou. Vraag ‘wat had ik besloten over de offsite?’ en hij vertelt het je, inclusief wanneer je dat zei. Alleen Praten in de zijbalk kan dit.

Je kunt ondertussen andere pagina's bekijken. De balk blijft onderaan staan en met **Praten** ga je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android gaat het op de achtergrond door. Op een iPhone stopt het zodra de app niet meer op het scherm staat.

Als je de pagina opnieuw laadt of sluit, wordt Praten beëindigd. Staat het nog open op een ander apparaat, kies dan **Daar stoppen en hier starten**.

## Op je horloge

Op een gekoppeld Wear OS-horloge start **Praten** op het hoofdscherm, de tegel **Praten** of de assistentknop van het horloge (lang indrukken, na de [directe antwoorden](wear-os.md#instant-answers)) de volledige versie van Praten uit de zijbalk. Die neemt **Voor jou** een voor een door en kan concepten, zoekopdrachten, eerdere gesprekken, ‘doe het’ en ‘meld een bug’ afhandelen. Als je een to-do op het horloge opent, kun je ook **Praten** kiezen om alleen die to-do te bespreken.

De audio gebruikt de microfoon en luidspreker van het horloge, of verbonden Bluetooth-oordopjes als die beschikbaar zijn. De livesessie loopt via de gekoppelde telefoonapp. Als de telefoon niet is verbonden, geeft het horloge **Telefoon niet verbonden** weer en start de sessie niet.

Praten op het horloge telt niet als een concept op het scherm bekijken. Wil je er zelf een lezen, open het dan op je telefoon of computer.

Versturen werkt precies volgens dezelfde regels: concepten worden volledig voorgelezen, met elke Cc, Bcc, onderwerpregel, elk bestand en alle tekst. Je moet duidelijk ja zeggen. **Ongedaan maken** telt af op het horlogescherm en met je stem. Concepten die te lang zijn, moet je op het scherm bekijken. Het horloge toont **Live**, de huidige to-do, **Dempen**, **Stoppen** en de aftelling van de laatste minuut. Praten gaat door als het scherm uitstaat en wordt beëindigd als je gedag zegt. Bekijk de [Wear OS-app voor horloges](wear-os.md).

## Vraag iets en verstuur na een ja

Vraag om iets te doen, bijvoorbeeld ‘schrijf een antwoord waarin je zegt dat donderdag uitkomt’, en The Machine geeft je verzoek door aan de chat van de to-do alsof je het zelf hebt getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Je ziet dat hij bezig is en kunt ondertussen blijven praten. Zodra het antwoord klaar is, vertelt The Machine je het antwoord en waar hij het heeft gevonden.

Zeg het als je een concept wilt versturen. The Machine leest het voor (naar wie het gaat, met elke Cc en Bcc, het onderwerp, eventuele bestanden en de tekst) en vraagt bijvoorbeeld: ‘Deze reactie per e-mail naar Sam versturen?’ Je kunt je telefoon gewoon in je zak houden. Zeg duidelijk ja, bijvoorbeeld ‘ja, verstuur maar’, en het concept wordt verstuurd.

- Hij verstuurt precies het concept dat hij heeft voorgelezen. Als hij een persoon, Cc of Bcc, bestand, bedrag, ‘niet’ of de bestemming van een link heeft overgeslagen, wordt er niets verstuurd en vertelt hij wat hij heeft gemist. Als hij twee keer iets mist, blijft het concept op het scherm staan. Verandert het concept, dan leest hij het opnieuw voor en vraagt hij opnieuw om toestemming.
- Een concept dat te lang is om hardop voor te lezen (meer dan 4,000 tekens of meer dan 20 personen), blijft op het scherm staan. Als je niet binnen 3 minuten antwoordt, verloopt de vraag.
- Zonder duidelijk ja wordt er niets verstuurd. Je ja moet antwoord geven op de vraag over het versturen, of over de afspraak of kwestie. Ja zeggen op ‘Wil je dat ik het nog eens voorlees?’ doet niets.
- Een concept dat je al hebt gezien of gehoord, wordt niet opnieuw voorgelezen. The Machine vraagt alleen bijvoorbeeld: ‘Naar Pat versturen?’.
- Hetzelfde geldt voor andere stappen van een to-do, zoals afspraken toevoegen, mensen uitnodigen of een Linear-issue wijzigen. Praten vertelt wat er gaat gebeuren. Eén keer ja zeggen kan genoeg zijn voor meerdere stappen.
- Vraag ‘wat heb ik verstuurd?’ en The Machine leest het verstuurde bericht voor.
- Voor deze stappen heb je het scherm nodig: de laatste stap op een website (een formulier versturen, boeken, betalen of voorwaarden accepteren), inloggen of iets overdragen aan een teamgenoot. Praten laat dat weten en de knop staat op de kaart. Vraag waarom en The Machine vertelt het je.
- Afspraken en issues kunnen met je stem worden afgehandeld met de nieuwste stem. Een afspraak op een plek met een eigen tijdzone blijft op het scherm staan. Voor alle andere afspraken gebruikt The Machine jouw tijd.
- Voor een afspraak of issue stelt hij één volledige vraag: wat, wanneer, waar, de notitie en wie. Als hij die vraag anders formuleert, vraagt hij het nog één keer. Daarna zegt hij ‘Keur dit goed op het scherm’ en opent hij de afspraak of het issue daar.
- Zeg ‘verstuur alle klaargezette’ en hij noemt iedereen in één vraag. Met één keer ja worden ze allemaal verstuurd.
- Na je ja toont Praten **Ongedaan maken** met een aftelling. Tik erop of zeg ‘ongedaan maken’ of ‘wacht’. Zodra zeker is dat het is geannuleerd, zegt hij ‘Geannuleerd’. Als het te laat is, laat hij dat weten.
- Als het gesprek eindigt voordat Praten weet of iets is verstuurd, laat hij dat weten. Je ziet het ook bij de to-do.
- Na het versturen zegt Praten ‘Verstuurd.’ en toont de to-do **Verstuurd naar** die persoon, met het tijdstip. Als het niet is gelukt, vertelt Praten waarom. Vraag op elk moment ‘is het verstuurd?’: hij controleert het en raadt nooit.

Je kunt ook op **Goedkeuren** tikken.

Zeg ‘doe het’ om The Machine aan de to-do te laten beginnen, net als met **Doe het**. Zeg ‘meld een bug’ om een bugrapport te versturen, net als met **Een bug melden** bij Hulp.

## Een stem kiezen

Kies in **Instellingen**, **Algemeen**, onder **Spraakinvoer** een **Stem** en tik op afspelen om die te horen. Cedar is de standaardstem. De Cove-stem van ChatGPT is niet beschikbaar.

## Een verslag in de chat

Alles wat wordt gezegd, komt onder de regel **Live gepraat** in de chat van de to-do te staan, zodat je het later kunt teruglezen.

## Wat je nodig hebt

Op een Machine die wij hosten, werkt Live praten met elke AI. Je krijgt 60 minuten per maand.

- De eerste keer vraagt de app of je stem naar Microsoft Azure mag worden gestuurd.
- Bij **Instellingen**, **Algemeen**, **Spraakinvoer** zie je hoeveel minuten je nog hebt. Praten laat het je weten als je nog 10 minuten hebt.
- Op de 1e krijg je nieuwe minuten. Tot die tijd kun je nog wel de microfoon in een chat gebruiken.
- Met een eigen OpenAI API-sleutel gaat Praten verder op jouw sleutel zodra de minuten op zijn. OpenAI rekent per minuut af en dat staat op de balk.

Op je eigen computer heeft je Machine een van deze nodig:

- Een login bij ChatGPT: inbegrepen bij abonnementen die dit aanbieden.
- Een OpenAI API-sleutel: OpenAI rekent per minuut af en dat staat op de balk. Als je beide hebt, gebruikt je Machine de sleutel.

Bij **Instellingen**, **Algemeen**, **Spraakinvoer** zie je of Live praten klaar is. Zonder OpenAI verschijnt de golf niet. Na een herstart of een nieuwe login kan het een minuut of twee duren voordat Praten weer beschikbaar is. Je audio gaat rechtstreeks vanuit je browser naar OpenAI, of naar Microsoft Azure voor de inbegrepen minuten.

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef deze website toegang tot je microfoon via de instellingen van je browser.
- **De microfoon staat uit voor The Machine**: zet hem in de desktopapp aan via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kan niet worden gestart**: een andere app gebruikt hem misschien. Sluit die app en probeer het opnieuw.
- **Live praten kan niet worden gestart**: controleer je login bij ChatGPT of je OpenAI-sleutel en probeer het opnieuw.
- **Het duurde te lang om Praten te starten** of de AI op je Machine **antwoordt niet**: probeer het over een minuut opnieuw.
- **Praten is vanzelf beëindigd**: de spraakdienst heeft het gesprek beëindigd. Je hoort twee korte tonen en Praten laat weten of er nog iets wordt verstuurd. Start opnieuw om verder te gaan.
- **Live praten heeft de verbinding verloren**: start opnieuw. Wat je hebt gezegd, blijft in de chat staan.
- Als The Machine zegt dat hij je niet kan verstaan, controleer dan je microfoon of typ in de chat.
