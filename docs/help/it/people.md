---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare qualcuno.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: edd8dfe2d33fc455
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, a partire dai tuoi messaggi e dalle tue riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Le trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazione funzionano allo stesso modo in tutti e tre gli elenchi, e ogni elenco ha i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche se le scrivi.

## La pagina di una persona

Inizia con foto, nome, titolo, organizzazione e luogo, e una riga che spiega come sei in contatto con la persona ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; quello meno recente con una data. Passaci sopra con il puntatore per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca uno per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che ruolo ha per te, se è un contatto di Lavoro o Personale e la tua Fleet o Fleet di famiglia, con **Vedi in Fleet**.
- **Anche su**: gli altri posti in cui parli con questa persona. **Slack** la apre in Slack oppure apre la tua chat più recente con lei su Slack.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono collegati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio quando un’email di lavoro è in copia all’indirizzo personale. Succede anche quando qualcuno con cui chatti prenota una chiamata dal link che gli hai inviato lì e la sua azienda o il suo cognome corrisponde.

Se sulla pagina compare **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, usa **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

Poche righe in cima alla pagina di una persona: cosa è stato deciso, chiesto, pianificato o promesso, con i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e prima controlla ogni riga. Di solito una volta al giorno; entro poche ore se cambia qualcosa che riguarda quella persona, come una nuova scadenza o una richiesta ritirata.

Le frasi vaghe vengono omesse. Se non c’è nulla di specifico da dire, non c’è un riepilogo. Ogni riga rimanda alla fonte: i messaggi di una stessa giornata condividono una data con il relativo conteggio e si aprono insieme.

**Modifica** il riepilogo per esprimerti a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** lo ripristina.

Le preparazioni per le riunioni lo usano, ma solo con le righe pertinenti a quel lato dell’attività, Lavoro o Personale. Resta sulla tua Machine: il team non lo vede.

## Cronologia

Ogni pagina di una persona e di un’organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi di Zoom, conversazioni di Intercom (con **Apri in Intercom**), chat di WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni in programma compaiono in cima, sotto **In arrivo**, dalla più vicina in poi; **Mostra tutti i prossimi** mostra le altre. Una riunione indica chi vi ha partecipato, ogni persona una sola volta. Se ci sono note o una trascrizione, compare **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono solo tue: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la Cronologia aggiunge ciò che hanno condiviso i tuoi colleghi, indicando chi ha condiviso ogni elemento; **Miei** mostra solo i tuoi.

### Rispondi dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla ricerca, dalla Posta in arrivo o da un’attività, con il campo per scrivere in fondo. La risposta va nella stessa chat su LinkedIn, WhatsApp, Slack e così via.

Un’email a cui puoi rispondere si apre nella conversazione, con l’ultimo messaggio aperto, e **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inserita nella conversazione, con **A** e **Oggetto** già compilati.

In una conversazione email, l’oggetto è mostrato in grande in alto e ogni messaggio è una scheda, con il più recente in cima alla schermata. I messaggi meno recenti sono ridotti a una riga: tocca per aprirli. Quelli non letti restano aperti. Nelle conversazioni lunghe vengono mostrati il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere il resto. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati compaiono come schede da aprire o scaricare.

Tocca la parte superiore di una chat o di un’email, come in WhatsApp, per aprire **Info sulla conversazione**: con chi stai parlando, il suo numero o indirizzo e il canale, **Profilo** e **Nuova attività**. Sotto trovi le attività della conversazione (usa **Mostra completate** per quelle finite), le foto, i file e i link contenuti nei messaggi, le persone e tutte le organizzazioni che il Graph associa a loro, con i relativi domini.

Ogni elemento apre la propria pagina. Indietro ti riporta a Info sulla conversazione, nel punto in cui eri, e poi alla conversazione. Puoi aprire anche la pagina di una persona facendo clic sul suo nome in una conversazione email. Le persone che il Graph non conosce ancora appaiono senza link.

