---
title: Ricontatti
area: graph
summary: Ricontatta in automatico chi non risponde, per un’intera bacheca o un singolo progetto. Prima ti chiede conferma, a meno che tu non dica diversamente.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 588cb29f51047e73
---
Quando qualcuno in una bacheca smette di rispondere, la tua Machine prepara una bozza di ricontatto per te, con il tuo tono e nella stessa conversazione. La funzione è disattivata finché non la attivi. Se una delle tue skill è adatta alla bacheca, le bozze la seguono, compreso l’ordine dei contenuti nell’email.

## Attivarla

Apri **⋯** su una bacheca, poi **Ricontatti…** e seleziona **Ricontatta se non c’è risposta**. L’impostazione vale per tutti i progetti della bacheca. In alternativa, tocca **Ricontatti disattivati** sotto il nome della bacheca, oppure **Ricontattali** in una fase con progetti senza risposta da almeno 10 giorni.

Per un singolo progetto, apri **Ricontatti…** dal menu **⋯** del progetto sulla bacheca o dalla pagina del progetto. **Per questo progetto** ti permette di scegliere **Attivo**, **Disattivata** o l’impostazione della bacheca. L’impostazione del progetto ha la precedenza su quella della bacheca.

## Impostazioni

- Attendi da 3 a 7 giorni senza risposta, per impostazione predefinita. La bozza di ricontatto viene preparata dopo l’attesa più breve e inviata entro quella più lunga, anche quando hai quasi esaurito l’utilizzo.
- **Solo nei giorni lavorativi**: nei giorni in cui non lavori non vengono preparate né inviate bozze (in **Impostazioni** > **Notifiche** > **Orario di lavoro**). Ciò che è in scadenza attende la mattina del tuo prossimo giorno lavorativo. Attivo per Lavoro, disattivato per Personale.
- Per impostazione predefinita, ricontatta da 1 a 3 volte. Invia sempre il numero minimo di ricontatti e prepara una bozza per i restanti. Quando pensa che sia meglio fermarsi, la bozza spiega il motivo ("La Machine si fermerebbe qui: 9 email senza risposta da agosto") e non è selezionata. Puoi inviarla, saltarla o scegliere **Ferma i ricontatti qui**. Non supererà mai il numero massimo.
- **Fasi**: **Tutte le fasi aperte**, quindi non l’ultima fase della bacheca né Fermi o rifiutati. Con **Personalizza** puoi attivare o disattivare le fasi e impostare un’attesa specifica per ciascuna.
- **Canali**: quelli collegati da cui è possibile inviare. Il ricontatto parte dallo stesso canale dell’ultimo messaggio. **Cambia canale se non c’è risposta** prova il successivo tra quelli consentiti.
- **Sposta in Fermi o rifiutati dopo l’ultimo**: attiva quando la bacheca include quella riga.

## Chiedere conferma o inviare in automatico

**Chiedimi prima di inviare** è l’impostazione predefinita: le bozze restano tra le tue attività. **Invia senza chiedere** dà un’autorizzazione permanente per quella bacheca o quel progetto, per le email alle persone già presenti nella conversazione. Qualsiasi situazione insolita o non riuscita, oppure un messaggio rivolto a una persona nuova, resta in attesa della tua conferma. Il livello Prudente chiede sempre conferma. Un ricontatto non viene mai inviato due volte.

I ricontatti non ti inviano mai notifiche push o email: le bozze restano nel tuo elenco e nel riepilogo del mattino.

Subito prima dell’invio, la conversazione viene controllata di nuovo. Se qualcuno ha scritto dopo la preparazione della bozza, il messaggio non viene inviato: "Non inviato: nuovo messaggio nella conversazione". L’attività mostra il messaggio, chi l’ha scritto e quando, con **Leggila** e **Rifai per questo messaggio**, che chiede una nuova bozza che tenga conto del messaggio.

## Rivederli

I ricontatti di una bacheca vengono raccolti in un’unica attività, mai in una per email. Mentre le bozze vengono preparate, l’attività mostra "Scrittura di 3 ricontatti…", poi "8 ricontatti pronti per Alpha testers".

**Rivedi** li mostra uno sotto l’altro, per intero, così puoi leggerli tutti scorrendo. **Invia**, **Modifica** e **Salta** sono disponibili su quello selezionato. Con la tastiera, j e k (o le frecce) spostano la selezione, Invio invia, e modifica, s salta (premilo di nuovo per annullare), x seleziona o deseleziona e c permette di modificare. **Invia tutti quelli selezionati** invia quelli ancora selezionati.

