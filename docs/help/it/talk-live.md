---
title: Parla dal vivo
area: cards
summary: Una conversazione vocale con The Machine su un’attività, con la voce di OpenAI. Si svolge nella chat dell’attività e invia una bozza solo dopo che hai dato il tuo consenso.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 0dc851a2fcac51b7
---
## Avvia una conversazione

Nella chat di un’attività, tocca l’onda accanto al microfono e, se richiesto, consenti l’accesso al microfono. Quando la barra mostra **Dal vivo**, parla come durante una chiamata. The Machine ti risponde a voce. Parlaci sopra per interromperla.

Conosce questa attività: i suoi messaggi, la bozza e la chat. Può anche cercare le tue altre attività. Di’ «segna come completata», «posticipala a domani alle 9» oppure «non serve» e lo farà. Di’ «no, non quello» subito dopo per annullare. «Domani» significa il giorno successivo, anche nel fine settimana, e The Machine ti dice in che giorno tornerà l’attività. Gli orari seguono il fuso orario del tuo [Orario di lavoro](work-hours.md).

Ascolta nella lingua dell’app e nelle lingue indicate dal browser. Su una Machine ospitata con la voce più recente, parla una sola lingua: quella impostata per Input vocale oppure, se non è impostata, quella dell’app. Chiedile di usare un’altra lingua e passerà a quella. Tosse, rumori e altre lingue non ricevono risposta e non vengono inclusi nella trascrizione.

La barra contiene **Silenzia** e **Termina**. Se saluti, la conversazione termina da sola. Può durare fino a 10 minuti; nell’ultimo minuto compare un conto alla rovescia. Avviane un’altra per continuare.

## Parla con tutte le tue attività

Tocca **Parla** nella barra laterale, oppure nel menu su un telefono. The Machine ti dice quante attività sono in attesa e passa in rassegna quelle in **Per te**, una alla volta, nell’ordine in cui compaiono nell’elenco. Ti avvisa quando è pronta un’attività contrassegnata con **In preparazione…**.

Parla ha una pagina dedicata: l’attività su cui sta lavorando compare in alto, con la bozza e **Apri la chat**. Mentre la tua Machine lavora all’attività, in basso compare il robot, con sotto l’indicazione di ciò che sta facendo, per esempio «Scrittura della bozza».

Chiedile di leggere una bozza, modificarla, posticiparla, segnarla come completata o passare alla successiva. Quello che dici su un’attività viene aggiunto alla sua chat. Quando c’è una pausa, ti segnala le nuove attività. Di’ «aggiungi un’attività per...» per aggiungerne una senza perdere il segno.

Quando si tratta di eliminare spam o newsletter, ti descrive ogni email in poche parole e ti chiede cosa fare. Rispondi come faresti con una persona: «tutto spam», «tieni la seconda» oppure «salta» per lasciarla com’è. Rilegge le tue scelte e le salva solo dopo un sì esplicito, per esempio toccando **Salva le scelte**. Prima di allora non cambia nulla.

Se un passaggio non si può completare a voce, per esempio Keep o Annulla per gli abbonamenti, un accesso o una bozza da copiare, ti dice che devi usare lo schermo e passa avanti. Puoi comunque segnare le attività come completate o posticiparle.

Chiedile di una persona, un’organizzazione, un progetto, una riunione o una promessa: cercherà l’informazione e te la mostrerà. Può leggere i messaggi subito prima e dopo un messaggio oppure elencarli indicando chi li ha inviati e quando. Può anche scartare, rinominare o riaprire le attività, comprese quelle in **Fatte / scartate**. Per qualsiasi altra cosa, inoltra la domanda alla chat di una nuova attività e ti comunica la risposta.

Ricorda le conversazioni precedenti. Chiedile «cosa avevo deciso per l’incontro fuori sede?» e ti risponderà, dicendoti anche quando l’hai detto. Solo Parla nella barra laterale può farlo.

Nel frattempo puoi usare le altre pagine: la barra resta in basso e **Parla** ti riporta alla conversazione. Questa conversazione può durare fino a 30 minuti. Continua in background su computer e Android. Su iPhone si interrompe quando l’app non è più sullo schermo.

