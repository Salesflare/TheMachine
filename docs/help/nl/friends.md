---
title: Vrienden en het Network
area: fleet
summary: Voeg vrienden toe met hun gebruikersnaam, vind bekenden met een Machine en koppel een Machine op je eigen computer.
covers: friends
code: machine/fleet/friends.py, machine/fleet/network.py, machine/fleet/meet.py, machine/app/meet.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 91652e76e1d13cf1
---
## Vrienden

Voeg iemand toe met de exacte gebruikersnaam, in het tabblad **Fleet** onder **Vrienden**. Vrienden kunnen vragen wie iemand kent, context over meetings en warme introducties krijgen en zien wanneer je bezet bent. Ze zien alleen wanneer je bezet bent, nooit waarvoor. Dagen waarover je agenda niets aangeeft, worden weergegeven als onbekend, nooit als vrij. Je kunt een vriend op elk moment verwijderen of blokkeren.

## Bekenden vinden

In **Fleet**, onder **Network**:

- Met ‘Controleren welke van mijn contacten een Machine hebben’ stel je bekenden voor.
- Met ‘Mensen met mijn e-mailadres mogen mij vinden’ kunnen zij jou vinden.

Beide opties staan standaard aan en zijn uitgeschakeld op het beveiligingsniveau Voorzichtig. Je kunt elke optie op elk moment uitschakelen. Je keuze blijft bewaard. Mensen kunnen je vinden via je e-mailadres voor inloggen, dat altijd aanstaat, en via je gekoppelde adressen. Elk adres heeft een eigen schakelaar onder **Vindbaar voor**, behalve gedeelde adressen zoals info@, die uit blijven staan totdat je ze inschakelt.

Als je dit inschakelt, verschijnen bekenden meteen als to-do en ook wanneer ze later lid worden. Bij elke persoon kun je kiezen uit **Vriend** en **Familie** (**Koppelen** voor een collega), **Niet nu** en **Nooit voorstellen** in het ⋯-menu. Zodra je vrienden bent, wordt die persoon niet meer voorgesteld. Met **Het Network verlaten** haal je jezelf uit het Network.

Mensen die het systeem vindt, krijgen **Heeft een Machine** in je lijst met Personen. Het controleert de adressen in je berichten en de adressen die je bij iemand hebt toegevoegd met **Bewerken**. Als iemand zich met een ander adres heeft geregistreerd, voeg dat dan toe aan die persoon. Op de pagina van iemand die het systeem heeft gevonden, verstuurt **Toevoegen als vriend** hetzelfde verzoek als Koppelen (**Toevoegen als familie** staat in het ⋯-menu).

Voor iemand zonder Machine verschijnt **Uitnodigen voor The Machine**. Daarmee wordt de e-mail geopend die die persoon krijgt, met de tekst in **Deze e-mail versturen?**. Dat is dezelfde e-mail als voor elke to-do en je kunt de tekst aanpassen. Er wordt niets verstuurd voordat je op **Nu versturen** drukt. Sluit het venster en de uitnodiging blijft als to-do staan. Zonder mailbox waarmee je kunt versturen, kun je **Kopiëren** of **Openen in je mail** kiezen.

Telefoonnummers tellen ook mee: de nummers in je WhatsApp-chats met mensen aan wie je een bericht hebt gestuurd of die je hebt ontmoet, en de nummers die je met **Bewerken** hebt toegevoegd. Je gekoppelde WhatsApp-nummer en de nummers onder Over jou maken je vindbaar. Elk heeft een eigen schakelaar onder **Vindbaar voor**. Een nummer kan iemand alleen vinden als die persoon jou ook heeft opgezocht of als jullie vrienden zijn. Zo kan niemand nummers uitproberen om te zien wie een Machine heeft.

## Afspraken plannen met andere Machines

Als iemand met een Machine schrijft ‘laten we volgende week afspreken’, vraagt jouw Machine aan die van die persoon wanneer je vrij bent en zoekt hij een tijd die jullie allebei uitkomt, binnen je werkuren. Jullie krijgen allebei één to-do, zoals ‘Afspreken met Alex Example’, met de tijd eronder. Tik op **Boek het**, **Andere tijd** of **Niet nodig**. De uitnodiging wordt pas verstuurd als jullie allebei op Boek het hebben getikt.

Alleen vrij of bezet wordt end-to-end versleuteld gedeeld, voor maximaal 14 dagen en afgerond op 15 minuten. Privéafspraken tellen als bezet. Een Machine kan alleen iets vragen als jullie elkaar allebei een e-mail hebben gestuurd. Stel dit in onder **Wat andere Machines de mijne mogen vragen**: **Vrij/bezet om af te spreken** of **Uit**, samen met de duur van je meeting, de buffertijd en je voorkeurstijden. Elke aanvraag verschijnt in Activiteit, onder Agenda.

Een tijd geldt alleen als vrij wanneer je agenda dat aangeeft. Je Machine stelt geen tijden voor als er geen agenda is gekoppeld, als de agenda een dag lang niet kon worden gelezen of voor meer dan 30 dagen vooruit. Gebeurtenissen die de hele dag duren tellen als bezet wanneer ze als Bezet zijn gemarkeerd. Gebeurtenissen die als Vrij zijn gemarkeerd tellen nooit als bezet. Een gebeurtenis die de hele dag duurt en door een to-do wordt toegevoegd, is Vrij, tenzij je die dagen afwezig bent of al iets hebt gepland. In dat geval staat er ‘bezet’ voordat je de gebeurtenis toevoegt.

Heeft de ander geen Machine of komt er geen antwoord? Dan bevat het e-mailconcept een link waarmee die persoon een van je vrije tijden kan kiezen. De gekozen tijd verschijnt als to-do met **Boek het**. Er wordt niets geboekt voordat je daarop tikt.

Een Google-login die [alleen je agenda kan lezen](google-calendar.md#what-it-can-do), kan geen afspraken boeken. Je Machine vraagt het dan niet aan de Machine van de ander: de link staat in je e-mailconcept. Als de ander bij een gekozen tijd op **Boek het** tikt, krijg je een e-mail met die tijd, die je kunt controleren en versturen.

De link toont alleen vrije tijden volgens dezelfde regels en verder niets over jou. De link verloopt zodra de meeting is geboekt of na 14 dagen. In de e-mail staat ‘Kies een tijd’. Onderaan de pagina staat ‘De Machine van Alex heeft deze tijden gevonden. Ontdek die van jou.’, met je voornaam. Schakel dit uit met **Voettekst bij boekingslinks**. Elke link en gekozen tijd verschijnt in Activiteit.

## Een Machine op je eigen computer

Zo word je lid van het Network vanaf een Machine die je zelf beheert:

1. Open in het dashboard van je Machine **Instellingen** en druk op **Word lid van het Network**.
2. Log in op de pagina die wordt geopend (of maak een account aan) en bevestig. Je Machine neemt dit zelf over. Je hoeft hem niet opnieuw te starten.

Als het Network een Machine die je al hebt gekoppeld niet meer herkent, open je **Fleet** en druk je op **Opnieuw koppelen**. Log in en bevestig op de pagina die wordt geopend.

Je kunt ook nog steeds de code gebruiken: druk op **Een zelfgehoste Machine koppelen** op je accountpagina op app.themachine.computer, voer daarna `assistant fleet-pair` uit met de code op je computer en start de Machine opnieuw op. De code kan één keer worden gebruikt en is 15 minuten geldig.

Je kunt maximaal 5 Machines aan één account koppelen. Je kunt elke Machine daar loskoppelen.