Un gruppo, un canale o un’email inviata a più persone mostra in alto il gruppo con il suo nome (un canale Slack come #nome), non il nome o la foto dell’ultima persona che ha scritto. Un gruppo Telegram mostra la propria foto. Le sue informazioni elencano tutti quelli che hanno scritto, dal più recente, seguiti dagli altri membri di WhatsApp, Telegram o Slack, in ordine alfabetico. Ogni messaggio mostra la foto del mittente o le sue iniziali.

Nella Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Su uno schermo largo, l’elenco resta a sinistra e la conversazione si apre accanto; con Su e Giù puoi spostarti tra le conversazioni. Anche una conversazione a cui non puoi rispondere da qui si apre per essere letta, con una riga in fondo che spiega perché: per esempio un tuo post in un canale Slack, perché da qui le risposte vengono inviate a una sola persona.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e l’app. La conversazione occupa lo schermo, con i messaggi più recenti in fondo; scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per spedire, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Sul telefono, un messaggio si apre a schermo intero. Tocca la freccia indietro in alto a sinistra o usa il tasto Indietro del telefono per tornare all’elenco da cui eri partito.

Una risposta email ha l’aspetto di una risposta in Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere, con il cursore già nel testo. L’icona prima dei nomi permette di scegliere tra le tre opzioni. Scegli **Da** se hai più di un indirizzo. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo o la × per rimuoverlo. La tua firma e l’email citata, dietro **•••**, compaiono sotto il testo.

Sul computer, la risposta si apre in una scheda sotto l’ultimo messaggio, con la conversazione ancora sopra e la tua foto accanto. I destinatari sono mostrati su una riga: fai clic per modificare A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti o Inoltra e include **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta in tutta la finestra.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva ciò che hai scritto come bozza; l’icona del cestino la elimina, con **Annulla** disponibile per qualche secondo.

Sul telefono, o dopo aver scelto **Apri in una finestra separata**, la freccia indietro torna alla conversazione e salva ciò che hai scritto come bozza in fondo. Per eliminarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o in cima a una risposta email. Sul telefono, la fotocamera accanto scatta una foto; in una chat si sposta mentre scrivi. I file si possono inviare con WhatsApp ed email; nelle altre chat puoi inviare solo testo. Ogni file compare sopra il campo, con una × per rimuoverlo. WhatsApp consente un file per messaggio e il testo che scrivi compare sotto. Con un’email puoi allegarne fino a cinque.

Premi **Inoltra** sotto una conversazione email per inviarla a qualcun altro. Viene inviata come nuova email, non nella conversazione, con il messaggio e i relativi allegati sotto il tuo testo. Rimuovi un allegato con la relativa ×.

Premi la scintilla (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviata finché non premi il pulsante di invio. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e così via) e **Invia più tardi**; anche per un messaggio a cui non puoi rispondere trovi **Info sulla conversazione** e **Apri in**.

Se chiudi la finestra senza inviare, il testo viene salvato per la prossima volta. Compare in Attività come qualsiasi messaggio inviato. Se non può essere inviato, resta in un’attività così puoi inviarlo da lì.

**Rispondi** compare solo quando The Machine può inviare la risposta. Riunioni, notifiche e messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al loro Tipo, visibile sulla pagina. La tua scelta (**Modifica**) ha la precedenza. Altrimenti, le persone della tua famiglia e i tuoi amici, e chi è tuo parente o amico (una moglie, un padre), sono classificati come Personali, qualunque indirizzo usino per scriverti. Il tuo team non vede i contatti Personali.

## Aggiungi una persona

**Nuova persona** in cima a Persone, oppure **+** nella barra in alto sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella pagina. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta, anche se non ci sono ancora messaggi. Il suo primo messaggio la collega agli altri.

## Modifica una persona

**Modifica**, in cima alla sua pagina, permette di cambiare nome, titolo, organizzazione, luogo, LinkedIn, telefoni ed email, il suo ruolo per te e se è una persona di Lavoro o Personale. Il campo **Note** serve a ricordare ciò che vuoi; le note restano anche dopo un’unione. **Salva** conserva le modifiche; **Annulla** ripristina i valori precedenti.

Le tue modifiche restano anche quando i dati della persona vengono cercati di nuovo, e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello presente nei suoi messaggi.

Per cambiare la foto, fai clic su di essa: **Carica un’immagine**, scegline una trovata per la persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e usa il cursore, la rotellina del mouse o il gesto di pizzicamento per ingrandirla o rimpicciolirla finché l’intera immagine rientra. Le foto grandi scattate con il telefono vengono ridotte e orientate correttamente. **Salva** mostra subito la nuova foto ovunque. Resta sulla tua Machine.

## Unisci due persone

Quando due persone potrebbero essere la stessa, la loro pagina ti chiede se si tratta della stessa persona e in cima a Persone compare il numero di possibili duplicati. **Rivedi** le mostra sotto **Stessa persona?**. **Unisci** le collega, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate definitivamente. La tua scelta viene mostrata per un momento sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più casi da verificare.

Una persona con un indirizzo che assomiglia soltanto a quello di qualcuno che conosci, come acme-corp.example rispetto ad acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per collegare due persone con domini diversi, perché chiunque può scriverlo: due indirizzi con domini diversi vengono proposti solo se c’è un altro collegamento, per esempio le stesse persone o un progetto di dimensioni ridotte. Se coincide solo il nome di battesimo ("Sam" e "Sam Lee"), serve altro: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Non viene mai proposta una persona che usa il tuo stesso nome con un indirizzo che non è tuo. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Se coincide solo il nome di battesimo, ma i domini sono diversi, come per "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se coincide solo il nome di battesimo con quello di una persona in una riunione creata da una chat, oppure se l’indirizzo appartiene a qualcuno che già conoscevi e solo la persona in chat dice che è suo, ti viene chiesto di confermare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai collegato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno in comune solo un nome non vengono collegati automaticamente: vengono mostrati come caso da verificare.

**Unisci tutti** unisce tutte le coppie nell’elenco insieme, tranne quelle che hai contrassegnato con **Non è la stessa**. Subito dopo, **Annulla** le separa di nuovo tutte.

Per unire due persone manualmente, apri la pagina di una, poi scegli **⋯**, **Stessa persona di…** e seleziona l’altra. La pagina della persona unita mostra il motivo sotto **Collegata da**, con **Annulla** per separarle di nuovo.

## Elimina definitivamente una persona

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine conosce su di lei vengono rimosse: la scheda, gli indirizzi, i dettagli trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, nemmeno tramite un’importazione o un’attività dei compleanni di Facebook con il suo nome o indirizzo. L’operazione non si può annullare.

## Email respinta

Quando un’email inviata a qualcuno viene respinta, il suo indirizzo è contrassegnato come **Respinta** con la data e viene mostrato per primo un suo altro indirizzo. Se è noto un altro indirizzo, le nuove bozze non verranno mai inviate a quello respinto. Se è l’unico indirizzo, il foglio di invio ti avvisa, ma puoi comunque inviare.

Un’email risulta respinta quando il server di posta comunica che l’indirizzo non esiste, oppure dopo 3 errori temporanei nell’arco di una settimana. L’avviso scompare quando la persona scrive di nuovo da quell’indirizzo o quando un’email gli viene recapitata.

## Ruolo e foto

Per le persone con un indirizzo aziendale, vengono cercati ruolo, foto, LinkedIn e città, come descritto in [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca riceve solo il loro nome e il dominio aziendale. Per la foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa opzione in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

Questo disattiva anche la [ricerca sul web prima del primo incontro](calendar.md#ready-for-your-meetings).

Questa impostazione disattiva anche la lettura del sito web prima del primo incontro e la ricerca sul web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Quando trova informazioni sulla persona, la sua pagina mostra anche la descrizione personale, da quanto tempo ricopre il ruolo attuale e i due ruoli precedenti. Anche le preparazioni le usano, ma includono la descrizione personale solo se la persona non ha una biografia.

I dati dei tuoi contatti vengono arricchiti con le informazioni che hanno già letto: titolo, telefono e fuso orario da Slack; biografia e luogo da X; titolo e foto da LinkedIn; titoli professionali da Contatti Google e Salesflare; e la foto di un contatto da Salesflare, se la conserva. Passa il puntatore sulla riga sotto il nome per vedere da dove proviene l’informazione.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai titoli professionali e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram vengono recuperate tramite la sincronizzazione di WhatsApp e la connessione alle chat Telegram: fino a 50 al giorno per ciascuna app, solo per le persone già presenti nel tuo Graph. Non viene inviato loro nulla. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona che non ne ha una quando la salvi ([Routine](routines.md)). Tutto resta sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto professionale viene aggiunta alla scheda condivisa della persona. Non vengono mai condivise le foto da Contatti Google, WhatsApp, Telegram o Facebook, né le foto che hai modificato o rimosso.

## Su di te

I tuoi indirizzi e numeri, inclusi gli alias, sono sempre tuoi e non vengono mai considerati persone nel tuo Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**; durante un’importazione la tua riga viene ignorata.

La sezione Su di te elenca i tuoi indirizzi e la relativa provenienza. Puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare i tuoi contatti a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Che ruolo ha per te

I ruoli che la tua Machine rileva nei tuoi messaggi compaiono sulla pagina della persona, sotto **Per te**, con solo le parole che indicano il ruolo, come un titolo. Dire di essere il tuo commercialista o un tuo cliente non basta: servono anche elementi dal tuo lato, come i tuoi messaggi o le riunioni con quella persona. Non serve aspettare che tu confermi. Se qualcosa non va, correggilo con **Modifica** sulla sua pagina o con **⋯** sulla riga corrispondente in **Modifiche recenti**. La tua Machine impara dalle tue modifiche.

## Cosa sa di una persona

Le informazioni sulle persone si trovano sulla loro pagina, sotto **Informazioni note**; Apprendimento conserva quelle generali. Usa **Aggiungi** per aggiungerne un’altra con parole tue. Ogni informazione ha un menu:

- **Modifica** la cambia direttamente.
- **Non riguarda** la persona la trasforma di nuovo in un’informazione generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, chiuse subito sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o appreso: un ruolo, dove lavora qualcuno, il rapporto tra due persone, un fatto o uno spostamento di progetto. Ogni riga mostra la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, usa **⋯** per correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** apre le altre.

Una persona aggiornata oggi dalla tua Machine è contrassegnata con un puntino nell’elenco Persone; in cima all’elenco compare anche **4 persone aggiornate oggi**, con i loro nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda.
