---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per la tua conferma. Ecco cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 847134ee9ae0ee93
---
La tua Machine legge tutto ciò che arriva e crea un’attività solo quando serve il tuo intervento. Un’attività per ogni cosa, anche se riguarda più messaggi.

## Dove trovi le attività

La pagina **Attività** le raggruppa così:

- **Appena fatto**: in alto, trovi un ultimo passaggio che hai confermato, come l’invio di un modulo o la gestione di un problema, completato mentre non c’eri. Resta qui finché non tocchi **Ho capito**, per un massimo di un giorno. La notifica arriva anche sul telefono.
- **Per te**: tutto ciò che è in attesa del tuo intervento, prima le attività in scadenza entro domani. Ognuna indica **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo rende effettivo), **Serve il tuo intervento** (prima serve una tua decisione o risposta; se il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un dato o una scelta, sotto il titolo trovi una riga che spiega di cosa si tratta), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per un briefing di una riunione o il riepilogo giornaliero, una riga che indica che è solo da leggere, senza nulla da fare (**Fatto** la rimuove).
- **Più vecchie**: attività senza novità da una settimana, raccolte e compresse (vedi sotto).
- **In attesa di altri**: attività in cui il prossimo passaggio spetta a qualcun altro, raccolte e compresse (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi che [arriveranno più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: ciò che hai promesso e ciò che gli altri hanno promesso a te. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui sono state completate, per esempio «Fatto 5 minuti fa». Le attività che sembrano già completate sono contrassegnate con **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, per esempio «Inviata. Spostata in Fatte» o «Inviata. Spostata in Più tardi fino a lunedì». Se la risposta si limita a promettere che il lavoro verrà fatto, come «Te lo mando entro martedì», l’attività resta aperta: «Inviata. Lasciata aperta». **Apri** ti porta all’attività. La ricerca trova le attività per titolo o per destinatario, anche in Più tardi e Fatte.

**Per te** mostra prima ciò che è in ritardo o in scadenza entro domani, poi le domande del tuo Fleet, i promemoria di una bacheca e infine il resto. All’interno di ogni gruppo, l’ordine è dalla più recente. Un’attività mantiene la stessa posizione mentre la tua Machine la prepara e quando viene completata: cambia solo la sua contrassegnazione. Negli altri gruppi aperti, vengono prima le attività in ritardo o in scadenza entro domani, poi le altre dalla più recente. La barra laterale mantiene lo stesso ordine.

**Sembra fatto** indica che la tua Machine vede l’attività come completata, per esempio «PR #3451 unita», ma non è ancora stata chiusa. **Riapri** la rimette nell’elenco e la tua Machine impara da questa scelta. Queste attività non vengono mai indicate come in ritardo. Se il messaggio mostra che è stata completata, si chiude da sola dopo un giorno e puoi usare **Annulla**. Altrimenti resta in attesa che tu selezioni **Segna come completata**.

Anche un’attività che hai già gestito tu, per esempio rispondendo su Gmail o Slack, si chiude da sola. Una risposta che dice che è stato allegato un file, quando in realtà non c’è, non la chiude.

Se il messaggio arriva da un indirizzo che somiglia a quello di una persona che conosci, per esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo segnala chiaramente: «Non è Sam Lee». La persona è indicata con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona associata all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività in attesa di qualcun altro, per esempio di una revisione o di una risposta, indica il passaggio con **In attesa di:**. Si trova in **In attesa di altri**, in un gruppo compresso sopra Torna più tardi, finché un nuovo messaggio non la riporta tra le attività aperte. Lo stesso vale dopo che hai fatto una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi nella giornata, oppure la mattina dopo se la scadenza è passata. Indica anche chi è ancora in attesa di rispondere.

Quando l’attività riguarda un risultato che deve fornire qualcun altro, come un contratto firmato, **Dettagli** lo mostra come **Fatto quando**. L’invio della tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non mostra il risultato, poi si chiude da sola e mostra il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è ora di sollecitare, l’attività torna con **Scrivi un breve sollecito** nella chat. Per cambiare cosa conta come completato, scrivilo nella chat.

Prima di chiuderla, la tua Machine confronta il risultato con quanto concordato nella conversazione, per esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrispondono e indica cosa ha controllato. Se qualcosa non corrisponde, se hanno saltato la tua approvazione o se la tua parte di uno scambio è ancora aperta, l’attività torna e spiega il motivo.

Se la risposta è già associata a un’altra attività, per esempio una risposta a un messaggio inviato, si chiude invece l’attività in attesa e viene indicata quella a cui è associata, con **Annulla**. Così una risposta crea una sola attività.

Quando il risultato deve apparire su una pagina web pubblica indicata nei messaggi, per esempio un articolo che ti menziona, la tua Machine legge la pagina quando è il momento di sollecitare. Se il risultato è visibile e non lo era quando l’attività è entrata in attesa, lo controlla allo stesso modo prima di chiuderla. Legge soltanto la pagina, come farebbe chiunque, e non invia nulla.

Se il risultato non è visibile sulla pagina e la scadenza non è ancora passata, la tua Machine la legge di nuovo la mattina dopo la scadenza. Altrimenti l’attività torna come prima, con «Controllata» o «Impossibile aprirla» e la pagina nella chat.

Dopo una settimana senza novità, un’attività si sposta da Per te a **Più vecchie**, così dopo qualche giorno di assenza trovi prima quelle nuove. Per novità si intende un nuovo messaggio sull’attività o un’azione che hai fatto, come un messaggio in chat, una modifica o un posticipo. Aprirla non conta.

Le attività urgenti, quelle in scadenza a breve e quelle con un invio in corso restano in Per te. **Scarta tutto** contrassegna come non necessarie tutte le attività in Più vecchie dopo una sola conferma, come fa **Non serve** una per volta, con **Annulla**. Una novità su un’attività la riporta in Per te.

Dopo una settimana senza che nessuno intervenga, un’attività chiede una volta: **Serve ancora?** **Non serve** la chiude, con **Annulla**. **Tieni** la mantiene aperta e non lo chiederà più. Se non rispondi per un’altra settimana, viene spostata in Torna più tardi e smette di essere conteggiata sul badge dell’app e nel riepilogo mattutino. Se la apri, invii un messaggio in chat, la modifichi o la posticipi, oppure arriva un nuovo messaggio, torna tra le attività aperte.

Una volta alla settimana, un progetto che non ha novità e non ha attività aperte può generare un’attività con un prossimo passaggio specifico, fino a un massimo di tre alla settimana. Vedi [Progetti](projects.md).

Quando non serve il tuo intervento, la tua Machine si riposa e l’elenco resta vuoto. Durante un controllo si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, lo indica nella riga, con **Controlla ora** sotto.

I filtri **Tutti**, **Lavoro** e **Personale** in alto nella barra laterale mostrano tutte le attività o solo quelle di un tipo. Sul telefono e sul computer trovi la stessa selezione. Se hai selezionato Lavoro o Personale, **Mostra tutto** torna a mostrare tutte le attività. Un avviso sulla tua Machine, per esempio un componente che continua a riavviarsi, non è né Lavoro né Personale e appare solo in Tutti.

La riga in alto nell’elenco permette anche di passare direttamente all’altro filtro: in **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco indica il riepilogo mattutino o serale più recente e gli elementi conteggiati, per esempio **Riepilogo di ieri sera** · 12 completate, 3 aperte. Tocca la riga per rileggere il riepilogo e usare **Copia** per incollarlo dove vuoi. Dopo averlo aperto o aver toccato la sua **×**, resta disponibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non hai un riepilogo recente, trovi **Oggi finora**: cosa è stato completato oggi e cosa è ancora aperto, per Lavoro e Personale oppure solo per il filtro selezionato.

Le attività di un progetto mostrano il nome del progetto sotto il titolo. Toccalo per aprire il progetto. In **Dettagli**, **Progetto** permette di cambiarlo o rimuoverlo. Vedi [Le attività di un progetto](projects.md#a-project-s-to-dos).

In **Dettagli**, **Area** sposta un’attività nell’altra area. Si spostano con lei anche le informazioni che può leggere e da cui può inviare messaggi. **Annulla** nella notifica la riporta nell’area precedente.

Quando un’attività ha bisogno dell’altra area per proseguire e tutti i messaggi a cui si riferisce sono lì, si sposta da sola e continua. Altrimenti mostra **Sposta in Lavoro** e non si sposta finché non la tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale si sposta da sola nell’area giusta, una volta trovata. Fino ad allora non è né Lavoro né Personale e resta privata.

Un’attività può sempre leggere i messaggi a cui si riferisce. Se ha bisogno di altri messaggi dell’altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai contrassegnato come Personale viene considerata Personale. Le email destinate a un’altra delle tue aziende finiscono nelle attività di quell’azienda. Un’attività sulla tua vita privata, come un messaggio di famiglia arrivato all’indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, per esempio un cliente su WhatsApp, un ordine nella casella personale o una [promessa](promises.md) di lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu resta sempre dove l’hai messa. Lavoro o Personale determina dove appare un’attività e con chi viene condivisa, mai dove invia la risposta: la risposta viene sempre inviata nella conversazione originale, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non appare mai in un Fleet di lavoro o nel Graph del team.

Se ci sono almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una per volta, nell’ordine dell’elenco, con la bozza completa e le opzioni **Invia** o **Fallo**, **Chiedi modifiche**, **Posticipa** e **Salta**. Sul computer, Invio invia ciò che è sullo schermo, `S` posticipa, `→` salta e Esc interrompe. Nell’intestazione trovi una stima del tempo necessario al tuo ritmo, per esempio «circa 2 min».

Alla fine, viene indicato quante attività sono state inviate o chiuse e quante sono ancora in preparazione.

Le attività che ti fanno una domanda sono escluse da entrambi i gruppi: richiedono una risposta, non un tocco.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. I nuovi messaggi WhatsApp, Telegram e Signal arrivano in circa 15 secondi. La tua Machine controlla i messaggi ricevuti quando ne sono in attesa 40 oppure quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, da 00:00 a 06:30, i controlli si fermano: i nuovi messaggi vengono comunque letti e conservati, poi controllati insieme alle 06:30, così le attività sono pronte prima del riepilogo mattutino. In Connessioni, sotto i controlli, trovi «In pausa per la notte. Recupero alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non resti inattivo per un’ora. **Controlla ora** avvia sempre subito un controllo.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per visualizzarla insieme a **Dettagli**, che apre la sezione Controlli in Connessioni. Se ci sono attività aperte, sul computer trovi il comando in alto. Una breve riga appare solo mentre è in corso un controllo o quando uno non è riuscito o è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, sopra le attività trovi una riga che indica cosa ha trovato in tutte le fonti lette, per esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». La riga riguarda solo quel controllo: le attività già presenti nell’elenco restano in attesa come prima. Quando una nuova attività viene messa da parte per un momento più adatto, per esempio il riepilogo mattutino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica, con l’icona della fonte: chi ha scritto, l’oggetto o le prime parole e la nuova attività oppure il motivo per cui non serviva farne una, per esempio «Solo in Cc, risponde un collega» o «Riunione già fissata per giovedì». Una conversazione non mostra il motivo se il controllo ne ha indicato uno generico. Tocca un elemento per leggerlo insieme al resto della conversazione.

Vengono mostrati i primi 10 elementi. Toccando sotto, trovi gli altri. Un numero dopo un nome, per esempio (3), indica quanti nuovi messaggi ci sono in quella chat. Una notifica Android relativa a un messaggio già presente nell’elenco appare una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Vengono conteggiate solo le email che hai ricevuto. Le tue risposte vengono lette per ricostruire il contesto e le promesse, ma non sono nuove email. Le email della tua Machine, per esempio il riepilogo mattutino o un avviso di correzione, non vengono mai lette né mostrate. Le email sulla fatturazione, sulla prova o su un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passaggio, per esempio **Fallo**, **Scrivi una risposta** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

**Chiedi modifiche** ti permette di indicare cosa cambiare: come svolgere l’attività oppure, quando la bozza è pronta, cosa modificare nella bozza. Se lasci il testo a metà, lo ritrovi quando torni; **Annulla** lo elimina.

**Segna come completata** indica che l’attività è stata gestita. Sul computer, se c’è spazio, appare sulla stessa riga degli altri pulsanti. Sul telefono è visibile in un’attività pronta senza bozza o in una che ti fa una domanda; negli altri casi si trova in cima al menu **…**. L’attività lascia subito l’elenco e puoi usare **Annulla** nella notifica. Scorri via la notifica o trascinala fuori con il mouse per chiuderla prima. La modifica viene mantenuta.

Hai già fatto la cosa altrove, per esempio risposto su Gmail o Slack o partecipato a una riunione? Per un giorno dopo aver selezionato **Segna come completata**, la tua Machine collega all’attività ciò che hai fatto altrove: la tua email o il tuo messaggio in chat alle persone coinvolte oppure una riunione a cui hai partecipato con loro, sugli account dell’area Lavoro o Personale. Non appare nell’attività, ma fa parte della tua [esportazione dei dati](knowledge-export.md). **Annulla** o **Riapri** rimuove il collegamento.

Per completare l’attività in un altro modo, scrivilo nella sua **Chat**. La risposta indica solo cosa è cambiato, per esempio il rinvio e la nuova data. Se non è stato possibile modificare qualcosa, come una scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegna l’attività a un collega, a [Claude Code o Codex](hand-to-agent.md), oppure [chiedi a qualcuno di rivederla](ask-to-review.md).
- **Ripeti…**: l’attività [torna a intervalli regolari](recurring.md).
- **Non serve**: l’attività scompare. Se vuoi, puoi indicare il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine impara da questa scelta.

Tocca il titolo o **Nome** in **Dettagli** per rinominare l’attività. Puoi anche chiedere nella chat, per esempio «Rinominala …». Il titolo che scegli resta invariato.

**Riapri** riporta nell’elenco un’attività chiusa. Può anche tornare da sola quando succede qualcosa di nuovo, per esempio se arriva un nuovo messaggio, ma non dopo una tua risposta. In quel caso, mostra quando è tornata e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una fattura che devi pagare tu, da qualsiasi Paese, diventa un’attività con l’importo, la scadenza e i dati di pagamento indicati. Le fatture pagate automaticamente, per esempio con un addebito diretto o una carta salvata, non diventano attività. Quando un’email successiva indica che è stata pagata, per esempio una conferma del mittente, l’attività si chiude da sola. **Annulla** la riporta per un giorno.

Un’attività che serve solo fino a un certo momento, per esempio una conferma prima di una riunione, si chiude da sola dopo quell’ora. Viene spostata in **Fatte / scartate** con l’indicazione «Non serve più». **Annulla** la riporta per un giorno.

Prima che un messaggio o un passaggio di consegne per qualcuno risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, incluse quelle di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che l’attività è già stata completata, per esempio perché è stata fatta una richiesta e hanno risposto di sì, l’attività si chiude da sola. **Annulla** la riporta per un giorno.

Se qualcuno scrive nella stessa conversazione dopo che è stata preparata la bozza, **Invia** si ferma e mostra: «Non inviata: nuovo messaggio nella conversazione». L’attività mostra quel messaggio con **Leggila** e **Rifai per questo messaggio**. Seleziona di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente cambia i piani, per esempio una festa si sposta in un altro locale o una prenotazione viene annullata, The Machine aggiorna da sola le attività. Quelle ancora utili seguono i nuovi piani. Quelle che non richiedono più interventi vengono spostate in **Fatte / scartate** con l’indicazione «Non serve». La chat spiega «Aggiornata:» e il motivo. **Annulla** le riporta per un giorno.

Nelle prime attività, un breve suggerimento mostra le azioni principali: **Chiedi modifiche** e **Non serve**, e ricorda che nulla viene inviato finché non selezioni **Invia**. Il suggerimento scompare definitivamente dopo aver usato il pulsante o selezionato ×.

Il primo giorno, in cima alla pagina Attività, trovi un saluto e il nome della persona che aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così è pronta quando arrivi.

Ogni attività inizia con il titolo. Sotto trovi di chi si parla, l’organizzazione se pertinente (non solo perché qualcuno ci lavora), il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la sua pagina nel Graph.

Se il Graph ha una foto o un logo, il nome e l’organizzazione li mostrano; altrimenti mostrano le iniziali. Anche i loghi difficili da leggere in piccolo, come quelli bianchi su sfondo trasparente o le scritte molto larghe, vengono sostituiti dalle iniziali.

A volte una riga discreta indica cosa non si sa, per esempio «Ultimo contatto via email 12 giorni fa; nessuna novità». Appare se l’ultimo contatto con la persona è datato o è rimasto senza risposta e indica i canali non collegati, per esempio WhatsApp. La tua Machine dice cosa non sa, invece di tirare a indovinare.

Quando viene indicato un canale non collegato, **Connetti** accanto al nome apre la relativa connessione.

Il titolo indica cosa bisogna fare e cambia solo se cambia l’attività. Un’attività completata mantiene il titolo e mostra sotto come si è conclusa, per esempio «Completata: Sam l’ha firmata martedì».

Sopra la bozza, una riga chiara indica il messaggio da cui proviene, con il logo del servizio. Toccalo per leggere la conversazione. La bozza mostra il logo della destinazione, così capisci subito se si tratta di una risposta Slack o di un’email.

Se la bozza si basa sul contributo di qualcuno in un’altra sede, per esempio un suggerimento di un collega su Slack, una riga lo indica, per esempio «Basata sul messaggio di Sam in #ops». Tocca la riga per leggere il messaggio. Quando un aggiornamento sostituisce la bozza, il messaggio viene inviato.

Una chat (Slack, WhatsApp, Telegram, Intercom…) mostra un’unica conversazione, dalla più vecchia alla più recente: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal, i tuoi messaggi sono a destra, come nell’app. Il messaggio dell’attività è contrassegnato con «Questa attività» e viene mostrato nella conversazione. **Mostra messaggi precedenti** aggiunge quelli più vecchi. Un’email mostra il resto della conversazione, compresso sopra e sotto.

Un messaggio si apre allo stesso modo dalla ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo, con l’indicazione «Questo messaggio» (o «Nuovi messaggi»).

**Apri in Gmail** apre l’email nell’account Gmail a cui è arrivata. Su Android, se hai l’app Gmail, l’email si apre lì.

In **Dettagli**, un’email mostra solo le informazioni non presenti nell’intestazione, come gli indirizzi completi in Cc, in Ccn o un indirizzo diverso per le risposte. Se non c’è altro da aggiungere, la sezione non appare.

Una risposta in una conversazione Slack mostra anche cosa è stato detto prima che iniziasse. Il link di un’attività al messaggio a cui si riferisce lo apre anche qui, con **Apri in Slack** in fondo.

**Dettagli** mostra il nome, il progetto e l’area, che puoi modificare toccandoli, l’ultima nota e il risultato di un agente di programmazione. Il titolo apre la chat. Le attività completate restano brevi; trovi il messaggio da cui provengono in **Dettagli**.

Un’attività in attesa indica con un link il tuo ultimo messaggio alla persona e quello che stai aspettando: «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono o `N`) crea un’attività per qualsiasi cosa. Crearla non invia nulla. Se non selezioni **Lavoro** o **Personale**, l’attività viene assegnata all’area giusta in base alla persona e all’argomento. La tua Machine trova anche l’email a cui fa seguito, incluse quelle più vecchie.

Se chiudi il modulo prima di aggiungere l’attività, il testo e le opzioni scelti saranno ancora lì quando torni, ma non i file. **Scarta** nel messaggio li rimuove.

- **Scadenza**: inserisci un giorno o un orario, per esempio «domani», «venerdì prossimo», «3 nov», «14» o «tra 2 ore», anche nella tua lingua. L’icona del calendario offre scelte rapide e **Scegli una data**.
- **Si ripete**: l’attività torna a intervalli regolari. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a un massimo di 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, per esempio un’email o un messaggio di Slack, Teams, WhatsApp, Telegram o qualsiasi altro servizio che la tua Machine conosce. Cerca per testo o mittente. Ogni risultato mostra la fonte, il mittente e la data.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file nel modulo. Sul telefono, usa la fotocamera accanto per scattare una foto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungere file](card-chat.md#add-files)). Tocca × per rimuovere un file.

I file restano associati all’attività e la tua Machine li legge mentre ci lavora. Puoi aggiungere solo i file: la tua Machine crea l’attività a partire da un PDF o da un file di testo. Una foto viene mostrata come immagine ridotta. Tocca l’immagine per vederla a grandezza naturale.