Ogni ricontatto include la sua bozza. Quando non è possibile scriverla, viene indicato cosa serve prima ("Nessuna bozza. Prima serve: il destinatario.") e non è selezionata; **Scrivi** chiede comunque di preparare la bozza. Se una bozza ha più destinatari possibili, viene indicato: "Destinatario: scegli al momento dell’invio". **Invia** ti chiede di scegliere.

**Salta** deseleziona una bozza e la sposta in fondo, contrassegnata come Saltata con **Annulla**. Viene saltata definitivamente quando chiudi la revisione. Puoi ripristinare una bozza saltata con **Ripristina** nei ricontatti del progetto o nella sua attività in **Fatto**, se nel frattempo non è arrivato un ricontatto più recente. Il ricontatto di un singolo progetto è una normale attività.

**Chiedi modifiche…** riscrive tutte le bozze selezionate, oppure solo quella corrente, seguendo le tue indicazioni. Non viene inviato nulla e **Annulla modifica** ripristina il testo precedente. Mentre il riquadro è aperto o la riscrittura è in corso, non è possibile inviare nulla. Una bozza modificata viene mostrata di nuovo prima di poterla inviare.

Quando vengono inviati più ricontatti di seguito, anche con Invia senza chiedere, ogni casella di posta ne invia uno ogni 30-45 secondi e l’attività mostra a che punto è l’invio: "Invio di 3 su 8…". **Interrompi l’invio** blocca i restanti: quello già in fase di invio viene comunque inviato, mentre gli altri tornano alla revisione come bozze da inviare più tardi ("Invio interrotto. 1 inviato, 11 salvati come bozze.").

## Email inviate prima che la tua Machine le leggesse

Contano anche le email che hai inviato da un’altra app prima che la tua Machine leggesse quella casella di posta. La Machine legge la conversazione (oppure, se non può, le email precedenti citate nell’ultimo messaggio), quindi tre email senza risposta contano come tre e il periodo indicato da "Nessuna risposta da" parte dalla prima. Se hai già raggiunto il numero massimo, non prepara un altro ricontatto.

## Quando si interrompono

I ricontatti si interrompono quando arriva una risposta, quando il progetto è vinto, perso, archiviato o spostato in una fase chiusa, e quando posticipi o salti un ricontatto. Prima di preparare una bozza, la tua Machine controlla la conversazione per vedere se ci sono messaggi più recenti, così non assilla chi ha già risposto altrove.

Un ricontatto si chiude anche quando qualcuno ha già scritto di nuovo nella stessa conversazione. I ricontatti di un altro progetto non contano. Se la tua Machine pensa che un ricontatto non serva per un altro motivo, l’attività resta aperta e ne spiega il motivo: decidi tu.

**Metti in pausa** in **Ricontatti…** sospende una bacheca o un progetto senza disattivare i ricontatti: non vengono preparate né inviate bozze, nessun ciclo termina e le attività di ricontatto aperte restano aperte. Scegli il giorno in cui riprendere oppure tocca **Riprendi** quando vuoi. L’attesa riparte da dove si era fermata e gli invii in scadenza vengono effettuati uno alla volta. Nel frattempo, lo stato è **In pausa**.

Dopo l’ultimo ricontatto senza risposta, il progetto mostra "Nessuna risposta dopo 3 ricontatti" e passa a Fermi o rifiutati, se l’opzione è attiva. Se i ricontatti si interrompono prima di inviarne uno, il progetto mostra "Ricontatti interrotti" e resta nella sua fase.

Se l’email del destinatario non viene recapitata e c’è un altro indirizzo, il ricontatto viene inviato lì ("Indirizzo non valido, ora a <address>"). Se l’indirizzo di una bozza non funziona prima dell’invio, il messaggio resta in attesa: "Non inviato: <address> non è valido". Viene quindi spostato all’altro indirizzo e attende che tu lo invii.

Se non c’è un altro indirizzo, i ricontatti passano a LinkedIn o WhatsApp, se consentito e se conversi lì. Altrimenti si interrompono con il messaggio "Email non recapitata". Se il progetto è importante, ricevi un’attività per trovare un nuovo indirizzo.

## Dove li trovi

L’intestazione della bacheca mostra "Ricontatti attivi, prossimo gio". Un progetto sulla bacheca mostra il prossimo ricontatto o che è pronto. La pagina del progetto elenca i ricontatti inviati, compresi quelli inviati in automatico.

I ricontatti restano in attesa quando la tua Machine è occupata o vicina al limite di utilizzo, poi recuperano il tempo perso. Con IA inclusa, condividono lo spazio mensile per le bozze con le attività preparate in anticipo, così non lo esauriscono mai. In una bacheca condivisa, solo la Machine di chi possiede il progetto effettua i ricontatti.
