---
title: Signal-chats
area: connections
summary: Je Signal-chats en -groepen, gelezen via een gekoppeld apparaat van je telefoon. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 608a541188a59407
---
## Wat wordt gelezen

Je chats en groepen, via een gekoppeld apparaat van je telefoon, zoals Signal Desktop. Signal geeft een nieuw gekoppeld apparaat geen oudere berichten, dus je Machine leest berichten vanaf het moment dat je het apparaat koppelt. Een nieuw bericht verschijnt meestal binnen ongeveer 15 seconden op je Machine.

In de [Inbox](inbox.md) betekent één omcirkelde vinkje dat een bericht is verstuurd, twee dat het is afgeleverd en twee ingevulde vinkjes dat het is gelezen. In een groep kunnen deze ontvangstbevestigingen alleen van één lid komen. Signal deelt leesbevestigingen alleen als beide personen ze hebben ingeschakeld.

Foto's, spraakberichten en bestanden worden weergegeven als wat ze zijn ("Heeft een foto verstuurd"), nooit met de inhoud erbij. Media die je maar één keer kunt bekijken, bevatten helemaal geen inhoud. Bewerkingen en verwijderingen volgen wat er op je telefoon is gebeurd. Verdwijnende berichten worden van je Machine verwijderd zodra de timer afloopt.

Stories, reacties, oproepen en Note to Self worden overgeslagen. Niets wordt als gelezen gemarkeerd.

## Wat kan worden verstuurd

Een tekstbericht naar een bestaande chat, maar pas nadat je het hebt goedgekeurd bij de to-do. Een antwoord citeert het bericht waarop je reageert als dat handig is. Berichten worden één voor één verstuurd, met een pauze ertussen.

Als een to-do via e-mail is binnengekomen, maar je met die persoon chat via Signal, vermeld dat dan in de chat van de to-do. The Machine vindt je bestaande chat met die persoon en zet het concept om naar Signal, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

## Koppelen

1. Open in het dashboard **Koppelingen**, vervolgens **Chat**, en kies Signal-chats.
2. Open op je telefoon in Signal Instellingen, **Gekoppelde apparaten**, **Nieuw apparaat koppelen**, en scan de code.

Scannen kan alleen met een tweede scherm: Signal koppelt een apparaat alleen via een QR-code. Of voer `assistant connect signal` uit in een terminal en scan de code die daar verschijnt.

Je Machine bewaart de sleutels van het gekoppelde apparaat zelf. Die verlaten je Machine nooit.

## Als de koppeling stopt

The Machine gebruikt signal-cli, een niet-officiële Signal-client. Je Machine downloadt een vastgezette versie en controleert de checksum voordat hij die uitvoert. Signal kan op elk moment stoppen met het accepteren ervan.

- **Signal heeft deze Machine ontkoppeld**: je hebt de koppeling op je telefoon verwijderd, of Signal heeft de koppeling beëindigd. Druk in **Koppelingen** op **Opnieuw koppelen** en scan een nieuwe code.
- **Werk The Machine bij voor Signal**: Signal accepteert de Signal-client van deze Machine niet meer. Werk The Machine bij.

## Verwijderen

Open **Koppelingen**, kies Signal-chats, tik op **Details** en daarna op **Ontkoppelen**. Je Machine verwijdert de sleutels en alles wat hij voor Signal heeft bewaard. Verwijder de koppeling daarna ook op je telefoon: open Signal, Instellingen, **Gekoppelde apparaten**, tik op The Machine en ontkoppel het.
