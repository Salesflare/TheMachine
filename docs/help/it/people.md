---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: a9643c6e67018300
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, dai tuoi messaggi e dalle tue riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Le trovi sotto Mittenti nascosti, in fondo all’elenco: **Mostra come persona** ne aggiunge una. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) è associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

## La pagina di una persona

Inizia con la foto, il nome, il ruolo, l’organizzazione e il luogo della persona, e una riga che riassume i vostri contatti ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto più recente è indicato come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti meno recenti viene mostrata una data. Passaci sopra il cursore per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un numero per chiamare o un indirizzo per scrivere, oppure **Copia**. Qui trovi anche il **Compleanno** e la sua fonte (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che ruolo ha nella tua vita, se è un contatto di lavoro o personale e la tua Fleet di famiglia o Fleet di lavoro, con **Vedi in Fleet**.
- **Anche su**: gli altri servizi in cui parli con questa persona. **Slack** apre il suo profilo in Slack o la chat più recente che avete su Slack.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che si tratta della stessa persona, per esempio un indirizzo email di lavoro e il suo indirizzo personale in copia. Oppure quando una persona con cui chatti prenota una chiamata usando il link che le hai inviato e la sua azienda o il suo cognome corrisponde.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se continua a comparire, tocca **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi frasi su decisioni, richieste, progetti o promesse, con i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e verifica ogni frase prima di mostrarla. Di solito una volta al giorno, o entro poche ore se cambia qualcosa che riguarda quella persona, come una nuova scadenza o una richiesta ritirata.

Le frasi vaghe vengono omesse; se non c’è nulla di specifico da dire, il riepilogo non viene mostrato. Ogni frase rimanda alla fonte: i messaggi dello stesso giorno condividono una data con il numero di messaggi e si aprono insieme.

Puoi **Modifica**rlo per esprimerti a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito** con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** ripristina il riepilogo scritto da The Machine.

La preparazione alle riunioni usa questo riepilogo, ma solo le frasi relative all’ambito dell’attività, Lavoro o Personale. Il riepilogo resta sulla tua Machine e il tuo team non lo vede.

## Cronologia

Ogni pagina di una persona o organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat di WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti dei progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future vengono mostrate in cima, sotto **In arrivo**, dalla più vicina in poi. **Mostra tutti i prossimi** mostra le altre. Una riunione indica chi vi ha partecipato, una sola volta per persona. Se ci sono note o una trascrizione, trovi **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la cronologia aggiunge ciò che hanno condiviso i tuoi compagni di team e indica la fonte di ogni elemento; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. **Rispondi** in fondo apre una finestra di risposta. Le risposte alle email vengono inserite nella relativa conversazione, con i campi **A** e **Oggetto** già compilati. Le risposte alle chat vengono inviate alla stessa chat, su LinkedIn, WhatsApp, Slack e altri servizi. Sui messaggi che hai inviato tu, trovi **Ricontatta**. La conversazione compare nella finestra sopra il campo di testo, con i messaggi più recenti in fondo; scorri verso l’alto per vedere quelli meno recenti.

Scrivi la risposta nel campo oppure premi **Crea una bozza per me** per ottenere una bozza che puoi modificare. Il messaggio non viene inviato finché non premi **Invia ora** o **Invia più tardi**. Compare in Attività come qualsiasi messaggio che invii. Se non può essere inviato, resta in un’attività, così puoi inviarlo da lì.

**Rispondi** compare solo dove The Machine può inviare la risposta. Non è disponibile per riunioni, notifiche e messaggi condivisi dai compagni di team.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** mostrano le persone in base al loro tipo, indicato nella pagina. Se scegli tu (**Modifica**), la tua scelta ha la precedenza. Altrimenti, i membri della tua famiglia e i tuoi amici, così come le persone che sono familiari o amici per te (una moglie, un padre), sono considerati personali, qualunque sia l’indirizzo da cui scrivono. Il tuo team non vede i contatti personali.

## Aggiungere una persona

Tocca **Nuova persona** in cima alla sezione Persone, oppure **+** nella barra in alto sul telefono. Inserisci un nome e, se li conosci, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire la scheda esistente. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta anche se non ci sono ancora messaggi. Il primo messaggio verrà associato alla sua scheda.

## Modificare una persona

**Modifica**, in cima alla pagina, ti permette di cambiare nome, ruolo, organizzazione, località, profilo LinkedIn, numeri di telefono e indirizzi email, il suo ruolo per te e se è una persona di lavoro o personale. Il campo **Note** serve per le informazioni che vuoi ricordare; le note vengono mantenute quando unisci le schede. **Salva** conserva le modifiche, mentre **Annulla** le annulla.

Le modifiche restano anche quando i dati vengono cercati di nuovo, e vengono mantenute con **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato automaticamente. Se cancelli il nome, viene ripristinato quello usato nei suoi messaggi.

Per cambiare la foto, fai clic su di essa e scegli **Carica un’immagine**, una foto trovata per la persona oppure **Rimuovi foto**. La foto resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la loro pagina ti chiede se si tratta della stessa persona. In cima alla sezione Persone trovi il numero di possibili doppioni. **Rivedi** mostra le schede sotto **Stessa persona?**. **Unisci** le combina, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** mantiene separate le schede. La tua scelta compare per qualche istante sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da esaminare.

Una persona con un indirizzo che assomiglia soltanto a quello di una persona che conosci, per esempio acme-corp.example e acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per unire persone che usano domini diversi, perché chiunque può scrivere un nome: due indirizzi con domini diversi vengono proposti solo se c’è un altro collegamento, per esempio le stesse persone o un progetto di piccole dimensioni. Per unire due persone che condividono solo il nome proprio ("Sam" e "Sam Lee") serve un altro dato: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Se due persone con domini diversi condividono solo il nome proprio, come "Sam" e "Sam Lee", vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se il nome proprio corrisponde a quello di una persona incontrata tramite una riunione organizzata da una chat, oppure l’indirizzo appartiene a una persona che già conoscevi e solo la persona in chat dice che è suo, ti verrà chiesto di confermare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno solo il nome in comune non vengono associati automaticamente: vengono mostrati come una coppia da verificare.

**Unisci tutti** unisce in una volta tutte le coppie dell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. Seleziona **Annulla** subito dopo per separarle di nuovo.

Per unire due persone manualmente, apri una delle loro pagine, poi seleziona **⋯**, **Stessa persona di…** e scegli l’altra persona. Nella pagina della persona unita trovi il motivo sotto **Unita da**, con **Annulla** per separare di nuovo le schede.

## Eliminare una persona definitivamente

Nella sua pagina, apri il menu ⋯, seleziona **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine ha su di lei vengono rimosse: la scheda, gli indirizzi, i dati cercati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la coinvolgono restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, neanche tramite un’importazione o un’attività sui compleanni di Facebook con il suo nome o indirizzo. L’operazione non può essere annullata.

## Email respinte

Quando un’email inviata a una persona viene respinta, il suo indirizzo mostra **Non recapitata** con la data, e un altro suo indirizzo viene messo in primo piano. Se è noto un altro indirizzo, le nuove bozze non verranno mai inviate a quello respinto. Se è l’unico indirizzo disponibile, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un indirizzo viene considerato non recapitabile quando il server di posta dice che non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. L’avviso scompare quando la persona ti scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene recapitata.

## Ruolo e foto

Per le persone con un indirizzo aziendale, vengono cercati ruolo, foto, profilo LinkedIn e città, come per i [dati dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca riceve solo il nome e il dominio aziendale. Per trovare una foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Per disattivare la ricerca, vai in **Impostazioni**, nella sezione Sicurezza, e disattiva **Cerca i contatti di lavoro**.

Questo disattiva anche la [ricerca web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione del sito web prima della prima riunione e la ricerca web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Quando trova informazioni sulla persona, la sua pagina mostra anche la descrizione, da quanto tempo ricopre il ruolo attuale e i due ruoli precedenti. Anche le preparazioni le usano, ma mostrano la descrizione solo se la persona non ha una biografia propria.

I tuoi contatti si arricchiscono con le informazioni che hanno già reso disponibili: ruolo, telefono e fuso orario da Slack; biografia e luogo da X; titolo e foto da LinkedIn; ruoli da Contatti Google e Salesflare; e la foto di un contatto da Salesflare, se il servizio ne conserva una. Passa il cursore sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti di Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram arrivano tramite la sincronizzazione di WhatsApp e la connessione alle chat di Telegram: fino a 50 al giorno per ciascun servizio, solo per le persone già presenti nel tuo Graph. Non viene inviato loro nulla. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona che non ne ha una, quando la salvi ([Routine](routines.md)). Tutto resta sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia della foto di lavoro accompagna la scheda condivisa di una persona. Le foto provenienti da Contatti Google, WhatsApp, Telegram o Facebook, e quelle che hai modificato o rimosso, non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, appartengono sempre a te e non a una persona nel tuo Graph. Se cerchi te stesso o aggiungi una persona usando uno dei tuoi indirizzi, si apre **Su di te**. Un’importazione salta la riga che ti riguarda.

La sezione Su di te elenca i tuoi indirizzi e la fonte di ciascuno. Modificali in **Impostazioni**, nella sezione Account. Per inviare i tuoi dati di contatto a un compagno di team o a un amico, seleziona **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Che ruolo ha per te

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona sotto **Per te**, insieme alle sole parole che indicano il ruolo, come un titolo. Dire di essere il tuo commercialista o cliente non basta: serve anche qualcosa da parte tua, come i tuoi messaggi o le riunioni con quella persona. Non occorre aspettare che tu confermi. Se qualcosa non va, **Modifica** nella sua pagina corregge il ruolo, oppure puoi selezionare **⋯** sulla relativa riga in **Modifiche recenti**. The Machine impara dalle tue modifiche.

## Cosa sa su una persona

I dati su una persona si trovano nella sua pagina, sotto **Informazioni note**; la sezione Apprendimento conserva quelli generali. Seleziona **Aggiungi** per aggiungere un’informazione con parole tue. Ogni informazione ha un menu:

- **Modifica** la cambia direttamente.
- **Non riguarda** quella persona la riporta tra le informazioni generali, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, chiusa appena sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o un cambiamento di progetto. Ogni riga indica la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga non è corretta, seleziona **⋯** per correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** quella persona oppure **Annulla** per ripristinare la posizione precedente di un progetto. Vengono mostrate tre righe; **Mostra altro** apre le restanti.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone; in cima all’elenco, **Oggi hai aggiornato 4 persone** indica quali. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto avvia un’attività che la riguarda.
