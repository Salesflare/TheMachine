---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Het werkt in de chat van een to-do en verstuurt een concept pas nadat je ja hebt gezegd.
covers: talk-live
code: talk_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 6c7c88a4d73e144d
---
## Een gesprek starten

Tik in de chat van een to-do op de golf naast de microfoon en geef toegang tot de microfoon als daarom wordt gevraagd. Zodra de balk **Live** aangeeft, kun je praten alsof je aan het bellen bent. The Machine antwoordt hardop. Praat erdoorheen om hem te onderbreken.

The Machine kent deze to-do: de berichten, het concept en de chat. Hij kan ook je andere to-do's opzoeken. Zeg bijvoorbeeld ‘markeer dit als gedaan’, ‘snooze het tot morgen om 9 uur’ of ‘niet nodig’, en hij voert het uit. Zeg direct daarna ‘nee, niet dat’ om het ongedaan te maken. Tijden volgen de tijdzone van je [Werkuren](work-hours.md).

The Machine luistert in de taal van de app en in de talen die je browser opgeeft. Hoesten, lawaai en andere talen krijgen geen antwoord en komen niet in het transcript.

In de balk staan **Dempen** en **Beëindigen**. Zeg gedag en het gesprek wordt automatisch beëindigd. Een gesprek duurt maximaal 10 minuten. In de laatste minuut telt de tijd af. Start opnieuw om verder te gaan.

## Praten over al je to-do's

Tik op **Praten** in de zijbalk, of in het menu op je telefoon. The Machine vertelt hoeveel to-do's er zijn en neemt de to-do's onder **Voor jou** één voor één door, in de volgorde van je lijst. Hij laat weten wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Praten heeft een eigen pagina: de to-do waar je mee bezig bent staat bovenaan, met het concept en **Chat openen**.

Vraag The Machine om een concept voor te lezen, aan te passen, te snoozen, als gedaan te markeren of naar de volgende to-do te gaan. Wat je over een to-do zegt, komt in de chat ervan. Tijdens een pauze vertelt hij over nieuwe to-do's. Zeg ‘voeg een to-do toe om…’ om er een toe te voegen zonder je plek kwijt te raken.

Bij het opruimen van spam of nieuwsbrieven noemt The Machine elke e-mail in een paar woorden en vraagt hij wat ermee moet gebeuren. Antwoord zoals je tegen iemand zou antwoorden: ‘allemaal spam’, ‘bewaar de tweede’ of ‘sla over’ om de e-mail te laten staan. Hij leest je keuzes voor en slaat ze pas op nadat je duidelijk ja hebt gezegd, bijvoorbeeld met **Keuzes bewaren**. Daarvoor verandert er niets.

Een stap die The Machine niet met je stem kan uitvoeren, zoals Behouden of Annuleren bij abonnementen, een login of een concept dat je moet kopiëren, zegt hij dat je daarvoor naar het scherm moet en gaat hij verder. Als gedaan markeren en snoozen kan wel.

Vraag naar een persoon, organisatie, project, meeting of belofte. The Machine zoekt het op en laat het zien. Hij kan voorlezen wat er vlak voor en na een bericht kwam, of berichten sorteren op afzender en tijdstip. Hij kan ook to-do's afwijzen, hernoemen of opnieuw openen, ook to-do's onder **Gedaan / afgewezen**. Voor al het andere stuurt hij je vraag door naar de chat van een nieuwe to-do en vertelt hij je het antwoord.

The Machine onthoudt eerdere gesprekken met je. Vraag bijvoorbeeld ‘wat had ik ook alweer besloten over de offsite?’ en hij vertelt het je, inclusief wanneer je dat zei. Alleen Praten in de zijbalk kan dit.

Je kunt ondertussen andere pagina's bekijken: de balk blijft onderaan staan en met **Praten** ga je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android gaat het op de achtergrond door. Op een iPhone stopt het zodra de app niet meer op het scherm staat.

## Op je horloge

