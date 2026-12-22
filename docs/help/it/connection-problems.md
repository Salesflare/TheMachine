---
title: Serve il tuo aiuto per una connessione
area: troubleshooting
summary: Una fonte mostra «Serve il tuo aiuto» oppure smette di ricevere dati. Ecco cosa provare.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: cab0fbfc3fefde71
---
## Controlla lo stato

Apri **Connessioni**. Ogni fonte indica il suo stato:

- **Riconnessione automatica**: un breve intoppo. Riprova automaticamente.
- **In attesa della prima sincronizzazione**: connessione appena attivata. Attendi qualche minuto.
- **Legge di nuovo alle** 07:00: X e LinkedIn leggono i dati solo di giorno. Non devi fare nulla.
- **Configurazione non ancora completata**: non è ancora stato effettuato l’accesso. Seleziona **Collega**. La connessione si attiva entro un minuto.
- **Serve il tuo aiuto**: apri **Dettagli**. Trovi la causa del problema e cosa fare.
- **Bloccato dalla tua organizzazione**: le regole Microsoft della tua azienda impediscono a The Machine di accedere. Chiedi all’amministratore. Vedi [Se la tua organizzazione blocca l’accesso](microsoft.md#if-your-organization-blocks-it).
- **Telefono disconnesso**: il tuo telefono Android non riesce a raggiungere la tua Machine. Apri l’app OpenClaw sul telefono.

Una fonte che non riceve dati da più tempo del solito mostra **In attesa di una nuova sincronizzazione**. Lo stato si aggiorna automaticamente quando una sincronizzazione va a buon fine.

Il numero accanto a **Connessioni** conta solo le fonti che richiedono il tuo aiuto.

## Soluzioni comuni

- «Accedi di nuovo a Google» (o Microsoft): basta selezionare **Riconnetti** per ripristinare tutte le fonti di quell’account, come Gmail e Calendar.
- «devi accedere di nuovo»: seleziona **Riconnetti** e accedi.
- «richiede un programma non presente su questo computer»: esegui il comando sulla scheda in un terminale del computer. Ti indica cosa installare o trova un programma che è stato spostato.
- Microsoft sta ancora configurando l’accesso: riprova automaticamente.
- «Riconnetti Microsoft To Do» (o un’altra fonte): seleziona **Riconnetti** e accedi.
- «richiesta rifiutata», «Impossibile leggere» o «Impossibile raggiungere»: riprova automaticamente. Se continua a mostrare questo messaggio, invia una segnalazione da **Aiuto**, **Segnala un bug**.
- Slack o Zoom: seleziona **Riconnetti**. Se la connessione è meno recente, seleziona **Accedi con Slack** o **Accedi con Zoom** e usa lo stesso account.
- Android: apri l’app OpenClaw sul telefono e consenti l’accesso alle notifiche.

Sul tuo computer, `assistant doctor` controlla ogni fonte e indica come risolvere ciascun problema.

Il problema persiste? Vedi [Contatta l’assistenza](get-support.md).
