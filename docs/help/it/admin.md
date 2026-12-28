---
title: Scartoffie
area: graph
summary: Quello che hai ordinato, cosa si può ancora restituire, cosa è in garanzia, i tuoi abbonamenti e contratti e tutti gli acquisti, dalle email.
covers: tab:admin
code: machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/rows.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: e7044095bec12566
---
**Scartoffie** è una funzione sperimentale. Quando è attiva sulla tua Machine, compare nella barra laterale. È privata: non viene condivisa con un team o con una Fleet.

La tua Machine trova nelle email ordini, fatture, ricevute, pacchi e garanzie, e riunisce in un’unica riga le informazioni che si riferiscono allo stesso acquisto. Non devi compilare nulla.

## Cosa trovi nella pagina

- **In arrivo**: i pacchi non ancora consegnati, con in alto quelli da ritirare, la data indicata dal negozio e un link per seguire il pacco, se il corriere lo mette a disposizione. Un pacco di cui non arrivano notizie per un mese scompare da questa lista.
- **Si può restituire**: fino a che giorno puoi restituire un acquisto. Quelli con la scadenza più vicina sono in alto. Se un’email dice solo «30 giorni dalla consegna», la data viene calcolata e indicata nella riga.
- **In garanzia**: fino a quando, con la garanzia e la fattura a portata di un clic.
- **Abbonamenti e contratti**: le spese ricorrenti, con il prossimo addebito, il prezzo e il costo annuale totale. In alto trovi ciò di cui devi occuparti prima: una prova in scadenza, l’ultimo giorno per disdire o un aumento di prezzo.
- **Tutti gli acquisti**: dal più recente al meno recente. Cerca per oggetto, negozio, numero d’ordine o numero di serie.

Seleziona una riga per vedere le informazioni disponibili e l’email che le riporta. Da lì puoi aprire anche i relativi file.

All’inizio, la tua Machine legge poco alla volta le email dell’ultimo anno, partendo dagli ultimi due mesi. Con il tuo piano ChatGPT personale ci vogliono uno o due giorni; con l’IA inclusa, alcune settimane. La pagina mostra a che punto è arrivata e quando avrà finito.

## Abbonamenti

L’elenco raccoglie, una sola volta, ciò che la tua Machine ha trovato nelle email e ciò che ha individuato la routine **Abbonamenti e prove**. Ci sono anche i contratti di luce, acqua, internet e telefonia, con i consumi se compaiono nella bolletta annuale.

Apri un abbonamento e premi **Tieni** oppure **Disdici**. È la stessa scelta dell’attività della routine: se lo tieni qui, la routine non te lo chiederà, finché il prezzo non cambia. **Disdici** apre la pagina per disdire oppure una bozza da inviare per chiedere la disdetta. Il messaggio parte solo quando lo invii.

Gli abbonamenti scaduti o per cui non vengono più addebitati pagamenti spariscono automaticamente dall’elenco.

## Se qualcosa non è corretto

Premi ✕ su una riga oppure aprila e premi **Non corretto**. Negli elenchi sopra **Tutti gli acquisti**, la riga viene rimossa solo da quell’elenco. In **Tutti gli acquisti**, viene rimosso l’intero acquisto. Non ricompare, nemmeno quando arrivano altre email. Premi **Annulla** per ripristinarlo.

**Non so** indica dove puoi chiarire tu. Apri la riga:

- Nessuna email conferma la consegna: inserisci l’ultimo giorno utile per restituirlo.
- C’è solo una fattura, inviata da un mittente che non ti ha mai scritto prima: seleziona **Questo è mio** oppure **Non corretto**.

Se l’importo non indica chiaramente la valuta, mantiene il simbolo presente nell’email, per esempio $24.00, a meno che altri ordini dello stesso negozio o il paese in cui si trova non permettano di capire a quale dollaro si riferisce.

## Pacchi in ritardo

Se un pacco arriva con almeno tre giorni di ritardo rispetto alla data indicata dal negozio e il negozio non ti ha scritto nel frattempo, ricevi un’attività per chiedere dove si trova. Si chiude automaticamente quando il pacco arriva o il negozio ti scrive.

Una fattura non viene mai indicata come pagata senza una ricevuta o un’altra prova. Se elimini un’email, vengono eliminate anche le informazioni ricavate da quell’email.

Puoi chiedere informazioni anche alla tua assistente, per esempio: «Dove ho comprato il telefono e quanto l’ho pagato?»
