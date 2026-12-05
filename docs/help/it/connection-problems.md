---
title: Una connessione richiede assistenza
area: troubleshooting
summary: Una fonte mostra Serve il tuo aiuto o smette di importare dati. Ecco cosa puoi provare.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: beb27938b59d4bf1
---
## Controlla lo stato

Apri **Connessioni**. Ogni fonte indica il proprio stato:

- **Riconnessione automatica**: un breve intoppo. Riprova da sola.
- **In attesa della prima sincronizzazione**: la connessione è appena stata stabilita. Attendi qualche minuto.
- **Prossima lettura alle** 07:00: X e LinkedIn leggono i dati solo di giorno. Non devi fare nulla.
- **Configurazione non ancora completata**: nessuno ha ancora effettuato l’accesso. Premi **Collega**. La connessione si avvia entro un minuto.
- **Serve il tuo aiuto**: apri **Dettagli**. Troverai una spiegazione del problema e cosa fare.
- **Telefono disconnesso**: il tuo telefono Android non riesce a raggiungere la tua Machine. Apri l’app OpenClaw sul telefono.

Se una fonte non importa nulla per più tempo del solito, mostra **In attesa di una nuova sincronizzazione**. Lo stato si aggiorna da solo quando riesce una sincronizzazione.

Il numero su **Connessioni** conta solo le fonti che richiedono il tuo aiuto.

## Soluzioni comuni

- «Accedi di nuovo a Google» (o Microsoft): basta selezionare **Riconnetti** per ripristinare tutte le fonti di quell’account, come Gmail e Calendario.
- «devi accedere di nuovo»: seleziona **Riconnetti** ed effettua l’accesso.
- «richiede un programma non presente su questo computer»: esegui il comando sulla scheda in un terminale di quel computer. Indica cosa installare oppure trova un programma che è stato spostato.
- Microsoft sta ancora configurando l’accesso: riprova da sola.
- «Riconnetti Microsoft To Do» (o un’altra fonte): seleziona **Riconnetti** ed effettua l’accesso.
- «richiesta rifiutata», «Impossibile leggere» o «Impossibile raggiungere»: la fonte riprova da sola. Se il messaggio continua a comparire, invia una segnalazione da **Qualcosa non va?**.
- Slack: seleziona **Riconnetti**. Hai effettuato la connessione con una chiave Maton? Controlla la chiave e la connessione Slack in Maton.
- Android: apri l’app OpenClaw sul telefono e consentile di accedere alle notifiche.

Sul tuo computer, `assistant doctor` controlla tutte le fonti e indica come risolvere ogni problema.

Hai ancora problemi? Consulta [Contatta l’assistenza](get-support.md).
