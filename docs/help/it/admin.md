---
title: Scartoffie
area: graph
summary: Quello che hai ordinato, cosa puoi ancora restituire, i tuoi abbonamenti e contratti e tutti i tuoi acquisti, dalle email.
covers: tab:admin
code: machine/admin/whose.py, machine/admin/pace.py, machine/admin/cost.py, machine/admin/currencies.py, machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/payers.py, machine/admin/manuals.py, machine/admin/own.py, machine/admin/documents.py, machine/admin/by_hand.py, machine/admin/same.py, machine/admin/rows.py, machine/admin/payments.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: df2dc22d5b7c25f7
---
La sezione Scartoffie compare nella barra laterale dopo che hai collegato una casella email. Resta privata: non viene condivisa con un team o una Fleet.

La tua Machine trova nelle email ordini, fatture, ricevute, pacchi e garanzie, e riunisce in un’unica riga le informazioni che si riferiscono allo stesso acquisto. Non devi compilare nulla.

Un ordine occupa una sola riga, a prescindere da chi scrive: il marketplace, il negozio che vende lì, il servizio di pagamento e il corriere. La riga mostra prima il marketplace, poi il negozio.

Un corriere spesso indica solo il negozio. Il pacco viene associato all’ordine il cui numero compare accanto al numero del pacco in una delle tue email, oppure all’unico ordine possibile di quel negozio. Se potrebbe appartenere a due ordini, resta separato. Quando arriva o non ricevi notizie per un po’, lo trovi solo cercando il numero o il corriere.

## Cosa trovi nella pagina

Ogni tipo ha la sua scheda. Le schede vuote non vengono mostrate. La ricerca in alto include tutti i tuoi acquisti.

- **In arrivo**: i pacchi che non sono ancora arrivati, con quelli da ritirare in cima, la data indicata dal negozio e un link per seguire il pacco, se il corriere ne fornisce uno. Quelli che dovrebbero essere già arrivati sono separati, sotto **Dovrebbe essere già arrivato**.
- **Resi**: ciò che è arrivato e puoi ancora restituire, con l’ultimo giorno utile. Quello con la scadenza più vicina è in cima. Gli articoli che hai restituito o per cui hai ricevuto un rimborso non compaiono. Se un’email dice solo «30 giorni dalla consegna», viene calcolato l’ultimo giorno utile e la riga lo indica.
La garanzia indicata in un’email è visibile quando apri l’acquisto.
- **Abbonamenti**: le spese ricorrenti, con la prossima data di addebito e il prezzo. In cima trovi ciò di cui devi occuparti prima: una prova in scadenza, l’ultimo giorno per disdire o un aumento di prezzo.
- **Buoni**: anche revisioni e certificati. Trovi carte regalo e credito del negozio con il relativo valore, la prossima revisione dell’auto o della caldaia, permessi e certificati, con quello in scadenza per primo in cima. Premi **L’ho usato** quando hai utilizzato un buono. I codici promozionali non sono inclusi.
- **Tutti**: tutti gli acquisti, dal più recente. Cerca per prodotto, negozio, numero d’ordine o numero di serie.

Seleziona una riga per vedere le informazioni disponibili e l’email che le riporta. Da lì puoi aprire anche i relativi file.

Quando un aggiornamento le insegna qualcosa di nuovo, per esempio sui buoni e sulle revisioni, la tua Machine esamina di nuovo solo a questo scopo le email già lette, mentre non la stai usando.

All’inizio la tua Machine legge poco alla volta le email dell’ultimo anno, partendo dagli ultimi due mesi. Comincia dopo aver creato le prime attività. Con IA inclusa o un tuo piano ChatGPT ci vogliono uno o due giorni; con un piano Claude o una chiave API, fino a due settimane. Nella pagina vedi a che punto è e quando avrà finito.

La tua Machine legge solo finché non hai usato più della metà della tua quota mensile di IA inclusa. Superato quel limite, legge solo le nuove email e riprende il resto all’inizio del mese successivo.

