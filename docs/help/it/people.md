---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungerle, modificarle, unirle o eliminarle.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2dc71132cb41173c
---
Tutte le persone con cui sei in contatto, dalla più vicina in poi, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altre comunicazioni automatiche non aggiungono nessuno finché non rispondi. Le trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ma ognuno ha i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla relativa organizzazione, non a una persona, anche se le scrivi.

## La pagina di una persona

Inizia con la foto, il nome, il ruolo, l’organizzazione e la località della persona, poi una riga che riassume i tuoi contatti ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto più recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più vecchi viene mostrata la data. Passa il mouse sulla data per vederla per esteso. Più sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un numero per chiamare o un indirizzo per scrivere, oppure **Copia**. Qui trovi anche il **Compleanno** e la sua origine (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che ruolo ha per te, se è un contatto di Lavoro o Personale e a quale Fleet o Fleet di famiglia appartiene, con **Vedi in Fleet**.
- **Anche su**: gli altri luoghi in cui parli con questa persona. **Slack** apre la persona in Slack o la conversazione più recente che hai avuto con lei su Slack.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono collegati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un’email di lavoro con il suo indirizzo personale in Cc. Succede anche quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e la sua azienda o il suo cognome corrisponde.

Se compare **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, tocca **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe con decisioni, richieste, piani e promesse, e i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito lo aggiorna una volta al giorno; se cambia qualcosa che riguarda quella persona, come una nuova scadenza o una richiesta ritirata, lo aggiorna entro poche ore.

Le righe vaghe vengono escluse. Se non ci sono informazioni specifiche da riportare, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raggruppati sotto un’unica data, con il numero di messaggi, e si aprono insieme.

Puoi **Modifica**re il riepilogo per esprimerti a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** ripristina la versione di The Machine.

La preparazione delle riunioni usa il riepilogo, ma solo le righe pertinenti al lato dell’attività (Lavoro o Personale). Il riepilogo resta sulla tua Machine e il tuo team non può vederlo.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, dalla più recente: email, riunioni e relativi riepiloghi di Zoom, conversazioni di Intercom (con **Apri in Intercom**), chat di WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future sono in cima, sotto **In arrivo**, dalla più vicina in poi. **Mostra tutti i prossimi** mostra le altre. Nella riunione trovi l’elenco dei partecipanti, ognuno una sola volta. Se ci sono appunti o una trascrizione, compare **Note** o **Trascrizione**: fai clic per leggerli.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team**, sopra la cronologia, aggiunge i contenuti condivisi dai colleghi, indicando chi li ha condivisi; **Miei** mostra solo i tuoi.

### Rispondi dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come una conversazione, dalla cronologia, dalla ricerca o dalla Posta in arrivo, con il campo di testo in fondo. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e altri servizi. Un’email a cui puoi rispondere si apre nella sua conversazione, con **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto il messaggio più recente. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

Una lunga conversazione email si apre con il messaggio più recente in cima e mostra il primo e l’ultimo messaggio. Fai clic su **messaggi precedenti**, tra i due, per vedere gli altri.

Tocca la parte superiore di una chat o di un’email, come in WhatsApp, per aprire **Info sulla conversazione**: con chi stai parlando, il suo numero o indirizzo, il canale, **Profilo** e **Nuova attività**. Più sotto trovi le attività associate (**Mostra completate** per quelle concluse), le foto, i file e i link condivisi nei messaggi, le persone e tutte le organizzazioni associate dal Graph, con i relativi domini.

Ogni persona e organizzazione apre la propria pagina. Torna alla conversazione con Indietro. Puoi aprire una persona anche facendo clic sul suo nome in una conversazione email. Le persone che il Graph non conosce ancora vengono mostrate senza link.

Un gruppo, un canale o un’email inviata a più persone mostra il gruppo in cima, non la foto di un singolo membro. Un gruppo Telegram mostra la propria foto. Nelle info trovi tutte le persone che hanno scritto nel gruppo, dalla più recente, seguite dagli altri membri di WhatsApp, Telegram o Slack, in ordine alfabetico. Ogni messaggio mostra la foto del mittente o le sue iniziali.

Nella Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Su uno schermo ampio, l’elenco resta a sinistra e la conversazione si apre accanto; con Su e Giù puoi passare da una conversazione all’altra.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona, con l’icona dell’app, il nome e il nome dell’app sotto. La conversazione occupa lo schermo e i messaggi più recenti sono in fondo. Scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in fondo. Premi Invio o il pulsante circolare di invio per mandare il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Sul telefono, un messaggio si apre a schermo intero. Tocca la freccia indietro in alto a sinistra o usa il tasto Indietro del telefono per tornare all’elenco da cui eri partito.

Una risposta a un’email ha l’aspetto di un’app di posta. L’oggetto è in alto e la conversazione viene mostrata prima del campo di risposta, così puoi leggerla. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** sotto la conversazione per scrivere. Usa la freccia accanto a **A** per aggiungere Cc e Ccn. Rimuovi una persona con × oppure digita un indirizzo per aggiungerla. La firma viene inserita sotto il testo e l’email a cui rispondi viene citata sotto la firma, come nelle app di posta. Premi **•••** per visualizzarla.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o nella barra degli strumenti di un’email. Sul telefono, la fotocamera accanto alla graffetta scatta una foto; in una chat, lascia spazio mentre scrivi. Puoi inviare file con WhatsApp e via email; le altre chat inviano solo testo. Ogni file compare sopra il campo, con una × per rimuoverlo. WhatsApp consente un file per messaggio e il testo che scrivi viene inserito sotto. Un’email può contenere fino a cinque file.

Premi **Inoltra** sotto la conversazione email per inviarla a un’altra persona. Viene inviata come nuova email, non nella stessa conversazione, con il messaggio e i relativi allegati sotto il tuo testo. Rimuovi un allegato con la relativa ×.

Premi il simbolo scintilla (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviata finché non premi Invia. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Anche un messaggio a cui non puoi rispondere mostra **Info sulla conversazione** e **Apri in**.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Compare in Attività come qualsiasi messaggio inviato. Se non può essere inviato, resta in un’attività, così puoi inviarlo da lì.

**Rispondi** compare solo quando The Machine può inviare la risposta. Le riunioni, le notifiche e i messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** mostrano le persone in base al Tipo indicato nella loro pagina. La scelta che fai tu (**Modifica**) ha la precedenza. Altrimenti, le persone della tua Fleet di famiglia e i tuoi amici, così come le persone che sono tuoi familiari o amici (una moglie, un padre), sono considerate Personali, indipendentemente dall’indirizzo da cui scrivono. Il tuo team non vede i contatti Personali.

## Aggiungere una persona

Tocca **Nuova persona** in cima a Persone oppure **+** nella barra in alto sul telefono. Inserisci un nome e, se li conosci, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire la sua pagina. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il primo messaggio la collega.

## Modificare una persona

**Modifica**, in cima alla sua pagina, permette di cambiare nome, ruolo, organizzazione, località, LinkedIn, numeri di telefono, indirizzi email, il rapporto che hai con lei e se è di Lavoro o Personale. Il campo **Note** serve per ricordare ciò che vuoi; le note restano anche dopo le unioni. **Salva** conserva le modifiche, **Annulla** le scarta.

Le modifiche restano anche quando i dettagli vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello presente nei messaggi.

Per cambiare la foto, fai clic su di essa e scegli **Carica un’immagine**, seleziona una foto trovata per la persona oppure **Rimuovi foto**. La foto resta sulla tua Machine.

## Unire due persone

Se due persone potrebbero essere la stessa, la loro pagina ti chiede di confermarlo e in cima a Persone viene indicato il numero di possibili doppioni. **Rivedi** le apre sotto **Stessa persona?**. **Unisci** le collega, includendo messaggi, note, ruoli e progetti. **Non è la stessa** le mantiene separate in modo definitivo. La tua risposta compare per un po’ sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da esaminare.

Una persona con un indirizzo che assomiglia soltanto a uno che conosci, per esempio acme-corp.example e acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per collegare persone di domini diversi, perché chiunque può scriverlo. Due indirizzi di domini diversi vengono proposti solo se c’è un altro collegamento, per esempio se le persone in comune o un progetto di piccole dimensioni coincidono. Per collegare due persone con lo stesso nome, come "Sam" e "Sam Lee", serve altro: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in **Impostazioni**, sotto [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome, ma i domini sono diversi, come per "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome di una persona presente in una riunione creata da una chat, oppure l’indirizzo appartiene a una persona che già conoscevi e solo la persona in chat dice che è suo, ti viene chiesta conferma. The Machine non apre mai un link per verificarlo.

Un indirizzo condiviso, come info@ o quello di una mailing list, non viene mai collegato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno solo un nome in comune non vengono collegati automaticamente: vengono mostrati come una possibile corrispondenza da verificare.

**Unisci tutti** unisce tutte le coppie nell’elenco in una sola volta, tranne quelle contrassegnate con **Non è la stessa**. **Annulla** subito dopo le separa di nuovo tutte.

Per unire due persone manualmente, apri una delle due, poi **⋯**, **Stessa persona di…** e seleziona l’altra. Nella pagina della persona unita trovi il motivo sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Eliminare una persona definitivamente

Nella pagina della persona, apri il menu ⋯, scegli **Elimina definitivamente…** e poi **Elimina**. La persona e tutte le informazioni che la tua Machine conosce su di lei vengono rimosse: la scheda, gli indirizzi, i dettagli trovati, i messaggi tra voi due e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, neanche tramite un’importazione o un’attività sui compleanni di Facebook che riporta il suo nome o indirizzo. L’operazione non si può annullare.

## Email non recapitata

Quando un’email inviata a una persona non viene recapitata, il suo indirizzo viene contrassegnato con **Non recapitata** e la data; se conosci un altro suo indirizzo, questo viene mostrato per primo. Le nuove bozze non vengono mai inviate a quell’indirizzo se ne è noto un altro. Se è l’unico, il foglio di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email viene contrassegnata come non recapitata quando il server di posta segnala che l’indirizzo non esiste o dopo 3 errori temporanei nell’arco di una settimana. L’avviso scompare se la persona scrive di nuovo da quell’indirizzo o se un’email inviata lì viene recapitata.

## Ruolo e foto

Le persone con un indirizzo aziendale hanno un ruolo, una foto, un profilo LinkedIn e una città, cercati come i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca invia solo il loro nome e il dominio dell’azienda. Per trovare una foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare la ricerca in **Impostazioni**, nella sezione Sicurezza, con **Cerca i contatti di lavoro**.

Così si disattiva anche la [ricerca web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione dei siti web prima della prima riunione e la ricerca web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Se la ricerca trova informazioni sulla persona, la sua pagina mostra anche la biografia, da quando ricopre il ruolo attuale e i due ruoli precedenti. Anche la preparazione delle riunioni le include, ma mostra la biografia solo se la persona non ne ha una propria.

I tuoi contatti si arricchiscono con le informazioni che hanno già condiviso: ruolo, telefono e fuso orario da Slack; biografia e località da X; titolo e foto da LinkedIn; ruoli da Contatti Google e Salesflare; foto del contatto da Salesflare, se il servizio ne conserva una. Passa il mouse sulla riga sotto il nome per vedere da dove proviene l’informazione.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram vengono aggiunte tramite la sincronizzazione di WhatsApp e la connessione alle chat di Telegram: fino a 50 al giorno per ciascun servizio, solo per le persone già presenti nel tuo Graph. Non viene inviato loro nulla. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di chi non ne ha una, quando la salvi ([Routine](routines.md)). Tutto resta sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta di una foto di lavoro viene inclusa nella scheda condivisa della persona. Le foto da Contatti Google, WhatsApp, Telegram o Facebook, e quelle che hai cambiato o rimosso, non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non vengono mai considerati persone nel tuo Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**. Le importazioni saltano la tua riga.

La pagina Su di te mostra i tuoi indirizzi e la relativa origine. Puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare il tuo contatto a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Che ruolo ha per te

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona, sotto **Per te**, insieme alle parole che indicano il ruolo, per esempio un titolo. Dire di essere il tuo commercialista o cliente non basta: serve anche un riscontro da parte tua, per esempio nei tuoi messaggi o nelle riunioni. Non viene chiesta la tua conferma. Se qualcosa non va, **Modifica** nella pagina della persona corregge il ruolo; puoi anche usare **⋯** sulla relativa riga in **Modifiche recenti**. La tua Machine impara dalle modifiche.

## Cosa sa di una persona

Le informazioni su una persona si trovano nella sua pagina, sotto **Informazioni note**; Apprendimento conserva quelle generali. **Aggiungi** salva altre informazioni usando le tue parole. Ogni informazione ha un menu:

- **Modifica** la cambia direttamente.
- **Non riguarda** la persona la trasforma di nuovo in un’informazione generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione comprimibile subito sopra la cronologia di una persona, organizzazione o progetto, elenca le informazioni che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o uno spostamento di progetto. Ogni riga riporta la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga non è corretta, **⋯** permette di correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Una persona aggiornata oggi dalla tua Machine ha un piccolo punto nell’elenco Persone; in cima all’elenco compare anche **4 persone aggiornate oggi**, con i loro nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda.
