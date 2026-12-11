---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo ok. Ecco cosa significano le sue varie parti.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 4e30b1f0ec21e727
---
La tua Machine legge tutte le novità e crea un’attività solo quando serve il tuo intervento. Un’attività per ogni questione, anche se coinvolge più messaggi.

## Dove trovi le attività

La pagina **Attività** le raggruppa così:

- **Appena fatto**: in cima, trovi un ultimo passaggio che hai confermato, per esempio l’invio di un modulo o la risoluzione di un problema mentre non c’eri. Resta lì finché non tocchi **Ho capito**, per un giorno al massimo. Ricevi una notifica anche sul telefono.
- **Per te**: tutto quello che aspetta il tuo intervento, prima le attività in scadenza entro domani. Ognuna mostra **Preparata** (è pronta una bozza o un risultato, e **Fallo** o **Invia** lo mette in pratica), **Serve il tuo intervento** (prima serve una tua decisione o risposta; se il lavoro non può procedere o essere usato senza qualcosa che solo tu puoi dare, come un prezzo, un’informazione o una scelta, una riga sotto il titolo spiega cosa serve), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un briefing su una riunione o il riepilogo giornaliero, una riga che indica che è solo da leggere, senza altre azioni da fare (**Fatto** la rimuove).
- **Più vecchie**: attività ripiegate su cui non ci sono novità da una settimana (vedi sotto).
- **In attesa di altri**: attività ripiegate in cui il prossimo passo spetta a qualcun altro (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi [da inviare più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: quelle che hai fatto e quelle che ti hanno fatto. Scopri di più in [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Quelle che sembrano già completate sono contrassegnate come **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviato. Spostato in Fatte.» oppure «Inviato. Spostato in Più tardi fino a lunedì». Se la risposta si limita a promettere che il lavoro verrà fatto, per esempio «Lo invierò entro martedì», l’attività resta aperta: «Inviato. Lasciato aperto.» **Apri** ti porta all’attività. La ricerca trova un’attività per titolo o per destinatario, anche in Più tardi e Fatte.

In **Per te** compaiono prima le attività scadute o in scadenza entro domani, poi le domande della tua Fleet, quindi i promemoria di una bacheca e infine tutto il resto. In ogni gruppo, le più recenti vengono prima. Un’attività resta nella stessa posizione mentre la tua Machine la prepara e quando viene completata: cambia solo il contrassegno. Negli altri gruppi aperti, vengono prima le attività scadute o in scadenza entro domani, poi le altre dalla più recente. Anche la barra laterale mantiene lo stesso ordine.

**Sembra fatto** significa che la tua Machine vede che l’attività è completata, per esempio «PR #3451 unito», ma non è ancora stata chiusa. **Riapri** la rimette nell’elenco e la tua Machine ne fa tesoro. Queste attività non risultano mai in ritardo. Se il messaggio indica che è completata, si chiude automaticamente dopo un giorno e puoi usare **Annulla**. Altrimenti resta in attesa di **Segna come fatto**.

Anche un’attività che hai già gestito per conto tuo, per esempio rispondendo in Gmail o Slack, si chiude automaticamente. Una risposta che dice che c’è un file allegato quando non è vero, invece, non la chiude.

Se un messaggio arriva da un indirizzo che somiglia soltanto a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo segnala chiaramente: «Questo non è Sam Lee». Mostra la persona con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, non con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio una revisione o una risposta, indica il passaggio in sospeso con **In attesa di:**. Resta in **In attesa di altri**, ripiegata sopra Torna più tardi, finché un nuovo messaggio non la riporta in elenco. Lo stesso succede dopo che hai fatto una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi in giornata oppure la mattina successiva se la scadenza è già passata. Indica anche chi deve ancora rispondere.

Quando un’attività riguarda un risultato che deve fornire qualcun altro, per esempio un contratto firmato, **Dettagli** lo mostra come **Fatto quando**. L’invio della tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non conferma il risultato. A quel punto si chiude automaticamente e mostra il risultato, con **Annulla**. Se non arriva nulla entro il momento in cui è il caso di sollecitare, l’attività torna con **Scrivi un breve sollecito** nella chat. Per cambiare i criteri di completamento, scrivilo nella chat.

Prima di chiuderla, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha verificato. Se qualcosa è diverso, hanno saltato la tua approvazione o la tua parte dello scambio è ancora aperta, l’attività torna in elenco e spiega perché.

Se la risposta è già presente in un’altra attività, per esempio una risposta che stavi aspettando, si chiude invece l’attività in attesa e rimanda all’altra, con **Annulla**. Così una risposta corrisponde a una sola attività.

Se il risultato sarà visibile su una pagina web pubblica indicata nei messaggi, per esempio una pagina con il tuo nome tra i partecipanti, quando arriva il momento di sollecitare la tua Machine la controlla. Se il risultato è visibile e non lo era quando l’attività è entrata in attesa, lo verifica allo stesso modo prima di chiuderla. Si limita a leggere la pagina, come farebbe qualsiasi visitatore, e non invia mai nulla.

Se il risultato non è visibile e la scadenza non è ancora passata, la tua Machine ricontrolla la pagina la mattina dopo la scadenza. Altrimenti l’attività torna come prima, con «Controllata» o «Impossibile aprirla» e la pagina nella chat.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza trovi prima quelle nuove. Per novità si intende un nuovo messaggio o qualcosa che hai fatto, come scrivere nella chat, modificare o posticipare l’attività. Aprirla non conta.

Le attività urgenti, quelle in scadenza a breve e quelle con un invio in corso restano in Per te. **Scarta tutto** segna come non necessarie tutte le attività in Più vecchie, dopo una sola conferma. Per contrassegnarle una per una, usa **Non serve**. Puoi annullare con **Annulla**. Se arriva una novità, l’attività torna in Per te.

Se nessuno tocca un’attività per una settimana, viene chiesto una volta: **Serve ancora?** Con **Non serve** la chiudi, con **Annulla** per annullare l’azione. **Tieni** la mantiene e la domanda non compare più. Se non rispondi per un’altra settimana, passa a Torna più tardi e non viene più conteggiata sul badge dell’app né nel riepilogo del mattino. Se la apri, scrivi nella chat, la modifichi o la posticipi, oppure se arriva un nuovo messaggio, torna in elenco.

Una volta a settimana, un progetto fermo e senza attività aperte può generare un’attività con un prossimo passo preciso, fino a tre alla settimana. Scopri di più in [Progetti](projects.md).

Quando non c’è nulla che richiede il tuo intervento, la tua Machine si mette a riposo e l’elenco resta vuoto. Mentre controlla, si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, la riga lo indica e mostra **Controlla ora**.

Le opzioni **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. La selezione è la stessa sul telefono e sul computer. Quando scegli Lavoro o Personale, **Mostra tutto** torna alla vista completa. Un avviso sulla tua Machine, per esempio un componente che continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

Anche la riga in cima all’elenco permette di passare direttamente all’altra vista: in **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco mostra il tuo ultimo riepilogo del mattino o della sera e cosa include, per esempio **Riepilogo di ieri sera** · 12 fatte, 3 aperte. Tocca la riga per rileggere il riepilogo, con **Copia** per copiarlo e incollarlo dove vuoi. Una volta aperto o chiuso con **×**, resta visibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non c’è un riepilogo recente, viene mostrato **Oggi finora**: cosa è stato completato oggi e cosa resta aperto, per Lavoro e Personale oppure solo per la vista selezionata.

Un’attività di un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. Con **Progetto** in **Dettagli** puoi cambiarlo o rimuoverlo. Scopri di più sulle [attività di un progetto](projects.md#a-project-s-to-dos).

Con **Area** in **Dettagli** puoi spostare un’attività nell’altra area. Anche le fonti che può leggere e da cui può inviare messaggi cambiano con lei. **Annulla** nella nota la riporta indietro.

Se un’attività ha bisogno dell’altra area per proseguire e tutti i messaggi da cui proviene sono lì, si sposta e continua automaticamente. Altrimenti compare **Sposta in Lavoro** e non si sposta finché non lo tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale si sposta da sola quando trova l’area giusta. Fino ad allora non è assegnata a Lavoro né a Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se per procedere ha bisogno di altri messaggi dell’altra area, chiede il permesso con **Usa questa email per questa attività**. Una casella di lavoro che hai contrassegnato come Personale viene considerata Personale. Le email indirizzate a un’altra tua azienda finiscono nelle attività di quell’azienda. Un’attività che riguarda la tua vita privata, per esempio un messaggio di famiglia arrivato al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Un’attività di lavoro che ti arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella tua casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu resta sempre dove l’hai messa. Lavoro o Personale stabilisce dove compare un’attività e con chi viene condivisa, mai dove viene inviata la risposta: la risposta va sempre nella conversazione da cui proviene, anche dopo uno spostamento, a meno che tu non scelga un’altra modalità.

Anche un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro da cui è arrivata l’email e non compare mai in una Fleet di lavoro o nel Graph del team.

Se ci sono almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco e con la bozza completa. Puoi usare **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa** e **Salta**.

Con Fatto l’attività viene completata e si passa alla successiva. Puoi annullare con Annulla. Su computer, Invio invia ciò che è sullo schermo, `C` chiede modifiche, `D` segna l’attività come completata, `S` la posticipa, `→` la salta ed Esc interrompe la sequenza. L’intestazione indica quanto tempo ci vuole al tuo ritmo, per esempio «circa 2 min».

**Chiedi modifiche** apre un campo al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia il testo che hai scritto, mentre Esc torna all’attività. A quel punto l’attività mostra **Riscrittura…** con le tue parole; Invio passa alla successiva mentre la bozza viene riscritta. Quando la nuova bozza è pronta, torna in fondo alla sequenza con l’etichetta **Nuova bozza**.

Anche le attività che ti fanno una domanda fanno parte della sequenza: **Rispondi** invia la tua risposta. Le attività ancora in preparazione si aggiungono appena sono pronte. Alla fine viene indicato cosa è stato inviato o chiuso e cosa è ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi WhatsApp, Telegram e Signal arrivano entro circa 15 secondi. Controlla i messaggi quando ce ne sono 40 in attesa oppure quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, dalle 00:00 alle 06:30, i controlli si interrompono: i nuovi messaggi vengono comunque letti e conservati, poi controllati insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, sotto Controlli, compare «In pausa per la notte. Recupero alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi nella chat oppure tocchi un’attività, i controlli riprendono normalmente finché non resti inattivo per un’ora. **Controlla ora** avvia sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per vedere il controllo, con **Dettagli** che apre Controlli in Connessioni. Se hai attività aperte, su computer il controllo si trova in cima. La riga breve compare solo mentre è in corso un controllo oppure se uno non è riuscito o è in ritardo. Puoi anche chiedere nella chat.

LinkedIn, X e Salesflare seguono i loro tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, sopra le attività compare una riga con i risultati di tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». La riga riguarda solo quel controllo: le attività già nell’elenco restano invariate. Se una nuova attività viene tenuta da parte per un momento più opportuno, per esempio il riepilogo del mattino, la riga indica fino a quando: «1 attività rimandata a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica, con l’icona della relativa fonte: chi ha scritto, l’oggetto o le prime parole e l’attività creata, oppure il motivo per cui non è servito farne una, per esempio «Solo in Cc, risponde una persona del team» o «Riunione già fissata per giovedì». Se il controllo indica solo un motivo vago, la conversazione non ne mostra uno. Tocca una voce per leggerla insieme al contesto.

Vengono mostrate le prime 10 voci. Tocca sotto per vedere le altre. Un numero dopo un nome, come (3), indica quanti nuovi messaggi sono arrivati in quella chat. Una notifica Android su un messaggio già nell’elenco compare una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email che ricevi. Le tue risposte vengono lette per capire il contesto e le promesse, ma non sono nuove email. Le email che la tua Machine invia a te, come il riepilogo del mattino o un avviso di correzione, non vengono mai lette né mostrate. Le email relative alla fatturazione, al periodo di prova o a un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passaggio, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Scopri di più in [Fallo](do-it.md) e [Posticipa](snooze.md).

**Chiedi modifiche** specifica cosa vuoi cambiare: il modo di procedere oppure, quando una bozza è pronta, cosa modificare nella bozza. Se lasci il testo a metà, lo ritrovi quando torni; **Annulla** lo elimina.

**Segna come fatto** indica che l’attività è stata gestita. Su computer resta insieme agli altri pulsanti, se c’è spazio su una riga. Sul telefono è visibile nelle attività pronte senza bozza o che ti fanno una domanda; altrimenti si trova in cima al menu **…**. L’attività scompare subito dall’elenco e nel messaggio compare **Annulla**. Scorri il messaggio per eliminarlo oppure trascinalo fuori con il mouse per chiuderlo subito. La modifica resta.

Hai gestito l’attività altrove, per esempio rispondendo in Gmail o Slack oppure partecipando a una riunione? Per un giorno dopo **Segna come fatto**, la tua Machine collega all’attività ciò che hai fatto altrove: un’email o un messaggio che hai inviato alle persone coinvolte, oppure una riunione con loro a cui hai partecipato, sugli account dell’area Lavoro o Personale. Non compare nell’attività, ma fa parte della tua [esportazione delle conoscenze](knowledge-export.md). **Annulla** o **Riapri** rimuove il collegamento.

Per completarla in un altro modo, scrivilo nella **Chat** dell’attività. La risposta indica solo cosa è cambiato, per esempio che l’attività è stata posticipata e fino a quando. Se non è stato possibile modificare qualcosa, come la scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegnala a una persona del team, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di esaminarla](ask-to-review.md).
- **Ripeti…**: l’attività [torna con una cadenza regolare](recurring.md).
- **Non serve**: l’attività scompare. Se vuoi, indica il motivo: **Non pertinente**, **Fatti sbagliati** oppure **Già gestito**. La tua Machine ne fa tesoro.

Tocca il titolo o **Nome** in **Dettagli** per rinominarla, oppure chiedilo nella chat, per esempio «Rinominala in …». Il titolo scelto resta.

**Riapri** rimette nell’elenco un’attività chiusa. Può anche tornare automaticamente quando succede qualcosa di nuovo, per esempio quando arriva un nuovo messaggio da una persona coinvolta, ma non quando rispondi tu. In questo caso mostra quando è tornata e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una bolletta che devi ancora pagare tu, di qualsiasi paese, diventa un’attività con importo, scadenza e dati di pagamento indicati nella bolletta. Le bollette pagate automaticamente, per esempio con addebito diretto o una carta registrata, non diventano attività. Quando un’email successiva conferma il pagamento, per esempio dal mittente, l’attività si chiude automaticamente. Puoi usare **Annulla** per riaprirla entro un giorno.

Un’attività che serve solo fino a un momento preciso, per esempio una conferma prima di una riunione, si chiude automaticamente dopo quel momento. Passa a **Fatte / scartate** con l’indicazione «Non serve più». Puoi usare **Annulla** per riaprirla entro un giorno.

Prima di segnalare come pronta una bozza o un passaggio da affidare a qualcuno, la tua Machine controlla le chat recenti con le persone coinvolte, incluse le chat di gruppo, e aspetta che Slack le legga. Se un messaggio successivo dimostra che l’attività è già stata completata, per esempio perché qualcuno ha fatto una richiesta e ha ricevuto risposta positiva, si chiude automaticamente. Puoi usare **Annulla** per riaprirla entro un giorno.

Se qualcuno scrive nella stessa conversazione dopo la creazione della bozza, **Invia** la mette in attesa: «Non inviato: nuovo messaggio nella conversazione». L’attività mostra quel messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente cambia il programma, per esempio una festa viene spostata in un’altra sede o una prenotazione viene cancellata, The Machine aggiorna autonomamente le attività. Se un’attività serve ancora, segue il nuovo programma. Se non c’è più nulla da fare, passa a **Fatte / scartate** con l’indicazione «Non serve». Nella chat compare «Aggiornamento:» con il motivo. Puoi usare **Annulla** per riaprirla entro un giorno.

Nelle prime attività compare un breve suggerimento sulle azioni principali: **Chiedi modifiche** e **Non serve**. Ti ricorda anche che non parte nulla finché non premi **Invia**. Il suggerimento scompare definitivamente quando usi il relativo pulsante o premi ×.

Il primo giorno, in cima ad Attività trovi un saluto e il nome della persona che aspetta da più tempo una tua risposta. La bozza di quella risposta viene preparata per prima, così è pronta quando arrivi.

Ogni attività inizia con il titolo. La riga sotto indica le persone coinvolte, l’organizzazione se pertinente, il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

Se nel Graph sono disponibili, nomi e organizzazioni mostrano la foto o il logo; altrimenti le iniziali. Se un logo non si distinguerebbe a quelle dimensioni, per esempio perché è bianco su sfondo trasparente o è un marchio molto largo, viene mostrata anche l’iniziale.

A volte una riga discreta indica cosa non è noto, per esempio «Ultimo contatto 12 giorni fa via email; nessuna novità da allora». Compare quando l’ultimo contatto è vecchio o senza risposta e indica anche i canali non collegati, come WhatsApp. La tua Machine dice quello che non sa invece di tirare a indovinare.

Se viene indicato un canale non collegato, tocca **Collega** accanto al nome per collegarlo.

Il titolo dice cosa c’è da fare e cambia solo se cambia l’attività. Un’attività completata mantiene il suo titolo e mostra sotto come si è conclusa, per esempio «Fatto: Sam l’ha firmato martedì».

Sopra la bozza, una riga discreta indica il messaggio da cui proviene e mostra il logo del servizio. Toccalo per aprire la conversazione nella stessa finestra di Posta in arrivo: una chat, a cui puoi rispondere direttamente nella chat usando il campo di testo; un’email, nel relativo thread con **Rispondi** sotto. La bozza mostra il logo della destinazione, così capisci subito se è una risposta su Slack o un’email.

Se la bozza si basa sul contributo di qualcuno in un’altra app, per esempio un suggerimento di un collega su Slack, una riga lo indica, per esempio «In base al messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. La riga scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) appare come un’unica conversazione, dalla più vecchia alla più recente: prima i messaggi che precedono quello relativo all’attività, poi le risposte successive. In WhatsApp, Telegram o Signal, i tuoi messaggi sono a destra, come nell’app.

I messaggi dell’attività sono contrassegnati con «Questa attività» e si aprono nella vista, nella chat o nel thread email. **Mostra messaggi precedenti**, oppure scorri verso l’alto, per aggiungere i messaggi meno recenti. Le altre email del thread sono raccolte sopra e sotto il messaggio. **Torna all’attività**, nel menu **⋮** e contrassegnato da una freccia indietro, chiude la conversazione e torna all’attività.

Se la conversazione è in Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre sullo stesso messaggio. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email di testo semplice, i messaggi precedenti citati vengono raccolti dietro **•••**, come in Gmail. Toccalo per visualizzarli. Link e indirizzi vengono mostrati come link, mai come testo grezzo `<mailto:…>`.

Puoi leggere e scorrere un’email mentre le immagini vengono ancora caricate.

Puoi aprire un messaggio allo stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo. Il messaggio è contrassegnato con «Questo messaggio» oppure «Nuovi messaggi».

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail che l’ha ricevuta. Su Android, se hai l’app Gmail, si apre lì.

I **Dettagli** di un’email mostrano solo le informazioni non presenti nell’intestazione, per esempio gli indirizzi Cc completi, Bcc o un indirizzo di risposta diverso. Se non ci sono altre informazioni da aggiungere, non vengono mostrati.

Una risposta in un thread Slack mostra anche i messaggi inviati prima dell’inizio del thread. **Apri in Slack** o l’app del messaggio si trova nel menu **⋮**.

**Dettagli** mostra il nome, il progetto, l’area (tocca una voce per cambiarla), la tua ultima nota e il risultato di un agente di programmazione. Tocca il titolo per aprire la chat. Un’attività completata resta sintetica; il messaggio da cui proviene si trova in **Dettagli**.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona a cui hai scritto, quello di cui aspetti la risposta: «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** su computer, **+** sul telefono o `N`) crea un’attività per qualsiasi cosa. La creazione non invia nulla. Se non scegli **Lavoro** o **Personale**, l’attività viene assegnata all’area giusta in base alle persone e all’argomento. Trova anche l’email a cui si riferisce, comprese quelle meno recenti.

Se chiudi il modulo prima di aggiungere l’attività, il testo e le opzioni selezionate restano salvati per la prossima volta; i file no. **Scarta** elimina il contenuto.

- **Scadenza**: inserisci un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra le date suggerite e **Scegli una data**.
- **Si ripete**: l’attività torna con una cadenza regolare. Scopri di più in [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende coinvolte, fino a 5.
- Icona del messaggio: allega il messaggio a cui si riferisce l’attività, come un’email, un messaggio su Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio disponibile nella tua Machine. Cerca per testo o mittente. Ogni risultato mostra la fonte, il mittente e l’ora.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file nel modulo. Sul telefono, tocca la fotocamera accanto alla graffetta per scattare una foto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungi file](card-chat.md#add-files)). Con × rimuovi un file.

I file restano allegati all’attività e la tua Machine li legge mentre ci lavora. Puoi creare un’attività anche solo con dei file: la tua Machine la compila a partire da un PDF o da un file di testo. Le foto vengono mostrate in piccolo; toccane una per vederla a grandezza naturale.
