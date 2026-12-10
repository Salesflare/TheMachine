---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungerle, modificarle, unire o eliminare.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f1dbdf63ed6cd41e
---
Tutte le persone con cui sei in contatto, dalla più vicina in poi, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Le trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) è associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

## La pagina di una persona

Inizia con foto, nome, ruolo, organizzazione e luogo della persona, poi una riga su come siete in contatto ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più vecchi viene mostrata una data. Passaci sopra con il mouse per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca uno di essi per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Google Contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che rapporto hai con la persona, se è un contatto di Lavoro o Personale e a quale Fleet di famiglia o di lavoro appartiene, con **Vedi in Fleet**.
- **Anche su**: gli altri luoghi in cui parli con la persona. **Slack** apre il suo profilo su Slack oppure la conversazione più recente che avete lì.
- Le **Persone** e i **Progetti** di cui fa parte, le **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come fatto** e **Lascia perdere**) e la **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un’email di lavoro con il suo indirizzo personale in Cc. Succede anche quando una persona con cui chatti prenota una chiamata dal link che le hai inviato lì e la sua azienda o il suo cognome corrispondono.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se continua a comparire, tocca **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

Poche righe in cima alla pagina di una persona riassumono decisioni, domande, piani o promesse, indicando i nomi di tutte le persone coinvolte. The Machine le riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno, ma entro poche ore se cambia qualcosa che riguarda quella persona, per esempio una nuova scadenza o una richiesta ritirata.

Le informazioni vaghe vengono tralasciate. Se non c’è niente di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno condividono una data con il numero di messaggi e si aprono insieme.

**Modifica** il riepilogo per esprimerti a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** per farle scrivere di nuovo il riepilogo.

La preparazione alle riunioni usa il riepilogo, ma solo le righe relative a quell’attività, di Lavoro o Personale. Rimane sulla tua Machine; il tuo team non può vederla.

## Cronologia

Ogni pagina di persona e organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e cambiamenti dei progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future sono in cima, sotto **In arrivo**, dalla più vicina alla più lontana. **Mostra tutti i prossimi** mostra anche le altre. La riunione indica chi ha partecipato, una sola volta per persona. Se ha note o una trascrizione, mostra **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono private: Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la Cronologia aggiunge ciò che hanno condiviso i colleghi, indicando la fonte di ogni elemento; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla ricerca, dalla posta in arrivo o da un’attività, con il campo di testo in basso. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e così via.

Un’email a cui puoi rispondere si apre nella sua conversazione, con il messaggio più recente aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con **A** e **Oggetto** già compilati.

In una conversazione email, l’oggetto appare in grande in alto e ogni messaggio è mostrato come una scheda, con il più recente in cima allo schermo. I messaggi più vecchi sono ridotti a una riga: toccane uno per aprirlo. I messaggi non letti restano aperti. Nelle conversazioni lunghe vengono mostrati il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere il resto. Tocca **a …** sotto il mittente per visualizzare Da, A, Cc e la data. Gli allegati sono mostrati come schede da aprire o scaricare.

Tocca la parte superiore di una chat o di un’email, come in WhatsApp, per aprire **Info sulla conversazione**: con chi stai parlando, il suo numero o indirizzo e il canale, **Profilo** e **Nuova attività**. Sotto trovi le attività associate (**Mostra attività completate** per quelle concluse), le foto, i file e i link dei messaggi, le persone e tutte le organizzazioni associate a quelle persone in Graph, con i rispettivi domini.

Ogni elemento apre la propria pagina. Indietro ti riporta a Info sulla conversazione, nel punto in cui eri, e poi alla conversazione. Anche il nome del mittente in una conversazione email apre la sua pagina. Le persone che Graph non conosce ancora vengono mostrate senza link.

