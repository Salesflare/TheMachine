---
title: Attività
area: cards
summary: Un’attività per ogni cosa che richiede il tuo intervento, pronta per la tua approvazione. Scopri cosa significano le varie parti di un’attività.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 4471cfb0ee7f553f
---
La tua Machine legge tutto ciò che è nuovo e crea un’attività solo quando qualcosa richiede il tuo intervento. Una sola attività per ogni questione, anche se coinvolge molti messaggi.

## Dove trovi le attività

La pagina **Attività** le raggruppa così:

- **Appena fatto**: in cima trovi l’ultimo passaggio che hai confermato, ad esempio l’invio di un modulo o la risoluzione di un problema mentre non c’eri. Resta qui finché non tocchi **Ho capito**, per non più di un giorno. Anche il tuo telefono riceve una notifica.
- **Per te**: tutto ciò che aspetta una tua risposta, con prima le scadenze entro domani. Ogni attività indica **Preparata** (una bozza o un risultato è pronto e **Fallo** o **Invia** lo esegue), **Serve il tuo intervento** (prima serve una tua decisione o una risposta; quando il lavoro non può proseguire o essere usato senza qualcosa che solo tu puoi fornire, come un prezzo, un dato o una scelta, sotto il titolo trovi una nota che spiega cosa serve), **In preparazione…** (la tua Machine ci sta lavorando) oppure, per il briefing di una riunione o il riepilogo giornaliero, una nota che indica che basta leggere e che non c’è niente da fare (**Fatto** la rimuove).
- **Più vecchie**: attività raccolte in un gruppo chiuso, senza novità da una settimana (vedi sotto).
- **In attesa di altri**: attività raccolte in un gruppo chiuso, per cui il prossimo passaggio spetta a qualcun altro (vedi sotto).
- **Torna più tardi**: attività posticipate, messaggi [da inviare più tardi](send-later.md) e attività senza risposta a **Serve ancora?** (vedi sotto).
- **Promesse**: quello che hai promesso e quello che gli altri hanno promesso a te. Vedi [Promesse](promises.md).
- **Fatte / scartate**: tutte le attività completate, dalla più recente, con l’ora in cui sono state completate, ad esempio «Fatto 5 minuti fa». Le attività che sembrano già completate sono contrassegnate come **Sembra fatto**.

Dopo l’invio, una breve nota indica dove è finita l’attività, ad esempio «Inviato. Spostato in Fatte.» o «Inviato. Spostato in Più tardi fino a lunedì». Se una risposta si limita a promettere che il lavoro verrà fatto, ad esempio «Te lo mando entro martedì», l’attività resta aperta: «Inviato. Lasciato aperto». **Apri** ti porta all’attività. Puoi cercare un’attività per titolo o per destinatario, anche in Più tardi e Fatte.

In **Per te** trovi prima le attività scadute o in scadenza entro domani, poi le domande del tuo Fleet, quindi i promemoria di una bacheca e infine il resto. All’interno di ogni gruppo, trovi prima le più recenti. Un’attività mantiene la sua posizione mentre la tua Machine la prepara e quando è completata: cambia solo il contrassegno. Negli altri gruppi aperti, vengono prima le attività scadute o in scadenza entro domani, poi le più recenti. La barra laterale mantiene lo stesso ordine.

**Sembra fatto** significa che la tua Machine vede che l’attività è completata, ad esempio «PR #3451 unito», ma non è ancora chiusa. **Riapri** la rimette nell’elenco e la tua Machine ne tiene conto. Queste attività non risultano mai in ritardo. Se un messaggio la mostra, si chiude da sola dopo un giorno e compare **Annulla**. Altrimenti resta in attesa che tu tocchi **Segna come completata**.

Anche un’attività che hai già gestito tu, ad esempio rispondendo in Gmail o Slack, si chiude da sola. Una risposta che dice che è allegato un file, quando in realtà non c’è, non la chiude.

Se un messaggio proviene da un indirizzo che somiglia soltanto a quello di una persona che conosci, ad esempio sam@acme-corp.example invece di sam@acmecorp.example, l’attività lo segnala chiaramente: «Non è Sam Lee». La persona viene indicata con il suo indirizzo, mai con il nome che ha usato. La tua Machine verifica il messaggio con la persona all’indirizzo che hai già, mai con chi l’ha scritto.

