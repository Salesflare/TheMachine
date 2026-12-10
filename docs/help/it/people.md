---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 73bc8ee4eb32d589
---
Tutte le persone con cui sei in contatto, in ordine di vicinanza, dai tuoi messaggi e dalle tue riunioni. Le newsletter, le ricevute e gli altri messaggi inviati in massa non aggiungono persone finché non rispondi. Le trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, che hanno filtri distinti: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla relativa organizzazione, non a una persona, anche dopo che le scrivi.

## La pagina di una persona

Inizia con la foto, il nome, il titolo, l’organizzazione e il luogo della persona, più una riga che indica come siete in contatto («Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott»). Il contatto recente è indicato con espressioni come «proprio ora», «3 ore fa», «ieri» o «3 giorni fa»; per i contatti meno recenti viene mostrata una data. Passaci sopra con il cursore per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un numero per chiamare o scrivi a un indirizzo email, oppure **Copia**. Qui trovi anche il **Compleanno**, con la fonte (Google Contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: il ruolo che ha per te, se è un contatto di Lavoro o Personale e la tua Fleet o Fleet di famiglia, con **Vedi in Fleet**.
- **Anche su**: gli altri luoghi in cui parli con questa persona. **Slack** la apre in Slack oppure apre la chat più recente che avete su Slack.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come completata** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono uniti automaticamente quando è chiaro che si tratta della stessa persona, per esempio quando un’email di lavoro è in copia all’indirizzo personale. Succede anche quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e la sua azienda o il suo cognome corrispondono.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se continua a comparire, usa **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe su decisioni, richieste, piani o promesse, con i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e verifica prima ogni riga. Di solito una volta al giorno, oppure nel giro di poche ore quando cambia qualcosa che riguarda quella persona, come una nuova scadenza o una richiesta ritirata.

Le righe vaghe non vengono incluse. Se non c’è niente di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno condividono una data con il relativo numero e si aprono insieme.

**Modifica** il riepilogo per esprimerti a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** per affidarle di nuovo il riepilogo.

La preparazione delle riunioni usa il riepilogo, ma solo le righe relative a quella attività, di Lavoro o Personale. Il riepilogo resta sulla tua Machine: il team non lo vede.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future sono in cima, sotto **In arrivo**, dalla più vicina alla più lontana. **Mostra tutti i prossimi** mostra le altre. Per ogni riunione viene indicato chi ha partecipato, una sola volta per persona. Se sono disponibili note o una trascrizione, compare **Note** o **Trascrizione**; fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che le tue regole di condivisione consentono. In una pagina, **Team** sopra la cronologia aggiunge i contenuti condivisi dai colleghi e indica chi li ha condivisi; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come conversazione, dalla cronologia, dalla ricerca o dalla Posta in arrivo, con il campo per scrivere in fondo. La risposta viene inviata nella stessa chat su LinkedIn, WhatsApp, Slack e servizi simili. Un’email a cui puoi rispondere si apre nella conversazione, con **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto il messaggio più recente. La risposta resta nella conversazione, con i campi **A** e **Oggetto** già compilati.

Una lunga conversazione email si apre con il messaggio più recente in cima e mostra il primo e l’ultimo messaggio. Fai clic su **messaggi precedenti** tra i due per vedere gli altri.

Tocca la parte superiore di una chat o di un’email, come in WhatsApp, per aprire **Info sulla conversazione**: con chi stai parlando, il suo numero o indirizzo e il canale, **Profilo** e **Nuova attività**. Sotto trovi le attività della conversazione (**Mostra completate** per quelle concluse), le foto, i file e i link inclusi nei messaggi, le persone e tutte le organizzazioni associate nel Graph, con i relativi domini.

Ogni elemento apre la propria pagina. Con Indietro torni a Info sulla conversazione nel punto in cui l’avevi lasciata, poi alla conversazione. Anche il nome di un mittente in una conversazione email apre la sua pagina. Le persone che il Graph non conosce ancora sono mostrate senza link.

In una chat di gruppo, un canale o un’email inviata a più persone, in cima compare il gruppo, non la foto di un singolo membro. Nei gruppi Telegram compare la foto del gruppo. Nelle informazioni trovi tutte le persone che hanno scritto nel gruppo, dalla più recente alla meno recente, poi gli altri membri di WhatsApp, Telegram o Slack, in ordine alfabetico. Accanto a ogni messaggio compare la foto del mittente o le sue iniziali.

Nella Posta in arrivo, fai clic o tocca una riga, oppure premi Enter, per aprirla allo stesso modo. Su uno schermo largo, l’elenco resta a sinistra e la conversazione si apre accanto. Usa Su e Giù per spostarti tra le conversazioni.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e, sotto, il nome dell’app. La conversazione occupa lo schermo, con i messaggi più recenti in fondo; scorri verso l’alto per vedere quelli meno recenti. Scrivi nel campo in fondo. Premi Enter o il pulsante rotondo di invio per inviare, oppure Shift+Enter per andare a capo. Sul telefono, Enter va a capo e la tastiera si apre solo quando tocchi il campo.

Sul telefono, un messaggio si apre a schermo intero. Tocca la freccia indietro in alto a sinistra o usa il comando Indietro del telefono per tornare all’elenco da cui l’hai aperto.

Una risposta email ha l’aspetto di un’app di posta. L’oggetto è in alto e la conversazione viene prima, così puoi leggerla. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** sotto la conversazione per scrivere. Usa la freccia accanto a **A** per aggiungere Cc e Ccn. Rimuovi una persona con la sua × oppure aggiungi un indirizzo digitandolo. La firma compare sotto il testo e l’email a cui rispondi viene citata sotto, come nelle app di posta. Premi **•••** per visualizzarla.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o nella barra degli strumenti di un’email. Sul telefono, la fotocamera accanto scatta una foto; in una chat si sposta mentre scrivi. Puoi inviare file con WhatsApp e via email; nelle altre chat puoi inviare solo testo. Ogni file compare sopra il campo, con una × per rimuoverlo. Con WhatsApp puoi inviare un file per messaggio e il testo che scrivi compare sotto. In un’email puoi allegare fino a cinque file.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Verrà inviata come nuova email, non nella conversazione, con il messaggio e gli allegati sotto il tuo testo. Rimuovi un allegato con la relativa ×.

Premi il simbolo scintilla (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviata finché non premi il pulsante di invio. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Anche i messaggi a cui non puoi rispondere hanno **Info sulla conversazione** e **Apri in** nello stesso menu.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Compare in Attività come qualsiasi messaggio che invii. Se non può essere inviato, resta in un’attività, così puoi spedirlo da lì.

**Rispondi** compare solo quando The Machine può inviare la risposta. Riunioni, notifiche e messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al tipo indicato nella loro pagina. Fa fede la scelta che hai fatto tu (**Modifica**). Altrimenti, la tua famiglia e i tuoi amici, e i familiari o gli amici per te (tua moglie, tuo padre), sono classificati come Personale, indipendentemente dall’indirizzo da cui scrivono. Il team non vede i contatti Personali.

## Aggiungere una persona

Usa **Nuova persona** in cima alla sezione Persone o **+** nella barra in alto sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire la sua pagina. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il primo messaggio verrà associato a lei.

## Modificare una persona

**Modifica**, in cima alla sua pagina, ti permette di cambiare nome, titolo, organizzazione, luogo, LinkedIn, numeri di telefono e indirizzi email, il ruolo che ha per te e la categoria Lavoro o Personale. Il campo **Note** serve a ricordare ciò che vuoi; le note restano anche dopo le unioni. **Salva** conserva le modifiche, mentre **Annulla** lascia tutto com’era.

Le modifiche restano anche quando i dettagli della persona vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello usato nei suoi messaggi.

Per cambiare la foto, fai clic su di essa e scegli **Carica un’immagine**, seleziona una foto trovata per la persona oppure **Rimuovi foto**. La foto resta sulla tua Machine.

## Unire due persone

Se due persone potrebbero essere la stessa, la loro pagina ti chiede se si tratta della stessa persona e in cima alla sezione Persone viene indicato il numero di possibili duplicati. **Rivedi** le apre sotto **Stessa persona?**. **Unisci** le unisce, insieme a tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate. La tua scelta compare per un po’ sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non rimane più niente da verificare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, come acme-corp.example rispetto a acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il solo nome non basta mai per associare persone di domini diversi, perché chiunque può scrivere un nome: due indirizzi con domini diversi vengono proposti solo se c’è un altro collegamento, per esempio se hanno persone in comune o fanno parte di un progetto piccolo. Se corrisponde solo il nome («Sam» e «Sam Lee»), serve altro: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi gli altri tuoi indirizzi in **Impostazioni**, alla voce [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome («Sam» e «Sam Lee») e i domini sono diversi, le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome a una riunione prenotata da una chat, oppure l’indirizzo appartiene a una persona che già conoscevi e solo la persona in chat dice che è suo, ti verrà chiesto. The Machine non apre un link per verificare.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale con solo il nome in comune non vengono associati automaticamente: vengono mostrati come una domanda da verificare.

**Unisci tutti** unisce in una volta tutte le coppie dell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. Usa **Annulla** subito dopo per separarle di nuovo.

Per unire due persone manualmente, apri una delle pagine, poi **⋯**, **Stessa persona di…** e scegli l’altra persona. La pagina della persona risultante indica i motivi sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Eliminare una persona definitivamente

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine conosce su di lei verranno rimosse: la scheda, gli indirizzi, i dettagli trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma senza il suo nome. Non verrà aggiunta di nuovo, nemmeno con un’importazione o con un’attività dei compleanni di Facebook che riporta il suo nome o indirizzo. Non puoi annullare l’operazione.

## Email non recapitata

Quando un’email inviata a una persona non viene recapitata, il suo indirizzo viene contrassegnato come **Non recapitata**, con la data, e viene mostrato prima un altro suo indirizzo, se disponibile. Le nuove bozze non vengono mai inviate a quell’indirizzo se se ne conosce un altro. Se è l’unico indirizzo, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un mancato recapito viene registrato quando il server di posta comunica che l’indirizzo non esiste o dopo 3 errori temporanei nell’arco di una settimana. L’avviso scompare quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata a quell’indirizzo viene recapitata.

## Titolo professionale e foto

Per le persone con un indirizzo aziendale, vengono cercati il titolo professionale, la foto, il profilo LinkedIn e la città, come per i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il nome e il dominio aziendale della persona. Per la foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa funzione in **Impostazioni**, alla voce Sicurezza: **Cerca i contatti di lavoro**.

Così facendo si disattiva anche la [ricerca web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione del sito web prima della prima riunione e la ricerca web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Quando trova informazioni sulla persona, la sua pagina mostra anche la descrizione, da quando ricopre il ruolo attuale e i due ruoli precedenti. Le preparazioni usano queste informazioni, ma mostrano la descrizione solo se la persona non ne ha una propria.

Le informazioni sui tuoi contatti si arricchiscono con quelle che hanno già letto: titolo, telefono e fuso orario da Slack; biografia e luogo da X; titolo e foto da LinkedIn; titoli professionali da Google Contacts e Salesflare; e foto del contatto da Salesflare, se il servizio ne conserva una. Passa il cursore sulla riga sotto il nome per vedere da dove proviene.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai titoli professionali e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram vengono sincronizzate tramite la connessione di sincronizzazione di WhatsApp e quella delle chat Telegram: fino a 50 al giorno per ciascun servizio, solo per le persone già presenti nel Graph. Non viene inviato loro niente. Un’importazione dei compleanni di Facebook aggiunge la foto profilo di una persona che non ha una foto quando la salvi ([Routine](routines.md)). Tutto resta sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto professionale viene condivisa insieme alla scheda della persona. Le foto da Google Contacts, WhatsApp, Telegram o Facebook, così come quelle che hai modificato o rimosso, non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, inclusi gli alias, sono sempre tuoi e non vengono mai trattati come persone nel Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**. Le importazioni ignorano la tua riga.

La sezione Su di te elenca i tuoi indirizzi e la relativa fonte. Puoi modificarli in **Impostazioni**, alla voce Account. Per inviare i tuoi dati di contatto a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il ruolo che ha per te

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona, sotto **Per te**, insieme alle parole che indicano il ruolo, come un titolo. Non basta che qualcuno dica di essere il tuo commercialista o cliente: serve anche un riscontro dalla tua parte, per esempio nei tuoi messaggi o nelle riunioni con questa persona. Non serve che tu confermi. Se qualcosa non va, **Modifica** nella sua pagina corregge il dato, oppure usa **⋯** sulla relativa riga in **Modifiche recenti**. La tua assistente impara dalle modifiche che fai.

## Cosa sa su una persona

I fatti su una persona si trovano nella sua pagina, sotto **Informazioni note**; Apprendimento contiene quelli generali. **Aggiungi** permette di aggiungerne un altro con parole tue. Ogni fatto ha un menu:

- **Modifica** permette di cambiarlo direttamente.
- **Non riguarda** quella persona e lo riporta tra i fatti generali, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** lo elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione comprimibile subito sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o imparato: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o uno spostamento di progetto. Ogni riga indica la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga non è corretta, il relativo menu **⋯** permette di sistemarla subito: **Modifica**, **Rimuovi**, **Non riguarda** quella persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone. In cima all’elenco compare anche **Oggi sono state aggiornate 4 persone**, con i loro nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda.
