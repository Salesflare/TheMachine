---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1f1cc930c8d88e4f
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altri messaggi automatici non aggiungono nessuno finché non rispondi. Li trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazione funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche se le scrivi.

## La pagina di una persona

Inizia con foto, nome, ruolo, organizzazione e città, e una riga su come siete in contatto ("Vi sentite ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente appare come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più vecchi viene mostrata una data. Passaci sopra per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un elemento per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che ruolo ha per te, se è un contatto di Lavoro o Personale e la tua Fleet di famiglia o Fleet di lavoro, con **Vedi in Fleet**.
- **Anche su**: gli altri luoghi in cui vi sentite. **Slack** apre la persona in Slack o la conversazione più recente che avete avuto lì.
- **Persone** e **Progetti** a cui partecipa, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come completata** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono uniti automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un indirizzo email di lavoro con il suo indirizzo personale in CC. Lo stesso succede se una persona con cui chatti prenota una chiamata dal link che le hai inviato e la sua azienda o il cognome corrispondono.

Se la pagina mostra **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, usa **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

Alcune brevi righe in cima alla pagina di una persona: decisioni, domande, piani o promesse, con i nomi di tutti. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla prima ogni riga. Di solito una volta al giorno; entro poche ore se cambia qualcosa che la riguarda, come una nuova scadenza o una richiesta ritirata.

Le righe vaghe vengono tralasciate; se non c’è niente di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raggruppati sotto un’unica data con il relativo conteggio e si aprono insieme.

**Modifica** il riepilogo per usare le tue parole. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** per affidarle di nuovo il riepilogo.

Le preparazioni delle riunioni usano il riepilogo, ma solo le righe relative a quel task, di Lavoro o Personale. Rimane sulla tua Machine; il team non lo vede.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, dalla più recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat di WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti dei progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future sono in cima, sotto **In arrivo**, dalla più vicina; **Mostra tutti i prossimi** mostra le altre. Una riunione indica chi vi ha partecipato, una sola volta per persona. Se ha note o una trascrizione, mostra **Note** o **Trascrizione**: selezionale per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la Cronologia aggiunge i contenuti condivisi dai colleghi, ognuno con l’indicazione di chi l’ha condiviso; **Miei** mostra solo i tuoi.

### Rispondi dalla cronologia

Seleziona un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla Ricerca, dalla Posta in arrivo o da un’attività, con il campo di testo in fondo. La risposta viene inviata nella stessa chat, su LinkedIn, WhatsApp, Slack e servizi simili.

Un’email a cui puoi rispondere si apre nella sua conversazione, con l’ultimo messaggio aperto e **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

In una conversazione email, l’oggetto appare grande in alto e ogni messaggio è mostrato come una scheda, con il più recente in cima allo schermo. I messaggi più vecchi sono compressi in una riga: toccane uno per aprirlo. I messaggi non letti rimangono aperti. Nelle conversazioni lunghe vengono mostrati il primo e l’ultimo messaggio; seleziona **altri messaggi** per vedere il resto. Tocca **a …** sotto il mittente per visualizzare Da, A, Cc e la data. Gli allegati appaiono come schede da aprire o scaricare.

Tocca il nome, la foto o uno spazio vuoto nell’intestazione di una chat o di un’email per aprire **Info sulla conversazione**. Puoi trovarle anche sotto **Altre opzioni** (⋮). Sui touchscreen, solo il controllo che premi viene evidenziato brevemente.

Nella Posta in arrivo su uno schermo ampio, le Info sulla conversazione si aprono accanto alla conversazione. Sul telefono si aprono in una schermata a parte. Scorri verso il basso per vedere le sezioni successive.

Le Info sulla conversazione mostrano con chi stai parlando, il suo numero o indirizzo e il canale, **Profilo** e **Nuova attività**. Sotto trovi le attività (**Mostra completate** per quelle concluse), foto, file, link, persone e organizzazioni con i rispettivi domini.

Ogni elemento apre la propria pagina. Indietro riporta alle Info sulla conversazione, al punto in cui eri, e poi alla conversazione. Anche il nome del mittente in una conversazione email apre la sua pagina. Le persone che Graph non riconosce vengono mostrate senza link.

Un gruppo, un canale o un’email inviata a più persone mostra il proprio nome in alto (un canale Slack appare come #nome). I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Le Info sulla conversazione elencano prima le persone che hanno scritto, dalla più recente, poi gli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali del mittente.

Nella Posta in arrivo, seleziona una riga o premi Invio per aprire la conversazione allo stesso modo. Su uno schermo ampio, l’elenco rimane a sinistra e la conversazione si apre accanto. Con Freccia su e Freccia giù puoi spostarti tra le conversazioni. Se non puoi rispondere, in fondo trovi il motivo.

In un [canale Slack o messaggio diretto di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione oppure scegli **Rispondi nella conversazione** su un messaggio. Chiudi la risposta nel thread con **×** per tornare al canale. Il messaggio appare in fondo dopo aver premuto **Invia**.

Se l’unico nome disponibile è quello ricavato dalla parte di un indirizzo email prima di @, la Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Un nome visualizzato dalla fonte o un nome già noto in Graph viene comunque mostrato come nome.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione appare subito con Caricamento… e **Riprova** se non è possibile raggiungerla.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e, sotto, l’app. La conversazione occupa lo schermo, con i messaggi più recenti in fondo; scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat rimangono sull’ultimo messaggio mentre si caricano le foto. Se stai leggendo messaggi meno recenti quando ne arriva uno nuovo, seleziona **Nuovi messaggi** per tornare in fondo.

Sul telefono, un messaggio si apre in una schermata a parte. Tocca la freccia indietro in alto a sinistra o usa il comando Indietro del telefono per tornare all’elenco, al punto in cui eri.

Una risposta email ha l’aspetto di una risposta in Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere, con il cursore già nel campo di testo. L’icona prima dei nomi consente di passare da un’opzione all’altra. Scegli **Da** se hai più di un indirizzo. La freccia accanto ad **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo oppure il relativo × per rimuoverlo. La firma e l’email citata, dietro **•••**, compaiono sotto il testo.

Sul computer, la risposta si apre in una scheda sotto l’ultimo messaggio, con la conversazione ancora visibile sopra e la tua foto accanto. I nomi appaiono su una riga: selezionala per modificare A, Cc e Ccn.

Il menu all’inizio consente di scegliere Rispondi, Rispondi a tutti o Inoltra e include **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta in una finestra a tutto schermo.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva quello che hai scritto come bozza; l’icona del cestino la elimina, con **Annulla** disponibile per alcuni secondi.

Sul telefono, o dopo aver scelto **Apri in una finestra separata**, la freccia indietro torna alla conversazione e salva quello che hai scritto come bozza alla fine. Per eliminarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o in cima a una risposta email. Sul telefono, la fotocamera accanto scatta una foto; in una chat si sposta mentre scrivi. I file si possono inviare con WhatsApp e via email; le altre chat inviano solo testo. Ogni file appare sopra il campo, con un × per rimuoverlo. WhatsApp consente un file per messaggio e il testo che scrivi viene aggiunto sotto. Un’email può contenere fino a cinque file.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Verrà inviata come nuova email, non nella conversazione, con l’email e i relativi allegati sotto il testo. Rimuovi un allegato con il suo ×.

Premi il simbolo scintilla (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviato nulla finché non premi Invia. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Per un messaggio a cui non puoi rispondere, trovi anche **Info sulla conversazione** e **Apri in**.

Dopo aver premuto Invia, la conversazione rimane aperta e il messaggio appare subito in basso a destra, con "Invio in corso…" finché non viene inviato. Se l’invio non riesce, appare **Non inviato**: premi **Riprova** per inviarlo di nuovo. Il messaggio rimane nella conversazione anche se la riapri più tardi, prima che l’app stessa lo sincronizzi.

Se chiudi la finestra senza inviare, il testo viene salvato per la prossima volta. Appare in Attività come qualsiasi altro messaggio che invii. Se non è possibile programmare **Invia più tardi** o un inoltro, il messaggio rimane in un’attività, da cui puoi inviarlo.

**Rispondi** appare solo dove The Machine può inviare una risposta. Le riunioni, le notifiche e i messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al tipo indicato nella loro pagina. La tua scelta (**Modifica**) ha la precedenza. In caso contrario, i membri della tua famiglia e i tuoi amici, e le persone che sono familiari o amici per te (una moglie, un padre), sono considerati contatti personali, indipendentemente dall’indirizzo da cui scrivono. Il tuo team non vede mai i contatti personali.

## Aggiungere una persona

**Nuova persona** in cima alla sezione Persone oppure **+** nella barra superiore sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo te la mostra per prima, così puoi aprire quella pagina. **Aggiungi** apre la nuova pagina.

La persona che aggiungi rimane, anche se non ci sono ancora messaggi. Il suo primo messaggio verrà associato alla sua pagina.

## Modificare una persona

**Modifica**, in cima alla sua pagina, consente di cambiare nome, ruolo, organizzazione, città, LinkedIn, numeri di telefono e indirizzi email, che ruolo ha per te e se è un contatto di Lavoro o Personale. Il campo **Note** serve a ricordare quello che vuoi; le note rimangono anche dopo le unioni. **Salva** conserva le modifiche, **Annulla** lascia tutto com’era.

Le modifiche rimangono anche quando i dati vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello ricavato dai suoi messaggi.

Per cambiare la foto, selezionala: scegli **Carica un’immagine**, una foto trovata per la persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e usa il cursore, la rotellina del mouse o il gesto di pizzicamento per ingrandirla o rimpicciolirla finché non entra tutta nell’inquadratura. Le foto grandi scattate con il telefono vengono ridotte e orientate correttamente. **Salva** mostra subito la nuova foto ovunque. Rimane sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la loro pagina chiede se si tratta della stessa persona e in cima alla sezione Persone appare il numero di possibili duplicati. **Rivedi** le apre sotto **Stessa persona?**. **Unisci** le unisce, insieme a tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate definitivamente. Per un momento, la tua risposta appare sulla coppia, che poi scompare dall’elenco. Quando non ci sono più coppie da valutare, l’elenco scompare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, come acme-corp.example e acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per unire persone con domini diversi, perché chiunque può inserirlo: due indirizzi su domini diversi vengono proposti solo se c’è un altro elemento che li collega, come le stesse persone o un piccolo progetto. Per far corrispondere solo un nome proprio ("Sam" e "Sam Lee") serve qualcosa in più: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome a un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Quando corrisponde solo il nome proprio su domini diversi, come "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome proprio di una persona invitata a una riunione partendo da una chat, oppure se l’indirizzo appartiene a una persona che già conoscevi e solo la persona nella chat dice che è suo, ti verrà chiesto di confermare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno in comune solo un nome non vengono uniti automaticamente: vengono mostrati come coppia da valutare.

**Unisci tutti** unisce subito tutte le coppie dell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. Subito dopo puoi usare **Annulla** per separarle di nuovo.

Per unire due persone manualmente, apri una delle pagine, poi **⋯**, **Stessa persona di…** e scegli l’altra persona. Nella pagina della persona unita trovi il motivo sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e le informazioni che la tua Machine conosce su di lei vengono rimosse: la scheda, gli indirizzi, i dati cercati, i messaggi che avete scambiato solo voi due e le note che la riguardano.

Le attività che la riguardano rimangono, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, nemmeno con un’importazione o un’attività dei compleanni di Facebook che riporti il suo nome o indirizzo. L’operazione non può essere annullata.

## Email non recapitate

Quando un’email inviata a una persona non viene recapitata, il suo indirizzo mostra **Non recapitata** con la data e, se è noto un altro indirizzo, quest’ultimo appare per primo. Le nuove bozze non vengono mai inviate all’indirizzo non recapitato se ne è noto un altro. Se è l’unico indirizzo disponibile, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un indirizzo risulta non recapitato quando il server di posta segnala che non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. L’avviso scompare se la persona scrive di nuovo da quell’indirizzo o se un’email inviata lì viene recapitata.

## Ruolo e foto

Alle persone con un indirizzo aziendale vengono associati un ruolo, una foto, un profilo LinkedIn e una città, cercati come i [dati dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il nome e il dominio aziendale. Per la foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare la ricerca in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

In questo modo disattivi anche la [ricerca sul web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione dei siti web prima della prima riunione e la ricerca sul web (vedi [Preparati alle riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova informazioni sulla persona, nella sua pagina appaiono anche la descrizione, da quando ricopre il ruolo attuale e i due ruoli precedenti. Anche le preparazioni le usano, ma mostrano la descrizione solo se la persona non ha una biografia propria.

Le tue connessioni si arricchiscono con le informazioni già disponibili: un ruolo, un numero di telefono e il fuso orario da Slack; una biografia e una città da X; un titolo professionale e una foto da LinkedIn; ruoli da Contatti Google e Salesflare; e la foto di un contatto da Salesflare, se il servizio ne conserva una. Passa il cursore sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto WhatsApp e Telegram delle persone arrivano dalla sincronizzazione di WhatsApp e dalla connessione alle chat Telegram: fino a 50 ricerche al giorno per ciascun servizio, solo per le persone già presenti nel tuo Graph. I gruppi WhatsApp condividono il limite giornaliero. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona che non ne ha una quando la salvi ([Routine](routines.md)). Le foto rimangono sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto di lavoro viene aggiunta alla scheda condivisa della persona. Non vengono mai condivise le foto da Contatti Google, WhatsApp, Telegram o Facebook, né quelle che hai modificato o rimosso.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non vengono mai considerati persone nel tuo Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**; durante un’importazione la tua riga viene ignorata.

Su di te elenca i tuoi indirizzi e la relativa origine; puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare i tuoi dati di contatto a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Che ruolo ha per te

I ruoli che la tua Machine rileva nei messaggi appaiono nella pagina della persona, sotto **Per te**, insieme alle sole parole che indicano il ruolo, come un titolo. Dire di essere il tuo commercialista o cliente non basta: serve anche qualcosa da parte tua, come i tuoi messaggi o le riunioni con quella persona. Non devi confermare nulla. Se un’informazione è sbagliata, puoi correggerla con **Modifica** nella sua pagina oppure con **⋯** sulla relativa riga in **Modifiche recenti**. La tua Machine impara dalle modifiche.

## Cosa sa di una persona

Le informazioni sulla persona si trovano nella sua pagina, sotto **Informazioni note**; in Apprendimento trovi quelle più generali. **Aggiungi** per salvare altre informazioni con parole tue. Ogni informazione ha un menu:

- **Modifica** per cambiarla direttamente.
- **Non riguarda** la persona per riportarla tra le informazioni generali, in **Apprendimento**, **Fatti**.
- **Rimuovi** per eliminarla ovunque.

## Modifiche recenti

**Modifiche recenti**, chiuse subito sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o imparato: un ruolo, dove lavora una persona, il legame tra due persone, un’informazione o un aggiornamento di un progetto. Ogni riga mostra la data e la fonte; seleziona la fonte per leggere il messaggio.

Se una riga è sbagliata, puoi correggerla direttamente dal menu **⋯**: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** visualizza le altre.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone e il messaggio **4 persone aggiornate oggi** in cima all’elenco mostra chi è stato aggiornato. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, un’organizzazione o un progetto crea un’attività che la riguarda.
