---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo via libera. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: b4247a9e63300256
---
La tua Machine legge tutto ciò che è nuovo e crea un’attività solo quando serve il tuo intervento. Un’attività per ogni questione, anche se riguarda molti messaggi.

Una chat a cui hai già risposto, una conversazione con l’assistenza gestita dal tuo team o una proposta che nessuno ha richiesto, di solito non compare nell’elenco.

## Dove trovi le attività

La pagina **Attività** le raggruppa così:

- **Appena fatto**: in cima trovi un passaggio appena confermato, per esempio l’invio di un modulo o la risoluzione di un problema mentre non c’eri. Resta lì finché non tocchi **Ho capito**, per un massimo di un giorno, e ricevi anche una notifica sul telefono.
- **Per te**: tutto ciò che è in attesa di te, prima di tutto quello che scade entro domani. Ogni attività indica **Preparata** (una bozza o un risultato è pronto, e **Fallo** o **Invia** lo porta a termine), **Serve il tuo intervento** (prima serve una tua decisione o risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un dato o una scelta, sotto il titolo trovi una riga che spiega cosa serve), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un briefing di riunione o il riepilogo giornaliero, una riga che dice che devi solo leggerlo, senza fare altro (**Fatto** lo rimuove).
- **Più vecchie**: attività chiuse, senza novità da una settimana (più sotto).
- **In attesa di altri**: attività chiuse in cui il prossimo passo spetta a qualcun altro (più sotto).
- **Torna più tardi**: attività posticipate, messaggi che [arrivano più tardi](send-later.md) e attività per cui non hai risposto a **Serve ancora?** (più sotto).
- **Promesse**: le promesse che hai fatto e quelle che ti hanno fatto. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività concluse, dalla più recente, con l’ora della conclusione, per esempio «Fatto 5 minuti fa». Le attività che sembrano già concluse sono contrassegnate con **Sembra fatto**.

A volte un’attività preparata include una breve nota su una scelta fatta dalla tua Machine, per esempio perché ha scelto un altro orario. Tocca la nota per leggere il messaggio precedente o scoprire cosa ha imparato la tua Machine. I normali passaggi non hanno una nota. La tua Machine usa le fonti dell’area dell’attività e non mostra quelle mantenute private.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviato. Spostato in Fatto.» o «Inviato. Spostato in Più tardi fino a lunedì». Se la tua risposta richiede una verifica, l’attività mostra «Inviato. Controllo se è stato fatto…» mentre la tua Machine la legge.

Una risposta che si limita a promettere di fare il lavoro, come «Te lo mando entro martedì», lascia aperta l’attività. La notifica di invio spiega il motivo. **Apri** ti porta all’attività. La ricerca la trova per titolo o per destinatario, anche in Più tardi e in Fatto.

**Per te** mostra prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, quindi i promemoria di una bacheca e infine il resto. All’interno di ogni gruppo, dalla più recente. Un’attività mantiene la sua posizione mentre la tua Machine la prepara e quando è completata: cambia solo il contrassegno. Negli altri gruppi aperti, prima vengono le attività scadute o in scadenza entro domani, poi le altre dalla più recente. La barra laterale mantiene lo stesso ordine.

Subito dopo le attività in scadenza a breve, vengono quelle più importanti; per ultime, quelle che stanno perdendo rilevanza. La tua Machine lo valuta in base a ciò che già sa: quanto è importante, se hai fatto una promessa, se c’è una scadenza questa settimana, quanto sei in confidenza con le persone e se l’attesa peggiora le cose o le rende meno rilevanti. Non devi configurare nulla e non ci sono costi aggiuntivi per l’IA.

Se hai attivato gli [obiettivi](dashboard.md), un’attività che fa avanzare uno dei tuoi obiettivi viene prima delle altre che non sono in scadenza a breve. Sotto trovi **Aiuta:** e il nome dell’obiettivo.

