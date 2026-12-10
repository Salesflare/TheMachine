---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2421849026b1dece
---
Tutte le persone con cui sei in contatto, dalla più vicina, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altre comunicazioni non aggiungono nessuno finché non rispondi. Le trovi sotto Mittenti nascosti, sotto l’elenco: **Mostra come persona** ne aggiunge una. Campi, tag e importazione funzionano allo stesso modo in tutti e tre gli elenchi, e ogni elenco ha i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

## La pagina di una persona

Inizia con la foto, il nome, il titolo, l’organizzazione e il luogo della persona, seguiti da una riga che spiega come siete in contatto ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti meno recenti viene mostrata una data. Passaci sopra con il puntatore per vedere la data esatta. Più sotto trovi:

- **Contatto**: i suoi numeri di telefono e indirizzi email. Tocca un numero o un indirizzo per chiamare o scrivere, oppure **Copia**. Qui trovi anche il suo **Compleanno**, con l’origine dell’informazione (Google contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: cosa rappresenta per te, se è un contatto di lavoro o personale e la tua Fleet di famiglia o di lavoro, con **Vedi in Fleet**.
- **Anche su**: gli altri luoghi in cui parli con questa persona. **Slack** la apre in Slack oppure mostra la tua conversazione più recente su Slack.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (le promesse da entrambe le parti, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono collegati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un indirizzo email di lavoro con il suo indirizzo personale in Cc. Succede anche quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e la sua azienda o il suo cognome corrisponde.

Se compare **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, usa **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe su cosa è stato deciso, chiesto, pianificato o promesso, con i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e verifica ogni riga prima di mostrarla. Di solito una volta al giorno, oppure entro poche ore quando cambia qualcosa che riguarda quella persona, per esempio una nuova scadenza o una richiesta ritirata.

Le informazioni vaghe vengono escluse. Se non c’è niente di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raggruppati sotto un’unica data, con il loro numero, e si aprono insieme.

**Modifica** il riepilogo per esprimerti a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** per affidarle di nuovo il riepilogo.

La preparazione alle riunioni usa questo riepilogo, ma solo le righe relative a quell’attività, Lavoro o Personale. Resta sulla tua Machine e il tuo team non può vederlo.

## Cronologia

Ogni pagina di persona e organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future sono in cima, sotto **In arrivo**, dalla più vicina alla più lontana. **Mostra tutti i prossimi** mostra le altre. Per ogni riunione sono indicate le persone presenti, una sola volta ciascuna. Le riunioni con note o trascrizione riportano **Note** o **Trascrizione**; fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la Cronologia aggiunge i contenuti condivisi dai tuoi colleghi, indicando chi li ha condivisi; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre nella chat stessa, dalla cronologia, dalla Ricerca, dalla Posta in arrivo o da un’attività, con il campo di testo in fondo. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e servizi simili.

Un’email a cui puoi rispondere si apre nella sua conversazione, con il messaggio più recente aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

In una conversazione email, l’oggetto è in evidenza in alto e ogni messaggio è mostrato in una scheda, con il più recente in cima allo schermo. I messaggi meno recenti sono compressi in una riga: toccane uno per aprirlo. I messaggi non letti restano aperti. Le conversazioni lunghe mostrano il primo e l’ultimo messaggio; fai clic su **messaggi precedenti** per vedere gli altri. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati sono mostrati in schede che puoi aprire o scaricare.

Tocca la parte superiore di una chat o di un’email, come in WhatsApp, per aprire **Info sulla conversazione**: con chi è, il suo numero o indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività (**Mostra completate** per quelle terminate), le foto, i file e i link contenuti nei messaggi, le persone e tutte le organizzazioni associate a loro nel Graph, con i relativi domini.

Ogni elemento apre la propria pagina. Indietro ti riporta a Info sulla conversazione nel punto in cui eri, poi alla conversazione. Anche il nome del mittente in una conversazione email apre la sua pagina. Le persone che il Graph non conosce ancora sono mostrate senza link.

Un gruppo, un canale o un’email indirizzata a più persone mostra in alto il gruppo con il suo nome, per esempio un canale Slack come #nome, non il nome o la foto di chi ha scritto per ultimo. In un gruppo Telegram viene mostrata la foto del gruppo. Le sue informazioni elencano tutte le persone che hanno scritto, dalla più recente, poi gli altri membri di WhatsApp, Telegram o Slack, in ordine alfabetico. Ogni messaggio mostra la foto del mittente o le sue iniziali.

Nella Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla nello stesso modo. Su uno schermo largo, l’elenco resta a sinistra e la conversazione si apre accanto; con le frecce Su e Giù puoi passare da una conversazione all’altra.

Una chat si presenta come in un’app di messaggistica. In alto ci sono la foto o le iniziali della persona con l’icona dell’app, il suo nome e, sotto, il nome dell’app. La conversazione occupa lo schermo, con il messaggio più recente in fondo; scorri verso l’alto per vedere quelli meno recenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Sul telefono, un messaggio si apre in una schermata a sé. Tocca la freccia indietro in alto a sinistra oppure usa il comando Indietro del telefono per tornare all’elenco nel punto in cui eri.

Una risposta a un’email si presenta come in Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere: il cursore è già nel campo di testo. L’icona prima dei nomi permette di passare da un’opzione all’altra. Scegli **Da** se hai più di un indirizzo. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo oppure × per rimuoverlo. La tua firma e l’email citata, dietro **•••**, vengono aggiunte sotto il testo.

La freccia indietro torna alla conversazione e salva quello che hai scritto come bozza in fondo. Per eliminarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o in cima a una risposta email. Sul telefono, la fotocamera accanto alla graffetta scatta una foto; in una chat si sposta mentre scrivi. Puoi inviare file su WhatsApp e via email; le altre chat inviano solo testo. Ogni file compare sopra il campo con una × per rimuoverlo. WhatsApp consente un file per messaggio, e il testo che scrivi viene aggiunto sotto. Un’email può contenere fino a cinque file.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Verrà inviata come nuova email, non nella conversazione, con l’email e i relativi allegati sotto il tuo testo. Rimuovi un allegato con la relativa ×.

Premi la scintilla (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviato nulla finché non premi Invia. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Anche un messaggio a cui non puoi rispondere ha le opzioni **Info sulla conversazione** e **Apri in**.

Se chiudi la finestra senza inviare, il testo viene salvato per la prossima volta. Compare in Attività come qualsiasi messaggio inviato. Se non può essere inviato, resta in un’attività e puoi inviarlo da lì.

**Rispondi** compare solo quando The Machine può inviare la risposta. Le riunioni, le notifiche e i messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** mostrano le persone in base al tipo indicato nella loro pagina. La scelta che fai tu (**Modifica**) ha la precedenza. Altrimenti, la tua famiglia e i tuoi amici, e le persone che sono parenti o amiche per te (una moglie, un padre), sono classificate come Personale, a prescindere dall’indirizzo da cui scrivono. Il tuo team non vede i contatti personali.

## Aggiungere una persona

Usa **Nuova persona** in cima alla sezione Persone o **+** nella barra superiore sul telefono. Inserisci un nome e, se li hai, un’email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella pagina. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il suo primo messaggio viene collegato alla pagina.

## Modificare una persona

**Modifica**, in cima alla sua pagina, permette di cambiare il nome, il titolo, l’organizzazione, il luogo, LinkedIn, i numeri di telefono e gli indirizzi email, cosa rappresenta per te e se è un contatto di Lavoro o Personale. Il campo **Note** serve per annotare ciò che vuoi ricordare; le note vengono mantenute anche dopo un’unione. **Salva** conserva le modifiche; **Annulla** lascia tutto com’era.

Le tue modifiche vengono mantenute anche quando i dati vengono cercati di nuovo, e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello presente nei suoi messaggi.

Per cambiare la foto, fai clic su di essa: scegli **Carica un’immagine**, una foto trovata per quella persona oppure **Rimuovi foto**. Prima di salvare, ritagliala: trascinala per spostarla nel cerchio e usa il cursore, la rotellina del mouse o un gesto di avvicinamento o allontanamento per ingrandirla o ridurla finché entra tutta nel cerchio. Le foto grandi scattate con il telefono vengono ridotte e orientate correttamente. **Salva** aggiorna la foto ovunque, subito. La foto resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la loro pagina chiede se sono la stessa persona e in cima alla sezione Persone viene indicato quante possibili duplicazioni ci sono. **Rivedi** le mostra sotto **Stessa persona?**. **Unisci** le collega, insieme a tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate definitivamente. Per un po’, la tua scelta compare sulla coppia; poi la coppia scompare dall’elenco. L’elenco scompare quando non ci sono più casi da verificare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, come acme-corp.example e acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il solo nome non basta mai per collegare due persone che usano domini diversi, perché chiunque può digitare un nome: due indirizzi su domini diversi vengono proposti solo se c’è un altro elemento che li collega, come le stesse persone in comune o un piccolo progetto. Se corrisponde solo il nome proprio ("Sam" e "Sam Lee"), serve qualcosa in più: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo stesso nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, alla voce [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome proprio tra domini diversi, come "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome proprio per una riunione creata da una chat, oppure se l’indirizzo appartiene a qualcuno che già conoscevi e solo la persona nella chat dice che è suo, ti viene chiesto di verificare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai collegato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno in comune solo il nome non vengono collegati automaticamente: vengono mostrati come un caso da verificare.

**Unisci tutti** unisce in una volta tutte le coppie dell’elenco, tranne quelle contrassegnate con **Non è la stessa**. **Annulla** subito dopo le separa di nuovo.

Per unire due persone manualmente, apri la pagina di una, poi scegli **⋯**, **Stessa persona di…** e seleziona l’altra. La pagina della persona risultante indica il motivo sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine conosce su di lei vengono rimosse: la sua scheda, gli indirizzi, i dati cercati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, neanche tramite un’importazione o un’attività sui compleanni di Facebook con il suo nome o indirizzo. Non puoi annullare l’operazione.

## Indirizzo non valido

Quando un’email inviata a una persona non viene recapitata, il suo indirizzo viene contrassegnato come **Non recapitata**, con la data, e un suo altro indirizzo viene messo in cima. Le nuove bozze non vengono mai inviate a quell’indirizzo se ne conosci un altro. Se è l’unico, un avviso compare nella schermata di invio, ma puoi comunque inviare l’email.

Un indirizzo viene contrassegnato quando il server di posta segnala che non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. Il contrassegno viene rimosso quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene recapitata.

## Titolo professionale e foto

Le persone con un indirizzo aziendale hanno un titolo professionale, una foto, LinkedIn e la città, cercati come descritto in [Dati dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per la foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa funzione in **Impostazioni**, alla voce Sicurezza: **Cerca i contatti di lavoro**.

Così si disattiva anche la [ricerca sul web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione dei siti web prima di una prima riunione e la ricerca sul web (vedi [Pronti per le riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova informazioni sulla persona, la sua pagina mostra anche la descrizione, da quanto tempo ricopre il ruolo attuale e i due ruoli precedenti. Anche la preparazione alle riunioni usa queste informazioni, ma mostra la descrizione solo se la persona non ha una biografia propria.

Le informazioni sui tuoi contatti si arricchiscono anche con ciò che le app hanno già trovato: un titolo, un numero di telefono e il fuso orario da Slack; una biografia e un luogo da X; un titolo professionale e una foto da LinkedIn; titoli professionali da Google contacts e Salesflare; e la foto di un contatto da Salesflare, se il servizio ne conserva una. Passa il puntatore sulla riga sotto il nome per vedere da dove proviene l’informazione.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai titoli professionali e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram arrivano tramite la sincronizzazione di WhatsApp e la connessione alle chat Telegram: fino a 50 al giorno per ciascun servizio, solo per le persone già presenti nel tuo Graph. Non viene inviato loro nulla. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona che non ne ha una quando la salvi ([Routine](routines.md)). Tutto resta sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto di lavoro viene aggiunta alla scheda condivisa della persona. Le foto da Google contacts, WhatsApp, Telegram o Facebook, e quelle che hai modificato o rimosso, non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non vengono mai considerati una persona nel tuo Graph. Se cerchi te o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**; durante un’importazione, la tua riga viene ignorata.

Su di te mostra i tuoi indirizzi e la loro origine. Puoi modificarli in **Impostazioni**, alla voce Account. Per inviare il tuo contatto a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Cosa rappresenta per te

I ruoli che la tua Machine rileva nei tuoi messaggi compaiono nella pagina della persona sotto **Per te**, insieme solo alle parole che indicano il ruolo, come un titolo. Dire di essere il tuo commercialista o cliente non basta: serve anche qualcosa da parte tua, per esempio i tuoi messaggi o le tue riunioni con quella persona. Non ti viene chiesto di confermare. Se un ruolo è sbagliato, correggilo con **Modifica** nella sua pagina oppure con **⋯** sulla relativa riga in **Modifiche recenti**. The Machine impara dalle tue modifiche.

## Cosa sa di una persona

Le informazioni su una persona si trovano nella sua pagina, sotto **Informazioni note**; Apprendimento conserva quelle generali. **Aggiungi** ti permette di aggiungere un’informazione con parole tue. Ogni informazione ha un menu:

- **Modifica** la cambia direttamente.
- **Non riguarda** quella persona e la trasforma di nuovo in un’informazione generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione compressa subito sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o imparato: un ruolo, dove lavora una persona, il legame tra due persone, un’informazione o uno spostamento di progetto. Ogni riga mostra la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, puoi correggerla direttamente con **⋯**: **Modifica**, **Rimuovi**, **Non riguarda** quella persona oppure **Annulla** per riportare un progetto dov’era. Vengono mostrate tre righe; **Mostra altro** apre le altre.

Una persona che la tua Machine ha aggiornato oggi è contrassegnata da un puntino nell’elenco Persone, e il messaggio **4 persone aggiornate oggi** in cima all’elenco indica chi sono. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda.
