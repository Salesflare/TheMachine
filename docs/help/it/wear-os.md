---
title: App per Wear OS
area: getting-started
summary: Aggiungi attività con la voce, ricevi risposte immediate, parla con The Machine, registra note delle riunioni e ascolta tutto il giorno (in via sperimentale) dal tuo orologio Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 6d163c2abb6684f1
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già attivo sul tuo telefono Android associato, senza bisogno di associare o accedere all’orologio separatamente.

L’orologio non memorizza mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dall’orologio all’app sul telefono tramite Wearable Data Layer di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sull’orologio Wear OS e installa The Machine dalla sezione App sul telefono.
3. Le tue attività vengono trasferite automaticamente dal telefono, senza dover aprire l’app sul telefono. Finché non arrivano le prime attività, sull’orologio compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività**, la complicazione **Attività** sul quadrante e il riquadro **The Machine** (la piccola Machine, qui sotto).

## Aggiungere un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dell’orologio e ha un riquadro dedicato. Premilo e dì cosa c’è da fare: l’orologio ti ascolta subito e, quando smetti di parlare, la tua Machine aggiunge un’attività, come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per alcuni minuti, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per digitare, premi **Tastiera**. La prima volta, l’orologio chiede di usare il microfono.

Se il telefono non è nelle vicinanze, l’orologio conserva l’attività e la invia alla tua Machine quando il telefono è di nuovo disponibile.

## Risposte immediate

Imposta The Machine come assistente digitale da attivare tenendo premuto il pulsante dell’orologio, poi tienilo premuto e fai una domanda. Alcune domande comuni ricevono risposta in circa un secondo, usando le attività e le riunioni già presenti sull’orologio, senza chiamare l’IA:

- «Cosa c’è nella mia lista?»: quante attività ci sono in **Per te** e le prime tre.
- «Qual è la prossima?»: la prima attività in **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o già scadute.
- «Quando ho la prossima riunione?»: la prossima riunione nelle 24 ore successive e a che ora.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, come fa **Aggiungi un’attività**.

L’orologio riconosce queste domande nella lingua impostata. Tocca un’attività nella risposta per aprirla oppure **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**, quindi ripetila lì. Se pronunci queste stesse domande usando **Aggiungi un’attività**, ricevi una risposta invece di aggiungere un’attività.

## Parlare in diretta dal polso

Tocca **Parla** nella schermata principale o il riquadro **Parla**, oppure fai un’altra domanda all’assistente che si attiva tenendo premuto il pulsante, per avviare la conversazione completa con Talk nella barra laterale. Passa in rassegna **Per te** un’attività alla volta, legge e modifica le bozze, posticipa le attività, le segna come completate, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta i comandi «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, Talk aspetta che tocchi **Parla**.

