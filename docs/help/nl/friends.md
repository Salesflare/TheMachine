---
title: Vrienden en het Network
area: fleet
summary: Voeg vrienden toe met hun gebruikersnaam, vind bekenden die een Machine hebben en koppel een Machine op je eigen computer.
covers: friends
code: machine/fleet/friends.py, machine/fleet/network.py, meet.py, machine/app/meet.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 8690138bf0dcdb78
---
## Vrienden

Voeg iemand toe met diens exacte gebruikersnaam. Ga daarvoor in het tabblad **Fleet** naar Vrienden. Vrienden kunnen vragen wie iemand kent, meetingcontext en warme introducties krijgen en zien wanneer je bezet bent. Ze zien alleen wanneer je bezet bent, nooit waarvoor. Dagen waarover je agenda geen informatie geeft, worden als onbekend weergegeven, nooit als vrij. Je kunt een vriend op elk moment verwijderen of blokkeren.

## Mensen vinden die je kent

Ga in **Fleet** naar **Network**:

- Met ‘Controleren welke van mijn contacten een Machine hebben’ krijg je suggesties van mensen die je kent.
- Met ‘Mensen met mijn e-mailadres mij laten vinden’ kunnen zij jou vinden.

Beide opties staan standaard aan en staan uit op het beveiligingsniveau Careful. Je kunt ze op elk moment uitzetten. Je keuze blijft bewaard. Mensen kunnen je vinden via het e-mailadres waarmee je inlogt, dat altijd aanstaat, en via je gekoppelde adressen. Voor elk adres is er een eigen schakelaar onder **Vindbaar voor**. Gedeelde adressen zoals info@ staan uit totdat je ze aanzet.

Mensen die je kent verschijnen meteen als to-do zodra je dit aanzet, en ook wanneer ze zich later aanmelden. Bij ieder van hen kun je kiezen voor **Vriend** en **Familie** (**Koppelen** voor een collega), **Niet nu** en **Nooit voorstellen** in het menu ⋯. Zodra jullie vrienden zijn, worden ze niet meer voorgesteld. Met **Het Network verlaten** haal je jezelf uit het Network.

Mensen die het systeem vindt, krijgen **Heeft een Machine** in je lijst met Personen. Er wordt gekeken naar adressen in je berichten en naar adressen die je aan een persoon hebt toegevoegd met **Bewerken**. Als iemand zich met een ander adres heeft aangemeld, voeg je dat adres aan die persoon toe. Op de pagina van iemand die is gevonden, stuurt **Toevoegen als vriend** hetzelfde verzoek als Koppelen. **Toevoegen als familie** staat in het menu ⋯.

Iemand zonder Machine krijgt de optie **Uitnodigen voor The Machine**. Daarmee open je de e-mail die die persoon krijgt onder **Deze e-mail versturen?**. Dit is dezelfde e-mail als bij elke to-do en je kunt hem aanpassen. Er wordt pas iets verstuurd als je op **Nu versturen** drukt. Sluit het venster en de uitnodiging blijft als to-do staan. Heb je geen mailbox waarmee je kunt versturen, kies dan **Kopiëren** of **Openen in je mail**.

Telefoonnummers tellen ook mee: de nummers in je WhatsApp-chats met mensen aan wie je hebt geschreven of die je hebt ontmoet, en de nummers die je hebt toegevoegd met **Bewerken**. Je gekoppelde WhatsApp-nummer en de nummers onder Over jou maken je vindbaar, elk met een eigen schakelaar onder **Vindbaar voor**. Een nummer vindt iemand alleen als diegene jou ook heeft opgezocht of als jullie vrienden zijn. Zo kan niemand nummers uitproberen om te zien wie een Machine heeft.

## Afspraken maken met andere Machines

Als iemand met een Machine schrijft: ‘Laten we volgende week afspreken’, vraagt jouw Machine aan die van die persoon wanneer jullie allebei vrij zijn en zoekt hij een geschikt tijdstip binnen je werkuren. Jullie krijgen allebei één to-do, bijvoorbeeld ‘Afspreken met Alex Example’, met de tijd eronder. Tik op **Boek het**, **Andere tijd** of **Niet nodig**. De uitnodiging wordt pas verstuurd als jullie allebei op Boek het hebben getikt.

Alleen vrij of bezet wordt gedeeld, end-to-end versleuteld, voor maximaal 14 dagen en afgerond op 15 minuten. Privéafspraken tellen als bezet. Een Machine kan dit alleen vragen als jullie elkaar allebei e-mails hebben gestuurd. Stel dit in onder **Wat andere Machines de mijne mogen vragen**: **Vrij/bezet om af te spreken** of **Uit**, samen met de duur van je meetings, de buffertijd en je voorkeurstijden. Elk verzoek verschijnt in Activiteit, onder Agenda.

Een tijdstip telt alleen als vrij als je agenda dat aangeeft. Je Machine stelt geen tijden voor als er geen agenda is gekoppeld, als je agenda een dag lang niet kon worden gelezen of voor meer dan 30 dagen vooruit. Afspraken die de hele dag duren tellen als bezet als ze als Bezet zijn gemarkeerd. Afspraken die als Vrij zijn gemarkeerd, tellen nooit als bezet. Een afspraak die de hele dag duurt en die een to-do toevoegt, is Vrij, tenzij je die dagen afwezig bent of al iets hebt gepland. In dat geval staat er ‘bezet’ voordat je de afspraak toevoegt.

Is er geen Machine, of komt er geen antwoord, dan bevat het concept van de e-mail een link waarmee die persoon een van je vrije tijden kan kiezen. De gekozen tijd verschijnt als to-do met **Boek het**. Er wordt niets geboekt voordat je erop tikt.

De link toont alleen vrije tijden volgens dezelfde regels en verder niets over jou. De link verloopt zodra de meeting is geboekt of na 14 dagen. In de e-mail staat ‘Kies een tijd’. Onderaan de pagina staat ‘De Machine van Alex heeft deze tijden gevonden. Ontdek wat jouw Machine kan.’, met je voornaam. Zet dit uit met **Voettekst bij boekingslinks**. Elke link en keuze verschijnt in Activiteit.

## Een Machine op je eigen computer

Zo sluit je je aan bij het Network vanaf een Machine die je zelf beheert:

1. Open in het dashboard van je Machine **Instellingen** en druk op **Word lid van het Network**.
2. Log in op de pagina die wordt geopend, of maak een account aan, en bevestig. Je Machine pikt dit vanzelf op, zonder opnieuw opstarten.

Als het Network een Machine die je al hebt gekoppeld niet meer herkent, open je **Fleet** en druk je op **Opnieuw koppelen**. Log in en bevestig op de pagina die wordt geopend.

Je kunt ook de code gebruiken: druk op **Een zelfgehoste Machine koppelen** op je accountpagina op app.themachine.computer. Voer daarna `assistant fleet-pair` uit met de code op je computer en start opnieuw op. De code werkt één keer en is 15 minuten geldig.

Je kunt maximaal 5 Machines per account koppelen. Je kunt elke Machine daar ontkoppelen.
