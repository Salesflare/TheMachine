---
title: Ricontatti
area: graph
summary: Ricontatta automaticamente chi non risponde, per un’intera bacheca o per un singolo progetto. Chiede conferma prima, a meno che tu non scelga diversamente.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: e4be28a7bb2239eb
---
Quando una persona su una bacheca smette di rispondere, la tua Machine prepara una bozza di ricontatto per te, con il tuo tono e nella stessa conversazione. La funzione è disattivata finché non la attivi. Se una delle tue skill è adatta alla bacheca, le bozze la seguono, anche per l’ordine dei contenuti nell’email.

## Attivarla

Tocca **⋯** su una bacheca, poi **Ricontatti…** e seleziona **Ricontatta se non c’è risposta**. La funzione vale per tutti i progetti della bacheca. In alternativa, tocca **Ricontatti disattivati** sotto il nome della bacheca oppure **Ricontattali** in una fase con progetti senza risposta da almeno 10 giorni.

Per un singolo progetto, tocca **Ricontatti…** nel menu **⋯** sulla bacheca o nella pagina del progetto. **Per questo progetto** ti permette di scegliere **Attivo**, **Disattivata** o l’impostazione della bacheca. L’impostazione del progetto prevale su quella della bacheca.

## Impostazioni

- Per impostazione predefinita, aspetta da 3 a 7 giorni senza risposta. La bozza viene preparata dopo l’attesa più breve e inviata entro quella più lunga, anche quando il tuo utilizzo è limitato.
- **Solo nei giorni lavorativi**: nei giorni di riposo non vengono preparate né inviate bozze (in **Impostazioni** > **Notifiche** > **Orario di lavoro**). Ciò che scade in quei giorni aspetta la mattina del tuo prossimo giorno lavorativo. È attivo per Lavoro e disattivato per Personale.
- Per impostazione predefinita, invia da 1 a 3 ricontatti. Invia sempre il numero minimo e prepara bozze per gli altri. Se pensa che sia meglio fermarsi, la bozza spiega perché ("La Machine si fermerebbe qui: 9 email senza risposta da agosto") e non è selezionata: puoi inviarla, saltarla o scegliere **Ferma i ricontatti qui**. Non supera mai il massimo.
- **Fasi**: **Tutte le fasi aperte**, quindi non l’ultima fase della bacheca né Fermi o rifiutati. **Personalizza** ti permette di attivare o disattivare le fasi e impostare un’attesa diversa per ciascuna.
- **Canali**: quelli collegati che permettono di inviare messaggi. Il ricontatto viene inviato sullo stesso canale dell’ultimo messaggio. **Cambia canale se non c’è risposta** prova il successivo canale consentito.
- **Sposta in Fermi o rifiutati dopo l’ultimo**: attivo se la bacheca include quella riga.

## Chiedere conferma o inviare automaticamente

**Chiedimi prima di inviare** è l’impostazione predefinita: le bozze aspettano tra le tue attività. **Invia senza chiedere** autorizza sempre l’invio per quella bacheca o quel progetto, per le email alle persone già presenti nella conversazione. Tutto ciò che è insolito o non va a buon fine, oppure è indirizzato a una persona nuova, aspetta comunque il tuo intervento. Il livello Prudente chiede sempre conferma. Un ricontatto non viene mai inviato due volte.

I ricontatti non ti inviano mai notifiche push o email: le bozze aspettano nella tua lista e nel riepilogo del mattino.

Quando in quella conversazione c’è già un’attività in attesa di risposta, sotto **In attesa di altri**, il ricontatto diventa parte di quell’attività: ricompare come previsto al momento del sollecito, con **Scrivi un breve sollecito**, invece di creare una seconda attività.

Appena prima dell’invio, la conversazione viene controllata di nuovo. Se qualcuno ha scritto dopo la preparazione della bozza, questa non viene inviata: "Non inviata: c’è un nuovo messaggio nella conversazione". L’attività mostra il messaggio, chi l’ha scritto e quando, con **Leggila** e **Rifai per questo messaggio**. Quest’ultima opzione chiede di preparare una nuova bozza che tenga conto del messaggio.

## Rivedere i ricontatti

I ricontatti di una bacheca vengono raccolti in un’unica attività, mai in una per ogni email. Mentre le bozze vengono preparate, appare "Preparazione di 3 ricontatti…", poi "8 ricontatti pronti per Alpha testers".

**Rivedi** li mostra uno sotto l’altro, per intero, così puoi scorrerli tutti. Sul ricontatto corrente trovi **Invia**, **Modifica** e **Salta**. Da tastiera, j e k (o le frecce) spostano la selezione, Invio invia, e modifica, s salta (premilo di nuovo per annullare), x seleziona o deseleziona e c applica modifiche. **Invia tutti quelli selezionati** invia quelli ancora selezionati.

Ogni ricontatto include la relativa bozza. Se non è possibile prepararla, viene spiegato cosa serve prima ("Nessuna bozza. Prima serve sapere a chi inviarla.") e non è selezionata. **Scrivi** chiede comunque di preparare la bozza. Se una bozza può avere più destinatari, appare "Destinatario: scegli al momento dell’invio" e **Invia** ti chiede di scegliere.