Un gruppo, un canale o un’email inviata a più persone mostra il gruppo in alto, con il suo nome (un canale Slack come #name), non il nome o la foto di chi ha scritto per ultimo. Un gruppo Telegram mostra la propria foto. Nelle sue info trovi prima, dalla più recente, tutte le persone che hanno scritto nel gruppo, poi gli altri membri di WhatsApp, Telegram o Slack, in ordine alfabetico. Ogni messaggio mostra la foto del mittente o le sue iniziali.

Nella posta in arrivo, fai clic o tocca una riga oppure premi Invio per aprirla allo stesso modo. Su uno schermo largo, l’elenco rimane a sinistra e la conversazione si apre accanto; con Su e Giù puoi passare da una conversazione all’altra. Anche una conversazione a cui non puoi rispondere da qui si apre per la lettura, con una nota in fondo che spiega il motivo: per esempio, un tuo post in un canale Slack, perché da qui le risposte vengono inviate a una sola persona.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e il nome dell’app sotto. La conversazione riempie lo schermo e i messaggi più recenti sono in basso. Scorri verso l’alto per vedere i messaggi più vecchi. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per inviare il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat restano sul messaggio più recente mentre si caricano le foto. Se stai leggendo messaggi più vecchi quando ne arriva uno nuovo, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre a schermo intero. Tocca la freccia indietro in alto a sinistra oppure usa il comando Indietro del telefono per tornare all’elenco, nel punto in cui eri.

Una risposta email ha l’aspetto di una risposta in Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere, con il cursore nel testo. L’icona accanto ai nomi permette di passare da un’opzione all’altra. Seleziona **Da** se hai più di un indirizzo. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo oppure la × per rimuoverlo. La tua firma e l’email citata, nascoste dietro **•••**, compaiono sotto il testo.

Sul computer, la risposta si apre in una scheda sotto l’ultimo messaggio, con la conversazione ancora sopra e la tua foto accanto. I nomi sono mostrati su un’unica riga: fai clic per modificare A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti e Inoltra e include **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta a schermo intero.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva ciò che hai scritto come bozza; l’icona del cestino la elimina, con l’opzione **Annulla** disponibile per qualche secondo.

Sul telefono, o dopo aver scelto **Apri in una finestra separata**, la freccia indietro torna alla conversazione e salva ciò che hai scritto come bozza in fondo. Per eliminarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o in cima a una risposta email. Sul telefono, la fotocamera accanto alla graffetta scatta una foto; in una chat si sposta mentre scrivi. I file possono essere inviati con WhatsApp e via email; nelle altre chat puoi inviare solo testo. Ogni file appare sopra il campo, con una × per rimuoverlo. Con WhatsApp puoi inviare un solo file per messaggio e il testo che scrivi appare sotto. Con un’email puoi inviarne fino a cinque.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Viene inviata come nuova email, non nella conversazione originale, con l’email e i suoi allegati sotto il testo. Rimuovi un allegato con la relativa ×.

Premi la scintilla (**Crea una bozza per me**) per generare una bozza da modificare. Non viene inviata finché non premi Invia. Il menu **⋮** in alto a destra include **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e così via) e **Invia più tardi**. Anche per un messaggio a cui non puoi rispondere, il menu include **Info sulla conversazione** e **Apri in**.

Se chiudi la finestra senza inviare, il testo viene salvato per la prossima volta. Compare in Attività come qualsiasi messaggio inviato. Se non può essere inviato, resta in un’attività, da cui puoi spedirlo.

**Rispondi** viene mostrato solo quando The Machine può inviare la risposta. Le riunioni, le notifiche e i messaggi condivisi dai colleghi non lo prevedono.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** mostrano le persone in base al Tipo indicato nella loro pagina. La tua scelta (**Modifica**) ha la precedenza. Altrimenti, la tua famiglia e i tuoi amici, così come le persone che sono tue familiari o amiche (una moglie, un padre), sono considerati contatti Personali, a prescindere dall’indirizzo da cui scrivono. Il tuo team non vede i contatti Personali.

## Aggiungere una persona

**Nuova persona** in cima alla sezione Persone oppure **+** nella barra superiore sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se Graph contiene già una persona simile, il modulo la mostra per prima, così puoi aprire quella pagina. **Aggiungi** apre la nuova pagina.

Una persona che aggiungi rimane, anche se non ci sono ancora messaggi. Il suo primo messaggio viene associato alla sua pagina.

## Modificare una persona

**Modifica**, in cima alla sua pagina, ti permette di cambiare nome, ruolo, organizzazione, luogo, LinkedIn, numeri di telefono e indirizzi email, il rapporto che hai con la persona e la categoria Lavoro o Personale. Il campo **Note** serve a ricordare ciò che vuoi; le note restano anche dopo le unioni. **Salva** conserva le modifiche, mentre **Annulla** lascia tutto com’era.

Le modifiche restano anche quando i dati della persona vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per ripristinare il valore trovato. Se svuoti il nome, viene ripristinato quello usato nei suoi messaggi.