Con una tua chiave API, la tua Machine legge usando un modello piccolo ed economico. Il costo totale è di circa un dollaro. Se il tuo provider non ne offre uno abbastanza valido, non viene letto nulla finché non premi **Inizia a leggere**. Prima, la pagina mostra il costo della lettura dell’ultimo anno e delle nuove email successive. Se cambi modello principale, te lo chiede di nuovo.

Qui non trovi ciò che ordinano da te i tuoi clienti. Non trovi nemmeno le fatture dei clienti per cui tieni la contabilità: una fattura intestata a un’azienda che non conosci viene considerata tua solo se sono poche le aziende di questo tipo.

## Quando arriva un pacco

La tua Machine segna un pacco come arrivato quando lo comunica il negozio o il corriere, oppure quando inizi a restituirlo. Molti non lo comunicano, quindi premi la spunta sulla riga: **È arrivato**. La data viene calcolata a partire dal giorno previsto e da quel momento decorrono i termini per il reso o la garanzia, se iniziano alla consegna. **Segna tutto come arrivato** applica la stessa scelta a tutti i pacchi che dovrebbero essere già arrivati.

Una settimana dopo la data prevista, se non hai ricevuto comunicazioni su problemi, il pacco passa a **Probabilmente consegnato**, più in basso nella stessa scheda, per un mese. Premi la spunta se è arrivato, oppure **È ancora in arrivo** se non lo è: in quel caso torna in cima per un altro mese. Anche una nuova email sul pacco lo riporta in cima. Un pacco danneggiato, perso o restituito al negozio resta nell’elenco finché non ne viene spedito un altro o non ricevi un rimborso, per un massimo di quattro mesi.

## Cosa aggiungi tu

**Aggiungi un acquisto**, accanto alla ricerca, serve per gli acquisti di cui non parlano le email: per esempio quelli fatti in un negozio sotto casa o con uno scontrino cartaceo. Inserisci i dati oppure scegli una foto o un PDF dello scontrino: la tua Machine lo legge e compila il modulo. Controlla i dati e salva. Lo scontrino resta associato all’acquisto.

Apri un acquisto per aggiungere le informazioni che non trovi nelle email:

- **Aggiungi garanzia o numero di serie**: la data di scadenza della garanzia, il numero di serie e la garanzia o lo scontrino in PDF o in foto. Il file resta associato all’acquisto.
- **Aggiungi a un acquisto**: un pacco o una garanzia che compare a sé nell’elenco viene associato all’acquisto fatto in quel periodo.
- **Separa**: un’email che riguarda qualcos’altro viene spostata su una riga a sé.
- **Stesso ordine?**: se il marketplace e un negozio potrebbero aver scritto entrambi per lo stesso ordine, ma non ci sono conferme, la riga te lo chiede. Aprila per vedere l’altro acquisto e rispondi sì o no.

**Annulla** annulla entrambe le operazioni.

## Manuali

Apri un acquisto e premi **Trova il manuale**. La tua Machine cerca sul web una sola volta, usando solo il nome del prodotto, e inserisce un link al manuale se lo trova sul sito del produttore. Il link resta associato all’acquisto. Se non è sicura, te lo dice. Non cerca mai i manuali da sola e propone questa opzione solo per i prodotti il cui nome del modello compare nell’email.

## Abbonamenti

L’elenco include, una sola volta e con il nome più usato, ciò che la tua Machine ha letto nelle email e ciò che ha trovato la routine **Abbonamenti e prove**. Una voce viene considerata ricorrente solo se ci sono prove: l’email lo dice oppure i pagamenti arrivano a intervalli regolari. Una fattura isolata è in **Altre fatture**; una ricarica o un pacchetto dati per un viaggio è in **Tutti**.

Anche ciò che non puoi disdire è in **Altre fatture**: tasse, contributi previdenziali e contributi obbligatori per legge a un fondo sanitario. Lo stesso vale per le somme che un servizio di pagamento trattiene dai pagamenti dei tuoi clienti e per una fattura annuale che riporta solo il nome dell’azienda. Un pagamento ricevuto non è una spesa e non compare nella pagina.

Un prodotto che compare con due nomi, quello del marchio e quello dell’azienda che c’è dietro, occupa una sola riga. Lo stesso vale per un prodotto le cui ricevute vengono inviate dal servizio di pagamento insieme alle proprie: le scelte e le modifiche che fai valgono per entrambi. Un prodotto pagato tramite un negozio di app compare con il proprio nome, senza quello del negozio.

