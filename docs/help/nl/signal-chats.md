---
title: Signal-chats
area: connections
summary: Je Signal-chats en -groepen worden gelezen via een gekoppeld apparaat van je telefoon. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 799a81f9fe51f3cc
---
## Wat The Machine leest

Je chats en groepen, via een gekoppeld apparaat van je telefoon, net als in Signal Desktop. Signal geeft een nieuw gekoppeld apparaat geen oudere berichten, dus The Machine leest berichten vanaf het moment dat je het apparaat koppelt. Een nieuw bericht komt binnen ongeveer 15 seconden op je Machine aan.

In de [Inbox](inbox.md) betekent één omcirkelde vinkje dat een bericht is verstuurd, twee vinkjes dat het is afgeleverd en twee ingevulde vinkjes dat het is gelezen. In een groep kunnen deze ontvangstbevestigingen van slechts één lid komen. Signal deelt leesbevestigingen alleen als beide personen die hebben ingeschakeld.

Foto's, spraakberichten en bestanden worden weergegeven als wat ze zijn ("Heeft een foto verstuurd"), nooit met de inhoud. Media die je maar één keer kunt bekijken, bewaart helemaal geen inhoud. Bewerkingen en verwijderingen volgen wat er op je telefoon is gebeurd. Berichten die verdwijnen, worden van je Machine verwijderd zodra de timer afloopt.

Stories, reacties, oproepen en Note to Self worden overgeslagen. Niets wordt als gelezen gemarkeerd.

## Wat The Machine kan versturen

Verstuur tekst in een bestaande chat. Als je in het gesprek typt, wordt je bericht zonder citaat verstuurd. Een concept voor een to-do citeert het oorspronkelijke bericht alleen als iemand anders sindsdien iets in dezelfde chat heeft geschreven. Berichten worden één voor één verstuurd, met telkens een korte pauze ertussen.

Als een to-do via e-mail is binnengekomen, maar je contact hebt met die persoon via Signal, zeg dat dan in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon en zet het concept om naar Signal, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

## Koppelen

1. Open **Koppelingen** in het dashboard, kies **Chat** en selecteer Signal-chats.
2. Open op je telefoon in Signal Instellingen, **Gekoppelde apparaten**, **Nieuw apparaat koppelen** en scan de code.

Scannen vereist een tweede scherm: Signal koppelt een apparaat alleen via een QR-code. Je kunt ook `assistant connect signal` uitvoeren in een terminal en de code scannen die daar wordt weergegeven.

Je Machine bewaart de sleutels van het gekoppelde apparaat zelf. Die verlaten je Machine nooit.

## Als het niet meer werkt

The Machine gebruikt signal-cli, een onofficiële Signal-client. Je Machine downloadt een vastgezette release en controleert de checksum voordat die wordt uitgevoerd. Signal kan op elk moment stoppen met het accepteren ervan.

- **Signal heeft deze Machine ontkoppeld**: je hebt de koppeling op je telefoon verwijderd, of Signal heeft de koppeling beëindigd. Druk in **Koppelingen** op **Opnieuw koppelen** en scan een nieuwe code.
- **Werk The Machine bij voor Signal**: Signal accepteert de Signal-client van deze Machine niet meer. Werk The Machine bij.

## Verwijderen

Open **Koppelingen**, kies Signal-chats en ga naar **Details**. Kies daarna **Ontkoppelen**. Je Machine verwijdert de sleutels en alles wat voor Signal is bewaard. Verwijder The Machine daarna ook op je telefoon: open Signal, Instellingen, **Gekoppelde apparaten**, tik op The Machine en ontkoppel het.
