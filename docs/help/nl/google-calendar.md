---
title: Google Calendar
area: connections
summary: Je meetings, zodat je voorbereid bent en opvolging kunt geven. Er verandert niets totdat je tikt.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 6fa8137b21e893e8
---
## Wat er wordt gelezen

Je afspraken van 7 dagen geleden tot 30 dagen vooruit, inclusief terugkerende afspraken. Latere afspraken worden gelezen wanneer je ze opent of ernaar vraagt. Een afspraak die The Machine toevoegt, is meteen beschikbaar. Ze staan op het tabblad [Agenda](calendar.md) en helpen bij to-do's over een meeting. Bestanden bij een uitnodiging worden alleen bewaard als titel en link.

## Wat je ermee kunt doen

Niets uit zichzelf. Hij beantwoordt nooit een uitnodiging en nodigt pas mensen uit nadat je ze op naam en adres hebt goedgekeurd.

Als de login agenda's mag wijzigen, kun je een afspraak toevoegen, wijzigen of verwijderen, zonder gasten, in je eigen agenda of in een gedeelde agenda die je mag bewerken. Je bevestigt elke wijziging zelf met een tik, in de [Agenda](calendar.md) of via een to-do die de wijziging aanbiedt.

**Google koppelen**, **Inloggen met Google** en `assistant connect calendar` vragen Google alleen om leesrechten. Op je eigen computer kan een login waaraan je zelf schrijfrechten voor de agenda hebt gegeven met `gog` wel wijzigingen aanbrengen.

Op je eigen computer kan een to-do ook een wijziging aanbieden in een andere agenda in dat Google-account, die niet bij **Koppelingen** staat. Hij noemt de agenda en het account en verandert niets totdat je tikt. Als je zelf om de wijziging vraagt, kan je Machine die ook rechtstreeks uitvoeren.

Met een login met schrijfrechten kun je ook mensen uitnodigen via het formulier in [Agenda](calendar.md). Op de knop staat wie een uitnodiging krijgt, of om hoeveel mensen het gaat. Google verstuurt de uitnodigingen zodra je erop tikt.

### Mensen uitnodigen via een to-do

Hiervoor is een login met schrijfrechten nodig. Vraag erom in een to-do, bijvoorbeeld: “zet dit op donderdag om 3 uur en nodig Sam uit”. In de to-do staan alle gasten met hun naam en adres. Op de knop staat wie of hoeveel mensen je uitnodigt: **Toevoegen en Sam uitnodigen** of **Toevoegen en 2 uitnodigen**.

Google mailt de uitnodiging pas nadat je die hebt goedgekeurd. Als de gasten, tijd of titel van de afspraak intussen zijn gewijzigd, wordt er niets verstuurd: de to-do meldt dat en je vraagt er opnieuw om.

- Je Machine kan ook gasten toevoegen aan een afspraak die je organiseert, of ze verwijderen. Als er al gasten bij een afspraak staan, verandert een to-do verder niets aan die afspraak.
- **Bewerken** kan [gasten toevoegen of verwijderen](calendar.md) voordat er iets wordt verstuurd. Je kunt het ook in de chat van de to-do zeggen, bijvoorbeeld: “nodig Kim ook uit”.
- Noem gasten zoals je over ze praat: “nodig Sam uit”, “nodig mijn dochter ook uit”. Het adres haalt hij uit je [Graph](graph.md), dus je hoeft het niet zelf op te geven. Zijn er meerdere adressen, dan kiest hij het adres waarmee je die persoon eerder hebt uitgenodigd, of anders het adres dat jullie het vaakst gebruiken.
- Als meerdere mensen bij een naam passen, kiest hij iemand uit je familie of degene met wie je duidelijk de beste band hebt. Twijfelt hij dan nog, dan vraagt hij één keer wie je bedoelt. Ondertussen zet hij de afspraak alvast klaar met de anderen.
- Meerdere afspraken tegelijk, maximaal 12, staan in één lijst met één knop, bijvoorbeeld **9 afspraken toevoegen en 2 uitnodigen**. In de lijst staan alle datums. Als iets niet lukt, staat de reden bij die afspraak en biedt de knop alleen die afspraak opnieuw aan.
- Als de afspraak al in je agenda staat met een deel van die gasten, biedt je Machine aan de anderen eraan toe te voegen, zodat niemand twee keer wordt uitgenodigd.
- In [Gesprek](talk-live.md) noemt de vraag de gasten en antwoord je met ja. Bij meer dan vijf gasten wacht de vraag op het scherm.
- Dit werkt in je eigen agenda. In een agenda die iemand met je deelt, stelt je Machine voor de afspraak zonder gasten toe te voegen en zegt hij dat erbij. Je kunt Outlook-agenda's niet wijzigen via The Machine.

## Koppelen

Op een gehoste Machine wordt Google Calendar samen met Gmail gekoppeld: druk op je installatiepagina onder **Mail en agenda** op **Google koppelen**.

Op je eigen computer, nadat je Machine [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer): open **Koppelingen**, daarna **Agenda**, kies Google Calendar en druk op **Inloggen met Google**. Google Calendar wordt samen met Gmail gekoppeld.

Met je eigen app: voer `assistant connect calendar` uit of open daar **Je eigen app gebruiken**. Je Machine vraagt welke agenda hij moet lezen.

## Verwijderen

- Op een gehoste Machine: open de agenda in **Koppelingen**, daarna **Details** en **Ontkoppelen**. Hiermee verwijder je Gmail en Google Calendar voor dat adres.
- Op je eigen computer: open **Koppelingen**, open de agenda, kies **Details** en daarna **Ontkoppelen**.

## Verwijderen uit Google

Open in je Google-account Beveiliging en daarna Je koppelingen met apps en services van derden. Verwijder daar de app. Zie [Gmail](gmail.md).
