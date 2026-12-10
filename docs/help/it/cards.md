---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo sì. Scopri cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 4eb23ffe514ff9be
---
La tua Machine legge tutte le novità e crea un’attività solo quando serve il tuo intervento. Un’attività per ogni questione, anche se coinvolge più messaggi.

## Dove trovi le attività

La pagina **Attività** le raggruppa così:

- **Appena fatto**: in cima trovi l’ultimo passaggio che hai confermato, come l’invio di un modulo o la risoluzione di un problema, completato mentre eri via. Resta qui finché non tocchi **Ho capito**, per un massimo di un giorno. Ricevi una notifica anche sul telefono.
- **Per te**: tutto ciò che aspetta te, con prima le scadenze entro domani. Ogni attività indica **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo porta a termine), **Serve il tuo intervento** (prima serve una tua decisione o una risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un dato o una scelta, una riga sotto il titolo spiega cosa serve), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un riepilogo di una riunione o il riepilogo giornaliero, indica che devi solo leggerlo, senza fare altro (**Fatto** lo rimuove).
- **Più vecchie**: attività chiuse, senza novità da una settimana (vedi sotto).
- **In attesa di altri**: attività chiuse in cui il prossimo passaggio spetta a qualcun altro (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [partono più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: ciò che hai promesso e ciò che altri hanno promesso a te. Scopri di più sulle [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività concluse, dalla più recente, con l’ora in cui sono state completate, ad esempio «Fatto 5 minuti fa». Le attività che sembrano già concluse sono contrassegnate con **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, ad esempio «Inviato. Spostato in Fatto.» o «Inviato. Spostato in Più tardi fino a lunedì». Se una risposta si limita a promettere che il lavoro verrà fatto, ad esempio «Te lo mando entro martedì», l’attività resta aperta: «Inviato. Lasciato aperto». **Apri** ti porta all’attività. Puoi cercare un’attività per titolo o per destinatario, anche in Più tardi e Fatto.

In **Per te** trovi prima le attività scadute o in scadenza entro domani, poi le domande della tua Fleet, i promemoria di una bacheca e infine tutto il resto. All’interno di ogni gruppo, le più recenti vengono prima. Un’attività resta al suo posto mentre la tua Machine la prepara e quando viene completata: cambia solo il contrassegno. Negli altri gruppi aperti, le attività scadute o in scadenza entro domani vengono prima, poi trovi le altre dalla più recente. La barra laterale mantiene lo stesso ordine.

**Sembra fatto** significa che la tua Machine ha rilevato che un’attività è completata, ad esempio «PR #3451 unita», ma non l’ha ancora chiusa. **Riapri** la rimette nell’elenco e la tua Machine ne tiene conto. Queste attività non risultano mai in ritardo. Se il contrassegno appare su un messaggio, l’attività si chiude automaticamente dopo un giorno, con l’opzione **Annulla**. Altrimenti, resta in attesa di **Segna come completata**.

Anche un’attività che hai già gestito tu, ad esempio rispondendo in Gmail o Slack, si chiude automaticamente. Una risposta che dice che un file è allegato, quando non lo è, non la chiude.

Se un messaggio arriva da un indirizzo che somiglia soltanto a quello di una persona che conosci, ad esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo dice chiaramente: «Questa non è Sam Lee». Il mittente viene mostrato con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona associata all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, ad esempio di una revisione o di una risposta, indica quel passaggio con **In attesa di:**. Si trova in **In attesa di altri**, chiusa sopra Torna più tardi, finché un nuovo messaggio non la riporta nell’elenco. Succede anche dopo che hai fatto una domanda: l’attività ricompare la mattina prima della scadenza, alla scadenza se è più tardi nella stessa giornata, oppure la mattina successiva una volta scaduta. Indica anche chi deve ancora rispondere.

Se un’attività dipende da un risultato che deve fornire qualcun altro, come un contratto firmato, **Dettagli** lo mostra in **Fatto quando**. Inviare la tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non mostra il risultato. A quel punto si chiude automaticamente, mostrando il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è il caso di sollecitare, l’attività ricompare con **Scrivi un breve sollecito** nella chat. Per cambiare cosa viene considerato completato, scrivilo nella chat.

Prima di chiuderla, la tua Machine confronta il risultato con quanto concordato nella conversazione, ad esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha verificato. Se c’è una differenza, hanno ignorato la tua approvazione o la tua parte di uno scambio è ancora aperta, l’attività ricompare e spiega il motivo.

Se la risposta è già su un’altra attività, ad esempio una risposta che stavi aspettando, si chiude l’attività in attesa e viene indicata l’altra, con **Annulla**. Così una risposta crea una sola attività.

Se il risultato comparirà su una pagina web pubblica indicata nei messaggi, ad esempio un articolo in cui comparirai, la tua Machine legge la pagina quando arriva il momento di sollecitare. Se il risultato è presente e non lo era quando l’attività è entrata in attesa, lo verifica allo stesso modo prima di chiuderla. Legge soltanto la pagina, come farebbe chiunque la visiti, e non invia mai nulla.

Se il risultato non è sulla pagina e la scadenza è ancora futura, la tua Machine la legge di nuovo la mattina dopo la scadenza. Altrimenti l’attività ricompare come prima, con «Verificato» o «Impossibile aprire» e la pagina nella chat.

Dopo una settimana senza novità, un’attività passa da Per te a **Più vecchie**, così al tuo ritorno trovi prima quelle più recenti. Per novità si intendono un nuovo messaggio o un’azione che hai eseguito, ad esempio un messaggio in chat, una modifica o un posticipo. Aprirla non conta.

Le attività urgenti, quelle con una scadenza vicina e quelle con un invio in corso restano in Per te. **Scarta tutto** contrassegna come non necessarie tutte le attività in Più vecchie dopo un’unica conferma, come fa **Non serve** su una singola attività, con **Annulla**. Una novità la riporta in Per te.

Un’attività che nessuno ha toccato per una settimana chiede una volta: **Serve ancora?** **Non serve** la chiude, con **Annulla**. **Tieni** la mantiene e non lo chiede più. Se non rispondi entro un’altra settimana, viene chiusa e spostata in Torna più tardi. Non viene più conteggiata sul numero dell’icona dell’app né nel riepilogo del mattino. Aprirla, inviare un messaggio in chat, modificarla, posticiparla o ricevere un nuovo messaggio la fa ricomparire.

Una volta a settimana, un progetto rimasto inattivo e senza attività aperte può generare un’attività con un prossimo passaggio specifico, per un massimo di tre alla settimana. Scopri di più sui [Progetti](projects.md).

Quando non serve il tuo intervento, la tua Machine si riposa e l’elenco resta vuoto. Mentre verifica, si riattiva e te lo comunica. Se una verifica non è riuscita o è in ritardo, la riga lo indica e mostra **Controlla ora**.

Le opzioni **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Sul telefono e sul computer viene mantenuta la stessa selezione. Quando è attiva Lavoro o Personale, **Mostra tutto** riporta alla vista completa. Un avviso sulla tua Machine stessa, ad esempio un componente che continua a riavviarsi, non è né di Lavoro né Personale e appare solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altra vista: in **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco mostra il nome dell’ultimo riepilogo del mattino o della sera e cosa ha conteggiato, ad esempio **Riepilogo di ieri sera** · 12 completate, 3 aperte. Toccalo per rileggere il riepilogo, con **Copia** per incollarlo dove vuoi. Una volta aperto o dopo aver toccato la **×**, resta disponibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non c’è un riepilogo recente, viene mostrato **Oggi finora**: cosa è stato completato oggi e cosa è ancora aperto, per Lavoro e Personale o solo per la vista selezionata.

Un’attività associata a un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di cambiarlo o rimuoverlo. Scopri di più sulle [attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Si sposta con essa anche ciò che può leggere e inviare. **Annulla** nella nota la riporta dov’era.

Quando per proseguire un’attività serve accedere all’altra area e tutti i messaggi da cui proviene si trovano lì, l’attività si sposta e prosegue da sola. Altrimenti mostra **Sposta in Lavoro** e non sposta nulla finché non la tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale viene assegnata automaticamente quando trova l’area giusta. Fino ad allora non è indicata come Lavoro o Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se ha bisogno di altri messaggi dell’altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai contrassegnato come Personale viene considerata Personale. Le email di un’altra tua azienda vengono assegnate alle attività di quell’azienda, mentre un’attività sulla tua vita privata, ad esempio un messaggio di famiglia inviato al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, ad esempio un cliente su WhatsApp, un ordine nella casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu resta sempre dove l’hai messa. Lavoro o Personale determina dove appare l’attività e con chi viene condivisa, mai dove risponde: la risposta va sempre nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non appare mai in una Fleet di lavoro o nel Graph del team.

Se hai almeno due attività in attesa, **Scorri** nell’intestazione di Per te le presenta una alla volta, nell’ordine dell’elenco, con la bozza completa e le opzioni **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa** e **Salta**.

Fatto la contrassegna come completata e passa alla successiva, con l’opzione Annulla. Sul computer, Invio invia ciò che è sullo schermo, `D` la contrassegna come completata, `S` la posticipa, `→` la salta ed Esc interrompe la procedura. Nell’intestazione trovi il tempo necessario al tuo ritmo, ad esempio «circa 2 min».

Al termine, viene indicato quante attività sono state inviate o chiuse e quante sono ancora in preparazione.

Le attività che ti fanno una domanda non vengono incluse: richiedono una tua risposta, non un tocco.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi su WhatsApp, Telegram e Signal arrivano entro circa 15 secondi. La tua Machine controlla i nuovi messaggi quando ce ne sono 40 in attesa o quando il più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, dalle 00:00 alle 06:30, i controlli si interrompono. I nuovi messaggi vengono comunque letti e conservati, poi controllati tutti insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, la sezione Controlli mostra «In pausa per la notte, riprende alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non ti allontani per un’ora. **Controlla ora** avvia sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per visualizzarla insieme a **Dettagli**, che apre la sezione Controlli in Connessioni. Se hai attività aperte, sul computer la trovi in cima. La breve riga appare solo durante un controllo, oppure se uno non è riuscito o è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare hanno una frequenza propria.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, una riga sopra le attività indica cosa ha trovato, da ogni fonte consultata, ad esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». Si riferisce solo a quel controllo: le attività già presenti nell’elenco restano invariate. Se una nuova attività deve aspettare il momento giusto, ad esempio il riepilogo del mattino, la riga indica fino a quando: «1 attività messa in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica con l’icona del servizio di provenienza. Trovi chi ha scritto, l’oggetto o le prime parole, e la nuova attività o il motivo per cui non serviva farne una, ad esempio «Solo in Cc, risponde un collega» o «Riunione già fissata per giovedì». Se il controllo non ha dato una motivazione chiara, la conversazione non ne mostra una. Toccala per leggerla e vedere cosa è stato detto intorno.

Vengono mostrate le prime 10. Tocca sotto per vedere le altre. Il numero accanto a un nome, ad esempio (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android su un messaggio già nell’elenco appare una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email ricevute. Le tue risposte vengono lette per avere contesto e rilevare promesse, ma non sono considerate nuove email. Le email che la tua Machine invia a te, come il riepilogo del mattino o un avviso di correzione, non vengono mai lette né mostrate. Le email sulla fatturazione, la prova o un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il passaggio successivo, ad esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Scopri di più su [Fallo](do-it.md) e [Posticipa](snooze.md).

**Chiedi modifiche** ti permette di indicare cosa cambiare: come svolgere l’attività oppure, quando una bozza è pronta, cosa modificare al suo interno. Se lasci la richiesta a metà, la ritrovi al tuo ritorno. **Annulla** la elimina.

**Segna come completata** indica che l’attività è stata gestita. Sul computer appare insieme agli altri pulsanti quando c’è spazio su una riga. Sul telefono è visibile sulle attività pronte senza bozza e su quelle che ti fanno una domanda; negli altri casi è in cima al menu **…**. L’attività scompare subito dall’elenco e nel messaggio compare **Annulla**. Per chiuderla prima, puoi scorrere il messaggio o trascinarlo fuori con il mouse. La modifica viene mantenuta.

Se l’hai gestita altrove, ad esempio con una risposta in Gmail o Slack o partecipando a una riunione, per un giorno dopo **Segna come completata** la tua Machine collega all’attività ciò che hai fatto altrove: un’email o un messaggio in chat inviato alle persone coinvolte, oppure una riunione con loro a cui hai partecipato, sugli account dell’area Lavoro o Personale. Non appare nell’attività. Fa parte della tua [esportazione delle conoscenze](knowledge-export.md). **Annulla** o **Riapri** rimuove il collegamento.

Per svolgere l’attività in un altro modo, scrivilo nella sua **Chat**. La risposta indica solo cosa è cambiato, ad esempio il posticipo e fino a quando. Se non è stato possibile modificare qualcosa, come una scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: affidala a un collega, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi una revisione](ask-to-review.md).
- **Ripeti…**: l’attività [si ripresenta a intervalli regolari](recurring.md).
- **Non serve**: l’attività scompare. Puoi indicare il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine ne tiene conto.

Tocca il titolo o **Nome** in **Dettagli** per rinominarla, oppure chiedilo nella chat, ad esempio «Rinominala …». Il titolo che scegli resta invariato.

**Riapri** ripristina un’attività chiusa. Può anche ricomparire automaticamente quando succede qualcosa di nuovo, ad esempio se ricevi un nuovo messaggio da qualcuno, ma non per una tua risposta. In quel caso indica quando è ricomparsa e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una bolletta che devi pagare di persona, da qualsiasi paese, diventa un’attività con l’importo, la scadenza e i dati di pagamento indicati. Le bollette pagate automaticamente, ad esempio con un addebito diretto o una carta registrata, non lo diventano. Se un’email successiva conferma che è stata pagata, ad esempio il mittente conferma di aver ricevuto il pagamento, l’attività si chiude automaticamente. **Annulla** la ripristina per un giorno.

Un’attività che serve solo fino a un momento preciso, ad esempio una conferma prima di una riunione, si chiude automaticamente dopo quel momento. Viene spostata in **Fatte / scartate** come «Non serve più». **Annulla** la ripristina per un giorno.

Prima che un messaggio o un passaggio di consegne per qualcun altro risulti pronto, la tua Machine controlla le chat recenti che hai avuto con le persone coinvolte, comprese le chat di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che l’attività è già stata gestita, ad esempio perché qualcuno è stato interpellato e ha risposto di sì, si chiude automaticamente. **Annulla** la ripristina per un giorno.

Se qualcun altro scrive nella stessa conversazione dopo la creazione della bozza, **Invia** la blocca: «Non inviato: nuovo messaggio nella conversazione». L’attività mostra quel messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente cambia i piani, ad esempio una festa si sposta in un’altra sede o una prenotazione viene annullata, The Machine aggiorna le attività di conseguenza. Quelle ancora pertinenti seguono i nuovi piani. Quelle che non richiedono più alcuna azione vengono spostate in **Fatte / scartate** come «Non serve», la chat indica «Aggiornamento:» e il motivo, e **Annulla** le ripristina per un giorno.

Alla prima apertura delle attività, un breve suggerimento mostra le azioni principali: **Chiedi modifiche** e **Non serve**, e ti ricorda che non viene inviato nulla finché non premi **Invia**. Il suggerimento scompare definitivamente dopo aver usato il pulsante corrispondente o aver premuto ×.

Il primo giorno, in cima alla sezione Attività trovi un saluto e il nome della persona che aspetta da più tempo una tua risposta. La sua risposta viene preparata per prima, così è pronta al tuo arrivo.

Ogni attività inizia con il titolo. La riga sotto indica a chi riguarda, l’organizzazione se pertinente (non solo perché qualcuno ci lavora), il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la pagina della persona nel Graph.

Se il Graph ha una foto o un logo, li mostra accanto al nome e all’organizzazione. Altrimenti mostra le iniziali. Se un logo è difficile da leggere in piccolo, ad esempio perché è bianco su sfondo trasparente o è un marchio molto largo, mostra anche l’iniziale.

A volte una riga in tono più discreto indica cosa non si sa, ad esempio «Ultimo contatto 12 giorni fa via email; nessuna novità da allora». Appare se l’ultimo contatto con quella persona è lontano nel tempo o senza risposta e indica i canali non collegati, come WhatsApp. La tua Machine dichiara ciò che non sa invece di tirare a indovinare.

Se viene indicato un canale non collegato, tocca Connetti accanto per collegarlo.

Il titolo indica cosa va fatto e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e mostra sotto come si è conclusa, ad esempio «Fatto: Sam l’ha firmato martedì».

Sopra la bozza, una riga in tono discreto indica il messaggio da cui proviene e mostra il logo del servizio. Toccalo per aprire la conversazione nella stessa finestra della Posta in arrivo: le chat si aprono come conversazioni a cui puoi rispondere, con il campo di testo; le email si aprono come conversazioni con **Rispondi** sotto. La bozza mostra il logo della destinazione, così sai subito se è una risposta su Slack o un’email.

Se la bozza tiene conto di un contributo ricevuto altrove, ad esempio il suggerimento di un collega su Slack, una riga lo indica, ad esempio «Basata su un messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Il collegamento scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra un’unica conversazione, dalla più vecchia alla più recente: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal, i tuoi messaggi sono a destra, come nell’app.

I messaggi relativi all’attività sono contrassegnati con «Questa attività» e aperti in vista, sia nella chat sia nella conversazione email. **Mostra messaggi precedenti** o lo scorrimento verso l’alto aggiunge i messaggi più vecchi. In un’email, il resto della conversazione è chiuso sopra e sotto il messaggio. **Torna all’attività** nel menu **⋮** chiude la conversazione e mostra l’attività.

In un’email in testo semplice, i messaggi precedenti citati sono raccolti dietro **•••**, come in Gmail. Premilo per visualizzarli. Link e indirizzi sono mostrati come link, mai come testo grezzo `<mailto:…>`.

Un messaggio si apre nello stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo ed è contrassegnato con «Questo messaggio» (o «Nuovi messaggi»).

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android, se hai l’app Gmail, si apre lì.

**Dettagli** di un’email mostra solo le informazioni non presenti nell’intestazione, ad esempio gli indirizzi Cc completi, il Bcc o un indirizzo diverso per le risposte. Se non c’è altro da aggiungere, non mostra nulla.

Una risposta in una conversazione Slack mostra anche cosa è stato detto prima dell’inizio della conversazione. **Apri in Slack** o l’app del messaggio si trovano nel menu **⋮**.

**Dettagli** mostra il nome, il progetto e l’area (tocca uno di questi elementi per modificarlo), la tua ultima nota e il risultato di un agente di programmazione. Il titolo apre la chat. Le attività completate occupano poco spazio; il messaggio da cui provengono si trova in **Dettagli**.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona da cui aspetti una risposta, ad esempio «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono o `N`) aggiunge un’attività per qualsiasi cosa. Crearla non invia nulla. Se non selezioni **Lavoro** o **Personale**, viene assegnata all’area giusta in base a chi e a cosa riguarda. Trova anche l’email a cui fa seguito, comprese quelle più vecchie.

Se chiudi la schermata prima di aggiungerla, il testo e le opzioni restano disponibili la volta successiva, ma non i file. **Scarta** nel messaggio li elimina.

- **Scadenza**: inserisci un giorno o un orario, ad esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore». Puoi scriverlo anche nella tua lingua. L’icona del calendario mostra le opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività si ripresenta a intervalli regolari. Scopri di più sulle [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a 5.
- Icona del messaggio: allega il messaggio pertinente, ad esempio un’email, un messaggio su Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio disponibile nella tua Machine. Cerca per testo o mittente. Ogni risultato mostra la provenienza, chi l’ha inviato e quando.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file nel modulo. Sul telefono, tocca la fotocamera accanto per scattare una foto. Puoi aggiungere fino a 5 file, come in chat (vedi [Aggiungi file](card-chat.md#add-files)). Tocca × per rimuovere un file.

I file restano nell’attività e la tua Machine li legge mentre ci lavora. Puoi allegare solo i file: la tua Machine ricava i dettagli dell’attività da un PDF o da un file di testo. Le foto vengono mostrate come piccole immagini. Toccane una per vederla a grandezza naturale.
