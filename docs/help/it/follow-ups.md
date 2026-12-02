---
title: Ricontatti
area: graph
summary: Ricontatta in automatico chi non risponde, per un’intera bacheca o per un singolo progetto. Chiede conferma prima di inviare, a meno che tu non scelga diversamente.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 301c311d3f9dd558
---
Quando una persona smette di rispondere in una bacheca, la tua Machine prepara una bozza di ricontatto con la tua voce e nella stessa conversazione. La funzione è disattivata finché non la attivi. Se una delle tue skill è adatta alla bacheca, le bozze la seguono, anche per quanto riguarda l’ordine dei contenuti nell’email.

## Attivarla

Tocca **⋯** in una bacheca, poi **Ricontatti…** e seleziona **Ricontatta se non c’è risposta**. La funzione vale per tutti i progetti della bacheca. Puoi anche toccare **Ricontatti disattivati** sotto il nome della bacheca o **Ricontattali** in una fase con progetti senza risposta da almeno 10 giorni.

Per un singolo progetto, tocca **Ricontatti…** nel menu **⋯** della bacheca o nella pagina del progetto. **Per questo progetto** ti permette di scegliere **Attivo**, **Disattivata** o l’impostazione della bacheca. L’impostazione del progetto prevale su quella della bacheca.

## Impostazioni

- Per impostazione predefinita, aspetta da 3 a 7 giorni senza risposta. La bozza di ricontatto viene preparata dopo il tempo di attesa più breve e inviata entro quello più lungo, anche se hai quasi esaurito il limite di utilizzo.
- **Solo nei giorni lavorativi**: nei giorni di riposo non vengono preparate né inviate bozze (in **Impostazioni** > **Notifiche** > **Orario di lavoro**). Quello che scade in quei giorni aspetta fino alla mattina del tuo prossimo giorno lavorativo. L’opzione è attiva per il lavoro e disattivata per gli impegni personali.
- Per impostazione predefinita, ricontatta da 1 a 3 volte. Invia sempre il numero minimo di ricontatti e prepara una bozza per gli altri. Quando pensa che sia meglio fermarsi, la bozza spiega il motivo ("La Machine si fermerebbe qui: 9 email senza risposta da agosto") e non è selezionata: puoi inviarla, saltarla o scegliere **Ferma i ricontatti qui**. Non supera mai il numero massimo.
- **Fasi**: per impostazione predefinita, **Tutte le fasi aperte**, quindi non l’ultima fase della bacheca né Fermi o rifiutati. **Personalizza** ti permette di attivare o disattivare le fasi e di impostare un tempo di attesa specifico per ciascuna.
- **Canali**: vengono usati i canali collegati che permettono l’invio. Il ricontatto parte dallo stesso canale dell’ultimo messaggio. **Cambia canale se non c’è risposta** prova il successivo canale consentito.
- **Sposta in Fermi o rifiutati dopo l’ultimo**: è attivo se la bacheca include quella riga.

## Chiedere conferma o inviare in automatico

**Chiedimi prima di inviare** è l’impostazione predefinita: le bozze aspettano tra le tue attività. **Invia senza chiedere** dà il consenso permanente per quella bacheca o quel progetto, per le email alle persone già presenti nella conversazione. Qualsiasi caso insolito o non riuscito, o un messaggio indirizzato a una nuova persona, aspetta comunque il tuo intervento. Il livello Prudente chiede sempre conferma. Un ricontatto non viene mai inviato due volte.

I ricontatti non ti avvisano mai, né con una notifica push né via email: le bozze aspettano nel tuo elenco e nel riepilogo del mattino.

Subito prima dell’invio, la conversazione viene controllata di nuovo. Se qualcuno ha scritto dopo la preparazione della bozza, questa non viene inviata: "Non inviata: c’è un nuovo messaggio nella conversazione". L’attività mostra il messaggio, chi l’ha scritto e quando, con **Leggila** e **Rifai per questo messaggio**. Quest’ultima opzione chiede di preparare una nuova bozza che tenga conto del messaggio.

## Esaminare i ricontatti

I ricontatti di una bacheca arrivano in un’unica attività, non una per email. Mentre vengono preparati, l’attività dice "Scrittura di 3 ricontatti…", poi "8 ricontatti pronti per Alpha testers".

**Rivedi** mostra i ricontatti uno sotto l’altro, ciascuno per intero, così puoi leggerli tutti scorrendo. Per quello selezionato trovi **Invia**, **Modifica** e **Salta**. Con la tastiera, j e k (o le frecce) spostano la selezione, Invio invia, e modifica, s salta (di nuovo per annullare), x seleziona o deseleziona e c permette di chiedere modifiche. **Invia tutti quelli selezionati** invia i ricontatti ancora selezionati.

