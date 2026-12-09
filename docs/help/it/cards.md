---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo via. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 6c862ce72a8fddad
---
La tua Machine legge tutto ciò che arriva e crea un’attività solo quando qualcosa richiede il tuo intervento. Un’attività per ogni cosa, anche se riguarda più messaggi.

## Dove trovi le attività

La pagina **Attività** le raggruppa:

- **Appena fatto**: in cima, mostra un ultimo passaggio che hai confermato, come l’invio di un modulo o la risoluzione di un problema, completato mentre non c’eri. Resta lì finché non tocchi **Ho capito**, per un massimo di un giorno. La notifica arriva anche sul telefono.
- **Per te**: tutto ciò che aspetta il tuo intervento, prima le attività in scadenza entro domani. Ognuna mostra **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo rende effettivo), **Serve il tuo intervento** (prima serve una tua decisione o risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un dato o una scelta, una riga sotto il titolo spiega cosa), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un briefing di una riunione o il riepilogo giornaliero, una riga che indica che c’è solo da leggere, senza fare nulla (**Fatto** la rimuove).
- **Più vecchie**: attività senza novità da una settimana, raccolte in un gruppo chiuso (vedi sotto).
- **In attesa di altri**: attività in cui il prossimo passaggio spetta a qualcun altro, raccolte in un gruppo chiuso (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [arriveranno più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: ciò che hai promesso e ciò che gli altri hanno promesso a te. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Le attività che sembrano già completate sono contrassegnate con **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviato. Spostato in Fatte.» oppure «Inviato. Spostato in Più tardi fino a lunedì.» Se la risposta contiene solo una promessa di fare il lavoro, come «Lo invierò entro martedì», l’attività resta aperta: «Inviato. Lasciato aperto.» **Apri** ti porta all’attività. La ricerca trova le attività per titolo o per destinatario, anche in Più tardi e Fatte.

**Per te** mette prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, i promemoria di una bacheca e infine le altre. All’interno di ogni gruppo, le più recenti vengono prima. Un’attività mantiene la sua posizione mentre la tua Machine la prepara e quando è completata: cambia solo il contrassegno. Negli altri gruppi aperti, vengono prima le attività scadute o in scadenza entro domani, poi le altre dalla più recente. La barra laterale mantiene lo stesso ordine.

**Sembra fatto** significa che la tua Machine vede l’attività come completata, per esempio «PR #3451 unito», ma non è ancora stata chiusa. **Riapri** la rimette nell’elenco e aiuta la tua Machine a imparare. Queste attività non risultano mai in ritardo. Quando un messaggio ne indica il completamento, si chiude da sola dopo un giorno e compare **Annulla**. Altrimenti resta in attesa di **Segna come fatto**.

Anche un’attività che hai già gestito tu, per esempio rispondendo su Gmail o Slack, si chiude da sola. Una risposta che dice che è allegato un file quando non lo è non la chiude.

Se un messaggio arriva da un indirizzo che sembra appartenere a una persona che conosci, ma non è il suo, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo dice chiaramente: «Non è Sam Lee». Mostra l’indirizzo effettivo della persona, mai il nome usato dal mittente. La tua Machine verifica il messaggio con la persona associata all’indirizzo che hai già, mai con chi lo ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio una revisione o una risposta, indica il passaggio con **In attesa di:**. Resta in **In attesa di altri**, nel gruppo chiuso sopra Torna più tardi, finché un nuovo messaggio non la riporta nell’elenco. Lo stesso vale dopo che hai fatto una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi oggi, oppure la mattina dopo se la scadenza è passata. Indica anche chi deve ancora rispondere.

Quando un’attività riguarda un risultato che deve fornire qualcun altro, come un contratto firmato, **Dettagli** lo mostra in **Fatto quando**. Inviare la tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non mostra il risultato, poi si chiude da sola e mostra il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è ora di sollecitare, ricompare con **Scrivi un breve sollecito** nella chat. Per cambiare cosa conta come completamento, scrivilo nella chat.

Prima di chiuderla, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha controllato. Se qualcosa è diverso, hanno saltato la tua approvazione o una tua parte dello scambio è ancora in sospeso, l’attività ricompare e spiega perché.

Se la risposta è già presente in un’altra attività, per esempio una risposta che hai ricevuto, si chiude invece l’attività in attesa e rimanda a quella, con **Annulla**, così una risposta genera una sola attività.

Se il risultato sarà visibile su una pagina web pubblica indicata nei messaggi, per esempio un articolo che ti menziona, al momento di sollecitare la tua Machine legge quella pagina. Se il risultato è visibile e non lo era quando l’attività è stata messa in attesa, lo verifica allo stesso modo prima di chiuderla. Si limita a leggere la pagina, come farebbe un visitatore, e non invia mai nulla.

Se il risultato non è visibile sulla pagina e la scadenza non è ancora passata, la tua Machine la legge di nuovo la mattina dopo la scadenza. Altrimenti l’attività ricompare come prima, con «Controllata» o «Impossibile aprirla» e la pagina nella chat.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza le attività recenti vengono prima. Per «nessuna novità» si intende che non ci sono nuovi messaggi né azioni che hai fatto, come un messaggio in chat, una modifica o un posticipo. Aprirla non conta.

Le attività urgenti, in scadenza a breve o con un invio in corso restano in Per te. **Scarta tutto** segna come non necessarie tutte le attività in Più vecchie dopo una sola conferma, come fa **Non serve** per una singola attività. Puoi annullare con **Annulla**. Una novità su un’attività la riporta in Per te.

Un’attività che nessuno ha toccato per una settimana chiede una volta: **Serve ancora?** **Non serve** la chiude, con la possibilità di **Annulla**. **Tieni** la mantiene e la domanda non ricompare. Se non rispondi entro un’altra settimana, l’attività passa nel gruppo Torna più tardi e non viene più conteggiata sul numero dell’icona dell’app né nel riepilogo del mattino. Aprirla, scrivere un messaggio in chat, modificarla, posticiparla o ricevere un nuovo messaggio la riporta nell’elenco.

Una volta alla settimana, un progetto rimasto inattivo e senza attività aperte può generare un’attività con un prossimo passaggio specifico, fino a tre a settimana. Vedi [Progetti](projects.md).

Quando non c’è nulla che richiede il tuo intervento, la tua Machine resta in pausa con l’elenco vuoto. Mentre controlla, si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, la riga lo indica e mostra **Controlla ora**.

**Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Sul telefono e sul computer trovi la stessa selezione. Quando è attivo Lavoro o Personale, **Mostra tutto** torna alla vista completa. Un avviso sulla tua Machine, per esempio se un componente continua a riavviarsi, non è né di Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altra vista: in **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco indica il tuo ultimo riepilogo del mattino o della sera e cosa conteggia, per esempio **Riepilogo di ieri sera** · 12 fatte, 3 aperte. Tocca la riga per rileggere il riepilogo, con **Copia** per incollarlo dove vuoi. Una volta aperto o dopo aver toccato la sua **×**, resta su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non c’è un riepilogo recente, viene mostrato **Oggi finora**: cosa è stato completato oggi e cosa è ancora aperto, per Lavoro e Personale oppure solo per la vista selezionata.

Un’attività collegata a un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di cambiarlo o rimuoverlo. Vedi [Le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Anche ciò che può leggere e inviare si sposta con lei. **Annulla** nella nota la riporta indietro.

Se un’attività ha bisogno dell’altra area per proseguire e tutti i messaggi da cui proviene sono lì, si sposta da sola e continua. Altrimenti mostra **Sposta in Lavoro** e non sposta nulla finché non lo tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale si sposta da sola nell’area giusta appena la individua. Fino ad allora non è né di Lavoro né Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Quando ha bisogno di altri messaggi dell’altra area, chiede con **Usa questa email per questa attività**. Un indirizzo di lavoro che hai contrassegnato come Personale conta come Personale. Le email di un’altra delle tue aziende vanno alle attività di quell’azienda. Un’attività sulla tua vita privata, per esempio una persona della famiglia che scrive al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella tua casella personale o una [promessa](promises.md) di lavoro, è di Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato a un’area resta sempre dov’è. Lavoro o Personale decide dove compare un’attività e con chi viene condivisa, mai dove invia le risposte: una risposta va sempre nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro né nel Graph del team.

Se ci sono almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco. Ogni bozza viene mostrata per intero, con **Invia** o **Fallo**, **Chiedi modifiche**, **Posticipa** e **Salta**. Sul computer, Invio invia ciò che è sullo schermo, `S` posticipa, `→` salta ed Esc interrompe. L’intestazione indica quanto ci vuole al tuo ritmo, per esempio «circa 2 min».

Alla fine mostra quante attività sono state inviate o chiuse e quante sono ancora in preparazione.

Le attività che ti fanno una domanda non sono incluse: richiedono una tua risposta, non un tocco.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi su WhatsApp, Telegram e Signal arrivano in circa 15 secondi. Controlla i messaggi ricevuti quando ce ne sono 40 in attesa o quando il più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, dalle 00:00 alle 06:30, i controlli si fermano: i nuovi messaggi vengono comunque letti e conservati, poi controllati insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Controlli sotto Connessioni compare «In pausa per la notte, recupero alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non ti assenti per un’ora. **Controlla ora** avvia sempre subito un controllo.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per visualizzarla, con **Dettagli**, che apre Controlli in Connessioni. Se hai attività aperte, sul computer la trovi in cima. Una breve riga compare solo mentre è in corso un controllo oppure quando un controllo non è riuscito o è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, una riga sopra le attività indica cosa ha trovato tra tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». La riga riguarda solo quel controllo: le attività già presenti nell’elenco restano invariate. Se una nuova attività viene messa da parte fino al momento giusto, per esempio il riepilogo del mattino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica con l’icona della rispettiva fonte: chi ha scritto, l’oggetto o le prime parole e la nuova attività oppure il motivo per cui non ne serviva una, per esempio «Solo in Cc, risponde un collega» o «Riunione già fissata per giovedì». Una conversazione non mostra il motivo se il controllo ne ha fornito uno vago. Tocca una voce per leggerla, insieme a ciò che è stato detto intorno.

Vengono mostrate le prime 10 voci. Toccando sotto, vedi le altre. Un numero dopo un nome, come (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android relativa a un messaggio già nell’elenco compare una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email indirizzate a te. Le tue risposte vengono lette per il contesto e le promesse, ma non sono nuove email. Le email inviate dalla tua Machine, come il riepilogo del mattino o un avviso di correzione, non vengono mai lette né elencate. Le email su fatturazione, prova o invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passaggio, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

**Chiedi modifiche** indica cosa cambiare: come procedere oppure, quando la bozza è pronta, cosa modificare nella bozza. Se lasci la richiesta a metà, la ritrovi quando torni. **Annulla** la elimina.

**Segna come fatto** indica che l’attività è stata gestita. Sul computer compare insieme agli altri pulsanti quando c’è spazio su una riga. Sul telefono è visibile nelle attività pronte senza bozza o in quelle che ti fanno una domanda. Negli altri casi si trova in cima a **…**. L’attività scompare subito dall’elenco e nel messaggio compare **Annulla**. Scorri il messaggio per chiuderlo oppure trascinalo fuori con il mouse. La modifica viene mantenuta.

Hai fatto altrove, per esempio rispondendo su Gmail o Slack o partecipando a una riunione? Per un giorno dopo **Segna come fatto**, la tua Machine collega all’attività ciò che hai fatto altrove: la tua email o il tuo messaggio in chat alle persone coinvolte, oppure una riunione a cui hai partecipato con loro, sugli account di Lavoro o Personale. Non compare nell’attività. Fa parte della tua [esportazione dei dati](knowledge-export.md). **Annulla** o **Riapri** la rimuove.

Per completare l’attività in un altro modo, scrivilo nella sua **Chat**. La risposta indica solo cosa è cambiato, per esempio il posticipo e fino a quando. Se non è stato possibile modificare qualcosa, come una scadenza, te lo dice.

In **…**:

- **Passa…**: assegnala a un collega, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di rivederla](ask-to-review.md).
- **Ripeti…**: l’attività [torna a intervalli regolari](recurring.md).
- **Non serve**: l’attività scompare. Se vuoi, scegli un motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine impara da questa scelta.

Tocca il titolo o **Nome** in **Dettagli** per rinominarla, oppure chiedilo nella chat, per esempio «Rinominala …». Il titolo scelto resta.

**Riapri** riporta un’attività chiusa nell’elenco. Ricompare anche da sola quando succede qualcosa di nuovo, per esempio quando arriva un nuovo messaggio da quella persona, ma non per una tua risposta. In quel caso mostra quando è ricomparsa e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una fattura che devi ancora pagare tu, di qualunque paese, diventa un’attività con l’importo, la scadenza e i dettagli di pagamento indicati nella fattura. Le fatture pagate automaticamente, per esempio con addebito diretto o una carta registrata, non diventano attività. Quando un’email successiva conferma il pagamento, per esempio il mittente che conferma di averlo ricevuto, l’attività si chiude da sola. **Annulla** la riporta nell’elenco per un giorno.

Un’attività che serve solo fino a un orario preciso, come una conferma prima di una riunione, si chiude da sola dopo quell’ora. Passa in **Fatte / scartate** con la dicitura «Non serve più». **Annulla** la riporta nell’elenco per un giorno.

Prima che un messaggio o un passaggio di consegne per qualcuno risulti pronto, la tua Machine controlla le tue chat recenti con le persone coinvolte, comprese quelle di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che la questione è già risolta, per esempio perché è stato chiesto qualcosa e la risposta è stata sì, l’attività si chiude da sola. **Annulla** la riporta nell’elenco per un giorno.

Se qualcun altro ha scritto nella stessa conversazione dopo la creazione della bozza, **Invia** la mette in attesa: «Non inviato: nuovo messaggio nella conversazione». L’attività mostra quel messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente modifica i piani, per esempio una festa spostata in un’altra sede o una prenotazione annullata, The Machine aggiorna le attività. Quelle ancora necessarie seguono i nuovi piani. Quelle che non richiedono più nulla passano in **Fatte / scartate** con la dicitura «Non serve». Nella chat compare «Aggiornamento:» con il motivo e **Annulla** le riporta nell’elenco per un giorno.

Alla prima apertura delle attività, un breve suggerimento mostra le azioni principali: **Chiedi modifiche** e **Non serve**, e ricorda che non viene inviato nulla finché non premi **Invia**. Il suggerimento scompare definitivamente quando usi il relativo pulsante o premi ×.

Il primo giorno, in cima alla pagina Attività compare un saluto che indica chi aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così è pronta quando arrivi.

Ogni attività inizia con il titolo. La riga sotto indica di chi si tratta, l’organizzazione se pertinente, senza mostrarla solo perché qualcuno ci lavora, il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la sua pagina nel Graph.

I nomi e le organizzazioni mostrano la foto o il logo, se disponibile nel Graph, oppure le iniziali. Se un logo è difficile da leggere a quelle dimensioni, per esempio perché è bianco su sfondo trasparente o è un marchio orizzontale, viene mostrata anche l’iniziale.

A volte una riga discreta indica cosa non è noto, per esempio «Ultimo contatto 12 giorni fa via email; nessun aggiornamento da allora». Compare quando l’ultimo contatto è datato o senza risposta e indica i canali non collegati, come WhatsApp. La tua Machine dice cosa non sa invece di fare supposizioni.

Quando indica un canale non collegato, tocca **Collega** accanto al suo nome per aprire la relativa connessione.

Il titolo indica cosa bisogna fare e cambia solo quando cambia l’attività. Un’attività completata mantiene il titolo e mostra sotto come si è conclusa, per esempio «Fatto: Sam l’ha firmato martedì».

Sopra la bozza, una riga discreta indica il messaggio da cui proviene, con il logo del servizio. Tocca la riga per leggere la conversazione. La bozza mostra il logo della destinazione, così capisci subito se si tratta di una risposta su Slack o di un’email.

Se la bozza si basa su un contributo ricevuto altrove, per esempio un suggerimento di un collega su Slack, una riga lo indica, per esempio «Basata sul messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) viene mostrata come un’unica conversazione, dalla più vecchia: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal, i tuoi messaggi sono a destra, come nell’app. Il messaggio dell’attività è contrassegnato con «Questa attività» e viene aperto direttamente. **Mostra messaggi precedenti** aggiunge quelli più vecchi. Le altre email della conversazione sono raccolte sopra e sotto il messaggio.

Da una ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo, un messaggio si apre allo stesso modo ed è contrassegnato con «Questo messaggio» o «Nuovi messaggi».

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android, se hai l’app Gmail, la apre direttamente.

I **Dettagli** di un’email mostrano solo le informazioni non presenti nell’intestazione, come gli indirizzi completi in Cc, i destinatari in Ccn o un indirizzo di risposta diverso. Se non ci sono altre informazioni, non vengono mostrati.

Una risposta in una conversazione Slack mostra anche i messaggi precedenti all’inizio della conversazione. Anche il link di un’attività al messaggio corrispondente lo apre qui, con **Apri in Slack** nel menu **⋮**.

**Dettagli** mostra il nome, il progetto e l’area, che puoi modificare toccandoli, oltre all’ultima nota e al risultato di un agente di programmazione. Tocca il titolo per aprire la chat. Un’attività completata resta compatta; il messaggio da cui proviene si trova in **Dettagli**.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona, quello a cui aspetti risposta, per esempio «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono o `N`) crea un’attività per qualsiasi cosa. Crearla non invia nulla. Se non selezioni **Lavoro** o **Personale**, l’attività viene assegnata all’area giusta in base alla persona e all’argomento. Trova anche l’email a cui si riferisce, comprese quelle meno recenti.

Se chiudi la finestra prima di aggiungere l’attività, il testo e le selezioni vengono salvati e li ritrovi la volta successiva. I file non vengono salvati. **Scarta** nel messaggio li elimina.

- **Scadenza**: inserisci un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14:00» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra le opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività torna a intervalli regolari. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, come un’email o un messaggio su Slack, Teams, WhatsApp, Telegram o qualsiasi altro servizio disponibile nella tua Machine. Cerca per testo o mittente. Ogni risultato indica la fonte, chi l’ha inviato e quando.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file sul modulo. Sul telefono, tocca l’icona della fotocamera accanto per scattare una foto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungere file](card-chat.md#add-files)). Tocca × per rimuoverne uno.

I file restano allegati all’attività e la tua Machine li legge quando ci lavora. Puoi creare un’attività anche solo con dei file: la tua Machine la compila da un PDF o da un file di testo. Una foto viene mostrata come miniatura. Tocca la miniatura per vederla a grandezza naturale.
