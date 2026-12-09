---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f8fedb30a059c70b
---
Tutte le persone con cui sei in contatto, dalla più vicina in poi, in base ai tuoi messaggi e alle riunioni. Newsletter, ricevute e altre email inviate in massa non aggiungono nessuno finché non rispondi. Le trovi sotto Mittenti nascosti, in fondo all’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) è associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

## Pagina di una persona

Inizia con la foto, il nome, il ruolo, l’organizzazione e la città, seguiti da una riga che spiega come siete in contatto ("Vi sentite ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto più recente è indicato come "ora", "3 ore fa", "ieri" o "3 giorni fa"; per quelli più vecchi viene mostrata una data. Passaci sopra con il mouse per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Toccane uno per chiamare o scrivere, oppure **Copia** per copiarlo. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Google Contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: cosa rappresenta per te, se è un contatto di lavoro o personale e se fa parte della tua Fleet o della tua famiglia, con **Vedi in Fleet**.
- **Anche su**: gli altri luoghi in cui parli con questa persona. **Slack** la apre in Slack o mostra la tua conversazione più recente con lei.
- Le **Persone** e i **Progetti** di cui fa parte, le cose **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come fatto** e **Lascia perdere**) e la **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un indirizzo email di lavoro con il suo indirizzo personale in CC. Oppure quando una persona con cui chatti prenota una chiamata usando il link che le hai inviato lì, e l’azienda o il cognome corrispondono.

Se una pagina mostra **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, usa **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

Poche righe in cima alla pagina di una persona, con decisioni, richieste, piani o promesse e i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno; entro poche ore se cambia qualcosa che riguarda quella persona, per esempio una nuova scadenza o una richiesta ritirata.

Le frasi vaghe vengono omesse. Se non c’è niente di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raggruppati sotto un’unica data, con il numero di messaggi, e si aprono insieme.

Usa **Modifica** per riscriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** ripristina la versione di The Machine.

La preparazione alle riunioni usa il riepilogo, ma solo le righe relative al contesto di quell’attività (Lavoro o Personale). Resta sulla tua Machine, il tuo team non può vederlo.

## Cronologia

Ogni pagina di una persona o organizzazione ha una cronologia, ordinata dalla più recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future compaiono in cima, sotto **In arrivo**, dalla più vicina in poi. **Mostra tutti i prossimi** mostra le altre. Una riunione indica chi vi ha partecipato, una sola volta per persona. Se ci sono note o una trascrizione, mostra **Note** o **Trascrizione**. Fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la Cronologia aggiunge ciò che hanno condiviso i colleghi, indicando la fonte di ogni elemento; **Miei** mostra solo i tuoi.

### Rispondi dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla ricerca o dalla Posta in arrivo, con il campo di testo in fondo. La risposta viene inviata nella stessa chat su LinkedIn, WhatsApp, Slack e altre app simili. Un’email a cui puoi rispondere si apre nella conversazione, con **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto il messaggio più recente. La risposta viene inserita nella stessa conversazione, con **A** e **Oggetto** già compilati.

Una lunga conversazione email si apre mostrando in cima il messaggio più recente e visualizzando il primo e l’ultimo messaggio. Fai clic su **messaggi precedenti** tra i due per vedere gli altri.

Fai clic sulla foto o sul nome in una chat per aprire la persona nel Graph. Fai clic sulla riga sotto il nome, o sotto l’oggetto di un’email, per vedere le **Info sulla conversazione**: persone, organizzazioni, progetti e attività. Ognuno apre la propria pagina; con Indietro torni alla conversazione. Anche il nome del mittente in una conversazione email apre la sua pagina. Le persone che il Graph non conosce ancora vengono mostrate senza link.

Nella Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Su uno schermo ampio, l’elenco resta a sinistra e la conversazione si apre accanto. Usa Su e Giù per passare da una conversazione all’altra.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e l’app sotto. La conversazione occupa lo schermo, con il messaggio più recente in fondo; scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in fondo. Premi Invio o il pulsante rotondo di invio per mandare il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio crea una nuova riga e la tastiera si apre solo quando tocchi il campo.

Sul telefono, un messaggio si apre in una schermata dedicata. Tocca la freccia indietro in alto a sinistra o usa il tasto Indietro del telefono per tornare all’elenco da cui eri partito.

