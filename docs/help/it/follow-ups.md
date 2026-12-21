---
title: Ricontatti
area: graph
summary: Ricontatta in automatico chi non risponde, per un’intera bacheca o un singolo progetto. Ti chiede prima di inviare, a meno che tu non scelga diversamente.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: ee1c80915ae371ac
---
Quando qualcuno smette di rispondere in una bacheca, la tua Machine prepara una bozza di ricontatto con il tuo tono e nella stessa conversazione. La funzione è disattivata finché non la attivi. Se una delle tue skill è adatta alla bacheca, le bozze la seguono, anche per l’ordine dei contenuti nell’email.

## Attivala

Tocca **⋯** su una bacheca, poi **Ricontatti…** e seleziona **Ricontatta se non c’è risposta**. La funzione si applica a tutti i progetti della bacheca. In alternativa, tocca **Ricontatti disattivati** sotto il nome della bacheca, oppure **Ricontattali** in una fase con progetti senza risposta da almeno 10 giorni.

Per un singolo progetto, tocca **Ricontatti…** nel menu **⋯** della bacheca o nella pagina del progetto. **Per questo progetto** ti permette di scegliere **Attivo**, **Disattivata** o l’impostazione della bacheca. L’impostazione del progetto prevale su quella della bacheca.

## Impostazioni

- Per impostazione predefinita, attende da 3 a 7 giorni senza risposta. La bozza viene preparata dopo il tempo minimo e inviata entro il tempo massimo, anche quando il tuo utilizzo è limitato.
- **Solo nei giorni lavorativi**: nei giorni di riposo non vengono preparati né inviati ricontatti (in **Impostazioni** > **Notifiche** > **Orario di lavoro**). Quelli in scadenza in quei giorni aspettano la mattina del tuo prossimo giorno lavorativo. È attivo per Lavoro e disattivato per Personale.
- Per impostazione predefinita, invia da 1 a 3 ricontatti. Invia sempre il numero minimo e prepara in bozza gli altri. Se ritiene che sia meglio fermarsi, la bozza spiega il motivo («La Machine si fermerebbe qui: 9 email senza risposta da agosto») e non è selezionata: inviala, saltala o scegli **Ferma i ricontatti qui**. Non supera mai il numero massimo.
- **Fasi**: **Tutte le fasi aperte**, quindi non l’ultima fase della bacheca né Fermi o rifiutati. Con **Personalizza** puoi attivare o disattivare le fasi e impostare un tempo di attesa diverso per ciascuna.
- **Canali**: quelli collegati che permettono di inviare messaggi. Il ricontatto viene inviato sullo stesso canale dell’ultimo messaggio. **Cambia canale se non c’è risposta** prova il successivo canale consentito.
- **Sposta in Fermi o rifiutati dopo l’ultimo**: è attivo se la bacheca include quella fase.

## Chiedere o inviare in automatico

**Chiedimi prima di inviare** è l’impostazione predefinita: le bozze restano tra le tue attività. **Invia senza chiedere** dà il consenso permanente per quella bacheca o quel progetto, per le email alle persone già presenti nella conversazione. Qualsiasi situazione insolita o invio non riuscito, oppure un messaggio indirizzato a una persona nuova, resta in attesa della tua conferma. Il livello Prudente chiede sempre. Un ricontatto non viene mai inviato due volte.

I ricontatti non inviano mai notifiche push o email: le bozze restano nell’elenco e nel riepilogo mattutino.

Se nella conversazione c’è già un’attività in attesa di risposta, nella sezione **In attesa di altri**, il ricontatto viene aggiunto a quell’attività: ricompare all’ora prevista per sollecitare, con **Scrivi un breve sollecito**, invece di creare una seconda attività.

Subito prima dell’invio, la conversazione viene controllata di nuovo. Se qualcuno ha scritto dopo la preparazione della bozza, il messaggio non viene inviato: «Non inviato: nuovo messaggio nella conversazione». L’attività mostra il messaggio, chi l’ha scritto e quando, con le opzioni **Leggila** e **Rifai per questo messaggio**. Quest’ultima prepara una nuova bozza che tiene conto del messaggio.

## Esaminarli

I ricontatti di una bacheca vengono raccolti in un’unica attività, mai in una per ogni email. Mentre le bozze vengono preparate, compare «Preparazione di 3 ricontatti…», poi «8 ricontatti pronti per Alpha testers».

Con **Rivedi** puoi visualizzare i ricontatti uno sotto l’altro, per intero, e leggerli tutti scorrendo la pagina. Le opzioni **Invia**, **Modifica** e **Salta** vengono mostrate per il ricontatto selezionato. Con la tastiera, j e k (o le frecce) spostano la selezione, Invio invia, e modifica, s salta (e annulla l’azione se premuto di nuovo), x seleziona o deseleziona, e c modifica. **Invia tutti quelli selezionati** invia quelli ancora selezionati.

Durante l’invio, il pulsante mostra «Invio…». Chiudere la schermata di revisione non lo interrompe: vedrai comunque «1 ricontatto in invio» oppure il motivo per cui non è stato inviato.

