---
title: Ricontatti
area: graph
summary: Ricontatta automaticamente chi non risponde, per un’intera bacheca o un singolo progetto. Ti chiede prima di inviare, a meno che tu non scelga diversamente.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 8c911ae1bf6e18d6
---
Quando una persona in una bacheca smette di rispondere, la tua Machine prepara una bozza di ricontatto con la tua voce, nella stessa conversazione. La funzione resta disattivata finché non la attivi. Se una delle tue skill è adatta alla bacheca, le bozze la seguono, anche per l’ordine dei contenuti nell’email.

## Attivarla

Seleziona **⋯** in una bacheca, poi **Ricontatti…** e spunta **Ricontatta se non c’è risposta**. La funzione si applica a tutti i progetti della bacheca. In alternativa, seleziona **Ricontatti disattivati** sotto il nome della bacheca oppure **Ricontattali** in una fase con progetti senza risposta da almeno 10 giorni.

Per un singolo progetto, seleziona **Ricontatti…** nel menu **⋯** della bacheca o nella pagina del progetto. **Per questo progetto** permette di scegliere **Attivo**, **Disattivata** o l’impostazione della bacheca. L’impostazione del progetto prevale su quella della bacheca.

## Impostazioni

- Per impostazione predefinita, aspetta da 3 a 7 giorni senza risposta. La bozza viene preparata dopo l’attesa più breve e inviata entro quella più lunga, anche quando hai poco utilizzo a disposizione.
- **Solo nei giorni lavorativi**: nei giorni di riposo non vengono preparate né inviate bozze (in **Impostazioni** > **Notifiche** > **Orario di lavoro**). Ciò che scade in quei giorni aspetta la mattina lavorativa successiva. Attiva per il Fleet di lavoro, disattivata per quello personale.
- Per impostazione predefinita, ricontatta da 1 a 3 volte. Invia sempre il numero minimo e prepara una bozza per le altre volte. Se ritiene che sia meglio fermarsi, la bozza spiega perché ("La Machine si fermerebbe qui: 9 email senza risposta da agosto") e non è spuntata: puoi inviarla, saltarla o selezionare **Ferma i ricontatti qui**. Non supera mai il numero massimo.
- **Fasi**: per impostazione predefinita, **Tutte le fasi aperte**, quindi non l’ultima fase della bacheca né Fermi o rifiutati. **Personalizza** permette di attivare o disattivare le fasi e di impostare un’attesa specifica per ciascuna.
- **Canali**: quelli collegati che possono inviare messaggi. Il ricontatto viene inviato sullo stesso canale dell’ultimo messaggio. **Cambia canale se non c’è risposta** prova il successivo tra quelli consentiti.
- **Sposta in Fermi o rifiutati dopo l’ultimo**: attivo quando la bacheca ha quella riga.

## Chiedere o inviare automaticamente

**Chiedimi prima di inviare** è l’impostazione predefinita: le bozze aspettano tra le tue attività. **Invia senza chiedere** è un’autorizzazione permanente per quella bacheca o quel progetto, per le email inviate a persone già presenti nella conversazione. Qualsiasi cosa insolita o non riuscita, oppure indirizzata a una persona nuova, aspetta comunque il tuo intervento. Il livello Cauto chiede sempre prima. Un ricontatto non viene mai inviato due volte.

I ricontatti non ti inviano mai notifiche, né push né email: le bozze aspettano nel tuo elenco e nel riepilogo del mattino.

Se nella conversazione c’è già un’attività in attesa di risposta, sotto **In attesa di altri**, il ricontatto diventa quella stessa attività: torna come farebbe all’ora del sollecito, con **Scrivi un breve sollecito**, invece di creare una seconda attività.

Subito prima dell’invio, la conversazione viene controllata di nuovo. Se qualcuno ha scritto dopo la preparazione della bozza, questa non viene inviata: "Non inviato: nuovo messaggio nella conversazione". L’attività mostra il messaggio, chi l’ha scritto e quando, con **Leggila** e **Rifai per questo messaggio**. Quest’ultima opzione chiede una nuova bozza che tenga conto del messaggio.

## Rivederli

I ricontatti di una bacheca vengono raccolti in un’unica attività, non in una per ogni email. Mentre vengono preparate le bozze, viene mostrato "Scrittura di 3 ricontatti…", poi "8 ricontatti pronti per Alpha testers".

**Rivedi** li mostra uno sotto l’altro, ciascuno per intero, così puoi scorrerli tutti. Per quello selezionato sono disponibili **Invia**, **Modifica** e **Salta**. Con la tastiera, j e k (o le frecce) spostano la selezione, Invio invia, e modifica, s salta (premi di nuovo per annullare), x spunta o deseleziona, e c applica modifiche. **Invia tutti quelli selezionati** invia quelli ancora spuntati.

Durante l’invio, il pulsante mostra "Invio in corso…". Chiudere la revisione non interrompe l’invio: vedrai comunque "1 ricontatto in invio" oppure il motivo per cui non è stato inviato.

