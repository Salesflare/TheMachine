---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 04e7f82c1b2878d1
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Le trovi sotto Mittenti nascosti, in fondo all’elenco: **Mostra come persona** ne aggiunge una. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

## Pagina di una persona

Inizia con la foto, il nome, il ruolo, l’organizzazione e il luogo della persona, seguiti da una riga che riassume i vostri contatti ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più vecchi viene mostrata una data. Passaci sopra con il puntatore per vedere la data esatta. Più sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un numero per chiamare o un indirizzo per scrivere, oppure **Copia**. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Google contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: il rapporto che hai con la persona, se è un contatto di Lavoro o Personale e la tua Fleet di famiglia o Fleet, con **Vedi in Fleet**.
- **Anche su**: gli altri servizi in cui parli con la persona. **Slack** apre la persona in Slack oppure la tua chat Slack più recente con lei.
- Le **Persone** e i **Progetti** di cui fa parte, gli **In sospeso tra voi** (promesse da entrambe le parti, con **Segna come completata** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che si tratta della stessa persona, per esempio quando un’email di lavoro è in copia al suo indirizzo personale. Succede anche quando una persona con cui chatti prenota una chiamata usando il link che le hai inviato in chat e il nome dell’azienda o il cognome corrispondono.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, tocca **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

Poche righe in cima alla pagina di una persona, con le decisioni, le richieste, i piani o le promesse e i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno, ma entro poche ore se cambia qualcosa che riguarda quella persona, per esempio una nuova scadenza o una richiesta ritirata.

Le informazioni vaghe vengono escluse. Se non c’è niente di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raccolti sotto un’unica data, con il relativo conteggio, e si aprono insieme.

Puoi **Modifica**rlo per usare le tue parole. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito** con le opzioni **Usalo** e **Tieni la mia**. Con **Lascia che lo scriva The Machine** puoi affidarle di nuovo il riepilogo.

Le preparazioni per le riunioni lo usano, ma includono solo le righe relative a quella specifica attività, di Lavoro o Personale. Restano sulla tua Machine e il tuo team non le vede.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e cambiamenti ai progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future sono in cima, sotto **In arrivo**, dalla più vicina in poi. **Mostra tutti i prossimi** mostra le altre. Ogni riunione indica chi vi ha partecipato, una sola volta per persona. Quelle con note o una trascrizione mostrano **Note** o **Trascrizione**: selezionale per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. Nella pagina, **Team** sopra la cronologia aggiunge i contenuti condivisi dai colleghi, con l’indicazione di chi li ha condivisi; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Seleziona un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla Ricerca, dalla Posta in arrivo o da un’attività, con il campo di testo in fondo. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e altri servizi simili.

Un’email a cui puoi rispondere si apre nella sua conversazione, con il messaggio più recente aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inserita nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

In una conversazione email, l’oggetto è in alto, in grande, e ogni messaggio è una scheda, con il più recente in cima alla schermata. I messaggi meno recenti sono compressi in una riga: toccane uno per aprirlo. I messaggi non letti restano aperti. Nelle conversazioni lunghe vengono mostrati il primo e l’ultimo messaggio. Seleziona **altri messaggi** per vedere gli altri. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati sono mostrati come schede da aprire o scaricare.

Tocca la parte superiore di una chat o di un’email, come in WhatsApp, per aprire **Info sulla conversazione**: con chi stai parlando, il suo numero o indirizzo e il canale, **Profilo** e **Nuova attività**. Più sotto trovi le attività della conversazione (**Mostra completate** per quelle finite), le foto, i file e i link contenuti nei messaggi, le persone e tutte le organizzazioni associate dal Graph, con i relativi domini.

Ogni elemento apre la propria pagina. Indietro torna a Info sulla conversazione, al punto in cui eri rimasto, e poi alla conversazione. Anche il nome del mittente in una conversazione email apre la sua pagina. Le persone che il Graph non conosce ancora sono mostrate senza link.

Un gruppo, un canale o un’email inviata a più persone mostra il proprio nome in alto (un canale Slack come #name). I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Info sulla conversazione elenca prima le persone che hanno scritto, dalla più recente, poi gli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali di chi l’ha inviato.

Nella Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprire la conversazione allo stesso modo. Su uno schermo largo, l’elenco resta a sinistra e la conversazione si apre accanto; i tasti Su e Giù ti permettono di spostarti tra le conversazioni. Anche una conversazione a cui non puoi rispondere da qui si apre per la lettura, con una riga in fondo che spiega perché: per esempio, un tuo post in un canale Slack, perché da qui puoi rispondere solo a una persona.

Se l’unico nome disponibile è quello ricavato dalla parte dell’indirizzo email prima della @, la Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o il Graph conosce già la persona, viene mostrato il nome.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito con **Caricamento…**; se non è possibile raggiungerla, compare **Riprova**.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e l’app sotto. La conversazione occupa lo schermo, con il messaggio più recente in fondo. Scorri verso l’alto per vedere quelli meno recenti. Scrivi nel campo in fondo. Premi Invio o il pulsante rotondo di invio per mandare il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio aggiunge una nuova riga e la tastiera si apre solo quando tocchi il campo.

Le chat restano sul messaggio più recente mentre si caricano le foto. Se stai leggendo messaggi meno recenti quando ne arriva uno nuovo, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre in una schermata dedicata. Tocca la freccia indietro in alto a sinistra o usa il comando Indietro del telefono per tornare all’elenco, nello stesso punto in cui l’avevi lasciato.

Una risposta email ha l’aspetto di una risposta in Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere, con il cursore già nel testo. L’icona prima dei nomi permette di passare da un’opzione all’altra. Seleziona **Da** se hai più di un indirizzo. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo, oppure la × accanto al nome per rimuoverlo. La firma e l’email citata, sotto **•••**, vengono inserite sotto il tuo testo.

Sul computer, la risposta si apre in una scheda sotto l’ultimo messaggio, con la conversazione ancora visibile sopra e la tua foto accanto. I nomi sono mostrati su una riga: selezionala per modificare A, Cc e Ccn.

Il menu all’inizio permette di scegliere Rispondi, Rispondi a tutti o Inoltra, e include **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta in una finestra a tutto schermo.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva quello che hai scritto come bozza; l’icona del cestino la elimina, con la possibilità di usare **Annulla** per alcuni secondi.

Sul telefono, o dopo aver selezionato **Apri in una finestra separata**, la freccia indietro torna alla conversazione e salva quello che hai scritto come bozza in fondo. Per eliminarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o in cima a una risposta email. Sul telefono, la fotocamera accanto scatta una foto; in una chat si sposta mentre scrivi. I file si possono inviare con WhatsApp e via email; le altre chat consentono di inviare solo testo. Ogni file compare sopra il campo, con una × per rimuoverlo. WhatsApp consente un file per messaggio e il testo che scrivi viene inserito sotto. Un’email può contenere fino a cinque file.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. L’email viene inviata come nuovo messaggio, non nella conversazione originale, con l’email e i relativi allegati sotto il tuo testo. Rimuovi un allegato con la × accanto.

Premi l’icona a forma di scintilla (**Crea una bozza per me**) per generare una bozza da modificare. Il messaggio non viene inviato finché non premi il pulsante di invio. Il menu **⋮** in alto a destra include **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Anche un messaggio a cui non puoi rispondere include **Info sulla conversazione** e **Apri in**.

Dopo aver premuto il pulsante di invio, la conversazione resta aperta e il messaggio compare subito in fondo, con la dicitura "Invio…" finché non viene inviato. Se non parte, compare **Non inviato**: premi **Riprova** per inviarlo di nuovo. Quando riapri la conversazione, il messaggio è già visibile, prima ancora che l’app completi la sincronizzazione.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Compare in Attività come qualsiasi messaggio inviato. Se non è possibile programmare **Invia più tardi** o preparare un inoltro, il messaggio resta in un’attività e potrai inviarlo da lì.

**Rispondi** compare solo quando The Machine può inviare la risposta. Riunioni, notifiche e messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al loro Tipo, indicato nella pagina. La scelta che fai tu (**Modifica**) ha la precedenza. In caso contrario, i componenti della tua Fleet di famiglia e i tuoi amici, così come chi è di famiglia o amico per te (una moglie, un padre), sono considerati Personali, indipendentemente dall’indirizzo da cui scrivono. Il tuo team non vede i contatti Personali.

## Aggiungere una persona

Seleziona **Nuova persona** in cima alla sezione Persone, oppure **+** nella barra in alto sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire la sua pagina. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il primo messaggio la collega agli altri dati che la riguardano.

## Modificare una persona

**Modifica**, in cima alla sua pagina, permette di cambiare nome, ruolo, organizzazione, luogo, profilo LinkedIn, numeri di telefono e indirizzi email, il rapporto che hai con la persona e la categoria Lavoro o Personale. Il campo **Note** serve per annotare ciò che vuoi ricordare; le note restano anche dopo un’unione. **Salva** conserva le modifiche, mentre **Annulla** le lascia come sono.

Le modifiche restano anche quando i dati della persona vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato automaticamente. Se svuoti il nome, viene ripristinato quello ricavato dai messaggi.

Per cambiare la foto, selezionala: scegli **Carica un’immagine**, una foto trovata per la persona o **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e usa il cursore, la rotellina del mouse o il gesto di pizzicamento per ingrandirla o ridurla finché entra tutta nell’inquadratura. Le foto grandi scattate con il telefono vengono ridotte e orientate correttamente. **Salva** aggiorna subito la foto ovunque. La foto resta sulla tua Machine.

## Unire due persone

Quando è possibile che due persone siano la stessa, la loro pagina chiede se si tratta della stessa persona e in cima alla sezione Persone viene indicato il numero di possibili duplicati. **Rivedi** le apre sotto **Stessa persona?**. **Unisci** le collega, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate definitivamente. La tua risposta compare per un momento sulla coppia, poi la coppia scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da controllare.

Una persona con un indirizzo che somiglia solo a uno che conosci, come acme-corp.example rispetto ad acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il solo nome non basta mai per associare due persone di domini diversi, perché chiunque può inserirlo. Due indirizzi con domini diversi vengono proposti solo se c’è un altro collegamento, come le stesse persone o un progetto di piccole dimensioni. Se corrisponde solo il nome ("Sam" e "Sam Lee"), serve un altro elemento, per esempio la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo stesso nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in **Impostazioni**, sotto [I tuoi indirizzi](settings.md#your-addresses).

Quando corrisponde solo il nome (per esempio "Sam" e "Sam Lee") ma i domini sono diversi, le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome di una persona in una riunione organizzata da una chat, oppure se l’indirizzo appartiene a una persona che conoscevi già e solo la persona in chat dice che è suo, ti viene chiesto di confermare. The Machine non apre link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale con cui condivide solo il nome non vengono associati automaticamente: vengono proposti come coppia da controllare.

**Unisci tutti** unisce tutte le coppie dell’elenco in una volta sola, tranne quelle che hai contrassegnato con **Non è la stessa**. Puoi usare **Annulla** subito dopo per separarle di nuovo.

Per unire due persone manualmente, apri una delle loro pagine, poi seleziona **⋯**, **Stessa persona di…** e scegli l’altra persona. La pagina della persona risultante indica il motivo sotto **Unite da**, con l’opzione **Annulla** per separarle di nuovo.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e le informazioni che la tua Machine conosce su di lei vengono rimosse: la scheda, gli indirizzi, i dati trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma senza il suo nome. La persona non verrà aggiunta di nuovo, nemmeno con un’importazione o un’attività sui compleanni di Facebook che riporta il suo nome o indirizzo. L’operazione non si può annullare.

## Email non recapitate

Quando un’email inviata a una persona non viene recapitata, accanto al suo indirizzo compare **Non recapitata** con la data e viene mostrato prima un altro suo indirizzo, se disponibile. Le nuove bozze non vengono mai inviate a quell’indirizzo se se ne conosce un altro. Se è l’unico indirizzo, la schermata di invio mostra un avviso, ma puoi comunque inviare l’email.

L’indirizzo viene considerato non recapitabile quando il server di posta segnala che non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. L’avviso scompare quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene recapitata.

## Ruolo e foto

Per le persone con un indirizzo aziendale, vengono cercati il ruolo, la foto, il profilo LinkedIn e la città, come descritto in [Dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il nome della persona e il dominio aziendale. Per trovare una foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo vero e proprio. Puoi disattivare la ricerca in **Impostazioni**, nella sezione Sicurezza, con **Cerca i contatti di lavoro**.

In questo modo si disattiva anche la [ricerca sul Web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione dei siti web prima della prima riunione e la ricerca sul Web (vedi [Preparati per le riunioni](calendar.md#ready-for-your-meetings)).

Quando vengono trovate, nella pagina della persona compaiono anche la descrizione, da quando ricopre il ruolo attuale e i due ruoli precedenti. Sono incluse anche nelle preparazioni, ma la descrizione viene usata solo se la persona non ha una biografia propria.

Le informazioni sui tuoi contatti si arricchiscono con quelle già disponibili: ruolo, telefono e fuso orario da Slack; biografia e luogo da X; titolo e foto da LinkedIn; ruoli da Google contacts e Salesflare; foto del contatto da Salesflare, se il servizio ne conserva una. Passa il puntatore sulla riga sotto il nome per vedere da dove provengono le informazioni.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto WhatsApp e Telegram delle persone arrivano dalla sincronizzazione WhatsApp e dalla connessione alle chat Telegram: vengono effettuate fino a 50 ricerche al giorno per ciascun servizio, solo per le persone già presenti nel Graph. I gruppi WhatsApp condividono lo stesso limite giornaliero. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona che non ne ha una, quando la salvi ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto di lavoro viene inclusa nella scheda condivisa della persona. Le foto da Google contacts, WhatsApp, Telegram o Facebook e quelle che hai modificato o rimosso non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, inclusi gli alias, sono sempre tuoi e non vengono mai considerati una persona nel Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**; durante un’importazione, la tua riga viene ignorata.

La sezione Su di te elenca i tuoi indirizzi e la relativa provenienza. Puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare i tuoi contatti a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il rapporto che hai con una persona

I rapporti individuati dalla tua Machine nei messaggi compaiono nella pagina della persona sotto **Per te**, con solo le parole che indicano il rapporto, come un ruolo. Dire di essere il tuo commercialista o cliente non basta: serve anche un elemento dalla tua parte, come i tuoi messaggi o le riunioni con quella persona. Non serve che tu confermi. Se qualcosa non va, **Modifica** nella pagina della persona corregge il rapporto, oppure puoi usare **⋯** sulla relativa riga in **Modifiche recenti**. La Machine apprende dalle tue modifiche.

## Informazioni che conosce su una persona

Le informazioni su una persona sono nella sua pagina, sotto **Informazioni note**; la sezione Apprendimento conserva quelle più generali. **Aggiungi** permette di aggiungerne un’altra con parole tue. Ogni informazione ha un menu:

- **Modifica** permette di cambiarla direttamente.
- **Non riguarda questa persona** la trasforma di nuovo in un’informazione generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione compressa subito sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro, il rapporto tra due persone, un’informazione o uno spostamento di progetto. Ogni riga mostra la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga non è corretta, puoi modificarla direttamente dal menu **⋯**: scegli **Modifica**, **Rimuovi**, **Non riguarda questa persona** oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** visualizza le altre.

Una persona i cui dati sono stati aggiornati oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone. In cima all’elenco, **Aggiornate 4 persone oggi** ne mostra i nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda.
