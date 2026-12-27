---
title: Google Calendar
area: connections
summary: Je meetings, zodat je voorbereid bent en opvolging kunt geven. Er verandert niets totdat je tikt.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 74b3287cf49fcc96
---
## Wat er wordt gelezen

Je afspraken van 7 dagen geleden tot 30 dagen vooruit, inclusief terugkerende afspraken. Ze staan op het tabblad [Agenda](calendar.md) en helpen bij to-do's over een meeting. Bestanden bij een uitnodiging worden alleen bewaard als titel en link.

## Wat je ermee kunt doen

Niets uit zichzelf. Hij beantwoordt nooit een uitnodiging en nodigt pas mensen uit nadat je ze op naam en adres hebt goedgekeurd.

Als de login toestemming heeft om agenda's te wijzigen, kun je zonder gasten een afspraak toevoegen, wijzigen of verwijderen in je eigen agenda of in een gedeelde agenda die je mag bewerken. Elke wijziging gebeurt pas als je tikt: in [Agenda](calendar.md) of bij een to-do die deze optie biedt. Een login via **Google koppelen** kan alleen lezen.

Op je eigen computer kan een to-do ook een wijziging aanbieden in een andere agenda in dat Google-account, die niet bij **Koppelingen** staat. Hij noemt de agenda en het account en verandert niets totdat je tikt. Als je zelf om de wijziging vraagt, kan je Machine die ook rechtstreeks uitvoeren.

In je eigen agenda kun je ook mensen uitnodigen via het formulier in [Agenda](calendar.md). Op de knop staat hoeveel mensen een uitnodiging krijgen. Google verstuurt de uitnodigingen zodra je tikt.

### Mensen uitnodigen via een to-do

Vraag erom in een to-do, bijvoorbeeld: "zet dit donderdag om 3 uur in mijn agenda en nodig Sam uit". De to-do toont elke gast met naam en adres. Op de knop staat hoeveel gasten er zijn: **Toevoegen en 2 mensen uitnodigen**. Google mailt ze de uitnodiging nadat je akkoord bent gegaan, niet eerder. Als de gasten, tijd of titel van de afspraak intussen zijn gewijzigd, wordt er niets verstuurd. Dat staat dan in de to-do, en je kunt het opnieuw vragen.

- Je Machine kan ook gasten toevoegen aan een afspraak die je organiseert, of ze verwijderen. Als er al gasten bij een afspraak staan, verandert een to-do verder niets aan die afspraak.
- Gasten zijn mensen uit de berichten bij de to-do, of iemand die je noemt of van wie je het adres invoert. Als iemand twee adressen heeft, of twee mensen dezelfde naam hebben, vraagt je Machine welke je bedoelt.
- Meerdere afspraken tegelijk, maximaal 12, staan in één lijst met één knop, bijvoorbeeld **9 afspraken toevoegen en 2 mensen uitnodigen**. In de lijst staan alle datums. Als iets niet lukt, staat de reden bij die afspraak en biedt de knop alleen die afspraak opnieuw aan.
- Als de afspraak al in je agenda staat met een deel van die gasten, biedt je Machine aan de anderen eraan toe te voegen, zodat niemand twee keer wordt uitgenodigd.
- In [Gesprek](talk-live.md) noemt de vraag de gasten en antwoord je met ja. Bij meer dan vijf gasten wacht de vraag op het scherm.
- Dit werkt in je eigen agenda, als de login wijzigingen mag maken. In een agenda die iemand met je deelt, biedt je Machine de afspraak zonder gasten aan en vermeldt hij dat. Outlook-agenda's kunnen niet vanuit The Machine worden gewijzigd.

## Koppelen

Op een gehoste Machine wordt Google Calendar samen met Gmail gekoppeld: druk op je installatiepagina onder **Mail en agenda** op **Google koppelen**.

Op je eigen computer, nadat je Machine [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, daarna **Agenda**, kies Google Calendar en druk op **Inloggen met Google**. Google Calendar wordt samen met Gmail gekoppeld.

Met je eigen app: voer `assistant connect calendar` uit of open daar **Je eigen app gebruiken**. Je Machine vraagt welke agenda hij moet lezen.

## Verwijderen

- Op een gehoste Machine: druk op je installatiepagina naast het adres op **Ontkoppelen**. Gmail en Calendar voor dat adres worden dan verwijderd.
- Op je eigen computer: open **Koppelingen**, open de agenda, kies **Details** en daarna **Ontkoppelen**.

## Verwijderen uit Google

Open in je Google-account Beveiliging en daarna Je koppelingen met apps en services van derden. Verwijder daar de app. Zie [Gmail](gmail.md).
