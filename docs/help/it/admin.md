---
title: Acquisti
area: graph
summary: Cosa hai ordinato, cosa puoi ancora restituire e entro quando, cosa è in garanzia e tutti i tuoi acquisti, dalle email.
covers: tab:admin
code: machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/rows.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: 3d5a9fae82eca10d
---
**Acquisti** è una funzione sperimentale. Quando è attiva sulla tua Machine, compare nella barra laterale. È privata: non viene condivisa con un team o con una Fleet.

La tua Machine trova nelle email ordini, fatture, ricevute, pacchi e garanzie, e riunisce in un’unica riga le informazioni che si riferiscono allo stesso acquisto. Non devi compilare nulla.

## Cosa trovi nella pagina

- **In arrivo**: i pacchi non ancora consegnati, con in alto quelli da ritirare, la data indicata dal negozio e un link per seguire il pacco, se il corriere lo mette a disposizione. Un pacco di cui non arrivano notizie per un mese scompare da questa lista.
- **Si può tornare indietro**: entro quale giorno puoi restituire un acquisto, con in alto quello la cui scadenza è più vicina. Se un’email dice solo «30 giorni dalla consegna», la data viene calcolata e la riga lo indica.
- **In garanzia**: fino a quando, con la garanzia e la fattura a portata di un clic.
- **Tutti gli acquisti**: dal più recente al meno recente. Cerca per oggetto, negozio, numero d’ordine o numero di serie.

Seleziona una riga per vedere le informazioni disponibili e l’email che le riporta. Da lì puoi aprire anche i relativi file.

All’inizio la tua Machine esamina a poco a poco l’ultimo anno di email, partendo dagli ultimi due mesi. Ci vogliono alcune settimane e nella pagina puoi vedere a che punto è.

## Se qualcosa non è corretto

Seleziona ✕ su una riga, oppure aprila e seleziona **Non corretto**. Nelle prime tre liste, l’acquisto viene rimosso solo da quella lista. In **Tutti gli acquisti**, invece, viene rimosso del tutto. Non ricompare, nemmeno quando arrivano altre email. **Annulla** lo ripristina.

Con **Non so** puoi vedere come risolvere la situazione:

- Non ci sono email che confermano la consegna: inserisci l’ultimo giorno utile per restituire l’acquisto.
- C’è solo una fattura, inviata da un mittente che non ti ha mai scritto prima: seleziona **Questo è mio** oppure **Non corretto**.

Se l’importo non indica chiaramente la valuta, mantiene il simbolo presente nell’email, per esempio $24.00, a meno che altri ordini dello stesso negozio o il paese in cui si trova non permettano di capire a quale dollaro si riferisce.

## Pacchi in ritardo

Se un pacco arriva con almeno tre giorni di ritardo rispetto alla data indicata dal negozio e il negozio non ti ha scritto nel frattempo, ricevi un’attività per chiedere dove si trova. Si chiude automaticamente quando il pacco arriva o il negozio ti scrive.

Una fattura non viene mai indicata come pagata senza una ricevuta o un’altra prova. Se elimini un’email, vengono eliminate anche le informazioni ricavate da quell’email.

Puoi chiedere informazioni anche alla tua assistente, per esempio: «Dove ho comprato il telefono e quanto l’ho pagato?»