**Sembra fatto** significa che la tua Machine ha trovato un indizio che il lavoro è terminato. Finché l’attività è ancora aperta, **Riapri** la rimette nell’elenco e la tua Machine ne tiene conto. Queste attività non risultano mai in ritardo. Quando un messaggio indica che il lavoro è finito, l’attività si chiude da sola dopo un giorno e compare **Annulla**. Per un’attività posticipata, il giorno inizia quando termina il posticipo. Altrimenti, resta in attesa che tu la contrassegni come **Segna come fatto**.

Se un messaggio indica che il lavoro era già stato fatto prima della prima notifica di un’attività, la notifica non viene inviata. Trovi l’attività in **Fatte / scartate**, contrassegnata con **Sembra fatto**; si chiude da sola un giorno dopo l’orario previsto per la notifica.

Un’attività che richiede solo una risposta si chiude da sola quando la tua Machine legge la risposta che hai inviato, per esempio in Gmail o Slack. Una sola emoji o una risposta che dice che è allegato un file quando non lo è, non la chiude.

Quando un messaggio arriva da un indirizzo che assomiglia soltanto a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo dice chiaramente: «Non è Sam Lee». Mostra la persona con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio di una revisione o di una risposta, indica il passaggio con **In attesa di:**. Resta in **In attesa di altri** finché un nuovo messaggio o l’ora del prossimo controllo non la riporta nell’elenco. Se vuoi aspettare solo una risposta, nella chat dell’attività chiedi di non ricevere promemoria.

Un’attività in attesa di una data va in **Torna più tardi** e mostra quando tornerà. Se la tua Machine ha promesso di fare un controllo, lo fa allora e riporta ciò che trova. Vedi [Posticipare un’attività](snooze.md).

Lo stesso vale dopo che hai risposto con una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi nella giornata oppure la mattina successiva se la scadenza è passata. Indica chi è ancora in attesa e mostra il pulsante **Scrivi una Sollecita**, che crea una breve bozza da controllare e inviare. Il riepilogo precedente si trova in **Dettagli**.

Apri la conversazione dalla riga della fonte dell’attività per scrivere tu una Sollecita. Dopo l’invio, l’attività torna in **In attesa di altri** fino al prossimo controllo. Se eri tu a dover rispondere, l’attività può passare a **Fatto** quando la risposta risolve la questione. Una risposta che si limita a promettere di fare il lavoro lascia aperta l’attività.

Quando un’attività riguarda un risultato che deve fornire qualcun altro, come un contratto firmato, **Dettagli** mostra **Fatto quando**. Inviare la tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non conferma il risultato, poi si chiude da sola mostrando il risultato e **Annulla**. Se il risultato non arriva entro il momento in cui è ora di sollecitare, l’attività torna con **Scrivi una Sollecita**. Per cambiare cosa conta come completamento, scrivilo nella chat.

Prima di chiuderla, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha controllato. Se qualcosa non corrisponde, hanno saltato la tua approvazione o una tua parte dello scambio è ancora in sospeso, l’attività torna nell’elenco e spiega il motivo.

Se la risposta è già presente in un’altra attività, per esempio una risposta inviata a loro, si chiude l’attività in attesa e si indica quella giusta, con **Annulla**, così una sola risposta corrisponde a una sola attività.

Quando il risultato deve comparire su una pagina web pubblica menzionata nei messaggi, per esempio un articolo in cui comparirai, la tua Machine legge la pagina quando arriva il momento di sollecitare. Se il risultato è visibile e non lo era quando l’attività è passata in attesa, la pagina viene controllata allo stesso modo prima della chiusura. La tua Machine si limita a leggere la pagina, come farebbe un visitatore, e non invia mai nulla.

Se il risultato non è visibile sulla pagina e la scadenza non è ancora passata, la tua Machine la legge di nuovo la mattina dopo la scadenza. Altrimenti l’attività torna come prima, con «Controllato» o «Impossibile aprire» e la pagina nella chat.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza trovi prima quelle recenti. Per novità si intende un nuovo messaggio o qualcosa che hai fatto sull’attività, come un messaggio in chat, una modifica o un posticipo. Aprirla e basta non conta.