Un’attività ancora in attesa di qualcun altro, ad esempio una revisione o una risposta, indica il passaggio con **In attesa di:**. Resta nel gruppo chiuso **In attesa di altri**, sopra Torna più tardi, finché un nuovo messaggio non la riporta nell’elenco. Lo stesso succede dopo che hai fatto una domanda: l’attività torna la mattina prima della scadenza, alla scadenza se è più tardi nella stessa giornata oppure la mattina successiva se la scadenza è già passata. Indica anche chi deve ancora rispondere.

Quando un’attività riguarda un risultato che deve fornire qualcun altro, ad esempio un contratto firmato, **Dettagli** lo mostra sotto **Fatto quando**. Inviare la tua parte non chiude l’attività: resta in **In attesa di altri** finché un messaggio non conferma il risultato, poi si chiude da sola e mostra il risultato e **Annulla**. Se non arriva nulla entro il momento in cui è ora di sollecitare, l’attività ricompare con **Scrivi un breve sollecito** nella chat. Per modificare cosa conta come completamento, scrivilo nella chat.

Prima di chiudere l’attività, la tua Machine confronta il risultato con quanto concordato nella conversazione, ad esempio il prezzo, il testo o il link che hai inviato. La chiude solo se corrisponde e indica cosa ha verificato. Se qualcosa non corrisponde, se hanno saltato la tua approvazione o se la tua parte di uno scambio è ancora in sospeso, l’attività ricompare e spiega il motivo.

Se il risultato apparirà su una pagina web pubblica indicata nei messaggi, ad esempio un articolo che riporterà il tuo nome, la tua Machine leggerà la pagina quando sarà il momento di sollecitare. Se il risultato è presente e non lo era quando l’attività è entrata in attesa, la pagina viene verificata allo stesso modo prima di chiuderla. La Machine si limita a leggere la pagina, come farebbe qualsiasi visitatore, e non invia nulla.

Se il risultato non è ancora sulla pagina e la scadenza non è passata, la pagina viene letta di nuovo la mattina dopo la scadenza. Altrimenti l’attività ricompare come prima, con la nota «Verificato» o «Impossibile aprire» e la pagina nella chat.

Un’attività senza novità da una settimana passa da Per te a **Più vecchie**, così dopo qualche giorno di assenza trovi prima quelle nuove. Non ci sono novità se non è arrivato un nuovo messaggio e non hai fatto nulla sull’attività, ad esempio inviare un messaggio in chat, modificarla o posticiparla. Aprirla non conta.

Le attività urgenti, in scadenza a breve o con un invio in corso restano in Per te. **Scarta tutto** contrassegna tutte le attività in Più vecchie come non necessarie dopo una sola conferma, proprio come **Non serve** fa per una singola attività, con **Annulla**. Se un’attività riceve una novità, torna in Per te.

Un’attività che nessuno ha toccato per una settimana chiede una volta: **Serve ancora?** **Non serve** la chiude, con **Annulla**. **Tieni** la conserva e la domanda non viene più ripetuta. Se non rispondi entro un’altra settimana, l’attività viene raccolta nel gruppo Torna più tardi e non viene più conteggiata sul badge dell’app né nel riepilogo del mattino. Aprirla, inviare un messaggio in chat, modificarla o posticiparla, oppure ricevere un nuovo messaggio, la riporta nell’elenco.

Una volta a settimana, un progetto rimasto inattivo e senza attività aperte può ricevere un’attività con un prossimo passo specifico, fino a un massimo di tre a settimana. Vedi [Progetti](projects.md).

Quando niente richiede il tuo intervento, la tua Machine si riposa e l’elenco resta vuoto. Durante un controllo, si riattiva e te lo segnala. Se un controllo non è riuscito o è in ritardo, la nota lo indica e mostra **Controlla ora**.

Le voci **Tutti**, **Lavoro** e **Personale** in cima alla barra laterale mostrano tutte le attività o solo quelle di un tipo. Il telefono e il computer mostrano la stessa selezione. Quando è attivo Lavoro o Personale, **Mostra tutto** torna alla visualizzazione completa. Un avviso sulla tua Machine, ad esempio un componente che continua a riavviarsi, non è né Lavoro né Personale e compare solo in Tutti.

