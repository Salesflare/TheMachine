---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per la tua conferma. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 07e7d10b3661a35d
---
La tua Machine legge tutto ciò che arriva e crea un’attività solo quando serve il tuo intervento. Una sola attività per ogni questione, anche se riguarda più messaggi.

## Dove trovi le attività

La pagina **Attività** le raccoglie:

- **Appena fatto**: in cima trovi l’ultimo passaggio che hai confermato, per esempio l’invio di un modulo o la gestione di un problema, completato mentre non c’eri. Resta qui finché non tocchi **Ho capito**, per un massimo di un giorno. Anche il tuo telefono ne viene informato.
- **Per te**: tutto quello che aspetta una tua risposta o decisione, con prima ciò che scade entro domani. Ogni attività mostra **Preparata** (una bozza o un risultato è pronto; **Fallo** o **Invia** lo esegue), **Serve il tuo intervento** (prima serve una tua decisione o risposta; quando il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un’informazione o una scelta, sotto il titolo trovi una riga che spiega cosa manca), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un briefing di una riunione o il riepilogo giornaliero, una riga che indica che è solo da leggere e non c’è niente da fare (**Fatto** la rimuove).
- **Più vecchie**: attività senza novità da una settimana, raccolte in una sezione chiusa più in basso.
- **In attesa di altri**: attività in cui il prossimo passo spetta a qualcun altro, raccolte in una sezione chiusa più in basso.
- **Torna più tardi**: attività posticipate, messaggi [da inviare più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: le promesse che hai fatto e quelle che altri hanno fatto a te. Scopri di più in [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Quelle che sembrano già completate sono contrassegnate con **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviato. Spostata in Fatte.» oppure «Inviato. Spostata in Torna più tardi fino a lunedì». Se la risposta si limita a promettere che il lavoro verrà fatto, per esempio «Te lo invio entro martedì», l’attività resta aperta: «Inviato. Lasciata aperta». **Apri** ti porta all’attività. Puoi cercare un’attività per titolo o per destinatario, anche in Torna più tardi e Fatte.

In **Per te** vengono prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, quindi i promemoria di una bacheca e infine tutto il resto. All’interno di ogni gruppo, le più recenti vengono prima. Un’attività mantiene la sua posizione mentre la tua Machine la prepara e anche quando è completata: cambia solo il contrassegno. Negli altri gruppi aperti, prima vengono quelle scadute o in scadenza entro domani, poi le altre in ordine dalla più recente. La barra laterale mantiene lo stesso ordine.

Subito dopo le attività in scadenza a breve vengono quelle più importanti; quelle che stanno perdendo rilevanza finiscono in fondo. La tua Machine valuta l’importanza in base a ciò che sa già: quanto conta, se hai fatto una promessa, se la scadenza è questa settimana, quanto conosci le persone coinvolte e se aspettare rende la situazione peggiore o meno rilevante. Non devi configurare nulla e non ci sono costi aggiuntivi per l’IA.

Se hai attivato gli [obiettivi](dashboard.md), un’attività che fa avanzare uno dei tuoi obiettivi viene prima delle altre non in scadenza a breve. Sotto trovi **Aiuta:** e il nome dell’obiettivo.

**Sembra fatto** significa che la tua Machine ha trovato un segnale che il lavoro è stato completato. Finché l’attività resta aperta, **Riapri** la rimette nell’elenco e la tua Machine impara dalla tua scelta. Queste attività non risultano mai in ritardo. Se un messaggio mostra che il lavoro è stato completato, l’attività si chiude da sola dopo un giorno e trovi **Annulla**. Altrimenti resta in attesa che tu selezioni **Segna come fatto**.

Se un messaggio mostra che il lavoro era già stato completato prima della prima notifica programmata, l’attività si chiude con **Annulla** e la notifica viene annullata.

Anche un’attività che hai già gestito tu, per esempio rispondendo in Gmail o Slack, si chiude da sola. Una risposta che dice che un file è allegato, quando in realtà non lo è, non la chiude.

Se un messaggio arriva da un indirizzo che somiglia a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo segnala chiaramente: «Questo non è Sam Lee». Mostra la persona con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio di una revisione o di una risposta, indica **In attesa di:** e il passaggio in questione. Rimane nella sezione chiusa **In attesa di altri**, sopra Torna più tardi, finché un nuovo messaggio non la riporta nell’elenco. Lo stesso vale dopo che hai risposto con una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi oggi, oppure la mattina successiva se la scadenza è passata. Indica anche chi sta ancora aspettando.

Se un’attività riguarda un risultato che deve fornire qualcun altro, per esempio un contratto firmato, **Dettagli** lo mostra alla voce **Fatto quando**. Inviare la tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non mostra il risultato, poi si chiude da sola e mostra il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è ora di sollecitare, l’attività torna con **Scrivi un breve sollecito** nella chat. Per modificare cosa si considera completato, scrivilo nella chat.

Prima di chiuderla, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha controllato. Se qualcosa è diverso, se hanno saltato la tua approvazione o se una tua parte dello scambio è ancora aperta, l’attività torna nell’elenco e spiega il motivo.

Se la risposta è già presente in un’altra attività, per esempio una risposta che stavi aspettando, si chiude l’attività in attesa e rimanda all’altra, con **Annulla**. Così una sola risposta corrisponde a una sola attività.

Se il risultato deve apparire su una pagina web pubblica indicata nei messaggi, per esempio un articolo in cui comparirà il tuo nome, quando arriva il momento di sollecitare la tua Machine visita quella pagina. Se il risultato è visibile, e non lo era quando l’attività ha iniziato ad aspettare, lo verifica allo stesso modo prima di chiuderla. Si limita a leggere la pagina, come farebbe qualsiasi visitatore, e non invia nulla.

Se il risultato non è visibile sulla pagina e la scadenza non è ancora passata, la tua Machine la controlla di nuovo la mattina dopo la scadenza. Altrimenti l’attività torna come prima e nella chat mostra «Controllato» o «Impossibile aprire» insieme alla pagina.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza trovi prima quelle nuove. Per novità si intende un nuovo messaggio o un’azione che hai fatto sull’attività, come un messaggio in chat, una modifica o un posticipo. Aprirla non conta.

Le attività urgenti, in scadenza a breve o con un invio in corso restano in Per te. Lo stesso vale per quelle importanti, che peggiorano se si aspetta, che hai promesso di completare o che aiutano un obiettivo, a meno che non stiano perdendo rilevanza. **Scarta tutto** contrassegna tutte le attività di Più vecchie come non necessarie dopo una sola conferma, proprio come fa **Non serve** per una singola attività, con **Annulla**. Se arriva una novità, l’attività torna in Per te.

Se nessuno interviene su un’attività per una settimana, la tua Machine chiede una volta: **Serve ancora?** **Non serve** la chiude, con **Annulla**. **Tieni** la mantiene aperta e non te lo chiede più. Se non rispondi per un’altra settimana, l’attività passa nella sezione chiusa Torna più tardi e non viene più conteggiata nell’icona dell’app né nel riepilogo del mattino. Se la apri, scrivi un messaggio in chat, la modifichi, la posticipi o arriva un nuovo messaggio, torna nell’elenco.

Una volta a settimana, un progetto che si è fermato e non ha attività aperte può ricevere un’attività con un prossimo passo preciso, fino a tre a settimana. Scopri di più in [Progetti](projects.md).

Quando non serve il tuo intervento, la tua Machine si mette a riposo e l’elenco resta vuoto. Durante un controllo, si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, lo indica nella riga, con **Controlla ora** sotto.

Le opzioni **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Il telefono e il computer mostrano la stessa selezione. Quando è attivo Lavoro o Personale, **Mostra tutto** ti riporta a tutte le attività. Gli avvisi sulla tua Machine, per esempio se una parte continua a riavviarsi, non sono né di Lavoro né personali e si vedono solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altra opzione: con **Solo personale** attivo, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco mostra il riepilogo più recente del mattino o della sera e il numero di attività incluse, per esempio **Riepilogo di ieri sera** · 12 completate, 3 aperte. Tocca la riga per rileggere il riepilogo e usare **Copia** per incollarlo dove vuoi. Dopo averlo aperto o aver toccato la **×**, resta disponibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non c’è un riepilogo recente, trovi **Oggi finora**: cosa è stato completato oggi e cosa è ancora aperto, per Lavoro e Personale oppure solo per l’opzione selezionata.

Un’attività di un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di cambiarlo o rimuoverlo. Scopri di più in [Attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Con l’attività si spostano anche i contenuti che può leggere e da cui può inviare messaggi. **Annulla** nella nota la riporta dov’era.

Se un’attività ha bisogno dell’altra area per proseguire e tutti i messaggi da cui proviene sono lì, viene spostata automaticamente e il lavoro continua. Altrimenti mostra **Sposta in Lavoro** e non viene spostata finché non lo tocchi. Un’attività che hai creato senza scegliere Lavoro o Personale viene spostata automaticamente quando la tua Machine capisce a quale area appartiene. Fino ad allora non è contrassegnata né come Lavoro né come Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se ha bisogno di altri messaggi dell’altra area, chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai contrassegnato come Personale viene considerata personale. I messaggi di un’altra tua azienda vanno alle attività di quell’azienda; un’attività sulla tua vita privata, per esempio un messaggio di famiglia arrivato al tuo indirizzo di lavoro, è personale fin dall’inizio.

Il lavoro che ricevi su un account personale, per esempio un cliente su WhatsApp, un ordine nella tua casella personale o una [promessa](promises.md) di lavoro, è considerato Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato a un’area resta sempre lì. Lavoro o Personale stabilisce dove appare un’attività e con chi viene condivisa, non dove invia le risposte: le risposte vanno sempre nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Anche un’attività Personale di questo tipo risponde sempre dall’indirizzo di lavoro a cui è arrivata l’email e non appare mai in un Fleet di lavoro o nel Graph del team.

Se hai almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco, con la bozza completa e le opzioni **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa** e **Salta**.

**Fatto** la segna come completata e passa alla successiva, con Annulla. Sul computer, Invio invia quello che vedi, `C` chiede modifiche, `D` la segna come completata, `S` la posticipa, `→` la salta e Esc interrompe la sequenza. Nell’intestazione trovi la durata stimata al tuo ritmo, per esempio «circa 2 min».

**Chiedi modifiche** mostra una casella al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia il testo che hai scritto, mentre Esc torna all’attività. L’attività mostra **Riscrittura…** insieme alle tue parole. Puoi premere Invio per passare alla successiva mentre la bozza viene riscritta. Quando la nuova bozza è pronta, riappare in fondo alla sequenza con l’etichetta **Nuova bozza**.

Se sotto la casella viene suggerita una modifica, toccala per richiederla subito.

Anche un’attività che ti fa una domanda compare nella sequenza: **Rispondi** ti permette di dare la tua risposta. Le attività ancora in preparazione si aggiungono appena sono pronte. Alla fine trovi il conteggio di ciò che è stato inviato o chiuso e di ciò che è ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi WhatsApp, Telegram e Signal arrivano in circa 15 secondi. Controlla i nuovi messaggi quando ce ne sono 40 in attesa oppure quando il più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, da 00:00 a 06:30, i controlli si fermano. I nuovi messaggi vengono comunque letti e conservati, poi controllati tutti insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Controlli, sotto Connessioni, compare «In pausa per la notte, riprenderà alle 06:30». Se di notte usi l’app, per esempio facendo clic, scrivendo, scorrendo, scrivendo in chat o toccando un’attività, i controlli riprendono normalmente finché non passi un’ora senza usarla. **Controlla ora** avvia sempre subito un controllo.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per vedere i dettagli, con **Dettagli**, che apre Controlli sotto Connessioni. Se hai attività aperte, sul computer trovi Controlla ora in cima. La riga breve compare solo durante un controllo, se uno non è riuscito o se è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, sopra le attività appare una riga con ciò che ha trovato in tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». La riga riguarda solo quel controllo: le attività già presenti nell’elenco restano in attesa come prima. Se una nuova attività viene messa da parte per un momento più adatto, per esempio il riepilogo del mattino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica, con l’icona del servizio di provenienza: chi ha scritto, l’oggetto o le prime parole e la nuova attività o il motivo per cui non serviva farne una, per esempio «Solo in Cc, risponde una persona del team» o «Riunione già fissata per giovedì». Se il controllo non ha trovato un motivo preciso, la conversazione non ne mostra uno. Tocca una conversazione per leggerla e vedere cosa è stato detto prima e dopo.

Vengono mostrate le prime 10. Tocca sotto per vedere le altre. Un numero dopo un nome, per esempio (3), indica quanti nuovi messaggi ha quella chat. Una notifica Android su un messaggio già presente nell’elenco compare una volta sola. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email che ricevi. Le tue risposte vengono lette per avere contesto e tenere traccia delle promesse, ma non sono nuove email. Le email che la tua Machine invia a te, come il riepilogo del mattino o un avviso di correzione, non vengono mai lette né mostrate. Le email su fatturazione, prova o invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passaggio, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Scopri di più in [Fallo](do-it.md) e [Posticipa](snooze.md).

Se un’attività è collegata a una conversazione in [Posta in arrivo](inbox.md), posticiparla posticipa anche la conversazione. Segnare come completata l’ultima attività aperta segna come completata anche la conversazione. Riaprire l’attività o annullarne il posticipo riporta la conversazione nell’elenco.

**Chiedi modifiche** indica cosa vuoi cambiare: il modo in cui svolgere l’attività oppure, quando una bozza è pronta, cosa modificare nella bozza. Se lasci il testo a metà, lo ritrovi quando torni. **Annulla** lo elimina.

Una bozza pronta può proporre **Altro approccio** sotto di sé. Aprilo per leggere la seconda bozza oppure tieni la prima. Scopri in [Fallo](do-it.md) come usare la seconda bozza o chiedere una modifica.

**Segna come fatto** indica che l’attività è stata gestita. Sul computer appare insieme agli altri pulsanti se c’è spazio su una riga. Sul telefono è visibile per un’attività pronta senza bozza o per una che ti fa una domanda; negli altri casi si trova in cima al menu **…**. L’attività scompare subito dall’elenco e nel messaggio trovi **Annulla**. Scorri il messaggio per eliminarlo oppure trascinalo fuori con il mouse per chiuderlo prima. La modifica resta.

Hai gestito l’attività altrove, per esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo aver selezionato **Segna come fatto**, la tua Machine collega all’attività ciò che hai fatto altrove: le email o i messaggi che hai inviato alle persone coinvolte, oppure una riunione a cui hai partecipato con loro, sugli account dell’area Lavoro o Personale a cui appartiene. Non appare nell’attività. Fa parte della tua [esportazione delle conoscenze](knowledge-export.md). **Annulla** o **Riapri** la rimuove.

Per completarla in un altro modo, scrivilo nella **Chat** dell’attività. La risposta indica solo cosa è cambiato, per esempio il posticipo e fino a quando. Se non è stato possibile modificare qualcosa, come una data di scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegnala a una persona del team, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di rivederla](ask-to-review.md).
- **Ripeti…**: l’attività [torna con una certa frequenza](recurring.md).
- **Non serve**: l’attività scompare. Se vuoi, puoi indicare il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine impara dalla scelta.

Tocca il titolo o **Nome** sotto **Dettagli** per rinominarla, oppure chiedi nella chat, per esempio «Rinominala …». Il titolo che scegli resta.

**Riapri** rimette nell’elenco un’attività chiusa. Può tornare anche da sola quando succede qualcosa di nuovo, per esempio quando ricevi un nuovo messaggio dalla persona, ma non quando rispondi tu. In quel caso indica quando è tornata e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una fattura che devi ancora pagare di persona, di qualsiasi paese, diventa un’attività con l’importo, la data di scadenza e i dettagli di pagamento indicati. Le fatture pagate automaticamente, per esempio con addebito diretto o carta salvata, non diventano attività. Se un’email successiva mostra che è stata pagata, per esempio una conferma del mittente, l’attività si chiude da sola. **Annulla** la riporta nell’elenco per un giorno.

Un’attività utile solo fino a un momento preciso, per esempio una conferma da inviare prima di una riunione, si chiude da sola dopo quel momento. Passa in **Fatte / scartate** con l’etichetta «Non serve più». **Annulla** la riporta nell’elenco per un giorno.

Prima che un messaggio o un passaggio di consegne per qualcun altro risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, incluse le chat di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che l’attività è già stata completata, per esempio perché la persona era stata interpellata e ha risposto di sì, si chiude da sola. **Annulla** la riporta nell’elenco per un giorno.

Se qualcun altro scrive nella stessa conversazione dopo la preparazione della bozza, **Invia** la mette in attesa: «Non inviato: nuovo messaggio nella conversazione». L’attività mostra quel messaggio con **Leggila** e **Rifai per questo messaggio**. Seleziona di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente modifica i piani, per esempio perché una festa si sposta in un altro locale o una prenotazione viene annullata, The Machine aggiorna le attività. Se è ancora utile, l’attività segue i nuovi piani. Se non c’è più niente da fare, passa in **Fatte / scartate** con l’etichetta «Non serve», la chat spiega «Aggiornamento:» e il motivo, e **Annulla** la riporta nell’elenco per un giorno.

Tra le prime attività trovi un breve suggerimento sulle azioni principali: **Chiedi modifiche** e **Non serve**. Ti ricorda anche che non viene inviato nulla finché non premi **Invia**. Il suggerimento scompare definitivamente quando usi il pulsante o premi ×.

Il primo giorno, in cima ad Attività trovi un messaggio di benvenuto che indica chi aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così è pronta quando arrivi.

Ogni attività inizia con il titolo. La riga sotto indica a chi si riferisce, l’organizzazione se pertinente (non solo perché una persona ci lavora), il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

Se il Graph contiene una foto o un logo, lo mostra accanto al nome o all’organizzazione; altrimenti mostra le iniziali. Se un logo non è leggibile in piccolo, per esempio perché è bianco su sfondo trasparente o perché è un marchio scritto molto largo, viene mostrata anche l’iniziale.

A volte una riga più discreta indica cosa non si sa, per esempio «Ultimo contatto 12 giorni fa via email; da allora, niente». Compare se l’ultimo contatto è vecchio o non ha ricevuto risposta e indica i canali non collegati, come WhatsApp. Invece di fare supposizioni, la tua Machine ti dice cosa non sa.

Se viene indicato un canale non collegato, tocca **Connetti** accanto al nome per collegarlo.

Il titolo indica cosa c’è da fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo, con sotto l’esito, per esempio «Fatto: Sam l’ha firmato martedì».

Sopra la bozza, una riga in grigio indica il messaggio da cui proviene, con il logo del servizio. Toccalo per aprire la conversazione nella stessa finestra di Posta in arrivo: una chat si apre come conversazione, con il campo per rispondere; un’email si apre come conversazione con **Rispondi** sotto. La bozza mostra il logo del servizio a cui verrà inviata, così vedi subito se si tratta di una risposta Slack o di un’email.

Se la bozza deriva da un contributo ricevuto altrove, per esempio un suggerimento di una persona del team su Slack, una riga lo indica, per esempio «Basata sul messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat, per esempio Slack, WhatsApp, Telegram o Intercom, mostra un’unica conversazione in ordine cronologico: prima i messaggi precedenti a quello a cui si riferisce l’attività, poi le risposte. In WhatsApp, Telegram o Signal i tuoi messaggi sono sulla destra, come nell’app.

I messaggi relativi all’attività sono contrassegnati con «Questa attività» e si aprono nella schermata, in una chat o in una conversazione email. **Mostra messaggi precedenti** o lo scorrimento verso l’alto aggiunge i messaggi più vecchi. In un’email, il resto della conversazione è raccolto in sezioni chiuse sopra e sotto il messaggio. **Torna all’attività**, indicato da una freccia indietro nel menu **⋮**, chiude la conversazione e mostra l’attività.

In un’email o in una conversazione WhatsApp, usa la graffetta, incolla uno screenshot nella risposta o trascina i file nella conversazione. Scopri di più in [Posta in arrivo](inbox.md#open-and-reply).

Se la conversazione è in Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre sullo stesso messaggio. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email di solo testo, i messaggi precedenti citati sono raccolti dietro **•••**, come in Gmail. Selezionalo per vederli. Link e indirizzi vengono mostrati come link, non come testo grezzo `<mailto:…>`.

Puoi leggere e scorrere un’email mentre le immagini si stanno ancora caricando.

Scopri di più in [Posta in arrivo](inbox.md#open-and-reply) su titoli lunghi delle conversazioni, nomi dei mittenti e tabelle larghe.

Puoi aprire un messaggio nello stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo. È contrassegnato con «Questo messaggio» o «Nuovi messaggi».

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android si apre nell’app Gmail, se installata.

In **Dettagli** di un’email trovi solo le informazioni non presenti nell’intestazione, per esempio gli indirizzi Cc completi, Ccn o un indirizzo diverso per le risposte. Se non c’è altro da aggiungere, non viene mostrato nulla.

Una risposta in una conversazione Slack mostra anche i messaggi scritti prima dell’inizio della conversazione. **Apri in Slack** o l’app usata per il messaggio si trovano nel menu **⋮**.

**Dettagli** mostra il nome, il progetto e l’area (tocca uno di questi elementi per modificarlo), la tua ultima nota e il risultato di un agente di programmazione. Tocca il titolo per aprire la chat. Un’attività completata resta compatta; il messaggio da cui proviene si trova in **Dettagli**.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona, quello a cui stai aspettando risposta, per esempio «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono o `N`) crea un’attività per qualsiasi cosa. Crearla non invia nulla. Se non selezioni **Lavoro** o **Personale**, viene assegnata all’area giusta in base a chi e a cosa riguarda. Trova anche l’email a cui si riferisce, comprese quelle più vecchie.

Se chiudi il modulo prima di aggiungere l’attività, ritrovi il testo e le opzioni la volta successiva, ma non i file. **Scarta** nel messaggio elimina tutto.

- **Scadenza**: scrivi un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore», anche nella tua lingua. L’icona del calendario offre opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività torna con una certa frequenza. Scopri di più in [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende coinvolte, fino a un massimo di 5.
- Icona del messaggio: allega il messaggio pertinente, per esempio un’email, un messaggio Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio a cui The Machine ha accesso. Cerca per testo o mittente. Ogni risultato mostra la provenienza, chi l’ha inviato e quando.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file nel modulo. Sul telefono, usa la fotocamera accanto per scattare una foto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungere file](card-chat.md#add-files)). Tocca × per rimuovere un file.

I file restano nell’attività e The Machine li legge mentre ci lavora. Puoi aggiungere solo file: la tua Machine crea l’attività partendo da un PDF o da un file di testo. Una foto viene mostrata come anteprima piccola. Tocca l’anteprima per vederla a grandezza naturale.
