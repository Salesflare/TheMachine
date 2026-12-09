---
title: Ricontatti
area: graph
summary: Ricontatta automaticamente chi non risponde, per un’intera bacheca o per un singolo progetto. Chiede prima di inviare, a meno che tu non scelga diversamente.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 54474860b53a97dc
---
Quando una persona smette di rispondere in una bacheca, la tua Machine prepara una bozza di ricontatto con il tuo tono e nella stessa conversazione. La funzione è disattivata finché non la attivi. Se una delle tue skill è adatta alla bacheca, le bozze la seguono, anche per decidere cosa mettere all’inizio dell’email.

## Attivarla

**⋯** su una bacheca, poi **Ricontatti…** e seleziona **Ricontatta se non c’è risposta**. La funzione si applica a tutti i progetti della bacheca. Oppure tocca **Ricontatti disattivati** sotto il nome della bacheca, o **Ricontattali** in una fase con progetti senza risposta da almeno 10 giorni.

Per un singolo progetto, tocca **Ricontatti…** nel menu **⋯** sulla bacheca o nella pagina del progetto. **Per questo progetto** ti permette di scegliere **Attivo**, **Disattivata** o l’impostazione della bacheca. L’impostazione del progetto prevale su quella della bacheca.

## Impostazioni

- Per impostazione predefinita, aspetta da 3 a 7 giorni senza risposta. La bozza viene preparata dopo l’attesa più breve e inviata entro quella più lunga, anche quando hai poco utilizzo disponibile.
- **Solo nei giorni lavorativi**: nei giorni liberi non viene preparata né inviata nulla (in **Impostazioni** > **Notifiche** > **Orario di lavoro**). Le attività in scadenza in quei giorni aspettano la mattina del tuo prossimo giorno lavorativo. È attivo per Lavoro e disattivato per Personale.
- Per impostazione predefinita, ricontatta da 1 a 3 volte. Invia sempre il numero minimo e prepara una bozza per i ricontatti rimanenti. Se pensa che sia meglio fermarsi, la bozza spiega il motivo ("La Machine si fermerebbe qui: 9 email senza risposta da agosto") e non è selezionata: puoi inviarla, saltarla o scegliere **Ferma i ricontatti qui**. Non supera mai il numero massimo.
- **Fasi**: **Tutte le fasi aperte**, quindi non l’ultima fase della bacheca né Fermi o rifiutati. **Personalizza** ti permette di attivare o disattivare le fasi e impostare un’attesa specifica per ciascuna.
- **Canali**: quelli collegati da cui è possibile inviare. Il ricontatto parte dallo stesso canale dell’ultimo messaggio. **Cambia canale se non c’è risposta** prova quello successivo tra i canali consentiti.
- **Sposta in Fermi o rifiutati dopo l’ultimo**: è attivo se nella bacheca è presente quella fase.

## Chiedere prima o inviare automaticamente

**Chiedimi prima di inviare** è l’impostazione predefinita: le bozze aspettano tra le tue attività. **Invia senza chiedere** è un’autorizzazione permanente per quella bacheca o quel progetto, per le email inviate alle persone già presenti nella conversazione. Le situazioni insolite o gli invii non riusciti, così come i messaggi indirizzati a una persona nuova, aspettano comunque il tuo intervento. Il livello Prudente chiede sempre prima. Un ricontatto non viene mai inviato due volte.

I ricontatti non ti inviano mai notifiche push o email: le bozze aspettano nell’elenco e nel riepilogo del mattino.

Se in quella conversazione c’è già un’attività in attesa di risposta, nella sezione **In attesa di altri**, il ricontatto viene aggiunto a quell’attività. Ricompare quando è il momento di sollecitare, con **Scrivi un breve sollecito**, invece di creare una seconda attività.

Subito prima di inviare, la conversazione viene controllata di nuovo. Se qualcuno ha scritto dopo la preparazione della bozza, il messaggio non viene inviato: "Non inviato: nuovo messaggio nella conversazione". L’attività mostra il messaggio, chi l’ha scritto e quando, con **Leggila** e **Rifai per questo messaggio**. Quest’ultima opzione chiede una nuova bozza che tenga conto del messaggio.

## Esaminare i ricontatti

I ricontatti di una bacheca arrivano in un’unica attività, mai una per email. Mentre vengono preparate le bozze, compare "Scrittura di 3 ricontatti…", poi "8 ricontatti pronti per Alpha testers".

**Rivedi** li mostra uno sotto l’altro, ciascuno per intero, così puoi leggerli tutti scorrendo. Le opzioni **Invia**, **Modifica** e **Salta** compaiono sul ricontatto selezionato. Con la tastiera, j e k (o le frecce) spostano la selezione, Invio invia, e modifica, s salta (e annulla il salto), x seleziona o deseleziona e c chiede modifiche. **Invia tutti quelli selezionati** invia quelli ancora selezionati.

