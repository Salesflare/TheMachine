---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo via libera. Scopri cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 2ddc97b38d5ebec8
---
La tua Machine legge tutto ciò che arriva e crea un’attività solo quando qualcosa richiede il tuo intervento. Una sola attività per ogni questione, anche se riguarda più messaggi.

## Dove trovi le attività

La pagina **Attività** le raccoglie:

- **Appena fatto**: in alto trovi l’ultimo passaggio che hai confermato, per esempio l’invio di un modulo o la risoluzione di un problema mentre non c’eri. Resta lì finché non tocchi **Ho capito**, per un massimo di un giorno. Ricevi una notifica anche sul telefono.
- **Per te**: tutto ciò che aspetta il tuo intervento, con prima le attività in scadenza entro domani. Ognuna indica **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo rende effettivo), **Serve il tuo intervento** (prima serve una tua decisione o una risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un dato o una scelta, una riga sotto il titolo spiega cosa serve), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un briefing di una riunione o il riepilogo Daily, una riga che indica che è solo da leggere e non c’è nulla da fare. **Fatto** la rimuove.
- **Più vecchie**: attività chiuse, senza novità da una settimana (vedi sotto).
- **In attesa di altri**: attività chiuse in cui il prossimo passo spetta a qualcun altro (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [partono più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: ciò che hai promesso e ciò che gli altri hanno promesso a te. Scopri di più in [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività concluse, dalla più recente, con l’ora della conclusione, per esempio «Fatto 5 minuti fa». Le attività che sembrano già concluse sono contrassegnate con **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviato. Spostato in Fatto.» oppure «Inviato. Spostato in Più tardi fino a lunedì.» Se una risposta si limita a promettere di svolgere il lavoro, per esempio «Lo mando entro martedì», l’attività resta aperta: «Inviato. Lasciato aperto.» **Apri** ti porta all’attività. Puoi cercare un’attività per titolo o per destinatario, anche in Più tardi e Fatto.

In **Per te** compaiono prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, quindi i promemoria di una bacheca e infine tutto il resto. All’interno di ogni gruppo, le più recenti sono in cima. Un’attività mantiene la sua posizione mentre la tua Machine la prepara e quando viene completata: cambia solo il contrassegno. Negli altri gruppi aperti, le attività scadute o in scadenza entro domani compaiono per prime, le altre dalla più recente. La barra laterale mantiene lo stesso ordine.

**Sembra fatto** significa che la tua Machine vede che l’attività è conclusa, per esempio «PR #3451 unito», ma che non è ancora stata chiusa. **Riapri** la rimette nell’elenco e la tua Machine impara da questa scelta. Queste attività non risultano mai in ritardo. Se viene mostrata in un messaggio, si chiude da sola dopo un giorno e puoi usare **Annulla**. Altrimenti resta in attesa che selezioni **Segna come fatto**.

Anche un’attività che hai già gestito, per esempio rispondendo in Gmail o Slack, si chiude da sola. Una risposta che dice che un file è allegato quando non lo è, invece, non la chiude.

Se un messaggio arriva da un indirizzo che somiglia a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo dice chiaramente: «Questo non è Sam Lee». Mostra il mittente con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona associata all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività in attesa di qualcun altro, per esempio una revisione o una risposta, indica il passaggio con **In attesa di:**. Resta in **In attesa di altri**, chiusa sopra Torna più tardi, finché un nuovo messaggio non la riporta nell’elenco. Lo stesso vale dopo che hai risposto a una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se cade più tardi in giornata oppure la mattina successiva se è già passata. Indica anche chi deve ancora rispondere.

Se l’attività riguarda un risultato che deve fornire qualcun altro, come un contratto firmato, **Dettagli** lo mostra alla voce **Fatto quando**. Inviare la tua parte non la chiude: resta in **In attesa di altri** finché un messaggio non conferma il risultato, poi si chiude da sola mostrando il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è il caso di sollecitare, torna con **Scrivi un breve sollecito** nella chat. Per cambiare cosa conta come conclusione, scrivilo nella chat.

Prima di chiudere l’attività, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha controllato. Se qualcosa è diverso, non hanno aspettato il tuo via libera oppure la tua parte di uno scambio è ancora in sospeso, l’attività torna nell’elenco e spiega perché.

Se la risposta è già presente in un’altra attività, per esempio una risposta che devi dare, si chiude invece l’attività in attesa e rimanda all’altra con **Annulla**, così una sola risposta corrisponde a una sola attività.

Se il risultato deve comparire su una pagina web pubblica citata nei messaggi, per esempio un articolo che ti menzionerà, la tua Machine controlla quella pagina quando arriva il momento di sollecitare. Se il risultato è visibile, e non lo era quando l’attività è passata in attesa, lo verifica allo stesso modo prima di chiuderla. Si limita a leggere la pagina, come farebbe chiunque, e non invia mai nulla.

Se il risultato non compare sulla pagina e la scadenza non è ancora passata, la tua Machine la controlla di nuovo la mattina dopo la scadenza. Altrimenti l’attività torna come prima, con «Controllato» o «Impossibile aprire» e la pagina nella chat.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così, dopo qualche giorno di assenza, trovi prima le novità. Per novità si intende un nuovo messaggio o qualcosa che hai fatto sull’attività, come un messaggio in chat, una modifica o un rinvio. Aprirla e basta non conta.

Le attività urgenti, quelle in scadenza a breve e quelle con un invio in corso restano in Per te. **Scarta tutto** contrassegna come non necessarie tutte le attività in Più vecchie dopo una sola conferma, proprio come **Non serve** fa per una singola attività. Puoi annullare con **Annulla**. Se su una di queste attività arriva una novità, torna in Per te.

Un’attività che nessuno ha toccato per una settimana chiede una volta: **Serve ancora?** **Non serve** la chiude; puoi annullare con **Annulla**. **Tieni** la lascia aperta e non lo chiede più. Se non rispondi per un’altra settimana, passa a Torna più tardi e non viene più conteggiata sul badge dell’app né nel riepilogo del mattino. Aprirla, inviare un messaggio in chat, modificarla, posticiparla o ricevere un nuovo messaggio la riporta nell’elenco.

Una volta a settimana, un progetto fermo e senza attività aperte può generare un’attività con un prossimo passo specifico, fino a un massimo di tre a settimana. Scopri di più in [Progetti](projects.md).

Quando niente richiede il tuo intervento, la tua Machine si riposa e l’elenco resta vuoto. Durante un controllo, si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, lo indica e mostra **Controlla ora**.

Le opzioni **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. La selezione è la stessa sul telefono e sul computer. Quando è attiva Lavoro o Personale, **Mostra tutto** torna alla vista completa. Un avviso sulla tua Machine, per esempio un componente che continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altra vista: in **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco mostra il tuo ultimo riepilogo del mattino o della sera e il conteggio, per esempio **Riepilogo di ieri sera** · 12 fatte, 3 aperte. Tocca la riga per rileggere il riepilogo e usare **Copia** per incollarlo dove vuoi. Quando lo apri o tocchi la sua **×**, resta su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non hai un riepilogo recente, compare **Oggi finora**: ciò che è stato fatto oggi e ciò che è ancora aperto, per Lavoro e Personale o solo per la vista selezionata.

Un’attività di un progetto mostra il nome del progetto sotto il titolo. Toccandolo apri il progetto. **Progetto** in **Dettagli** permette di cambiarlo o rimuoverlo. Scopri di più sulle [attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Si sposta anche ciò che può leggere e inviare. **Annulla** nella nota la riporta dov’era.

Se un’attività ha bisogno dell’altra area per proseguire e tutti i messaggi da cui deriva si trovano lì, si sposta da sola e continua. Altrimenti mostra **Sposta in Lavoro** e non si sposta finché non la tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale si sposta da sola quando trova l’area corretta. Fino ad allora non è indicata né come Lavoro né come Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui deriva. Se ha bisogno di altri messaggi dall’altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai contrassegnato come Personale conta come Personale. Le email indirizzate a un’altra delle tue aziende finiscono nelle attività di quell’azienda. Un’attività sulla tua vita privata, per esempio un messaggio di famiglia al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato a un’area resta sempre dov’è. Lavoro o Personale stabilisce dove compare e con chi viene condivisa, mai dove risponde: la risposta va sempre nella conversazione di origine, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro o nel Graph del team.

Se ci sono due o più attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco, con ogni bozza completa e le opzioni **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa** e **Salta**.

Fatto la segna come completata e passa alla successiva. Puoi annullare con Annulla. Sul computer, Invio invia ciò che è sullo schermo, `D` la segna come completata, `S` la posticipa, `→` la salta ed Esc interrompe. L’intestazione indica quanto tempo serve al tuo ritmo, per esempio «circa 2 min».

Alla fine, mostra quante attività sono state inviate o chiuse e quante sono ancora in preparazione.

Un’attività che ti fa una domanda non viene inclusa: serve una tua risposta, non un tocco.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi su WhatsApp, Telegram e Signal arrivano in circa 15 secondi. La tua Machine controlla i nuovi messaggi quando ne sono in attesa 40 o quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, da 00:00 a 06:30, i controlli si fermano: i nuovi messaggi vengono comunque letti e conservati, poi controllati tutti insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, la voce Controlli indica «In pausa per la notte, riprende alle 06:30». Se di notte fai clic, digiti o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non resti inattivo per un’ora. **Controlla ora** avvia sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per visualizzarla, insieme a **Dettagli**, che apre Controlli in Connessioni. Se hai attività aperte, la trovi in cima sul computer. Una breve riga compare solo mentre è in corso un controllo o se uno non è riuscito o è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, una riga sopra le attività indica cosa ha trovato, per ogni fonte letta, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». Si riferisce solo a quel controllo: le attività già nell’elenco restano invariate. Se una nuova attività è in attesa del momento giusto, per esempio del riepilogo del mattino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica con l’icona della fonte. Vedrai chi ha scritto, l’oggetto o le prime parole e la nuova attività, oppure il motivo per cui non serviva crearne una, per esempio «Solo in Cc, risponde un collega» o «Riunione già fissata per giovedì». Se il controllo ha fornito solo un motivo generico, la conversazione non ne mostra uno. Tocca una voce per leggerla e vedere anche i messaggi vicini.

Vengono mostrate le prime 10 voci; tocca sotto per vedere le altre. Il numero dopo un nome, per esempio (3), indica quanti nuovi messaggi contiene quella chat. Una notifica Android relativa a un messaggio già nell’elenco compare una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email ricevute. Le tue risposte vengono lette per capire il contesto e le promesse, ma non sono nuove email. Le email inviate dalla tua Machine, come il riepilogo del mattino o un avviso di aggiornamento, non vengono mai lette né elencate. Le email sulla fatturazione, sulla prova o su un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passaggio, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Scopri di più su [Fallo](do-it.md) e [Posticipa](snooze.md).

**Chiedi modifiche** ti permette di specificare cosa cambiare: come svolgere l’attività oppure, quando la bozza è pronta, cosa modificarvi. Se lasci il testo a metà, lo ritrovi quando torni. **Annulla** lo elimina.

**Segna come fatto** indica che l’attività è stata gestita. Sul computer compare insieme agli altri pulsanti quando c’è spazio su una riga. Sul telefono è visibile nelle attività pronte senza bozza o in quelle che ti chiedono qualcosa; altrimenti si trova in cima al menu **…**. L’attività lascia subito l’elenco e il messaggio mostra **Annulla**. Scorri il messaggio per eliminarlo oppure trascinalo fuori con il mouse per chiuderlo più rapidamente. La modifica resta.

Hai gestito l’attività altrove, per esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo **Segna come fatto**, la tua Machine collega all’attività ciò che hai fatto altrove: le email o i messaggi in chat che hai inviato alle persone coinvolte oppure una riunione con loro a cui hai partecipato, sugli account Lavoro o Personale dell’attività. Non lo mostra nell’attività. Fa parte della tua [esportazione dei dati](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per gestirla in un altro modo, scrivilo nella sua **Chat**. La risposta indica solo cosa è cambiato, per esempio il rinvio e fino a quando. Se non è stato possibile modificare qualcosa, per esempio una scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegna l’attività a un collega, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di controllarla](ask-to-review.md).
- **Ripeti…**: l’attività [torna a intervalli regolari](recurring.md).
- **Non serve**: l’attività viene rimossa. Se vuoi, puoi indicare il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine impara dalla scelta.

Tocca il titolo o **Nome** in **Dettagli** per rinominarla, oppure chiedilo nella chat, per esempio «Rinominala …». Il titolo che scegli resta.

**Riapri** riporta nell’elenco un’attività chiusa. Può tornare anche da sola quando succede qualcosa di nuovo, per esempio un loro messaggio, ma non quando rispondi tu. In quel caso mostra quando è tornata e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una bolletta che devi pagare personalmente, da qualsiasi Paese, diventa un’attività con l’importo, la scadenza e i dati di pagamento indicati. Le bollette pagate in automatico, per esempio con addebito diretto o carta registrata, non diventano attività. Se un’email successiva conferma il pagamento, per esempio il mittente ti dice di aver ricevuto il versamento, l’attività si chiude da sola. Puoi ripristinarla per un giorno con **Annulla**.

Un’attività valida solo fino a un momento preciso, per esempio una conferma da dare prima di una riunione, si chiude da sola dopo quell’ora. Passa a **Fatte / scartate** con l’indicazione «Non serve più». Puoi ripristinarla per un giorno con **Annulla**.

Prima che un messaggio o un passaggio di consegne risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, comprese quelle di gruppo, e aspetta che Slack le abbia lette. Se un messaggio successivo mostra che l’attività è già stata gestita, per esempio perché la richiesta è stata fatta e ha ricevuto risposta affermativa, l’attività si chiude da sola. Puoi ripristinarla per un giorno con **Annulla**.

Se qualcun altro ha scritto nella stessa conversazione dopo la creazione della bozza, **Invia** si ferma e mostra «Non inviato: nuovo messaggio nella conversazione». L’attività mostra quel messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per mandare la bozza così com’è.

Quando un messaggio più recente cambia i piani, per esempio una festa si sposta in un altro locale o una prenotazione viene annullata, The Machine aggiorna le attività da sola. Un’attività ancora necessaria segue i nuovi piani. Se non c’è più nulla da fare, passa a **Fatte / scartate** con l’indicazione «Non serve», la chat spiega il motivo dopo «Aggiornamento:» e puoi ripristinarla per un giorno con **Annulla**.

Quando crei le prime attività, un breve suggerimento mostra le azioni principali: **Chiedi modifiche** e **Non serve**, e spiega che non viene inviato nulla finché non premi **Invia**. Il suggerimento scompare definitivamente quando usi il relativo pulsante o premi ×.

Il primo giorno, in cima ad Attività trovi un messaggio di benvenuto che indica chi aspetta da più tempo una tua risposta. La bozza della risposta viene preparata per prima, così è pronta quando arrivi.

Ogni attività inizia con il titolo. La riga sotto indica di chi o di cosa si tratta, l’organizzazione quando pertinente, il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

Se nel Graph sono disponibili, i nomi e le organizzazioni mostrano una foto o un logo; altrimenti mostrano le iniziali. Un logo difficile da leggere in piccolo, per esempio bianco su sfondo trasparente o con una scritta molto larga, viene sostituito dalle iniziali.

A volte una riga discreta indica cosa non è noto, per esempio «Ultimo contatto 12 giorni fa via email; nessuna novità». Compare se l’ultimo contatto risale a tempo fa o non ha ricevuto risposta e indica i canali non collegati, come WhatsApp. La tua Machine dice cosa non sa invece di tirare a indovinare.

Se viene indicato un canale non collegato, tocca Connetti accanto al nome per collegarlo.

Il titolo descrive cosa bisogna fare e cambia solo se cambia l’attività. Un’attività completata conserva il titolo e mostra sotto come si è conclusa, per esempio «Fatto: Sam l’ha firmato martedì».

Sopra la bozza, una riga in grigio indica il messaggio da cui deriva, con il logo del servizio. Toccala per leggere la conversazione. La bozza mostra il logo della destinazione, così capisci subito se si tratta di una risposta su Slack o di un’email.

Se la bozza tiene conto di un contributo ricevuto altrove, per esempio il suggerimento di un collega su Slack, una riga lo indica, per esempio «Basato sul messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando una modifica sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra un’unica conversazione in ordine cronologico, dalla più vecchia: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal i tuoi messaggi sono a destra, come nell’app. Il messaggio dell’attività è contrassegnato con «Questa attività» e viene aperto direttamente. **Mostra messaggi precedenti** aggiunge quelli più vecchi. Un’email mostra il resto della conversazione chiuso sopra e sotto il messaggio.

In un’email di solo testo, i messaggi precedenti citati vengono nascosti dietro **•••**, come in Gmail. Toccalo per visualizzarli. I link e gli indirizzi sono mostrati come link, mai come testo semplice `<mailto:…>`.

Puoi aprire un messaggio allo stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo. Il messaggio è contrassegnato con «Questo messaggio» o «Nuovi messaggi».

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android si apre nell’app Gmail, se è installata.

**Dettagli** di un’email mostra solo le informazioni che non compaiono nell’intestazione, per esempio gli indirizzi Cc completi, Bcc o un indirizzo di risposta diverso. Se non ci sono altre informazioni, non mostra nulla.

Una risposta in una conversazione Slack mostra anche i messaggi precedenti all’inizio della conversazione. Il link di un’attività al messaggio a cui si riferisce lo apre anche qui, con **Apri in Slack** nel menu **⋮**.

**Dettagli** mostra il nome, il progetto e l’area dell’attività, che puoi toccare per modificarli, l’ultima nota e il risultato di un agente di programmazione. Tocca il titolo per aprire la chat. Un’attività completata resta sintetica; trovi il messaggio originale in **Dettagli**.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona da cui aspetti una risposta, per esempio «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, con **+** sul telefono o con `N`) crea un’attività per qualsiasi cosa. Crearla non invia nulla. Se non selezioni **Lavoro** o **Personale**, l’attività viene assegnata all’area corretta in base a chi e a cosa riguarda. Trova anche l’email a cui fa seguito, comprese quelle meno recenti.

Se chiudi il modulo prima di aggiungere l’attività, il testo e le scelte restano disponibili la volta successiva; i file no. **Scarta** nel messaggio li elimina.

- **Scadenza**: scrivi un giorno o un’ora, per esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra le scelte rapide e **Scegli una data**.
- **Si ripete**: l’attività torna a intervalli regolari. Scopri di più in [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a un massimo di 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, per esempio un’email o un messaggio su Slack, Teams, WhatsApp, Telegram o un altro servizio disponibile nella tua Machine. Cerca per testo o mittente. Ogni risultato mostra la fonte, chi ha scritto e quando.
- **File**: tocca la graffetta, incolla uno screenshot oppure trascina i file sul modulo. Sul telefono, tocca la fotocamera accanto per scattare una foto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungi file](card-chat.md#add-files)). Tocca × per rimuoverne uno.

I file restano associati all’attività e la tua Machine li legge mentre ci lavora. Puoi aggiungere anche solo file: la Machine crea l’attività a partire da un PDF o da un file di testo. Le foto vengono mostrate come immagini piccole. Toccane una per vederla a grandezza naturale.