Una risposta email ha l’aspetto di un’app di posta. L’oggetto è in cima e la conversazione viene mostrata per prima, così puoi leggerla. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** sotto la conversazione per scrivere. Usa la freccia accanto a **A** per aggiungere CC e CCN. Rimuovi una persona con la sua × oppure digita un indirizzo per aggiungerla. La firma viene inserita sotto il testo, mentre l’email a cui stai rispondendo è citata sotto, come nelle app di posta. Premi **•••** per visualizzarla.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o nella barra degli strumenti di un’email. Sul telefono, la fotocamera accanto alla graffetta scatta una foto; si sposta mentre scrivi. Ogni file compare sopra il campo, con una × per rimuoverlo. WhatsApp consente un file per messaggio e il testo che scrivi compare sotto. Un’email può avere fino a cinque file.

Premi **Inoltra** sotto una conversazione email per inviarla a qualcun altro. Viene inviata come nuova email, non nella conversazione, con l’email originale e i relativi allegati sotto il tuo testo. Rimuovi un allegato con la sua ×.

Premi il simbolo scintilla (**Crea una bozza per me**) per creare una bozza da modificare. Non viene inviato nulla finché non premi il pulsante di invio. Il menu **⋮** in alto a destra contiene **Apri in** per aprire il messaggio nell’app (WhatsApp, Gmail e altre) e **Invia più tardi**. Anche per un messaggio a cui non puoi rispondere trovi **Apri in** nello stesso menu.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Compare in Attività come qualsiasi messaggio inviato. Se non è possibile inviarlo, resta in un’attività, da cui puoi mandarlo.

**Rispondi** compare solo quando The Machine può inviare la risposta. Le riunioni, le notifiche e i messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** mostrano le persone in base al Tipo indicato sulla loro pagina. Se hai scelto tu (**Modifica**), quella scelta ha la precedenza. Altrimenti, la tua famiglia e i tuoi amici, oltre ai familiari e agli amici per te (come una moglie o un padre), sono considerati personali, a prescindere dall’indirizzo da cui scrivono. Il tuo team non vede i contatti personali.

## Aggiungi una persona

Usa **Nuova persona** in cima alla sezione Persone o **+** nella barra in alto sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire la sua pagina invece di crearne una nuova. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta anche se non ci sono ancora messaggi. Il suo primo messaggio viene associato alla sua pagina.

## Modifica una persona

**Modifica**, in cima alla sua pagina, ti permette di cambiare nome, ruolo, organizzazione, località, LinkedIn, numeri di telefono, indirizzi email, relazione con te e impostazione Lavoro o Personale. Il campo **Note** serve a ricordare ciò che vuoi; le note restano anche dopo le unioni. **Salva** conserva le modifiche, mentre **Annulla** lascia tutto com’era.

Le tue modifiche vengono conservate anche quando i dettagli vengono cercati di nuovo, e dopo aver usato **Unisci** o **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello presente nei messaggi.

Per cambiare la foto, fai clic su di essa e scegli **Carica un’immagine**, seleziona una foto trovata per quella persona oppure **Rimuovi foto**. La foto resta sulla tua Machine.

## Unisci due persone

Se due persone potrebbero essere la stessa, la loro pagina ti chiede se lo sono e in cima alla sezione Persone viene indicato il numero di possibili doppioni. **Rivedi** le mostra sotto **Stessa persona?**. **Unisci** le riunisce, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate. La tua risposta resta visibile per un po’ sulla coppia, poi questa scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da controllare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, come acme-corp.example rispetto a acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per unire persone di domini diversi, perché chiunque può scriverlo. Due indirizzi con domini diversi vengono proposti solo se c’è un altro collegamento, per esempio se hanno contatti in comune o fanno parte di un progetto di piccole dimensioni. Per un nome di battesimo soltanto ("Sam" e "Sam Lee") serve qualcosa in più: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Non viene mai proposta una persona che usa il tuo stesso nome con un indirizzo che non è tuo. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome di battesimo e i domini sono diversi, come per "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome di battesimo con quello di una riunione creata da una chat, oppure se l’indirizzo appartiene a una persona che già conoscevi e solo la persona in chat dice che è suo, ti viene chiesto di confermare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno in comune solo un nome non vengono associati automaticamente: vengono mostrati come coppia da controllare.

