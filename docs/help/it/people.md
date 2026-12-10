---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 396d8f1f0ae73f3f
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, in base ai messaggi e alle riunioni. Newsletter, ricevute e altri invii non aggiungono nessuno finché non rispondi. Si trovano in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge qualcuno all’elenco. Campi, tag e importazione funzionano allo stesso modo in tutti e tre gli elenchi, e ognuno ha i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla relativa organizzazione, non a una persona, anche dopo che le hai scritto.

## La pagina di una persona

In alto trovi la foto, il nome, il ruolo, l’organizzazione e la località della persona, oltre a una riga che indica come siete in contatto ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per quelli più lontani viene mostrata una data. Passaci sopra per vedere la data esatta. Più sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un numero o un indirizzo per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Google Contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che ruolo ha per te, se è un contatto di lavoro o personale e se fa parte della tua Fleet o della tua Fleet di famiglia, con **Vedi in Fleet**.
- **Anche su**: gli altri canali in cui parli con questa persona. **Slack** apre il profilo su Slack o la conversazione più recente con lei.
- Le **Persone** e i **Progetti** di cui fa parte, gli elementi **In sospeso tra voi** (promesse da entrambe le parti, con **Segna come fatto** e **Lascia perdere**) e la **Cronologia**.

Gli indirizzi e le chat di una persona vengono uniti automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un’email di lavoro con il suo indirizzo personale in Cc. Oppure quando qualcuno con cui chatti prenota una chiamata dal link che gli hai inviato nella chat e la sua azienda o il suo cognome corrisponde.

Se la pagina mostra **Impossibile caricare questa pagina.**, tocca **Riprova**. Se continua a comparire, usa **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe con decisioni, richieste, piani o promesse, con i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e verifica ogni riga prima di mostrarla. Di solito una volta al giorno, oppure entro poche ore se cambia qualcosa che riguarda quella persona, come una nuova scadenza o una richiesta ritirata.

Le righe vaghe vengono escluse. Se non c’è nulla di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno condividono una data con il numero di messaggi e si aprono insieme.

Usa **Modifica** per riscriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito** con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** ripristina il riepilogo scritto da The Machine.

La preparazione delle riunioni usa questo riepilogo, ma solo le righe relative a quel to-do, di lavoro o personale. Resta sulla tua Machine e il team non lo vede.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi di Zoom, conversazioni di Intercom (con **Apri in Intercom**), chat di WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti dei progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future sono in cima, sotto **In arrivo**, dalla più vicina in poi. **Mostra tutti i prossimi** mostra le altre. Una riunione mostra chi vi ha partecipato, ogni persona una sola volta. Se ci sono note o una trascrizione, trovi **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la Cronologia aggiunge i contenuti condivisi dai colleghi, indicando chi li ha condivisi; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre nella chat stessa, dalla cronologia, dalla ricerca, dalla Posta in arrivo o da un’attività. In fondo trovi il campo di testo. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e simili.

Un’email a cui puoi rispondere si apre nella relativa conversazione, con l’ultimo messaggio aperto. Sotto trovi **Rispondi**, **Rispondi a tutti** e **Inoltra**. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

In una conversazione email, l’oggetto appare grande in alto e ogni messaggio è visualizzato come una scheda, con il più recente in cima alla schermata. I messaggi meno recenti sono ridotti a una riga: toccala per aprirli. I messaggi non letti restano aperti. Nelle conversazioni lunghe vengono mostrati il primo e l’ultimo messaggio; fai clic su **messaggi precedenti** per vedere gli altri. Tocca **a …** sotto il mittente per visualizzare Da, A, Cc e la data. Gli allegati appaiono come schede da aprire o scaricare.

Tocca la parte superiore di una chat o di un’email, come in WhatsApp, per aprire **Info sulla conversazione**: con chi stai parlando, il numero o l’indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività relative (**Mostra completate** per quelle concluse), le foto, i file e i link condivisi nei messaggi, le persone e tutte le organizzazioni che il Graph associa a queste persone, con i relativi domini.

Ogni elemento apre la propria pagina. Indietro ti riporta a Info sulla conversazione, nel punto in cui eri, e poi alla conversazione. Puoi aprire una persona anche facendo clic sul suo nome in una conversazione email. Le persone che il Graph non conosce ancora appaiono senza link.