La riga in cima all’elenco permette anche di passare direttamente all’altra visualizzazione: con **Solo personale**, tocca **Lavoro** o **Mostra tutto**.

La riga in cima all’elenco mostra il tuo ultimo riepilogo del mattino o della sera e cosa include, ad esempio **Riepilogo di ieri sera** · 12 completate, 3 aperte. Toccalo per rileggere il riepilogo, con **Copia** per incollarlo dove vuoi. Quando lo apri o tocchi la sua **×**, resta visibile su tutti i tuoi dispositivi fino al riepilogo successivo.

Se non hai un riepilogo recente, compare **Oggi finora**: cosa è stato completato oggi e cosa è ancora aperto, per Lavoro e Personale oppure solo per la visualizzazione selezionata.

Un’attività collegata a un progetto mostra il nome del progetto sotto il titolo. Toccalo per aprire il progetto. **Progetto** in **Dettagli** permette di modificarlo o rimuoverlo. Vedi [Le attività di un progetto](projects.md#a-project-s-to-dos).

**Area** in **Dettagli** sposta un’attività nell’altra area. Anche ciò che può leggere e inviare si sposta con essa. **Annulla** nella nota la riporta indietro.

Se un’attività ha bisogno dell’altra area per proseguire e tutti i messaggi da cui proviene si trovano lì, si sposta da sola e continua. Altrimenti mostra **Sposta in Lavoro** e non si sposta finché non la tocchi. Un’attività che hai aggiunto senza scegliere Lavoro o Personale si sposta da sola nell’area giusta quando la individua. Fino ad allora non è indicata come Lavoro o Personale e resta privata.

Un’attività può sempre leggere i messaggi da cui proviene. Se ha bisogno di altri messaggi dell’altra area, te lo chiede con **Usa questa email per questa attività**. Una casella di lavoro che hai etichettato come Personale viene considerata Personale. Le email di altre tue aziende finiscono nelle attività di quell’azienda. Un’attività sulla tua vita personale, ad esempio un familiare che scrive al tuo indirizzo di lavoro, è Personale fin dall’inizio.

Il lavoro che ti arriva su un account personale, ad esempio un cliente su WhatsApp, un ordine nella tua casella personale o una [promessa](promises.md) sul lavoro, è Lavoro fin dall’inizio.

Un’attività che hai spostato o assegnato tu resta sempre dove l’hai messa. Lavoro o Personale determina dove compare un’attività e con chi è condivisa, mai dove riceve la risposta: la risposta va sempre nella conversazione di origine, anche dopo uno spostamento, a meno che tu non scelga un altro modo.

Un’attività Personale di questo tipo risponde comunque dall’indirizzo di lavoro a cui è arrivata l’email e non compare mai in un Fleet di lavoro o nel Graph del team.

Se hai almeno due attività in attesa, **Scorri** nell’intestazione di Per te le mostra una alla volta, nell’ordine dell’elenco, con ogni bozza completa e le opzioni **Invia** o **Fallo**, **Chiedi modifiche**, **Posticipa** e **Salta**. Sul computer, Invio invia ciò che è sullo schermo, `S` posticipa, `→` salta e Esc interrompe. Nell’intestazione trovi una stima del tempo necessario al tuo ritmo, ad esempio «circa 2 min».

Alla fine, un riepilogo indica cosa è stato inviato o chiuso e cosa è ancora in preparazione.

Un’attività che ti fa una domanda non viene inclusa: serve una tua risposta, non un tocco.

## Controlla ora

La tua Machine legge ogni fonte ogni pochi minuti, giorno e notte. Controlla i messaggi in arrivo quando ne sono in attesa 40 oppure quando il messaggio più vecchio di una persona è in attesa da 15 minuti. Newsletter, notifiche e ricevute vengono incluse nel controllo successivo, entro un’ora.

Di notte, da 00:00 a 06:30, i controlli si fermano: i nuovi messaggi vengono comunque letti e conservati, poi controllati insieme alle 06:30, così le attività sono pronte prima del riepilogo del mattino. In Connessioni, la voce Controlli indica «In pausa per la notte, riprenderanno alle 06:30». Se di notte fai clic, scrivi o scorri nell’app, scrivi in chat o tocchi un’attività, i controlli riprendono normalmente finché non ti assenti per un’ora. **Controlla ora** avvia sempre un controllo immediato.

**Controlla ora** legge subito tutte le fonti. Se non hai attività aperte, tocca la riga della tua Machine per visualizzarla con **Dettagli**, che apre Controlli in Connessioni. Se hai attività aperte, sul computer trovi il comando in cima. Una breve nota compare solo durante un controllo o se un controllo non è riuscito o è in ritardo. Puoi anche chiedere in chat.

LinkedIn, X e Salesflare seguono i propri tempi.

## Ultimo controllo

Dopo un controllo che ha letto nuovi messaggi, sopra le attività compare una riga con quello che ha trovato in ogni fonte letta, ad esempio «Controllati 13 messaggi alle 16:11 · niente attività nuove» oppure «· 2 nuove attività». La riga riguarda solo quel controllo: le attività già presenti nell’elenco restano invariate. Se una nuova attività è in attesa del momento giusto, ad esempio del riepilogo del mattino, la riga indica fino a quando: «1 attività in attesa fino a domani alle 08:30».

Tocca la riga per vedere ogni conversazione email, chat e notifica, con l’icona della relativa fonte: chi ha scritto, l’oggetto o le prime parole e la nuova attività oppure il motivo per cui non serviva fare nulla, ad esempio «In copia, risponde un collega» o «Riunione già fissata per giovedì». Una conversazione non mostra il motivo se il controllo ne ha fornito uno vago. Tocca un elemento per leggerlo e vedere cosa è stato detto nel contesto.

Vengono mostrati i primi 10 elementi. Tocca sotto per vedere gli altri. Il numero dopo un nome, come (3), indica quanti nuovi messaggi ha quella chat. Su Android, una notifica relativa a un messaggio già nell’elenco viene mostrata una sola volta. La riga resta visibile per 12 ore dopo il controllo.

Viene conteggiata solo la posta che hai ricevuto. Le tue risposte vengono lette per capire il contesto e le promesse, ma non sono nuova posta. Le email inviate dalla tua Machine, come il riepilogo del mattino o un avviso di correzione, non vengono mai lette né elencate. Le email relative alla fatturazione, alla prova o a un invito vengono lette normalmente.

## I pulsanti

Un’attività mostra il prossimo passaggio, ad esempio **Fallo** o **Rivedi e invia**, con **Posticipa** accanto. Vedi [Fallo](do-it.md) e [Posticipa](snooze.md).

**Chiedi modifiche** ti permette di indicare cosa cambiare: come svolgere l’attività oppure, quando una bozza è pronta, cosa modificare al suo interno. Se lasci il testo a metà, lo ritrovi al tuo ritorno; **Annulla** lo elimina.

**Segna come completata** indica che l’attività è stata gestita. Sul computer compare insieme agli altri pulsanti quando c’è spazio su una riga. Sul telefono è visibile su un’attività pronta senza bozza o su una che ti fa una domanda; altrimenti si trova in cima al menu **…**. L’attività lascia subito l’elenco e nel messaggio compare **Annulla**. Scorri il messaggio per eliminarlo o trascinalo fuori con il mouse per chiuderlo prima. La modifica resta.

Hai gestito l’attività altrove, ad esempio rispondendo in Gmail o Slack o partecipando a una riunione? Per un giorno dopo aver toccato **Segna come completata**, la tua Machine collega all’attività ciò che hai fatto altrove: le tue email o i tuoi messaggi in chat ai partecipanti oppure una riunione a cui hai partecipato con loro, sugli account dell’area Lavoro o Personale dell’attività. Non viene mostrato nell’attività. Fa parte dell’[esportazione delle tue informazioni](knowledge-export.md). **Annulla** o **Riapri** lo rimuove.

Per completare l’attività in un altro modo, scrivilo nella sua **Chat**. La risposta indica solo cosa è cambiato, ad esempio un posticipo e fino a quando. Se non è stato possibile modificare qualcosa, come una scadenza, te lo dice.

Nel menu **…**:

- **Passa…**: assegnala a un collega, a [Claude Code o Codex](hand-to-agent.md) oppure [chiedi a qualcuno di esaminarla](ask-to-review.md).
- **Ripeti…**: l’attività [si ripresenta a intervalli regolari](recurring.md).
- **Non serve**: l’attività scompare. Puoi anche indicare il motivo: **Non pertinente**, **Fatti sbagliati** o **Già gestito**. La tua Machine ne tiene conto.

Tocca il titolo o **Nome** in **Dettagli** per rinominarla, oppure chiedilo nella chat, ad esempio «Rinominala …». Il titolo che scegli resta.

**Riapri** rimette nell’elenco un’attività chiusa. L’attività ricompare anche da sola quando succede qualcosa di nuovo, ad esempio se ricevi un nuovo messaggio da quella persona, ma non quando rispondi tu. In quel caso indica quando è ricomparsa e viene ordinata come nuova. La chat riprende da dove si era interrotta, anche dopo settimane.

Una bolletta che devi pagare tu, da qualsiasi paese, diventa un’attività con l’importo, la scadenza e i dati di pagamento riportati sulla bolletta. Le bollette pagate automaticamente, ad esempio con addebito diretto o una carta salvata, non diventano attività. Quando un’email successiva conferma il pagamento, ad esempio il mittente che dice di averlo ricevuto, l’attività si chiude da sola. **Annulla** la ripristina per un giorno.

Un’attività che serve solo fino a un momento preciso, ad esempio una conferma prima di una riunione, si chiude da sola dopo quell’ora. Passa in **Fatte / scartate** con la dicitura «Non serve più». **Annulla** la ripristina per un giorno.

Prima che un messaggio o un passaggio di consegne per qualcun altro risulti pronto, la tua Machine controlla le chat recenti con le persone coinvolte, comprese le chat di gruppo, e aspetta che Slack le legga. Se un messaggio successivo mostra che l’attività è già stata completata, ad esempio perché hanno ricevuto la richiesta e hanno risposto di sì, l’attività si chiude da sola. **Annulla** la ripristina per un giorno.

Se qualcuno scrive nella stessa conversazione dopo la creazione della bozza, **Invia** la blocca: «Non inviato: nuovo messaggio nella conversazione». L’attività mostra il messaggio con **Leggila** e **Rifai per questo messaggio**. Tocca di nuovo **Invia** per inviare la bozza così com’è.

Quando un messaggio più recente modifica i piani, ad esempio una festa spostata in un altro locale o una prenotazione annullata, The Machine aggiorna le attività. Quelle ancora necessarie seguono i nuovi piani. Quelle che non richiedono più alcuna azione passano in **Fatte / scartate** con la dicitura «Non serve», la chat indica «Aggiornamento:» e il motivo, e **Annulla** le ripristina per un giorno.

Nelle prime attività compare un breve suggerimento sulle azioni principali: **Chiedi modifiche** e **Non serve**. Ti ricorda anche che non viene inviato nulla finché non tocchi **Invia**. Il suggerimento scompare definitivamente quando usi il relativo pulsante o tocchi ×.

Il primo giorno, in cima ad Attività trovi un saluto e il nome della persona che aspetta da più tempo una tua risposta. La risposta viene preparata per prima, così è pronta al tuo arrivo.

Ogni attività inizia con il titolo. La riga sottostante indica a chi si riferisce, l’organizzazione se pertinente (non solo perché qualcuno ci lavora), il progetto, Lavoro o Personale e quando è arrivata. Tocca un nome per aprire la relativa pagina nel Graph.

Se il Graph contiene la foto o il logo di una persona o di un’organizzazione, viene mostrato; altrimenti vengono mostrate le iniziali. Se un logo non si legge bene in piccolo, ad esempio perché è bianco su sfondo trasparente o è un marchio orizzontale, viene mostrata anche l’iniziale.

A volte una nota discreta segnala cosa non si sa, ad esempio «Ultimo contatto 12 giorni fa via email; nessuna novità da allora». Compare quando l’ultimo contatto con quella persona è vecchio o senza risposta e indica i canali non collegati, come WhatsApp. La tua Machine dice quello che non sa invece di fare supposizioni.

Se viene indicato un canale non collegato, tocca **Connetti** accanto al suo nome per aprire la relativa connessione.

Il titolo descrive cosa va fatto e cambia solo se cambia l’attività. Un’attività completata mantiene il suo titolo e mostra sotto come si è conclusa, ad esempio «Fatto: Sam l’ha firmato martedì».

Sopra la bozza, una riga in grigio indica il messaggio da cui proviene e mostra il logo del servizio. Tocca la riga per leggere la conversazione. La bozza mostra il logo del servizio a cui verrà inviata, così vedi subito se si tratta di una risposta su Slack o di un’email.

Se la bozza si basa su un contributo ricevuto altrove, ad esempio il suggerimento di un collega su Slack, una riga lo indica, ad esempio «Suggerimento di Sam in #ops». Tocca la riga per leggere il messaggio. Quando la bozza viene sostituita da un aggiornamento, il messaggio non viene più allegato.

Una chat (Slack, WhatsApp, Telegram, Intercom…) viene mostrata come un’unica conversazione, dalla più vecchia alla più recente: i messaggi precedenti a quello a cui si riferisce l’attività e le risposte successive. In WhatsApp, Telegram o Signal, i tuoi messaggi sono a destra, come nell’app. Il messaggio dell’attività è contrassegnato con «Questa attività» e si apre già in vista. **Mostra messaggi precedenti** aggiunge i messaggi più vecchi. In un’email, il resto della conversazione è raccolto in sezioni chiuse sopra e sotto il messaggio.

Da una ricerca, dal Graph, dalle risposte di Ask o dall’ultimo controllo, i messaggi si aprono allo stesso modo e sono contrassegnati con «Questo messaggio» o «Nuovi messaggi».

**Apri in Gmail** apre l’email nell’account Gmail a cui è arrivata. Su Android, se hai l’app Gmail, l’email si apre lì.

**Dettagli** di un’email mostra solo le informazioni non visibili nell’intestazione, come gli indirizzi completi in Cc, Bcc o un indirizzo di risposta diverso. Se non c’è altro da mostrare, non compare nulla.

Una risposta in un thread Slack mostra anche cosa è stato detto prima dell’inizio del thread. Il link dell’attività al messaggio originale lo apre anche qui, con **Apri in Slack** in fondo.

**Dettagli** mostra il nome, il progetto e l’area (tocca una voce per modificarla), la tua ultima nota e il risultato di un agente di programmazione. Tocca il titolo per aprire la chat. Un’attività completata resta compatta; il messaggio da cui proviene si trova in **Dettagli**.

Un’attività «In attesa di» contiene un link al tuo ultimo messaggio e a quello che aspetti: «Email a Pat · mar».

## Crea un’attività

**Nuova attività** (sotto **Cerca** sul computer, **+** sul telefono o `N`) aggiunge un’attività per qualsiasi cosa. Crearla non invia nulla. Se non selezioni **Lavoro** o **Personale**, l’attività viene assegnata all’area giusta in base a chi riguarda e all’argomento. La tua Machine trova anche l’email a cui si riferisce, incluse quelle meno recenti.

Se chiudi il modulo prima di aggiungere l’attività, il testo e le scelte restano disponibili la volta successiva; i file no. **Scarta** nel messaggio li rimuove.

- **Scadenza**: inserisci un giorno o un orario, ad esempio «domani», «ven prossimo», «3 nov», «14» o «tra 2 ore», anche nella tua lingua. L’icona del calendario mostra le opzioni rapide e **Scegli una data**.
- **Si ripete**: l’attività si ripresenta a intervalli regolari. Vedi [Attività ricorrenti](recurring.md).
- **Persona**: collega le persone o le aziende a cui si riferisce, fino a un massimo di 5.
- Icona del messaggio: allega il messaggio a cui si riferisce, ad esempio un’email, un messaggio Slack, Teams, WhatsApp, Telegram o qualsiasi altro messaggio disponibile nella tua Machine. Cerca per testo o mittente. Ogni risultato mostra la fonte, il mittente e la data.
- **File**: tocca la graffetta, incolla uno screenshot o trascina i file nel modulo. Sul telefono, tocca la fotocamera accanto per scattare una foto. Puoi aggiungere fino a 5 file, come nella chat (vedi [Aggiungere file](card-chat.md#add-files)). Tocca × per rimuovere un file.

I file restano associati all’attività e la tua Machine li legge quando ci lavora. Bastano i file: la tua Machine ricava i dettagli dell’attività da un PDF o da un file di testo. Una foto viene mostrata come immagine piccola; toccala per vederla a grandezza naturale.
