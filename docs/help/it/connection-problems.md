---
title: Una connessione richiede assistenza
area: troubleshooting
summary: Una fonte mostra Serve il tuo aiuto o smette di importare dati. Ecco cosa provare.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: c5792be7ad320c1c
---
## Controlla lo stato

Apri **Connessioni**. Ogni fonte indica il proprio stato:

- **Riconnessione automatica**: un’interruzione momentanea. La fonte riprova da sola.
- **In attesa della prima sincronizzazione**: la connessione è appena stata stabilita. Attendi qualche minuto.
- **Prossima lettura alle** 07:00: X e LinkedIn leggono i dati solo durante il giorno. Non devi fare nulla.
- **Configurazione non ancora completata**: non è ancora stato effettuato l’accesso. Premi **Collega**. La fonte inizierà a funzionare entro un minuto.
- **Serve il tuo aiuto**: apri **Dettagli**. Troverai una spiegazione del problema e cosa fare.
- **Telefono disconnesso**: il tuo telefono Android non riesce a raggiungere la tua Machine. Apri l’app OpenClaw sul telefono.

Se una fonte non importa nulla da più tempo del solito, mostra **In attesa di una nuova sincronizzazione**. Il messaggio scompare da solo quando la sincronizzazione va a buon fine.

Il numero accanto a **Connessioni** conta solo le fonti che richiedono il tuo aiuto.

## Soluzioni comuni

- «Accedi di nuovo a Google» (o Microsoft): una sola operazione di **Riconnetti** ripristina tutte le fonti di quell’account, come Gmail e Calendario.
- «Devi accedere di nuovo»: premi **Riconnetti** e accedi.
- «È necessario un programma non presente su questo computer»: esegui il comando mostrato nella scheda della fonte, in un terminale su quel computer. Ti indica cosa installare oppure individua un programma che è stato spostato.
- Se Microsoft sta ancora configurando l’accesso, riprova da sola.
- «Riconnetti Microsoft To Do» (o un’altra fonte): premi **Riconnetti** e accedi.
- «Richiesta rifiutata», «Impossibile leggere» o «Impossibile raggiungere»: la fonte riprova da sola. Se il messaggio continua a comparire, invia una segnalazione da **Qualcosa non va?**.
- Slack o Zoom: premi **Riconnetti**. Se la connessione è meno recente, premi **Accedi con Slack** o **Accedi con Zoom** e usa lo stesso account.
- Android: apri l’app OpenClaw sul telefono e consenti l’accesso alle notifiche.

Sul tuo computer, `assistant doctor` controlla tutte le fonti e indica come risolvere ogni problema.

Hai ancora problemi? Consulta [Contatta l’assistenza](get-support.md).