Ogni ricontatto include la relativa bozza. Se non è possibile scriverla, viene indicato cosa serve prima ("Nessuna bozza. Serve prima: il destinatario.") e la bozza non è spuntata. **Scrivi** chiede comunque di prepararla. Se una bozza ha più destinatari possibili, viene mostrato "Destinatario: scegli al momento dell’invio" e **Invia** ti chiede di scegliere.

**Salta** deseleziona una bozza e la sposta in fondo, contrassegnata come Saltata con l’opzione **Annulla**. La bozza viene saltata definitivamente quando chiudi la revisione. Puoi ripristinarla con **Ripristina** nei ricontatti del progetto o nella relativa attività in Fatto, se non è arrivato un ricontatto più recente. Il ricontatto di un singolo progetto è una normale attività.

**Chiedi modifiche…** riscrive tutte le bozze spuntate, oppure solo quella selezionata, seguendo le tue indicazioni. Non viene inviato nulla e **Annulla modifica** ripristina il testo precedente. Finché la casella è aperta o la riscrittura è in corso, non si può inviare nulla. Una bozza modificata viene mostrata di nuovo prima dell’invio.

Quando ne vengono inviati diversi di seguito, anche con Invia senza chiedere, ogni casella email ne invia uno ogni 30-45 secondi e l’attività mostra l’avanzamento: "Invio di 3 su 8…". **Interrompi l’invio** blocca gli altri: quello già in invio viene comunque inviato, mentre gli altri tornano nella revisione come bozze da inviare più tardi ("Invio interrotto. 1 inviato, 11 salvati come bozze.").

## Email inviate prima che la tua Machine le leggesse

Vengono considerate anche le email inviate da un’altra app, prima che la tua Machine leggesse quella casella. La conversazione viene letta direttamente oppure, se non è possibile, vengono lette le email precedenti citate nell’ultimo messaggio. Tre email senza risposta, quindi, contano come tre, e il conteggio di "Senza risposta da" parte dalla prima. Se hai già raggiunto il numero massimo, non viene preparato un altro ricontatto.

## Quando si interrompono

I ricontatti si interrompono quando arriva una risposta, quando il progetto viene vinto, perso, archiviato o spostato in una fase chiusa, e quando posticipi o salti un ricontatto. Prima di preparare una bozza, la tua Machine controlla la conversazione per verificare che non ci siano novità, così non sollecita qualcuno che ha già risposto altrove.

Un ricontatto si chiude anche quando qualcuno ha già scritto di nuovo nella stessa conversazione. Il ricontatto di un altro progetto non viene mai considerato. Se per un altro motivo la tua Machine ritiene che non serva, l’attività resta aperta e spiega perché: decidi tu.

**Metti in pausa** in **Ricontatti…** sospende una bacheca o un progetto senza disattivare i ricontatti: non vengono preparate né inviate bozze, nessun ciclo termina e le attività di ricontatto aperte restano aperte. Scegli un giorno per riprendere oppure seleziona **Riprendi** quando vuoi. L’attesa riparte da dove si era fermata e gli invii in scadenza vengono ripresi uno alla volta. Nel frattempo viene mostrato **In pausa**. Gli altri messaggi continuano a essere inviati.

Dopo l’ultimo ricontatto senza risposta, il progetto mostra "Nessuna risposta dopo 3 ricontatti" e viene spostato in Fermi o rifiutati, se l’opzione è attiva. Se i ricontatti vengono interrotti prima di inviarne uno, viene mostrato "Ricontatti interrotti" e il progetto resta nella sua fase.

Se l’email del destinatario non viene recapitata e c’è un altro indirizzo, il ricontatto viene inviato a quello ("Indirizzo non valido, ora a <address>"). Se l’indirizzo di una bozza non è più valido prima dell’invio, la bozza viene messa in attesa: "Non inviato: <address> non valido". Viene spostata all’altro indirizzo e aspetta il tuo invio.

Un nuovo invio può anche indicare quale indirizzo usare. Se dalla stessa casella hai inviato la stessa email, con lo stesso oggetto e testo, a un solo altro indirizzo negli ultimi sette giorni e entrambe le email fanno parte del ricontatto, viene usata la conversazione del nuovo invio. Se un ricontatto era in attesa che scegliessi un indirizzo, la bozza viene preparata di nuovo quando l’indirizzo è definito.

Se non c’è un altro indirizzo, i ricontatti passano a LinkedIn o WhatsApp, se consentito e se parli con quella persona su uno di questi canali. Altrimenti si interrompono con "Email non recapitata". Se il progetto è importante, ricevi un’attività per trovare un nuovo indirizzo.

## Dove vederli

L’intestazione della bacheca mostra "Ricontatti attivi, prossimo gio". Un progetto nella bacheca mostra il prossimo ricontatto o indica che è pronto. La pagina del progetto elenca i ricontatti inviati, compresi quelli inviati automaticamente.

I ricontatti aspettano se la tua Machine è occupata o vicina al limite di utilizzo, poi vengono recuperati. Con IA inclusa condividono lo spazio mensile per le bozze con le attività preparate in anticipo, quindi non lo esauriscono mai. In una bacheca condivisa, solo la Machine di chi possiede il progetto invia i ricontatti.
