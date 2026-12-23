---
title: Una connessione richiede il tuo aiuto
area: troubleshooting
summary: Una fonte indica **Serve il tuo aiuto** o smette di importare dati. Ecco cosa puoi provare.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: af9a2cc691f572ce
---
## Controlla lo stato

Apri **Connessioni**. Ogni fonte indica il suo stato:

- **Riconnessione automatica**: un’interruzione momentanea. La fonte riprova da sola.
- **In attesa della prima sincronizzazione**: la connessione è appena stata attivata. Attendi qualche minuto.
- **Prossima lettura alle** 07:00: X e LinkedIn leggono i dati solo di giorno. Non devi fare nulla.
- **Configurazione non ancora completata**: nessuno ha ancora effettuato l’accesso. Premi **Collega**. La connessione si avvia entro un minuto.
- **Serve il tuo aiuto**: apri **Dettagli**. Troverai cosa è andato storto e cosa fare.
- **Bloccato dalla tua organizzazione**: le regole Microsoft della tua azienda impediscono a The Machine di accedere. Chiedi all’amministratore. Vedi [Se la tua organizzazione blocca l’accesso](microsoft.md#if-your-organization-blocks-it).
- **Telefono disconnesso**: il tuo telefono Android non riesce a raggiungere la tua Machine. Apri l’app The Machine sul telefono oppure l’app OpenClaw, se hai effettuato la connessione in quel modo.

Una fonte che non importa nulla da più tempo del solito mostra **In attesa di una nuova sincronizzazione**. Lo stato si aggiorna automaticamente quando riesce una sincronizzazione.

Il numero accanto a **Connessioni** conta solo le fonti che richiedono il tuo aiuto.

## Soluzioni comuni

- «Accedi di nuovo a Google» (o Microsoft): premi **Riconnetti** una volta per ripristinare tutte le fonti di quell’account, come Gmail e Calendario.
- «devi accedere di nuovo»: premi **Riconnetti** e accedi.
- «serve un programma non presente su questo computer»: esegui il comando sulla relativa scheda nel terminale di quel computer. Ti dice cosa installare oppure trova un programma che è stato spostato.
- Microsoft sta ancora configurando l’accesso: riprova automaticamente.
- «Riconnetti Microsoft To Do» (o un’altra fonte): premi **Riconnetti** e accedi.
- «ha rifiutato una richiesta», «Impossibile leggere» o «Impossibile raggiungere»: la fonte riprova automaticamente. Se il messaggio continua a comparire, invia una segnalazione da **Aiuto**, **Segnala un bug**.
- Slack o Zoom: premi **Riconnetti**. Se la connessione è meno recente, premi **Accedi con Slack** o **Accedi con Zoom** e usa lo stesso account.
- Android: apri l’app OpenClaw sul telefono e consentile di accedere alle notifiche.

Sul tuo computer, `assistant doctor` controlla ogni fonte e indica come risolvere ciascun problema.

Hai ancora problemi? Vedi [Contatta l’assistenza](get-support.md).
