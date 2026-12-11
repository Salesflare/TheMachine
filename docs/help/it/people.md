---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: ff616b87aef29d0f
---
Tutte le persone con cui sei in contatto, dalla più vicina in poi, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Le trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge qualcuno. Campi, tag e importazione funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla relativa organizzazione, non a una persona, anche se le scrivi.

## La pagina di una persona

Inizia con la foto, il nome, il ruolo, l’organizzazione e la città, poi una riga che indica come siete in contatto ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più vecchi viene mostrata una data. Passaci sopra con il mouse per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un dato per chiamare o scrivere, oppure **Copia** per copiarlo. Qui trovi anche la data di **Compleanno** e la relativa fonte (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: il rapporto che vi lega, se è un contatto di lavoro o personale, e la tua Fleet o Fleet di famiglia, con **Vedi in Fleet**.
- **Anche su**: gli altri servizi in cui parli con questa persona. **Slack** apre il suo profilo su Slack o la tua conversazione Slack più recente con lei.
- Le **Persone** e i **Progetti** di cui fa parte, le **In sospeso tra voi** (le promesse in entrambe le direzioni, con **Segna come completato** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono collegati automaticamente quando è chiaro che si tratta della stessa persona, per esempio un indirizzo email di lavoro con il suo indirizzo personale in CC. Lo stesso vale se una persona con cui chatti prenota una chiamata dal link che le hai inviato e la sua azienda o il suo cognome corrisponde.

Se compare **Impossibile caricare la pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, tocca **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe su decisioni, richieste, piani o promesse, con i nomi di tutte le persone coinvolte. The Machine le riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno; entro poche ore se cambia qualcosa che la riguarda, per esempio una nuova scadenza o una richiesta ritirata.

Le informazioni vaghe vengono escluse; se non c’è nulla di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raggruppati sotto un’unica data con il relativo conteggio e si aprono insieme.

Modifica il riepilogo con **Modifica** per usare le parole che preferisci. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. Con **Lascia che lo scriva The Machine** puoi affidarle di nuovo il riepilogo.

La preparazione alle riunioni usa il riepilogo, ma solo le righe relative alla Fleet di lavoro o personale dell’attività. Rimane sulla tua Machine e il tuo team non può vederlo.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e spostamenti di progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future sono in cima, nella sezione **In arrivo**, dalla più vicina alla più lontana. **Mostra tutti i prossimi** mostra le altre. Ogni riunione indica chi vi ha partecipato, una sola volta per persona. Quelle con note o trascrizioni sono contrassegnate con **Note** o **Trascrizione**. Fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. Nella pagina, **Team** sopra la Cronologia mostra anche i contenuti condivisi dai colleghi, con il nome di chi li ha condivisi. **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre direttamente, dalla cronologia, dalla Ricerca, dalla Posta in arrivo o da un’attività, con il campo per scrivere in fondo. La risposta viene inviata nella stessa chat su LinkedIn, WhatsApp, Slack e servizi simili.

Un’email a cui puoi rispondere si apre nella conversazione, con il messaggio più recente aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

Una conversazione email mostra l’oggetto in grande in cima e ogni messaggio in una scheda, con il più recente in cima allo schermo. I messaggi meno recenti sono chiusi in una riga: toccane uno per aprirlo. I messaggi non letti restano aperti. Le conversazioni lunghe mostrano il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere il resto. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati sono mostrati in schede che puoi aprire o scaricare.

Tocca il nome, la foto o uno spazio vuoto nell’intestazione di una chat o di un’email per aprire **Info sulla conversazione**. Puoi trovare la stessa opzione anche in **Altre opzioni** (⋮). Sugli schermi touch, solo il controllo che tocchi viene evidenziato brevemente.

Nella Posta in arrivo su uno schermo largo, Info sulla conversazione si apre accanto alla conversazione. Sul telefono, si apre in una schermata separata. Scorri verso il basso per vedere le sezioni successive.

Info sulla conversazione mostra con chi stai parlando, il suo numero o indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività della conversazione (**Mostra completate** per quelle concluse), foto, file, link, persone e organizzazioni con i relativi domini.

Le voci collegate a un profilo nel Graph aprono la pagina corrispondente. Indietro ti riporta alla conversazione e alle informazioni che avevi aperto.

Una chat di gruppo, un canale o un’email inviata a più persone mostra in cima il proprio nome (un canale Slack appare come #nome). I gruppi WhatsApp e Telegram mostrano la loro foto, se disponibile. Info sulla conversazione elenca le persone che hanno scritto, dalla più recente, seguite dagli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali del mittente.

Nella Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Su uno schermo largo, l’elenco resta a sinistra e la conversazione si apre accanto. Usa le frecce Su e Giù per spostarti tra le conversazioni. Se non puoi rispondere, in fondo trovi il motivo.

In un [canale Slack o messaggio diretto di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione oppure scegli **Rispondi nella conversazione** sotto un messaggio. Chiudi la risposta nella conversazione con **×** per tornare al canale. Il messaggio compare in fondo dopo aver premuto **Invia**.

I tuoi messaggi WhatsApp mostrano [segni di spunta accanto all’ora](whatsapp.md#what-it-reads) quando il loro stato è noto. Le altre app non mostrano questi segni.

Nella Posta in arrivo affiancata, la conversazione email e la risposta sono al centro del riquadro. Se c’è spazio per tre colonne, **Info sulla conversazione** resta visibile a destra e quindi non la trovi nel menu **⋮**. Se apri una conversazione in una finestra separata, **Info sulla conversazione** è comunque disponibile nel menu.

Se il nome disponibile deriva solo dalla parte dell’indirizzo email prima della @, la Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o il Graph ne riconosce uno, viene mostrato quel nome.

Fai clic sul nome o sulla foto del mittente sopra un messaggio in chat, su un nome nell’intestazione di un’email o in **Info sulla conversazione**, oppure su una menzione con @ che The Machine riconosce. Se esiste un profilo, si apre nel Graph. Torna indietro per riprendere la lettura da dove l’avevi interrotta.

Se non esiste un profilo, il nome apre un menu che mostra l’indirizzo o il numero, se disponibile. **Messaggio** apre una conversazione individuale già esistente dallo stesso account, anche se non compare nell’elenco attuale della Posta in arrivo. **Nuova attività** crea un’attività con il suo nome. Premendo Invio o Spazio sul nome, il primo comando viene selezionato. Premi Esc per chiudere il menu.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito insieme a Caricamento… e, se non è possibile raggiungerla, a **Riprova**.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e sotto il nome dell’app. La conversazione occupa lo schermo, con i messaggi più recenti in fondo; scorri verso l’alto per vedere quelli meno recenti. Scrivi nel campo in fondo. Premi Invio o il pulsante rotondo di invio per spedire il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat restano sull’ultimo messaggio mentre vengono caricate le foto. Se stai leggendo messaggi più vecchi quando ne arriva uno nuovo, seleziona **Nuovi messaggi** per tornare in fondo.

Sul telefono, un messaggio si apre in una schermata separata. Tocca la freccia indietro in alto a sinistra o usa il comando Indietro del telefono per tornare all’elenco, nel punto in cui l’avevi lasciato.

Una risposta email funziona come in Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere: il cursore è già nel campo del testo. L’icona accanto ai nomi permette di passare da un’opzione all’altra. Scegli **Da** se hai più di un indirizzo. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere l’indirizzo oppure la sua × per rimuoverlo. La firma e l’email citata, dietro **•••**, compaiono sotto il testo.

Sul computer, la risposta si apre in una scheda sotto l’ultimo messaggio, con la conversazione ancora visibile sopra e la tua foto accanto. I nomi sono mostrati su una riga: fai clic per modificare i campi A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti o Inoltra e include **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta a schermo intero.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva ciò che hai scritto come bozza; l’icona del cestino la elimina. Puoi annullare con **Annulla** per qualche secondo.

Sul telefono, oppure dopo aver selezionato **Apri in una finestra separata**, la freccia indietro torna alla conversazione e salva in fondo ciò che hai scritto come bozza. Per eliminarla, scegli **Scarta bozza** dal menu ⋮.

Per inviare un file, premi la graffetta: nel campo WhatsApp o in cima a una risposta email. Sul telefono, la fotocamera accanto scatta una foto; in una chat si sposta mentre scrivi. Puoi inviare file su WhatsApp e via email; nelle altre chat puoi inviare solo testo. Ogni file compare sopra il campo, con una × per rimuoverlo. WhatsApp consente un file per messaggio e il testo che scrivi viene aggiunto sotto. Le email ne consentono fino a cinque.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Verrà inviata come nuova email, non nella conversazione, con il messaggio e i relativi allegati sotto il testo. Rimuovi un allegato con la sua ×.

Premi la scintilla (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviato nulla finché non premi Invia. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Per i messaggi a cui non puoi rispondere, trovi anche **Info sulla conversazione** e **Apri in**.

Nella Posta in arrivo e nella finestra di una conversazione, **Info sulla conversazione** è contrassegnato da una i cerchiata. Fuori dalla Posta in arrivo, il menu **⋮** offre anche **Apri in Posta in arrivo** se la conversazione è nella Posta in arrivo. Si apre lo stesso messaggio. Il pulsante Indietro del browser ti riporta alla pagina da cui hai aperto la conversazione.

Dopo aver premuto Invia, la conversazione resta aperta e il messaggio compare subito in fondo a destra, con "Invio in corso…" finché non viene inviato. Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per inviarlo di nuovo. Quando l’app sincronizza la risposta, sullo stesso messaggio compare l’ora di invio.

Se chiudi la finestra senza inviare, il testo resta salvato per la prossima volta. Compare in Attività, come qualsiasi messaggio inviato. Se non è possibile impostare **Invia più tardi** o inoltrare un messaggio, viene creata un’attività da cui puoi inviarlo.

**Rispondi** compare solo quando The Machine può inviare una risposta. Le riunioni, le notifiche e i messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e personale

Le schede **Lavoro** e **Personale** mostrano le persone in base al loro tipo, indicato nella pagina. La scelta che fai tu (**Modifica**) ha la precedenza. Altrimenti, la tua famiglia e i tuoi amici, e le persone che per te sono familiari o amici (come una moglie o un padre), sono considerati contatti personali, qualunque sia l’indirizzo da cui scrivono. Il tuo team non può vedere i contatti personali.

## Aggiungere una persona

Usa **Nuova persona** in cima alla sezione Persone o **+** nella barra superiore sul telefono. Inserisci un nome e, se li conosci, un indirizzo email e un’organizzazione. Se nel Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella esistente. **Aggiungi** apre la nuova pagina.

Una persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il suo primo messaggio la collega.

## Modificare una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, ruolo, organizzazione, città, LinkedIn, numeri di telefono e indirizzi email, il rapporto che vi lega e la categoria Lavoro o Personale. Il campo **Note** serve per annotare ciò che vuoi ricordare. Le note restano anche dopo un’unione. **Salva** conserva le modifiche, mentre **Annulla** lascia tutto com’era.

Le modifiche restano anche dopo un nuovo controllo dei suoi dati, nonché dopo **Unisci** e **Annulla**. Svuota un campo per riutilizzare il dato trovato automaticamente. Se svuoti il nome, viene ripristinato quello ricavato dai suoi messaggi.

Per cambiare la foto, fai clic su di essa: scegli **Carica un’immagine**, seleziona una foto trovata per quella persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e usa il cursore, la rotellina del mouse o il gesto di pizzicamento per ingrandirla o rimpicciolirla finché non entra tutta. Le foto grandi scattate con il telefono vengono ridotte e orientate correttamente. **Salva** mostra subito la nuova foto ovunque. La foto resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la loro pagina chiede se si tratta della stessa persona e in cima alla sezione Persone viene indicato il numero di possibili doppioni. **Rivedi** le mostra nella sezione **Stessa persona?**. **Unisci** le collega, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate definitivamente. La tua scelta resta visibile per qualche istante, poi la coppia scompare dall’elenco. L’elenco scompare quando non ci sono più casi da verificare.

Una persona con un indirizzo che assomiglia soltanto a uno che conosci, per esempio acme-corp.example e acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il solo nome non basta mai per unire persone di domini diversi, perché chiunque può inserirlo: due indirizzi di domini diversi vengono proposti solo se c’è un altro collegamento, per esempio le stesse persone in comune o un piccolo progetto. Per un nome di battesimo soltanto ("Sam" e "Sam Lee") serve altro, come la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome di battesimo tra domini diversi, come "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome di battesimo a una riunione creata da una chat, oppure l’indirizzo appartiene a una persona che già conoscevi e solo chi scrive in chat dice che è suo, ti verrà chiesto di confermare. The Machine non apre mai un link per verificarlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale con solo il nome in comune non vengono uniti automaticamente: vengono mostrati come un caso da verificare.

**Unisci tutti** unisce in una volta sola tutte le coppie dell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. Con **Annulla**, subito dopo, puoi separarle di nuovo tutte.

Per unire due persone manualmente, apri la pagina di una, poi scegli **⋯**, **Stessa persona di…** e seleziona l’altra. Nella pagina della persona unita, la sezione **Unita da** spiega il motivo e offre **Annulla** per separarle di nuovo.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e le informazioni che la tua Machine conosce su di lei vengono rimosse: il profilo, gli indirizzi, i dati trovati automaticamente, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, nemmeno tramite un’importazione o un’attività per i compleanni di Facebook con il suo nome o indirizzo. Non puoi annullare questa operazione.

## Email respinta

Quando un’email inviata a qualcuno viene respinta, accanto al suo indirizzo compare **Respinta** con la data, e un suo eventuale indirizzo alternativo viene messo in primo piano. Le nuove bozze non vengono inviate a quell’indirizzo se se ne conosce un altro. Se è l’unico indirizzo disponibile, il foglio di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email viene considerata respinta quando il server di posta indica che l’indirizzo non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. L’avviso scompare quando la persona ti scrive di nuovo da quell’indirizzo o quando un’email inviata lì va a buon fine.

## Ruolo e foto

Le persone con un indirizzo aziendale possono avere un ruolo, una foto, un profilo LinkedIn e una città, cercati come descritto in [Dati delle organizzazioni](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per trovare una foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa opzione in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

Questo disattiva anche la [ricerca sul web prima di una prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione dei siti web prima di una prima riunione e la ricerca sul web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Se la ricerca trova informazioni sulla persona, nella sua pagina compaiono anche la descrizione, da quando ricopre il ruolo attuale e i due ruoli precedenti. Anche la preparazione alle riunioni le usa, ma mostra la descrizione solo se la persona non ha una biografia propria.

Le connessioni si arricchiscono anche con le informazioni già lette dalle altre app: un ruolo, un numero di telefono e il fuso orario da Slack; una biografia e una città da X; un titolo e una foto da LinkedIn; i ruoli dai Contatti Google e da Salesflare; la foto di un contatto da Salesflare, se è salvata nel servizio. Passa il mouse sulla riga sotto il nome per vedere da dove proviene.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto WhatsApp e Telegram delle persone arrivano dalla sincronizzazione WhatsApp e dalla connessione alle chat Telegram: fino a 50 ricerche al giorno per ciascun servizio, solo per le persone già presenti nel Graph. I gruppi WhatsApp condividono il limite giornaliero. Quando salvi un’importazione dei compleanni di Facebook, viene aggiunta la foto del profilo di chi non ne ha una ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto di lavoro viene inclusa nel profilo condiviso della persona. Le foto dei Contatti Google, di WhatsApp, Telegram o Facebook, e quelle che hai modificato o rimosso, non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, inclusi gli alias, sono sempre tuoi e non corrispondono mai a un’altra persona nel Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**. Un’importazione salta la riga che ti riguarda.

La pagina Su di te elenca i tuoi indirizzi e la relativa origine. Puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare i tuoi contatti a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il suo rapporto con te

I ruoli che la tua Machine ricava dai tuoi messaggi compaiono nella pagina della persona, sotto **Per te**, con solo le parole che indicano il ruolo, come un titolo. Dire che qualcuno è il tuo commercialista o cliente non basta: serve anche una conferma da parte tua, per esempio nei tuoi messaggi o nelle riunioni con quella persona. Non devi confermare nulla. Se il dato è sbagliato, puoi correggerlo con **Modifica** nella sua pagina o con **⋯** accanto alla voce in **Modifiche recenti**. La Machine impara dalle tue modifiche.

## Cosa sa di una persona

Le informazioni su una persona sono nella sua pagina, sotto **Informazioni note**; la sezione Apprendimento contiene quelle generali. **Aggiungi** permette di aggiungerne un’altra con parole tue. Ogni informazione ha un menu:

- **Modifica** la modifica direttamente.
- **Non riguarda** la persona e la riporta tra le informazioni generali, in **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, aperta sopra la cronologia di una persona, un’organizzazione o un progetto, elenca ciò che la tua Machine ha modificato o imparato: un ruolo, il luogo di lavoro, il rapporto tra due persone, un’informazione o lo spostamento di un progetto. Ogni riga mostra la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, usa **⋯** per correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone. In cima all’elenco compare anche **4 persone aggiornate oggi**, con i relativi nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, un’organizzazione o un progetto crea un’attività che la riguarda.
