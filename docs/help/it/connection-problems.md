---
title: Una connessione richiede il tuo intervento
area: troubleshooting
summary: Una fonte indica **Serve il tuo aiuto** o smette di importare dati. Ecco cosa puoi fare.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: 5ebf56b2b34eb999
---
## Controlla lo stato

Apri **Connessioni**. Ogni fonte indica il suo stato:

- **Riconnessione automatica**: un problema momentaneo. La connessione riprova da sola.
- **In attesa della prima sincronizzazione**: la connessione è appena stata effettuata. Attendi qualche minuto.
- **Lettura successiva alle** 07:00: X e LinkedIn leggono i dati solo durante il giorno. Non devi fare nulla.
- **Configurazione non ancora completata**: nessuno ha ancora effettuato l’accesso a questa fonte. Premi **Collega**. La connessione si avvia entro un minuto.
- **Serve il tuo aiuto**: apri **Dettagli**. Qui trovi cosa non ha funzionato e cosa fare.
- **Bloccato dalla tua organizzazione**: le regole Microsoft della tua azienda impediscono a The Machine di accedere. Chiedi aiuto all’amministratore. Vedi [Se la tua organizzazione blocca l’accesso](microsoft.md#if-your-organization-blocks-it).
- **Telefono disconnesso**: il tuo telefono Android non comunica con la tua Machine. Apri l’app The Machine sul telefono oppure l’app OpenClaw, se hai effettuato la connessione in quel modo.

Se una fonte non importa dati per più tempo del solito, indica **In attesa di una nuova sincronizzazione**. L’avviso scompare da solo quando una sincronizzazione va a buon fine.

Il numero accanto a **Connessioni** conta solo le fonti che richiedono il tuo aiuto.

## Soluzioni comuni

- «Accedi di nuovo a Google» (o Microsoft): basta premere **Riconnetti** una volta per ripristinare tutte le fonti di quell’account, come Gmail e Calendario. L’avviso compare quando la sessione di accesso è scaduta o hai rimosso l’accesso di The Machine dal tuo account Google o Microsoft.
- «Devi accedere di nuovo»: premi **Riconnetti** e accedi.
- «Serve un programma che non è su questo computer»: esegui il comando indicato nella relativa scheda, in un terminale su quel computer. Ti indica cosa installare oppure individua un programma che è stato spostato.
- Microsoft sta ancora configurando l’accesso: riprova da sola.
- «Ricollega Microsoft To Do» (o un’altra fonte): premi **Riconnetti** e accedi.
- «richiesta rifiutata», «Impossibile leggere» o «Impossibile raggiungere»: la connessione riprova da sola. Se l’avviso continua a comparire, invia una segnalazione da **Aiuto**, **Segnala un bug**.
- Slack o Zoom: premi **Riconnetti**. Se la connessione è stata configurata tempo fa, premi **Accedi con Slack** o **Accedi con Zoom** e usa lo stesso account.
- Android: apri l’app The Machine sul telefono e consenti l’accesso alle notifiche. Se hai effettuato la connessione tramite l’app OpenClaw, consenti l’accesso anche lì.

Sul tuo computer, `assistant doctor` controlla tutte le fonti e indica come risolvere ogni problema.

Hai ancora problemi? Vedi [Contatta l’assistenza](get-support.md).
