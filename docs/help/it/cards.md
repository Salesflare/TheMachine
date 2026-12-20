---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo via libera. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: d2499e3d78ce8494
---
La tua Machine legge tutto ciò che arriva e crea un’attività solo quando serve il tuo intervento. Un’attività per ogni questione, anche se coinvolge molti messaggi.

Una chat a cui hai già risposto, una conversazione con l’assistenza di cui si occupa il tuo team o una proposta che nessuno ha chiesto di solito non compare nell’elenco.

## Dove si trovano le attività

La pagina **Attività** le raggruppa così:

- **Appena fatto**: in cima, mostra un ultimo passaggio che hai confermato, come l’invio di un modulo o la risoluzione di un problema, completato mentre non c’eri. Rimane finché non tocchi **Ho capito**, per un giorno al massimo, e ricevi una notifica anche sul telefono.
- **Per te**: tutto ciò che aspetta il tuo intervento, a partire da quello in scadenza entro domani. Ogni attività indica **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo mette in atto), **Serve il tuo intervento** (prima serve una tua decisione o una risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un’informazione o una scelta, sotto il titolo trovi una nota che lo spiega), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un briefing di riunione o il riepilogo giornaliero, una nota che indica che c’è solo da leggere e non c’è niente da fare (**Fatto** la rimuove).
- **Più vecchie**: attività chiuse, senza novità da una settimana (più avanti).
- **In attesa di altri**: attività chiuse in attesa del prossimo passaggio da parte di qualcun altro (più avanti).
- **Torna più tardi**: attività posticipate, messaggi che [arrivano più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (più avanti).
- **Promesse**: le promesse che hai fatto e quelle che gli altri hanno fatto a te. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui sono state completate, ad esempio «Fatto 5 minuti fa». Le attività che sembrano già completate sono contrassegnate da **Sembra fatto**.

A volte un’attività preparata include una breve nota su una scelta fatta dalla tua Machine, ad esempio il motivo per cui ha selezionato un altro orario. Tocca la nota per leggere il messaggio precedente o scoprire cosa ha imparato la tua Machine. I normali passaggi non hanno note. La tua Machine usa le fonti dell’area a cui appartiene l’attività e tralascia quelle private.

Dopo l’invio, una breve nota indica dove è finita l’attività, ad esempio «Inviato. Spostato in Fatte» oppure «Inviato. Spostato in Più tardi fino a lunedì». Se la risposta richiede una verifica, l’attività mostra «Inviato. Verifica se è stato completato…» mentre la tua Machine la legge.

Una risposta che si limita a promettere di fare il lavoro, ad esempio «Te lo mando entro martedì», lascia aperta l’attività. La notifica di invio spiega il motivo. **Apri** porta all’attività. La ricerca la trova per titolo o per destinatario, anche in Più tardi e Fatte.

In **Per te** compaiono prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, i promemoria di una bacheca e infine le altre. All’interno di ogni gruppo, l’ordine è dalla più recente. Un’attività mantiene la sua posizione mentre la tua Machine la prepara e quando è completata: cambia solo il contrassegno. Negli altri gruppi aperti, vengono prima quelle scadute o in scadenza entro domani, poi le altre dalla più recente. Anche la barra laterale mantiene lo stesso ordine.

Subito dopo le attività in scadenza a breve vengono quelle più importanti; in fondo quelle che stanno perdendo rilevanza. La tua Machine lo valuta in base a ciò che già sa: quanto è importante, se hai fatto una promessa, se c’è una scadenza questa settimana, quanto conosci le persone coinvolte e se aspettare peggiora la situazione o la rende meno rilevante. Non devi configurare nulla e non ci sono costi aggiuntivi per l’IA.

Con gli [obiettivi](dashboard.md) attivi, un’attività che fa avanzare uno dei tuoi obiettivi viene prima delle altre che non sono in scadenza a breve, con **Aiuta:** e il nome dell’obiettivo sotto.

**Sembra fatto** significa che la tua Machine ha trovato un segnale che indica che il lavoro è terminato. Finché l’attività è ancora aperta, **Riapri** la rimette nell’elenco e la tua Machine ne tiene conto. Queste attività non risultano mai in ritardo. Quando un messaggio indica che il lavoro è terminato, l’attività si chiude da sola dopo un giorno e mostra **Annulla**. Altrimenti, rimane in attesa che tu selezioni **Segna come fatto**.

Se un messaggio indica che il lavoro era già stato completato prima della prima notifica programmata, l’attività si chiude con **Annulla** e la notifica viene annullata.

Un’attività che richiede solo una risposta si chiude da sola quando la tua Machine legge la risposta che hai inviato, ad esempio in Gmail o Slack. Una sola emoji o una risposta che dice che è allegato un file, quando non lo è, non bastano a chiuderla.

Quando un messaggio arriva da un indirizzo che somiglia soltanto a quello di una persona che conosci, ad esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo segnala chiaramente: «Questo non è Sam Lee». Mostra la persona con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, ad esempio di una revisione o di una risposta, indica il passaggio con **In attesa di:**. Rimane in **In attesa di altri** finché un nuovo messaggio o l’orario del prossimo controllo non la riporta nell’elenco. Per aspettare solo una risposta, nella chat dell’attività chiedi di non ricevere promemoria.

Un’attività in attesa di una data finisce in **Torna più tardi** e mostra quando tornerà. Se la tua Machine ha promesso di fare una verifica, la esegue in quel momento e riporta ciò che ha trovato. Vedi [Posticipare un’attività](snooze.md).

Lo stesso vale dopo che hai fatto una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se cade più tardi in giornata oppure la mattina successiva se è già passata. Indica chi è ancora in attesa di una risposta e mostra il pulsante **Scrivi una Sollecita**, che prepara una breve bozza da controllare e inviare. Il riepilogo precedente è disponibile in **Dettagli**.

Apri la conversazione dalla riga con la fonte dell’attività per scrivere una Sollecita. Una volta inviata, l’attività torna in **In attesa di altri** fino al controllo successivo. Se eri tu a dover rispondere, l’attività può passare a **Fatto** quando la risposta risolve la questione. Una risposta che si limita a promettere il lavoro la lascia aperta.

Quando l’attività riguarda un risultato che deve fornire qualcun altro, come un contratto firmato, in **Dettagli** trovi **Fatto quando** e la descrizione del risultato. L’invio della tua parte non la chiude: rimane in **In attesa di altri** finché un messaggio non conferma il risultato. Poi si chiude da sola, mostrando il risultato e **Annulla**. Se non arriva nulla entro il momento in cui sollecitare, torna con **Scrivi una Sollecita**. Per cambiare cosa si considera completato, scrivilo nella chat.

Prima di chiuderla, la tua Machine confronta il risultato con quanto concordato nella conversazione, ad esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha verificato. Se qualcosa è diverso, se hanno saltato la tua approvazione o se la tua parte di uno scambio è ancora aperta, l’attività torna nell’elenco e spiega il motivo.

Se la risposta è già in un’altra attività, ad esempio una risposta a un messaggio inviato da loro, si chiude l’attività in attesa e si indica quella che contiene la risposta, con **Annulla**. Così una risposta corrisponde a una sola attività.

Se il risultato apparirà su una pagina web pubblica indicata nei messaggi, ad esempio un articolo in cui comparirai, quando sarà il momento di sollecitare la tua Machine leggerà la pagina. Se il risultato è presente e non lo era quando l’attività è passata in attesa, lo verifica allo stesso modo prima di chiuderla. Si limita a leggere la pagina, come farebbe chiunque, e non invia nulla.

Se il risultato non è sulla pagina e la scadenza non è ancora passata, la tua Machine la rilegge la mattina successiva alla scadenza. Altrimenti l’attività torna come prima, con la nota «Verificato» o «Impossibile aprire» e la pagina nella chat.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così le nuove vengono prima dopo qualche giorno di assenza. Per novità si intende un nuovo messaggio o qualcosa che hai fatto, come un messaggio in chat, una modifica o un posticipo. Aprire l’attività non conta.

Le attività urgenti, in scadenza a breve o con un invio in corso rimangono in Per te. Lo stesso vale per quelle importanti, che peggiorano se si aspetta, per le promesse che hai fatto e per quelle che aiutano un obiettivo, a meno che stiano perdendo rilevanza. **Scarta tutto** contrassegna tutte le attività in Più vecchie come non necessarie dopo una conferma, come fa **Non serve** una alla volta, con **Annulla**. Una novità le riporta in Per te.

Un’attività che nessuno ha toccato per una settimana chiede una volta: **Serve ancora?** **Non serve** la chiude, con **Annulla**. **Tieni** la mantiene e non te lo chiederà più. Se non rispondi per un’altra settimana, passa a Torna più tardi e il suo numero smette di comparire sull’icona dell’app e nel riepilogo mattutino. Se la apri, invii un messaggio in chat, la modifichi, la posticipi o arriva un nuovo messaggio, torna nell’elenco.

Una volta a settimana, un progetto fermo e senza attività aperte può generare un’attività con un prossimo passaggio specifico, fino a un massimo di tre a settimana. Vedi [Progetti](projects.md).

Quando non serve il tuo intervento, la tua Machine si riposa e l’elenco rimane vuoto. Durante un controllo si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, la riga lo indica e mostra **Controlla ora**.

I filtri **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Sul telefono e sul computer trovi la stessa selezione. Quando è attivo Lavoro o Personale, **Mostra tutto** torna alla visualizzazione completa. Un avviso sulla tua Machine, ad esempio un componente che continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

Anche la riga in cima all’elenco passa direttamente all’altro filtro: se è attivo **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco mostra il riepilogo mattutino o serale più recente e il numero di attività, ad esempio **Riepilogo di ieri sera** · 12 completate, 3 aperte. Toccalo per rileggere il riepilogo e usare **Copia** per incollarlo dove vuoi. Dopo averlo aperto o aver toccato la **×**, rimane su tutti i tuoi dispositivi fino al riepilogo successivo.

Quando in cima all’elenco compaiono più di tre elementi aggiuntivi, ad esempio il riepilogo, i passaggi di configurazione, una tappa importante, un’offerta o Appena fatto, vengono raggruppati in una riga con i loro nomi, dando la precedenza a ciò che richiede più attenzione. Tocca un nome per aprire quell’elemento oppure **Tutti** con il relativo numero per visualizzarli tutti, anche quelli con un nome troppo lungo. Se sono tre o meno, vengono mostrati singolarmente. Un limite di utilizzo, **Serve il tuo intervento** e gli altri avvisi non vengono mai raggruppati.

Se non c’è un riepilogo recente, compare **Oggi finora**: ciò che è stato completato oggi e ciò che è ancora aperto, per Lavoro e Personale o solo per il filtro selezionato.

Un’attività legata a un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. In **Dettagli**, **Progetto** permette di modificarlo o rimuoverlo. Vedi [Le attività di un progetto](projects.md#a-project-s-to-dos).

In **Dettagli**, **Area** sposta un’attività nell’altra area. Si spostano anche le fonti che può leggere e da cui può inviare. **Annulla** nella nota la riporta indietro.

Quando per proseguire un’attività serve l’altra area e tutti i messaggi da cui proviene si trovano lì, l’attività si sposta da sola e procede. Altrimenti mostra **Sposta in Lavoro** e non si sposta finché non lo tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale si sposta da sola nell’area corretta quando la trova. Fino ad allora non è assegnata né a Lavoro né a Personale e rimane privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se ha bisogno di altri messaggi dell’altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai contrassegnato come Personale viene considerata Personale. Le email destinate a un’altra delle tue aziende finiscono nelle attività di quell’azienda; un’attività che riguarda la tua vita privata, ad esempio un messaggio di famiglia arrivato all’indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, come un cliente su WhatsApp, un ordine nella tua casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato manualmente rimane sempre dove l’hai messa. Lavoro o Personale determina dove compare e con chi viene condivisa, mai dove invia la risposta: questa va sempre nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un’altra modalità.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro o nel Graph del team.

Se hai almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco, con ogni bozza per intero e i pulsanti **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa**, **Non serve** e **Salta**. Sul telefono, Posticipa e Non serve si trovano sotto **⋯**.

Fatto e Non serve chiudono l’attività e passano alla successiva, con Annulla. Sul computer, `O` la avvia, Invio invia ciò che è sullo schermo, `C` chiede modifiche, `D` la segna come completata, `S` la posticipa, `N` la contrassegna come non necessaria, `→` la salta, `←` torna a un’attività saltata, `Z` annulla e Esc interrompe. Ogni pulsante mostra il tasto corrispondente. Il pulsante indica quanto tempo richiede al tuo ritmo, ad esempio «2 min». Non viene inviato nulla senza la tua approvazione.

**Chiedi modifiche** apre un riquadro al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia ciò che hai scritto e Esc torna all’attività. L’attività mostra **Riscrittura…** con le tue parole; premi Invio per continuare mentre viene riscritta. Quando la nuova bozza è pronta, torna in fondo alla sequenza con l’etichetta **Nuova bozza**.

Se sotto il riquadro viene suggerita una modifica, toccala per richiederla subito.

Anche un’attività che ti fa una domanda compare nella sequenza: **Rispondi** permette di dare la risposta. Le attività ancora in preparazione si aggiungono quando sono pronte. Alla fine viene indicato quante attività sono state inviate o chiuse e quante sono ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi su WhatsApp, Telegram e Signal arrivano entro circa 15 secondi. La tua Machine controlla i messaggi quando ce ne sono 40 in attesa o quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, dalle 00:00 alle 06:30, i controlli si interrompono: i nuovi messaggi vengono comunque letti e conservati, poi controllati tutti insieme alle 06:30, così le attività sono pronte prima del riepilogo mattutino. In Connessioni, sotto Controlli, compare «In pausa per la notte, recupero alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non ti allontani per un’ora. **Controlla ora** esegue sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per visualizzarla, con **Dettagli** che apre Controlli in Connessioni. Se hai attività aperte, tocca **Controllato alle 10:03** in cima: mostra cosa è stato letto durante l’ultimo controllo e cosa ne è risultato, con **Controlla ora**. In questo punto vengono indicati anche l’orario del prossimo controllo e se un controllo non è riuscito o è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, una riga sopra le attività indica cosa ha trovato in tutte le fonti lette, ad esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». Si riferisce solo a quel controllo: le attività già nell’elenco restano invariate. Se una nuova attività viene rimandata a un momento più adatto, ad esempio al riepilogo mattutino, la riga indica fino a quando: «1 attività rimandata a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica, con l’icona della fonte: chi ha scritto, l’oggetto o le prime parole e la nuova attività oppure il motivo per cui non era necessario crearne una, ad esempio «In copia soltanto, risponde una persona del team» o «Riunione già fissata per giovedì». Una conversazione non mostra il motivo se il controllo ha fornito solo una spiegazione vaga. Toccane una per leggerla e vedere il contesto della conversazione.

Vengono mostrate le prime 10; tocca sotto per vedere le altre. Un numero dopo un nome, ad esempio (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android relativa a un messaggio già presente nell’elenco compare una sola volta. La riga rimane visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email indirizzate a te. Le tue risposte vengono lette per dare contesto e tenere conto delle promesse, ma non sono nuove email. Le email inviate dalla tua Machine, come il riepilogo mattutino o un avviso di correzione, non vengono mai lette né elencate. Le email relative alla fatturazione, al periodo di prova o a un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il passaggio successivo, ad esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipare un’attività](snooze.md).

In **Rivedi e invia**, la riga **A** indica dove viene inviato un messaggio in chat. Se si tratta di un gruppo, lo segnala prima con il nome e il numero di persone, ad esempio «Gruppo WhatsApp · Team · 5 persone». Una conversazione Slack in un canale mostra il canale sotto **Dove**. Una chat privata mostra la persona.

Quando un’attività è collegata a una conversazione email nella [Posta in arrivo](inbox.md), contrassegnare come completata l’ultima attività aperta contrassegna come completata anche la conversazione; riaprendo l’attività, la conversazione torna nell’elenco. Una chat rimane nella Posta in arrivo finché non la contrassegni come completata. Posticipare un’attività non posticipa mai la conversazione.

**Chiedi modifiche** indica cosa cambiare: come svolgere l’attività oppure, quando una bozza è pronta, cosa modificarvi. Se lasci il testo a metà, lo ritrovi al tuo ritorno; **Annulla** lo elimina.

Dopo aver selezionato **Salva modifiche**, l’attività resta dov’è e la bozza attuale rimane visibile, attenuata e aperta come l’hai lasciata. Il riquadro si chiude e ciò che hai richiesto compare sotto **Applico la modifica…** (**Ci sto lavorando…** per un messaggio della chat dell’attività, che può anche essere una domanda). **Invia** ricompare con la nuova bozza al posto della precedente. Se la modifica non riesce, rimane la vecchia bozza con una breve spiegazione.

Una bozza pronta può includere **Altro approccio** sotto il testo. Aprilo per leggere la seconda bozza o tieni la prima. Vedi [Fallo](do-it.md) per sapere come usare la seconda bozza o chiedere una modifica.

**Segna come fatto** indica che te ne sei occupato. Sul computer compare insieme agli altri pulsanti quando c’è spazio su una riga. Sul telefono è visibile su un’attività pronta senza bozza o su una che ti fa una domanda; altrimenti si trova in cima al menu **…**. L’attività lascia subito l’elenco e nel messaggio compare **Annulla**. Scorri il messaggio per eliminarlo o trascinalo fuori con il mouse per chiuderlo più rapidamente. La modifica viene mantenuta.

Hai completato l’attività altrove, ad esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo aver selezionato **Segna come fatto**, la tua Machine collega ciò che hai fatto altrove all’attività: le tue email o i tuoi messaggi in chat inviati alle persone coinvolte oppure una riunione a cui hai partecipato con loro, sugli account dell’area Lavoro o Personale a cui appartiene l’attività. Non compare nell’attività. Fa parte della tua [esportazione delle conoscenze](knowledge-export.md). **Annulla** o **Riapri** la rimuove.

Per completarla in un altro modo, scrivilo nella **Chat** dell’attività. La risposta indica solo cosa è cambiato, ad esempio il posticipo e fino a quando. Se non è stato possibile modificare qualcosa, come una scadenza, lo segnala.

Nel menu **…**:

- **Passa…**: affida l’attività a una persona del team, a [Claude Code o Codex](hand-to-agent.md) oppure [chiedi a qualcuno di fare una revisione](ask-to-review.md).
- **Ripeti…**: l’attività [torna con una certa frequenza](recurring.md).
- **Occupatene**: affida l’intero risultato, non solo questo passaggio. Descrivi come si presenta un esito positivo e quali sono i tuoi limiti; la tua Machine pianifica, prepara le attività e fa seguito finché non raggiunge il risultato o non la fermi. Ogni invio deve comunque essere approvato da te. Vedi [Obiettivi](dashboard.md).
- **Non serve**: rimuove l’attività. Se vuoi, puoi indicarne il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine ne tiene conto.

Tocca il titolo o **Nome** in **Dettagli** per rinominare l’attività, oppure chiedilo nella chat, ad esempio «Rinominala …». Il titolo che scegli rimane.

**Riapri** rimette nell’elenco un’attività chiusa. Torna anche da sola quando succede qualcosa di nuovo, ad esempio quando arriva un nuovo messaggio da una delle persone coinvolte, ma non quando rispondi tu. In quel caso indica quando è tornata e viene ordinata come una nuova attività. La chat prosegue da dove si era interrotta, anche dopo settimane.

Una bolletta che devi pagare personalmente, di qualsiasi paese, diventa un’attività con l’importo, la scadenza e i dati di pagamento riportati sulla bolletta. Non succede con le bollette pagate automaticamente, ad esempio con un addebito diretto o una carta registrata. Quando una nuova email indica che è stata pagata, ad esempio una conferma del mittente, l’attività si chiude da sola. **Annulla** la riporta nell’elenco per un giorno.

Un’attività importante solo fino a un certo momento, ad esempio una conferma da dare prima di una riunione, si chiude da sola allo scadere del tempo. Passa a **Fatte / scartate** con l’indicazione «Non serve più». **Annulla** la riporta nell’elenco per un giorno.

Prima di indicare come pronta una bozza o un passaggio per qualcun altro, la tua Machine controlla le chat recenti con le persone coinvolte, incluse le chat di gruppo, e aspetta che Slack le abbia lette. Se un messaggio successivo indica che l’attività è già completata, ad esempio perché qualcuno l’ha richiesta e ha ricevuto una conferma, si chiude da sola. **Annulla** la riporta nell’elenco per un giorno.

Se qualcuno ha scritto nella stessa conversazione dopo la creazione della bozza, **Invia** la mette in pausa: «Non inviato: nuovo messaggio nella conversazione». L’attività mostra quel messaggio con **Leggila** e **Rifai per questo messaggio**. Una risposta inviata da **Leggila** viene associata alla stessa attività. Premi di nuovo **Invia** per spedire la bozza così com’è.

Quando un messaggio più recente modifica il piano, ad esempio se una festa si sposta in un’altra location o una prenotazione viene annullata, The Machine aggiorna direttamente le attività. Quelle ancora rilevanti seguono il nuovo piano. Quelle che non richiedono più interventi passano a **Fatte / scartate** con l’indicazione «Non serve»; nella chat compare «Aggiornamento:» con il motivo e **Annulla** la riporta nell’elenco per un giorno.

Tra le prime attività compare un breve suggerimento con le azioni principali: **Chiedi modifiche** e **Non serve**, e una nota che ricorda che non viene inviato nulla finché non premi **Invia**. Il suggerimento scompare definitivamente dopo che usi il pulsante o premi ×.

Il primo giorno, in cima alla pagina Attività trovi un saluto e il nome della persona che aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così è pronta al tuo arrivo.

Ogni attività inizia con il titolo. La riga sotto indica a che punto è, quando scade, se si ripete, chi riguarda, l’organizzazione quando pertinente (non solo perché una persona ci lavora), il progetto, Personale quando visualizzi tutte le attività e quando è arrivata. Tocca un nome per aprire la pagina della persona nel Graph.

In **Dettagli** trovi se l’hai aggiunta tu, la sua area e la frequenza completa con cui si ripete. Mentre la tua Machine ci sta ancora lavorando, ad esempio «In preparazione…» o «Scrivo 3 promemoria…», un piccolo punto accanto al testo pulsa delicatamente. Rimane fermo se il dispositivo riduce le animazioni.

Un riepilogo o una bozza più lunghi mostrano le prime righe e terminano con «…». **Mostra altro** apre il resto.

Se il Graph ha una foto o un logo, il nome di una persona o di un’organizzazione li mostra; altrimenti mostra le iniziali. Se un logo non è leggibile a quelle dimensioni, ad esempio perché è bianco su sfondo trasparente o perché è un marchio orizzontale, viene mostrata anche l’iniziale.

A volte una riga discreta indica cosa non si sa, ad esempio «Ultimo contatto 12 giorni fa via email; nessun contatto da allora». Compare quando l’ultimo scambio con la persona risale a tempo fa o non ha ricevuto risposta e indica i canali non collegati, come WhatsApp. La tua Machine dice cosa non sa invece di fare supposizioni.

Quando viene indicato un canale non collegato, tocca **Collega** accanto al suo nome per aprire la connessione.

Il titolo indica cosa bisogna fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e indica sotto come si è conclusa, ad esempio «Completato: Sam l’ha firmato martedì».

Sopra la bozza, una riga in grigio indica il messaggio da cui proviene, con il logo del servizio. Toccalo per aprire la conversazione nella stessa finestra della Posta in arrivo: una chat a cui puoi rispondere direttamente, con il campo di testo, oppure un’email nella sua conversazione, con **Rispondi** sotto. La bozza mostra il logo del destinatario, così vedi subito se si tratta di una risposta Slack o di un’email.

Se la bozza segue il contributo di qualcuno in un altro posto, ad esempio un suggerimento di un collega su Slack, una riga lo indica, ad esempio «Basato sul messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra un’unica conversazione, dalla più vecchia: prima i messaggi che precedono quello a cui si riferisce l’attività, poi le risposte. In WhatsApp, Telegram o Signal i tuoi messaggi compaiono a destra, come nell’app.

I messaggi relativi all’attività sono contrassegnati da «Questa attività» e aperti nella conversazione, in chat o in una conversazione email. **Mostra messaggi precedenti** o lo scorrimento verso l’alto aggiunge quelli più vecchi. Un’email mostra il resto della conversazione ripiegato sopra e sotto. **Torna all’attività**, contrassegnato da una freccia indietro nel menu **⋮**, chiude la conversazione e torna all’attività.

In una conversazione email o WhatsApp, usa la graffetta, incolla uno screenshot nella risposta o trascina i file sulla conversazione. Vedi [Posta in arrivo](inbox.md#open-and-reply).

Se la conversazione è nella Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre nello stesso punto. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email di solo testo, i messaggi precedenti citati vengono ripiegati dietro **•••**, come in Gmail. Premi il pulsante per visualizzarli. I link e gli indirizzi vengono mostrati come link, mai come testo grezzo `<mailto:…>`.

Puoi leggere e scorrere un’email mentre le immagini sono ancora in caricamento.

Vedi [Posta in arrivo](inbox.md#open-and-reply) per i titoli lunghi delle conversazioni, i nomi dei mittenti e le tabelle larghe.

Un messaggio si apre allo stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo, con l’etichetta «Questo messaggio» (o «Nuovi messaggi»).

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android, se hai installato l’app Gmail, la apre lì.

In **Dettagli** di un’email trovi solo le informazioni non visibili nell’intestazione, come gli indirizzi completi in Cc, Bcc o un indirizzo di risposta diverso. Se non c’è altro da aggiungere, non compare nulla.

Una risposta in una discussione Slack mostra anche i messaggi precedenti all’inizio della discussione. **Apri in Slack** o nell’app del messaggio si trova nel menu **⋮**.

**Dettagli** mostra il nome dell’attività, il progetto e l’area (tocca uno di questi elementi per modificarlo), la frequenza, quando è arrivata, chi l’ha aggiunta, la tua ultima nota e il risultato di un agente di programmazione. Il titolo apre la chat. Un’attività completata rimane compatta; il messaggio da cui proviene si trova in **Dettagli**.

I valori mostrati in riquadri di codice hanno un pulsante **Copia**. Se l’attività è ripiegata, tocca prima **Mostra altro**. Copia inserisce negli appunti solo il valore, compresi gli a capo.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona da cui aspetti una risposta, ad esempio «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono o `N`) aggiunge un’attività per qualsiasi cosa. Crearla non invia nulla. Se non selezioni **Lavoro** o **Personale**, l’attività viene assegnata all’area giusta in base a chi riguarda e all’argomento. La tua Machine trova anche l’email a cui fa seguito, incluse quelle più vecchie.

Se chiudi il modulo prima di aggiungere l’attività, il testo e le opzioni rimangono disponibili la volta successiva; i file no. **Scarta** nel messaggio li rimuove.

- **Scadenza**: inserisci un giorno o un orario, ad esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra alcune opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività torna con una certa frequenza. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, ad esempio un’email, un messaggio Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio disponibile alla tua Machine. Cerca per testo o mittente. Ogni risultato indica la fonte, il mittente e la data.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file sul modulo. Sul telefono, la fotocamera accanto scatta una foto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungere file](card-chat.md#add-files)). Tocca × per rimuovere un file.

I file rimangono con l’attività e la tua Machine li legge mentre ci lavora. Puoi usare anche solo i file: crea l’attività a partire da un PDF o da un file di testo. Le foto vengono mostrate come miniature; toccale per vederle a grandezza naturale.
