---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto, dalla loro pagina alla cronologia. Scopri come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2622d9fafc928b59
---
Tutte le persone con cui sei in contatto, dalla più vicina, in base ai tuoi messaggi e alle riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Le trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) è associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

## La pagina di una persona

In alto trovi la foto, il nome, il ruolo, l’organizzazione e la città, oltre a una riga su come siete in contatto ("Vi sentite ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti meno recenti viene mostrata una data. Passaci sopra con il mouse per vedere la data esatta. Sotto trovi:

- **Contatto**: i numeri di telefono e gli indirizzi email. Tocca un numero o un indirizzo per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno** e la relativa origine (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che ruolo ha nella tua vita, se è un contatto di Lavoro o Personale e a quale Fleet di famiglia o Fleet appartiene, con **Vedi in Fleet**.
- **Anche su**: gli altri posti in cui parli con questa persona. **Slack** la apre in Slack oppure apre la chat più recente che avete su Slack.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse da entrambe le parti, con **Segna come completata** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono collegati automaticamente quando è chiaro che si tratta della stessa persona, per esempio se un’email di lavoro viene messa in Cc al suo indirizzo personale. Oppure quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e l’azienda o il cognome corrispondono.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se continua a comparire, tocca **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe che riassumono decisioni, richieste, piani e promesse, con i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e verifica ogni riga. Di solito una volta al giorno; entro poche ore se cambia qualcosa che riguarda quella persona, per esempio una nuova scadenza o una richiesta ritirata.

Le righe vaghe vengono escluse: se non c’è niente di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raggruppati sotto un’unica data con il relativo conteggio e si aprono insieme.

Tocca **Modifica** per riscriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito** con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** ripristina la versione di The Machine.

La preparazione delle riunioni usa questo riepilogo, ma solo le righe pertinenti alla categoria dell’attività, Lavoro o Personale. Rimane sulla tua Machine: il team non la vede.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi di Zoom, conversazioni di Intercom (con **Apri in Intercom**), chat di WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future sono in cima, nella sezione **In arrivo**, dalla più vicina alla più lontana. **Mostra tutti i prossimi** mostra le altre. Per ogni riunione vengono indicate le persone presenti, ciascuna una sola volta. Le riunioni con note o trascrizione sono contrassegnate da **Note** o **Trascrizione**. Fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la Cronologia aggiunge i contenuti condivisi dalle altre persone del team e indica chi li ha condivisi. **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla Ricerca o dalla Posta in arrivo, con il campo di testo in basso. La risposta viene inviata nella stessa chat su LinkedIn, WhatsApp, Slack e simili. Un’email a cui puoi rispondere si apre nel relativo thread, con **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto il messaggio più recente. La risposta viene inserita nel thread, con **A** e **Oggetto** già compilati.

Un thread email lungo si apre mostrando in cima il messaggio più recente e, più sotto, il primo e l’ultimo messaggio. Fai clic su **messaggi precedenti** per vedere gli altri.

Tocca la parte superiore di una chat o di un’email, come in WhatsApp, per aprire **Info sulla conversazione**: con chi stai parlando, il numero o l’indirizzo e il canale, **Profilo** e **Nuova attività**. Sotto trovi le attività (**Mostra completate** per quelle concluse), le foto, i file e i link condivisi nei messaggi, le persone e tutte le organizzazioni associate dal Graph, con i relativi domini.

Ogni persona apre la propria pagina. Con Indietro torni a Info sulla conversazione, nello stesso punto, e poi alla conversazione. Puoi aprire una persona anche dal suo nome in un thread email. Le persone che il Graph non conosce ancora vengono mostrate senza link.

In una chat di gruppo, un canale o un’email inviata a più persone, in alto compare il gruppo con il suo nome, per esempio un canale Slack come #nome, non il nome o la foto di chi ha scritto per ultimo. In un gruppo Telegram compare la foto del gruppo. Nelle sue informazioni sono elencate tutte le persone che hanno scritto, dalla più recente, poi gli altri membri di WhatsApp, Telegram o Slack, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali di chi l’ha inviato.

Nella Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Su uno schermo largo l’elenco resta a sinistra e la conversazione si apre accanto. Usa Su e Giù per passare da una conversazione all’altra.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e, sotto, il nome dell’app. La conversazione occupa lo schermo, con il messaggio più recente in fondo. Scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per mandare il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Sul telefono, ogni messaggio si apre a schermo intero. Tocca la freccia indietro in alto a sinistra o usa il pulsante Indietro del telefono per tornare all’elenco, nello stesso punto.

La risposta a un’email ha l’aspetto di un’app di posta. In alto c’è l’oggetto, seguito dal thread, così puoi leggerlo. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** sotto il thread per scrivere. Usa la freccia accanto a **A** per aggiungere Cc e Ccn. Rimuovi una persona con × oppure aggiungi un indirizzo digitandolo. La firma viene inserita sotto il testo e l’email a cui rispondi viene citata sotto, come nelle app di posta. Premi **•••** per visualizzarla.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o nella barra degli strumenti di un’email. Sul telefono, tocca la fotocamera accanto alla graffetta per scattare una foto. In una chat la fotocamera lascia spazio mentre scrivi. I file si possono inviare su WhatsApp e via email; le altre chat permettono di inviare solo testo. Ogni file compare sopra il campo con una × per rimuoverlo. WhatsApp consente un file per messaggio, e il testo che scrivi viene inserito sotto. Le email consentono fino a cinque file.

Premi **Inoltra** sotto il thread di un’email per inviarla a un’altra persona. Verrà inviata come nuova email, non nel thread, con l’email e i relativi allegati sotto il tuo testo. Rimuovi un allegato con la relativa ×.

Premi il simbolo scintilla (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviato niente finché non premi il pulsante di invio. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** per aprire la conversazione nell’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Anche per i messaggi a cui non puoi rispondere trovi **Info sulla conversazione** e **Apri in**.

Se chiudi la finestra senza inviare il messaggio, il testo viene conservato per la prossima volta. Compare in Attività come qualsiasi messaggio inviato. Se non può essere inviato, resta in un’attività, da cui puoi spedirlo.

**Rispondi** compare solo quando The Machine può inviare la risposta. Riunioni, notifiche e messaggi condivisi dalle altre persone del team non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** mostrano le persone in base al tipo indicato nella loro pagina. La tua scelta (**Modifica**) ha la precedenza. Altrimenti, i membri della tua famiglia e le persone amiche, così come i familiari o gli amici per te (per esempio una moglie o un padre), sono considerati Personali, indipendentemente dall’indirizzo da cui scrivono. Il team non vede mai i contatti Personali.

## Aggiungere una persona

Tocca **Nuova persona** in cima a Persone oppure **+** nella barra superiore sul telefono. Inserisci un nome e, se li conosci, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire la sua pagina. **Aggiungi** crea la nuova pagina.

La persona che aggiungi rimane nell’elenco anche se non ci sono ancora messaggi. Il primo messaggio che riceve viene associato alla sua pagina.

## Modificare una persona

**Modifica**, in cima alla pagina, ti permette di cambiare nome, ruolo, organizzazione, città, profilo LinkedIn, numeri di telefono e indirizzi email, il ruolo che ha nella tua vita e la categoria Lavoro o Personale. Il campo **Note** serve per annotare ciò che vuoi ricordare; le note restano anche dopo aver unito due persone. **Salva** conserva le modifiche, mentre **Annulla** le scarta.

Le modifiche restano anche quando i dettagli vengono cercati di nuovo e dopo aver usato **Unisci** o **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se cancelli il nome, viene ripristinato quello usato nei suoi messaggi.

Per cambiare la foto, fai clic su di essa: puoi **Carica un’immagine**, sceglierne una trovata per quella persona oppure **Rimuovi foto**. La foto resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, nella loro pagina ti viene chiesto se si tratta della stessa persona e in cima a Persone compare il numero di possibili duplicati. **Rivedi** apre la schermata **Stessa persona?**. **Unisci** combina tutte le loro email, note, ruoli e progetti. **Non è la stessa** mantiene separate le persone. Per un po’ la tua risposta compare sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non rimane più niente da verificare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, per esempio acme-corp.example rispetto a acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il solo nome non basta mai per associare due persone che hanno domini diversi, perché chiunque può scrivere un nome. Due indirizzi con domini diversi vengono proposti solo se c’è un altro collegamento, per esempio le stesse persone o un piccolo progetto. Per associare un nome proprio soltanto ("Sam" e "Sam Lee") serve un elemento in più: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Non viene mai proposta una persona che usa il tuo stesso nome con un indirizzo che non è tuo. Aggiungi invece gli altri tuoi indirizzi in **Impostazioni**, nella sezione [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome proprio in domini diversi, come "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome proprio in una riunione fissata da una chat, oppure l’indirizzo appartiene a una persona che già conoscevi e solo la persona in chat dice che è il suo, ti viene chiesto di confermare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o quello di una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno solo il nome in comune non vengono associati automaticamente: vengono mostrati come domanda.

**Unisci tutti** unisce in una volta tutte le coppie nell’elenco, tranne quelle contrassegnate con **Non è la stessa**. Premi **Annulla** subito dopo per separarle di nuovo tutte.

Per unire due persone manualmente, apri la pagina di una, poi tocca **⋯**, **Stessa persona di…** e scegli l’altra. Nella pagina della persona unita trovi il motivo in **Unita da**, con **Annulla** per separarle di nuovo.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯, scegli **Elimina definitivamente…** e poi **Elimina**. La persona e tutte le informazioni che la tua Machine ha su di lei vengono rimosse: la sua scheda, gli indirizzi, i dettagli trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma senza il suo nome. Non verrà aggiunta di nuovo, neanche tramite un’importazione o un’attività dei compleanni di Facebook che contiene il suo nome o indirizzo. Non puoi annullare questa operazione.

## Email respinta

Quando un’email inviata a una persona viene respinta, il suo indirizzo viene contrassegnato come **Respinto** con la data. Se ha un altro indirizzo, questo viene mostrato per primo. Le nuove bozze non vengono mai inviate all’indirizzo respinto se ne è noto un altro. Se è l’unico indirizzo, il foglio di invio ti avvisa, ma puoi comunque inviare l’email.

Un indirizzo viene considerato respinto quando il server di posta segnala che non esiste o dopo 3 errori temporanei nell’arco di una settimana. La segnalazione scompare quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene consegnata.

## Ruolo e foto

Le persone con un indirizzo aziendale hanno un ruolo, una foto, un profilo LinkedIn e una città, cercati come i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il nome e il dominio aziendale. Per le foto, Gravatar riceve l’hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare la ricerca in **Impostazioni**, nella sezione Sicurezza, con **Cerca i contatti di lavoro**.

Così facendo si disattiva anche la [ricerca sul web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione dei siti web prima della prima riunione e la ricerca sul web (vedi [Preparati alle tue riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova informazioni sulla persona, nella sua pagina compaiono anche la descrizione personale, da quando ricopre il ruolo attuale e i due ruoli precedenti. Le usa anche la preparazione delle riunioni, ma la descrizione personale viene inclusa solo se la persona non ha una biografia propria.

Le tue Connessioni si arricchiscono con le informazioni già disponibili: ruolo, telefono e fuso orario da Slack; biografia e città da X; titolo professionale e foto da LinkedIn; ruoli dai contatti Google e da Salesflare; foto del contatto da Salesflare, se il servizio ne conserva una. Passa il mouse sulla riga sotto il nome per vedere da dove proviene l’informazione.

Outlook aggiunge le foto delle persone della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram vengono sincronizzate tramite la sincronizzazione di WhatsApp e la connessione alle chat di Telegram: fino a 50 al giorno per ciascun servizio, solo per le persone già presenti nel tuo Graph. Non viene inviato loro nulla. L’importazione dei compleanni di Facebook aggiunge la foto del profilo delle persone che non ne hanno una quando la salvi ([Routine](routines.md)). Tutto resta sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia della foto di lavoro viene condivisa insieme alla scheda della persona. Le foto da Contatti Google, WhatsApp, Telegram o Facebook, e quelle che hai modificato o rimosso, non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, si riferiscono sempre a te e mai a una persona del tuo Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**. Le importazioni saltano la riga che ti riguarda.

Su di te mostra i tuoi indirizzi e la loro origine. Puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare i tuoi contatti a una persona del team o a un’amica o un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Che ruolo ha nella tua vita

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona, sotto **Per te**, insieme alle sole parole che indicano il ruolo, come un titolo. Dire di essere il tuo commercialista o cliente non basta: serve anche una conferma da parte tua, per esempio nei messaggi o nelle riunioni che avete avuto. Non serve aspettare che tu confermi. Se qualcosa non è corretto, correggilo con **Modifica** nella sua pagina oppure con **⋯** sulla relativa riga in **Modifiche recenti**. The Machine impara dalle tue modifiche.

## Cosa sa su una persona

Le informazioni su una persona si trovano nella sua pagina, sotto **Informazioni note**; in Apprendimento trovi quelle generali. Tocca **Aggiungi** per aggiungere un’informazione con parole tue. Ogni informazione ha un menu:

- **Modifica** per modificarla direttamente.
- **Non riguarda** quella persona per riportarla tra le informazioni generali, in **Apprendimento**, **Fatti**.
- **Rimuovi** per eliminarla ovunque.

## Modifiche recenti

La sezione **Modifiche recenti**, espandibile appena sopra la cronologia di una persona, organizzazione o progetto, mostra ciò che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro, il legame tra due persone, un’informazione o un cambiamento di un progetto. Ogni riga riporta la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga non è corretta, usa **⋯** per correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** quella persona oppure **Annulla** per riportare un progetto allo stato precedente. Vengono mostrate tre righe. **Mostra altro** mostra le restanti.

Nell’elenco Persone, un puntino indica chi è stato aggiornato oggi dalla tua Machine; in cima all’elenco compare anche **4 persone aggiornate oggi** con i loro nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda.
