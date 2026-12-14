---
title: Vrienden en het Network
area: fleet
summary: Voeg vrienden toe met hun gebruikersnaam, vind bekenden die een Machine hebben en koppel een Machine op je eigen computer.
covers: friends
code: friends.py, network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 3bc4e8662c75de25
---
## Vrienden

Voeg iemand toe met diens exacte gebruikersnaam, via het tabblad **Fleet** onder Vrienden. Vrienden kunnen vragen wie iemand kent, context rond meetings en warme introducties krijgen en zien wanneer je het druk hebt (alleen drukke tijden, nooit waarvoor). Dagen waarover je agenda geen informatie geeft, worden als onbekend weergegeven, nooit als vrij. Je kunt een vriend op elk moment verwijderen of blokkeren.

## Bekenden vinden

Ga in **Fleet** naar **Network**:

- Met ‘Kijken welke contacten een Machine hebben’ krijg je suggesties van mensen die je kent.
- Met ‘Mensen met mijn e-mailadres mij laten vinden’ kunnen zij jou vinden.

Beide opties staan standaard aan en zijn uitgeschakeld op het beveiligingsniveau Voorzichtig. Je kunt een van beide op elk moment uitschakelen. Je keuze blijft bewaard. Mensen kunnen je vinden via het e-mailadres waarmee je inlogt (altijd ingeschakeld) en via je gekoppelde adressen. Voor elk adres is er een aparte schakelaar onder **Vindbaar voor**. Gedeelde adressen, zoals info@, blijven uitgeschakeld totdat je ze inschakelt.

Zodra je dit inschakelt, verschijnen bekenden meteen als to-do. Ook mensen die zich later aanmelden, verschijnen als to-do. Bij elk van hen kun je kiezen voor **Vriend** en **Familie** (**Koppelen** voor een collega), **Niet nu** of **Nooit voorstellen** in het menu ⋯. Zodra jullie vrienden zijn, worden ze niet meer voorgesteld. Met **Het Network verlaten** haal je jezelf uit het Network.

Mensen die zijn gevonden, krijgen de status **Heeft een Machine** in je lijst met personen. Er wordt gekeken naar de adressen in je berichten en de adressen die je bij iemand hebt toegevoegd via **Bewerken**. Heeft iemand zich met een ander adres aangemeld, voeg dat dan toe aan die persoon. Op de pagina van iemand die is gevonden, verstuurt **Toevoegen als vriend** hetzelfde verzoek als Koppelen (**Toevoegen als familie** staat in het menu ⋯).

Bij iemand zonder Machine staat **Uitnodigen voor The Machine**. Daarmee wordt de e-mail die diegene ontvangt geopend in **Deze e-mail versturen?**. Dit is dezelfde e-mail als bij elke to-do, en je kunt die aanpassen. Er wordt niets verstuurd voordat je op **Nu versturen** tikt. Sluit de e-mail en de uitnodiging blijft als to-do staan. Heb je geen mailbox waarmee je kunt versturen, kies dan **Kopiëren** of **Openen in je mail**.

Telefoonnummers tellen ook mee: de nummers in je WhatsApp-chats met mensen aan wie je een bericht hebt gestuurd of met wie je hebt afgesproken, en de nummers die je hebt toegevoegd via **Bewerken**. Je gekoppelde WhatsApp-nummer en de nummers onder Over jou maken je vindbaar. Voor elk nummer is er een aparte schakelaar onder **Vindbaar voor**. Een nummer kan iemand alleen vinden als die jou ook heeft opgezocht, of als jullie vrienden zijn. Zo kan niemand nummers proberen om te zien wie een Machine heeft.

## Afspraken plannen met andere Machines

Als iemand met een Machine schrijft: ‘Laten we volgende week afspreken’, vraagt jouw Machine aan die van de ander wanneer jullie vrij zijn en zoekt een tijd die jullie allebei uitkomt, binnen je werkuren. Jullie krijgen allebei één to-do, bijvoorbeeld ‘Afspreken met Alex Example’, met de tijd eronder. Tik op **Boek het**, **Andere tijd** of **Niet nodig**. De uitnodiging wordt pas verstuurd als jullie allebei op Boek het hebben getikt.

Alleen vrij of bezet wordt gedeeld, end-to-end versleuteld, voor maximaal 14 dagen en afgerond op 15 minuten. Privéafspraken tellen als bezet. Een Machine kan alleen iets opvragen als jullie elkaar allebei een e-mail hebben gestuurd. Stel dit in onder **Wat andere Machines de mijne mogen vragen**: **Vrij/bezet om af te spreken** of **Uit**, met de duur van je meeting, de buffertijd en je voorkeurstijden. Elk verzoek staat onder Agenda in Activiteit.

Een tijd geldt alleen als vrij wanneer je agenda dat aangeeft. Je Machine stelt geen tijden voor als er geen agenda is gekoppeld, als je agenda een dag lang niet kon worden gelezen of als een tijd meer dan 30 dagen vooruit ligt. Afspraken die de hele dag duren tellen als bezet wanneer ze als Bezet zijn gemarkeerd. Afspraken die als Vrij zijn gemarkeerd, tellen nooit mee als bezet. Een to-do voegt een afspraak die de hele dag duurt toe als Vrij, tenzij je afwezig bent of die dagen hebt geblokkeerd. In dat geval staat er ‘bezet’ voordat je de afspraak toevoegt.

Heeft de ander geen Machine of komt er geen antwoord, dan bevat het concept van de e-mail een link waarmee diegene een van je vrije tijden kan kiezen. De gekozen tijd verschijnt als to-do met **Boek het**. Er wordt niets geboekt voordat je erop tikt.

De link toont alleen vrije tijden, volgens dezelfde regels, en verder niets over jou. De link vervalt zodra de meeting is geboekt of na 14 dagen. In de e-mail staat ‘Kies een tijd’. Onderaan staat: ‘Alex' Machine heeft deze tijden gevonden. Ontdek je eigen Machine.’, met je voornaam. Schakel dit uit met **Voettekst bij boekingslinks**. Elke link en elke keuze staat in Activiteit.

## Een Machine op je eigen computer

Zo sluit je een Machine die je zelf beheert aan op het Network:

1. Open in het dashboard van je Machine **Instellingen** en druk op **Word lid van het Network**.
2. Log in op de pagina die wordt geopend (of maak een account aan) en bevestig. Je Machine wordt vanzelf gekoppeld, zonder opnieuw opstarten.

Herkent het Network een Machine die je al eerder hebt gekoppeld niet meer? Open dan **Fleet** en druk op **Opnieuw koppelen**. Log in op de pagina die wordt geopend en bevestig.

Je kunt ook nog steeds de methode met code gebruiken: druk op **Een zelfgehoste Machine koppelen** op je accountpagina op app.themachine.computer, voer vervolgens `assistant fleet-pair` uit met de code op je computer en start opnieuw op. De code werkt één keer en is 15 minuten geldig.

Je kunt maximaal 5 Machines per account gebruiken. Je kunt elke Machine daar ontkoppelen.