Ogni ricontatto include la sua bozza. Se non è possibile prepararla, viene indicato cosa serve prima («Nessuna bozza. Prima serve sapere a chi inviarla.») e l’attività non è selezionata. **Scrivi** prepara comunque la bozza. Se una bozza ha più destinatari possibili, viene indicato «Destinatario: scegli dopo aver toccato Invia» e **Invia** ti chiede di scegliere.

**Salta** deseleziona una bozza e la sposta in fondo, contrassegnandola come Saltata con l’opzione **Annulla**. Viene saltata definitivamente quando chiudi la schermata di revisione. Puoi ripristinare un ricontatto saltato con **Ripristina** nei ricontatti del progetto o nell’attività del progetto in Fatto, a condizione che non sia arrivato un ricontatto più recente. Il ricontatto di un singolo progetto è una normale attività.

**Chiedi modifiche…** riscrive tutte le bozze selezionate, oppure solo quella attuale, seguendo le tue istruzioni. Non viene inviato nulla e **Annulla modifica** ripristina il testo precedente. Finché la casella è aperta o la riscrittura è in corso, non è possibile inviare nulla. Una bozza modificata viene mostrata di nuovo prima dell’invio.

Quando vengono inviati più ricontatti di fila, anche con Invia senza chiedere, ogni casella di posta ne invia uno ogni 30-45 secondi e l’attività mostra l’avanzamento: «Invio di 3 su 8…». **Interrompi l’invio** ferma i successivi: quello già in invio viene comunque inviato, mentre gli altri tornano nella schermata di revisione come bozze da inviare più tardi («Invio interrotto. 1 inviato, 11 salvati come bozze.»).

## Email inviate prima che la tua Machine fosse collegata

Vengono considerate anche le email inviate da un’altra app prima che la tua Machine leggesse quella casella di posta. La tua Machine legge la conversazione (oppure, se non è possibile, le email precedenti citate nell’ultimo messaggio), quindi tre email senza risposta vengono conteggiate come tre e «Senza risposta da» parte dalla prima. Se hai già raggiunto il numero massimo, non viene preparato un altro ricontatto.

## Quando si interrompono

I ricontatti si interrompono quando la persona risponde, quando il progetto viene vinto, perso, archiviato o spostato in una fase chiusa, e quando posticipi o salti un ricontatto. Prima di preparare una bozza, la tua Machine controlla che non ci siano messaggi più recenti nella conversazione, così non disturba chi ha già risposto altrove.

Un ricontatto si chiude anche quando qualcuno ha già scritto di nuovo nella stessa conversazione. Un ricontatto di un altro progetto non viene conteggiato. Se per un altro motivo la tua Machine ritiene che un ricontatto non serva, l’attività resta aperta e ne spiega il motivo: decidi tu.

**Metti in pausa** in **Ricontatti…** sospende una bacheca o un progetto senza disattivare i ricontatti: non vengono preparate né inviate bozze, nessun ciclo termina e le attività di ricontatto aperte restano aperte. Scegli un giorno in cui riprendere oppure tocca **Riprendi** quando vuoi. L’attesa riparte da dove si era interrotta e i ricontatti in scadenza vengono inviati uno alla volta. Nel frattempo, compare **In pausa**.

Dopo l’ultimo ricontatto senza risposta, il progetto mostra «Nessuna risposta dopo 3 ricontatti» e passa a Fermi o rifiutati, se questa opzione è attiva. Se i ricontatti si interrompono prima che ne venga inviato uno, il progetto mostra «Ricontatti interrotti» e resta nella stessa fase.

Se un’email torna indietro e la persona ha un altro indirizzo, il ricontatto viene inviato a quell’indirizzo («Email respinta, ora a <address>»). Se l’indirizzo di una bozza non è valido prima dell’invio, la bozza resta in sospeso: «Non inviato: <address> non valido» e viene spostata all’altro indirizzo, in attesa che tu la invii.

Un nuovo invio può indicare anche quale indirizzo usare. Se negli ultimi sette giorni hai inviato lo stesso oggetto e testo a un solo altro indirizzo dalla stessa casella di posta e entrambe le email fanno parte del ricontatto, viene usata la conversazione del nuovo invio. Se un ricontatto era in attesa che scegliessi un indirizzo, la bozza viene preparata di nuovo quando l’indirizzo è chiaro.

Se non c’è un altro indirizzo, i ricontatti passano a LinkedIn o WhatsApp, se consentito e se la conversazione è attiva lì. Altrimenti si interrompono con «Email respinta». Se il progetto è importante, ricevi un’attività per trovare un nuovo indirizzo.

## Dove li trovi

L’intestazione della bacheca mostra «Ricontatti attivi, prossimo gio». Un progetto nella bacheca mostra il prossimo ricontatto o indica che è pronto. Nella pagina del progetto trovi l’elenco dei ricontatti inviati, compresi quelli inviati in automatico.

I ricontatti restano in attesa quando la tua Machine è occupata o vicina al limite di utilizzo, poi recuperano in seguito. Con IA inclusa, condividono lo spazio mensile per le bozze con le attività preparate in anticipo, quindi non lo esauriscono mai. In una bacheca condivisa, solo la Machine di chi possiede il progetto invia ricontatti.
