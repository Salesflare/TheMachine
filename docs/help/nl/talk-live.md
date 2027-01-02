---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Het werkt in de chat van de to-do en verstuurt een concept pas nadat je daar ja op zegt.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, machine/voice/codex_voice.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: c879fb8c2c9be8b5
---
## Een gesprek beginnen

Tik in de chat van een to-do op de golf naast de microfoon. Geef zo nodig toestemming voor de microfoon. Als de microfoon en **×** naast het berichtvak staan, praat je alsof je belt. The Machine antwoordt hardop. Praat erdoorheen om hem te onderbreken.

Hij kent deze to-do: de berichten, het concept en de chat. Ook kan hij je andere to-do's opzoeken. Zeg "markeer dit als gedaan", "snooze dit tot morgen om 9 uur" of "niet nodig" en hij doet het. Zeg direct erna "nee, niet dat" om het ongedaan te maken. Met "morgen" bedoelt hij de dag van morgen, ook als dat een weekenddag is. Hij vertelt op welke dag de to-do terugkomt. Tijden volgen de tijdzone van je [Werkuren](work-hours.md).

Hij luistert naar maximaal drie talen: de taal van de app, de talen die je browser vermeldt en de talen waarin je je berichten schrijft. Op een gehoste Machine met de nieuwere stem spreekt hij één taal: de taal die is ingesteld bij Spraakinvoer, of anders de taal van de app. Vraag om een andere taal en hij schakelt over. Hoesten, lawaai en andere talen krijgen geen antwoord en komen niet in het transcript.

Tijdens het opzoeken staat er een klein label onder de robot dat laat zien wat hij doet, bijvoorbeeld "Je berichten doorzoeken". Het verdwijnt zodra het antwoord komt. Het label laat ook zien wanneer hij verbinding maakt, op je ja wacht of de tijd bijna om is.

De robot laat het ook zien. Hij luistert terwijl je praat, praat wanneer The Machine antwoordt en leest of denkt terwijl hij iets opzoekt. Hij steekt zijn duim op zodra hij je ja heeft gehoord, houdt een moersleutel vast terwijl hij aan een to-do werkt die je hebt opgegeven en steekt een vinkje op als die klaar is. Als je apparaat minder beweging vraagt, blijft hij stil staan.

Naast het berichtvak kun je de microfoon dempen en met **×** het gesprek beëindigen. Beëindig je het gesprek terwijl hij met je ChatGPT-abonnement nog iets opzoekt, dan krijg je het antwoord als tekst in de chat. Zeg gedag en het gesprek wordt vanzelf beëindigd. Een gesprek duurt maximaal 10 minuten. Tijdens de laatste minuut loopt er een aftelling. Start opnieuw om verder te gaan.

## Praten over al je to-do's

