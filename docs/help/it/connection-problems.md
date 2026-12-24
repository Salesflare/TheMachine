---
title: Una connessione richiede assistenza
area: troubleshooting
summary: Una fonte indica **Serve il tuo aiuto** o smette di importare dati. Ecco cosa puoi provare.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: 19541a85c00787a2
---
## Controlla lo stato

Apri **Connessioni**. Ogni fonte indica il proprio stato:

- **Riconnessione automatica**: un breve intoppo. La connessione riprova da sola.
- **In attesa della prima sincronizzazione**: la connessione è appena stata effettuata. Attendi qualche minuto.
- **Legge di nuovo alle** 07:00: X e LinkedIn leggono i dati solo durante il giorno. Non devi fare nulla.
- **Configurazione non ancora completata**: non è ancora stato effettuato l’accesso a questa fonte. Premi **Collega**. La connessione si avvia entro un minuto.
- **Serve il tuo aiuto**: apri **Dettagli**. Troverai una spiegazione del problema e le istruzioni per risolverlo.
- **Bloccato dalla tua organizzazione**: le regole Microsoft della tua azienda impediscono a The Machine di accedere. Chiedi all’amministratore. Consulta [Se la tua organizzazione blocca l’accesso](microsoft.md#if-your-organization-blocks-it).
- **Telefono disconnesso**: il tuo telefono Android non riesce a comunicare con la tua Machine. Apri l’app The Machine sul telefono, oppure l’app OpenClaw se hai effettuato la connessione in quel modo.

Una fonte che non importa nulla da più tempo del solito mostra **In attesa di una nuova sincronizzazione**. Lo stato si aggiorna da solo quando la sincronizzazione va a buon fine.

Il numero accanto a **Connessioni** conta solo le fonti per cui **Serve il tuo aiuto**.

## Soluzioni comuni

- «Accedi di nuovo a Google» (o Microsoft): basta **Riconnetti** per ripristinare tutte le fonti di quell’account, come Gmail e Calendario.
- «È necessario accedere di nuovo»: premi **Riconnetti** e accedi.
- «È necessario un programma che non è presente su questo computer»: esegui in un terminale su quel computer il comando indicato nella scheda. Ti dice cosa installare oppure individua un programma che è stato spostato.
- Microsoft sta ancora configurando l’accesso: riprova da sola.
- «Riconnetti Microsoft To Do» (o un’altra fonte): premi **Riconnetti** e accedi.
- «Richiesta rifiutata», «Impossibile leggere» o «Impossibile raggiungere»: la connessione riprova da sola. Se il messaggio continua a comparire, invia una segnalazione da **Aiuto**, **Segnala un bug**.
- Slack o Zoom: premi **Riconnetti**. Se la connessione è meno recente, premi **Accedi con Slack** o **Accedi con Zoom** e usa lo stesso account.
- Android: apri l’app The Machine sul telefono e consenti l’accesso alle notifiche. Se hai effettuato la connessione tramite l’app OpenClaw, fai lo stesso anche lì.

Sul tuo computer, `assistant doctor` controlla ogni fonte e spiega come risolvere ciascun problema.

Hai ancora problemi? Consulta [Contatta l’assistenza](get-support.md).
