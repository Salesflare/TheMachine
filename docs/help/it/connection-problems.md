---
title: Una connessione richiede il tuo aiuto
area: troubleshooting
summary: Una fonte indica Serve il tuo aiuto o smette di importare dati. Ecco cosa puoi fare.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: 8ebecc90a678034d
---
## Controlla lo stato

Apri **Connessioni**. Per ogni fonte trovi il suo stato:

- **Riconnessione automatica**: un’interruzione momentanea. La fonte riprova da sola.
- **In attesa della prima sincronizzazione**: la connessione è appena stata stabilita. Attendi qualche minuto.
- **La prossima lettura è alle** 07:00: X e LinkedIn leggono i dati solo durante il giorno. Non devi fare nulla.
- **Configurazione non ancora completata**: nessuno ha ancora effettuato l’accesso qui. Premi **Collega**. La fonte si avvia entro un minuto.
- **Serve il tuo aiuto**: apri **Dettagli**. Trovi una spiegazione del problema e cosa fare.
- **Telefono disconnesso**: il tuo telefono Android non riesce a connettersi alla tua Machine. Apri l’app OpenClaw sul telefono.

Se una fonte non importa nulla per più tempo del solito, viene mostrato **In attesa di una nuova sincronizzazione**. Il messaggio scompare da solo quando la sincronizzazione va a buon fine.

Il numero accanto a **Connessioni** conta solo le fonti che richiedono il tuo aiuto.

## Soluzioni comuni

- «Accedi di nuovo a Google» (o Microsoft): basta premere **Riconnetti** per ripristinare tutte le fonti di quell’account, come Gmail e Calendario.
- «Devi accedere di nuovo»: premi **Riconnetti** e accedi.
- «Serve un programma non presente su questo computer»: esegui il comando sulla scheda della fonte nel terminale di quel computer. Ti indica cosa installare oppure trova un programma che è stato spostato.
- Microsoft sta ancora configurando l’accesso: riprova automaticamente.
- «Riconnetti Microsoft To Do» (o un’altra fonte): premi **Riconnetti** e accedi.
- «richiesta rifiutata», «Impossibile leggere» o «Impossibile raggiungere»: la fonte riprova automaticamente. Se il messaggio continua a comparire, invia una segnalazione da **Aiuto** e poi **Segnala un bug**.
- Slack o Zoom: premi **Riconnetti**. Per una connessione meno recente, premi **Accedi con Slack** o **Accedi con Zoom** e usa lo stesso account.
- Android: apri l’app OpenClaw sul telefono e consenti l’accesso alle notifiche.

Sul tuo computer, `assistant doctor` controlla tutte le fonti e spiega come risolvere ogni problema.

Hai ancora problemi? Consulta [Contatta l’assistenza](get-support.md).
