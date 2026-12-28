---
title: Ricontatti
area: graph
summary: Ricontatta in automatico chi non risponde, per tutta una bacheca o per un singolo progetto. Ti chiede conferma prima di inviare, a meno che tu non scelga diversamente.
covers: follow-ups
code: machine/people/follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 2f0fc5eea5c48263
---
Quando una persona in una bacheca smette di rispondere, la tua Machine prepara una bozza di ricontatto con il tuo tono, nella stessa conversazione. La funzione è disattivata finché non la attivi. Se una delle tue skill è adatta alla bacheca, le bozze la seguono, compreso l’ordine dei contenuti nell’email.

## Attivali

Apri **⋯** in una bacheca, poi **Ricontatti…** e seleziona **Ricontatta se non c’è risposta**. L’impostazione vale per tutti i progetti della bacheca. In alternativa, tocca **Ricontatti disattivati** sotto il nome della bacheca oppure **Ricontattali** in una fase con progetti senza risposta da almeno 10 giorni.

Per un singolo progetto, apri **Ricontatti…** dal menu **⋯** del progetto nella bacheca o dalla sua pagina. **Per questo progetto** ti permette di scegliere **Attivo**, **Disattivata** o l’impostazione della bacheca. L’impostazione del progetto prevale su quella della bacheca.

## Impostazioni

- Per impostazione predefinita, aspetta da 3 a 7 giorni senza risposta. La bozza viene preparata dopo l’attesa più breve e inviata al termine di quella più lunga, anche quando il tuo utilizzo è quasi al limite.
- **Solo nei giorni lavorativi**: nei giorni di riposo non vengono preparate né inviate bozze (in **Impostazioni** > **Notifiche** > **Orario di lavoro**), il 1° gennaio o nei giorni festivi indicati in un calendario delle festività che segui in Google Calendar. Le attività previste per quei giorni restano in attesa fino al mattino del prossimo giorno lavorativo. Attivo per **Lavoro**, disattivato per **Personale**.
- Per impostazione predefinita, ricontatta da 1 a 3 volte. Invia sempre il numero minimo di ricontatti e prepara le bozze per gli altri. Se pensa che sia meglio fermarsi, la bozza spiega perché («The Machine si fermerebbe qui: 9 email senza risposta da agosto») e non è selezionata. Puoi inviarla, saltarla o scegliere **Ferma i ricontatti qui**. Non supera mai il numero massimo.
- **Fasi**: per impostazione predefinita, **Tutte le fasi aperte**, esclusi quindi l’ultima fase della bacheca e Fermi o rifiutati. Con **Personalizza** puoi attivare o disattivare le fasi e impostare un tempo di attesa diverso per ciascuna.
- **Canali**: quelli collegati da cui è possibile inviare. Il ricontatto viene inviato sullo stesso canale dell’ultimo messaggio. **Cambia canale se non c’è risposta** prova il canale consentito successivo.
- **Sposta in Fermi o rifiutati dopo l’ultimo**: attivo se la bacheca include quella fase.

## Chiedere conferma o inviare in automatico

**Chiedimi prima di inviare** è l’impostazione predefinita: le bozze restano tra le attività. **Invia senza chiedere** autorizza sempre l’invio per quella bacheca o quel progetto, nelle email alle persone già presenti nella conversazione. Qualsiasi caso insolito o non riuscito, o un messaggio indirizzato a una persona nuova, resta comunque in attesa della tua conferma. Con il livello Prudente viene sempre chiesta conferma. Un ricontatto non viene mai inviato due volte.

I ricontatti non inviano mai notifiche push o email: le bozze restano nell’elenco e nel riepilogo del mattino.

Se tra le attività c’è già un’attività in attesa di una risposta in quella conversazione, sotto **In attesa di altri**, il ricontatto viene aggiunto a quell’attività. Ricompare come previsto al momento del ricontatto, con **Scrivi un breve sollecito**, invece di creare una seconda attività.

Subito prima dell’invio, la conversazione viene controllata di nuovo. Se qualcuno ha scritto dopo la preparazione della bozza, il messaggio non viene inviato: «Non inviato: c’è un nuovo messaggio nella conversazione». L’attività mostra il messaggio, chi l’ha scritto e quando, con **Leggila** e **Rifai per questo messaggio**. Quest’ultima opzione chiede una nuova bozza che tenga conto del messaggio.

## Controllare i ricontatti

I ricontatti di una bacheca vengono raccolti in un’unica attività, mai una per email. Mentre le bozze vengono preparate, compare «Sto scrivendo 3 ricontatti…», poi «8 ricontatti pronti per Alpha testers».

Con **Rivedi** puoi leggere tutte le bozze, una sotto l’altra e per intero, scorrendole. Sulla bozza selezionata compaiono **Invia**, **Modifica** e **Salta**. Da tastiera, j e k (o le frecce) spostano la selezione, Invio invia, e modifica, s salta (di nuovo per annullare), x seleziona o deseleziona e c chiede modifiche. **Invia tutti i selezionati** invia le bozze ancora selezionate.

Durante l’invio, il pulsante mostra «Invio in corso…». Chiudere la schermata di revisione non interrompe l’invio: vedrai comunque «1 ricontatto in invio» oppure il motivo per cui non è stato inviato.