Una conversazione di gruppo, un canale o un’email inviata a più persone mostra in alto il gruppo, con il suo nome (un canale Slack appare come #nome), non il nome o la foto di chi ha scritto per ultimo. Un gruppo Telegram mostra la propria foto. Nelle informazioni sono elencate, dalla più recente in poi, le persone che hanno scritto nel gruppo, seguite dagli altri membri di WhatsApp, Telegram o Slack, in ordine alfabetico. Ogni messaggio mostra la foto del mittente o le sue iniziali.

Nella Posta in arrivo, fai clic o tocca una riga, oppure premi Invio per aprirla nello stesso modo. Su uno schermo grande, l’elenco resta a sinistra e la conversazione si apre accanto. Con i tasti Su e Giù puoi spostarti tra le conversazioni. Anche una conversazione a cui non puoi rispondere da qui si apre per essere letta, con una riga in fondo che spiega il motivo: per esempio, un tuo post in un canale Slack, perché da qui puoi rispondere solo a una persona.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e, sotto, il nome dell’app. La conversazione occupa lo schermo, con i messaggi più recenti in fondo. Scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in fondo. Premi Invio o il pulsante rotondo di invio per spedire il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Sul telefono, ogni messaggio si apre in una schermata dedicata. Tocca la freccia indietro in alto a sinistra o usa il comando Indietro del telefono per tornare all’elenco, nel punto in cui eri.

Una risposta email ha l’aspetto di una risposta in Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere, con il cursore già nel testo. L’icona prima dei nomi permette di passare da un’opzione all’altra. Scegli **Da** se hai più indirizzi. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo oppure tocca × per rimuoverlo. La firma e l’email citata, sotto **•••**, vengono inserite dopo il testo.

La freccia indietro riporta alla conversazione e salva il testo scritto come bozza in fondo. Per eliminarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o in cima a una risposta email. Sul telefono, la fotocamera accanto alla graffetta scatta una foto; in una chat si sposta mentre scrivi. I file si possono inviare su WhatsApp e via email; le altre chat inviano solo testo. Ogni file appare sopra il campo, con una × per rimuoverlo. WhatsApp consente un file per messaggio, e il testo che scrivi viene inserito sotto il file. Un’email può contenere fino a cinque file.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Verrà inviata come nuova email, non nella conversazione originale, con l’email e i relativi allegati sotto il testo. Rimuovi un allegato con la relativa ×.

Premi l’icona scintilla (**Crea una bozza per me**) per generare una bozza che puoi modificare. Non viene inviato nulla finché non premi il pulsante di invio. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** per aprire l’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Anche un messaggio a cui non puoi rispondere ha le opzioni **Info sulla conversazione** e **Apri in**.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Compare in Attività come qualsiasi messaggio inviato. Se non è possibile inviarlo, resta in un’attività così puoi spedirlo da lì.

**Rispondi** appare solo quando The Machine può inviare la risposta. Le riunioni, le notifiche e i messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al Tipo indicato nella loro pagina. Se scegli tu il tipo con **Modifica**, la tua scelta ha la precedenza. Altrimenti, i familiari e gli amici tuoi, e i familiari o gli amici per te (come una moglie o un padre), vengono considerati personali, qualunque sia l’indirizzo da cui scrivono. Il team non vede mai i contatti personali.

## Aggiungere una persona

Usa **Nuova persona** in cima alla sezione Persone oppure **+** nella barra superiore sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire la sua pagina. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il primo messaggio che ricevi viene associato alla sua pagina.

## Modificare una persona

**Modifica**, in cima alla sua pagina, permette di cambiare nome, ruolo, organizzazione, località, LinkedIn, numeri di telefono e indirizzi email, il rapporto con te e la categoria Lavoro o Personale. Il campo **Note** serve per annotare ciò che vuoi ricordare; le note restano anche dopo un’unione. **Salva** applica le modifiche, mentre **Annulla** le annulla.

Le tue modifiche vengono mantenute anche quando i dettagli vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello presente nei messaggi.

Per cambiare la foto, fai clic su di essa e scegli **Carica un’immagine**, seleziona una foto trovata per la persona oppure **Rimuovi foto**. Prima di salvare, ritaglia la foto: trascinala per spostarla nel cerchio e usa il cursore, la rotellina del mouse o un gesto di avvicinamento per ridimensionarla finché non entra tutta nell’inquadratura. Le foto grandi scattate con il telefono vengono ridotte e ruotate nel verso giusto. **Salva** aggiorna subito la foto ovunque. Resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la loro pagina ti chiede se si tratta della stessa persona e in cima alla sezione Persone indica il numero di possibili duplicati. **Rivedi** le mostra sotto **Stessa persona?**. **Unisci** le unisce, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate in modo definitivo. La tua scelta viene mostrata per un momento nella coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da verificare.

Una persona con un indirizzo che assomiglia soltanto a uno che conosci, come acme-corp.example rispetto a acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per unire due persone con domini diversi, perché chiunque può scrivere un nome: due indirizzi su domini diversi vengono proposti solo se c’è un altro collegamento, come le stesse persone o un progetto di dimensioni ridotte. Per un nome di battesimo soltanto ("Sam" e "Sam Lee") serve un riscontro in più: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome con un indirizzo che non è tuo non viene mai proposta per l’unione. Aggiungi invece gli altri tuoi indirizzi in **Impostazioni**, alla voce [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome di battesimo su domini diversi, come "Sam" e "Sam Lee", l’unione viene proposta solo se il numero di telefono o il profilo LinkedIn è lo stesso.

Se corrisponde solo il nome di battesimo di una persona incontrata in una riunione organizzata da una chat, oppure se l’indirizzo appartiene a qualcuno che già conoscevi e solo la persona nella chat dice che è suo, ti verrà chiesto di confermare. The Machine non apre link per verificare.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai unito alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno in comune solo un nome non vengono uniti automaticamente: vengono proposti come coppia da verificare.

**Unisci tutti** unisce in una volta tutte le coppie nell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. Se usi subito **Annulla**, le separa di nuovo tutte.

Per unire due persone manualmente, apri la pagina di una delle due, poi scegli **⋯**, **Stessa persona di…** e seleziona l’altra. La pagina della persona risultante indica il motivo dell’unione sotto **Unita da**, con l’opzione **Annulla** per separarle di nuovo.

## Eliminare una persona definitivamente

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e le informazioni che la tua Machine conosce su di lei vengono rimosse: la scheda, gli indirizzi, i dettagli trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, nemmeno tramite un’importazione o un’attività sui compleanni di Facebook che contiene il suo nome o indirizzo. L’operazione non può essere annullata.

## Email respinte

Quando un’email inviata a una persona viene respinta, il suo indirizzo mostra **Respinta** con la data e un altro suo indirizzo viene portato in cima all’elenco. Se è noto un altro indirizzo, le nuove bozze non vengono mai inviate a quello respinto. Se è l’unico, un avviso compare nella schermata di invio, ma puoi comunque inviare l’email.

Un’email risulta respinta quando il server di posta segnala che l’indirizzo non esiste o dopo 3 errori temporanei nell’arco di una settimana. L’indicazione scompare quando la persona scrive di nuovo da quell’indirizzo o quando un’email viene consegnata correttamente.

## Ruolo e foto

Per le persone con un indirizzo aziendale vengono cercati il ruolo, la foto, il profilo LinkedIn e la città, come per i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il nome e il dominio aziendale. Per cercare una foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa opzione in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

Così facendo, disattivi anche la [ricerca web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione dei siti web prima della prima riunione e la ricerca web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Se la ricerca trova la persona, la sua pagina mostra anche la descrizione personale, da quando ricopre il ruolo attuale e i due ruoli precedenti. Anche la preparazione delle riunioni include queste informazioni, ma la descrizione personale solo se la persona non ne ha una propria.

I tuoi contatti si arricchiscono con le informazioni già disponibili: ruolo, telefono e fuso orario da Slack, descrizione e località da X, titolo e foto da LinkedIn, ruoli dai contatti Google e da Salesflare e, da Salesflare, la foto del contatto se è salvata lì. Passa il puntatore sulla riga sotto il nome per vedere da dove proviene l’informazione.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram vengono sincronizzate tramite la sincronizzazione di WhatsApp e la connessione alle chat di Telegram: fino a 50 al giorno per ciascuna app, solo per le persone già presenti nel tuo Graph. Non viene inviato loro nulla. Quando salvi un’importazione dei compleanni di Facebook, viene aggiunta la foto del profilo di una persona che non ne ha una ([Routine](routines.md)). Tutto resta sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia di una foto di lavoro viene inclusa nel profilo condiviso della persona. Le foto dai contatti Google, WhatsApp, Telegram o Facebook e quelle che hai modificato o rimosso non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non vengono mai considerati persone nel tuo Graph. Se cerchi te o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**; inoltre, un’importazione ignora la tua riga.

La sezione Su di te elenca i tuoi indirizzi e la relativa origine. Puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare i tuoi dati di contatto a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il rapporto che ha con te

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona sotto **Per te**, con solo le parole che indicano il ruolo, come un titolo. Dire di essere il tuo commercialista o cliente non basta: serve anche una conferma da parte tua, per esempio nei tuoi messaggi o nelle riunioni con quella persona. Non devi confermare nulla. Se un dato non è corretto, puoi correggerlo con **Modifica** nella sua pagina o con **⋯** sulla relativa riga in **Modifiche recenti**. La Machine impara dalle tue modifiche.

## Cosa sa di una persona

Le informazioni su una persona si trovano nella sua pagina, sotto **Informazioni note**; la sezione Apprendimento contiene quelle generali. Usa **Aggiungi** per inserire altre informazioni con parole tue. Ogni informazione ha un menu:

- **Modifica** permette di modificarla direttamente.
- **Non riguarda** la persona la riporta tra le informazioni generali, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, compattate appena sopra la cronologia di una persona, un’organizzazione o un progetto, elenca ciò che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro di una persona, il rapporto tra due persone, un’informazione o un aggiornamento del progetto. Ogni riga mostra la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga non è corretta, puoi correggerla dal menu **⋯**: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per ripristinare lo stato precedente del progetto. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone e da **4 persone aggiornate oggi** in cima all’elenco. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, un’organizzazione o un progetto crea un’attività che la riguarda.