Ogni ricontatto include la sua bozza. Se non è possibile scriverla, viene indicato cosa serve prima ("Nessuna bozza. Serve prima sapere a chi inviarla.") e la bozza non è selezionata. **Scrivi** chiede comunque di prepararla. Se una bozza ha più destinatari possibili, compare "Destinatario: scegli al momento dell’invio" e **Invia** ti chiede di scegliere.

**Salta** deseleziona una bozza e la sposta in fondo, contrassegnandola come saltata con l’opzione **Annulla**. La bozza viene saltata definitivamente quando chiudi la revisione. Puoi recuperarla con **Ripristina** nei ricontatti del progetto o nella relativa attività in Fatto, purché nel frattempo non sia arrivato un ricontatto più recente. Il ricontatto di un singolo progetto è una normale attività.

**Chiedi modifiche…** riscrive tutte le bozze selezionate o solo quella corrente, seguendo le tue indicazioni. Non viene inviato niente e **Annulla modifica** ripristina il testo precedente. Finché la casella è aperta o la riscrittura è in corso, non è possibile inviare nulla. Una bozza modificata viene mostrata di nuovo prima dell’invio.

Quando vengono inviati più ricontatti di seguito, anche con Invia senza chiedere, ogni casella di posta ne invia uno ogni 30-45 secondi. L’attività mostra a che punto è l’invio: "Invio di 3 su 8…". **Interrompi l’invio** ferma quelli rimanenti: quello già in invio viene comunque spedito, mentre gli altri tornano nella revisione come bozze da inviare più tardi ("Invio interrotto. 1 inviato, 11 salvati come bozze.").

## Email inviate prima che la tua Machine leggesse la casella

Vengono conteggiate anche le email che hai inviato da un’altra app prima che la tua Machine leggesse quella casella di posta. La Machine legge la conversazione stessa oppure, se non può, le email precedenti citate nel tuo ultimo messaggio. Quindi tre email senza risposta vengono conteggiate come tre e il periodo "Senza risposta da" parte dalla prima. Se hai già raggiunto il numero massimo, non prepara un altro ricontatto.

## Quando si interrompono

I ricontatti si interrompono quando la persona risponde, quando il progetto viene vinto, perso, archiviato o spostato in una fase chiusa, e quando posticipi o salti un ricontatto. Prima di preparare una bozza, la tua Machine controlla la conversazione per verificare che non ci siano messaggi più recenti. Così non sollecita qualcuno che ha già risposto altrove.

Un ricontatto si chiude anche quando qualcuno ha già scritto di nuovo nella stessa conversazione. Un ricontatto di un altro progetto non viene mai conteggiato. Se la tua Machine pensa che un ricontatto non serva per un altro motivo, l’attività resta aperta e ne spiega il motivo: decidi tu.

**Metti in pausa** in **Ricontatti…** sospende i ricontatti di una bacheca o di un progetto senza disattivarli: non vengono preparate né inviate bozze, nessun ciclo si conclude e le attività di ricontatto aperte restano aperte. Scegli un giorno per riprendere o tocca **Riprendi** quando vuoi. Il tempo di attesa riparte da dove era arrivato e gli invii in scadenza vengono gestiti uno alla volta. Nel frattempo compare **In pausa**.

Dopo l’ultimo ricontatto senza risposta, il progetto mostra "Nessuna risposta dopo 3 ricontatti" e passa a Fermi o rifiutati, se l’opzione è attiva. Se i ricontatti si interrompono prima di inviarne uno, compare "Ricontatti interrotti" e il progetto resta nella sua fase.

Se l’email della persona non viene recapitata e hai un altro indirizzo, il ricontatto viene inviato lì ("Email non recapitata, ora a <address>"). Se l’indirizzo di una bozza non è raggiungibile prima dell’invio, la bozza resta in sospeso: "Non inviata: <address> non raggiungibile". Viene spostata all’altro indirizzo e aspetta che tu la invii.

Se non c’è un altro indirizzo, i ricontatti passano a LinkedIn o WhatsApp, se consentito e se la conversazione è attiva lì. Altrimenti si interrompono con il messaggio "Email non recapitata". Se il progetto è importante, ricevi un’attività per trovare un nuovo indirizzo.

## Dove li trovi

Nell’intestazione della bacheca compare "Ricontatti attivi, prossimo: gio". Un progetto nella bacheca mostra il prossimo ricontatto o indica che è pronto. Nella pagina del progetto trovi l’elenco dei ricontatti inviati, compresi quelli inviati in automatico.

I ricontatti aspettano se la tua Machine è occupata o vicina al limite di utilizzo e vengono recuperati in seguito. In una bacheca condivisa, solo la Machine di chi possiede il progetto invia i ricontatti.