Apri un’attività sull’orologio e tocca **Parla** per parlarne soltanto (fino a 10 minuti; Talk nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se sono collegati, gli auricolari Bluetooth. Viene trasmesso tramite il telefono Android associato. Puoi interrompere parlando. Il microfono dell’orologio è attivo solo quando la conversazione è **Dal vivo** e l’audio non è disattivato. L’audio non viene mai salvato. Un’attività in corso mantiene Talk attivo a schermo spento; per terminare, saluta.

Se il collegamento al telefono si interrompe per qualche istante, sull’orologio compare **Riconnessione…** e la stessa conversazione riprende. Se Talk è già aperto sul computer, l’orologio propone **Termina e continua qui**.

L’invio con la voce segue le stesse regole della tua Machine: l’intera bozza viene letta ad alta voce (destinatari, Cc, Bcc, oggetto, file e testo), l’invio avviene solo dopo un sì chiaro, **Annulla** mostra un conto alla rovescia sullo schermo dell’orologio e con la voce, e le bozze troppo lunghe aspettano che tu usi lo schermo del telefono o del computer.

L’orologio non mostra le bozze e non le segna come lette. Puoi leggere le bozze sul telefono o sul computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**: il numero è lo stesso che vedi in **Per te** nell’app. Tocca la complicazione per aprire l’app sull’orologio. Il riquadro **Attività** mostra i titoli delle prime 3 attività; nell’app sull’orologio trovi tutte le attività di **Per te**, nello stesso ordine dell’app. Le richieste della tua Fleet e le attività oltre le prime 100 restano sul telefono; in fondo alla lista trovi il numero di quelle rimanenti.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («Scade domani», «Scade gio»), poi tocca **Parla**, **Segna come completata** o **Posticipa**. Sull’orologio non c’è un pulsante Invia diretto: puoi inviare solo dopo aver riletto e confermato con Talk, oppure dal telefono o dal computer.

Per risparmiare batteria, l’orologio non controlla mai gli aggiornamenti a intervalli regolari. Il telefono invia le attività aggiornate quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti se un orologio è associato, anche quando l’app sul telefono è chiusa. Se apri l’app, il riquadro o la complicazione quando le attività risalgono a più di 15 minuti prima, l’orologio chiede al telefono di aggiornarle.

## La piccola Machine

Aggiungi il riquadro **The Machine** per vedere il robot della tua Machine al polso. Il suo volto a LED mostra cosa succede: è tranquillo con il conteggio delle attività che richiedono il tuo intervento, indaffarato mentre prepara le attività su cui hai premuto **Fallo**, contento quando è tutto fatto, addormentato se sul telefono hai effettuato la disconnessione o se il telefono non ha ancora risposto. Toccalo per aprire l’app sull’orologio.

Se si addormenta perché il telefono non ha risposto, riprova automaticamente e si risveglia quando il telefono risponde. Non devi aprire l’app.

Sugli altri quadranti, la nostra complicazione si chiama **Attività**: mostra quante attività richiedono il tuo intervento e funziona su qualsiasi quadrante.

### Quadrante The Machine

Con Wear OS 6, l’app sull’orologio include un quadrante dedicato. Compare nell’elenco dei quadranti quando installi l’app, ma il quadrante in uso non cambia finché non lo scegli. Per usarlo, premi **Usa il quadrante The Machine** in fondo all’app sull’orologio oppure tieni premuto il quadrante e scegli **The Machine**. Wear OS chiede una volta se l’app può cambiare il quadrante. Se hai risposto di no, selezionalo dall’elenco.

Il pulsante compare solo finché non hai scelto questo quadrante.

Il quadrante mostra ora e data, la piccola Machine al centro con un indicatore delle attività che richiedono il tuo intervento e il livello della batteria in basso. The Machine fa parte del quadrante, non è una complicazione che puoi sostituire. Toccalo per aprire l’app sull’orologio. The Machine saluta quando alzi il polso, si dà da fare mentre prepara le attività e festeggia quando è tutto fatto, poi si riposa dopo circa 15 secondi per risparmiare batteria.

Puoi scegliere cosa mostrare nei due anelli laterali: all’inizio mostrano il meteo (o i passi se il meteo non è disponibile) e la frequenza cardiaca. Tieni premuto il quadrante e premi **Personalizza** per modificarli. Tocca un anello per aprire la relativa app; quello della frequenza cardiaca apre l’app dedicata dell’orologio.

Quando lo schermo è sempre attivo, il quadrante diventa grigio e si attenua: niente luce, colori o animazioni. La piccola Machine mantiene lo stato in cui si trova: tranquilla con il conteggio, intenta a ragionare, festante o addormentata. Ora, batteria, anelli e conteggio delle attività continuano ad aggiornarsi.

## Registrare note delle riunioni

Tocca **Registra riunione** sull’orologio (o nel riquadro **Parla**). Sullo schermo compare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, l’orologio mostra un timer in tempo reale, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività sul quadrante. Puoi registrare fino a 2 ore. **Metti in pausa** disattiva il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

Se durante la registrazione l’orologio esaurisce la batteria, si riavvia o si aggiorna, le note includono quanto registrato fino a quel momento (fino agli ultimi 30 secondi), una volta che l’orologio è di nuovo acceso e vicino al telefono. Apri The Machine sull’orologio per inviarle subito.

L’audio viene trasmesso al telefono in clip di 30 secondi. La tua Machine lo trascrive come descritto in [Inserimento vocale](voice-input.md), lo associa alla riunione di calendario con cui coincide e crea note della riunione e attività di follow-up. Se ci sono più riunioni in contemporanea, ha la precedenza quella con altre persone rispetto a quella a cui partecipi da solo. Ha la precedenza anche una riunione con un link Zoom, Meet o Teams rispetto a una senza. Se non c’è una riunione chiaramente identificabile, le note vengono salvate come personali.

Quando le note sono pronte, sul telefono e sull’orologio compare **Note pronte**. Un’attività, **Note dalla registrazione delle 14:02** (o **Note da** seguito dal nome della riunione), contiene il riepilogo completo. Tocca **Leggere le note** per aprirle. Un passaggio successivo a cui nessun altro sta lavorando viene assegnato a te.

L’audio viene eliminato dall’orologio e dal telefono non appena la tua Machine conferma di aver ricevuto ogni clip. Non viene inviato a terze parti, ad eccezione del provider IA configurato per la tua Machine.

## Ascoltare tutto il giorno

È una funzione sperimentale, disattivata finché non la attivi con `"wear_listen_all_day": true` nelle `config.json` della tua Machine. Non è disponibile altrove. Dopo averla attivata, nella schermata principale dell’orologio compare **Ascolta tutto il giorno**.

Mentre l’ascolto è attivo, **Ascolto tutto il giorno** è la prima voce nella schermata principale e mostra un punto rosso; sul quadrante compare l’icona di attività in corso. Tocca una volta per mettere in pausa e disattivare il microfono. **Interrompi ascolto** termina l’ascolto.

L’orologio conserva solo le voci: suoni con il tono di una persona che parla, un tono che varia come quello della voce. Ogni segmento di parlato, che termina dopo un minuto di silenzio o dopo 10 minuti, viene inviato alla tua Machine. Se il segmento cade durante una riunione di calendario, viene aggiunto alle note della riunione.

Il resto viene conservato senza avvisi come conversazioni: i segmenti separati da pochi minuti o meno vengono uniti in un’unica conversazione, con una trascrizione e un insieme di note. Contribuiscono alla ricerca, al tuo Graph e alla memoria, come le altre fonti, ma non creano un’attività «Note dalla registrazione». Solo un vero follow-up diventa un’attività, per esempio una promessa che hai fatto o una richiesta che hai ricevuto, con la conversazione come fonte.

Il silenzio, i rumori come fruscii, passi o traffico, i ronzii costanti come quelli di un ventilatore o di un frigorifero e i suoni brevi non lasciano mai l’orologio. Lo stesso vale per un segmento con pochissima voce o per la musica con poche pause, come gran parte della musica pop. Il parlato proveniente da una TV o accompagnato da musica di sottofondo a basso volume viene conservato; il parlato sopra una musica quasi altrettanto forte potrebbe non esserlo. L’audio di ogni segmento viene eliminato dall’orologio e dal telefono una volta ricevuto dalla tua Machine.

Dopo un aggiornamento dell’app, il riavvio dell’orologio o un arresto per liberare memoria, Android non consente a un’app di riattivare il microfono automaticamente. Sul quadrante e nelle notifiche compare **Ascolto interrotto dopo un aggiornamento** (o dopo un riavvio). Tocca una volta per riprendere l’ascolto. Se l’hai messo in pausa o l’hai interrotto, resta così e non compare alcun messaggio.

Tenere il microfono acceso consuma batteria, quindi quando c’è silenzio l’orologio campiona l’audio: ascolta per mezzo secondo ogni 5 secondi, con il microfono spento e l’orologio inattivo negli intervalli. Non appena rileva qualcosa che potrebbe essere una voce, il microfono resta acceso fino alla fine del segmento. Di solito i primi 2 o 3 secondi di una conversazione non vengono registrati, a volte fino a circa 5 secondi. In ogni caso, le frasi brevi non venivano conservate.

Il microfono si disattiva anche automaticamente quando l’orologio non è al polso, in modalità Sonno o in modalità Cinema. Nella schermata principale compare **Fuori dal polso: microfono spento** o **Modalità Sonno: microfono spento**. L’ascolto riprende automaticamente quando rimetti l’orologio al polso. Non tutti gli orologi comunicano alle app quando vengono tolti.

Per ridurre il costo dell’invio, con l’app aggiornata sul telefono l’orologio comprime l’audio a circa un decimo delle dimensioni originali e lo invia in blocchi ogni pochi minuti, invece che ogni 30 secondi. Se è in carica, lo invia subito. Le note arrivano quindi qualche minuto dopo.

Un secondo esperimento, `"listen_richer_notes": true`, arricchisce le note. Un segmento viene associato solo a una riunione a cui parteciperai: mai a una riunione che hai rifiutato, a quella di un collega su un calendario condiviso a cui non partecipi o a un blocco di concentrazione. Se la riunione ha una sua trascrizione, da Google Meet, Zoom o un’altra app per riunioni, le note vengono create usando quella trascrizione, al termine della riunione.

Se attivi questa funzione, una conversazione al di fuori di una riunione riceve un titolo breve che descrive l’argomento, anziché «Conversazione».

Un terzo esperimento, `"listen_voice_labels": true`, identifica chi ha detto cosa. La tua Machine distingue autonomamente le voci: i tuoi interventi appaiono come «Tu», quelli degli altri come «Interlocutore 2», «Interlocutore 3» e così via. Nelle note, ogni promessa viene attribuita alla persona che l’ha fatta. Se gli invitati alla riunione o un nome pronunciato ad alta voce consentono di identificare una persona, nelle note viene usato il suo nome.

La tua Machine impara a riconoscere la tua voce solo quando usi l’inserimento vocale: devi prima usarlo per circa un minuto in totale. Ciò che impara resta sulla tua Machine. Da **Impostazioni**, **Generale**, **La tua voce**, **Elimina** puoi cancellarlo. Le altre voci vengono conservate solo durante l’elaborazione di un segmento, mai salvate. Per questa funzione l’audio non lascia la tua Machine. Le etichette possono essere imprecise, soprattutto per gli interventi brevi.

Sotto **Interrompi ascolto**, dopo 15 minuti l’orologio mostra il consumo della batteria all’ora, poi il livello della batteria all’inizio dell’ascolto e quello attuale. Il tempo trascorso in carica non viene conteggiato: il calcolo riparte da zero quando togli l’orologio dalla carica. Dopo aver interrotto l’ascolto, l’ultimo dato resta visibile. Avvisa chi ti sta intorno quando l’ascolto è attivo.

## Quando il telefono non è disponibile

Se il telefono non è nelle vicinanze, sull’orologio compare **Telefono non connesso**. **Parla** dal vivo richiede il telefono e non si avvia finché non si riconnette. Le azioni come **Aggiungi un’attività**, **Segna come completata**, **Posticipa** e le clip registrate delle riunioni restano in coda sull’orologio, al sicuro, e vengono inviate automaticamente quando il telefono si riconnette. Se non è possibile raggiungere la tua Machine, restano in coda e riprovano.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. **Registra riunione** la mostra con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine a cui il telefono era collegato quando l’hai creato. Se ora sul telefono hai effettuato l’accesso a un’altra Machine, l’orologio elimina gli elementi in attesa e ti avvisa, anziché inviarli alla nuova Machine.
