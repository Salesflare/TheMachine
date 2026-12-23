---
title: Signal-chats
area: connections
summary: Je Signal-chats en -groepen, gelezen via een gekoppeld apparaat van je telefoon. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: aeff4b209d06c870
---
## Wat er wordt gelezen

Je chats en groepen, gelezen via een gekoppeld apparaat van je telefoon, zoals Signal Desktop. Signal stuurt geen oudere berichten naar een nieuw gekoppeld apparaat, dus je Machine leest berichten vanaf het moment dat je hem koppelt. Een nieuw bericht komt binnen op je Machine binnen ongeveer 15 seconden.

In de [Inbox](inbox.md) staan omcirkelde vinkjes naast het tijdstip bij berichten die je verstuurt. Eén vinkje betekent dat het bericht is verstuurd, twee vinkjes dat het is afgeleverd en twee ingevulde vinkjes dat het is gelezen. In een groep kunnen deze ontvangstbevestigingen afkomstig zijn van slechts één lid. Signal deelt leesbevestigingen alleen als beide personen die hebben ingeschakeld.

Foto's, spraakberichten en bestanden worden weergegeven als wat ze zijn ("Foto verstuurd"), nooit met hun inhoud. Media die je één keer kunt bekijken, bevatten helemaal geen inhoud. Bewerkingen en verwijderingen volgen wat er op je telefoon is gebeurd. Berichten die verdwijnen, worden van je Machine verwijderd zodra de timer afloopt.

Iemand die in een groep wordt genoemd, wordt weergegeven als "@" met diens naam, of met diens nummer als diegene in de chat geen naam heeft.

Stories, oproepen en Note to Self worden overgeslagen. Niets wordt als gelezen gemarkeerd.

## Wat je kunt versturen

Stuur een tekstbericht in een bestaande chat. Als je iets typt in het gesprek, wordt je bericht zonder citaat verstuurd. Een concept van een to-do citeert het oorspronkelijke bericht alleen als iemand anders sindsdien iets in dezelfde chat heeft geschreven. Berichten worden één voor één verstuurd, met telkens een korte pauze ertussen.

Als een to-do via e-mail is binnengekomen, maar je met die persoon praat op Signal, zeg dat dan in de chat van de to-do. The Machine vindt je bestaande chat met die persoon en zet het concept om naar Signal, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

Reacties worden bij het bericht weergegeven. Beweeg de cursor over het bericht of houd het ingedrukt om met je gekoppelde Signal-account te reageren. Kies dezelfde emoji opnieuw om de reactie te verwijderen, of kies een andere emoji om die te vervangen.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies Signal-chats.
2. Open op je telefoon in Signal **Instellingen**, **Gekoppelde apparaten**, **Nieuw apparaat koppelen** en scan de code.

Je hebt een tweede scherm nodig om de code te scannen: Signal koppelt een apparaat alleen via een QR-code. Je kunt ook `assistant connect signal` uitvoeren in een terminal en de code scannen die daar wordt weergegeven.

Je Machine bewaart de sleutels van het gekoppelde apparaat zelf. Ze verlaten je Machine nooit.

## Als de verbinding wegvalt

The Machine gebruikt signal-cli, een onofficiële Signal-client. Je Machine downloadt een vastgezette versie en controleert de checksum voordat hij die uitvoert. Signal kan op elk moment stoppen met het accepteren ervan.

- **Signal heeft deze Machine ontkoppeld**: je hebt hem op je telefoon verwijderd, of Signal heeft de koppeling beëindigd. Druk op **Opnieuw koppelen** in **Koppelingen** en scan een nieuwe code.
- **Werk The Machine bij voor Signal**: Signal accepteert de Signal-client van deze Machine niet meer. Werk The Machine bij.

## Verwijderen

Open **Koppelingen**, ga naar Signal-chats en kies **Details** en daarna **Ontkoppelen**. Je Machine verwijdert de sleutels en alles wat hij voor Signal heeft bewaard. Verwijder hem daarna ook op je telefoon: open Signal, ga naar **Instellingen** en **Gekoppelde apparaten**, tik op The Machine en ontkoppel hem.