Open [Chat](main-chat.md#talk-with-it) in het menu en tik op de golf in het berichtvak. The Machine vertelt hoeveel to-do's er zijn en neemt de to-do's onder **Voor jou** één voor één door, in de volgorde waarin ze in je lijst staan. Hij vertelt wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Wat jullie allebei zeggen, verschijnt in Chat en blijft daar staan. De to-do waarover jullie praten, verschijnt als kaart met het concept erbij.

Vraag hem een concept voor te lezen, te wijzigen, te snoozen, als gedaan te markeren of naar de volgende to-do te gaan. In de chat van de to-do zelf staat alleen dat jullie erover hebben gepraat. Hij noemt nieuwe to-do's tijdens een pauze. Zeg "voeg een to-do toe voor..." om er een toe te voegen zonder je plek te verliezen.

Bij het opruimen van spam of nieuwsbrieven noemt hij elke e-mail in een paar woorden en vraagt hij wat hij ermee moet doen. Antwoord zoals je tegen iemand zou praten: "allemaal spam", "bewaar de tweede" of "overslaan" om die te laten staan. Hij herhaalt je keuzes en slaat ze pas op nadat je duidelijk ja zegt, bijvoorbeeld met **Keuzes bewaren**. Tot die tijd verandert er niets aan de to-do.

Een stap die hij niet met je stem kan uitvoeren, zoals Behouden of Annuleren bij abonnementen, een login of een concept dat je moet kopiëren, noemt hij een stap waarvoor je het scherm nodig hebt. Daarna gaat hij verder. Als gedaan markeren en snoozen kan wel.

Vraag naar een persoon, organisatie, project, meeting of belofte en hij zoekt die op en laat zien wat hij vindt. Hij kan lezen wat er vlak voor of na een bericht kwam, of berichten opnoemen met de afzender en het tijdstip. Hij kan ook to-do's afwijzen, hernoemen of opnieuw openen, ook to-do's onder **Gedaan / afgewezen**. Voor al het andere stuurt hij je vraag naar de chat van een nieuwe to-do en vertelt hij je het antwoord.

Gaat het antwoord over een van je to-do's, dan wordt die to-do geopend. Je kunt op elk moment van taal wisselen met een volledige zin.

Hij onthoudt eerdere gesprekken met je. Vraag bijvoorbeeld "wat had ik ook alweer besloten over de offsite?" en hij vertelt het je, inclusief wanneer je dat zei. Alleen Praten in Chat kan dit.

Je kunt ondertussen gewoon andere pagina's bekijken: de balk blijft onderaan staan en **Chat** brengt je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android gaat het op de achtergrond door. Op iPhone stopt het zodra de app niet meer op het scherm staat.

Als je de pagina opnieuw laadt of sluit, wordt Praten beëindigd. Staat het nog open op een ander apparaat, kies dan **Daar stoppen en hier starten**.

## Op je horloge

Op een gekoppeld Wear OS-horloge start je hetzelfde gesprek met **Praten** op het hoofdscherm, de tegel **Praten** of de knop voor de assistent op het horloge die je lang ingedrukt houdt (na de [directe antwoorden](wear-os.md#instant-answers)). Hij neemt de to-do's onder **Voor jou** één voor één door, behandelt concepten en opzoekvragen, onthoudt eerdere gesprekken en voert opdrachten als "doe het" en "een bug melden" uit. Als je een to-do op het horloge opent, kun je ook **Praten** over alleen die to-do.

De audio gebruikt de microfoon en luidspreker van het horloge, of verbonden Bluetooth-oordopjes als die beschikbaar zijn. De livesessie loopt via de app op de gekoppelde telefoon. Is de telefoon niet verbonden, dan zegt het horloge **Telefoon niet verbonden** en start de sessie niet.

Praten op het horloge telt niet als een concept op het scherm bekijken. Wil je er zelf een lezen, open het dan op je telefoon of computer.

Voor versturen gelden precies dezelfde regels: concepten worden volledig voorgelezen, inclusief alle Cc's, Bcc's, het onderwerp, bestanden en tekst. Je moet duidelijk ja zeggen. **Ongedaan maken** telt af op het horlogescherm en via je stem. Concepten die te lang zijn, wachten op het scherm. Op het horloge zie je **Live**, de huidige to-do, **Dempen**, **Beëindigen** en de aftelling van de laatste minuut. De sessie gaat door als het scherm uit is en eindigt als je gedag zegt. Bekijk de [Wear OS-app voor horloges](wear-os.md).

## Vraag iets en verstuur na je ja

Vraag bijvoorbeeld "schrijf een antwoord waarin staat dat donderdag goed uitkomt". The Machine stuurt je vraag naar de chat van de to-do alsof je die daar zelf had getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Je ziet dat hij bezig is en kunt ondertussen blijven praten. Als het antwoord klaar is, vertelt The Machine het je en ook waar hij het heeft gevonden.

Zeg dat je een concept wilt versturen. The Machine leest het voor, inclusief de ontvangers, alle Cc's en Bcc's, het onderwerp, eventuele bestanden en de tekst. Daarna vraagt hij bijvoorbeeld: "Deze reactie per e-mail naar Sam versturen?" Je telefoon kan gewoon in je zak blijven. Zeg duidelijk ja, bijvoorbeeld "ja, verstuur maar", en het concept wordt verstuurd.

- Hij verstuurt precies het concept dat hij heeft voorgelezen. Als hij een persoon, Cc of Bcc, bestand, bedrag, "niet" of de bestemming van een link heeft overgeslagen, wordt er niets verstuurd en vertelt hij wat hij heeft gemist. Mist hij iets voor de tweede keer, dan wacht het concept op je op het scherm. Als het concept verandert, leest hij het opnieuw voor en vraagt hij opnieuw om toestemming.
- Een concept dat te lang is om hardop voor te lezen, met meer dan 4.000 tekens of meer dan 20 personen, wacht op het scherm. Als je een vraag niet binnen 3 minuten beantwoordt, verloopt die.
- Zonder duidelijk ja wordt er niets verstuurd. Je ja moet antwoord geven op de vraag over het versturen, of over de afspraak of kwestie. Ja zeggen op "Wil je dat ik het nog een keer voorlees?" doet niets.
- Een concept dat je al hebt gezien of gehoord, wordt niet opnieuw voorgelezen. Hij vraagt alleen bijvoorbeeld: "Naar Pat versturen?"
- Hetzelfde geldt voor andere stappen in een to-do, zoals afspraken toevoegen, mensen uitnodigen of een Linear-issue wijzigen. Praten vertelt wat er gaat gebeuren. Met één keer ja kun je meerdere stappen goedkeuren.
- Vraag "wat heb ik verstuurd?" en hij leest het verstuurde bericht voor.
- Voor deze stappen heb je het scherm nodig: de laatste stap op een website (een formulier indienen, boeken, betalen of voorwaarden accepteren), inloggen of iets overdragen aan een teamgenoot. Praten vertelt dit en de knop staat op de kaart. Vraag waarom en hij legt het uit.
- Voor een uitnodiging met een langere notitie of meer dan zes evenementen tegelijk moet je eerst op het scherm kijken. Daarna is één keer ja genoeg.
- Afspraken en issues kunnen met de nieuwste stem via spraak worden aangemaakt. Een afspraak op een plek met een eigen tijdzone wacht op het scherm. Andere afspraken worden in je eigen tijd genoemd.
- Voor een evenement of issue stelt hij één korte vraag: wat, wanneer en wie. Zeg ja zodra je weet waar het over gaat, in je eigen woorden. Is er nog iets niet gezegd, zoals een tweede gast, dan vraagt hij alleen daarnaar. Met "ja, maar tot één uur" past hij het eerst aan. Komt je ja twee keer niet door, dan vertelt hij op welke knop je moet drukken en opent hij die.
- Zeg "verstuur alle klaargezette items" en hij noemt iedereen in één vraag. Met één keer ja verstuurt hij ze allemaal.
- Na je ja toont Praten **Ongedaan maken** met een aftelling. Tik erop of zeg "ongedaan maken", "wacht" of "verstuur het alsjeblieft niet". Bij twijfel wordt het versturen geannuleerd. Zodra dat zeker is, zegt Praten "Geannuleerd". Is het te laat, dan vertelt hij dat.
- Als het gesprek eindigt voordat Praten weet of iets is verstuurd, vertelt hij dat. Je ziet het ook bij de to-do.
- Na het versturen zegt Praten "Verstuurd." Bij de to-do zie je **Verstuurd naar** die persoon, met het tijdstip. Is het mislukt, dan vertelt Praten waarom. Vraag op elk moment "is het verstuurd?". Hij controleert het en gokt nooit.

Je kunt ook op **Goedkeuren** tikken.

Zeg "doe het" om The Machine aan de to-do te laten beginnen, net als met **Doe het**. Zeg "een bug melden" om een bugrapport te versturen, net als met **Een bug melden** in Help.

## Een stem kiezen

Kies bij **Instellingen** > **Algemeen** > **Spraakinvoer** een **Stem** en tik op afspelen om die te horen. **Cedar** is de standaardstem. De eigen stemmen van ChatGPT, zoals Cove, zijn alleen beschikbaar als je [Praten met je ChatGPT-abonnement](talk-live.md#talk-on-your-chatgpt-plan).

## Een verslag in de chat

Alles wat wordt gezegd, komt onder een regel met **Live gepraat** in de chat van de to-do, zodat je het later kunt teruglezen.

## Wat je nodig hebt

Op een Machine die we hosten, werkt Live praten met elke AI. Je krijgt 60 minuten per maand.

- De eerste keer vraagt de app of je stem naar Microsoft Azure mag worden gestuurd.
- Onder **Instellingen**, **Algemeen** en **Spraakinvoer** zie je hoeveel minuten je nog hebt. Praten laat het je weten als er nog 10 minuten over zijn.
- Op de 1e krijg je nieuwe minuten. Tot die tijd kun je nog wel de microfoon in een chat gebruiken.
- Heb je je eigen OpenAI API-sleutel, dan gaat Praten verder met die sleutel zodra de inbegrepen minuten op zijn. OpenAI rekent per minuut af en de balk laat dat weten.

Op je eigen computer heeft je Machine een van deze opties nodig:

- Inloggen bij ChatGPT: inbegrepen bij abonnementen die dit aanbieden.
- Een OpenAI API-sleutel: OpenAI rekent per minuut af en de balk laat dat weten. Heb je beide, dan gebruikt je Machine de sleutel.

Onder **Instellingen**, **Algemeen** en **Spraakinvoer** zie je of Live praten klaar is. Zonder OpenAI verschijnt de golf niet. Na een herstart of nieuwe login kan het een minuut of twee duren voordat hij terugkomt. Je audio gaat rechtstreeks vanuit je browser naar OpenAI, of naar Microsoft Azure voor de inbegrepen minuten.

## Praten met je ChatGPT-abonnement

Op je eigen computer kun je Praten in [Chat](main-chat.md#talk-with-it) gebruiken via Codex van OpenAI met een betaald ChatGPT-abonnement. Je betaalt dan niet per minuut.

1. Tik op de golf. Druk de eerste keer op **Downloaden** (ongeveer 100 MB).
2. Druk op **Begin met praten**, of op **ChatGPT openen** als je daar nog niet bent ingelogd bij Codex.

Hij spreekt met de stem die je in ChatGPT hebt gekozen, zoals Cove. Wil je die wijzigen, open dan ChatGPT en ga in de instellingen naar **Stem**. De volgende keer dat je praat, gebruikt hij die stem. Een antwoord duurt een paar seconden langer dan met een OpenAI-sleutel. Als je met je abonnement niet meer kunt praten, zegt hij dat. Typen blijft werken.

## Praten in de Claude-app

Heb je alleen Claude? Dan kun je Praten in de Claude-app gebruiken met The Machine gekoppeld. Bekijk [Met The Machine praten in de Claude-app](ai-connections.md#talk-to-it-in-the-claude-app).

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef in de browserinstellingen toestemming voor de microfoon op deze website.
- **De microfoon staat uit voor The Machine**: zet hem in de desktopapp aan in de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kon niet worden gestart**: misschien gebruikt een andere app de microfoon. Sluit die app en probeer het opnieuw.
- **Live praten kon niet worden gestart**: controleer je ChatGPT-login of OpenAI-sleutel en probeer het opnieuw.
- **Het duurde te lang om Praten te starten**, of de AI op je Machine **antwoordt niet**: probeer het over een minuut opnieuw.
- **Praten is vanzelf beëindigd**: de spraakservice heeft het gesprek beëindigd. Dat gebeurt soms bij onschuldige woorden. Meestal gaat Praten na een moment verder bij dezelfde to-do. Een concept dat hij aan het voorlezen was, staat op je scherm klaar om te versturen. Lukt verdergaan niet, dan hoor je twee korte tonen en vertelt Praten of er nog iets wordt verstuurd. Begin opnieuw om verder te gaan.
- **Voor Praten heb je een betaald ChatGPT-abonnement nodig**: OpenAI biedt deze stem niet aan bij het gratis abonnement. Typen blijft werken.
- **Praten via Codex werkt nu niet**: OpenAI heeft misschien iets gewijzigd. Typen blijft werken. Een update van The Machine kan ervoor zorgen dat Praten weer werkt.
- **Live praten heeft de verbinding verloren**: begin opnieuw. Wat je hebt gezegd, blijft in de chat staan.
- Zegt hij dat hij je woorden niet kan verstaan? Controleer je microfoon of typ in de chat.
