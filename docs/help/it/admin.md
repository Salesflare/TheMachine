---
title: Scartoffie
area: graph
summary: Quello che hai ordinato, cosa si può ancora restituire, cosa è in garanzia, i tuoi abbonamenti e contratti e tutti gli acquisti, dalle email.
covers: tab:admin
code: machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/payers.py, machine/admin/manuals.py, machine/admin/own.py, machine/admin/documents.py, machine/admin/by_hand.py, machine/admin/near.py, machine/admin/same.py, machine/admin/rows.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: f7fa58c381e90dcb
---
**Scartoffie** è una funzione sperimentale. Quando è attiva sulla tua Machine, compare nella barra laterale. È privata: non viene condivisa con un team o con una Fleet.

La tua Machine trova nelle email ordini, fatture, ricevute, pacchi e garanzie, e riunisce in un’unica riga le informazioni che si riferiscono allo stesso acquisto. Non devi compilare nulla.

Un ordine occupa una sola riga, a prescindere da chi scrive: il marketplace, il negozio che vende lì, il servizio di pagamento e il corriere. La riga mostra prima il marketplace, poi il negozio.

## Cosa trovi nella pagina

Ogni tipo ha la sua scheda. Le schede vuote non vengono mostrate. La ricerca in alto include tutti i tuoi acquisti.

- **In arrivo**: i pacchi che non sono ancora arrivati, con quelli da ritirare in cima, la data indicata dal negozio e un link per seguire il pacco, se il corriere ne fornisce uno. Quelli che dovrebbero essere già arrivati sono separati, sotto **Dovrebbe essere già arrivato**.
- **Resi e garanzia**: l’ultimo giorno utile per restituire un acquisto, con quello più vicino in cima. Se un’email dice solo «30 giorni dalla consegna», la data viene calcolata e la riga lo indica.
Sotto trovi gli acquisti ancora in garanzia e la relativa scadenza, con la garanzia e la fattura a portata di un tocco.
- **Abbonamenti**: le spese ricorrenti, con la prossima data di addebito e il prezzo. In cima trovi ciò di cui devi occuparti prima: una prova in scadenza, l’ultimo giorno per disdire o un aumento di prezzo.
- **Buoni**: anche revisioni e certificati. Trovi carte regalo e credito del negozio con il relativo valore, la prossima revisione dell’auto o della caldaia, permessi e certificati, con quello in scadenza per primo in cima. Premi **L’ho usato** quando hai utilizzato un buono. I codici promozionali non sono inclusi.
- **Tutti**: tutti gli acquisti, dal più recente. Cerca per prodotto, negozio, numero d’ordine o numero di serie.

Seleziona una riga per vedere le informazioni disponibili e l’email che le riporta. Da lì puoi aprire anche i relativi file.

Quando un aggiornamento le insegna qualcosa di nuovo, per esempio sui buoni e sulle revisioni, la tua Machine esamina di nuovo solo a questo scopo le email già lette, mentre non la stai usando.

All’inizio, la tua Machine legge poco alla volta le email dell’ultimo anno, partendo dagli ultimi due mesi. Con il tuo piano ChatGPT personale ci vogliono uno o due giorni; con l’IA inclusa, alcune settimane. La pagina mostra a che punto è arrivata e quando avrà finito.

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

L’elenco raccoglie, una sola volta, ciò che la tua Machine ha trovato nelle email e ciò che ha individuato la routine **Abbonamenti e prove**. Ci sono anche i contratti di luce, acqua, internet e telefonia, con i consumi se compaiono nella bolletta annuale.

Se un’email riporta solo le condizioni, per esempio «12 mesi, preavviso di due mesi», vengono calcolati la scadenza e l’ultimo giorno per disdire, e la riga lo indica. Per le assicurazioni e gli altri contratti che si rinnovano automaticamente, le date si spostano al periodo successivo.

Apri un abbonamento e premi **Tieni** oppure **Disdici**. È la stessa scelta dell’attività della routine: se lo tieni qui, la routine non te lo chiederà, finché il prezzo non cambia. **Disdici** apre la pagina per disdire oppure una bozza da inviare per chiedere la disdetta. Il messaggio parte solo quando lo invii.

Se hai una o più aziende, l’elenco è diviso in base a chi paga: ogni azienda e **Personale**. L’attribuzione si basa sul nome riportato in fattura oppure, in mancanza, sulla casella email a cui è arrivata. Apri una riga e scegli un’altra voce in **Pagato da** per spostarla. Da quel momento, quel fornitore resta associato alla voce scelta.

Per ogni gruppo è indicato il costo annuo approssimativo. Vengono conteggiate solo le spese ricorrenti con un prezzo noto. Le bollette con importi variabili sono escluse, così come le righe per cui non è chiaro il periodo o il prezzo; il totale indica quante sono. Le fatture che invii ai clienti non compaiono nell’elenco.

Gli abbonamenti scaduti o per cui non vengono più addebitati pagamenti spariscono automaticamente dall’elenco.

## In arrivo a breve

Sopra le tue attività, una riga discreta indica cosa scade a breve: l’ultimo giorno per restituire un acquisto (tre giorni prima), un buono o l’ultimo giorno per disdire (due settimane prima), una revisione (un mese prima). La scadenza di una garanzia compare solo se c’è un’attività aperta relativa a quell’acquisto. Vengono mostrate al massimo due righe al giorno, una sola volta ciascuna. Non sono attività e non inviano notifiche. Premi una riga per aprirla qui oppure premi ✕ per chiuderla.

## Se qualcosa non è corretto

Se un nome, un importo, una data o l’area **Lavoro** o **Personale** non sono corretti, apri la riga e premi **Correggi**. Le modifiche che inserisci vengono mantenute anche quando arrivano altre email.

Premi ✕ su una riga oppure aprila e premi **Non corretto**. Nelle altre schede, l’acquisto viene rimosso solo da quella scheda. In **Tutti**, viene rimosso del tutto. Non ricompare nemmeno quando arrivano altre email. **Annulla** lo ripristina.

**Non so** indica dove puoi chiarire tu. Apri la riga:

- Nessuna email conferma la consegna: inserisci l’ultimo giorno utile per restituirlo.
- C’è solo una fattura, inviata da un mittente che non ti ha mai scritto prima: seleziona **Questo è mio** oppure **Non corretto**.

Se l’importo non indica chiaramente la valuta, mantiene il simbolo presente nell’email, per esempio $24.00, a meno che altri ordini dello stesso negozio o il paese in cui si trova non permettano di capire a quale dollaro si riferisce.

## Pacchi in ritardo

Se un pacco arriva con almeno tre giorni di ritardo rispetto alla data indicata dal negozio e il negozio non ti ha scritto nel frattempo, ricevi un’attività per chiedere dove si trova. Si chiude automaticamente quando il pacco arriva o il negozio ti scrive.

Una fattura non viene mai indicata come pagata senza una ricevuta o un’altra prova. Se elimini un’email, vengono eliminate anche le informazioni ricavate da quell’email.

Puoi chiedere informazioni anche alla tua assistente, per esempio: «Dove ho comprato il telefono e quanto l’ho pagato?»
