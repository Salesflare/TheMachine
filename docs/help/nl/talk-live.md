---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Het werkt in de chat van de to-do en verstuurt een concept pas nadat je ermee akkoord bent gegaan.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 2a4d5d30276a673f
---
## Een gesprek starten

Tik in de chat van een to-do op de golf naast de microfoon en geef toegang tot je microfoon als daarom wordt gevraagd. Zodra de balk **Live** aangeeft, kun je praten alsof je aan het bellen bent. The Machine antwoordt hardop. Praat erdoorheen om hem te onderbreken.

Hij kent deze to-do: de berichten, het concept en de chat. Ook kan hij je andere to-do's opzoeken. Zeg bijvoorbeeld ‘markeer dit als gedaan’, ‘snooze tot morgen om 9 uur’ of ‘niet nodig’, en hij voert het uit. Zeg meteen daarna ‘nee, niet dat’ om het ongedaan te maken. Tijden volgen de tijdzone van je [Werkuren](work-hours.md).

Hij luistert in de taal van de app en in de talen die je browser vermeldt. Op een gehoste Machine met de nieuwere stem spreekt hij één taal: de taal die is ingesteld bij Spraakinvoer, of anders die van de app. Vraag om een andere taal en hij schakelt over. Op hoesten, lawaai en andere talen antwoordt hij niet. Die komen ook niet in het transcript.

De balk bevat **Dempen** en **Beëindigen**. Neem afscheid en het gesprek wordt automatisch beëindigd. Een gesprek duurt maximaal 10 minuten. In de laatste minuut loopt een afteltimer. Start opnieuw om verder te gaan.

## Al je to-do's bespreken

Tik in de zijbalk op **Praten** (op je telefoon vind je dit in het menu). The Machine vertelt hoeveel to-do's er zijn en neemt ze één voor één door, in de volgorde van je lijst. Hij laat weten wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Praten heeft een eigen pagina. De to-do waaraan hij werkt staat bovenaan, met het bijbehorende concept en **Chat openen**. Terwijl je Machine aan die to-do werkt, zie je de robot onderaan, met eronder wat hij aan het doen is, bijvoorbeeld ‘Het concept schrijven’.

Vraag hem een concept voor te lezen, te wijzigen of te snoozen, de to-do als gedaan te markeren of naar de volgende te gaan. Wat je over een to-do zegt, komt in de chat ervan terecht. Bij een pauze noemt hij nieuwe to-do's. Zeg ‘voeg een to-do toe om...’ om er een toe te voegen zonder je plek te verliezen.

Bij het opruimen van spam of nieuwsbrieven noemt hij elke e-mail in een paar woorden en vraagt hij wat hij ermee moet doen. Antwoord zoals je tegen iemand zou antwoorden: ‘allemaal spam’, ‘bewaar de tweede’ of ‘overslaan’ om die te laten staan. Hij herhaalt je keuzes en slaat ze pas op nadat je duidelijk akkoord bent gegaan, bijvoorbeeld met **Keuzes bewaren**. Daarvoor verandert er niets.

Een stap die hij niet via spraak kan uitvoeren, zoals Bewaren of Annuleren bij abonnementen, een login of een concept dat je moet kopiëren, noemt hij iets waarvoor je het scherm nodig hebt. Daarna gaat hij verder. Een to-do als gedaan markeren en snoozen kan wel.

Vraag naar een persoon, organisatie, project, meeting of belofte. Hij zoekt het op en laat het zien. Hij kan lezen wat er vlak voor en na een bericht kwam, of berichten op een rij zetten op afzender en tijdstip. Ook kan hij to-do's afwijzen, hernoemen of heropenen, zelfs to-do's in **Gedaan / afgewezen**. Voor iets anders geeft hij de vraag door aan een nieuwe chat van een to-do en vertelt hij je het antwoord.

Hij onthoudt eerdere gesprekken met je. Vraag ‘wat had ik ook alweer besloten over de offsite?’ en hij vertelt het, inclusief wanneer je dat zei. Alleen Praten in de zijbalk kan dit.

Ondertussen kun je andere pagina's bekijken. De balk blijft onderaan staan en **Praten** brengt je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android gaat het op de achtergrond door. Op een iPhone stopt het zodra de app niet meer op het scherm staat.

Als je de pagina opnieuw laadt of sluit, wordt Praten beëindigd. Staat het nog open op een ander apparaat, kies dan **Daar stoppen en hier starten**.

## Op je horloge