Per cambiare la foto, fai clic su di essa: scegli **Carica un’immagine**, seleziona una foto trovata per la persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala nel cerchio per spostarla e usa il cursore, la rotellina del mouse o il gesto di avvicinamento o allontanamento delle dita per regolare lo zoom finché la foto è tutta visibile. Le foto grandi del telefono vengono ridotte e orientate correttamente. **Salva** aggiorna la foto ovunque. Rimane sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la loro pagina chiede se si tratta della stessa persona e in cima alla sezione Persone viene indicato il numero di possibili duplicati. **Rivedi** le mostra sotto **Stessa persona?**. **Unisci** le associa, insieme a tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le lascia separate definitivamente. La tua risposta viene mostrata per qualche istante sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da verificare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, come acme-corp.example rispetto a acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il solo nome non basta mai per associare persone con domini diversi, perché chiunque può scrivere un nome. Due indirizzi con domini diversi vengono proposti solo se c’è un altro elemento che li collega, come le stesse persone o un piccolo progetto. Se hanno in comune solo il nome di battesimo ("Sam" e "Sam Lee"), serve qualcosa in più: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Non viene mai proposta una persona che usa il tuo stesso nome con un indirizzo che non è tuo. Aggiungi invece gli altri tuoi indirizzi in **Impostazioni**, alla voce [I tuoi indirizzi](settings.md#your-addresses).

Quando corrisponde solo il nome di battesimo e i domini sono diversi, come per "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome di battesimo con una persona incontrata tramite una riunione prenotata da una chat, oppure se l’indirizzo appartiene a una persona che già conoscevi e solo la persona in chat dice che è suo, ti viene chiesto di confermare. The Machine non apre mai un link per verificarlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale con il solo nome in comune non vengono associati automaticamente: sono mostrati come coppia da verificare.

**Unisci tutti** associa in una volta tutte le coppie dell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. **Annulla** subito dopo le separa di nuovo.

Per associare due persone manualmente, apri una delle loro pagine, poi scegli **⋯**, **Stessa persona di…** e seleziona l’altra. La pagina della persona risultante indica il motivo sotto **Associata da**, con **Annulla** per separarle di nuovo.

## Eliminare una persona definitivamente

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e le informazioni che la tua Machine conosce su di lei vengono rimosse: la sua scheda, gli indirizzi, i dettagli trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la coinvolgono rimangono, ma il suo nome viene rimosso. La persona non verrà aggiunta di nuovo, neanche tramite un’importazione o un’attività sui compleanni di Facebook che contiene il suo nome o indirizzo. L’operazione non può essere annullata.

## Email respinta

Quando un’email inviata a una persona viene respinta, il suo indirizzo appare con l’indicazione **Respinta** e la data. Se è noto un altro indirizzo, questo viene mostrato per primo. Le nuove bozze non vengono mai inviate all’indirizzo respinto se ne è noto un altro. Se è l’unico indirizzo, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email risulta respinta quando il server di posta dice che l’indirizzo non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. L’indicazione scompare quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene recapitata.

## Ruolo e foto

Le persone con un indirizzo aziendale hanno un ruolo, una foto, un profilo LinkedIn e una città, cercati come [i dati dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per trovare la foto, Gravatar riceve un hash del loro indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa funzione in **Impostazioni**, nella sezione Sicurezza, con **Cerca i contatti di lavoro**.

Così si disattiva anche la [ricerca sul web prima di una prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione dei siti web prima di una prima riunione e la ricerca sul web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Se la ricerca trova informazioni sulla persona, la sua pagina mostra anche la descrizione, da quando ricopre il ruolo attuale e i due ruoli precedenti. Le usa anche la preparazione alle riunioni, ma include la descrizione solo se la persona non ha una biografia.

Le informazioni sui tuoi contatti si arricchiscono anche con ciò che hanno già letto: ruolo, telefono e fuso orario da Slack; biografia e luogo da X; titolo e foto da LinkedIn; ruoli da Google Contacts e Salesflare; e la foto di un contatto da Salesflare, se la conserva. Passa il mouse sulla riga sotto il nome per vedere da dove proviene.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto WhatsApp e Telegram arrivano tramite la sincronizzazione WhatsApp e la connessione alle chat Telegram: fino a 50 al giorno per ciascuna app, solo per le persone già presenti in Graph. Non viene inviato loro nulla. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona che non ha una foto, quando la salvi ([Routine](routines.md)). Tutto rimane sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta di una foto di lavoro viene inclusa nella scheda condivisa della persona. Non vengono mai condivise le foto da Google Contacts, WhatsApp, Telegram o Facebook, né quelle che hai modificato o rimosso.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non corrispondono mai a una persona in Graph. Se cerchi te o aggiungi una persona usando uno dei tuoi indirizzi, si apre **Su di te**; durante un’importazione, la tua riga viene ignorata.

La pagina Su di te elenca i tuoi indirizzi e la relativa fonte. Modificali in **Impostazioni**, nella sezione Account. Per inviare il tuo contatto a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il tuo rapporto con una persona

I ruoli che la tua Machine rileva nei messaggi appaiono nella sua pagina sotto **Per te**, con solo le parole che indicano il ruolo, per esempio un titolo. Dire di essere il tuo commercialista o cliente non basta: servono anche elementi dal tuo lato, come i tuoi messaggi o le riunioni con quella persona. Non viene richiesta la tua conferma. Se c’è un errore, **Modifica** nella sua pagina lo corregge; puoi anche usare **⋯** sulla relativa riga in **Modifiche recenti**. La Machine impara dalle tue modifiche.

## Cosa sa di una persona

Le informazioni su una persona si trovano nella sua pagina, sotto **Informazioni note**; in Apprendimento vengono conservate quelle generali. **Aggiungi** permette di aggiungerne un’altra con parole tue. Ogni informazione ha un menu:

- **Modifica** la cambia direttamente.
- **Non riguarda questa persona** la rende di nuovo un’informazione generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione compressa appena sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o imparato: un ruolo, il luogo di lavoro, il rapporto tra due persone, un’informazione o un cambiamento di progetto. Ogni riga mostra la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, il relativo **⋯** permette di correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda questa persona** oppure **Annulla** per ripristinare la posizione precedente di un progetto. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Una persona aggiornata oggi dalla tua Machine ha un puntino accanto al nome nell’elenco Persone e la dicitura **4 persone aggiornate oggi** in cima all’elenco. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda.
