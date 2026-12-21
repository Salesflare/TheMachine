---
title: Vrienden en het Network
area: fleet
summary: Voeg vrienden toe met hun gebruikersnaam, vind bekenden die een Machine hebben en koppel een Machine op je eigen computer.
covers: friends
code: friends.py, machine/fleet/network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 4f82081fc7f80489
---
## Vrienden

Voeg iemand toe met de exacte gebruikersnaam via het tabblad **Fleet**, onder Vrienden. Vrienden kunnen vragen wie iemand kent, context over meetings en introducties via bekenden krijgen en zien wanneer je bezet bent. Ze zien alleen wanneer je bezet bent, nooit waarmee. Dagen die je agenda niet vermeldt, worden als onbekend weergegeven, nooit als vrij. Je kunt een vriend op elk moment verwijderen of blokkeren.

## Bekenden vinden

Ga in **Fleet** naar **Network**:

- Met ‘Controleren welke van mijn contacten een Machine hebben’ krijg je suggesties van mensen die je kent.
- Met ‘Mensen met mijn e-mailadres mogen mij vinden’ kunnen zij jou vinden.

Beide opties staan standaard aan en staan uit op het beveiligingsniveau Voorzichtig. Je kunt ze op elk moment uitzetten. Je keuze blijft bewaard. Mensen kunnen je vinden via het e-mailadres waarmee je inlogt (dit staat altijd aan) en via je gekoppelde adressen. Elk adres heeft een eigen schakelaar onder **Vindbaar voor**, behalve gedeelde adressen zoals info@. Die blijven uit totdat je ze aanzet.

Zodra je dit aanzet, verschijnen bekenden meteen als to-do. Later komen er ook mensen bij wanneer zij zich aanmelden. Bij elke persoon kun je in het menu ⋯ kiezen voor **Vriend**, **Familie** (**Koppelen** voor een collega), **Niet nu** of **Nooit voorstellen**. Zodra je bevriend bent, krijg je die persoon niet meer als suggestie. Met **Het Network verlaten** verwijder je jezelf uit het Network.

Mensen die worden gevonden, krijgen **Heeft een Machine** in je lijst met personen. Er wordt gekeken naar de adressen in je berichten en de adressen die je bij iemand hebt toegevoegd met **Bewerken**. Heeft iemand zich met een ander adres aangemeld, voeg dat adres dan aan die persoon toe. Op de pagina van iemand die is gevonden, stuurt **Toevoegen als vriend** hetzelfde verzoek als Koppelen. **Toevoegen als familie** staat in het menu ⋯.

Bij iemand zonder Machine staat **Uitnodigen voor The Machine**. Hiermee open je de e-mail die die persoon krijgt onder **Deze e-mail versturen?**. Dit is dezelfde e-mail als bij elke to-do en je kunt hem aanpassen. Er wordt pas iets verstuurd nadat je op **Nu versturen** hebt gedrukt. Sluit het venster en de uitnodiging blijft als to-do staan. Heb je geen mailbox waarmee je kunt versturen, kies dan **Kopiëren** of **Openen in je mail**.

Telefoonnummers tellen ook mee: de nummers in je WhatsApp-chats met mensen aan wie je hebt geschreven of die je hebt ontmoet, en de nummers die je hebt toegevoegd met **Bewerken**. Je gekoppelde WhatsApp-nummer en de nummers onder Over jou maken je vindbaar. Elk nummer heeft een eigen schakelaar onder **Vindbaar voor**. Een nummer vindt iemand alleen als die persoon jou ook heeft opgezocht of als jullie vrienden zijn. Zo kan niemand nummers uitproberen om te zien wie een Machine heeft.

## Afspraken plannen met andere Machines

Wanneer iemand met een Machine schrijft: ‘Laten we volgende week afspreken’, vraagt je Machine aan die van hen wanneer je vrij bent en zoekt hij een tijd die jullie allebei uitkomt, binnen je werkuren. Jullie krijgen allebei één to-do, zoals ‘Afspreken met Alex Example’, met de tijd eronder. Tik op **Boek het**, **Andere tijd** of **Niet nodig**. De uitnodiging wordt pas verstuurd nadat jullie allebei op Boek het hebben getikt.

Alleen je vrije of bezette tijden worden gedeeld, end-to-end versleuteld, voor maximaal 14 dagen en afgerond op 15 minuten. Privéafspraken tellen als bezet. Een Machine kan alleen iets vragen als jullie elkaar allebei e-mails hebben gestuurd. Stel dit in bij **Wat andere Machines de mijne mogen vragen**: **Vrij/bezet om af te spreken** of **Uit**, samen met de duur van je meeting, de buffer en je voorkeurstijden. Elk verzoek verschijnt in Activiteit, onder Agenda.

Een tijd geldt alleen als vrij wanneer je agenda dat aangeeft. Je Machine stelt geen tijden voor als er geen agenda is gekoppeld, als de agenda een dag lang niet kon worden gelezen of als de datum meer dan 30 dagen vooruit ligt. Gebeurtenissen die de hele dag duren tellen mee als ze zijn gemarkeerd als Bezet. Gebeurtenissen die als Vrij zijn gemarkeerd, tellen nooit mee. Een gebeurtenis die de hele dag duurt en door een to-do wordt toegevoegd, is Vrij, tenzij je die dagen afwezig of bezet bent. In dat geval staat er ‘bezet’ voordat je de gebeurtenis toevoegt.

Heeft de ander geen Machine of reageert die niet, dan bevat het e-mailconcept een link waarmee die persoon een van je vrije tijden kan kiezen. De gekozen tijd verschijnt als to-do met **Boek het**. Er wordt pas iets geboekt nadat je erop hebt getikt.

De link toont alleen vrije tijden volgens dezelfde regels en verder niets over jou. De link verloopt zodra de meeting is geboekt of na 14 dagen. In de e-mail staat ‘Kies een tijd’. Onderaan de pagina staat ‘De Machine van Alex heeft deze tijden gevonden. Ontvang die van jou.’, met je voornaam. Zet dit uit met **Voettekst bij boekingslinks**. Elke link en keuze verschijnt in Activiteit.

## Een Machine op je eigen computer

Zo sluit je een Machine die je zelf beheert aan op het Network:

1. Open in het dashboard van je Machine **Instellingen** en druk op **Word lid van het Network**.
2. Log in op de pagina die wordt geopend (of maak een account aan) en bevestig. Je Machine pikt dit vanzelf op, zonder opnieuw op te starten.

Als het Network een Machine die je al hebt gekoppeld niet meer herkent, open dan **Fleet** en druk op **Opnieuw koppelen**. Log in op de pagina die wordt geopend en bevestig.

Je kunt het ook met code doen: druk op **Een zelfbeheerde Machine koppelen** op je accountpagina op app.themachine.computer. Voer daarna `assistant fleet-pair` uit met de code op je computer en start opnieuw op. De code werkt één keer en is 15 minuten geldig.

Je kunt maximaal 5 Machines per account hebben. Je kunt elke Machine daar loskoppelen.