Le attività urgenti, in scadenza a breve o con un invio in corso restano in Per te. Lo stesso vale per quelle importanti, che peggiorano se si aspetta, per cui hai fatto una promessa o che aiutano un obiettivo, a meno che non stiano perdendo rilevanza. **Scarta tutto** contrassegna tutte le attività in Più vecchie come non necessarie dopo una conferma, proprio come **Non serve** fa per una singola attività. Puoi usare **Annulla**. Se arriva una novità, l’attività torna in Per te.

Un’attività che nessuno ha toccato per una settimana chiede una volta: **Serve ancora?** **Non serve** la chiude, con **Annulla**. **Tieni** la mantiene e la domanda non verrà ripetuta. Se non rispondi per un’altra settimana, l’attività finisce in Torna più tardi e non viene più conteggiata sul badge dell’app né nel riepilogo del mattino. Aprirla, inviare un messaggio in chat, modificarla, posticiparla o ricevere un nuovo messaggio la riporta nell’elenco.

Una volta alla settimana, un progetto rimasto inattivo e senza attività aperte può generare un’attività con un unico passo successivo ben preciso, fino a tre alla settimana. Vedi [Progetti](projects.md).

Quando non serve il tuo intervento, la tua Machine resta in attesa con l’elenco vuoto. Mentre fa un controllo, si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, lo indica nella sua riga e mostra **Controlla ora**.

**Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Sul telefono e sul computer trovi la stessa selezione. Quando è selezionato Lavoro o Personale, **Mostra tutto** riporta a tutte le attività. Un avviso sulla tua Machine, per esempio se una parte continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altra vista: in **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco mostra il nome dell’ultimo riepilogo del mattino o della sera e il numero di elementi conteggiati, per esempio **Riepilogo di ieri sera** · 12 fatte, 3 aperte. Toccalo per rileggere il riepilogo, con **Copia** per incollarlo dove vuoi. Quando lo apri o tocchi la sua **×**, resta visibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Quando in cima si accumulano più di tre elementi extra, come il riepilogo, i passaggi di configurazione, un traguardo, un’offerta o Appena fatto, vengono raccolti in una riga con i rispettivi nomi, a partire da quello che richiede più attenzione. Tocca un nome per aprire l’elemento, oppure **Tutti** con il numero di elementi per vederli tutti, anche quelli il cui nome non è visibile. Se sono tre o meno, vengono mostrati normalmente. Un limite di utilizzo, **Serve il tuo intervento** e gli altri avvisi non vengono mai raccolti.

Se non c’è un riepilogo recente, compare **Oggi finora**: ciò che è stato fatto oggi e ciò che resta da fare, per Lavoro e Personale oppure solo per la vista selezionata.

