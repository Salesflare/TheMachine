---
title: Google Calendar
area: connections
summary: Je meetings, zodat je goed voorbereid bent en ze kunt opvolgen. Er verandert niets tenzij je erop tikt.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 1f6790b2877df070
---
## Wat wordt gelezen

Je afspraken van 7 dagen geleden tot 30 dagen vooruit, inclusief terugkerende afspraken. Ze staan in het tabblad [Agenda](calendar.md) en helpen bij to-do's over een meeting. Bestanden bij een uitnodiging worden alleen bewaard als titel en link.

## Wat je ermee kunt doen

Niets uit zichzelf. Hij beantwoordt nooit een uitnodiging en nodigt pas mensen uit nadat je ze op naam en e-mailadres hebt goedgekeurd.

Als de login schrijfrechten voor agenda's heeft, kun je een afspraak zonder gasten toevoegen, wijzigen of verwijderen in je eigen agenda of in een gedeelde agenda die je mag bewerken. Je moet elke wijziging zelf bevestigen: in [Agenda](calendar.md) of via een to-do die deze optie biedt. Een login via **Google koppelen** geeft alleen leesrechten.

Op je eigen computer kan een to-do ook een wijziging voorstellen in een andere agenda van dat Google-account, die niet bij **Koppelingen** staat. De agenda en het account worden vermeld. Er verandert niets totdat je erop tikt. Als je zelf om de wijziging vraagt, kan je Machine die ook rechtstreeks uitvoeren.

In je eigen agenda kun je ook mensen uitnodigen via het formulier in [Agenda](calendar.md). Op de knop staat hoeveel mensen een uitnodiging krijgen. Google verstuurt de uitnodigingen zodra je erop tikt.

### Mensen uitnodigen via een to-do

Vraag erom in een to-do, bijvoorbeeld: ‘zet dit donderdag om 3 uur in mijn agenda en nodig Sam uit’. De to-do toont elke gast met naam en e-mailadres. Op de knop staat hoeveel mensen je uitnodigt: **Toevoegen en 2 mensen uitnodigen**. Google mailt ze de uitnodiging nadat je die hebt goedgekeurd, niet eerder. Als de gasten, tijd of titel van de afspraak intussen zijn gewijzigd, wordt er niets verstuurd. De to-do meldt dat en je moet het opnieuw vragen.

- Je kunt ook gasten toevoegen aan een afspraak die jij organiseert, of ze verwijderen. Als er al gasten bij een afspraak staan, verandert er verder niets als je dit via een to-do doet.
- Gasten zijn mensen uit de berichten van de to-do, of iemand die je noemt of van wie je het e-mailadres invult. Als iemand twee e-mailadressen heeft, of twee mensen dezelfde naam hebben, vraagt de app welke je bedoelt.
- Staat de afspraak al in je agenda met een deel van die gasten, dan kun je de anderen eraan toevoegen. Zo wordt niemand twee keer uitgenodigd.
- In [Talk](talk-live.md) noemt de vraag de gasten en antwoord je met ja. Bij meer dan vijf gasten blijven ze op het scherm staan.
- Dit werkt in je eigen agenda, als de login schrijfrechten heeft. In een agenda die iemand met je heeft gedeeld, biedt de app de afspraak zonder gasten aan en meldt dat erbij. Outlook-agenda's kun je niet wijzigen vanuit The Machine.

## Koppelen

Op een gehoste Machine koppel je dit samen met Gmail: ga op je installatiepagina naar **Mail en agenda** en tik op **Google koppelen**.

Op je eigen computer, nadat je die [aan je account hebt gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, daarna **Agenda**, kies Google Calendar en tik op **Inloggen met Google**. Dit wordt samen met Gmail gekoppeld.

Met je eigen app: voer `assistant connect calendar` uit of open daar **Je eigen app gebruiken**. Je kiest vervolgens welke agenda wordt gelezen.

## Verwijderen

- Op een gehoste Machine: tik op **Ontkoppelen** naast het adres op je installatiepagina. Gmail en Agenda worden dan voor dat adres verwijderd.
- Op je eigen computer: open **Koppelingen**, open de agenda, tik op **Details** en daarna op **Ontkoppelen**.

## Verwijderen bij Google

Open in je Google-account Beveiliging en daarna Je koppelingen met apps en services van derden. Verwijder de app. Zie [Gmail](gmail.md).