Op een gekoppeld Wear OS-horloge start **Praten** op het hoofdscherm, de tegel **Praten** of de assistentknop die je op het horloge lang indrukt (na de [directe antwoorden](wear-os.md#instant-answers)) de volledige versie van Praten uit de zijbalk. Die neemt de to-do's onder **Voor jou** één voor één door en kan concepten verwerken, dingen opzoeken, eerdere gesprekken gebruiken, ‘doe het’ uitvoeren en ‘een bug melden’. Als je een to-do op het horloge opent, kun je ook **Praten** kiezen om alleen die to-do te bespreken.

De audio gebruikt de microfoon en luidspreker van het horloge, of verbonden Bluetooth-oortjes als die beschikbaar zijn. De livesessie draait in de app op de gekoppelde telefoon. Is de telefoon niet verbonden, dan meldt het horloge **Telefoon niet verbonden** en start het gesprek niet.

Praten op het horloge telt niet als een concept op het scherm bekijken. Wil je zelf een concept lezen, open het dan op je telefoon of computer.

Versturen werkt precies hetzelfde: concepten worden volledig voorgelezen, inclusief elke Cc, Bcc, onderwerp, elk bestand en de volledige tekst. Je moet duidelijk akkoord gaan. **Ongedaan maken** telt af op het horlogescherm en via spraak. Concepten die te lang zijn, wachten op het scherm. Op het horloge zie je **Live**, de huidige to-do, **Dempen**, **Beëindigen** en de afteltimer van de laatste minuut. Het gesprek gaat door als het scherm uitstaat en eindigt wanneer je afscheid neemt. Bekijk de [Wear OS-app voor horloges](wear-os.md).

## Dingen vragen en versturen na akkoord

Vraag om iets te doen, bijvoorbeeld ‘schrijf een antwoord waarin je zegt dat donderdag goed uitkomt’. The Machine geeft je verzoek door aan de chat van de to-do, alsof je het zelf had getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Hij laat zien dat hij bezig is, terwijl je kunt blijven praten. Zodra het antwoord klaar is, vertelt The Machine je het antwoord en waar hij het heeft gevonden.

Zeg dat hij een concept moet versturen. The Machine leest het voor, inclusief de ontvangers, alle Cc's en Bcc's, het onderwerp, eventuele bestanden en de tekst. Daarna vraagt hij bijvoorbeeld: ‘Dit antwoord per e-mail naar Sam versturen?’ Je telefoon mag gewoon in je zak zitten. Zeg duidelijk ja, bijvoorbeeld ‘ja, verstuur maar’, en het concept wordt verstuurd.

- Hij verstuurt precies het concept dat hij heeft voorgelezen. Als hij een persoon, Cc of Bcc, bestand, bedrag, ‘niet’ of de bestemming van een link heeft overgeslagen, wordt er niets verstuurd en vertelt hij wat hij heeft gemist. Heeft hij het twee keer gemist, dan wacht het concept op je op het scherm. Verandert het concept, dan leest hij het opnieuw voor en vraagt hij opnieuw om akkoord.
- Een concept dat te lang is om hardop voor te lezen (meer dan 4.000 tekens of meer dan 20 personen) wacht op je op het scherm. Als je niet binnen 3 minuten antwoordt, verloopt de vraag.
- Zonder duidelijk akkoord wordt er niets verstuurd.
- Een concept dat je al hebt gezien of gehoord, leest hij niet opnieuw voor. Hij vraagt alleen bijvoorbeeld: ‘Versturen naar Pat?’
- Hetzelfde geldt voor andere stappen van een to-do, zoals afspraken toevoegen, mensen uitnodigen of een Linear-issue wijzigen. Praten vertelt wat er gaat gebeuren. Met één keer akkoord kun je meerdere stappen goedkeuren.
- Vraag ‘wat heb ik verstuurd?’ en hij leest het verstuurde bericht voor.
- Voor een paar dingen heb je nog steeds het scherm nodig, zoals inloggen, een formulier indienen of iets overdragen aan een teamgenoot. Praten vertelt dat eerst. De knop staat op de kaart.
- Zeg ‘verstuur alle klaargezette’ en hij noemt iedereen in één vraag. Met één keer akkoord verstuurt hij ze allemaal.
- Na je akkoord toont Praten **Ongedaan maken** met een afteltimer. Tik erop of zeg ‘ongedaan maken’ of ‘wacht’.
- Na het versturen zegt Praten ‘Verstuurd.’ De to-do toont dan **Verstuurd naar** die persoon, met het tijdstip. Als het niet is gelukt, vertelt Praten waarom. Vraag op elk moment ‘is het verstuurd?’: hij controleert het en raadt nooit.

Je kunt ook op **Goedkeuren** tikken.

Zeg ‘doe het’ om The Machine met de to-do te laten beginnen, net als met **Doe het**. Zeg ‘een bug melden’ om een bugrapport te versturen, net als met **Een bug melden** in Hulp.

## Een stem kiezen

Kies bij **Instellingen**, **Algemeen**, onder **Spraakinvoer** een **Stem** en tik op afspelen om hem te horen. **Cedar** is de standaardstem. De Cove-stem van ChatGPT is niet beschikbaar.

## Een verslag in de chat

Alles wat je zegt, komt onder de regel **Live gepraat** in de chat van de to-do terecht. Zo kun je het later teruglezen.

**Oefenen met je stem** bij een meetingbriefing (een vroege preview, standaard uitgeschakeld) is een uitzondering. Je oefent met een gesimuleerde gesprekspartner. Er wordt niets bewaard en je kunt niets opzoeken of versturen ([Agenda](calendar.md)).

## Wat je nodig hebt

Live praten gebruikt de stem van OpenAI. Je Machine heeft daarom een van deze dingen nodig:

- Een ChatGPT-login: inbegrepen bij abonnementen die dit aanbieden.
- Een OpenAI API-sleutel: OpenAI rekent per minuut; dat staat in de balk. Als je beide hebt, gebruikt je Machine de sleutel.

Bij **Instellingen**, **Algemeen**, **Spraakinvoer** zie je of Live praten klaar is. Zonder OpenAI wordt de golf niet weergegeven. Je audio gaat rechtstreeks vanuit je browser naar OpenAI.

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef deze site toegang tot de microfoon in de browserinstellingen.
- **De microfoon staat uit voor The Machine**: schakel hem in de desktopapp in via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kon niet starten**: een andere app gebruikt hem misschien. Sluit die app en probeer het opnieuw.
- **Live praten kon niet starten**: controleer je ChatGPT-login of OpenAI-sleutel en probeer het opnieuw.
- **Het starten van Praten duurde te lang** of de AI op je Machine **antwoordt niet**: probeer het over een minuut opnieuw.
- **Live praten heeft de verbinding verloren**: start opnieuw. Wat er is gezegd, blijft in de chat staan.
- Hij zegt dat hij je niet kan verstaan: controleer je microfoon of typ in de chat.
