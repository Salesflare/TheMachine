---
title: Google Calendar
area: connections
summary: Le tue riunioni, così puoi prepararti e fare seguito. Non cambia nulla se non tocchi un pulsante.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: b0a93849ef62743a
---
## Cosa legge

I tuoi eventi dai 7 giorni passati ai 30 giorni successivi, con gli eventi ricorrenti inclusi. Li trovi nella scheda [Calendario](calendar.md) e aiutano a creare attività relative a una riunione. I file allegati a un invito vengono conservati solo come titolo e link.

## Cosa può fare

Niente da sola. Non risponde mai a un invito e invita solo le persone che indichi tu.

Se l’accesso consente di modificare i calendari, puoi aggiungere, modificare o eliminare un evento senza invitati, nel tuo calendario o in uno condiviso che puoi modificare. Ogni modifica richiede un tuo tocco: in [Calendario](calendar.md) o su un’attività che offre questa opzione. Un accesso avviato con **Collega Google** consente solo la lettura.

Nel tuo calendario puoi anche invitare persone dal modulo di [Calendario](calendar.md). Il pulsante indica quante persone riceveranno un invito e Google invia gli inviti quando lo tocchi. Un’attività non invita mai nessuno.

## Collegarlo

Su una Machine ospitata, si collega insieme a Gmail: nella pagina di configurazione, sotto **Posta e calendario**, premi **Collega Google**.

Sul tuo computer, dopo averla [associata al tuo account](friends.md#a-machine-on-your-own-computer), apri **Connessioni**, poi **Calendario**, seleziona Google Calendar e premi **Accedi con Google**. Si collega insieme a Gmail.

Con la tua app: esegui `assistant connect calendar` oppure apri **Usa la tua app**. Ti chiede quale calendario leggere.

## Rimuoverlo

- Su una Machine ospitata: premi **Disconnetti** accanto all’indirizzo nella pagina di configurazione. Gmail e Calendar verranno rimossi per quell’indirizzo.
- Sul tuo computer: apri **Connessioni**, seleziona il calendario, poi **Dettagli** e **Disconnetti**.

## Disinstallarlo da Google

Nel tuo Account Google, apri Sicurezza, poi Le tue connessioni ad app e servizi di terze parti e rimuovi l’app. Vedi [Gmail](gmail.md).