Un’attività associata a un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. In **Dettagli**, **Progetto** permette di cambiarlo o rimuoverlo. Vedi [Le attività di un progetto](projects.md#a-project-s-to-dos).

In **Dettagli**, **Area** sposta un’attività nell’altra area. Anche le fonti che può leggere e da cui può inviare si spostano con essa. **Annulla** nella nota la riporta dov’era.

Quando un’attività richiede l’altra area per proseguire e tutti i messaggi di origine si trovano lì, si sposta e continua da sola. Altrimenti mostra **Sposta in Lavoro** e non si sposta finché non lo tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale si sposta da sola quando trova la sua area. Fino ad allora non è indicata né come Lavoro né come Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se per proseguire deve leggere altri messaggi dell’altra area, chiede **Usa questa email per questa attività**. Una casella di lavoro che hai etichettato come Personale è considerata Personale. Le email per un’altra delle tue aziende finiscono nelle attività di quell’azienda; un’attività sulla tua vita privata, come un messaggio della famiglia al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, per esempio da un cliente su WhatsApp, un ordine nella tua casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu resta sempre dove l’hai messa. Lavoro o Personale determina dove compare e con chi viene condivisa, mai dove invia le risposte: una risposta va sempre nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Anche un’attività Personale di questo tipo risponde dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro o nel Graph del team.

Se hai almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco, con la bozza completa e i pulsanti **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa**, **Non serve** e **Salta**. Sul telefono, Posticipa e Non serve si trovano sotto **⋯**.

Fatto e Non serve chiudono l’attività e passano alla successiva, con Annulla. Su un computer, `O` avvia la procedura, Invio invia ciò che è sullo schermo, `C` chiede modifiche, `D` la contrassegna come fatta, `S` la posticipa, `N` la contrassegna come non necessaria, `→` la salta, `←` torna a quella saltata, `Z` annulla e Esc interrompe. Ogni pulsante mostra il relativo tasto. Il pulsante indica quanto tempo ci vuole al tuo ritmo, per esempio «2 min». Non viene inviato nulla finché non lo approvi.

**Chiedi modifiche** apre un riquadro al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia il testo che hai scritto, mentre Esc torna all’attività. L’attività mostra **Riscrittura…** con le tue parole e Invio passa alla successiva mentre la bozza viene riscritta. Quando la nuova bozza è pronta, torna in fondo alla sequenza, contrassegnata con **Nuova bozza**.

Se sotto il riquadro viene proposto un suggerimento di modifica, toccalo per richiedere subito quella modifica.

Anche un’attività che ti fa una domanda compare nella sequenza: **Rispondi** permette di rispondere. Le attività ancora in preparazione si aggiungono quando sono pronte. Alla fine vengono conteggiate quelle inviate o chiuse e quelle ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi su WhatsApp, Telegram e Signal arrivano in circa 15 secondi. La tua Machine controlla i messaggi ricevuti quando ce ne sono 40 in attesa o quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono controllate al giro successivo, entro un’ora.

Di notte, dalle 00:00 alle 06:30, i controlli si fermano: i nuovi messaggi vengono comunque letti e salvati, poi controllati tutti insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, la sezione dei controlli indica «In pausa per la notte, recupero alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non resti lontano per un’ora. **Controlla ora** avvia sempre subito un controllo.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per visualizzarla, con **Dettagli**, che apre la sezione Controlli in Connessioni. Se hai attività aperte, tocca **Controllato alle 10:03** in cima: mostra cosa è stato letto durante l’ultimo controllo e cosa ne è risultato, con **Controlla ora**.

In quel punto trovi anche l’orario del prossimo controllo, oppure un’indicazione se è fallito o in ritardo. Toccalo di nuovo per chiudere i dettagli, anche mentre è in corso un controllo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, una riga sopra le attività indica cosa ha trovato in tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». La riga riguarda solo quel controllo: le attività già presenti nell’elenco restano invariate. Se una nuova attività resta in attesa di un momento più adatto, per esempio il riepilogo del mattino, la riga indica fino a quando: «1 attività rimandata a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica, con l’icona della fonte: chi ha scritto, l’oggetto o le prime parole e la nuova attività oppure il motivo per cui non serviva fare nulla, per esempio «Solo in Cc, risponde una persona del team» o «Riunione già fissata per giovedì». Se il controllo indica solo un motivo generico, la conversazione non ne mostra uno specifico. Toccane una per leggerla insieme ai messaggi circostanti.

Vengono mostrate le prime 10; tocca sotto per visualizzare le altre. Un numero dopo un nome, per esempio (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android relativa a un messaggio già nell’elenco compare una volta sola. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email che ricevi. Le tue risposte vengono lette per ricavare il contesto e le promesse, ma non sono nuove email. Le email della tua Machine, per esempio il riepilogo del mattino o una notifica di correzione, non vengono mai lette né elencate. Le email relative alla fatturazione, alla prova o a un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passaggio, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipare un’attività](snooze.md).

In **Rivedi e invia**, la riga **A** indica dove viene inviato un messaggio in chat. Per prima cosa, un gruppo viene indicato con nome e numero di persone, per esempio «Gruppo WhatsApp · Team · 5 persone». Per una discussione in un canale Slack, il canale compare sotto **Dove**. In una chat privata compare la persona.

Quando un’attività è collegata a una conversazione email nella [Posta in arrivo](inbox.md), contrassegnare come fatta l’ultima attività aperta contrassegna come fatta anche la conversazione; riaprire l’attività ripristina la conversazione. Una chat resta nella Posta in arrivo finché non la contrassegni come fatta. Posticipare un’attività non posticipa mai la conversazione.

**Chiedi modifiche** indica cosa modificare: il modo in cui svolgere l’attività oppure, quando la bozza è pronta, cosa cambiare al suo interno. Se lasci il testo a metà, lo ritrovi quando torni; **Annulla** lo elimina.

Dopo **Salva modifiche**, l’attività resta dov’è e la bozza attuale rimane visibile, attenuata e aperta come l’hai lasciata. Il riquadro si chiude e ciò che hai chiesto compare sotto **Applico la modifica…** (**Ci sto lavorando…** per un messaggio della chat dell’attività, che può anche essere una domanda). **Invia** ricompare con la nuova bozza, che sostituisce quella precedente. Se la modifica non riesce, resta la bozza precedente con una breve spiegazione.

Una bozza pronta può proporre **Altro approccio** sotto di sé. Aprilo per leggere la seconda bozza oppure tieni la prima. Vedi [Fallo](do-it.md) per sapere come usare la seconda bozza o chiedere una modifica.

**Segna come fatto** indica che è tutto sistemato. Sul computer compare insieme agli altri pulsanti, quando c’è spazio per una sola riga. Sul telefono è visibile per un’attività pronta senza bozza o che ti fa una domanda; altrimenti si trova in cima al menu **…**. L’attività scompare subito dall’elenco e nel messaggio compare **Annulla**. Per chiuderla prima, fai scorrere il messaggio o trascinalo fuori con il mouse. La modifica resta.

Hai fatto il lavoro altrove, per esempio rispondendo in Gmail o Slack oppure partecipando a una riunione? Per un giorno dopo **Segna come fatto**, la tua Machine collega all’attività ciò che hai fatto altrove: le tue email o i tuoi messaggi in chat alle persone coinvolte oppure una riunione a cui hai partecipato con loro, negli account Lavoro o Personale dell’attività. Non viene mostrato nell’attività. Fa parte della tua [esportazione delle conoscenze](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per completarla in un altro modo, scrivilo nella **Chat** dell’attività. La risposta indica solo cosa è cambiato, per esempio un posticipo e fino a quando. Se non è stato possibile modificare qualcosa, come una scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegnala a una persona del team, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di esaminarla](ask-to-review.md).
- **Ripeti…**: l’attività [torna con una certa frequenza](recurring.md).
- **Occupatene**: delega il risultato completo, non solo questo passaggio. Si apre sopra l’attività: indica come definire il successo, quanto tempo dedicare e quali sono i tuoi limiti. La tua Machine pianifica, prepara le attività e fa controlli successivi finché il risultato non viene raggiunto o finché non la fermi. Ogni invio richiede comunque la tua approvazione. Vedi [Obiettivi](dashboard.md).
- **Non serve**: l’attività scompare. Puoi indicare il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine ne tiene conto.

Tocca il titolo o **Nome** in **Dettagli** per rinominare l’attività, oppure chiedilo nella chat, per esempio «Rinominala in…». Il titolo che scegli resta.

**Riapri** ripristina un’attività chiusa. Può tornare da sola quando succede qualcosa di nuovo, come un nuovo messaggio da quella persona, ma non quando rispondi tu. Mostra allora quando è tornata e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una bolletta che devi pagare personalmente, da qualsiasi paese, diventa un’attività con l’importo, la scadenza e i dettagli di pagamento indicati. Le bollette pagate automaticamente, per esempio con addebito diretto o una carta registrata, non diventano attività. Quando un’email successiva indica che è stata pagata, per esempio una conferma del mittente, l’attività si chiude da sola. **Annulla** la ripristina per un giorno.

Un’attività che ha rilevanza solo fino a un certo momento, come una conferma prima di una riunione, si chiude da sola dopo quell’ora. Passa a **Fatte / scartate** come «Non serve più». **Annulla** la ripristina per un giorno.

Prima che un messaggio o un passaggio di consegne per qualcuno risulti pronto, la tua Machine controlla le chat recenti che hai con le persone coinvolte, incluse le chat di gruppo, e fa leggere anche i messaggi Slack. Se un messaggio successivo indica che l’attività è già stata completata, per esempio perché qualcuno ha ricevuto una richiesta e ha risposto di sì, si chiude da sola. **Annulla** la ripristina per un giorno.

Dopo **Fallo**, la bozza compare subito con «Controllo Slack» finché il controllo non è terminato. Puoi già inviarla. Se qualcosa su Slack la modifica, la bozza si aggiorna, a meno che tu non l’abbia modificata, aperta per inviarla o inviata. Se risulta che l’attività è già stata completata, non viene chiusa: compare come **Sembra fatto**, con il motivo, e decidi tu. Una bozza preparata in anticipo aspetta prima il controllo di Slack.

Se qualcun altro ha scritto nella stessa conversazione dopo la creazione della bozza, **Invia** la mette in pausa: «Non inviato: nuovo messaggio nella conversazione». L’attività mostra quel messaggio con **Leggila** e **Rifai per questo messaggio**. Una risposta inviata da **Leggila** viene associata alla stessa attività. Premi di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente cambia i piani, per esempio una festa spostata in un’altra sede o una prenotazione annullata, The Machine aggiorna da sola le attività. Quelle ancora utili seguono il nuovo piano. Quelle per cui non c’è più niente da fare passano a **Fatte / scartate** come «Non serve», la chat spiega «Aggiornamento:» e il motivo, e **Annulla** le ripristina per un giorno.

Le prime volte che usi le attività, un breve suggerimento mostra le azioni principali: **Chiedi modifiche** e **Non serve**, e spiega che non viene inviato nulla finché non premi **Invia**. Il suggerimento scompare definitivamente quando usi il relativo pulsante o premi ×.

Il primo giorno, in cima ad Attività trovi un saluto e il nome di chi aspetta da più tempo una tua risposta. Quella risposta viene preparata per prima, così è pronta quando arrivi.

Ogni attività inizia con il titolo. La riga sotto indica a che punto è, quando scade, se si ripete, a chi si riferisce, l’organizzazione se pertinente (mai solo perché qualcuno ci lavora), il progetto, Personale quando visualizzi tutte le attività e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

In **Dettagli** trovi anche se hai aggiunto tu l’attività, la sua area e la frequenza completa con cui si ripete. Mentre The Machine ci sta ancora lavorando, per esempio «In preparazione…» o «Scrivo 3 promemoria…», accanto al testo compare un puntino che pulsa delicatamente. Resta fermo se il dispositivo ha attivato l’opzione per ridurre i movimenti.

Un riepilogo o una bozza più lunga mostra le prime righe e termina con «…». **Mostra altro** apre il resto.

Se il Graph ha la foto o il logo di una persona o di un’organizzazione, vengono mostrati; altrimenti compaiono le iniziali. Un logo poco leggibile a quelle dimensioni, per esempio bianco su sfondo trasparente o con una scritta molto larga, viene sostituito dalle iniziali.

La persona associata a un’attività è quella a cui si riferisce: chi ha scritto il messaggio d’origine, l’ospite della riunione o qualcuno menzionato nel titolo o nel testo. Una chiamata che indica solo un orario non associa l’ospite. Se la tua Machine non conosce la persona, mostra il nome della chat oppure nessuno.

A volte una riga discreta indica cosa non si sa, per esempio «Ultimo contatto 12 giorni fa via email; nessuna novità da allora». Compare quando l’ultimo scambio con la persona risale a tempo fa o non ha ricevuto risposta e indica i canali non collegati, per esempio WhatsApp. La tua Machine dice ciò che non sa invece di tirare a indovinare.

Quando viene indicato un canale non collegato, **Connetti** accanto al suo nome apre la relativa connessione.

Il titolo indica cosa c’è da fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e indica sotto come si è conclusa, per esempio «Fatto: Sam l’ha firmato martedì».

Sopra la bozza, una riga in grigio indica il messaggio da cui proviene, con il logo del servizio. Toccalo per aprire la conversazione nella stessa finestra della Posta in arrivo: una chat a cui puoi rispondere direttamente, con il campo di testo, oppure un’email nella sua conversazione con **Rispondi** sotto. La bozza mostra il logo della destinazione, così capisci subito se è una risposta su Slack o un’email.

Se la bozza si basa su un contributo di qualcun altro, per esempio un suggerimento di una persona del team su Slack, una riga lo indica, per esempio «Basata sul messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra un’unica conversazione, dalla più vecchia: prima i messaggi precedenti a quello a cui si riferisce l’attività, poi le risposte successive. In WhatsApp, Telegram o Signal, i tuoi messaggi compaiono a destra, come nell’app.

I messaggi dell’attività sono contrassegnati con «Questa attività» e si aprono nella vista della chat o della conversazione email. **Mostra messaggi precedenti** o scorrere verso l’alto aggiunge i messaggi più vecchi. In un’email, il resto della conversazione è raccolto sopra e sotto il messaggio. **Torna all’attività**, contrassegnato da una freccia indietro nel menu **⋮**, chiude la conversazione e mostra l’attività.

In un’email o in una conversazione WhatsApp, puoi usare la graffetta, incollare uno screenshot nella risposta o trascinare i file sulla conversazione. Vedi [Posta in arrivo](inbox.md#open-and-reply).

Se la conversazione è nella Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre sullo stesso messaggio. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email di testo semplice, i messaggi precedenti citati si raccolgono dietro **•••**, come in Gmail. Premi per visualizzarli. Link e indirizzi vengono mostrati come link, mai come testo `<mailto:…>` senza formattazione.

Puoi leggere e scorrere un’email mentre le immagini sono ancora in caricamento.

Vedi [Posta in arrivo](inbox.md#open-and-reply) per i titoli lunghi delle conversazioni, i nomi dei mittenti e le tabelle larghe.

Un messaggio si apre allo stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo, contrassegnato come «Questo messaggio» (o «Nuovi messaggi»).

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android, se hai l’app Gmail, la apre lì.

I **Dettagli** di un’email mostrano solo le informazioni che non compaiono nell’intestazione, come gli indirizzi completi in Cc, Ccn o un indirizzo di risposta diverso. Se non c’è altro da aggiungere, non vengono mostrati.

Una risposta in una conversazione Slack mostra anche i messaggi precedenti all’inizio del thread. **Apri in Slack** o l’app del messaggio si trovano nel menu **⋮**.

**Dettagli** mostra il nome, il progetto e l’area (tocca un elemento per modificarlo), la frequenza, quando è arrivata e chi l’ha aggiunta, la tua ultima nota e il risultato di un agente di programmazione. Il titolo apre la chat. Un’attività completata resta compatta; il messaggio d’origine si trova in **Dettagli**.

I valori mostrati in riquadri di codice hanno il pulsante **Copia**. Se l’attività è raccolta, tocca prima **Mostra altro**. Copia mette negli appunti solo il valore, mantenendo le interruzioni di riga.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona da cui aspetti una risposta, per esempio «Email a Pat · mar».

## Creare un’attività

**Nuova attività** (sotto **Cerca** su computer, **+** sul telefono oppure `N`) aggiunge un’attività per qualsiasi cosa. Crearla non invia nulla. Se non scegli **Lavoro** o **Personale**, l’attività finisce nell’area giusta in base a chi riguarda e all’argomento. Trova anche l’email a cui si riferisce, incluse quelle meno recenti.

Se chiudi la schermata prima di aggiungerla, ritrovi il testo e le scelte la volta successiva, ma non i file. **Scarta** elimina il testo.

- **Scadenza**: inserisci un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra le opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività torna con una certa frequenza. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, per esempio un’email, un messaggio Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio accessibile alla tua Machine. Cerca per testo o mittente. Ogni risultato mostra la fonte, chi l’ha inviato e quando.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file sul modulo. Sul telefono, la fotocamera accanto scatta una foto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungere file](card-chat.md#add-files)). × rimuove un file.

I file restano associati all’attività e la tua Machine li legge quando ci lavora. Puoi aggiungere anche solo dei file: la tua Machine crea l’attività partendo da un PDF o da un file di testo. Una foto compare come immagine piccola; toccala per vederla a grandezza intera.