Dopo un aggiornamento che riordina tutto, nella pagina compare **Sto riordinando di nuovo i tuoi abbonamenti**. I totali possono cambiare finché l’avviso non scompare.

Un pagamento viene conteggiato solo per l’azienda indicata nell’email, non per il portale o il commercialista che l’ha inviata. Se è molto più alto del solito per quella voce, non viene aggiunto: compare in **Tutti** come **Non so**.

Se l’importo compare solo in un PDF allegato, viene aggiunto dopo che il PDF è stato letto. **Importo non trovato** significa che non è stato trovato in un testo leggibile: apri l’email per vederlo. Una fattura da 0.00 è nota e resta fuori dagli elenchi finché non c’è un importo da pagare.

Una voce senza addebiti negli ultimi 13 mesi resta solo se ha una data futura, per esempio la fine di una prova o un rinnovo, se il contratto è ancora attivo o se l’azienda continua a inviare fatture. Se non vale nessuna di queste condizioni, la trovi in **Tutti** e ricompare automaticamente al prossimo addebito. Una voce su cui hai premuto **Tieni** o che hai modificato resta nell’elenco.

Sono escluse le email in Spam o nel Cestino e quelle il cui mittente non può essere l’azienda indicata. Nell’elenco trovi anche i contratti di luce, acqua, internet e telefonia, con i consumi se indicati nella fattura annuale.

Se un’email riporta solo le condizioni, per esempio «12 mesi, preavviso di due mesi», vengono calcolati la scadenza e l’ultimo giorno per disdire, e la riga lo indica. Per le assicurazioni e gli altri contratti che si rinnovano automaticamente, le date si spostano al periodo successivo.

Apri un abbonamento e premi **Tieni**, **Disdici** o **Già annullato**. È la stessa scelta dell’attività della routine: ciò che tieni qui non ti viene chiesto di nuovo nella routine, finché il prezzo non cambia.

**Disdici** apre la pagina per disdire oppure crea una bozza per chiedere all’azienda di disdire. La richiesta parte solo quando la invii. Premi **Già annullato** quando hai finito.

**Già annullato** rimuove il prossimo addebito e da quel momento esclude la voce dai totali. Resta in Abbonamenti fino alla data per cui hai pagato, per esempio «Termina il 4 gen.», poi passa in **Tutti**. **Annulla** nella riga la ripristina. L’attività aperta relativa all’abbonamento si chiude.

Se l’azienda ti addebita un importo dopo la disdetta, la voce torna in cima con l’etichetta **Addebito dopo l’annullamento** e il relativo pagamento. L’ultima fattura per il periodo in cui hai continuato a usare il servizio non viene considerata un addebito dopo la disdetta.

Se hai una o più aziende, l’elenco è diviso in base a chi paga: ogni azienda e **Personale**. L’attribuzione si basa sul nome riportato in fattura oppure, in mancanza, sulla casella email a cui è arrivata. Apri una riga e scegli un’altra voce in **Pagato da** per spostarla. Da quel momento, quel fornitore resta associato alla voce scelta.

Ogni gruppo mostra il costo mensile e annuale approssimativo, nella valuta con cui fai più acquisti. Il grafico mostra quanto hai pagato: la media dei mesi completi dal primo pagamento e il totale dell’ultimo anno.

Le fatture di importo variabile vengono conteggiate in base alla media. Se un’azienda invia più fatture al mese, viene mostrato il totale dell’ultimo mese completo; se hai due numeri cliente, compaiono due righe. **Prima** indica quanto costava una voce prima dell’aumento. L’importo è evidenziato a colori se l’aumento è stato almeno del 5%.

Le altre valute vengono convertite usando i tassi giornalieri della Banca centrale europea. Una voce di cui non si conoscono il periodo, il prezzo o la valuta non viene inclusa nel totale. Le fatture che invii ai clienti non compaiono nell’elenco. Una fattura emessa da una tua azienda a un’altra viene conteggiata come costo di quest’ultima.