Ogni ricontatto include la relativa bozza. Se non è possibile scriverla, viene indicato cosa serve prima («Nessuna bozza. Prima serve sapere a chi inviarla.») e la bozza non è selezionata. **Scrivi** chiede comunque di preparare la bozza. Se ci sono più destinatari possibili, compare «A chi va: scegli al momento dell’invio» e **Invia** ti chiede di scegliere.

**Salta** deseleziona una bozza e la sposta in fondo, contrassegnandola come Saltata con l’opzione **Annulla**. Viene saltata definitivamente quando chiudi la schermata di revisione. Puoi recuperare una bozza saltata con **Ripristina** tra i ricontatti del progetto o nella relativa attività in Fatto, se non è arrivato un ricontatto più recente. Il ricontatto di un singolo progetto è una normale attività.

**Chiedi modifiche…** riscrive tutte le bozze selezionate, o solo quella attuale, in base alle tue indicazioni. Non viene inviato nulla e **Annulla modifica** ripristina il testo precedente. Finché la casella di testo è aperta o la riscrittura è in corso, non è possibile inviare nulla. Le bozze modificate vengono mostrate di nuovo prima dell’invio.

Quando vengono inviati più ricontatti di seguito, anche con Invia senza chiedere, ogni casella di posta ne invia uno ogni 30-45 secondi. L’attività mostra l’avanzamento: «Invio 3 di 8…». **Interrompi l’invio** blocca i ricontatti rimanenti: quello già in invio viene completato, mentre gli altri tornano alla schermata di revisione come bozze, da inviare più tardi («Invio interrotto. 1 inviato, 11 salvati come bozze.»).

## Email inviate prima che la tua Machine le legga

Vengono conteggiate anche le email inviate da un’altra app prima che la tua Machine leggesse quella casella di posta. La Machine legge la conversazione (oppure, se non può farlo, le email precedenti citate nell’ultimo messaggio), quindi tre email senza risposta vengono conteggiate come tre e il conteggio di «Nessuna risposta da» parte dalla prima. Se hai già raggiunto il numero massimo, non prepara un altro ricontatto.

## Quando si interrompono

I ricontatti si interrompono quando la persona risponde, quando il progetto viene vinto, perso, archiviato o spostato in una fase chiusa, e quando posticipi o salti un ricontatto. Prima di preparare una bozza, la tua Machine controlla la conversazione per cercare eventuali messaggi più recenti, così non continua a sollecitare chi ha già risposto altrove.

Un ricontatto viene chiuso anche quando qualcuno ha già scritto di nuovo nella stessa conversazione. I ricontatti di un altro progetto non vengono conteggiati. Se la tua Machine pensa che non serva un ricontatto per un altro motivo, l’attività resta aperta e ne spiega il motivo: decidi tu.

**Metti in pausa** in **Ricontatti…** sospende i ricontatti di una bacheca o di un progetto senza disattivarli: non vengono preparate né inviate bozze, il ciclo non termina e le attività di ricontatto aperte restano aperte. Scegli il giorno in cui riprenderli oppure tocca **Riprendi** quando vuoi. L’attesa riparte da dove si era fermata e i ricontatti in scadenza vengono riproposti uno alla volta. Nel frattempo, viene mostrato **In pausa**. Gli altri messaggi continuano a essere inviati.

Dopo l’ultimo ricontatto senza risposta, nel progetto compare «Nessuna risposta dopo 3 ricontatti» e il progetto passa a Fermi o rifiutati, se questa opzione è attiva. Se i ricontatti vengono interrotti prima di inviarne uno, compare «Ricontatti interrotti» e il progetto resta nella stessa fase.

Se l’email del destinatario non viene recapitata e c’è un altro indirizzo, il ricontatto viene inviato a quello («Indirizzo non valido, nuovo destinatario: <address>»). Se un indirizzo non è valido e la bozza non è ancora stata inviata, l’invio viene sospeso: «Non inviato: <address> non è valido». La bozza viene spostata sull’altro indirizzo e resta in attesa del tuo invio.

Un nuovo invio può indicare anche quale indirizzo usare. Se dalla stessa casella di posta, negli ultimi sette giorni, hai inviato lo stesso oggetto e testo a un solo altro indirizzo e entrambe le email fanno parte del ricontatto, viene usata la conversazione del nuovo invio. Se un ricontatto era in attesa che scegliessi un indirizzo, la bozza viene preparata di nuovo una volta chiarito quale usare.

Se non c’è un altro indirizzo, i ricontatti passano a LinkedIn o WhatsApp, se consentito e se vi parlate già lì. Altrimenti si interrompono con «Email non recapitata». Se il progetto è importante, ricevi un’attività per trovare un nuovo indirizzo.

## Dove vederli

Nell’intestazione della bacheca compare «Ricontatti attivi, prossimo: gio». Un progetto nella bacheca mostra il prossimo ricontatto o indica che è pronto. Nella pagina del progetto trovi l’elenco dei ricontatti inviati, compresi quelli inviati in automatico.

I ricontatti aspettano se la tua Machine è occupata o vicina al limite di utilizzo e riprendono appena possibile. Con l’IA inclusa, condividono il limite mensile per le bozze con le attività preparate in anticipo, quindi non lo esauriscono mai. In una bacheca condivisa, solo la Machine della persona proprietaria del progetto invia i ricontatti.
