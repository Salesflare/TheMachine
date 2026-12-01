---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Je praat in de chat van de to-do. Een concept wordt pas verstuurd nadat je daar ja op zegt.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: eff30f82125089cc
---
## Een gesprek beginnen

Tik in de chat van een to-do op het golfje naast de microfoon en geef toegang tot de microfoon als daarom wordt gevraagd. Praat zodra de balk **Live** aangeeft, net als tijdens een telefoongesprek. The Machine antwoordt hardop. Praat erdoorheen om hem te onderbreken.

Hij kent deze to-do: de berichten, het concept en de chat. Ook kan hij je andere to-do's opzoeken. Zeg bijvoorbeeld ‘markeer dit als gedaan’, ‘snooze dit tot morgen om 9 uur’ of ‘niet nodig’, en hij voert het uit. Zeg meteen daarna ‘nee, niet dat’ om het ongedaan te maken. Tijden volgen de tijdzone van je [Werkuren](work-hours.md).

Hij luistert in de taal van de app en in de talen die je browser vermeldt. Op hoesten, lawaai en andere talen antwoordt hij niet. Die komen ook niet in het transcript.

De balk bevat **Dempen** en **Beëindigen**. Zeg gedag en het gesprek wordt vanzelf beëindigd. Een gesprek duurt maximaal 10 minuten. In de laatste minuut zie je een aftelling. Begin opnieuw om verder te praten.

## Praat over al je to-do's

Tik op **Praten** in de zijbalk (op je telefoon vind je dit in het menu). The Machine vertelt hoeveel to-do's er zijn en behandelt de to-do's onder **Voor jou** één voor één, in de volgorde van je lijst. Hij laat weten wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Praten heeft een eigen pagina: de to-do waar je mee bezig bent staat bovenaan, met het concept en **Chat openen**.

Vraag hem een concept voor te lezen, aan te passen, te snoozen, als gedaan te markeren of naar de volgende to-do te gaan. Wat je over een to-do zegt, komt in de chat ervan terecht. Bij een pauze vertelt hij over nieuwe to-do's. Zeg ‘voeg een to-do toe om...’ om er een toe te voegen zonder je plek kwijt te raken.

Vraag naar een persoon, organisatie, project, meeting of belofte. Hij zoekt die op en laat zien wat hij vindt. Hij kan ook to-do's afwijzen, hernoemen of opnieuw openen, ook to-do's onder **Gedaan / afgewezen**. Voor andere vragen geeft hij ze door aan de chat van een nieuwe to-do en vertelt hij je het antwoord.

Hij onthoudt eerdere gesprekken met je. Vraag bijvoorbeeld ‘wat had ik besloten over de offsite?’ en hij vertelt het je, inclusief wanneer je dat zei. Alleen Praten in de zijbalk kan dit.

Je kunt ondertussen andere pagina's bekijken. De balk blijft onderaan staan en met **Praten** ga je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android blijft het op de achtergrond doorgaan. Op een iPhone stopt het zodra de app niet meer op het scherm staat.

## Vraag om iets en verstuur het met een ja

Vraag om iets, bijvoorbeeld ‘schrijf een reactie waarin staat dat donderdag goed uitkomt’. The Machine geeft dit door aan de chat van de to-do, alsof je het zelf hebt getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Je ziet dat hij bezig is en kunt ondertussen blijven praten. Zodra het antwoord klaar is, vertelt The Machine je dat en waar hij het heeft gevonden.

Zeg dat je een concept wilt versturen. The Machine leest het voor, inclusief de ontvanger, het onderwerp en de tekst, en vraagt bijvoorbeeld: ‘Deze reactie per e-mail naar Sam versturen?’ Je telefoon kan gewoon in je zak blijven. Geef duidelijk je akkoord, bijvoorbeeld met ‘ja, verstuur maar’, en het concept wordt verstuurd.

- Hij verstuurt precies het concept dat hij heeft voorgelezen. Verandert het concept, dan leest hij het opnieuw voor en vraagt hij opnieuw om je akkoord. Een vraag die je niet binnen 3 minuten beantwoordt, verloopt.
- Zonder duidelijk ja wordt er niets verstuurd.
- Een concept dat je al hebt gezien of gehoord, leest hij niet opnieuw voor. Hij vraagt alleen bijvoorbeeld: ‘Verstuur dit naar Pat?’
- Zeg ‘verstuur alle klaargezette concepten’ en hij noemt iedereen in één vraag. Met één ja verstuurt hij ze allemaal.
- Na je akkoord zie je in Praten **Ongedaan maken** met een aftelling. Tik erop of zeg ‘ongedaan maken’ of ‘wacht’.
- Zodra iets is verstuurd, zegt Praten ‘Verstuurd.’ De to-do toont **Verstuurd naar** die persoon, met het tijdstip. Als het versturen is mislukt, vertelt Praten waarom. Vraag op elk moment ‘is het verstuurd?’ Hij controleert dit en gokt nooit.

Tik op **Goedkeuren** om het concept te versturen.

Zeg ‘doe het’ om The Machine aan de slag te laten gaan met de to-do, net als met **Doe het**. Zeg ‘een bug melden’ om een bugrapport te versturen, net als met **Een bug melden** onder Help.

## Kies een stem

Kies onder **Instellingen** en **Algemeen**, bij **Spraakinvoer**, een **Stem**. Tik op afspelen om die te horen. **Cedar** is de standaardstem. De Cove-stem van ChatGPT is niet beschikbaar.

## Een gesprek teruglezen in de chat

Alles wat wordt gezegd, komt in de chat van de to-do onder de regel **Live gepraat**, zodat je het later kunt teruglezen.

## Wat je nodig hebt

Live praten gebruikt de stem van OpenAI. Je Machine heeft daarvoor een van deze opties nodig:

- Een login bij ChatGPT: inbegrepen bij abonnementen waarbij dit beschikbaar is.
- Een OpenAI API-sleutel: OpenAI rekent hiervoor per minuut. De balk vermeldt dit. Als je beide hebt, gebruikt je Machine de sleutel.

Onder **Instellingen**, **Algemeen** en **Spraakinvoer** zie je of Live praten klaar is. Zonder OpenAI wordt het golfje niet getoond. Je audio gaat rechtstreeks vanuit je browser naar OpenAI.

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef deze site toegang tot de microfoon via de instellingen van je browser.
- **De microfoon staat uit voor The Machine**: zet hem in de desktopapp aan via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kon niet worden gestart**: een andere app gebruikt hem misschien. Sluit die app en probeer het opnieuw.
- **Live praten kon niet worden gestart**: controleer je ChatGPT-login of OpenAI-sleutel en probeer het opnieuw.
- **Het starten van Praten duurde te lang** of de AI op je Machine **reageert niet**: probeer het over een minuut opnieuw.
- **Live praten heeft de verbinding verloren**: begin opnieuw. Wat er is gezegd, blijft in de chat staan.
- Hij zegt dat hij je woorden niet kan verstaan: controleer je microfoon of typ in de chat.
