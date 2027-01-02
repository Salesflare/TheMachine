---
title: Google Calendar
area: connections
summary: Le tue riunioni, per prepararti e fare i follow-up. Non cambia nulla finché non tocchi.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 6fa8137b21e893e8
---
## Cosa legge

Eventi degli ultimi 7 giorni e dei prossimi 30, con gli eventi ricorrenti già compilati. Gli eventi dei giorni successivi vengono letti quando li apri o chiedi informazioni. Un evento aggiunto dalla tua Machine compare subito. Gli eventi sono visibili nella scheda [Calendario](calendar.md) e aiutano le attività relative a una riunione. I file allegati a un invito vengono conservati solo con il titolo e il link.

## Cosa può fare

Niente da sola. Non risponde mai a un invito e invita persone solo dopo che le approvi indicando nome e indirizzo.

Se l’accesso consente di modificare i calendari, puoi aggiungere, modificare o eliminare un evento senza invitati, sul tuo calendario o su uno condiviso su cui puoi intervenire. Devi confermare ogni modifica con un tocco: nel [Calendario](calendar.md) o da un’attività che la propone.

**Collega Google**, **Accedi con Google** e `assistant connect calendar` chiedono a Google l’accesso in sola lettura. Sul tuo computer, un accesso per cui hai concesso tu il permesso di modificare il calendario tramite `gog` può consentire modifiche.

Sul tuo computer, un’attività può anche proporre una modifica su un altro calendario del tuo account Google, non presente in **Connessioni**. Indica il calendario e l’account e non cambia nulla finché non tocchi. Se chiedi tu la modifica, la tua Machine può anche farla direttamente.

Con un accesso che consente di modificare, puoi invitare persone anche dal modulo del [Calendario](calendar.md). Il pulsante indica chi riceverà un invito o quante persone lo riceveranno. Google invia gli inviti quando lo tocchi.

### Invitare persone da un’attività

Serve un accesso che consenta di modificare. Richiedilo in un’attività, per esempio: «mettilo giovedì alle 3 e invita Sam». L’attività mostra ogni invitato con nome e indirizzo. Il pulsante indica chi o quante persone: **Aggiungi e invita Sam** oppure **Aggiungi e invita 2**.

Google invia l’invito via email dopo la tua approvazione, non prima. Se nel frattempo sono cambiati gli invitati, l’orario o il titolo dell’evento, non viene inviato nulla: l’attività te lo segnala e devi richiederlo di nuovo.

- Può anche aggiungere invitati a un evento che organizzi o rimuoverli. Se un evento ha già degli invitati, da un’attività non cambia nient’altro.
- **Modifica** ti permette di [aggiungere o rimuovere invitati](calendar.md) prima che venga inviato qualsiasi invito. Puoi anche scriverlo nella chat dell’attività, per esempio: «invita anche Kim».
- Indica gli invitati come ne parli: «invita Sam», «invita anche mia figlia». L’indirizzo viene preso dal tuo [Graph](graph.md), quindi non devi specificarlo. Se ci sono più indirizzi, usa quello a cui li hai invitati l’ultima volta; altrimenti, quello che usate più spesso tra voi.
- Se ci sono più persone con lo stesso nome, sceglie un familiare o la persona a cui sei chiaramente più legato. Se non è ancora sicura, ti chiede una volta chi intendi e intanto prepara l’evento con gli altri.
- Più eventi, fino a 12, vengono raccolti in un unico elenco con un solo pulsante, per esempio **Aggiungi 9 eventi e invita 2**. L’elenco mostra tutte le date. Se non è possibile aggiungere un evento, la relativa riga spiega il motivo e il pulsante ti permette di riprovare solo con quello.
- Se l’evento è già nel tuo calendario con alcuni degli invitati, ti propone di aggiungere gli altri, così nessuno riceve due inviti.
- In [Parla](talk-live.md), la domanda indica gli invitati e tu rispondi di sì. Se gli invitati sono più di cinque, resta in attesa sullo schermo.
- Funziona sul tuo calendario. Su un calendario condiviso con te da un’altra persona, propone l’evento senza invitati e te lo segnala. Non puoi modificare i calendari Outlook da The Machine.

## Collegarlo

Su una Machine ospitata, si collega insieme a Gmail: nella pagina di configurazione, sotto **Posta e calendario**, premi **Collega Google**.

Sul tuo computer, dopo averla [abbinata al tuo account](friends.md#a-machine-on-your-own-computer), apri **Connessioni**, poi **Calendario**, scegli Google Calendar e premi **Accedi con Google**. Si collega insieme a Gmail.

Con la tua app: esegui `assistant connect calendar` oppure apri **Usa la tua app**. Ti chiede quale calendario leggere.

## Rimuoverlo

- Su una Machine ospitata: aprila in **Connessioni**, poi **Dettagli** e **Disconnetti**. Verranno rimossi Gmail e Calendar per quell’indirizzo.
- Sul tuo computer: apri **Connessioni**, seleziona il calendario, poi **Dettagli** e **Disconnetti**.

## Disinstallarlo da Google

Nel tuo Account Google, apri Sicurezza, poi Le tue connessioni ad app e servizi di terze parti e rimuovi l’app. Vedi [Gmail](gmail.md).
