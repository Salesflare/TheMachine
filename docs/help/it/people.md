---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 56a6a50ed393d32e
---
Tutte le persone con cui sei in contatto, dalla più vicina in poi, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altre email promozionali non aggiungono nessuno finché non rispondi. Le trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona all’elenco. Campi, tag e importazione funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla relativa organizzazione, non a una persona, anche se le scrivi.

## La pagina di una persona

Inizia con foto, nome, ruolo, organizzazione e luogo della persona, più una riga su come siete in contatto ("Vi sentite ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più lontani nel tempo viene mostrata una data. Passaci sopra con il mouse per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un numero o un indirizzo per chiamare o scrivere, oppure **Copia**. Qui trovi anche **Compleanno**, con l’indicazione della fonte (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che ruolo ha per te, se è un contatto di Lavoro o Personale e se fa parte della tua Fleet di famiglia o della tua Fleet, con **Vedi in Fleet**.
- **Anche su**: gli altri canali su cui parli con questa persona. **Slack** apre il profilo su Slack o la conversazione più recente che avete avuto lì.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse reciproche, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un indirizzo email di lavoro con il suo indirizzo personale in CC. Succede anche quando una persona con cui chatti prenota una chiamata usando il link che le hai inviato e la sua azienda o il suo cognome corrispondono.

Se vedi **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, usa **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

Poche righe all’inizio della pagina di una persona, che riassumono decisioni, richieste, piani e promesse, indicando tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla prima ogni riga. Di solito una volta al giorno, oppure entro poche ore se cambia qualcosa che riguarda quella persona, per esempio una nuova scadenza o una richiesta ritirata.

Le informazioni vaghe non vengono incluse. Se non c’è nulla di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raggruppati sotto un’unica data, con il relativo conteggio, e si aprono insieme.

**Modifica** il riepilogo per esprimerti a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** per ripristinare il testo generato.

La preparazione delle riunioni usa il riepilogo, ma solo le righe relative al tipo di attività in questione, Lavoro o Personale. Il riepilogo resta sulla tua Machine e il tuo team non lo vede.

## Cronologia

Ogni pagina di persona e organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi di Zoom, conversazioni Intercom (con **Apri in Intercom**), chat su WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future compaiono in alto, sotto **In arrivo**, dalla più vicina alla più lontana. **Mostra tutti i prossimi** mostra le altre. Per ogni riunione sono indicate le persone presenti, ciascuna una sola volta. Se ci sono note o una trascrizione, trovi **Note** o **Trascrizione**: selezionale per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. Nella pagina di una persona, **Team**, sopra la Cronologia, mostra i contenuti condivisi dai colleghi, indicando chi li ha condivisi. **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Seleziona un messaggio per leggerlo. **Rispondi** in fondo apre una finestra di risposta direttamente lì. La risposta a un’email viene inserita nella stessa conversazione, con i campi **A** e **Oggetto** già compilati. La risposta a una chat viene inviata nella stessa conversazione su LinkedIn, WhatsApp, Slack e così via. Sui messaggi che hai inviato tu, l’opzione è **Ricontatta**.

Scrivi la risposta nel campo oppure seleziona **Crea una bozza per me** per generarne una da modificare. Il messaggio non viene inviato finché non selezioni **Invia ora** o **Invia più tardi**. Compare in Attività come qualsiasi altro messaggio inviato. Se non può essere inviato, resta in un’attività da cui puoi spedirlo.

**Rispondi** compare solo dove The Machine può inviare la risposta. Non è disponibile per riunioni, notifiche o messaggi condivisi dai colleghi.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al loro tipo, indicato nella pagina. Ha la precedenza il tipo che hai scelto tu (**Modifica**). Altrimenti, le persone della tua famiglia e i tuoi amici, così come i familiari e gli amici per te (come tua moglie o tuo padre), sono considerati Personali, a prescindere dall’indirizzo da cui ti scrivono. Il tuo team non vede i contatti Personali.

## Aggiungere una persona

Seleziona **Nuova persona** in cima alla sezione Persone oppure **+** nella barra superiore sul telefono. Inserisci un nome e, se li conosci, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella scheda. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il primo messaggio verrà associato alla sua scheda.

## Modificare una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, ruolo, organizzazione, luogo, LinkedIn, numeri di telefono e indirizzi email, il rapporto con te e il tipo Lavoro o Personale. Il campo **Note** serve per ricordare quello che vuoi; le note restano anche dopo aver unito due schede. **Salva** conserva le modifiche, mentre **Annulla** lascia tutto com’era.

Le modifiche restano anche quando i dettagli vengono cercati di nuovo, e dopo aver usato **Unisci** o **Annulla**. Svuota un campo per usare di nuovo il valore trovato automaticamente. Se svuoti il nome, verrà ripristinato quello presente nei messaggi.

Per cambiare la foto, selezionala e scegli **Carica un’immagine**, una foto trovata per quella persona oppure **Rimuovi foto**. La foto resta sulla tua Machine.

## Unire due persone

Quando due schede potrebbero appartenere alla stessa persona, nella pagina compare una domanda; in cima alla sezione Persone viene indicato il numero di possibili duplicati. **Rivedi** le apre sotto **Stessa persona?**. **Unisci** le schede e tutti i relativi messaggi, note, ruoli e progetti. **Non è la stessa** le lascia separate in modo definitivo. La scelta viene mostrata per un momento sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da esaminare.

Una persona con un indirizzo che assomiglia soltanto a uno che conosci, come acme-corp.example rispetto a acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il solo nome non basta mai per unire due persone con domini diversi, perché chiunque può inserirlo. Due indirizzi con domini diversi vengono proposti solo se c’è un altro collegamento, per esempio le stesse persone o un progetto di piccole dimensioni. Se corrisponde solo il nome («Sam» e «Sam Lee»), serve un’altra corrispondenza: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome ma un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in **Impostazioni**, in [I tuoi indirizzi](settings.md#your-addresses).

Quando tra domini diversi corrisponde solo il nome («Sam» e «Sam Lee»), le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome di una riunione creata da una chat, oppure se l’indirizzo appartiene a una persona che già conosci e solo la persona in chat dice che è il suo, ti verrà chiesto di confermare. The Machine non apre mai un link per verificarlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno in comune solo il nome non vengono associati automaticamente: vengono segnalati come coppia da esaminare.

**Unisci tutti** unisce in una volta tutte le coppie dell’elenco, tranne quelle contrassegnate con **Non è la stessa**. Seleziona subito **Annulla** per separarle di nuovo tutte.

Per unire due persone manualmente, apri una delle loro pagine, poi seleziona **⋯**, **Stessa persona di…** e scegli l’altra. Nella pagina della persona unita trovi il motivo sotto **Unita da**, con l’opzione **Annulla** per separarle di nuovo.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯ e seleziona **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine conosce su di lei verranno rimosse: la scheda, gli indirizzi, i dettagli cercati, i messaggi scambiati solo tra voi e le relative note.

Le attività che la riguardano restano, ma il suo nome viene rimosso. La persona non verrà aggiunta di nuovo, nemmeno tramite un’importazione o un’attività per i compleanni di Facebook che ne contiene il nome o l’indirizzo. L’operazione non si può annullare.

## Email respinte

Quando un’email inviata a una persona viene respinta, accanto al suo indirizzo compare **Respinto** con la data, e un suo altro indirizzo viene mostrato per primo. Le nuove bozze non vengono mai inviate a quell’indirizzo se ne è noto un altro. Se è l’unico indirizzo, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email risulta respinta quando il server di posta segnala che l’indirizzo non esiste, oppure dopo 3 tentativi non riusciti nell’arco di una settimana. L’avviso scompare quando la persona ti scrive di nuovo da quell’indirizzo o quando un’email viene inviata correttamente.

## Ruolo e foto

Alle persone con un indirizzo aziendale vengono associati un ruolo, una foto, un profilo LinkedIn e una città, cercati come i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il nome e il dominio aziendale. Per trovare una foto, Gravatar riceve l’hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Per disattivare questa funzione, vai in **Impostazioni**, nella sezione Sicurezza, e disattiva **Cerca i contatti di lavoro**.

Questo disattiva anche la [ricerca web prima della prima riunione](calendar.md#ready-for-your-meetings).

L’interruttore disattiva anche la lettura dei siti web prima della prima riunione e la ricerca web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Se la ricerca trova informazioni sulla persona, nella sua pagina compaiono anche la descrizione, il periodo dall’inizio del ruolo attuale e i due ruoli precedenti. Queste informazioni vengono usate anche nella preparazione delle riunioni, ma la descrizione viene inclusa solo se la persona non ha una biografia propria.

Le informazioni sulle persone si arricchiscono anche con i dati già letti: ruolo, telefono e fuso orario da Slack; biografia e luogo da X; titolo e foto da LinkedIn; ruoli da Contatti Google e Salesflare; foto dei contatti da Salesflare, se salvate lì. Passa il mouse sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram vengono aggiunte tramite la sincronizzazione di WhatsApp e la connessione alle chat di Telegram: fino a 50 al giorno per ciascun servizio, solo per le persone già presenti nel tuo Graph. Non viene inviato loro nulla. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona che non ne ha ancora una, quando la salvi ([Routine](routines.md)). Tutto resta sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto di lavoro viene condivisa insieme alla scheda della persona. Le foto da Contatti Google, WhatsApp, Telegram o Facebook, così come le foto che hai modificato o rimosso, non vengono mai condivise.

## Informazioni su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre associati a te e mai a una persona del tuo Graph. Se cerchi te o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**. Le tue informazioni vengono escluse dalle importazioni.

La sezione Su di te mostra i tuoi indirizzi e la relativa fonte. Per modificarli, vai in **Impostazioni**, nella sezione Account. Per inviare i tuoi dati di contatto a un collega o a un amico, seleziona **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il rapporto con te

I ruoli che la tua Machine rileva nei tuoi messaggi compaiono nella pagina della persona, sotto **Per te**, con solo le parole che indicano il ruolo, come un titolo. Non basta che qualcuno dica di essere il tuo commercialista o cliente: servono anche informazioni da parte tua, per esempio messaggi o riunioni con quella persona. Non devi confermare nulla. Se un dato è sbagliato, puoi correggerlo con **Modifica** nella pagina o con **⋯** sulla relativa riga in **Modifiche recenti**. La tua Machine impara dalle modifiche.

## Cosa sa su una persona

Le informazioni su una persona si trovano nella sua pagina, sotto **Informazioni note**; Apprendimento conserva quelle generali. Seleziona **Aggiungi** per aggiungere un’informazione con parole tue. Ogni informazione ha un menu:

- **Modifica** per cambiarla direttamente.
- **Non riguarda** la persona per renderla di nuovo un’informazione generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** per eliminarla ovunque.

## Modifiche recenti

**Modifiche recenti**, la sezione chiusa appena sopra la cronologia di una persona, organizzazione o progetto, elenca le informazioni modificate o apprese dalla tua Machine: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o uno spostamento di progetto. Ogni riga mostra la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, usa **⋯** per correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone. In cima all’elenco compare anche **4 persone aggiornate oggi**, con i relativi nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività**, nel menu **⋯** di una persona, organizzazione o progetto, crea un’attività che la riguarda.
