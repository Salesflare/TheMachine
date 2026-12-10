---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: e85f06a458922f53
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, in base ai tuoi messaggi e alle riunioni. Newsletter, ricevute e altre email promozionali non aggiungono nessuno finché non rispondi. Si trovano sotto Mittenti nascosti, in fondo all’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla relativa organizzazione, non a una persona, anche se le scrivi.

## Pagina di una persona

In alto trovi la foto, il nome, il ruolo, l’organizzazione e la località, oltre a una riga che riassume i vostri contatti ("Vi sentite ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più vecchi viene mostrata una data. Passaci sopra il mouse per vedere la data esatta. Sotto trovi:

- **Contatto**: i numeri di telefono e gli indirizzi email. Tocca un dato per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: il suo ruolo per te, se è un contatto di lavoro o personale e la tua Fleet di famiglia o Fleet di lavoro, con **Vedi in Fleet**.
- **Anche su**: gli altri servizi in cui vi sentite. **Slack** apre il suo profilo su Slack o la vostra conversazione più recente su Slack.
- **Persone** e **Progetti** a cui partecipa, **In sospeso tra voi** (le promesse reciproche, con **Segna come completato** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che si tratta della stessa persona, per esempio un indirizzo email di lavoro che la mette in copia usando il suo indirizzo personale. Lo stesso vale se una persona con cui chatti prenota una chiamata dal link che le hai inviato e l’azienda o il cognome corrispondono.

Se la pagina mostra **Impossibile caricare la pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, usa **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe che riportano decisioni, richieste, piani o promesse, con il nome di tutti i partecipanti. The Machine le aggiorna quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno; entro poche ore se cambia qualcosa che la riguarda, per esempio una nuova scadenza o una richiesta ritirata.

Le informazioni vaghe non vengono incluse. Se non c’è nulla di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raggruppati sotto una sola data, con il numero di messaggi, e si aprono insieme.

Usa **Modifica** per riscriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** ripristina la versione di The Machine.

Le preparazioni per le riunioni usano questo riepilogo, ma solo le righe relative a quella specifica attività, di lavoro o personale. Rimane sulla tua Machine; il tuo team non la vede.

## Cronologia

Ogni pagina di una persona o organizzazione ha una cronologia, dalla più recente alla più vecchia: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat su WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi precedenti.

Le riunioni future compaiono in cima, sotto **In arrivo**, dalla più vicina in poi. **Mostra tutti i prossimi** mostra le altre. Per ogni riunione trovi chi ha partecipato, una sola volta per persona. Se sono disponibili note o una trascrizione, trovi **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la cronologia mostra i contenuti condivisi dai colleghi, indicando chi li ha condivisi; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come conversazione, dalla cronologia, dalla ricerca o dalla Posta in arrivo, con il campo di testo in fondo. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e così via. Un’email a cui puoi rispondere si apre nella conversazione, con l’ultimo messaggio aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

Una conversazione email mostra l’oggetto in grande in alto e ogni messaggio in una scheda, con il più recente in cima allo schermo. I messaggi più vecchi sono compressi in una riga: toccane uno per aprirlo. I messaggi non letti restano aperti. Nelle conversazioni lunghe vengono mostrati il primo e l’ultimo messaggio; fai clic su **messaggi precedenti** per vedere gli altri. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati compaiono in schede da aprire o scaricare.

Tocca la parte superiore di una chat o di un’email, come su WhatsApp, per aprire **Info sulla conversazione**: con chi stai parlando, il suo numero o indirizzo e il canale, **Profilo** e **Nuova attività**. Sotto trovi le attività (usa **Mostra completate** per quelle concluse), le foto, i file e i link contenuti nei messaggi, le persone e tutte le organizzazioni associate dal Graph, con i relativi domini.

Ogni persona si apre nella propria pagina. Indietro ti riporta alle Info sulla conversazione da cui eri partito, poi alla conversazione. Anche facendo clic sul nome del mittente in una conversazione email si apre la sua pagina. Le persone che il Graph non conosce ancora sono mostrate senza link.

In una conversazione di gruppo, in un canale o in un’email inviata a più persone, in alto compare il gruppo con il suo nome, per esempio #nome per un canale Slack, non il nome o la foto dell’ultima persona che ha scritto. Un gruppo Telegram mostra la propria foto. Nelle info trovi prima tutte le persone che hanno scritto nel gruppo, dalla più recente, poi gli altri membri di WhatsApp, Telegram o Slack, in ordine alfabetico. Ogni messaggio mostra la foto del mittente o le sue iniziali.

Nella Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Su uno schermo largo, l’elenco resta a sinistra e la conversazione si apre accanto; usa Su e Giù per spostarti tra le conversazioni.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona e l’icona dell’app, il suo nome e l’app sotto. La conversazione occupa lo schermo, con i messaggi più recenti in fondo; scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Sul telefono, un messaggio si apre a schermo intero. Tocca la freccia indietro in alto a sinistra oppure usa il tasto Indietro del telefono per tornare all’elenco da cui eri partito.

Una risposta email ha l’aspetto di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere, con il cursore già nel campo di testo. L’icona prima dei nomi permette di passare da un’opzione all’altra. Scegli **Da** se hai più di un indirizzo. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo o la × per rimuoverlo. La tua firma e l’email citata, accessibili da **•••**, compaiono sotto il testo.

La freccia indietro torna alla conversazione e salva il testo scritto come bozza in fondo. Per eliminarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo WhatsApp o in cima a una risposta email. Sul telefono, la fotocamera accanto scatta una foto; in una chat si sposta mentre scrivi. Puoi inviare file su WhatsApp e via email; le altre chat permettono di inviare solo testo. Ogni file appare sopra il campo, con una × per rimuoverlo. WhatsApp consente un file per messaggio e il testo che scrivi viene aggiunto sotto. Un’email può contenere fino a cinque file.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Verrà inviata come nuova email, non nella conversazione originale, con l’email e i relativi allegati sotto il testo. Rimuovi un allegato con la sua ×.

Premi la stellina (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviato nulla finché non premi il pulsante di invio. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e così via) e **Invia più tardi**. Anche per un messaggio a cui non puoi rispondere, il menu contiene **Info sulla conversazione** e **Apri in**.

Se chiudi la finestra senza inviare, il testo viene salvato per la prossima volta. In Attività compare come qualsiasi altro messaggio che invii. Se non può essere inviato, resta in un’attività, da cui puoi spedirlo.

**Rispondi** compare solo quando The Machine può inviare una risposta. Riunioni, notifiche e messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al loro tipo, indicato nella pagina. La scelta che fai tu (**Modifica**) ha la precedenza. In caso contrario, i membri della tua Fleet di famiglia e i tuoi amici, così come familiari o amici per te (una moglie, un padre), vengono considerati contatti personali, qualunque indirizzo usino per scriverti. Il tuo team non vede i contatti personali.

## Aggiungere una persona

Usa **Nuova persona** in cima alla sezione Persone oppure **+** nella barra superiore del telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella pagina. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il primo messaggio verrà associato a quella persona.

## Modificare una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, ruolo, organizzazione, località, profilo LinkedIn, numeri di telefono e indirizzi email, il suo ruolo per te e se è un contatto di lavoro o personale. Il campo **Note** serve per annotare ciò che vuoi ricordare; le note restano anche dopo un’unione. **Salva** applica le modifiche; **Annulla** le annulla.

Le modifiche restano anche quando i suoi dati vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello usato nei suoi messaggi.

Per cambiare la foto, fai clic su di essa: scegli **Carica un’immagine**, una foto trovata per quella persona o **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e usa il cursore, la rotellina del mouse o un gesto di pizzico per ingrandirla o rimpicciolirla finché non entra tutta nel cerchio. Le foto grandi scattate con il telefono vengono ridimensionate e ruotate nel verso giusto. **Salva** aggiorna subito la foto ovunque. Rimane sulla tua Machine.

## Unire due persone

Se due persone potrebbero essere la stessa, nella loro pagina ti viene chiesto se si tratta della stessa persona e in cima alla sezione Persone viene indicato il numero di possibili duplicati. **Rivedi** mostra le persone sotto **Stessa persona?**. **Unisci** le unisce, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate definitivamente. La risposta viene mostrata per qualche istante sulla coppia, poi la coppia scompare dall’elenco. L’elenco sparisce quando non restano domande.

Una persona con un indirizzo che assomiglia soltanto a uno che conosci, per esempio acme-corp.example invece di acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il solo nome non basta mai per associare due domini, perché chiunque può scrivere un nome: due indirizzi di domini diversi vengono proposti per l’unione solo se c’è un altro elemento in comune, come le stesse persone o un piccolo progetto. Per associare un nome proprio da solo ("Sam" e "Sam Lee") serve un elemento in più: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Non viene mai proposta una persona che usa il tuo stesso nome con un indirizzo che non è tuo. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Quando tra domini diversi corrisponde solo il nome proprio, come "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome proprio e la riunione è stata creata da una chat, oppure se l’indirizzo appartiene a una persona che già conoscevi e solo l’altra persona in chat dice che le appartiene, ti viene chiesta conferma. The Machine non apre mai un link per verificarlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno in comune solo un nome non vengono associati automaticamente: vengono mostrati come una domanda.

**Unisci tutti** unisce in una volta sola tutte le coppie nell’elenco, tranne quelle contrassegnate con **Non è la stessa**. Seleziona **Annulla** subito dopo per separarle di nuovo.

Per unire due persone manualmente, aprine una, poi seleziona **⋯**, **Stessa persona di…** e scegli l’altra. Nella pagina di una persona unita trovi il motivo sotto **Unite da**, con **Annulla** per separarle di nuovo.

## Eliminare una persona definitivamente

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e le informazioni che la tua Machine conosce su di lei vengono rimosse: il suo profilo, gli indirizzi, i dettagli cercati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, nemmeno tramite un’importazione o un’attività sui compleanni Facebook con il suo nome o indirizzo. L’operazione non si può annullare.

## Email non recapitate

Quando un’email inviata a una persona non viene recapitata, il suo indirizzo viene contrassegnato con **Non recapitata** e la data. Se ha un altro indirizzo, questo viene mostrato per primo. Le nuove bozze non vengono mai inviate all’indirizzo non recapitato se ne è noto un altro. Se è l’unico, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email viene considerata non recapitata quando il server di posta dice che l’indirizzo non esiste o dopo 3 errori temporanei nell’arco di una settimana. L’avviso scompare quando la persona ti scrive di nuovo da quell’indirizzo o quando un’email viene recapitata correttamente.

## Ruolo e foto

Per le persone con un indirizzo aziendale vengono cercati ruolo, foto, profilo LinkedIn e città, come per i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca invia solo il nome della persona e il dominio aziendale. Per la foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Per disattivare la ricerca, vai in **Impostazioni**, alla sezione Sicurezza, e disattiva **Cerca i contatti di lavoro**.

In questo modo disattivi anche la [ricerca sul web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione dei siti web prima della prima riunione e la ricerca sul web (vedi [Preparati alle riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova informazioni sulla persona, nella sua pagina compaiono anche la descrizione, da quando ricopre il ruolo attuale e i due ruoli precedenti. Le preparazioni le includono, ma mostrano la descrizione solo se la persona non ha una biografia.

Le informazioni sui tuoi contatti si arricchiscono anche con quelle già disponibili: ruolo, telefono e fuso orario da Slack, biografia e località da X, titolo professionale e foto da LinkedIn, ruoli da Contatti Google e Salesflare e, se Salesflare ne conserva una, la foto del contatto. Passa il mouse sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram arrivano dalla sincronizzazione di WhatsApp e dalla connessione alle chat di Telegram: fino a 50 al giorno per ciascun servizio, solo per le persone già presenti nel tuo Graph. Non viene inviato loro nulla. Un’importazione dei compleanni Facebook aggiunge la foto profilo di una persona che non ne ha una quando la salvi ([Routine](routines.md)). Tutto resta sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, insieme al profilo condiviso di una persona viene inviata una piccola copia della sua foto di lavoro. Le foto da Contatti Google, WhatsApp, Telegram o Facebook e quelle che hai modificato o rimosso non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, inclusi gli alias, appartengono sempre a te e non a una persona nel tuo Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**; durante un’importazione, la tua riga viene ignorata.

La sezione Su di te mostra i tuoi indirizzi e la relativa fonte. Per modificarli, vai in **Impostazioni**, alla sezione Account. Per inviare i tuoi dati di contatto a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il suo ruolo per te

I ruoli che la tua Machine rileva nei messaggi vengono mostrati nella pagina della persona sotto **Per te**, con solo le parole che indicano il ruolo, come un titolo. Non basta che qualcuno dica di essere il tuo commercialista o cliente: serve anche una conferma da parte tua, per esempio nei tuoi messaggi o nelle vostre riunioni. Non aspetta che tu lo confermi. Se il ruolo è sbagliato, correggilo con **Modifica** nella pagina della persona o con **⋯** sulla relativa riga in **Modifiche recenti**. Impara dalle tue modifiche.

## Cosa sa su una persona

Le informazioni su una persona si trovano nella sua pagina, sotto **Informazioni note**; Apprendimento contiene quelle generali. Usa **Aggiungi** per aggiungere un’informazione con parole tue. Ogni informazione ha un menu:

- **Modifica** la modifica direttamente.
- **Non riguarda** la persona: la riporta tra le informazioni generali, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, raccolte subito sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o imparato: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o un cambiamento di progetto. Ogni riga indica la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, usa **⋯** per correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone; in cima all’elenco, **4 persone aggiornate oggi** ne mostra i nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda.