Op een gekoppeld Wear OS-horloge start **Praten** op het hoofdscherm, de tegel **Praten** of de assistentknop die je lang ingedrukt houdt op het horloge (na de [directe antwoorden](wear-os.md#instant-answers)) de volledige Praten-functie van de zijbalk. The Machine neemt de to-do's onder **Voor jou** één voor één door en kan concepten behandelen, dingen opzoeken, eerdere gesprekken raadplegen, ‘doe het’ uitvoeren en ‘een bug melden’. Als je een to-do opent op het horloge, kun je ook **Praten** kiezen om alleen die to-do te bespreken.

De audio gebruikt de microfoon en luidspreker van het horloge, of verbonden Bluetooth-oordopjes als die aanwezig zijn. De livesessie loopt via de gekoppelde telefoonapp. Als de telefoon niet verbonden is, geeft het horloge **Telefoon niet verbonden** aan en start de sessie niet.

Praten op het horloge telt niet als een concept op het scherm bekijken. Open een concept op je telefoon of computer om het zelf te lezen.

Voor versturen gelden precies dezelfde regels: concepten worden volledig voorgelezen, inclusief elke Cc, Bcc, het onderwerp, bestanden en tekst. Je moet duidelijk ja zeggen. **Ongedaan maken** telt af op het horlogescherm en met je stem. Concepten die te lang zijn, blijven wachten op het scherm. Op het horloge zie je **Live**, de huidige to-do, **Dempen**, **Beëindigen** en het aftellen van de laatste minuut. De sessie gaat door als het scherm uit is en wordt beëindigd als je gedag zegt. Bekijk de [Wear OS-app voor je horloge](wear-os.md).

## Vraag iets en verstuur pas na je akkoord

Vraag bijvoorbeeld ‘schrijf een antwoord waarin staat dat donderdag goed uitkomt’. The Machine geeft je verzoek door aan de chat van de to-do, alsof je het zelf had getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Je ziet dat de chat bezig is en kunt ondertussen blijven praten. Zodra het antwoord klaar is, vertelt The Machine het je en laat hij zien waar hij het heeft gevonden.

Zeg dat je een concept wilt versturen. The Machine leest het voor (naar wie het gaat, inclusief elke Cc en Bcc, het onderwerp, eventuele bestanden en de tekst) en vraagt bijvoorbeeld: ‘Deze e-mail met je antwoord naar Sam versturen?’ Je telefoon kan gewoon in je zak blijven. Zeg duidelijk ja, bijvoorbeeld ‘ja, verstuur maar’, en het concept wordt verstuurd.

- The Machine verstuurt precies het concept dat hij heeft voorgelezen. Als hij een persoon, Cc of Bcc, bestand, bedrag, ‘niet’ of de bestemming van een link heeft overgeslagen, wordt er niets verstuurd en vertelt hij wat hij heeft gemist. Als hij twee keer iets mist, blijft het concept op het scherm op je wachten. Als het concept verandert, leest hij het opnieuw voor en vraagt hij opnieuw om akkoord.
- Een concept dat te lang is om hardop voor te lezen (meer dan 4.000 tekens of meer dan 20 personen), blijft op het scherm op je wachten. Een vraag die je niet binnen 3 minuten beantwoordt, verloopt.
- Zonder duidelijk akkoord wordt er niets verstuurd.
- Een concept dat je al hebt gezien of gehoord, wordt niet opnieuw voorgelezen. The Machine vraagt alleen bijvoorbeeld: ‘Naar Pat versturen?’.
- Zeg ‘verstuur alle klaargezette concepten’ en The Machine noemt iedereen in één vraag. Met één keer ja worden ze allemaal verstuurd.
- Nadat je ja hebt gezegd, laat Praten **Ongedaan maken** zien met een aftelling. Tik erop of zeg ‘ongedaan maken’ of ‘wacht’.
- Zodra het concept is verstuurd, zegt Praten ‘Verstuurd.’ en laat de to-do zien dat het **Verstuurd naar** die persoon is, met het tijdstip. Als het versturen niet is gelukt, vertelt Praten waarom. Vraag op elk moment ‘is het verstuurd?’: The Machine controleert het en raadt nooit.

Tik op **Goedkeuren** kan ook.

Zeg ‘doe het’ om The Machine aan de slag te laten gaan met de to-do, net als met **Doe het**. Zeg ‘een bug melden’ om een bugrapport te versturen, net als met **Een bug melden** bij Help.

## Een stem kiezen

Kies in **Instellingen**, **Algemeen**, onder **Spraakinvoer** een **Stem** en tik op afspelen om die te horen. **Cedar** is de standaardstem. De Cove-stem van ChatGPT is niet beschikbaar.

## Een verslag in de chat

Alles wat wordt gezegd, komt in de chat van de to-do onder de regel **Live gepraat**, zodat je het later kunt teruglezen.

**Oefenen met je stem** bij een meetingbriefing (een vroege preview die standaard uitstaat) is de uitzondering. Je oefent met een nagebootste gesprekspartner. Er wordt niets bewaard en er kan niets worden opgezocht of verstuurd ([Agenda](calendar.md)).

## Wat je nodig hebt

Live praten gebruikt de stem van OpenAI. Je Machine heeft dus een van deze dingen nodig:

- Een login voor ChatGPT: inbegrepen bij abonnementen die dit aanbieden.
- Een OpenAI API-sleutel: OpenAI rekent per minuut af, en dat staat in de balk. Als je beide hebt, gebruikt je Machine de sleutel.

In **Instellingen**, **Algemeen**, **Spraakinvoer** zie je of Live praten klaar is. Zonder OpenAI wordt de golf niet weergegeven. Je audio gaat rechtstreeks vanuit je browser naar OpenAI.

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef deze site toegang tot de microfoon via de instellingen van je browser.
- **De microfoon staat uit voor The Machine**: zet hem in de desktopapp aan via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kon niet worden gestart**: misschien gebruikt een andere app de microfoon. Sluit die app en probeer het opnieuw.
- **Live praten kon niet worden gestart**: controleer je login voor ChatGPT of je OpenAI-sleutel en probeer het opnieuw.
- **Praten duurde te lang om te starten** of de AI op je Machine **reageert niet**: probeer het over een minuut opnieuw.
- **Live praten heeft de verbinding verloren**: start opnieuw. Wat er is gezegd, blijft in de chat staan.
- The Machine zegt dat hij je niet kan verstaan: controleer je microfoon of typ in de chat.
