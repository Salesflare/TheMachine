---
title: Google Calendar
area: connections
summary: Le tue riunioni, così puoi prepararti e fare un seguito. Non cambia nulla finché non tocchi.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 1f6790b2877df070
---
## Cosa legge

I tuoi eventi dai 7 giorni precedenti fino ai 30 giorni successivi, inclusi gli eventi ricorrenti. Li trovi nella scheda [Calendario](calendar.md) e aiutano a creare attività relative a una riunione. Gli allegati agli inviti vengono conservati solo come titolo e link.

## Cosa può fare

Non fa nulla autonomamente. Non risponde mai agli inviti e invita persone solo dopo che le hai approvate per nome e indirizzo.

Se l’accesso consente di modificare i calendari, puoi aggiungere, modificare o eliminare un evento senza invitati, sul tuo calendario o su uno condiviso che puoi modificare. Ogni modifica richiede un tuo tocco: in [Calendario](calendar.md) o da un’attività che lo consente. Un accesso avviato con **Collega Google** consente solo la lettura.

Sul tuo computer, un’attività può anche proporti una modifica a un altro calendario di quell’account Google, non presente in **Connessioni**. Indica il calendario e l’account e non cambia nulla finché non tocchi. Quando sei tu a chiedere la modifica, la tua Machine può anche applicarla direttamente.

Sul tuo calendario, puoi anche invitare persone dal modulo di [Calendario](calendar.md). Il pulsante indica quante persone riceveranno un invito e Google invia gli inviti quando lo tocchi.

### Invitare persone da un’attività

Chiedilo in un’attività, per esempio: «mettilo giovedì alle 15 e invita Sam». L’attività mostra ogni invitato con nome e indirizzo e il pulsante indica quanti sono: **Aggiungi e invita 2**. Google invia loro l’invito via email solo dopo la tua approvazione. Se nel frattempo cambiano gli invitati, l’orario o il titolo dell’evento, l’invito non viene inviato: l’attività te lo segnala e dovrai richiederlo di nuovo.

- Può anche aggiungere invitati a un evento che organizzi o rimuoverli. Se un evento ha già degli invitati, da un’attività non puoi fare altre modifiche.
- Gli invitati possono essere persone citate nei messaggi dell’attività o persone di cui indichi il nome o l’indirizzo. Se una persona ha due indirizzi o due persone hanno lo stesso nome, ti chiede quale scegliere.
- Se l’evento è già sul tuo calendario con alcuni di quegli invitati, ti propone di aggiungere gli altri, così nessuno riceve un doppio invito.
- In [Chat](talk-live.md), la domanda indica gli invitati e tu rispondi sì. Se gli invitati sono più di cinque, la richiesta resta in attesa sullo schermo.
- Funziona sul tuo calendario, se l’accesso consente di modificarlo. Su un calendario condiviso con te, propone l’evento senza invitati e te lo segnala. Da The Machine non puoi modificare i calendari di Outlook.

## Collegarlo

Su una Machine ospitata, si collega insieme a Gmail: nella pagina di configurazione, sotto **Posta e calendario**, premi **Collega Google**.

Sul tuo computer, dopo averla [associata al tuo account](friends.md#a-machine-on-your-own-computer), apri **Connessioni**, poi **Calendario**, scegli Google Calendar e premi **Accedi con Google**. Si collega insieme a Gmail.

Con la tua app: esegui `assistant connect calendar` oppure apri **Usa la tua app** lì. Ti chiede quale calendario leggere.

## Rimuoverlo

- Su una Machine ospitata: nella pagina di configurazione, premi **Disconnetti** accanto all’indirizzo. Gmail e Calendar verranno rimossi per quell’indirizzo.
- Sul tuo computer: apri **Connessioni**, seleziona il calendario, poi **Dettagli** e **Disconnetti**.

## Disinstallarlo da Google

Nel tuo Account Google, apri Sicurezza, poi Le tue connessioni ad app e servizi di terze parti e rimuovi l’app. Vedi [Gmail](gmail.md).
