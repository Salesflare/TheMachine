---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo via libera. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 16c4c591d1581b94
---
La tua Machine legge tutto ciò che arriva e crea un’attività solo quando serve il tuo intervento. Una sola attività per ogni questione, anche se riguarda più messaggi.

## Dove trovi le attività

La pagina **Attività** le raggruppa così:

- **Appena fatto**: in alto, mostra un ultimo passaggio che hai confermato, come l’invio di un modulo o la risoluzione di un problema mentre non c’eri. Resta qui finché non tocchi **Ho capito**, per un massimo di un giorno. La notifica arriva anche sul telefono.
- **Per te**: tutto ciò che aspetta il tuo intervento, prima le attività in scadenza entro domani. Ognuna mostra **Preparata** (una bozza o un risultato è pronto, e con **Fallo** o **Invia** lo porti a termine), **Serve il tuo intervento** (prima serve una tua decisione o una risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un’informazione o una scelta, una riga sotto il titolo ti spiega cosa serve), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un briefing su una riunione o il riepilogo giornaliero, una riga che indica che è solo da leggere e non richiede azioni (**Fatto** la rimuove).
- **Più vecchie**: attività senza novità da una settimana, raccolte sotto (vedi sotto).
- **In attesa di altri**: attività in cui il prossimo passo spetta a qualcun altro, raccolte sotto (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [partono più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: le promesse che hai fatto e quelle che altri hanno fatto a te. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività concluse, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Le attività che sembrano già concluse sono contrassegnate da **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviato. Spostato in Fatto.» oppure «Inviato. Spostato in Più tardi fino a lun.» Se la risposta si limita a promettere che il lavoro verrà fatto, per esempio «Lo invierò entro martedì», l’attività resta aperta: «Inviato. Lasciato aperto.» **Apri** ti porta all’attività. La ricerca trova le attività per titolo o per destinatario, anche in Più tardi e Fatto.

In **Per te** compaiono prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, i promemoria di una bacheca e infine tutto il resto. All’interno di ogni gruppo, le più recenti vengono prima. Un’attività resta nella stessa posizione mentre la tua Machine la prepara e quando è completata: cambia solo il contrassegno. Negli altri gruppi aperti compaiono prima le attività scadute o in scadenza entro domani, poi le altre dalla più recente. La barra laterale mantiene lo stesso ordine.

**Sembra fatto** indica che la tua Machine ha trovato un segnale che il lavoro è concluso. Finché l’attività è aperta, **Riapri** la rimette nell’elenco e la tua Machine ne tiene conto. Queste attività non risultano mai in ritardo. Quando un messaggio indica che il lavoro è concluso, l’attività si chiude automaticamente dopo un giorno e puoi usare **Annulla**. Altrimenti resta in attesa che tocchi **Segna come fatto**.

Se un messaggio indica che il lavoro era stato completato prima della prima notifica programmata, l’attività si chiude con **Annulla** e la notifica viene annullata.

Anche un’attività che hai già gestito, per esempio rispondendo in Gmail o Slack, si chiude automaticamente. Una risposta che dice che c’è un file allegato quando invece non c’è non la chiude.

Se il messaggio arriva da un indirizzo che assomiglia a quello di una persona che conosci, come sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo segnala chiaramente: «Questa non è Sam Lee». Mostra la persona con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, mai con chi lo ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio una revisione o una risposta, indica il passaggio con **In attesa di:**. Resta in **In attesa di altri**, raccolta sopra Torna più tardi, finché un nuovo messaggio non la riporta nell’elenco. Lo stesso vale dopo che hai fatto una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è prevista per più tardi oggi, oppure la mattina seguente una volta scaduta. Indica anche chi sta ancora aspettando.

Se un’attività riguarda un risultato che deve fornire qualcun altro, per esempio un contratto firmato, **Dettagli** lo mostra come **Fatto quando**. Inviare la tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non conferma il risultato. Poi si chiude automaticamente mostrando il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è previsto un sollecito, l’attività torna nell’elenco con **Scrivi un breve sollecito** nella chat. Per cambiare cosa viene considerato completato, scrivilo nella chat.

Prima di chiudere l’attività, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha controllato. Se qualcosa non corrisponde, hanno saltato la tua approvazione o la tua parte di uno scambio è ancora in sospeso, l’attività torna nell’elenco e spiega il motivo.

Se la loro risposta è già presente in un’altra attività, per esempio una risposta che hai ricevuto, l’attività in attesa si chiude e rimanda a quell’altra attività, con **Annulla**. Così una risposta corrisponde a una sola attività.

Se il risultato deve comparire su una pagina web pubblica indicata nei messaggi, per esempio un articolo che ti menzionerà, quando arriva il momento di sollecitare la tua Machine legge quella pagina. Se il risultato è presente e non lo era quando l’attività è entrata in attesa, lo verifica allo stesso modo prima di chiudere l’attività. Si limita a leggere la pagina, come farebbe chiunque, e non invia mai nulla.

Se il risultato non compare nella pagina e la scadenza non è ancora passata, la tua Machine la legge di nuovo la mattina dopo la scadenza. Altrimenti l’attività torna nell’elenco come prima, con «Controllata» o «Impossibile aprirla» e la pagina nella chat.

Dopo una settimana senza novità, un’attività passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza trovi prima quelle nuove. Per novità si intende un nuovo messaggio sull’attività o un’azione che hai eseguito, come un messaggio in chat, una modifica o un posticipo. Aprirla non conta.

Le attività urgenti, in scadenza a breve o con un invio in corso restano in Per te. **Scarta tutto** contrassegna tutte le attività in Più vecchie come non necessarie dopo una sola conferma, proprio come fa **Non serve** per una alla volta, con **Annulla**. Se arriva una novità, l’attività torna in Per te.

Dopo una settimana senza che nessuno intervenga, un’attività chiede una sola volta: **Serve ancora?** **Non serve** la chiude, con **Annulla**. **Tieni** la mantiene aperta e non verrà chiesto di nuovo. Se non rispondi per un’altra settimana, l’attività viene raccolta in Torna più tardi e non viene più conteggiata nel numero sull’icona dell’app o nel riepilogo del mattino. Se la apri, invii un messaggio in chat, la modifichi, la posticipi o arriva un nuovo messaggio, torna nell’elenco.

Una volta a settimana, un progetto inattivo senza attività aperte può generare un’attività con un solo passaggio successivo ben preciso, per un massimo di tre a settimana. Vedi [Progetti](projects.md).

Quando niente richiede il tuo intervento, la tua Machine si mette a riposo e l’elenco resta vuoto. Durante un controllo si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, la riga lo indica e sotto compare **Controlla ora**.

Le opzioni **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Sul telefono e sul computer la selezione è la stessa. Quando è attivo Lavoro o Personale, **Mostra tutto** torna alla visualizzazione completa. Un avviso sulla tua Machine, come un componente che continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altra opzione: in **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco mostra il titolo dell’ultimo riepilogo del mattino o della sera e il numero di attività incluse, per esempio **Riepilogo di ieri sera** · 12 completate, 3 aperte. Tocca la riga per rileggere il riepilogo, con **Copia** per incollarlo dove vuoi. Una volta aperto o toccato il suo **×**, resta disponibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non c’è un riepilogo recente, mostra **Oggi finora**: le attività completate oggi e quelle ancora aperte, per Lavoro e Personale oppure solo per l’opzione selezionata.

Un’attività di un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di cambiarlo o rimuoverlo. Vedi [Le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. L’accesso ai messaggi che può leggere e da cui può inviare si sposta insieme all’attività. **Annulla** nella nota la riporta indietro.

Se un’attività ha bisogno dell’altra area per proseguire e tutti i messaggi da cui deriva si trovano lì, si sposta automaticamente e continua. Altrimenti mostra **Sposta in Lavoro** e non sposta nulla finché non lo tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale si sposta automaticamente quando trova la sua area. Fino ad allora non è assegnata né a Lavoro né a Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui deriva. Se ha bisogno di altri messaggi dell’altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai etichettato Personale viene considerata Personale. Le email indirizzate a un’altra delle tue aziende finiscono nelle attività di quell’azienda. Un’attività che riguarda la tua vita privata, per esempio un familiare che scrive al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella tua casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato personalmente resta sempre dove l’hai messa. Lavoro o Personale determina dove compare e con chi è condivisa, mai dove risponde: la risposta va sempre nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un’altra modalità.

Anche se è Personale, un’attività di questo tipo risponde dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro o nel Graph del team.

Se hai almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta nell’ordine dell’elenco, con ogni bozza completa e le opzioni **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa** e **Salta**.

Fatto la contrassegna come completata e passa alla successiva, con Annulla. Sul computer, Invio invia ciò che è sullo schermo, `C` chiede modifiche, `D` la contrassegna come completata, `S` la posticipa, `→` la salta ed Esc interrompe la sequenza. L’intestazione indica quanto tempo ci vorrà al tuo ritmo, per esempio «circa 2 min».

**Chiedi modifiche** apre un campo al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia il testo che hai scritto ed Esc torna all’attività. L’attività mostra **Riscrittura…** con le tue parole e, mentre la bozza viene riscritta, Invio passa alla successiva. Quando la nuova bozza è pronta, torna alla fine della sequenza con l’etichetta **Nuova bozza**.

Anche le attività che ti fanno una domanda rientrano nella sequenza: **Rispondi** permette di dare la tua risposta. Le attività ancora in preparazione si aggiungono appena sono pronte. Alla fine, un riepilogo indica quante sono state inviate o chiuse e quante sono ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi WhatsApp, Telegram e Signal arrivano in circa 15 secondi. Controlla i nuovi messaggi quando ce ne sono 40 in attesa o quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, da 00:00 a 06:30, i controlli si fermano: i nuovi messaggi vengono comunque letti e conservati, poi controllati tutti insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, la voce Controlli mostra «In pausa per la notte, recupero alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non ti assenti per un’ora. **Controlla ora** avvia sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non ci sono attività aperte, tocca la riga della tua Machine per visualizzarla, con **Dettagli**, che apre Controlli in Connessioni. Se ci sono attività aperte, la trovi in cima alla pagina sul computer. Una breve riga compare solo durante un controllo o quando un controllo non è riuscito o è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri ritmi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, una riga sopra le attività indica cosa ha trovato in tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». Si riferisce solo a quel controllo: le attività già presenti nell’elenco restano invariate. Se una nuova attività viene messa in attesa del momento giusto, per esempio del riepilogo del mattino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica, con l’icona del servizio di origine: chi ha scritto, l’oggetto o le prime parole e la nuova attività o il motivo per cui non ne serviva una, per esempio «Solo in copia, risponde un collega» o «Riunione già fissata per giovedì». Una conversazione non mostra il motivo se il controllo ne ha restituito solo uno generico. Tocca un elemento per leggerlo insieme al contesto della conversazione.

Vengono mostrati i primi 10 risultati. Tocca sotto per vedere gli altri. Un numero dopo un nome, come (3), indica quanti nuovi messaggi ha quella chat. Una notifica Android relativa a un messaggio già presente nell’elenco viene mostrata una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email ricevute. Le tue risposte vengono lette per capirne il contesto e rilevare le promesse, ma non sono nuove email. Le email della tua Machine, come il riepilogo del mattino o un avviso di correzione, non vengono mai lette né elencate. Le email su fatturazione, periodo di prova o inviti vengono lette normalmente.

## I pulsanti

Un’attività mostra il passaggio successivo, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipare un’attività](snooze.md).

**Chiedi modifiche** indica cosa cambiare: come svolgere l’attività oppure, quando una bozza è pronta, cosa modificare al suo interno. Se lasci il testo a metà, lo ritrovi quando torni. **Annulla** lo elimina.

**Segna come fatto** indica che l’attività è stata gestita. Sul computer compare insieme agli altri pulsanti quando c’è spazio su una riga. Sul telefono è visibile nelle attività pronte senza bozza e in quelle che ti fanno una domanda; altrimenti si trova in cima al menu **…**. L’attività scompare subito dall’elenco e nel messaggio compare **Annulla**. Scorri il messaggio per rimuoverlo oppure trascinalo con il mouse per chiuderlo subito. La modifica resta salvata.

Hai svolto l’attività altrove, per esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo aver toccato **Segna come fatto**, la tua Machine collega all’attività quello che hai fatto altrove: una tua email o un tuo messaggio in chat inviato alle persone coinvolte, oppure una riunione a cui hai partecipato con loro, sugli account dell’area Lavoro o Personale dell’attività. Non compare nell’attività. Fa parte dell’[esportazione delle tue conoscenze](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per completare l’attività in un altro modo, scrivilo nella **Chat**. La risposta indica solo cosa è cambiato, per esempio il posticipo e fino a quando. Se non è stato possibile modificare qualcosa, come la data di scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegnala a un collega, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di rivederla](ask-to-review.md).
- **Ripeti…**: l’attività [torna secondo una cadenza](recurring.md).
- **Non serve**: l’attività scompare. Se vuoi, indica il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine ne tiene conto.

Tocca il titolo o **Nome** in **Dettagli** per rinominarla, oppure chiedilo nella chat, per esempio «Rinominala …». Il titolo scelto resta invariato.

**Riapri** riporta nell’elenco un’attività chiusa. Può tornare anche automaticamente quando succede qualcosa di nuovo, per esempio se arriva un nuovo messaggio da quella persona, ma non per una tua risposta. In quel caso mostra quando è tornata e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una fattura che devi pagare personalmente, di qualsiasi paese, diventa un’attività con l’importo, la scadenza e i dati di pagamento indicati nella fattura. Le fatture pagate automaticamente, per esempio con addebito diretto o carta registrata, non diventano attività. Quando un’email successiva indica che è stata pagata, per esempio una conferma del mittente che il pagamento è arrivato, l’attività si chiude automaticamente. **Annulla** la riporta nell’elenco per un giorno.

Un’attività che serve solo fino a un momento preciso, per esempio una conferma da inviare prima di una riunione, si chiude automaticamente dopo quell’ora. Passa a **Fatte / scartate** con la dicitura «Non serve più». **Annulla** la riporta nell’elenco per un giorno.

Prima che un messaggio o un passaggio per qualcun altro risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, incluse quelle di gruppo, e aspetta che Slack le legga. Se un messaggio successivo indica che l’attività è già stata completata, per esempio perché è stato chiesto qualcosa e qualcuno ha risposto di sì, si chiude automaticamente. **Annulla** la riporta nell’elenco per un giorno.

Se qualcuno scrive nella stessa conversazione dopo la creazione della bozza, **Invia** la mette in attesa: «Non inviato: nuovo messaggio nella conversazione». L’attività mostra il messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente cambia il programma, per esempio una festa viene spostata in un’altra location o una prenotazione viene annullata, The Machine aggiorna le attività automaticamente. Un’attività ancora necessaria segue il nuovo programma. Se non c’è più nulla da fare, passa a **Fatte / scartate** con la dicitura «Non serve», la chat spiega il motivo dopo «Aggiornamento:» e **Annulla** la riporta nell’elenco per un giorno.

Quando crei le tue prime attività, compare un breve suggerimento sulle azioni principali: **Chiedi modifiche** e **Non serve**, e sul fatto che nulla viene inviato finché non premi **Invia**. Il suggerimento scompare definitivamente quando usi il relativo pulsante o premi ×.

Il primo giorno, in cima ad Attività compare un saluto con il nome della persona che aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così la trovi pronta quando arrivi.

Ogni attività comincia con il titolo. La riga sotto indica a chi riguarda, l’organizzazione se pertinente, il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

Se nel Graph è disponibile, il nome di una persona o di un’organizzazione mostra la sua foto o il suo logo; altrimenti mostra le iniziali. Se un logo è difficile da leggere in piccolo, per esempio perché è bianco su sfondo trasparente o perché è un marchio largo, viene mostrata anche l’iniziale.

A volte una riga discreta indica cosa non è noto, per esempio «Ultimo contatto 12 giorni fa via email; nessun aggiornamento da allora». Compare quando l’ultimo contatto con la persona è lontano nel tempo o è rimasto senza risposta e indica i canali non collegati, come WhatsApp. La tua Machine dice cosa non sa invece di fare supposizioni.

Se viene indicato un canale non collegato, accanto compare Connetti, che apre la relativa connessione.

Il titolo indica cosa bisogna fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e indica sotto come si è conclusa, per esempio «Fatto: Sam ha firmato martedì».

Sopra la bozza, una riga in grigio indica il messaggio da cui proviene e mostra il logo del servizio. Tocca la riga per aprire la conversazione nella stessa finestra di Posta in arrivo: una chat si apre come conversazione, con il campo per rispondere; un’email si apre come thread, con **Rispondi** sotto. La bozza mostra il logo della destinazione, così vedi subito se stai per inviare una risposta su Slack o un’email.

Se la bozza è stata preparata in base a un contributo ricevuto altrove, per esempio un suggerimento di un collega su Slack, una riga lo indica, per esempio «In base al messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra un’unica conversazione, dalla più vecchia alla più recente: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal i tuoi messaggi sono a destra, come nell’app.

I messaggi dell’attività sono contrassegnati da «Questa attività» e si aprono nella visualizzazione, in una chat o in un thread email. **Mostra messaggi precedenti** o lo scorrimento verso l’alto aggiunge i messaggi più vecchi. Un’email mostra il resto del thread, raccolto sopra e sotto. **Torna all’attività**, contrassegnato da una freccia indietro nel menu **⋮**, chiude la conversazione e torna all’attività.

In un’email o in una conversazione WhatsApp, usa la graffetta, incolla uno screenshot nella risposta oppure trascina i file nella conversazione. Vedi [Posta in arrivo](inbox.md#open-and-reply).

Se la conversazione si trova in Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre sullo stesso messaggio. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email in testo semplice, i messaggi precedenti citati vengono raccolti dietro **•••**, come in Gmail. Toccalo per mostrarli. I link e gli indirizzi sono visualizzati come link, mai come testo grezzo `<mailto:…>`.

Puoi leggere e scorrere un’email mentre le immagini vengono caricate.

Per i titoli lunghi delle conversazioni, i nomi dei mittenti e le tabelle larghe, vedi [Posta in arrivo](inbox.md#open-and-reply).

Un messaggio si apre allo stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo. È contrassegnato da «Questo messaggio» o «Nuovi messaggi».

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android, se hai l’app Gmail, la apre lì.

**Dettagli** di un’email mostra solo le informazioni non presenti nell’intestazione, come gli indirizzi completi in Cc, Ccn o un indirizzo di risposta diverso. Se non ci sono altre informazioni, non compare.

Una risposta in un thread Slack mostra anche cosa è stato detto prima che iniziasse il thread. **Apri in Slack** o nell’app del messaggio si trova nel menu **⋮**.

**Dettagli** mostra il nome, il progetto e l’area dell’attività (tocca una voce per modificarla), la tua ultima nota e il risultato di un agente di programmazione. Il titolo apre la chat. Un’attività completata resta compatta; il messaggio da cui proviene si trova in **Dettagli**.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona da cui aspetti una risposta, per esempio «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono o `N`) aggiunge un’attività per qualsiasi cosa. Crearla non invia nulla. Se non selezioni **Lavoro** o **Personale**, l’attività viene assegnata all’area giusta in base alla persona e all’argomento. Trova anche l’email a cui dà seguito, comprese quelle più vecchie.

Se la chiudi prima di aggiungerla, il testo e le opzioni saranno ancora disponibili la volta successiva; i file no. **Scarta** nel messaggio li rimuove.

- **Scadenza**: inserisci un giorno o un’ora, per esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra le opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività torna secondo una cadenza. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a un massimo di 5.
- Icona del messaggio: allega il messaggio pertinente, per esempio un’email, un messaggio Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio disponibile nella tua Machine. Cerca per testo o mittente. Ogni risultato indica la fonte, il mittente e la data.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file sul modulo. Sul telefono, la fotocamera accanto permette di scattare una foto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungere file](card-chat.md#add-files)). × rimuove un file.

I file restano associati all’attività e The Machine li legge mentre ci lavora. Puoi aggiungere anche solo dei file: The Machine crea l’attività a partire da un PDF o da un file di testo. Una foto viene mostrata come miniatura; toccala per vederla a grandezza naturale.
