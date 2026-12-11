---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungerle, modificarle, unirle o eliminarle.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f8da60a83ad4a3ee
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altri invii non aggiungono nessuno finché non rispondi. Li trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazione funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

## La pagina di una persona

Inizia con la foto, il nome, il ruolo, l’organizzazione e la località, seguiti da una riga che riassume i tuoi contatti ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con formule come "adesso", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più vecchi viene mostrata una data. Passaci sopra con il puntatore per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un elemento per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno**, con la fonte (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che ruolo ha per te, se è un contatto di lavoro o personale e a quale Fleet di famiglia o Fleet appartiene, con **Vedi in Fleet**.
- **Anche su**: gli altri canali su cui parli con questa persona. **Slack** apre il suo profilo su Slack o la conversazione più recente che avete avuto lì.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un indirizzo email di lavoro e il suo indirizzo personale in Cc. Succede anche quando una persona con cui chatti prenota una chiamata dal link che le hai inviato lì e la sua azienda o il suo cognome corrispondono.

Se compare **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, usa **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe su decisioni, domande, piani e promesse, con i nomi di tutti. The Machine le riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e verifica ogni riga prima di mostrarla. Di solito una volta al giorno; entro poche ore se cambia qualcosa che le riguarda, per esempio una nuova scadenza o una richiesta ritirata.

Le righe vaghe vengono omesse. Se non c’è niente di specifico da dire, non viene mostrato alcun riepilogo. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raccolti sotto un’unica data, con il loro numero, e si aprono insieme.

Usa **Modifica** per riscriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** ripristina la versione di The Machine.

La preparazione delle riunioni lo usa, ma solo per le righe relative a quell’attività, di Lavoro o Personale. Rimane sulla tua Machine; il team non la vede.

## Cronologia

Ogni pagina di una persona o organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e cambiamenti ai progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi precedenti.

Le riunioni future sono in cima, sotto **In arrivo**, dalla più vicina in poi. **Mostra tutti i prossimi** mostra anche le altre. Una riunione indica chi ha partecipato, una sola volta per persona. Se ci sono note o una trascrizione, compare **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono personali: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la Cronologia aggiunge i contenuti condivisi dai colleghi, indicando chi li ha condivisi; **Miei** mostra solo i tuoi.

### Rispondi dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla Ricerca, dalla Posta in arrivo o da un’attività, con il campo di testo in fondo. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e così via.

Un’email a cui puoi rispondere si apre nella sua conversazione, con il messaggio più recente aperto. Sotto trovi **Rispondi**, **Rispondi a tutti** e **Inoltra**. La risposta viene inserita nella conversazione, con i campi **A** e **Oggetto** già compilati.

In una conversazione email, l’oggetto appare in grande in cima e ogni messaggio è mostrato in una scheda, con il più recente in cima allo schermo. I messaggi più vecchi sono ridotti a una riga: toccane uno per aprirlo. I messaggi non letti restano aperti. Nelle conversazioni lunghe vengono mostrati il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere il resto. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati appaiono in schede da aprire o scaricare.

Tocca il nome, la foto o uno spazio vuoto nell’intestazione di una chat o di un’email per aprire **Info sulla conversazione**. Puoi trovarle anche in **Altre opzioni** (⋮). Sui touchscreen, solo il controllo che premi viene evidenziato brevemente.

Nella Posta in arrivo, sugli schermi larghi, le Info sulla conversazione si aprono accanto alla conversazione. Sul telefono si aprono in una schermata separata. Scorri verso il basso per vedere le sezioni successive.

Le Info sulla conversazione mostrano con chi stai parlando, il suo numero o indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività della conversazione (**Mostra completate** per quelle concluse), foto, file, link, persone e organizzazioni con i relativi domini.

Le voci con un profilo Graph aprono la pagina corrispondente. Indietro ti riporta alla conversazione e alle eventuali informazioni che avevi aperto.

Un gruppo, un canale o un’email indirizzata a più persone mostra in cima il proprio nome (un canale Slack come #nome). I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Le Info sulla conversazione elencano le persone che hanno scritto, dalla più recente, seguite dagli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali del mittente.

Nella Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprire la conversazione allo stesso modo. Sugli schermi larghi l’elenco resta a sinistra e la conversazione si apre accanto. Usa Su e Giù per spostarti tra le conversazioni. Se non puoi rispondere, in fondo trovi il motivo.

In un [canale Slack o DM di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione oppure scegli **Rispondi nella conversazione** su un messaggio. Chiudi la risposta nella conversazione con **×** per tornare al canale. Il tuo messaggio appare in fondo dopo aver premuto **Invia**.

I messaggi WhatsApp che invii mostrano [i segni di spunta di consegna e lettura](whatsapp.md#what-it-reads) accanto all’ora. Le altre app non mostrano questi segni.

Nella Posta in arrivo affiancata, la conversazione email e la risposta sono centrate nel pannello della conversazione. Se c’è spazio per tre colonne, **Info sulla conversazione** resta visibile a destra, quindi non la troverai nel menu **⋮**. Una conversazione aperta in una finestra separata mostra comunque **Info sulla conversazione** nel menu.

Se l’unico nome disponibile proviene dalla parte dell’indirizzo email che precede @, la Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o nel Graph c’è un nome noto, viene mostrato quel nome.

Fai clic sul nome o sulla foto di chi ha inviato un messaggio in chat, su un nome nell’intestazione di un’email o in **Info sulla conversazione**, oppure su una menzione @ riconosciuta da The Machine. Se esiste un profilo, si apre nel Graph. Torna indietro per riprendere la lettura da dove l’avevi lasciata.

Se non esiste un profilo, facendo clic sul nome si apre un menu con l’indirizzo o il numero, se disponibili. **Messaggio** apre una conversazione individuale esistente dallo stesso account, anche se non compare nell’elenco attuale della Posta in arrivo. **Nuova attività** crea un’attività con il suo nome. Premendo Invio o Spazio sul nome, il primo comando viene selezionato. Premi Esc per chiudere il menu.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione appare subito con Caricamento… e, se non è possibile raggiungerla, compare **Riprova**.

Una chat ha l’aspetto di un’app di chat. In alto trovi la foto o le iniziali della persona accanto all’icona dell’app, il suo nome e, sotto, il nome dell’app. La conversazione occupa lo schermo, con i messaggi più recenti in fondo; scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat restano sul messaggio più recente mentre si caricano le foto. Se stai leggendo messaggi più vecchi quando ne arriva uno, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre in una schermata separata. Tocca la freccia indietro in alto a sinistra o usa il comando Indietro del telefono per tornare all’elenco, nel punto in cui l’avevi lasciato.

Una risposta email ha l’aspetto di una risposta in Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere, con il cursore già nel campo di testo. L’icona accanto ai nomi permette di passare da una modalità all’altra. Se hai più di un indirizzo, scegli **Da**. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo o il relativo × per rimuoverlo. La firma e l’email citata, nascoste dietro **•••**, vengono aggiunte sotto il testo.

Sul computer, la risposta si apre in una scheda sotto l’ultimo messaggio, con la conversazione ancora sopra e la tua foto accanto. I nomi sono su una sola riga: fai clic per modificare A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti e Inoltra. Contiene anche **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta a schermo intero.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva ciò che hai scritto come bozza; l’icona del cestino la elimina. Puoi annullare per alcuni secondi con **Annulla**.

Sul telefono, o dopo aver scelto **Apri in una finestra separata**, la freccia indietro ti riporta alla conversazione e salva ciò che hai scritto come bozza in fondo. Per eliminarla, scegli **Scarta bozza** dal menu ⋮.

Per inviare un file, premi la graffetta: nel campo WhatsApp o in cima a una risposta email. Sul telefono, la fotocamera accanto scatta una foto; in una chat si sposta mentre scrivi. Puoi inviare file su WhatsApp e via email; nelle altre chat puoi inviare solo testo. Ogni file appare sopra il campo, con una × per rimuoverlo. WhatsApp accetta un file per messaggio e il testo che scrivi viene inserito sotto. Un’email può avere fino a cinque file.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Viene inviata come nuova email, non nella conversazione, con il messaggio e gli allegati sotto il tuo testo. Rimuovi un allegato con la relativa ×.

Premi la stellina (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviato nulla finché non premi Invia. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e così via) e **Invia più tardi**. Anche un messaggio a cui non puoi rispondere mostra **Info sulla conversazione** e **Apri in** in quel menu.

Nella Posta in arrivo e in una finestra della conversazione, **Info sulla conversazione** è indicato da una i cerchiata. Fuori dalla Posta in arrivo, il menu **⋮** offre anche **Apri in Posta in arrivo** se la conversazione si trova nella Posta in arrivo. Si apre lì lo stesso messaggio. Il pulsante Indietro del browser ti riporta alla pagina da cui proveniva la conversazione.

Dopo aver premuto Invia, la conversazione resta aperta e il messaggio appare subito in basso a destra, con "Invio in corso…" finché non viene inviato. Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per inviarlo di nuovo. Il messaggio resta nella conversazione quando la riapri, prima ancora che l’app si sincronizzi.

Se chiudi la finestra senza inviare, il testo viene salvato per la prossima volta. Compare in Attività come qualsiasi messaggio che invii. Se non è possibile programmare **Invia più tardi** o inoltrare un messaggio, questo resta in un’attività e puoi inviarlo da lì.

**Rispondi** compare solo dove The Machine può inviare la risposta. Le riunioni, le notifiche e i messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al tipo indicato nella loro pagina. La scelta che fai tu (**Modifica**) ha la precedenza. Altrimenti, i membri della tua famiglia e i tuoi amici, e le persone che per te sono familiari o amici (una moglie, un padre), sono considerati personali, a prescindere dall’indirizzo da cui scrivono. Il tuo team non vede mai i contatti personali.

## Aggiungere una persona

**Nuova persona** in cima alla sezione Persone, oppure **+** nella barra in alto sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel Graph esiste già una persona simile, il modulo la mostra per prima, così puoi aprire quella pagina. **Aggiungi** apre la nuova pagina.

Una persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il suo primo messaggio la collega alla conversazione.

## Modificare una persona

**Modifica**, in cima alla sua pagina, permette di cambiare nome, ruolo, organizzazione, località, profilo LinkedIn, numeri di telefono e indirizzi email, che ruolo ha per te e se è un contatto di lavoro o personale. Il campo **Note** serve a ricordare ciò che vuoi; le note restano anche dopo le unioni. **Salva** conserva le modifiche, **Annulla** lascia tutto com’era.

Le modifiche restano anche quando i dettagli vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello dei suoi messaggi.

Per cambiare la foto, fai clic su di essa: **Carica un’immagine**, scegli una delle foto trovate oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e usa il cursore, la rotellina del mouse o un gesto di avvicinamento o allontanamento per regolare lo zoom, finché l’intera foto rientra. Le foto grandi scattate con il telefono vengono ridotte automaticamente e orientate correttamente. **Salva** mostra subito la nuova foto ovunque. Resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la loro pagina chiede se si tratta della stessa persona e in cima alla sezione Persone indica quante possibili corrispondenze ci sono. **Rivedi** le mostra sotto **Stessa persona?**. **Unisci** le associa, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate in modo definitivo. La tua scelta viene mostrata per un momento sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da controllare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, come acme-corp.example rispetto ad acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per associare due persone con domini diversi, perché chiunque può scriverlo. Due indirizzi con domini diversi vengono proposti solo se c’è un altro collegamento, per esempio le stesse persone o un progetto di dimensioni ridotte. Per un nome proprio da solo ("Sam" e "Sam Lee") serve qualcosa in più: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo stesso nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi gli altri tuoi indirizzi in **Impostazioni**, alla voce [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome proprio tra domini diversi, come "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome proprio in una riunione creata da una chat, o se l’indirizzo appartiene a una persona che già conoscevi e solo la persona in chat dice che è il suo, ti viene chiesto di confermare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale con solo un nome in comune non vengono associati automaticamente: compaiono come una coppia da verificare.

**Unisci tutti** unisce in un colpo solo tutte le coppie dell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. Subito dopo, **Annulla** le separa di nuovo tutte.

Per unire due persone manualmente, apri la pagina di una, poi scegli **⋯**, **Stessa persona di…** e seleziona l’altra. La pagina della persona risultante mostra il motivo sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine conosce su di lei vengono rimosse: la sua scheda, gli indirizzi, i dettagli trovati, i messaggi che avete scambiato solo voi due e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, nemmeno tramite un’importazione o un’attività sui compleanni di Facebook che contiene il suo nome o indirizzo. L’operazione non può essere annullata.

## Email respinta

Quando un’email inviata a una persona viene respinta, il suo indirizzo mostra **Respinto** con la data e, se ne esiste un altro, questo viene messo al primo posto. Le nuove bozze non vengono mai inviate all’indirizzo respinto se ne è noto un altro. Se è l’unico indirizzo, un avviso compare nella schermata di invio, ma puoi comunque inviare l’email.

Un’email viene considerata respinta quando il server di posta segnala che l’indirizzo non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. Lo stato viene rimosso quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene consegnata.

## Ruolo e foto

Le persone con un indirizzo aziendale hanno un ruolo, una foto, un profilo LinkedIn e una città, cercati come i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca riceve solo il loro nome e il dominio aziendale. Per trovare una foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare la funzione in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

Così si interrompe anche la [ricerca sul web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione interrompe anche la consultazione dei siti web prima della prima riunione e la ricerca sul web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Quando trova le informazioni, la pagina mostra anche la descrizione, da quando la persona ricopre il ruolo attuale e i due ruoli precedenti. Anche la preparazione delle riunioni le usa; mostra la descrizione solo quando la persona non ha una biografia propria.

Le informazioni sui tuoi contatti si arricchiscono con quelle che hanno già fornito: un ruolo, un numero di telefono e il fuso orario da Slack; una biografia e una località da X; un titolo e una foto da LinkedIn; i ruoli dai Contatti Google e da Salesflare; e la foto di un contatto da Salesflare, se il servizio la conserva. Passa il puntatore sulla riga sotto il nome per vedere da dove proviene.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto WhatsApp e Telegram delle persone provengono dalla sincronizzazione WhatsApp e dal collegamento alle chat Telegram: fino a 50 ricerche al giorno per ciascun servizio, solo per le persone già presenti nel Graph. I gruppi WhatsApp condividono il limite giornaliero. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona che non ne ha una quando la salvi ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto di lavoro viene condivisa insieme alla scheda della persona. Le foto dei Contatti Google, WhatsApp, Telegram o Facebook, così come quelle che hai modificato o rimosso, non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non vengono mai considerati persone nel Graph. Se cerchi te stesso o aggiungi una persona usando uno dei tuoi indirizzi, si apre **Su di te**; un’importazione salta la tua riga.

La sezione Su di te elenca i tuoi indirizzi e la fonte di ciascuno. Puoi modificarli in **Impostazioni**, nella sezione Account. Per condividere il tuo contatto con un collega o un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il suo ruolo per te

I ruoli che la tua Machine ricava dai tuoi messaggi compaiono nella sua pagina, sotto **Per te**, con solo le parole che indicano il ruolo, come un titolo. Dire di essere il tuo commercialista o cliente non basta: servono anche elementi dal tuo lato, come i tuoi messaggi o le riunioni con quella persona. Non serve aspettare che tu confermi. Se c’è un errore, correggilo con **Modifica** nella sua pagina o con **⋯** sulla relativa riga in **Modifiche recenti**. The Machine impara dalle tue modifiche.

## Cosa sa di una persona

Le informazioni su una persona si trovano nella sua pagina, sotto **Informazioni note**; Apprendimento contiene quelle più generali. **Aggiungi** permette di aggiungerne un’altra con parole tue. Ogni informazione ha un menu:

- **Modifica** la cambia direttamente.
- **Non riguarda** quella persona la rende di nuovo un’informazione generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione richiusa subito sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o imparato: un ruolo, il luogo di lavoro, il legame tra due persone, un fatto o un cambiamento di progetto. Ogni riga indica la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, il relativo **⋯** permette di correggerla subito: **Modifica**, **Rimuovi**, **Non riguarda** quella persona o **Annulla** per ripristinare la posizione precedente di un progetto. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone. In cima all’elenco, **4 persone aggiornate oggi** indica i loro nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda.
