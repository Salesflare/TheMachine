---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo via libera. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: c0eb7f4797d44259
---
La tua Machine legge tutto quello che arriva e crea un’attività solo quando serve il tuo intervento. Un’attività per ogni questione, anche se coinvolge molti messaggi.

Di solito, una chat a cui hai già risposto, una conversazione con l’assistenza gestita dal tuo team o una proposta che nessuno ha chiesto non finiscono nell’elenco.

## Dove si trovano le attività

La pagina **Attività** le raggruppa così:

- **Appena fatto**: in cima, trovi un ultimo passaggio che hai confermato, come l’invio di un modulo o la gestione di un problema, completato mentre non c’eri. Resta lì finché non tocchi **Ho capito**, per un giorno al massimo, e ricevi una notifica anche sul telefono.
- **Per te**: tutto quello che aspetta una tua risposta, con prima le attività in scadenza entro domani. Ognuna indica **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo esegue), **Serve il tuo intervento** (prima serve una tua decisione o risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi dare, come un prezzo, un’informazione o una scelta, sotto il titolo trovi una nota che spiega cosa serve), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un riepilogo di una riunione o il riepilogo giornaliero, una nota che indica che devi solo leggerlo, senza fare altro (**Fatto** lo rimuove).
- **Più vecchie**: attività chiuse in un gruppo espandibile, senza novità da una settimana (vedi sotto).
- **In attesa di altri**: attività chiuse in un gruppo espandibile, in cui il prossimo passaggio spetta a qualcun altro (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [vengono inviati più tardi](send-later.md) e attività a cui non hai risposto alla domanda **Serve ancora?** (vedi sotto).
- **Promesse**: ciò che hai promesso e ciò che gli altri hanno promesso a te. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con il momento in cui sono state completate, per esempio «Fatta 5 minuti fa». Le attività che sembrano già completate sono contrassegnate con **Sembra fatto**.

A volte un’attività preparata include una breve nota su una scelta fatta dalla tua Machine, per esempio sul motivo per cui ha scelto un orario diverso. Tocca la nota per leggere il messaggio precedente o scoprire cosa ha imparato la tua Machine. I passaggi ordinari non hanno una nota. La tua Machine usa le fonti dell’area a cui appartiene l’attività e non include quelle mantenute private.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviata. Spostata in Fatte» o «Inviata. Spostata in Più tardi fino a lunedì». Una risposta che si limita a promettere di svolgere il lavoro, come «Te lo mando entro martedì», lascia aperta l’attività: «Inviata. Lasciata aperta». **Apri** ti porta all’attività. La ricerca trova un’attività per titolo o per destinatario, anche in Più tardi e in Fatte.

**Per te** mostra prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, i promemoria di una bacheca e infine il resto. All’interno di ogni gruppo, le più recenti vengono prima. Un’attività non cambia posizione mentre la tua Machine la prepara o quando è completata: cambia solo il suo contrassegno. Negli altri gruppi aperti, le attività scadute o in scadenza entro domani vengono prima, seguite dalle più recenti. La barra laterale mantiene lo stesso ordine.

Subito dopo le attività in scadenza a breve trovi quelle più importanti; in fondo, quelle che stanno perdendo rilevanza. La tua Machine lo stabilisce in base a ciò che già sa: quanto è importante, se hai fatto una promessa, se c’è una scadenza questa settimana, quanto sei in contatto con le persone e se aspettare peggiora le cose o le rende meno rilevanti. Non devi impostare nulla e non ci sono costi aggiuntivi per l’IA.

Se hai attivato gli [obiettivi](dashboard.md), un’attività che fa avanzare uno dei tuoi obiettivi precede le altre che non sono in scadenza a breve. Sotto trovi **Aiuta:** e l’obiettivo.

**Sembra fatto** significa che la tua Machine ha trovato un indizio che il lavoro è terminato. Finché l’attività è aperta, **Riapri** la rimette nell’elenco e aiuta la tua Machine a imparare. Queste attività non risultano mai in ritardo. Se un messaggio indica che il lavoro è terminato, l’attività si chiude da sola dopo un giorno e compare **Annulla**. Altrimenti resta in attesa che tu tocchi **Segna come fatto**.

Se un messaggio indica che il lavoro era già stato completato prima della prima notifica programmata, l’attività si chiude e compare **Annulla**. La notifica viene annullata.

Un’attività che richiede solo una risposta si chiude da sola quando la tua Machine legge la risposta che hai inviato, per esempio in Gmail o Slack. Una semplice emoji o una risposta che dice che è allegato un file quando non c’è, invece, non la chiudono.

Se un messaggio arriva da un indirizzo che somiglia soltanto a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo indica chiaramente: «Questo non è Sam Lee». Mostra la persona con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio di una revisione o di una risposta, indica **In attesa di:** quel passaggio. Resta in **In attesa di altri**, nel gruppo chiuso sopra Torna più tardi, finché un nuovo messaggio non la riporta nell’elenco. Succede lo stesso dopo che hai fatto una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi nella giornata oppure la mattina dopo se la scadenza è passata. Indica anche chi deve ancora rispondere.

Se un’attività riguarda un risultato che deve fornire qualcun altro, per esempio un contratto firmato, **Dettagli** lo mostra come **Fatto quando**. Inviare la tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non mostra il risultato, poi si chiude da sola mostrando il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è ora di sollecitare, l’attività torna nell’elenco e nella chat trovi **Scrivi un breve sollecito**. Per cambiare i criteri di completamento, scrivilo nella chat.

Prima di chiudersi, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. L’attività si chiude solo se corrispondono e indica cosa ha controllato. Se qualcosa è diverso, hanno saltato la tua approvazione o la tua parte di uno scambio è ancora in sospeso, l’attività torna nell’elenco e spiega il motivo.

Se la risposta è già presente in un’altra attività, per esempio in una risposta che hai chiesto, si chiude invece l’attività in attesa e rimanda all’altra, con **Annulla**. Così una risposta genera una sola attività.

Se il risultato deve comparire su una pagina web pubblica indicata nei messaggi, per esempio un articolo che deve menzionarti, quando arriva il momento di sollecitare la tua Machine controlla la pagina. Se il risultato è presente e non lo era quando l’attività è entrata in attesa, lo verifica allo stesso modo prima di chiuderla. Si limita a leggere la pagina come farebbe un visitatore e non invia mai nulla.

Se il risultato non compare sulla pagina e la scadenza non è ancora passata, la tua Machine la ricontrolla la mattina successiva alla scadenza. Altrimenti l’attività torna come prima, con la dicitura «Controllata» o «Impossibile aprirla» e la pagina nella chat.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza trovi prima quelle nuove. Per novità si intende un nuovo messaggio o un’azione che hai fatto, come un messaggio in chat, una modifica o un posticipo. Aprire l’attività non conta.

Le attività urgenti, in scadenza a breve o con un invio in corso restano in Per te. Lo stesso vale per quelle importanti, che peggiorano se si aspetta, che hai promesso o che aiutano un obiettivo, a meno che non stiano perdendo rilevanza. **Scarta tutto** contrassegna con **Non serve** tutte le attività in Più vecchie, dopo una conferma, proprio come fa **Non serve** con una sola attività alla volta. Puoi usare **Annulla** per ripristinarle. Se un’attività riceve una novità, torna in Per te.

Se nessuno interviene su un’attività per una settimana, compare una volta la domanda **Serve ancora?**. **Non serve** la chiude e compare **Annulla**. **Tieni** la mantiene e la domanda non ricompare. Se non rispondi per un’altra settimana, l’attività viene chiusa nel gruppo Torna più tardi. Non viene più conteggiata nel numero sull’icona dell’app né nel riepilogo del mattino. Se la apri, invii un messaggio in chat, la modifichi, la posticipi o ricevi un nuovo messaggio, torna nell’elenco.

Una volta alla settimana, un progetto fermo senza attività aperte può ricevere un’attività con un prossimo passaggio specifico, fino a un massimo di tre alla settimana. Vedi [Progetti](projects.md).

Quando non c’è nulla che richieda il tuo intervento, la tua Machine resta inattiva e l’elenco è vuoto. Durante un controllo si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, lo indica con **Controlla ora** sotto.

**Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Sul telefono e sul computer trovi la stessa selezione. Quando è attivo Lavoro o Personale, **Mostra tutto** torna a tutte le attività. Un avviso sulla tua Machine, per esempio se un componente continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altra vista: con **Solo personale** selezionato, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco mostra il tuo ultimo riepilogo del mattino o della sera e gli elementi conteggiati, per esempio **Riepilogo di ieri sera** · 12 fatte, 3 aperte. Tocca la riga per rileggere il riepilogo e usare **Copia** per incollarlo dove vuoi. Dopo averlo aperto o aver toccato la **×**, resta su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non c’è un riepilogo recente, compare **Oggi finora**: cosa è stato fatto oggi e cosa è ancora aperto, per Lavoro e Personale o solo per l’area selezionata.

Un’attività di un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di modificarlo o rimuoverlo. Vedi [Le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Anche le fonti che può leggere e da cui può inviare si spostano con lei. **Annulla** nella nota la riporta dov’era.

Se un’attività ha bisogno dell’altra area per proseguire e tutti i messaggi da cui proviene si trovano lì, si sposta da sola e continua. Altrimenti compare **Sposta in Lavoro** e non si sposta nulla finché non lo tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale si sposta da sola quando trova l’area giusta. Fino ad allora non appartiene né a Lavoro né a Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se ha bisogno di altri messaggi dell’altra area, compare **Usa questa email per questa attività**. Un account di lavoro che hai contrassegnato come Personale viene considerato Personale. Le email di altre tue aziende finiscono nelle attività di quelle aziende. Un’attività che riguarda la tua vita privata, per esempio un messaggio di famiglia arrivato all’indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella casella personale o una [promessa](promises.md) legata al lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu resta sempre dove l’hai messa. Lavoro o Personale decide dove compare e con chi viene condivisa, non dove invia le risposte: queste vanno sempre nella conversazione, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Anche un’attività Personale di questo tipo risponde dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro o nel Graph del team.

Se hai almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco, con la bozza completa e le opzioni **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa** e **Salta**.

Fatto la contrassegna come completata e passa alla successiva. Puoi usare Annulla per ripristinarla. Su un computer, Invio invia ciò che vedi, `C` chiede modifiche, `D` la contrassegna come completata, `S` la posticipa, `→` passa oltre ed Esc interrompe. Il pulsante indica quanto tempo richiede al tuo ritmo, per esempio «2 min». Non viene inviato nulla finché non lo approvi.

**Chiedi modifiche** mostra un campo al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia il testo che hai scritto, mentre Esc torna all’attività. L’attività mostra **Riscrittura…** insieme alle tue parole. Puoi premere Invio per passare oltre mentre la bozza viene riscritta. Quando la nuova bozza è pronta, torna in fondo al processo con l’etichetta **Nuova bozza**.

Se sotto il campo viene suggerita una modifica, toccala per richiederla subito.

Anche un’attività che ti fa una domanda compare nel processo: **Rispondi** permette di dare la risposta. Le attività ancora in preparazione si aggiungono quando sono pronte. Alla fine trovi il conteggio di ciò che è stato inviato o chiuso e di ciò che è ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi su WhatsApp, Telegram e Signal arrivano in circa 15 secondi. La tua Machine controlla i messaggi ricevuti quando ce ne sono 40 in attesa oppure quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, dalle 00:00 alle 06:30, i controlli si interrompono. I nuovi messaggi continuano a essere letti e conservati, poi vengono controllati insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Controlli, sotto Connessioni, compare «In pausa per la notte, recupero alle 06:30». Se di notte fai clic, digiti o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non resti lontano per un’ora. **Controlla ora** avvia sempre subito un controllo.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per vedere lo stato e **Dettagli**, che apre Controlli sotto Connessioni. Se hai attività aperte, tocca **Controllato 10:03** in cima: mostra cosa ha letto l’ultimo controllo e cosa ne è risultato, con **Controlla ora**. La stessa sezione indica anche quando un controllo è in corso, non è riuscito o è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, sopra le attività compare una riga con quello che ha trovato in tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» o «· 2 nuove attività». La riga riguarda solo quel controllo: le attività già nell’elenco restano invariate. Se una nuova attività è in attesa del momento giusto, per esempio del riepilogo del mattino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica insieme all’icona della relativa fonte: chi ha scritto, l’oggetto o le prime parole, e la nuova attività o il motivo per cui non ne serviva una, per esempio «Solo in Cc, risponde una persona del team» o «Riunione già fissata per giovedì». Una conversazione non mostra alcun motivo se il controllo ne ha trovato solo uno generico. Tocca un elemento per leggerlo e vedere cosa è stato detto nel contesto.

Vengono mostrati i primi 10 elementi; tocca sotto per vedere gli altri. Un numero dopo un nome, come (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android su un messaggio già elencato compare una sola volta. La riga resta visibile per 12 ore dal controllo.

Vengono conteggiate solo le email ricevute. Le tue risposte vengono lette per il contesto e per le promesse, ma non sono nuove email. Le email della tua Machine, come il riepilogo del mattino o un avviso di correzione, non vengono mai lette né elencate. Le email sulla fatturazione, sulla prova o su un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il passaggio successivo, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

In **Rivedi e invia**, la riga **A** indica a chi viene inviato un messaggio in chat. Se si tratta di un gruppo, lo indica prima con il nome e il numero di persone, per esempio «Gruppo WhatsApp · Team · 5 persone». In un thread Slack di un canale, il canale compare sotto **Dove**. In una chat privata, compare il nome della persona.

Quando un’attività è collegata a una conversazione di [Posta in arrivo](inbox.md), posticiparla posticipa anche la conversazione. Contrassegnare come completata l’ultima attività aperta contrassegna come completata anche la conversazione. Se riapri o annulli il posticipo dell’attività, anche la conversazione torna nell’elenco.

**Chiedi modifiche** indica cosa cambiare: come svolgere il lavoro oppure, quando una bozza è pronta, cosa modificare nella bozza. Se lasci il testo a metà, lo ritrovi al tuo ritorno; **Annulla** lo elimina.

Una bozza preparata può mostrare **Altro approccio** sotto di sé. Aprilo per leggere la seconda bozza oppure tieni la prima. Vedi [Fallo](do-it.md) per sapere come usare la seconda bozza o chiedere una modifica.

**Segna come fatto** indica che l’attività è stata completata. Sul computer appare accanto agli altri pulsanti quando entrano su una riga. Sul telefono è visibile nelle attività pronte senza bozza o che ti fanno una domanda; altrimenti si trova in cima a **…**. L’attività scompare subito dall’elenco e nel messaggio compare **Annulla**. Scorri via il messaggio o trascinalo fuori con il mouse per chiuderlo prima. La modifica resta.

Hai svolto il lavoro altrove, per esempio hai risposto in Gmail o Slack o hai partecipato a una riunione? Per un giorno dopo **Segna come fatto**, la tua Machine collega all’attività quello che hai fatto altrove: le tue email o i tuoi messaggi in chat alle persone coinvolte, oppure una riunione a cui hai partecipato con loro, sugli account dell’area Lavoro o Personale. Non lo mostra nell’attività. Fa parte della tua [esportazione dei dati](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per completarla in un altro modo, dillo nella **Chat** dell’attività. La risposta indica solo cosa è cambiato, per esempio il posticipo e fino a quando. Se non è stato possibile modificare qualcosa, come una scadenza, te lo dice.

Sotto **…** trovi:

- **Passa…**: assegnala a una persona del team, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di esaminarla](ask-to-review.md).
- **Ripeti…**: [torna con una certa frequenza](recurring.md).
- **Non serve**: rimuove l’attività. Se vuoi, scegli il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine ne tiene conto.

Tocca il titolo o **Nome** in **Dettagli** per rinominarla, oppure chiedilo nella chat, per esempio «Rinominala …». Il titolo che scegli resta invariato.

**Riapri** rimette nell’elenco un’attività chiusa. Può anche tornare da sola quando succede qualcosa di nuovo, per esempio un nuovo messaggio della persona, ma non per una tua risposta. In quel caso mostra quando è tornata e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una fattura che devi ancora pagare tu, da qualsiasi paese, diventa un’attività con l’importo, la scadenza e i dati di pagamento indicati nella fattura. Non succede con quelle pagate automaticamente, per esempio con un addebito diretto o una carta salvata. Quando un’email successiva conferma il pagamento, per esempio dal mittente, l’attività si chiude da sola. **Annulla** la ripristina per un giorno.

Un’attività che serve solo fino a un orario preciso, per esempio una conferma prima di una riunione, si chiude da sola dopo quell’ora. Passa in **Fatte / scartate** con la dicitura «Non serve più». **Annulla** la ripristina per un giorno.

Prima che un messaggio o un passaggio di consegne per qualcuno risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, comprese quelle di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che il lavoro è già stato completato, per esempio perché qualcuno ha fatto la richiesta e ha ricevuto una risposta affermativa, l’attività si chiude da sola. **Annulla** la ripristina per un giorno.

Se qualcun altro scrive nella stessa conversazione dopo che la bozza è stata preparata, **Invia** la mette in attesa: «Non inviata: nuovo messaggio nella conversazione». Nell’attività trovi il messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente cambia il programma, per esempio una festa si sposta in un’altra sede o una prenotazione viene annullata, The Machine aggiorna le attività da sola. Quelle ancora rilevanti seguono il nuovo programma. Quelle che non richiedono più nulla passano in **Fatte / scartate** con la dicitura «Non serve». La chat indica «Aggiornamento:» e spiega il motivo. **Annulla** le ripristina per un giorno.

Nelle prime attività compare un breve suggerimento con le azioni principali: **Chiedi modifiche** e **Non serve**, e l’indicazione che non viene inviato nulla finché non premi **Invia**. Il suggerimento scompare definitivamente quando usi il relativo pulsante o premi ×.

Il primo giorno, in cima ad Attività trovi un saluto e il nome della persona che aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così è pronta al tuo arrivo.

Ogni attività inizia con il titolo. La riga sotto indica di chi si tratta, l’organizzazione quando è pertinente (non solo perché una persona ci lavora), il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la pagina della persona nel Graph.

Se il Graph ha una foto o un logo, il nome e l’organizzazione li mostrano; altrimenti mostrano le iniziali. Un logo difficile da leggere in piccolo, per esempio bianco su sfondo trasparente o con una scritta larga, mostra anche l’iniziale.

A volte una riga discreta indica cosa non si sa, per esempio «Ultimo contatto 12 giorni fa via email; nessun contatto da allora». Compare quando l’ultimo contatto con la persona risale a tempo fa o non ha ricevuto risposta, e indica i canali non collegati, come WhatsApp. La tua Machine dice cosa non sa invece di tirare a indovinare.

Quando indica un canale non collegato, tocca **Connetti** accanto al nome per collegarlo.

Il titolo indica cosa bisogna fare e cambia solo se cambia il compito. Un’attività completata mantiene il suo titolo e mostra sotto come si è conclusa, per esempio «Fatta: Sam l’ha firmato martedì».

Sopra la bozza, una riga in grigio indica il messaggio da cui proviene, con il logo del servizio. Tocca la riga per aprire la conversazione nella stessa finestra di Posta in arrivo: una chat a cui puoi rispondere direttamente, con il campo di testo, oppure un’email nella sua conversazione, con **Rispondi** sotto. La bozza mostra il logo della destinazione, così capisci subito se si tratta di una risposta Slack o di un’email.

Se la bozza si basa su un contributo ricevuto altrove, per esempio un suggerimento di una persona del team su Slack, una riga lo indica, per esempio «In base a Sam in #ops». Tocca la riga per leggere il messaggio. La nota scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra un’unica conversazione in ordine cronologico: prima i messaggi precedenti a quello a cui si riferisce l’attività, poi le risposte. In WhatsApp, Telegram o Signal i tuoi messaggi sono a destra, come nell’app.

I messaggi dell’attività sono contrassegnati con «Questa attività» e sono aperti nella vista, in una chat e in una conversazione email. **Mostra messaggi precedenti** o scorrere verso l’alto aggiunge i messaggi più vecchi. Il resto della conversazione email è raccolto sopra e sotto il messaggio. **Torna all’attività**, contrassegnato da una freccia indietro nel menu **⋮**, chiude la conversazione e mostra l’attività.

In una conversazione email o WhatsApp, usa la graffetta, incolla uno screenshot nella risposta o trascina i file nella conversazione. Vedi [Posta in arrivo](inbox.md#open-and-reply).

Se la conversazione è in Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre sullo stesso messaggio. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email in testo semplice, i messaggi precedenti citati sono raccolti dietro **•••**, come in Gmail. Premilo per mostrarli. I link e gli indirizzi sono visualizzati come link, mai come testo semplice `<mailto:…>`.

Puoi leggere e scorrere un’email anche mentre le immagini vengono caricate.

Vedi [Posta in arrivo](inbox.md#open-and-reply) per i titoli lunghi delle conversazioni, i nomi dei mittenti e le tabelle larghe.

Un messaggio si apre allo stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo. È contrassegnato con «Questo messaggio» o «Nuovi messaggi».

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail che l’ha ricevuta. Su Android si apre nell’app Gmail, se installata.

**Dettagli** di un’email mostra solo le informazioni non presenti nell’intestazione, come gli indirizzi completi in Cc, Bcc o un indirizzo diverso per le risposte. Se non c’è altro da aggiungere, non mostra nulla.

Una risposta in un thread Slack mostra anche cosa è stato detto prima che iniziasse il thread. **Apri in Slack** o l’app del messaggio si trova nel menu **⋮**.

**Dettagli** mostra il nome, il progetto e l’area (tocca uno di questi elementi per modificarlo), la tua ultima nota e il risultato di un agente di programmazione. Il titolo apre la chat. Un’attività completata resta compatta; il messaggio da cui proviene si trova sotto **Dettagli**.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona e quello che stai aspettando, per esempio «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono o `N`) aggiunge un’attività per qualsiasi cosa. Crearla non invia nulla. Se non selezioni **Lavoro** o **Personale**, viene assegnata all’area giusta in base a chi la riguarda e all’argomento. Trova anche l’email a cui fa seguito, comprese quelle meno recenti.

Se chiudi il modulo prima di aggiungere l’attività, ritrovi il testo e le scelte la volta successiva, ma non i file. **Scarta** nel messaggio li elimina.

- **Scadenza**: inserisci un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14:00» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra le scelte rapide e **Scegli una data**.
- **Si ripete**: l’attività torna con una certa frequenza. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega fino a 5 persone o aziende a cui si riferisce.
- Icona del messaggio: allega il messaggio a cui si riferisce, per esempio un’email, un messaggio Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio disponibile alla tua Machine. Cerca per testo o mittente. Ogni risultato mostra la fonte, il mittente e la data.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file sul modulo. Sul telefono, usa la fotocamera accanto alla graffetta per scattare una foto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungere file](card-chat.md#add-files)). × rimuove un file.

I file restano associati all’attività e la tua Machine li legge mentre ci lavora. Puoi creare un’attività anche solo con i file: la tua Machine la compila a partire da un PDF o da un file di testo. Una foto appare come immagine in miniatura. Tocca l’immagine per vederla a grandezza naturale.