Se ricarichi o chiudi la pagina, Parla termina. Se è ancora aperto su un altro dispositivo, scegli **Chiudilo e inizia qui**.

## Sul tuo orologio

Su un orologio Wear OS associato, **Parla** nella schermata principale, il riquadro **Parla** o il pulsante dell’assistente dell’orologio, tenuto premuto (dopo le [risposte immediate](wear-os.md#instant-answers)), avviano la versione completa di Parla della barra laterale. Questa passa in rassegna le attività in **Per te**, una alla volta, gestisce le bozze, le ricerche, le conversazioni precedenti, «fallo» e «segnala un bug». Aprendo un’attività sull’orologio, puoi anche scegliere **Parla** per parlare solo di quell’attività.

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se presenti, gli auricolari Bluetooth collegati. La sessione dal vivo si svolge nell’app sul telefono associato. Se il telefono non è connesso, sull’orologio appare **Telefono non connesso** e la sessione non si avvia.

Parlare dall’orologio non conta come visualizzare una bozza sullo schermo. Per leggerla, aprila sul telefono o sul computer.

L’invio segue le stesse regole: le bozze vengono lette per intero, con ogni destinatario Cc e Bcc, l’oggetto, gli allegati e il testo. Serve un sì esplicito, **Annulla** mostra un conto alla rovescia sullo schermo dell’orologio e a voce, e le bozze troppo lunghe aspettano sullo schermo. L’orologio mostra **Dal vivo**, l’attività corrente, **Silenzia**, **Termina** e il conto alla rovescia dell’ultimo minuto. La conversazione continua anche a schermo spento e termina quando saluti. Scopri di più nell’articolo [App per smartwatch Wear OS](wear-os.md).

## Chiedi e invia solo dopo un sì

Chiedi qualcosa, per esempio «scrivi una risposta dicendo che giovedì va bene», e The Machine lo inoltra alla chat dell’attività come se l’avessi digitato. La chat segue le sue regole abituali.

La chat può anche cercare informazioni, per esempio gli orari di apertura di un negozio. Ti mostra che sta lavorando e tu puoi continuare a parlare. Quando la risposta è pronta, The Machine te la comunica e ti dice dove ha trovato l’informazione.

Per inviare una bozza, dillo a voce. The Machine la legge (a chi è indirizzata, con ogni destinatario Cc e Bcc, l’oggetto, gli eventuali allegati e il testo) e ti chiede, per esempio: «Invio questa risposta a Sam via email?». Puoi farlo anche con il telefono in tasca. Di’ un sì esplicito, per esempio «sì, inviala», e la bozza verrà inviata.

- Invia esattamente la bozza che ha letto. Se tralascia una persona, un destinatario Cc o Bcc, un allegato, un importo, un «non» o la destinazione di un link, non invia nulla e ti dice cosa ha tralasciato. Se succede due volte, la bozza aspetta sullo schermo. Se la bozza cambia, la legge e ti chiede di nuovo.
- Le bozze troppo lunghe da leggere a voce (più di 4.000 caratteri o più di 20 persone) aspettano sullo schermo. Se non rispondi a una domanda entro 3 minuti, la richiesta scade.
- Se non dai un sì esplicito, non viene inviato nulla. Il sì deve rispondere alla domanda sull’invio, sull’evento o sul problema. Un sì a «Vuoi che lo rilegga?» non fa nulla.
- Una bozza che hai già visto o ascoltato non viene letta di nuovo. The Machine ti chiede solo, per esempio: «La invio a Pat?».
- Lo stesso vale per gli altri passaggi di un’attività: aggiungere eventi, invitare persone o modificare un problema di Linear. Parla ti dice cosa succederà e un solo sì può confermare più operazioni.
- «Cosa ho inviato?» fa rileggere il messaggio inviato.
- Per queste operazioni serve lo schermo: l’ultimo passaggio su un sito (invio di un modulo, prenotazione, pagamento, accettazione dei termini), un accesso o il passaggio di consegne a un collega. Parla te lo dice e il pulsante si trova sulla relativa scheda. Chiedi perché e te lo spiega.
- Gli eventi e i problemi possono essere gestiti a voce con la voce più recente. Un evento in un luogo con un proprio fuso orario aspetta sullo schermo. Per gli altri, gli orari sono espressi nel tuo fuso orario.
- Per un evento o un problema, pone un’unica domanda completa: cosa, quando, dove, nota e chi. Se te lo chiede con parole diverse, ripete la domanda una volta. Poi dice «Approva questo sullo schermo» e lo apre lì.
- Di’ «invia tutte quelle pronte» e indica tutti i destinatari in un’unica domanda. Un solo sì le invia tutte.
- Dopo un sì, Parla mostra **Annulla** con un conto alla rovescia. Toccalo oppure di’ «annulla» o «aspetta». Ti dice «Annullato» quando l’annullamento è confermato, oppure ti avvisa se è troppo tardi.
- Se la chiamata termina prima che Parla sappia se qualcosa è stato inviato, te lo dice. Puoi vedere l’esito nell’attività.
- Dopo l’invio, Parla dice «Inviato.» e nell’attività compare **Inviato a** con il nome del destinatario e l’ora. Se l’invio non riesce, Parla ti dice perché. Puoi chiedere «è stato inviato?» in qualsiasi momento: controlla e non tira a indovinare.

Puoi anche toccare **Approva**.

Di’ «fallo» per avviare The Machine sull’attività, come con **Fallo**. Di’ «segnala un bug» per inviare una segnalazione, come con **Segnala un bug** nella sezione Assistenza.

## Scegli una voce

In **Impostazioni**, **Generale**, sotto **Input vocale**, scegli una **Voce** e tocca il pulsante di riproduzione per ascoltarla. **Cedar** è la voce predefinita. La voce Cove di ChatGPT non è disponibile.

## Una registrazione nella chat

Tutto quello che dici viene aggiunto alla chat dell’attività, sotto la dicitura **Conversazione dal vivo**, così puoi rileggerlo in seguito.

## Cosa serve

Su una Machine ospitata da noi, Parla dal vivo funziona con qualsiasi IA e include 60 minuti al mese.

- La prima volta, ti chiede se l’audio può essere inviato a Microsoft Azure.
- In **Impostazioni**, **Generale**, **Input vocale** puoi vedere quanti minuti restano. Parla ti avvisa quando ne restano 10.
- I minuti si rinnovano il giorno 1. Fino ad allora puoi usare il microfono nella chat.
- Se usi una tua chiave API di OpenAI, una volta esauriti i minuti Parla continua a usare la tua chiave. OpenAI addebita il costo al minuto e la barra te lo indica.

Sul tuo computer, la tua Machine deve avere una di queste opzioni:

- Accesso a ChatGPT: incluso nei piani che lo prevedono.
- Una chiave API di OpenAI: OpenAI addebita il costo al minuto e la barra te lo indica. Se hai entrambe le opzioni, la tua Machine usa la chiave.

In **Impostazioni**, **Generale**, **Input vocale** puoi vedere se Parla dal vivo è pronto. Se OpenAI non è disponibile, l’icona a forma di onda non compare. Dopo un riavvio o un nuovo accesso, potrebbe volerci un minuto o due prima che ricompaia. L’audio passa direttamente dal browser a OpenAI oppure, per i minuti inclusi, a Microsoft Azure.

## Se non funziona

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo dalle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Impossibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudila e riprova.
- **Impossibile avviare Parla dal vivo**: controlla l’accesso a ChatGPT o la chiave OpenAI e riprova.
- **L’avvio di Parla ha richiesto troppo tempo** oppure l’IA sulla tua Machine **non risponde**: riprova tra un minuto.
- **Parla si è interrotto da solo**: il servizio vocale ha terminato la chiamata. Sentirai due brevi suoni e Parla ti dirà se c’è ancora qualcosa in fase di invio. Avviane un’altra per continuare.
- **Parla dal vivo ha perso la connessione**: avvialo di nuovo. Quello che hai detto resta nella chat.
- Se ti dice che non riesce a capire le tue parole, controlla il microfono oppure scrivi nella chat.
