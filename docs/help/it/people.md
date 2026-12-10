---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f78ab9daf196f6fe
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, ricavate dai tuoi messaggi e dalle tue riunioni. Newsletter, ricevute e altri invii non aggiungono nessuno finché non rispondi. Li trovi sotto Mittenti nascosti, in fondo all’elenco: **Mostra come persona** aggiunge qualcuno. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla relativa organizzazione, non a una persona, anche dopo che le hai scritto.

## La pagina di una persona

In alto trovi la foto, il nome, il titolo, l’organizzazione e il luogo, oltre a una riga che indica come siete in contatto («Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott»). Il contatto recente è indicato con formule come «proprio ora», «3 ore fa», «ieri» o «3 giorni fa»; per i contatti meno recenti viene mostrata una data. Passaci sopra con il puntatore per vedere la data esatta. Più sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca uno di questi per chiamare o scrivere, oppure **Copia**. Qui trovi anche **Compleanno** e la relativa fonte (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che rapporto hai con questa persona, se è un contatto di lavoro o personale e a quale Fleet di famiglia o Fleet appartiene, con **Vedi in Fleet**.
- **Anche su**: gli altri canali in cui parlate. **Slack** apre la persona in Slack o la vostra conversazione più recente su Slack.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (le promesse di entrambi, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un’email di lavoro con il suo indirizzo personale in copia. Succede anche quando una persona con cui chatti prenota una chiamata dal link che le hai inviato lì e la sua azienda o il suo cognome corrisponde.

Se compare **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, tocca **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe su decisioni, domande, piani o promesse, con i nomi di tutte le persone coinvolte. The Machine le riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno; entro poche ore se cambia qualcosa che riguarda quella persona, per esempio una nuova scadenza o una richiesta ritirata.

Le righe vaghe vengono escluse. Se non c’è niente di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raggruppati sotto un’unica data, con il numero di messaggi, e si aprono insieme.

Tocca **Modifica** per riscriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** ripristina la versione di The Machine.

La preparazione alle riunioni usa queste informazioni, ma solo le righe relative all’ambito dell’attività, Lavoro o Personale. Rimangono sulla tua Machine, il team non le vede.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi di Zoom, conversazioni di Intercom (con **Apri in Intercom**), chat di WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future compaiono in cima sotto **In arrivo**, dalla più vicina in poi. **Mostra tutti i prossimi** mostra le altre. Per ogni riunione, ogni partecipante compare una sola volta. Quelle con note o trascrizione riportano **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la Cronologia aggiunge i contenuti condivisi dai colleghi e indica chi li ha condivisi; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla Ricerca o dalla Posta in arrivo, con il campo di testo in fondo. La risposta viene inviata nella stessa chat su LinkedIn, WhatsApp, Slack e così via. Un’email a cui puoi rispondere si apre nella conversazione, con **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto il messaggio più recente. La risposta viene inviata nella stessa conversazione, con **A** e **Oggetto** già compilati.

Le conversazioni email lunghe si aprono mostrando in cima il messaggio più recente e, tra i messaggi, il primo e l’ultimo. Fai clic su **messaggi precedenti** tra i due per vedere gli altri.

Tocca la parte superiore di una chat o di un’email, come in WhatsApp, per aprire **Info sulla conversazione**: con chi stai parlando, il suo numero o indirizzo e il canale, **Profilo** e **Nuova attività**. Più sotto trovi le attività della conversazione (tocca **Mostra completate** per quelle concluse), le foto, i file e i link inclusi nei messaggi, le persone e tutte le organizzazioni che il Graph associa a loro, con i rispettivi domini.

Ogni persona si apre nella sua pagina. Torna alla conversazione con il pulsante Indietro. Puoi aprire una persona anche facendo clic sul suo nome in una conversazione email. Le persone che il Graph non conosce ancora sono mostrate senza link.

Nei gruppi, nei canali e nelle email inviate a più persone, in cima viene mostrato il gruppo, non la foto di un singolo partecipante. Le relative informazioni elencano chi ha scritto nel gruppo. Accanto a ogni messaggio compare la foto del mittente o le sue iniziali.

Nella Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Su uno schermo largo, l’elenco rimane a sinistra e la conversazione si apre accanto. Usa i tasti freccia Su e Giù per spostarti tra le conversazioni.

Le chat hanno l’aspetto di quelle delle app di messaggistica. In alto trovi la foto o le iniziali della persona, l’icona dell’app, il suo nome e, sotto, l’app. La conversazione occupa lo schermo, con il messaggio più recente in fondo; scorri verso l’alto per leggere quelli precedenti. Scrivi nel campo in fondo. Premi Invio o il pulsante rotondo di invio per mandare il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Sul telefono, un messaggio si apre a schermo intero. Tocca la freccia indietro in alto a sinistra o usa il pulsante Indietro del telefono per tornare all’elenco da cui l’hai aperto.

Le risposte email hanno l’aspetto di quelle in un’app di posta. In alto trovi l’oggetto, seguito dalla conversazione, così puoi leggerla. Per rispondere, tocca **Rispondi**, **Rispondi a tutti** o **Inoltra** sotto la conversazione. Usa la freccia accanto a **A** per aggiungere Cc e Ccn. Per rimuovere qualcuno, tocca la sua ×; per aggiungerlo, digita un indirizzo. La firma appare sotto il testo e, come nelle app di posta, l’email a cui rispondi viene citata sotto. Tocca **•••** per visualizzarla.

Per inviare un file, tocca la graffetta: nel campo di WhatsApp o nella barra degli strumenti delle email. Sul telefono, il pulsante della fotocamera accanto alla graffetta scatta una foto; nelle chat si sposta mentre scrivi. Puoi inviare file tramite WhatsApp ed email; le altre chat consentono solo l’invio di testo. Ogni file compare sopra il campo, con una × per rimuoverlo. WhatsApp consente un file per messaggio e il testo che scrivi viene inserito sotto. Per le email puoi allegare fino a cinque file.

Tocca **Inoltra** sotto una conversazione email per inviarla a qualcun altro. Verrà inviata come nuova email, non nella conversazione originale, con il messaggio e i relativi allegati sotto il tuo testo. Per rimuovere un allegato, tocca la × accanto al file.

Tocca il pulsante con la scintilla (**Crea una bozza per me**) per creare una bozza da modificare. Non viene inviato nulla finché non tocchi il pulsante di invio. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e così via) e **Invia più tardi**. Per un messaggio a cui non puoi rispondere, il menu contiene comunque **Info sulla conversazione** e **Apri in**.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Compare in Attività come qualsiasi messaggio che invii. Se non può essere inviato, rimane in un’attività, così puoi inviarlo da lì.

**Rispondi** compare solo quando The Machine può inviare la risposta. Riunioni, notifiche e messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** mostrano le persone in base al Tipo indicato nella loro pagina. La scelta che fai tu (**Modifica**) ha la precedenza. In caso contrario, la tua famiglia e i tuoi amici, e chi è un familiare o un amico per te (come una moglie o un padre), vengono considerati contatti personali, qualunque sia l’indirizzo da cui scrivono. Il team non vede mai i contatti personali.

## Aggiungere una persona

Tocca **Nuova persona** in cima alla sezione Persone oppure **+** nella barra superiore sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel tuo Graph è già presente una persona simile, il modulo la mostra per prima, così puoi aprire la scheda esistente. **Aggiungi** apre la nuova pagina.

La persona che aggiungi rimane anche se non ci sono ancora messaggi. Il suo primo messaggio viene associato alla scheda.

## Modificare una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, titolo, organizzazione, luogo, LinkedIn, numeri di telefono e indirizzi email, il rapporto che hai con quella persona e se è un contatto di lavoro o personale. Il campo **Note** serve per annotare ciò che vuoi ricordare; le note vengono conservate anche quando unisci le schede. **Salva** conserva le modifiche, mentre **Annulla** le annulla.

Le modifiche vengono conservate anche quando i dati vengono cercati di nuovo e dopo aver usato **Unisci** o **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello usato nei suoi messaggi.

Per cambiare la foto, fai clic su quella attuale e scegli **Carica un’immagine**, una foto trovata per quella persona o **Rimuovi foto**. La foto rimane sulla tua Machine.

## Unire due persone

Quando due schede potrebbero appartenere alla stessa persona, nella pagina compare una domanda e in cima alla sezione Persone viene mostrato il numero di possibili doppioni. Tocca **Rivedi** per visualizzarli sotto **Stessa persona?**. **Unisci** crea una sola scheda con tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** mantiene le schede separate. La tua risposta compare per un momento sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da controllare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, come acme-corp.example rispetto ad acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per unire due persone di domini diversi, perché chiunque può scriverlo. Due indirizzi con domini diversi vengono proposti solo se c’è un altro elemento in comune, per esempio le stesse persone o un progetto di piccole dimensioni. Per un nome proprio soltanto («Sam» e «Sam Lee») serve un altro elemento: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Se l’unico dato in comune è il nome proprio, come «Sam» e «Sam Lee», le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se il nome proprio è l’unico dato in comune con una persona incontrata in una riunione prenotata da una chat, oppure se l’indirizzo appartiene a una persona che già conoscevi e solo chi scrive in chat dice che è suo, ti verrà chiesto di confermare. The Machine non apre mai un link per verificarlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno solo un nome in comune non vengono uniti automaticamente: vengono mostrati come una domanda da verificare.

**Unisci tutti** unisce in una volta tutte le coppie nell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. Tocca **Annulla** subito dopo per separarle di nuovo tutte.

Per unire due persone manualmente, apri una delle loro pagine, tocca **⋯**, scegli **Stessa persona di…** e seleziona l’altra. Nella pagina della persona unita trovi i motivi dell’unione sotto **Unita da**, con **Annulla** per separare di nuovo le schede.

## Eliminare una persona definitivamente

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine conosce su di lei vengono rimosse: la scheda, gli indirizzi, i dettagli trovati, i messaggi scambiati solo tra voi due e le note che la riguardano.

Le attività che la riguardano rimangono, ma il suo nome viene rimosso. La persona non verrà aggiunta di nuovo, neanche tramite un’importazione o un’attività dei compleanni di Facebook con il suo nome o indirizzo. L’operazione non può essere annullata.

## Email respinte

Quando un’email inviata a una persona viene respinta, accanto al suo indirizzo compare **Respinta** con la data; se è noto un altro suo indirizzo, questo viene mostrato per primo. Le nuove bozze non vengono mai inviate all’indirizzo respinto se ne è noto un altro. Se è l’unico indirizzo disponibile, il foglio di invio ti avvisa, ma puoi comunque procedere.

Un’email viene considerata respinta quando il server di posta segnala che l’indirizzo non esiste o dopo 3 errori temporanei nell’arco di una settimana. L’avviso scompare se la persona scrive di nuovo da quell’indirizzo o se riesci a inviarle un’email.

## Titolo professionale e foto

Per le persone con un indirizzo aziendale, vengono cercati titolo professionale, foto, profilo LinkedIn e città, come spiegato in [Dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca riceve solo il loro nome e il dominio dell’azienda. Per trovare una foto, Gravatar riceve un hash del loro indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare la ricerca in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

Così facendo si disattiva anche la [ricerca sul web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione del sito web prima della prima riunione e la ricerca sul web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Se la ricerca trova informazioni sulla persona, nella sua pagina vengono mostrate anche la descrizione personale, la data d’inizio del ruolo attuale e i due ruoli precedenti. Le preparazioni alle riunioni usano anche queste informazioni, ma mostrano la descrizione personale solo se la persona non ha una biografia propria.

Le informazioni sui tuoi contatti si arricchiscono anche con ciò che è già disponibile: titolo, telefono e fuso orario da Slack; biografia e luogo da X; titolo e foto da LinkedIn; titoli professionali da Contatti Google e Salesflare; e la foto di un contatto da Salesflare, se il servizio la conserva. Passa il puntatore sulla riga sotto il nome per vedere da dove proviene l’informazione.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai titoli professionali e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram vengono aggiunte tramite la sincronizzazione di WhatsApp e la connessione alle chat di Telegram: fino a 50 al giorno per ciascun servizio, solo per le persone già presenti nel tuo Graph. Non viene inviato loro nulla. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo delle persone senza foto quando la salvi ([Routine](routines.md)). Tutto rimane sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto professionale accompagna la scheda condivisa di una persona. Non vengono condivise le foto da Contatti Google, WhatsApp, Telegram o Facebook, né quelle che hai modificato o rimosso.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre associati a te e mai a una persona del tuo Graph. Se cerchi te o aggiungi una persona usando uno dei tuoi indirizzi, si apre **Su di te**. Durante un’importazione, la tua riga viene ignorata.

La sezione Su di te elenca i tuoi indirizzi e la relativa provenienza. Puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare i tuoi contatti a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Che rapporto hai con una persona

I ruoli che la tua Machine individua nei messaggi compaiono nella sua pagina sotto **Per te**, insieme alle sole parole che indicano quel ruolo, come un titolo. Dire di essere il tuo commercialista o cliente non basta: serve anche un riscontro da parte tua, per esempio nei tuoi messaggi o nelle riunioni con quella persona. Non devi confermare nulla. Se qualcosa non va, puoi correggerlo con **Modifica** nella sua pagina oppure con **⋯** sulla relativa riga in **Modifiche recenti**. Le tue modifiche aiutano la Machine a imparare.

## Cosa sa di una persona

Le informazioni su una persona si trovano nella sua pagina, sotto **Informazioni note**; Apprendimento conserva quelle generali. Tocca **Aggiungi** per aggiungere un’informazione usando parole tue. Ogni informazione ha un menu:

- **Modifica** la cambia direttamente.
- **Non riguarda** quella persona: l’informazione torna generica, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

La sezione **Modifiche recenti**, compressa subito sopra la cronologia di una persona, organizzazione o progetto, mostra ciò che la tua Machine ha modificato o imparato: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o uno spostamento di progetto. Ogni riga indica la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga non è corretta, usa **⋯** per modificarla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** quella persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** visualizza le restanti.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone. In cima all’elenco compare anche **4 persone aggiornate oggi**, con i loro nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività**, nel menu **⋯** di una persona, un’organizzazione o un progetto, crea un’attività che li riguarda.
