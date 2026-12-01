---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per il tuo via libera. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: ea848f450ed53e2d
---
La tua Machine legge tutte le novità e crea un’attività solo quando serve il tuo intervento. Un’attività per ogni questione, anche se coinvolge più messaggi.

## Dove trovi le attività

La pagina **Attività** le raggruppa:

- **Appena fatto**: in cima trovi l’ultimo passaggio che hai confermato, come l’invio di un modulo o la risoluzione di un problema, completato mentre non c’eri. Resta qui finché non tocchi **Ho capito**, per un giorno al massimo. Lo trovi anche sul telefono.
- **Per te**: tutto ciò che aspetta una tua risposta o decisione, prima le attività in scadenza entro domani. Ognuna indica **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo rendono effettivo), **Serve il tuo intervento** (prima serve una tua decisione o risposta; se il lavoro non può proseguire o essere utilizzato senza qualcosa che solo tu puoi fornire, come un prezzo, un’informazione o una scelta, una riga sotto il titolo spiega di cosa si tratta), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un briefing di una riunione o il riepilogo giornaliero, una riga che indica che è solo da leggere e non c’è nulla da fare (**Fatto** la rimuove).
- **Più vecchie**: attività ripiegate senza novità da una settimana (più avanti).
- **In attesa di altri**: attività ripiegate in cui il prossimo passo spetta a qualcun altro (più avanti).
- **Torna più tardi**: attività posticipate, messaggi che [arrivano più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (più avanti).
- **Promesse**: ciò che hai promesso e ciò che gli altri hanno promesso a te. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Le attività che sembrano già completate sono contrassegnate con **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviato. Spostato in Fatte» o «Inviato. Spostato in Più tardi fino a lun». Una risposta che si limita a promettere di fare qualcosa, come «Te lo mando entro martedì», lascia aperta l’attività: «Inviato. Lasciato aperto». **Apri** ti porta all’attività. La ricerca trova un’attività in base al titolo o al destinatario, anche in Più tardi e Fatte.

In **Per te** vengono prima le attività in ritardo o in scadenza entro domani, poi le domande del tuo Fleet, quindi i promemoria di una bacheca e infine tutto il resto. In ogni gruppo, le più recenti vengono prima. Un’attività mantiene la stessa posizione mentre la tua Machine la prepara e quando viene completata: cambia solo il contrassegno. Negli altri gruppi aperti vengono prima le attività in ritardo o in scadenza entro domani, poi le altre dalla più recente. La barra laterale mantiene lo stesso ordine.

**Sembra fatto** significa che la tua Machine vede che l’attività è completata, per esempio «PR #3451 unita», ma non è ancora stata chiusa. **Riapri** la rimette nell’elenco e la tua Machine impara da questa scelta. Queste attività non risultano mai in ritardo. Se il contrassegno appare in un messaggio, l’attività si chiude da sola dopo un giorno e puoi usare **Annulla**. Altrimenti resta in attesa di **Segna come completata**.

Anche un’attività che hai già gestito tu, per esempio rispondendo in Gmail o Slack, si chiude da sola. Una risposta che dice che un file è allegato quando non lo è, invece, non la chiude.

Se un messaggio arriva da un indirizzo che assomiglia a quello di una persona che conosci, come sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo segnala chiaramente: «Questo non è Sam Lee». La persona viene indicata con il suo indirizzo, mai con il nome usato nel messaggio. La tua Machine verifica il messaggio con la persona associata all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, per esempio di una revisione o di una risposta, indica il passaggio con **In attesa di:**. Si trova in **In attesa di altri**, ripiegata sopra Torna più tardi, finché un nuovo messaggio non la riporta nell’elenco. Lo stesso vale dopo che hai risposto con una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi nella stessa giornata oppure la mattina successiva se la scadenza è passata. Indica anche chi aspetta ancora una risposta.

Quando l’attività riguarda un risultato che deve fornire qualcun altro, come un contratto firmato, **Dettagli** lo mostra alla voce **Fatto quando**. L’invio della tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non mostra il risultato, poi si chiude da sola mostrando il risultato e **Annulla**. Se il risultato non arriva entro il momento in cui è ora di sollecitare, l’attività torna con **Scrivi un breve sollecito** nella chat. Per cambiare cosa viene considerato completato, scrivilo nella chat.

Prima di chiudersi, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. Chiude l’attività solo se corrispondono e indica cosa ha verificato. Se c’è una differenza, se hanno saltato la tua approvazione o se la tua parte dello scambio è ancora in sospeso, l’attività torna nell’elenco e spiega perché.

Se il risultato comparirà su una pagina web pubblica indicata nei messaggi, per esempio un articolo che ti citerà, la tua Machine legge quella pagina quando arriva il momento di sollecitare. Se il risultato è visibile e non lo era quando l’attività è passata in attesa, lo verifica allo stesso modo prima di chiuderla. Si limita a leggere la pagina, come farebbe qualsiasi visitatore, e non invia nulla.

Se il risultato non è visibile sulla pagina e la scadenza non è ancora arrivata, la tua Machine la legge di nuovo la mattina dopo la scadenza. Altrimenti l’attività torna come prima, con «Verificato» o «Impossibile aprire» e la pagina nella chat.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza trovi prima le attività nuove. Per novità si intende un nuovo messaggio o qualcosa che hai fatto nell’attività, come un messaggio in chat, una modifica o un posticipo. Aprirla e basta non conta.

Le attività urgenti, in scadenza a breve o con un invio in corso restano in Per te. **Scarta tutto** contrassegna come non necessarie tutte le attività in Più vecchie dopo una sola conferma, come fa **Non serve** per una singola attività, e puoi usare **Annulla**. Se arriva una novità, l’attività torna in Per te.

Un’attività che nessuno ha toccato per una settimana chiede una volta: **Serve ancora?** **Non serve** la chiude e puoi usare **Annulla**. **Tieni** la mantiene e non lo chiederà più. Se non rispondi per un’altra settimana, l’attività si ripiega in Torna più tardi e smette di essere conteggiata sul numero dell’icona dell’app e nel riepilogo del mattino. Se la apri, invii un messaggio in chat, la modifichi, la posticipi o arriva un nuovo messaggio, torna nell’elenco.

Una volta alla settimana, un progetto inattivo e senza attività aperte può ricevere un’attività con un solo prossimo passo specifico, fino a tre a settimana. Vedi [Progetti](projects.md).

Quando nulla richiede il tuo intervento, la tua Machine si riposa e l’elenco resta vuoto. Durante un controllo, si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, la relativa riga lo indica e mostra **Controlla ora**.

Le opzioni **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Sul telefono e sul computer trovi la stessa scelta. Quando è selezionato Lavoro o Personale, **Mostra tutto** torna alla visualizzazione completa. Un avviso che riguarda la tua Machine, per esempio un componente che continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altra visualizzazione: da **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco indica l’ultimo riepilogo del mattino o della sera e cosa include, per esempio **Riepilogo di ieri sera** · 12 fatte, 3 aperte. Tocca la riga per rileggere il riepilogo e usa **Copia** per incollarlo dove vuoi. Dopo averlo aperto o aver toccato la **×**, il riepilogo resta visibile su tutti i tuoi dispositivi fino al successivo.

Se non c’è un riepilogo recente, compare **Oggi finora**: cosa è stato completato oggi e cosa è ancora aperto, per Lavoro e Personale oppure solo per il filtro selezionato.

Un’attività di un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di modificarlo o rimuoverlo. Vedi [Le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Con l’attività si sposta anche ciò che può leggere e inviare. **Annulla** nella nota la riporta dov’era.

Se un’attività ha bisogno dell’altra area per proseguire e i messaggi da cui proviene si trovano tutti lì, si sposta da sola e continua. Altrimenti mostra **Sposta in Lavoro** e non viene spostata finché non la tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale si sposta da sola quando trova l’area giusta. Fino ad allora non è assegnata né a Lavoro né a Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se ha bisogno di altri messaggi dell’altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai etichettato come Personale viene considerata Personale. Le email delle altre aziende per cui lavori finiscono nelle attività di quell’azienda. Un’attività sulla tua vita personale, come un messaggio della famiglia al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella tua casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu resta sempre dove l’hai messa. Lavoro o Personale stabilisce dove compare un’attività e con chi viene condivisa, mai dove invia la risposta: la risposta va sempre nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro o nel Graph del team.

Se ci sono almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco, con ogni bozza per intero e le opzioni **Invia** o **Fallo**, **Chiedi modifiche**, **Posticipa** e **Salta**. Su un computer, Invio invia ciò che è sullo schermo, `S` posticipa, `→` salta ed Esc interrompe. L’intestazione indica quanto tempo serve al tuo ritmo, per esempio «circa 2 min».

Alla fine, indica quante attività sono state inviate o chiuse e quante sono ancora in preparazione.

Un’attività che ti fa una domanda non viene inclusa: richiede una risposta, non un tocco.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. Controlla i nuovi messaggi quando ne sono in attesa 40 oppure quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, da 00:00 a 06:30, i controlli si interrompono: i nuovi messaggi vengono comunque letti e conservati, poi controllati insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, la voce Controlli mostra «In pausa per la notte, recupero alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono come al solito finché non resti lontano dall’app per un’ora. **Controlla ora** avvia sempre subito un controllo.

**Controlla ora** legge subito tutte le fonti. Se non ci sono attività aperte, tocca la riga della tua Machine per visualizzarla, con **Dettagli** che apre Controlli in Connessioni. Se ci sono attività aperte, su un computer la trovi in cima. La riga breve compare solo durante un controllo o quando uno non è riuscito o è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, sopra le attività compare una riga con ciò che è stato trovato in tutte le fonti consultate, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» o «· 2 nuove attività». La riga riguarda solo quel controllo: le attività già nell’elenco restano invariate. Se una nuova attività viene messa in attesa di un momento più adatto, come il riepilogo del mattino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica, con l’icona della fonte: chi ha scritto, l’oggetto o le prime parole, e la nuova attività oppure il motivo per cui non ne serviva una, come «Sei solo in Cc, risponde un collega» o «Riunione già fissata per giovedì». Una conversazione non mostra il motivo se il controllo ne ha indicato uno generico. Tocca un elemento per leggerlo e vedere cosa è stato detto nel contesto.

Vengono mostrati i primi 10 elementi. Tocca sotto per vedere gli altri. Un numero dopo un nome, come (3), indica quanti nuovi messaggi ci sono in quella chat. Su Android, una notifica relativa a un messaggio già elencato compare una volta sola. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email che hai ricevuto. Le tue risposte vengono lette per il contesto e per le promesse, ma non sono considerate nuove email. Le email che la Machine invia a te, come il riepilogo del mattino o una notifica di correzione, non vengono mai lette né elencate. Le email relative alla fatturazione, alla prova o a un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passo, come **Fallo** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

**Chiedi modifiche** permette di indicare cosa cambiare: il modo in cui svolgere l’attività oppure, quando una bozza è pronta, cosa modificare al suo interno. Se lasci il testo a metà, lo ritrovi al tuo ritorno; **Annulla** lo elimina.

**Segna come completata** indica che l’attività è stata gestita. Su un computer compare insieme agli altri pulsanti quando c’è spazio su una riga. Sul telefono è visibile su un’attività pronta senza bozza o che ti chiede qualcosa; negli altri casi si trova in cima al menu **…**. L’attività lascia subito l’elenco e nel messaggio compare **Annulla**. Scorri il messaggio per eliminarlo oppure trascinalo fuori con il mouse per chiuderlo prima. La modifica resta salvata.

Per completarla in un altro modo, dillo nella **Chat**. La risposta indica solo cosa è cambiato, per esempio il posticipo e fino a quando. Se non è stato possibile modificare qualcosa, come la scadenza, la risposta te lo dice.

Nel menu **…**:

- **Passa…**: assegna l’attività a un collega, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di fare una revisione](ask-to-review.md).
- **Ripeti…**: l’attività [torna a intervalli regolari](recurring.md).
- **Non serve**: rimuove l’attività. Se vuoi, indica il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine impara da questa scelta.

Tocca il titolo o **Nome** in **Dettagli** per rinominare l’attività, oppure chiedilo nella chat, per esempio «Rinominala …». Il titolo che scegli resta invariato.

**Riapri** ripristina un’attività chiusa. L’attività torna anche da sola quando succede qualcosa di nuovo, per esempio quando arriva un nuovo messaggio da quella persona, ma non dopo una tua risposta. Quando torna, mostra quando è successo e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una fattura che devi pagare tu, da qualsiasi paese, diventa un’attività con l’importo, la scadenza e i dati di pagamento indicati nella fattura. Le fatture pagate automaticamente, per esempio con addebito diretto o carta registrata, non diventano attività. Quando un’email successiva conferma il pagamento, per esempio il mittente ti avvisa che il pagamento è arrivato, l’attività si chiude da sola. **Annulla** la ripristina per un giorno.

Un’attività che serve solo fino a un momento preciso, come una conferma prima di una riunione, si chiude da sola dopo quell’ora. Passa a **Fatte / scartate** con la dicitura «Non serve più». **Annulla** la ripristina per un giorno.

Prima che un messaggio o un passaggio ad altri risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, incluse quelle di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che l’attività è già stata completata, per esempio perché è stata fatta una richiesta e la risposta è stata positiva, l’attività si chiude da sola. **Annulla** la ripristina per un giorno.

Se qualcun altro scrive nella stessa conversazione dopo la creazione della bozza, **Invia** la mette in attesa: «Non inviato: nuovo messaggio nella conversazione». L’attività mostra il messaggio con **Leggila** e **Rifai per questo messaggio**. Premi di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente cambia i piani, per esempio una festa si sposta in un altro locale o una prenotazione viene annullata, The Machine aggiorna le attività. Quelle che servono ancora seguono i nuovi piani. Quelle che non richiedono più alcun intervento passano a **Fatte / scartate** con la dicitura «Non serve». La chat mostra «Aggiornamento:» e il motivo, e **Annulla** ripristina l’attività per un giorno.

Le prime volte che usi le attività, compare un breve suggerimento sulle azioni principali: **Chiedi modifiche** e **Non serve**, e sul fatto che nulla viene inviato finché non premi **Invia**. Il suggerimento scompare definitivamente quando usi il relativo pulsante o premi ×.

Il primo giorno, in cima alla pagina Attività trovi un saluto e il nome della persona che aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così è pronta quando arrivi.

Ogni attività inizia con il titolo. La riga sotto indica di chi o cosa si tratta, l’organizzazione se pertinente, il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

Se nel Graph sono disponibili, il nome e l’organizzazione mostrano una foto o un logo; altrimenti mostrano le iniziali. Se un logo non si leggerebbe bene in piccolo, per esempio perché è bianco su sfondo trasparente o è un marchio largo, viene mostrata anche l’iniziale.

A volte una riga discreta indica ciò che non si sa, come «Ultimo contatto 12 giorni fa via email; nessuna novità». Compare quando l’ultimo contatto è vecchio o senza risposta e segnala anche i canali non collegati, come WhatsApp. La tua Machine dice ciò che non sa invece di fare supposizioni.

Se viene indicato un canale non collegato, tocca **Connetti** accanto al nome per aprire la relativa connessione.

Il titolo descrive cosa c’è da fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e mostra sotto come si è conclusa, per esempio «Fatto: Sam l’ha firmato martedì».

Sopra la bozza, una riga in grigio indica il messaggio da cui proviene, con il logo del servizio. Tocca la riga per leggere la conversazione. La bozza mostra il logo della destinazione, così vedi subito se è una risposta su Slack o un’email.

Se la bozza riprende il contributo di qualcuno in un altro posto, per esempio un suggerimento di un collega su Slack, una riga lo indica, per esempio «Basato sul messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Scompare quando un aggiornamento sostituisce la bozza.

Una chat, per esempio Slack, WhatsApp, Telegram o Intercom, mostra un’unica conversazione in ordine cronologico, dal messaggio più vecchio: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal i tuoi messaggi sono sulla destra, come nell’app. Il messaggio dell’attività è contrassegnato con «Questa attività» e viene mostrato direttamente. **Mostra messaggi precedenti** aggiunge i messaggi più vecchi. Le altre email della conversazione sono ripiegate sopra e sotto quella selezionata.

Puoi aprire un messaggio allo stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo. È contrassegnato con «Questo messaggio» o «Nuovi messaggi».

**Apri in Gmail** apre l’email nell’account Gmail a cui è arrivata. Su Android, se hai l’app Gmail, l’email si apre lì.

**Dettagli** di un’email mostra solo le informazioni che non compaiono nell’intestazione, come gli indirizzi completi in Cc, Bcc o un indirizzo di risposta diverso. Se non c’è altro da aggiungere, non compare nulla.

Una risposta in una discussione Slack mostra anche cosa è stato detto prima che iniziasse. Il link di un’attività al messaggio di origine apre anche qui la conversazione, con **Apri in Slack** in fondo.

**Dettagli** mostra il nome, il progetto e l’area, che puoi modificare toccandoli, oltre all’ultima nota e al risultato di un agente di programmazione. Tocca il titolo per aprire la chat. Le attività completate restano compatte; il messaggio da cui provengono si trova in **Dettagli**.

Un’attività «In attesa di» collega il tuo ultimo messaggio alla persona da cui aspetti una risposta, per esempio «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** su un computer, **+** sul telefono o `N`) crea un’attività per qualsiasi cosa. La creazione non invia nulla. Se non scegli **Lavoro** o **Personale**, l’attività viene assegnata all’area giusta in base alla persona e all’argomento. Trova anche l’email a cui fa seguito, comprese quelle più vecchie.

Se chiudi il modulo prima di aggiungere l’attività, il testo e le opzioni scelte ti aspettano la volta successiva; i file no. **Scarta** nel messaggio li rimuove.

- **Scadenza**: scrivi un giorno o un orario, per esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore», anche nella tua lingua. L’icona del calendario offre alcune opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività torna a intervalli regolari. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende interessate, fino a 5.
- Icona del messaggio: allega il messaggio a cui si riferisce l’attività, per esempio un’email, un messaggio su Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio disponibile nella tua Machine. Cerca per testo o mittente. Ogni risultato mostra la fonte, il mittente e la data.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file sul modulo. Sul telefono, tocca la fotocamera accanto per scattare una foto. Puoi allegare fino a 5 file, come in chat (vedi [Aggiungi file](card-chat.md#add-files)). Tocca × per rimuovere un file.

I file restano nell’attività e la tua Machine li legge mentre ci lavora. Puoi creare un’attività anche solo dai file: la tua Machine la compila a partire da un PDF o da un file di testo. Una foto viene mostrata come immagine in miniatura. Tocca l’immagine per vederla a grandezza naturale.