**Salta** deseleziona una bozza e la sposta in fondo, contrassegnata come Saltata con l’opzione **Annulla**. Viene saltata definitivamente quando chiudi la revisione. Puoi recuperare una bozza saltata con **Ripristina** nei ricontatti del progetto o nella relativa attività in Fatto, se nel frattempo non è arrivato un ricontatto più recente. Il ricontatto di un singolo progetto è una normale attività.

**Chiedi modifiche…** riscrive tutte le bozze selezionate o solo quella corrente, seguendo le tue indicazioni. Non viene inviato nulla e **Annulla modifica** ripristina il testo precedente. Quando la casella è aperta o è in corso una riscrittura, non è possibile inviare nulla. Una bozza modificata viene mostrata di nuovo prima dell’invio.

Quando vengono inviati più ricontatti di seguito, anche con Invia senza chiedere, ogni casella di posta ne invia uno ogni 30-45 secondi. L’attività mostra l’avanzamento: "Invio di 3 su 8…". **Interrompi l’invio** ferma gli invii rimanenti: quello già in corso viene completato, mentre gli altri tornano nella revisione come bozze, da inviare più tardi ("Invio interrotto. 1 inviata, 11 salvate come bozze.").

## Email inviate prima che la tua Machine le leggesse

Vengono conteggiate anche le email inviate da un’altra app prima che la tua Machine leggesse quella casella di posta. Viene letta la conversazione stessa oppure, se non è possibile, le email precedenti citate nell’ultimo messaggio. Quindi tre email senza risposta vengono conteggiate come tre e il periodo "Senza risposta da" parte dalla prima. Se hai già raggiunto il massimo, non viene preparato un altro ricontatto.

## Quando si interrompono

I ricontatti si interrompono quando la persona risponde, quando il progetto viene vinto, perso, archiviato o spostato in una fase chiusa, e quando posticipi o salti un ricontatto. Prima di preparare una bozza, la tua Machine controlla la conversazione per verificare che non ci siano messaggi più recenti, così non sollecita chi ha già risposto altrove.

Un ricontatto si chiude anche quando qualcuno ha già scritto di nuovo nella stessa conversazione. I ricontatti di un altro progetto non vengono conteggiati. Se per un altro motivo la tua Machine pensa che il ricontatto non serva, l’attività resta aperta e ne spiega il motivo: decidi tu.

**Metti in pausa** in **Ricontatti…** sospende una bacheca o un progetto senza disattivare i ricontatti: non vengono preparate né inviate bozze, il ciclo non termina e le attività di ricontatto aperte restano aperte. Scegli un giorno in cui riprendere oppure tocca **Riprendi** quando vuoi. L’attesa riparte da dove si era interrotta e ciò che era in scadenza viene gestito un elemento alla volta. Nel frattempo, appare **In pausa**.

Dopo l’ultimo ricontatto senza risposta, nel progetto appare "Nessuna risposta dopo 3 ricontatti" e il progetto viene spostato in Fermi o rifiutati, se l’opzione è attiva. Se i ricontatti si interrompono prima di inviarne uno, appare "Ricontatti interrotti" e il progetto resta nella sua fase.

Se l’email della persona non è stata recapitata e la persona ha un altro indirizzo, il ricontatto viene inviato a quell’indirizzo ("Email non recapitata, ora a <address>"). Se l’indirizzo di una bozza risulta non valido prima dell’invio, la bozza viene sospesa: "Non inviata: <address> non valido". Viene spostata sull’altro indirizzo e resta in attesa del tuo invio.

Anche un nuovo invio può mostrare quale indirizzo usare. Se, dalla stessa casella di posta, hai inviato lo stesso oggetto e testo a un solo altro indirizzo negli ultimi sette giorni e entrambe le email fanno parte del ricontatto, viene usata la conversazione del nuovo invio. Se un ricontatto era in attesa che scegliessi un indirizzo, la bozza viene preparata di nuovo quando l’indirizzo è definito.

Se non c’è un altro indirizzo, i ricontatti passano a LinkedIn o WhatsApp, se consentito e se la persona è attiva su quel canale. Altrimenti si interrompono con "Email non recapitata". Se il progetto è importante, ricevi un’attività per trovare un nuovo indirizzo.

## Dove vederli

Nell’intestazione della bacheca appare "Ricontatti attivi, prossimo gio". Sulla bacheca, ogni progetto mostra il prossimo ricontatto oppure indica che è pronto. Nella pagina del progetto trovi l’elenco di quelli inviati, compresi gli invii automatici.

I ricontatti restano in attesa quando la tua Machine è occupata o vicina al limite di utilizzo, poi recuperano il ritardo. Con IA inclusa, condividono lo spazio mensile per le bozze con le attività preparate in anticipo, quindi non lo esauriscono mai. In una bacheca condivisa, solo la Machine di chi possiede il progetto si occupa dei ricontatti.
