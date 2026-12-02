---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Je praat in de chat van de to-do. Een concept wordt pas verstuurd als je daar ja op zegt.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 42f5b9dd6bfcfcf7
---
## Een gesprek starten

Tik in de chat van een to-do op de golf naast de microfoon en geef toestemming voor de microfoon als daarom wordt gevraagd. Als de balk **Live** zegt, praat je zoals tijdens een telefoongesprek. The Machine antwoordt hardop. Praat erdoorheen om hem te onderbreken.

Hij kent deze to-do: de berichten, het concept en de chat. Ook kan hij je andere to-do's opzoeken. Zeg bijvoorbeeld ‘markeer dit als gedaan’, ‘snooze tot morgen om 9 uur’ of ‘niet nodig’ en hij voert het uit. Zeg meteen daarna ‘nee, niet dat’ om het ongedaan te maken. Tijden volgen de tijdzone van je [Werkuren](work-hours.md).

Hij luistert in de taal van de app en in de talen die je browser vermeldt. Op hoesten, ruis en andere talen antwoordt hij niet. Die komen ook niet in het transcript.

De balk bevat **Dempen** en **Beëindigen**. Neem afscheid en het gesprek wordt vanzelf beëindigd. Een gesprek duurt maximaal 10 minuten. In de laatste minuut zie je een aftelklok. Start opnieuw om verder te gaan.

## Al je to-do's bespreken

Tik op **Praten** in de zijbalk, of in het menu op je telefoon. The Machine vertelt hoeveel to-do's er wachten en behandelt de to-do's onder **Voor jou** één voor één, in de volgorde van je lijst. Hij laat weten wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Praten heeft een eigen pagina. De to-do waar je mee bezig bent, staat bovenaan, met het concept en **Chat openen**.

Vraag hem een concept voor te lezen, aan te passen, te snoozen, als gedaan te markeren of naar de volgende te gaan. Wat je over een to-do zegt, komt in de chat ervan terecht. Hij noemt nieuwe to-do's tijdens een pauze. Zeg ‘voeg een to-do toe om...’ om er een toe te voegen zonder je plek kwijt te raken.

Vraag naar een persoon, organisatie, project, meeting of belofte. Hij zoekt het op en laat het zien. Hij kan lezen wat er vlak voor en na een bericht kwam, of berichten sorteren op afzender en tijdstip. Ook kan hij to-do's afwijzen, hernoemen of opnieuw openen, zelfs to-do's onder **Gedaan / afgewezen**. Voor andere vragen stuurt hij die door naar de chat van een nieuwe to-do en vertelt hij je het antwoord.

Hij onthoudt eerdere gesprekken met je. Vraag bijvoorbeeld ‘wat heb ik besloten over de offsite?’ en hij vertelt het je, met wanneer je dat zei. Dit werkt alleen met Praten in de zijbalk.

Ondertussen kun je andere pagina's gebruiken. De balk blijft onderaan staan en met **Praten** ga je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android blijft het op de achtergrond doorgaan. Op iPhone stopt het zodra de app niet meer op het scherm staat.

## Vraag iets en verstuur het met een ja

Vraag bijvoorbeeld ‘schrijf een antwoord waarin staat dat donderdag uitkomt’. The Machine stuurt je verzoek naar de chat van de to-do, alsof je het zelf had getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Je ziet dat hij bezig is en kunt blijven praten. Als het antwoord klaar is, vertelt The Machine je dat en waar hij het heeft gevonden.

Zeg dat je een concept wilt versturen. The Machine leest het hardop voor, inclusief de ontvanger, alle Cc's en Bcc's, het onderwerp, eventuele bestanden en de tekst. Daarna vraagt hij bijvoorbeeld: ‘Dit antwoord per e-mail naar Sam versturen?’ Je telefoon kan gewoon in je zak blijven. Zeg duidelijk ja, bijvoorbeeld ‘ja, verstuur maar’, en het concept wordt verstuurd.

- Hij verstuurt precies het concept dat hij heeft voorgelezen. Als hij een persoon, Cc of Bcc, bestand, bedrag, ‘niet’ of bestemming van een link heeft overgeslagen, wordt er niets verstuurd en vertelt hij wat hij heeft gemist. Als hij twee keer iets mist, blijft het concept op het scherm op je wachten. Verandert het concept, dan leest hij het opnieuw voor en vraagt hij opnieuw om bevestiging.
- Een concept dat te lang is om hardop voor te lezen, meer dan 4.000 tekens of meer dan 20 personen, blijft op het scherm op je wachten. Als je een vraag niet binnen 3 minuten beantwoordt, verloopt die.
- Zonder duidelijk ja wordt er niets verstuurd.
- Een concept dat je al hebt gezien of gehoord, leest hij niet opnieuw voor. Hij vraagt alleen bijvoorbeeld: ‘Naar Pat versturen?’
- Zeg ‘verstuur alle klaargezette concepten’ en hij noemt iedereen in één vraag. Met één ja verstuurt hij ze allemaal.
- Na je ja toont Praten **Ongedaan maken** met een aftelklok. Tik erop of zeg ‘ongedaan maken’ of ‘wacht’.
- Na het versturen zegt Praten ‘Verstuurd.’ en toont de to-do **Verstuurd naar** die persoon, met het tijdstip. Als het niet is gelukt, vertelt Praten waarom. Vraag gerust ‘is het verstuurd?’: hij controleert het en gokt nooit.

Tik op **Goedkeuren** om het concept te versturen.

Zeg ‘doe het’ om The Machine met de to-do aan de slag te laten gaan, net als met **Doe het**. Zeg ‘een bug melden’ om een bugrapport te versturen, net als met **Een bug melden** bij Help.

## Een stem kiezen

Kies onder **Instellingen**, **Algemeen** en **Spraakinvoer** een **Stem**. Tik op afspelen om de stem te horen. **Cedar** is de standaardstem. De Cove-stem van ChatGPT is niet beschikbaar.

## Een verslag in de chat

Alles wat je zegt, komt in de chat van de to-do onder de regel **Live gepraat**, zodat je het later kunt teruglezen.

## Wat je nodig hebt

Live praten gebruikt de stem van OpenAI. Je Machine heeft daarom een van deze opties nodig:

- Een login met ChatGPT: inbegrepen bij abonnementen waarin deze optie zit.
- Een OpenAI API-sleutel: OpenAI rekent kosten per minuut en de balk laat dat zien. Als je beide hebt, gebruikt je Machine de sleutel.

Bij **Instellingen**, **Algemeen** en **Spraakinvoer** zie je of Live praten klaar is. Zonder OpenAI verschijnt de golf niet. Je audio gaat rechtstreeks vanuit je browser naar OpenAI.

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef deze site toestemming voor de microfoon in de instellingen van je browser.
- **De microfoon staat uit voor The Machine**: zet hem in de desktopapp aan via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kon niet worden gestart**: misschien gebruikt een andere app de microfoon. Sluit die app en probeer het opnieuw.
- **Live praten kon niet worden gestart**: controleer je login met ChatGPT of je OpenAI-sleutel en probeer het opnieuw.
- **Praten duurde te lang om te starten**, of de AI op je Machine **antwoordt niet**: probeer het over een minuut opnieuw.
- **De verbinding met Live praten is verbroken**: start opnieuw. Wat je hebt gezegd, blijft in de chat staan.
- Hij zegt dat hij je niet kan verstaan: controleer je microfoon of typ in de chat.