**Unisci tutti** unisce in una volta tutte le coppie dell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. **Annulla** subito dopo le separa di nuovo.

Per unire due persone manualmente, apri una delle due pagine, poi scegli **⋯**, **Stessa persona di…** e seleziona l’altra persona. La pagina della persona unita mostra il motivo sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Elimina una persona definitivamente

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine conosce su di lei vengono rimosse: la sua scheda, gli indirizzi, i dettagli trovati, i messaggi che vi siete scambiati solo tra voi e le note che la riguardano.

Le attività che la coinvolgono restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, nemmeno tramite un’importazione o un’attività per i compleanni di Facebook che contiene il suo nome o indirizzo. L’operazione non si può annullare.

## Email respinta

Quando un’email inviata a una persona viene respinta, il suo indirizzo mostra **Respinta** con la data e viene data la precedenza a un suo altro indirizzo. Le nuove bozze non vengono mai inviate a quell’indirizzo se ne è noto un altro. Se è l’unico indirizzo, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email risulta respinta quando il server di posta segnala che l’indirizzo non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. Lo stato viene rimosso quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene recapitata.

## Ruolo e foto

Per le persone con un indirizzo aziendale vengono cercati ruolo, foto, LinkedIn e città, come descritto in [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per la foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa funzione in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

Questo disattiva anche la [ricerca sul Web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione dei siti web prima della prima riunione e la ricerca sul Web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Se la ricerca trova informazioni, la pagina mostra anche la descrizione personale, da quanto tempo la persona ricopre il ruolo attuale e i due ruoli precedenti. Le preparazioni alle riunioni usano anch’esse queste informazioni, ma la descrizione personale viene inclusa solo se la persona non ha una propria biografia.

Le informazioni sui tuoi contatti si arricchiscono con quelle già lette da altre app: ruolo, telefono e fuso orario da Slack; biografia e città da X; titolo professionale e foto da LinkedIn; ruoli da Google Contacts e Salesflare; e la foto di un contatto da Salesflare, se è salvata lì. Passa il mouse sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram vengono aggiunte tramite la sincronizzazione di WhatsApp e la connessione alle chat di Telegram: fino a 50 al giorno per app, solo per persone già presenti nel tuo Graph. Non viene inviato loro nulla. Quando salvi un’importazione dei compleanni di Facebook, viene aggiunta la foto del profilo di chi non ne ha una ([Routine](routines.md)). Tutto resta sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia della foto di lavoro viene inclusa nel profilo condiviso di una persona. Le foto da Google Contacts, WhatsApp, Telegram o Facebook, così come quelle che hai cambiato o rimosso, non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, inclusi gli alias, sono sempre tuoi e non vengono mai considerati una persona nel tuo Graph. Se cerchi te stesso o aggiungi una persona usando uno dei tuoi indirizzi, si apre **Su di te**. Le importazioni escludono la tua scheda.

Su di te mostra i tuoi indirizzi e la relativa fonte. Per modificarli, vai in **Impostazioni**, nella sezione Account. Per inviare i tuoi contatti a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Cosa rappresenta per te

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona, sotto **Per te**, con le sole parole che indicano il ruolo, come un titolo. Dire di essere il tuo commercialista o cliente non basta: serve anche un riscontro da parte tua, per esempio nei tuoi messaggi o nelle riunioni con quella persona. Non è necessario confermare. Se un’informazione è sbagliata, correggila con **Modifica** nella sua pagina o con **⋯** sulla riga corrispondente in **Modifiche recenti**. The Machine impara dalle tue modifiche.

## Cosa sa di una persona

Le informazioni su una persona si trovano nella sua pagina, sotto **Informazioni note**; Apprendimento raccoglie quelle generali. Usa **Aggiungi** per aggiungerne una con parole tue. Ogni informazione ha un menu:

- **Modifica** la cambia direttamente.
- **Non riguarda** la persona la riporta tra le informazioni generali, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione comprimibile subito sopra la cronologia di una persona, organizzazione o progetto, mostra cosa è cambiato o cosa la tua Machine ha imparato: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o un aggiornamento di progetto. Ogni riga indica la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, usa **⋯** per correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le restanti.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone. In cima all’elenco, **4 persone aggiornate oggi** indica quali. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività**, nel menu **⋯** di una persona, organizzazione o progetto, crea un’attività che la riguarda.
