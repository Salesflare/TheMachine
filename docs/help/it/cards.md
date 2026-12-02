---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo OK. Scopri il significato delle varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 45c17ccf8e8c68d6
---
La tua Machine legge tutto ciò che arriva e crea un’attività solo quando qualcosa richiede il tuo intervento. Una sola attività per ogni questione, anche se coinvolge più messaggi.

## Dove trovi le attività

La pagina **Attività** le raggruppa:

- **Appena fatto**: in cima trovi l’ultimo passaggio che hai confermato, come l’invio di un modulo o la risoluzione di un problema mentre non c’eri. Rimane finché non tocchi **Ho capito**, al massimo per un giorno, e compare anche sul tuo telefono.
- **Per te**: tutto ciò che è in attesa di te, a partire da quello in scadenza entro domani. Ogni attività è contrassegnata come **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo porta a termine), **Serve il tuo intervento** (prima serve una tua decisione o risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un’informazione o una scelta, una riga sotto il titolo spiega cosa serve), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per il briefing di una riunione o il riepilogo giornaliero, con una riga che indica che è solo da leggere e non c’è niente da fare (**Fatto** la rimuove).
- **Più vecchie**: attività chiuse in un gruppo, senza novità da una settimana (vedi sotto).
- **In attesa di altri**: attività chiuse in un gruppo, in cui il prossimo passo spetta a qualcun altro (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [partiranno più tardi](send-later.md) e attività senza risposta alla domanda **Serve ancora?** (vedi sotto).
- **Promesse**: ciò che hai promesso e ciò che gli altri hanno promesso a te. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività concluse, dalla più recente, con l’ora in cui sono state completate, ad esempio «Fatto 5 minuti fa». Le attività che sembrano già concluse sono contrassegnate come **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, ad esempio «Inviato. Spostato in Fatto.» o «Inviato. Spostato in Più tardi fino a lunedì.» Una risposta che si limita a promettere di fare il lavoro, come «Lo invierò entro martedì», non chiude l’attività: «Inviato. Lasciato aperto.» **Apri** ti porta all’attività. La ricerca trova un’attività per titolo o per destinatario, anche in Più tardi e Fatto.

In **Per te** compaiono prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, poi i promemoria di una bacheca e infine il resto. All’interno di ogni gruppo, le più recenti sono in cima. L’attività mantiene la stessa posizione mentre la tua Machine la prepara e quando è completata: cambia solo il suo contrassegno. Negli altri gruppi di attività aperte compaiono prima quelle scadute o in scadenza entro domani, poi le altre dalla più recente. La barra laterale mantiene lo stesso ordine.

**Sembra fatto** significa che la tua Machine vede che l’attività è conclusa, ad esempio «PR #3451 unito», ma non è ancora stata chiusa. **Riapri** la rimette nell’elenco e la tua Machine impara da questa scelta. Queste attività non risultano mai in ritardo. Quando il messaggio mostra che è stata completata, si chiude automaticamente dopo un giorno, con **Annulla**. Altrimenti resta in attesa di **Segna come fatto**.

Anche un’attività che hai già gestito tu, ad esempio rispondendo su Gmail o Slack, si chiude automaticamente. Una risposta che dice che è allegato un file, quando invece non lo è, non la chiude.

Quando un messaggio arriva da un indirizzo che somiglia soltanto a quello di una persona che conosci, ad esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo dice chiaramente: «Questo non è Sam Lee». Mostra la persona con il suo indirizzo, mai con il nome che ha usato. La tua Machine controlla il messaggio con la persona associata all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, ad esempio per una revisione o una risposta, indica il passaggio con **In attesa di:**. Rimane in **In attesa di altri**, nel gruppo chiuso sopra Torna più tardi, finché un nuovo messaggio non la riporta nell’elenco. Lo stesso vale dopo che hai fatto una domanda: l’attività ricompare la mattina prima della scadenza, alla scadenza se è più tardi nello stesso giorno, oppure la mattina successiva se la scadenza è passata. Indica anche chi è ancora in ritardo con il proprio passaggio.

Quando l’attività riguarda un risultato che deve fornire qualcun altro, come un contratto firmato, **Dettagli** lo mostra come **Fatto quando**. Inviare la tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non mostra il risultato. A quel punto si chiude automaticamente e mostra il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è ora di sollecitare, l’attività ricompare con **Scrivi un breve sollecito** nella chat. Per cambiare cosa vale come completamento, scrivilo nella chat.

Prima di chiudere l’attività, la tua Machine confronta il risultato con quanto concordato nella conversazione, ad esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrisponde e indica cosa ha controllato. Se qualcosa non corrisponde, hanno saltato il tuo OK o la tua parte dello scambio è ancora aperta, l’attività ricompare e spiega il motivo.

Se il risultato deve comparire su una pagina web pubblica menzionata nei messaggi, come un articolo in cui comparirai, la tua Machine legge la pagina quando è ora di sollecitare. Se il risultato è visibile e non lo era quando l’attività è stata messa in attesa, lo verifica allo stesso modo prima di chiudere l’attività. Si limita a leggere la pagina, come farebbe qualsiasi visitatore, e non invia mai nulla.

Se il risultato non compare sulla pagina e la scadenza non è ancora passata, la tua Machine la legge di nuovo la mattina successiva alla scadenza. Altrimenti l’attività ricompare come prima, con «Controllato» o «Impossibile aprire» e la pagina nella chat.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza le nuove attività compaiono prima. Per novità si intende un nuovo messaggio o qualcosa che hai fatto, come un messaggio in chat, una modifica o un posticipo. Aprire l’attività non conta.

Le attività urgenti, quelle in scadenza a breve e quelle con un invio in corso restano in Per te. **Scarta tutto** contrassegna come non necessarie tutte le attività in Più vecchie dopo una sola conferma, proprio come **Non serve** fa per una singola attività, con **Annulla**. Se arriva una novità, l’attività torna in Per te.

Un’attività che nessuno ha toccato per una settimana chiede una volta: **Serve ancora?** **Non serve** la chiude, con **Annulla**. **Tieni** la mantiene e la domanda non viene ripetuta. Se non rispondi per un’altra settimana, passa al gruppo chiuso Torna più tardi e non viene più conteggiata sul badge dell’app né nel riepilogo del mattino. Se la apri, scrivi un messaggio in chat, la modifichi, la posticipi o arriva un nuovo messaggio, torna nell’elenco.

Una volta alla settimana, un progetto rimasto inattivo senza attività aperte può ricevere un’attività con un singolo prossimo passo specifico, fino a un massimo di tre a settimana. Vedi [Progetti](projects.md).

Quando niente richiede il tuo intervento, la tua Machine riposa e l’elenco è vuoto. Durante un controllo, si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, una riga lo indica, con **Controlla ora** sotto.

**Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Sul telefono e sul computer trovi la stessa selezione. Quando è attivo Lavoro o Personale, **Mostra tutto** torna all’elenco completo. Un avviso sulla tua Machine, ad esempio se una parte continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altra visualizzazione: in **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco indica il tuo ultimo riepilogo del mattino o della sera e cosa conteggia, ad esempio **Riepilogo di ieri sera** · 12 fatte, 3 aperte. Tocca la riga per rileggere il riepilogo, con **Copia** per incollarlo dove vuoi. Dopo averlo aperto o aver toccato la sua **×**, il riepilogo resta visibile su tutti i tuoi dispositivi fino al successivo.

Se non hai un riepilogo recente, compare **Oggi finora**: ciò che è stato completato oggi e ciò che è ancora aperto, per Lavoro e Personale oppure solo per la selezione attiva.

Un’attività relativa a un progetto mostra il nome del progetto sotto il titolo. Toccandolo si apre il progetto. **Progetto** in **Dettagli** permette di modificarlo o rimuoverlo. Vedi [le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Anche ciò che può leggere e inviare si sposta con lei. **Annulla** nella nota la riporta indietro.

Se un’attività richiede l’altra area per proseguire e tutti i messaggi da cui proviene si trovano lì, si sposta automaticamente in quell’area e prosegue. Altrimenti compare **Sposta in Lavoro** e non viene spostato nulla finché non lo tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale si sposta da sola quando trova la sua area. Fino ad allora non risulta né Lavoro né Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Quando ha bisogno di altri messaggi della tua altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai contrassegnato come Personale conta come Personale. Le email per un’altra delle tue aziende vanno nelle attività di quell’azienda. Un’attività sulla tua vita privata, come un familiare che scrive al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, come un cliente su WhatsApp, un ordine nella tua casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu resta sempre nell’area che hai scelto. Lavoro o Personale determina dove compare un’attività e con chi viene condivisa, mai dove viene inviata la risposta: la risposta va sempre nella conversazione, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro o nel Graph del team.

Se ci sono almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco, con la bozza completa e le opzioni **Invia** o **Fallo**, **Chiedi modifiche**, **Posticipa** e **Salta**. Sul computer, Invio invia ciò che è sullo schermo, `S` posticipa, `→` salta e Esc interrompe. L’intestazione indica quanto tempo ci vuole al tuo ritmo, ad esempio «circa 2 min».

Alla fine, mostra il numero di attività inviate o chiuse e di quelle ancora in preparazione.

Le attività che ti fanno una domanda non sono incluse in nessuno dei due gruppi: aspettano una tua risposta, non un tocco.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. Controlla i nuovi messaggi quando ne sono in attesa 40 oppure quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, dalle 00:00 alle 06:30, i controlli si fermano: i nuovi messaggi vengono comunque letti e conservati, poi controllati tutti insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, i controlli mostrano «In pausa per la notte, recupero alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non rimani inattivo per un’ora. **Controlla ora** avvia sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non ci sono attività aperte, tocca la riga della tua Machine per visualizzarla con **Dettagli**, che apre Controlli in Connessioni. Se ci sono attività aperte, sul computer il comando si trova in cima. Una breve riga compare solo durante un controllo o quando un controllo non è riuscito o è in ritardo. Puoi anche chiederlo in chat.

LinkedIn, X e Salesflare seguono i propri ritmi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, sopra le attività compare una riga con i risultati di tutte le fonti lette, ad esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» o «· 2 nuove attività». Si riferisce solo a quel controllo: le attività già nell’elenco restano invariate. Se una nuova attività resta in attesa di un momento più adatto, come il riepilogo del mattino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica, con l’icona del servizio di provenienza: chi ha scritto, l’oggetto o le prime parole e la nuova attività oppure il motivo per cui non serviva farne una, come «Solo in Cc, risponde una persona del team» o «Riunione già fissata per giovedì». Se il controllo ha restituito solo un motivo generico, la conversazione non ne mostra uno specifico. Toccane una per leggerla insieme ai messaggi che la circondano.

Vengono mostrate le prime 10; tocca sotto per vedere le altre. Un numero dopo un nome, come (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android su un messaggio già nell’elenco compare una volta sola. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email che hai ricevuto. Le tue risposte vengono lette per il contesto e le promesse, ma non sono nuove email. Le email che la Machine invia a te, come il riepilogo del mattino o un avviso di correzione, non vengono mai lette né elencate. Le email sulla fatturazione, la prova o un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passaggio, ad esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

**Chiedi modifiche** indica cosa cambiare: come svolgere l’attività oppure, quando una bozza è pronta, cosa modificare nella bozza. Se lasci il testo a metà, lo ritrovi quando torni; **Annulla** lo elimina.

**Segna come fatto** indica che l’attività è stata gestita. Sul computer compare insieme agli altri pulsanti, quando c’è spazio su una riga. Sul telefono è visibile per un’attività pronta senza bozza o per una che ti fa una domanda; altrimenti si trova in cima a **…**. L’attività lascia subito l’elenco e nel messaggio compare **Annulla**. Scorri il messaggio per rimuoverlo oppure trascinalo con il mouse per chiudere prima l’attività. La modifica resta.

L’hai fatto altrove, ad esempio rispondendo su Gmail o Slack o partecipando a una riunione? Per un giorno dopo aver toccato **Segna come fatto**, la tua Machine collega all’attività ciò che hai fatto altrove: un’email o un messaggio in chat che hai inviato alle persone coinvolte, oppure una riunione a cui hai partecipato con loro, sugli account dell’area Lavoro o Personale dell’attività. Non compare nell’attività. Fa parte della tua [esportazione delle conoscenze](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per completare l’attività in un altro modo, scrivilo nella sua **Chat**. La risposta indica solo cosa è cambiato, ad esempio il posticipo e fino a quando. Se non ha potuto modificare qualcosa, come una data di scadenza, te lo dice.

In **…**:

- **Passa…**: assegna l’attività a una persona del team, a [Claude Code o Codex](hand-to-agent.md) oppure [chiedi a qualcuno di fare una revisione](ask-to-review.md).
- **Ripeti…**: l’attività [ricompare con una certa frequenza](recurring.md).
- **Non serve**: l’attività scompare. Puoi anche scegliere un motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine impara dalla scelta.

Tocca il titolo o **Nome** in **Dettagli** per rinominare l’attività, oppure scrivilo nella chat, ad esempio «Rinominala …». Il titolo che scegli rimane.

**Riapri** riporta nell’elenco un’attività chiusa. L’attività ricompare anche automaticamente quando succede qualcosa di nuovo, ad esempio un nuovo messaggio da parte loro, ma non dopo una tua risposta. A quel punto mostra quando è ricomparsa e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una fattura che devi pagare tu, di qualsiasi paese, diventa un’attività con l’importo, la data di scadenza e i dati di pagamento indicati nella fattura. Le fatture pagate automaticamente, ad esempio con un addebito diretto o una carta salvata, non diventano attività. Quando un’email successiva conferma il pagamento, ad esempio il mittente che conferma di aver ricevuto il pagamento, l’attività si chiude automaticamente. **Annulla** la ripristina per un giorno.

Un’attività utile solo fino a un momento preciso, come una conferma prima di una riunione, si chiude automaticamente dopo quel momento. Passa in **Fatte / scartate** con la dicitura «Non serve più». **Annulla** la ripristina per un giorno.

Prima che un messaggio o un passaggio per qualcun altro risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, comprese quelle di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che l’attività è già stata completata, ad esempio perché la richiesta è stata fatta e ha ricevuto una risposta affermativa, l’attività si chiude automaticamente. **Annulla** la ripristina per un giorno.

Se qualcun altro scrive nella stessa conversazione dopo che la bozza è stata creata, **Invia** la mette in attesa: «Non inviato: nuovo messaggio nella conversazione». L’attività mostra il messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per mandare la bozza così com’è.

Quando un messaggio più recente cambia il programma, ad esempio una festa spostata in un altro locale o una prenotazione annullata, The Machine aggiorna automaticamente le attività. Se l’attività è ancora utile, segue il nuovo programma. Se non c’è più niente da fare, passa in **Fatte / scartate** con la dicitura «Non serve», la chat spiega il motivo con «Aggiornamento:» e **Annulla** la ripristina per un giorno.

Per le prime attività, compare un breve suggerimento sulle azioni principali: **Chiedi modifiche** e **Non serve**, e sul fatto che non viene inviato nulla finché non premi **Invia**. Il suggerimento scompare definitivamente quando usi il pulsante o premi ×.

Il primo giorno, in cima ad Attività compare un messaggio di benvenuto che indica chi aspetta da più tempo una tua risposta. La bozza di quella risposta viene preparata per prima, così è pronta al tuo arrivo.

Ogni attività inizia con il titolo. La riga sotto indica di chi si tratta, l’organizzazione se pertinente (non solo perché qualcuno ci lavora), il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprirne la pagina nel Graph.

Se il Graph ha una foto o un logo, il nome e l’organizzazione li mostrano; altrimenti compaiono le iniziali. Se il logo non si legge bene a quelle dimensioni, ad esempio perché è bianco su sfondo trasparente o è un logotipo largo, compare anche l’iniziale.

A volte una riga discreta indica cosa non si sa, ad esempio «Ultimo contatto 12 giorni fa via email; nessun aggiornamento». Compare quando l’ultimo contatto con la persona è lontano nel tempo o non ha ricevuto risposta, e indica i canali non collegati, come WhatsApp. La tua Machine segnala ciò che non sa invece di fare supposizioni.

Quando viene indicato un canale non collegato, **Connetti** accanto al suo nome apre la connessione.

Il titolo indica cosa c’è da fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e mostra sotto come è stata conclusa, ad esempio «Fatto: Sam l’ha firmato martedì».

Sopra la bozza, una riga in grigio indica il messaggio da cui proviene, con il logo del servizio. Toccala per leggere la conversazione. La bozza mostra il logo della destinazione, così capisci subito se si tratta di una risposta su Slack o di un’email.

Se la bozza si basa sul contributo di qualcuno in un altro posto, ad esempio un suggerimento di una persona del team su Slack, una riga lo indica, ad esempio «Basata sul messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Quando la bozza viene sostituita da una nuova versione, la riga scompare.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra un’unica conversazione, dalla più vecchia alla più recente: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal i tuoi messaggi sono sulla destra, come nell’app. Il messaggio dell’attività è contrassegnato da «Questa attività» e si apre nella conversazione. **Mostra messaggi precedenti** aggiunge quelli più vecchi. In un’email, il resto della conversazione è chiuso sopra e sotto il messaggio.

Un messaggio si apre allo stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo, con il contrassegno «Questo messaggio» (o «Nuovi messaggi»).

**Apri in Gmail** apre l’email nell’account Gmail a cui è arrivata. Su Android, se hai l’app Gmail, si apre lì.

I **Dettagli** di un’email mostrano solo le informazioni non visibili nell’intestazione, come gli indirizzi completi in Cc, Bcc o un indirizzo diverso per le risposte. Se non c’è altro da mostrare, la sezione non compare.

Una risposta in un thread di Slack mostra anche cosa è stato detto prima che iniziasse il thread. Anche il link al messaggio di un’attività lo apre qui, con **Apri in Slack** in fondo.

**Dettagli** mostra il nome, il progetto e l’area dell’attività (tocca uno di questi elementi per modificarlo), la tua ultima nota e il risultato di un agente di programmazione. Toccando il titolo si apre la chat. Un’attività completata resta compatta; il messaggio da cui proviene si trova in **Dettagli**.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona da cui aspetti una risposta, ad esempio «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono o `N`) crea un’attività per qualsiasi cosa. Crearla non invia nulla. Se non scegli **Lavoro** o **Personale**, l’attività viene assegnata all’area corretta in base alle persone e all’argomento. Trova anche l’email a cui deve dare seguito, comprese quelle più vecchie.

Se chiudi il modulo prima di aggiungere l’attività, il testo e le selezioni restano disponibili la prossima volta; i file no. **Scarta** nel messaggio li elimina.

- **Scadenza**: inserisci un giorno o un orario, ad esempio «domani», «ven prossimo», «3 nov», «14:00» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra le scelte rapide e **Scegli una data**.
- **Si ripete**: l’attività ricompare con una certa frequenza. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a un massimo di 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, ad esempio un’email, un messaggio Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio disponibile nella tua Machine. Cerca per testo o mittente. Ogni risultato indica la fonte, il mittente e la data.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file nel modulo. Sul telefono, la fotocamera accanto scatta una foto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungi file](card-chat.md#add-files)). Tocca × per rimuoverne uno.

I file restano con l’attività e la tua Machine li legge mentre ci lavora. Puoi aggiungere solo file: la tua Machine crea l’attività partendo da un PDF o da un file di testo. Le foto vengono mostrate come immagini piccole: toccane una per vederla a grandezza naturale.