**Pagato ogni mese** mostra quanto è costato ciascuno degli ultimi dodici mesi. Ogni fattura e la relativa ricevuta vengono conteggiate una sola volta. Una fattura pagata dopo alcune settimane viene conteggiata nel mese della fattura, non in quello del pagamento. Premi una barra per vedere l’importo. Il mese non ancora concluso è indicato con una barra tratteggiata. Per un gruppo con pagamenti in meno di sei mesi, il grafico non è disponibile.

Un abbonamento terminato scompare automaticamente dall’elenco. Lo stesso vale per uno che non registra addebiti da un ciclo e mezzo.

## Altre fatture

Le fatture di un’azienda che non sono abbonamenti: quelle del commercialista, le tasse, i contributi previdenziali, un libero professionista o una scuola. C’è una riga per ogni azienda, suddivisa in base a chi paga, con il totale delle fatture dell’ultimo anno, il loro numero e la data dell’ultima. Premi una riga per vedere le fatture. Se un’azienda è già in Abbonamenti, le sue fatture sono nella relativa riga, una volta aperta.

Se hai una tua azienda, apri una riga e scegli un’altra voce in **Pagato da** per spostare quell’azienda insieme a tutte le sue fatture. Anche quelle future verranno spostate.

Il totale di un gruppo include solo gli importi che la tua Machine conosce, nella tua valuta, e indica quante fatture non sono conteggiate. Ciò che hai acquistato una sola volta, come un soggiorno in hotel, una corsa in taxi o un acquisto in un negozio, è in **Tutti**. Un pagamento ricevuto, un pagamento non riuscito o un estratto conto non sono fatture. Qui non c’è nulla da tenere aggiornato: la tua Machine non vede il tuo conto bancario, quindi non indica quanto devi ancora pagare.

## Se qualcosa non è corretto

Se il nome, l’importo, la data o **Lavoro** o **Personale** non sono corretti, apri la riga e premi **…**, poi **Modifica**. Le informazioni che inserisci restano anche quando arrivano altre email.

Premi ✕ sulla riga oppure aprila e premi **…**, poi **Rimuovi**. Nelle altre schede la voce viene rimossa solo da quell’elenco. In **Tutti** viene rimosso l’intero acquisto. Non ricompare, nemmeno quando arrivano altre email. **Annulla** la ripristina.

**Non so** indica dove puoi chiarire tu. Apri la riga:

- Nessuna email conferma la consegna: inserisci l’ultimo giorno utile per restituirlo.
- Solo una fattura, da un mittente da cui non hai mai ricevuto altro: premi **Questo è mio** oppure **…**, poi **Rimuovi**.
- Se un pagamento è molto più alto del solito per quell’azienda, premi **Questo è mio** oppure **Rimuovi**.

Se la valuta non è chiara, viene mantenuto il simbolo indicato nell’email, per esempio $24.00, e l’importo viene conteggiato in dollari statunitensi. Fa eccezione il caso in cui gli altri ordini del negozio indichino di quale dollaro si tratta o il negozio si trovi nel tuo paese.

Gli importi in una valuta straniera vengono conteggiati solo se l’email la indica insieme all’importo. Se non è indicata alcuna valuta, l’importo viene mostrato come numero ed escluso dai totali, a meno che non sia possibile dedurre la valuta dall’indirizzo del negozio, dal conto bancario su cui pagare o dalle altre email del negozio.

## Pacchi in ritardo

Se un pacco arriva con almeno tre giorni di ritardo rispetto alla data indicata dal negozio e il negozio non ti ha scritto nel frattempo, ricevi un’attività per chiedere dove si trova. Si chiude automaticamente quando il pacco arriva o il negozio ti scrive.

Una fattura non viene mai indicata come pagata senza una ricevuta o un’altra prova. Se elimini un’email, vengono eliminate anche le informazioni ricavate da quell’email.

Anche Chiedi può rispondere usando queste informazioni, per esempio a «Dove ho comprato il telefono e quanto l’ho pagato?». Lo stesso vale per Claude, ChatGPT e le altre IA che hai collegato con **Messaggi** attivo: consulta [Collega altre IA](ai-connections.md).