Ogni ricontatto include la sua bozza. Se non è possibile scriverla, viene spiegato cosa serve prima ("Nessuna bozza. Prima serve: il destinatario.") e non è selezionata; **Scrivi** chiede comunque di preparare la bozza. Se una bozza ha più destinatari possibili, compare "Destinatario: scegli al momento dell’invio" e **Invia** ti chiede di scegliere.

**Salta** deseleziona una bozza e la sposta in fondo, contrassegnata come saltata con l’opzione **Annulla**. Il salto diventa definitivo quando chiudi la schermata di revisione. Puoi recuperare una bozza saltata con **Ripristina** nei ricontatti del progetto o nell’attività del progetto in Fatto, se nel frattempo non è arrivato un ricontatto più recente. Il ricontatto di un singolo progetto è una normale attività.

**Chiedi modifiche…** riscrive tutte le bozze selezionate o solo quella corrente, seguendo le tue indicazioni. Non viene inviato nulla e **Annulla modifica** ripristina il testo precedente. Finché la casella è aperta o la riscrittura è in corso, non è possibile inviare nulla. Una bozza modificata viene mostrata di nuovo prima dell’invio.

Quando vengono inviati più ricontatti di seguito, anche con Invia senza chiedere, ogni casella email ne invia uno ogni 30-45 secondi. L’attività mostra a che punto è l’invio: "Invio di 3 su 8…". **Interrompi l’invio** ferma gli invii rimanenti: quello già in corso viene completato, mentre gli altri tornano nella schermata di revisione come bozze, da inviare più tardi ("Invio interrotto. 1 inviato, 11 mantenuti come bozze.").

## Email inviate prima che la tua Machine le leggesse

Contano anche le email che hai inviato da un’altra app prima che la tua Machine leggesse quella casella di posta. La Machine legge la conversazione stessa (o, se non può, le email precedenti citate nell’ultimo messaggio), quindi tre email senza risposta contano come tre e il conteggio di "Senza risposta da" parte dalla prima. Se hai già raggiunto il numero massimo, non prepara altre bozze.

## Quando si interrompono

I ricontatti si interrompono quando arriva una risposta, quando il progetto viene vinto, perso, archiviato o spostato in una fase chiusa, e quando posticipi o salti un ricontatto. Prima di preparare una bozza, la tua Machine controlla la conversazione per verificare che non ci siano messaggi più recenti, così non sollecita qualcuno che ha già risposto altrove.

Un ricontatto si chiude anche quando qualcuno ha già scritto di nuovo nella stessa conversazione. Il ricontatto di un altro progetto non conta. Se la tua Machine pensa che un ricontatto non serva per un altro motivo, l’attività resta aperta e spiega perché: decidi tu.

**Metti in pausa** in **Ricontatti…** sospende una bacheca o un progetto senza disattivare i ricontatti: non vengono preparate né inviate bozze, nessun ciclo termina e le attività di ricontatto aperte restano aperte. Scegli un giorno in cui riprendere o tocca **Riprendi** quando vuoi. L’attesa riparte da dove si era fermata e le attività in scadenza arrivano una alla volta. Nel frattempo, compare **In pausa**.

Dopo l’ultimo ricontatto senza risposta, il progetto mostra "Nessuna risposta dopo 3 ricontatti" e passa a Fermi o rifiutati, se l’opzione è attiva. Se i ricontatti si interrompono prima di inviarne uno, compare "Ricontatti interrotti" e il progetto resta nella sua fase.

Se l’email del destinatario è stata respinta e c’è un altro indirizzo, il ricontatto viene inviato a quello ("Indirizzo respinto, ora a <address>"). Se l’indirizzo di una bozza viene respinto prima dell’invio, la bozza viene sospesa: "Non inviato: <address> respinto". Il ricontatto viene spostato sull’altro indirizzo e aspetta che tocchi Invia.

Se non c’è un altro indirizzo, i ricontatti passano a LinkedIn o WhatsApp quando è consentito e parli con quella persona su quel canale. Altrimenti si interrompono con "Email respinta". Se il progetto è importante, ricevi un’attività per trovare un nuovo indirizzo.

## Dove li trovi

L’intestazione della bacheca indica "Ricontatti attivi, prossimo gio". Un progetto nella bacheca mostra il prossimo ricontatto o indica che è pronto. Nella pagina del progetto trovi l’elenco dei ricontatti inviati, compresi quelli inviati automaticamente.

I ricontatti aspettano se la tua Machine è occupata o vicina al limite di utilizzo, poi recuperano il ritardo. Con Included AI condividono lo spazio mensile per le bozze con le attività preparate in anticipo, così non lo esauriscono mai. In una bacheca condivisa, solo la Machine di chi possiede il progetto effettua i ricontatti.
