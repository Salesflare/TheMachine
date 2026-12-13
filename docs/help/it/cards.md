---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo via libera. Scopri il significato delle varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 2a58ce1b061025be
---
La tua Machine legge tutto ciò che arriva e crea un’attività solo quando serve il tuo intervento. Una sola attività per ogni questione, anche se riguarda più messaggi.

## Dove trovi le attività

La pagina **Attività** le raggruppa:

- **Appena fatto**: in cima trovi un ultimo passaggio che hai confermato, per esempio un modulo o una segnalazione, completato mentre eri via. Resta qui finché non tocchi **Ho capito**, per un massimo di un giorno. Ricevi una notifica anche sul telefono.
- **Per te**: tutto ciò che aspetta il tuo intervento, prima di tutto ciò che scade entro domani. Ogni attività indica **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo porta a termine), **Serve il tuo intervento** (prima serve una tua decisione o una risposta; se il lavoro non può proseguire o non può essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un fatto o una scelta, una riga sotto il titolo spiega cosa serve), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un briefing di una riunione o il riepilogo giornaliero, una riga che indica che è solo da leggere e non c’è niente da fare (**Fatto** la rimuove).
- **Più vecchie**: attività chiuse in un gruppo espandibile, senza novità da una settimana (vedi sotto).
- **In attesa di altri**: attività chiuse in un gruppo espandibile, il cui prossimo passaggio spetta a qualcun altro (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [partono più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: ciò che hai promesso e ciò che gli altri hanno promesso a te. Scopri di più in [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Le attività che sembrano già concluse sono contrassegnate con **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviata. Spostata in Fatte.» o «Inviata. Spostata in Torna più tardi fino a lunedì». Se una risposta si limita a promettere di svolgere il lavoro, per esempio «Te lo mando entro martedì», l’attività resta aperta: «Inviata. Lasciata aperta.» **Apri** ti porta all’attività. La ricerca trova un’attività per titolo o per destinatario, anche in Torna più tardi e in Fatte.

**Per te** mostra prima ciò che è scaduto o scade entro domani, poi le domande del tuo Fleet, quindi i promemoria di una bacheca e infine il resto. All’interno di ogni gruppo, le attività più recenti vengono prima. Un’attività resta al suo posto mentre la tua Machine la prepara e quando è completata: cambia solo il suo stato. Negli altri gruppi aperti, vengono prima le attività scadute o in scadenza entro domani, poi le altre in ordine dalla più recente. La barra laterale mantiene lo stesso ordine.

Se hai attivato gli [obiettivi](dashboard.md), un’attività che fa avanzare uno dei tuoi obiettivi appare prima delle altre che non sono in scadenza a breve, con **Contribuisce a:** e l’obiettivo sotto.

**Sembra fatto** significa che la tua Machine ha trovato un segnale che il lavoro è concluso. Finché l’attività è ancora aperta, **Riapri** la rimette nell’elenco e la tua Machine ne tiene conto. Queste attività non risultano mai in ritardo. Quando un messaggio mostra che il lavoro è stato completato, l’attività si chiude da sola dopo un giorno e puoi usare **Annulla**. Altrimenti resta in attesa che tu selezioni **Segna come fatto**.

Se un messaggio mostra che il lavoro era già stato completato prima della prima notifica programmata, l’attività si chiude con **Annulla** e la notifica viene annullata.

Anche un’attività che hai già gestito, per esempio rispondendo in Gmail o Slack, si chiude da sola. Una risposta che dice che un file è allegato, quando invece non lo è, non la chiude.

Se un messaggio arriva da un indirizzo che assomiglia soltanto a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo segnala chiaramente: «Questa persona non è Sam Lee». La persona viene mostrata con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio di una revisione o di una risposta, indica il passaggio con **In attesa di:**. Resta in **In attesa di altri**, in un gruppo chiuso sopra Torna più tardi, finché un nuovo messaggio non la riporta nell’elenco. Succede lo stesso dopo che hai risposto con una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi nella giornata oppure la mattina seguente se la scadenza è già passata, e indica chi deve ancora rispondere.

Se l’attività riguarda un risultato che deve fornire qualcun altro, per esempio un contratto firmato, **Dettagli** lo mostra come **Fatto quando**. Inviare la tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non mostra il risultato, poi si chiude da sola mostrando il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è il caso di sollecitare, l’attività torna con **Scrivi un breve sollecito** nella chat. Per modificare cosa si considera completato, scrivilo nella chat.

Prima di chiuderla, la tua Machine confronta il risultato con ciò che era stato concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha verificato. Se qualcosa è diverso, hanno saltato la tua approvazione o la tua parte di uno scambio è ancora in sospeso, l’attività torna nell’elenco e spiega il motivo.

Se la risposta di qualcuno è già presente in un’altra attività, per esempio una risposta a un messaggio che gli hai inviato, si chiude l’attività in attesa e si rimanda all’altra, con **Annulla**, così una risposta corrisponde a una sola attività.

Se il risultato sarà visibile su una pagina web pubblica indicata nei messaggi, per esempio un articolo in cui comparirà il tuo nome, la tua Machine controlla quella pagina quando arriva il momento di sollecitare. Se il risultato compare sulla pagina e non c’era quando l’attività è passata in attesa, lo verifica nello stesso modo prima di chiuderla. Legge soltanto la pagina, come farebbe qualsiasi visitatore, e non invia mai niente.

Se il risultato non compare sulla pagina e la scadenza è ancora futura, la tua Machine controlla la pagina un’altra volta la mattina dopo la scadenza. Altrimenti l’attività torna come prima, con «Verificato» o «Impossibile aprire» e la pagina nella chat.

Dopo una settimana senza novità, un’attività passa da Per te a **Più vecchie**, così, dopo qualche giorno di assenza, trovi prima quelle nuove. Per novità si intende un nuovo messaggio o qualcosa che hai fatto sull’attività, per esempio un messaggio in chat, una modifica o un posticipo. Aprirla e basta non conta.

Le attività urgenti, quelle in scadenza a breve e quelle con un invio in corso restano in Per te. **Scarta tutto** contrassegna come non necessarie tutte le attività in Più vecchie, dopo una conferma, proprio come **Non serve** fa per una singola attività. Puoi annullare con **Annulla**. Se arriva una novità, l’attività torna in Per te.

Se nessuno interviene su un’attività per una settimana, compare una domanda: **Serve ancora?** **Non serve** la chiude; puoi annullare con **Annulla**. **Tieni** la mantiene aperta e la domanda non ricompare. Se non rispondi per un’altra settimana, l’attività passa a Torna più tardi e non viene più conteggiata sul badge dell’app né nel riepilogo del mattino. Aprirla, scrivere in chat, modificarla, posticiparla o ricevere un nuovo messaggio la riporta nell’elenco.

Una volta a settimana, un progetto che non ha novità e non ha attività aperte può generare un’attività con un prossimo passo preciso, fino a un massimo di tre a settimana. Scopri di più in [Progetti](projects.md).

Quando non c’è niente che richiede il tuo intervento, la tua Machine si riposa e l’elenco resta vuoto. Durante un controllo, si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, la riga lo indica e mostra **Controlla ora**.

Le opzioni **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. La selezione è la stessa su telefono e computer. Se hai selezionato Lavoro o Personale, **Mostra tutto** torna alla vista completa. Un avviso sulla tua Machine, per esempio un componente che continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco ti permette anche di passare direttamente all’altra vista: se hai selezionato **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco indica il tuo ultimo riepilogo del mattino o della sera e cosa comprendeva, per esempio **Riepilogo di ieri sera** · 12 completate, 3 aperte. Tocca la riga per rileggere il riepilogo e usa **Copia** per incollarlo dove vuoi. Dopo averlo aperto o aver toccato la sua **×**, resta su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non hai un riepilogo recente, compare **Oggi finora**: ciò che è stato completato oggi e ciò che è ancora aperto, per Lavoro e Personale oppure solo per la categoria selezionata.

Un’attività collegata a un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di cambiarlo o rimuoverlo. Scopri di più in [Attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Anche le fonti che può leggere e da cui può inviare si spostano con lei. **Annulla** nella nota la riporta indietro.

Se un’attività ha bisogno dell’altra area per proseguire e tutti i messaggi da cui proviene sono lì, si sposta da sola e continua. Altrimenti mostra **Sposta in Lavoro** e non si sposta finché non la tocchi. Un’attività che hai aggiunto senza selezionare Lavoro o Personale viene assegnata da sola quando trova la categoria giusta. Fino ad allora non è né Lavoro né Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se ha bisogno di altri messaggi nell’altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai etichettato come Personale viene considerata personale. Le email per un’altra delle tue aziende vengono assegnate alle attività di quell’azienda. Un’attività sulla tua vita privata, per esempio un messaggio di famiglia al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu resta sempre dove l’hai messa. Lavoro o Personale determina dove compare e con chi viene condivisa, mai dove risponde: la risposta va sempre nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro o nel Graph del team.

Se ci sono almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta nell’ordine dell’elenco, con ogni bozza completa e le opzioni **Invia** o **Fallo**, **Chiedi modifiche**, **Fatto**, **Posticipa** e **Salta**.

**Fatto** la segna come completata e passa alla successiva. Puoi annullare con Annulla. Su computer, Invio invia ciò che è sullo schermo, `C` chiede modifiche, `D` la segna come completata, `S` la posticipa, `→` la salta ed Esc interrompe la modalità. L’intestazione indica quanto tempo ci vuole al tuo ritmo, per esempio «circa 2 min».

**Chiedi modifiche** apre una casella al posto dei pulsanti. Ctrl+Invio (⌘Invio su Mac) invia il testo che hai scritto, mentre Esc torna all’attività. L’attività mostra **Riscrittura…** insieme alle tue parole. Puoi passare alla successiva mentre la bozza viene riscritta. Quando la nuova bozza è pronta, ricompare alla fine della sequenza con l’etichetta **Nuova bozza**.

Anche un’attività che ti fa una domanda compare nella sequenza: **Rispondi** ti permette di dare la tua risposta. Le attività ancora in preparazione si aggiungono quando sono pronte. Alla fine, la sequenza conta ciò che è stato inviato o chiuso e ciò che è ancora in preparazione.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi su WhatsApp, Telegram e Signal arrivano entro circa 15 secondi. Controlla i nuovi messaggi quando ce ne sono 40 in attesa o quando il più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, dalle 00:00 alle 06:30, i controlli si fermano: i nuovi messaggi vengono comunque letti e conservati, poi controllati tutti insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, la voce Controlli indica «In pausa per la notte, recupero alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non resti inattivo per un’ora. **Controlla ora** avvia sempre subito un controllo.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per visualizzare **Dettagli**, che apre Controlli in Connessioni. Se hai attività aperte, su computer trovi l’opzione in cima. La breve riga compare solo durante un controllo, se uno non è riuscito o se è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri ritmi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, sopra le attività compare una riga con ciò che ha trovato in tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». La riga riguarda solo quel controllo: le attività già presenti nell’elenco restano come sono. Se una nuova attività viene messa in attesa di un momento più adatto, per esempio il riepilogo del mattino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni email, chat e notifica con l’icona della fonte: chi ha scritto, l’oggetto o le prime parole, e la nuova attività o il motivo per cui non serviva farne una, per esempio «Solo in Cc, risponde un collega» o «Riunione già fissata per giovedì». Se il controllo ha fornito solo un motivo generico, la conversazione non ne mostra uno. Toccane una per leggerla insieme ai messaggi circostanti.

Vengono mostrate le prime 10. Tocca sotto per vedere le altre. Il numero dopo un nome, per esempio (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android relativa a un messaggio già nell’elenco compare una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Viene conteggiata solo la posta che ricevi. Le tue risposte vengono lette per capire il contesto e le promesse, ma non sono nuova posta. Le email della tua Machine, per esempio il riepilogo del mattino o un avviso di correzione, non vengono mai lette né mostrate. I messaggi sulla fatturazione, sulla prova o su un invito vengono letti normalmente.

## I pulsanti

Un’attività mostra il prossimo passaggio, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Scopri di più in [Fallo](do-it.md) e [Posticipare un’attività](snooze.md).

Se un’attività è collegata a una conversazione della [Posta in arrivo](inbox.md), posticiparla posticipa anche la conversazione. Segnare come completata l’ultima attività aperta completa anche la conversazione. Riaprire o togliere il posticipo all’attività riporta la conversazione nell’elenco.

**Chiedi modifiche** ti permette di indicare cosa cambiare: come svolgere l’attività o, quando la bozza è pronta, cosa modificare nella bozza. Se lasci il testo a metà, lo ritrovi quando torni. **Annulla** lo elimina.

**Segna come fatto** indica che l’attività è stata gestita. Su computer compare accanto agli altri pulsanti quando c’è spazio su una riga. Sul telefono è visibile per un’attività pronta senza bozza o che ti fa una domanda; altrimenti si trova in cima a **…**. L’attività esce subito dall’elenco e compare il messaggio con **Annulla**. Chiudi il messaggio facendolo scorrere via o trascinandolo con il mouse. La modifica resta.

Hai svolto il lavoro altrove, per esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo aver selezionato **Segna come fatto**, la tua Machine collega all’attività ciò che hai fatto altrove: un’email o un messaggio in chat inviato alle persone coinvolte, oppure una riunione a cui hai partecipato con loro, sugli account della categoria Lavoro o Personale. Non viene mostrato nell’attività. Fa parte dell’[esportazione dei dati](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per completare l’attività in un altro modo, spiegalo nella sua **Chat**. La risposta indica solo cosa è cambiato, per esempio un posticipo e fino a quando. Se non è riuscita a modificare qualcosa, come la data di scadenza, te lo dice.

In **…**:

- **Passa…**: affidala a un collega, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di fare una revisione](ask-to-review.md).
- **Ripeti…**: l’attività [torna con una certa frequenza](recurring.md).
- **Non serve**: l’attività scompare. Se vuoi, indica il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine ne tiene conto.

Tocca il titolo o **Nome** in **Dettagli** per rinominare l’attività. Puoi anche chiederlo nella chat, per esempio «Rinominala …». Il titolo che scegli resta.

**Riapri** riporta nell’elenco un’attività chiusa. Può tornare anche da sola quando succede qualcosa di nuovo, per esempio se ricevi un nuovo messaggio dalla persona, ma non dopo una tua risposta. In quel caso indica quando è tornata e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una bolletta che devi pagare tu, di qualsiasi paese, diventa un’attività che include l’importo, la scadenza e i dati di pagamento riportati sulla bolletta. Le bollette pagate automaticamente, per esempio con un addebito diretto o una carta registrata, non diventano attività. Se un’email successiva conferma il pagamento, per esempio con un messaggio del mittente che conferma di averlo ricevuto, l’attività si chiude da sola. Puoi riaprirla con **Annulla** per un giorno.

Un’attività che serve solo fino a un momento prestabilito, per esempio una conferma prima di una riunione, si chiude da sola dopo quel momento. Passa a **Fatte / scartate** con l’indicazione «Non serve più». Puoi riaprirla con **Annulla** per un giorno.

Prima che un messaggio o un passaggio di consegne risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, incluse le chat di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che l’attività è già stata completata, per esempio perché la persona è stata interpellata e ha risposto di sì, l’attività si chiude da sola. Puoi riaprirla con **Annulla** per un giorno.

Se qualcun altro ha scritto nella stessa conversazione dopo che è stata preparata la bozza, **Invia** la mette in attesa: «Non inviata: nuovo messaggio nella conversazione». L’attività mostra il messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per inviare la bozza così com’è.

Se un messaggio più recente cambia i piani, per esempio perché una festa si sposta in un altro locale o una prenotazione viene annullata, The Machine aggiorna le attività. Un’attività ancora necessaria segue i nuovi piani. Se non c’è più niente da fare, passa a **Fatte / scartate** con l’indicazione «Non serve», la chat mostra «Aggiornamento:» e il motivo, e puoi riaprirla con **Annulla** per un giorno.

Le prime volte che usi le attività compare un breve suggerimento sulle azioni principali: **Chiedi modifiche** e **Non serve**, e sul fatto che non viene inviato niente finché non premi **Invia**. Il suggerimento scompare definitivamente quando usi il relativo pulsante o premi ×.

Il primo giorno, in cima alla pagina Attività trovi un messaggio di benvenuto che indica chi aspetta da più tempo una tua risposta. La bozza di quella risposta viene preparata per prima, così è pronta al tuo arrivo.

Ogni attività inizia con il titolo. La riga sotto indica a chi si riferisce, l’organizzazione se riguarda un’organizzazione (non solo perché una persona ci lavora), il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

Se nel Graph sono disponibili, accanto al nome e all’organizzazione compaiono una foto o un logo; altrimenti vengono mostrate le iniziali. Se un logo non è leggibile in piccolo, per esempio perché è bianco su sfondo trasparente o perché è un marchio largo, viene mostrata anche l’iniziale.

A volte una riga discreta segnala cosa non si sa, per esempio «Ultimo contatto 12 giorni fa via email; nessun messaggio da allora». Compare quando l’ultimo contatto risale a molto tempo fa o non ha ricevuto risposta, e indica i canali non collegati, come WhatsApp. La tua Machine dice cosa non sa invece di tirare a indovinare.

Se indica un canale non collegato, tocca **Connetti** accanto al suo nome per collegarlo.

Il titolo indica cosa c’è da fare e cambia solo se cambia l’attività. Un’attività completata conserva il titolo e mostra sotto come si è conclusa, per esempio «Completata: Sam l’ha firmata martedì».

Sopra la bozza, una riga discreta indica il messaggio da cui proviene e mostra il logo del servizio. Tocca la riga per aprire la conversazione nella stessa finestra della Posta in arrivo: una chat che puoi continuare direttamente, con il campo per scrivere, oppure un’email con la sua conversazione e **Rispondi** sotto. La bozza mostra il logo del servizio a cui verrà inviata, così capisci subito se è una risposta su Slack o un’email.

Se la bozza si basa sul contributo di qualcuno in un’altra app, per esempio un suggerimento di un collega su Slack, una riga lo indica, per esempio «In base al messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra una sola conversazione, dalla più vecchia alla più recente: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal i tuoi messaggi compaiono a destra, come nell’app.

I messaggi dell’attività sono contrassegnati con «Questa attività» e si aprono nella vista, nella chat e nella conversazione email. **Mostra messaggi precedenti** o scorrendo verso l’alto puoi vedere i messaggi più vecchi. Le email mostrano il resto della conversazione, chiuso sopra e sotto il messaggio. **Torna all’attività**, indicato da una freccia indietro nel menu **⋮**, chiude la conversazione e mostra l’attività.

In un’email o in una conversazione WhatsApp, usa la graffetta, incolla uno screenshot nella risposta o trascina i file sulla conversazione. Scopri di più in [Posta in arrivo](inbox.md#open-and-reply).

Se la conversazione è nella Posta in arrivo, **Apri in Posta in arrivo** nel menu **⋮** la apre sullo stesso messaggio. Usa il pulsante Indietro del browser per tornare all’attività.

In un’email di solo testo, i messaggi precedenti citati sono raccolti dietro **•••**, come in Gmail. Premilo per vederli. I link e gli indirizzi vengono mostrati come collegamenti, mai come testo grezzo `<mailto:…>`.

Puoi leggere e scorrere un’email mentre le immagini si caricano.

Per i titoli lunghi delle conversazioni, i nomi dei mittenti e le tabelle larghe, consulta [Posta in arrivo](inbox.md#open-and-reply).

Un messaggio si apre allo stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo, contrassegnato con «Questo messaggio» o «Nuovi messaggi».

**Apri in Gmail**, nel menu **⋮** in alto a destra, apre l’email nell’account Gmail a cui è arrivata. Su Android si apre nell’app Gmail, se è installata.

I **Dettagli** di un’email mostrano solo le informazioni che non compaiono nell’intestazione, per esempio gli indirizzi Cc completi, la Ccn o un indirizzo di risposta diverso. Se non c’è altro da aggiungere, non vengono mostrati.

Una risposta in una conversazione Slack mostra anche i messaggi precedenti all’inizio della conversazione. **Apri in Slack** o l’app del messaggio si trova nel menu **⋮**.

**Dettagli** mostra il nome, il progetto e l’area dell’attività (tocca uno di questi elementi per modificarlo), la tua ultima nota e il risultato di un agente di programmazione. Tocca il titolo per aprire la chat. Un’attività completata resta compatta; il messaggio da cui proviene si trova in **Dettagli**.

Un’attività «In attesa di» collega l’ultimo messaggio che hai inviato alla persona e che aspetta una risposta, per esempio «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** su computer, **+** sul telefono o `N`) aggiunge un’attività per qualsiasi cosa. Crearla non invia niente. Se non selezioni **Lavoro** o **Personale**, viene assegnata alla categoria giusta in base alla persona e all’argomento. Trova anche l’email a cui fa seguito, comprese quelle meno recenti.

Se chiudi il modulo prima di aggiungere l’attività, ritrovi il testo e le scelte la volta successiva. I file non vengono conservati. **Scarta** nel messaggio li rimuove.

- **Scadenza**: inserisci un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra le opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività torna con una certa frequenza. Scopri di più in [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a un massimo di 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, per esempio un’email, un messaggio su Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio che la tua Machine può leggere. Cerca per testo o mittente. Ogni risultato mostra la fonte, il mittente e la data.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file sul modulo. Sul telefono, tocca la fotocamera accanto per scattare una foto. Puoi aggiungere fino a 5 file, come in chat (vedi [Aggiungi file](card-chat.md#add-files)). Tocca × per rimuovere un file.

I file restano associati all’attività e la tua Machine li legge mentre ci lavora. Bastano i file: la tua Machine crea l’attività a partire da un PDF o da un file di testo. Una foto viene mostrata come immagine in miniatura. Tocca l’immagine per vederla a grandezza naturale.
