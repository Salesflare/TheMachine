---
title: Vrienden en het Network
area: fleet
summary: Voeg vrienden toe met hun gebruikersnaam, ontdek wie je kent en een Machine heeft, en koppel een Machine op je eigen computer.
covers: friends
code: machine/fleet/friends.py, machine/fleet/network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: d4161294fb86b9e7
---
## Vrienden

Voeg iemand toe met de exacte gebruikersnaam, in het tabblad **Fleet** onder **Vrienden**. Vrienden kunnen vragen wie iemand kent, context voor meetings en warme introducties krijgen en zien wanneer je bezet bent. Ze zien alleen wanneer je bezet bent, nooit waarvoor. Dagen waarover je agenda geen informatie geeft, worden als onbekend weergegeven, nooit als vrij. Je kunt een vriend op elk moment verwijderen of blokkeren.

## Mensen vinden die je kent

In **Fleet**, onder **Network**:

- Met ‘Controleren welke van mijn contacten een Machine hebben’ krijg je suggesties van mensen die je kent.
- Met ‘Mensen met mijn e-mailadres kunnen mij vinden’ kunnen zij je vinden.

Beide opties staan standaard aan en staan uit op het beveiligingsniveau Voorzichtig. Je kunt ze op elk moment uitzetten. Je keuze blijft bewaard. Mensen kunnen je vinden via je login-e-mailadres, dat altijd zichtbaar is, en via de adressen die je hebt gekoppeld. Voor elk adres staat een eigen schakelaar onder **Vindbaar voor**, behalve voor gedeelde adressen zoals info@. Die blijven uit totdat je ze aanzet.

Zodra je dit aanzet, verschijnen mensen die je kent meteen als to-do. Mensen die later lid worden, verschijnen ook. Bij elke suggestie staan **Vriend**, **Familie** (**Koppelen** voor een collega), **Niet nu** en **Nooit voorstellen** in het menu ⋯. Zodra jullie vrienden zijn, krijg je geen suggesties meer voor die persoon. Met **Het Network verlaten** verlaat je het Network.

Mensen die het systeem vindt, krijgen **Heeft een Machine** in je lijst met personen. Het controleert de adressen in je berichten en de adressen die je bij iemand hebt gezet met **Bewerken**. Heeft iemand zich met een ander adres aangemeld, voeg dat adres dan toe aan die persoon. Op de pagina van iemand die het systeem heeft gevonden, verstuurt **Toevoegen als vriend** hetzelfde verzoek als **Koppelen**. **Toevoegen als familie** staat in het menu ⋯.

Bij iemand zonder Machine staat **Uitnodigen voor The Machine**. Daarmee open je de e-mail die die persoon krijgt, onder **Deze e-mail versturen?**. Net als bij elke to-do kun je die e-mail aanpassen. Er wordt pas iets verstuurd nadat je op **Nu versturen** hebt gedrukt. Sluit het venster en de uitnodiging blijft als to-do staan. Als je geen mailbox hebt waarmee je kunt versturen, kun je **Kopiëren** of **Openen in je mail** kiezen.

Telefoonnummers tellen ook mee: de nummers in je WhatsApp-chats met mensen aan wie je hebt geschreven of die je hebt ontmoet, en de nummers die je hebt toegevoegd met **Bewerken**. Je gekoppelde WhatsApp-nummer en de nummers onder Over jou maken je vindbaar. Voor elk nummer staat een eigen schakelaar onder **Vindbaar voor**. Een nummer vindt iemand alleen als die persoon jou ook heeft opgezocht, of als jullie vrienden zijn. Zo kan niemand nummers uitproberen om te zien wie een Machine heeft.

## Afspraken maken met andere Machines

Als iemand met een Machine schrijft ‘zullen we volgende week afspreken?’, vraagt jouw Machine die van die persoon om vrije momenten en zoekt een moment dat voor jullie allebei past, binnen je werkuren. Jullie krijgen allebei één to-do, zoals ‘Afspreken met Alex Example’, met de tijd eronder. Kies **Boek het**, **Andere tijd** of **Niet nodig**. De uitnodiging wordt pas verstuurd nadat jullie allebei op **Boek het** hebben gedrukt.

Alleen vrij of bezet wordt gedeeld, end-to-end versleuteld, voor maximaal 14 dagen en afgerond op 15 minuten. Privéafspraken tellen als bezet. Een Machine kan dit alleen vragen als jullie elkaar over en weer hebben gemaild. Stel dit in onder **Wat andere Machines de mijne mogen vragen**: **Vrij/bezet om af te spreken** of **Uit**, samen met de duur van je meeting, de buffer en je voorkeurstijden. Elke aanvraag staat in Activiteit, onder Agenda.

Een moment telt alleen als vrij als je agenda dat aangeeft. Je Machine stelt geen momenten voor als er geen agenda is gekoppeld, als de agenda een dag lang niet kon worden gelezen, of als het moment meer dan 30 dagen vooruit ligt. Afspraken die de hele dag duren tellen als bezet als ze als Bezet zijn gemarkeerd. Afspraken die als Vrij zijn gemarkeerd, tellen nooit als bezet. Een afspraak die de hele dag duurt en die een to-do toevoegt, is Vrij, tenzij je die dagen afwezig bent of hebt vrijgenomen. In dat geval staat er ‘bezet’ voordat je de afspraak toevoegt.

Is daar geen Machine, of komt er geen antwoord? Dan bevat het concept van de e-mail een link waarmee de ander een van je vrije momenten kan kiezen. Die keuze wordt een to-do met **Boek het**. Er wordt niets geboekt voordat je erop drukt.

De link toont alleen vrije momenten, volgens dezelfde regels, en niets anders over jou. De link vervalt zodra de meeting is geboekt of na 14 dagen. In de e-mail staat ‘Kies een tijd’. Onderaan de pagina staat ‘De Machine van Alex heeft deze momenten gevonden. Haal die van jou.’, met je voornaam. Zet dit uit met **Voettekst bij boekingslinks**. Elke link en elke keuze staat in Activiteit.

## Een Machine op je eigen computer

Zo sluit je een Machine die je zelf beheert aan op het Network:

1. Open **Instellingen** in het dashboard van je Machine en druk op **Word lid van het Network**.
2. Log in op de pagina die wordt geopend, of maak een account aan, en bevestig. Je Machine pikt dit vanzelf op, zonder opnieuw op te starten.

Als het Network een Machine die je al hebt gekoppeld niet meer herkent, open dan **Fleet** en druk op **Opnieuw koppelen**. Log in en bevestig op de pagina die wordt geopend.

De methode met code werkt ook nog: druk op **Een zelfgehoste Machine koppelen** op je accountpagina op app.themachine.computer. Voer daarna `assistant fleet-pair` uit met de code op je computer en start opnieuw op. De code werkt één keer en is 15 minuten geldig.

Je kunt maximaal 5 Machines per account hebben. Je kunt elke Machine daar loskoppelen.
