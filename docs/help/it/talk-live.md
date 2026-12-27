---
title: Parla dal vivo
area: cards
summary: Una conversazione vocale con The Machine su un’attività, con la voce di OpenAI. Funziona nella chat dell’attività e invia una bozza solo dopo che hai detto di sì.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: a190d5f07f092db7
---
## Avvia una conversazione

Nella chat di un’attività, tocca l’onda accanto al microfono e, se richiesto, consenti l’accesso al microfono. Quando la barra mostra **Dal vivo**, parla come in una chiamata. The Machine risponde a voce. Parlale sopra per interromperla.

Conosce questa attività: i suoi messaggi, la bozza e la chat, e può cercare anche le altre tue attività. Di’ «segna come fatta», «posticipala a domani alle 9» o «non serve» e lo farà. Di’ «no, non così» subito dopo per annullare. «Domani» significa domani, anche se è un fine settimana, e The Machine ti dice in che giorno ricompare l’attività. Gli orari seguono il fuso orario del tuo [Orario di lavoro](work-hours.md).

Ascolta nella lingua dell’app e nelle lingue indicate dal browser. Su una Machine ospitata, con la nuova voce, parla una sola lingua: quella impostata per **Input vocale** oppure, se non è impostata, quella dell’app. Chiedile di usarne un’altra e la cambierà. Colpi di tosse, rumori e altre lingue non ricevono risposta e non vengono inclusi nella trascrizione.

La barra contiene **Silenzia** e **Termina**. Se saluti, la conversazione termina da sola. Può durare fino a 10 minuti, con un conto alla rovescia nell’ultimo minuto. Avvia una nuova conversazione per continuare.

## Parla con tutte le tue attività

Tocca **Parla** nella barra laterale, oppure nel menu sul telefono. The Machine ti dice quante attività sono in attesa e passa in rassegna quelle in **Per te**, una alla volta, nell’ordine in cui compaiono nell’elenco. Ti avvisa quando un’attività contrassegnata come **In preparazione…** è pronta.

Parla ha una pagina dedicata: l’attività su cui stai lavorando è in alto, con la bozza e **Apri la chat**. Mentre la tua Machine lavora sull’attività, il robot la mostra in basso, con sotto ciò che sta facendo, per esempio «Scrive la bozza».

Chiedile di leggere una bozza, modificarla, posticiparla, segnarla come fatta o passare alla successiva. Quello che dici su un’attività viene aggiunto alla sua chat. Ti segnala le nuove attività durante una pausa. Di’ «aggiungi un’attività per…» per aggiungerne una senza perdere il punto in cui eri arrivato.

Quando si occupa di eliminare spam o newsletter, nomina ogni email in poche parole e ti chiede cosa fare. Rispondi come faresti con una persona: «tutto spam», «tieni la seconda» oppure «salta» per lasciarla com’è. Ti ripete le scelte e le salva solo dopo un sì chiaro, per esempio **Salva le scelte**. Prima di allora non cambia nulla.

Se un passaggio non si può fare a voce, per esempio **Keep** o **Cancel** per un abbonamento, un accesso o una bozza da copiare, ti dice che devi usare lo schermo e passa oltre. Puoi comunque segnare l’attività come fatta o posticiparla.

Chiedile di cercare una persona, un’organizzazione, un progetto, una riunione o una promessa e ti mostrerà il risultato. Può leggere cosa è stato scritto subito prima e dopo un messaggio, oppure elencare i messaggi indicando chi li ha inviati e quando. Può anche scartare, rinominare o riaprire le attività, comprese quelle in **Fatte / scartate**. Per qualsiasi altra richiesta, passa la domanda alla chat di una nuova attività e ti comunica la risposta.

Ricorda le conversazioni precedenti con te. Chiedile «cosa avevo deciso riguardo al ritiro aziendale?» e ti risponderà, indicando quando l’hai detto. Solo Parla nella barra laterale lo fa.

Nel frattempo puoi usare le altre pagine: la barra resta in basso e **Parla** ti riporta alla conversazione. Questa conversazione può durare fino a 30 minuti. Continua in background su computer e Android. Su iPhone si interrompe quando l’app non è più sullo schermo.

Se ricarichi o chiudi la pagina, la conversazione termina. Se è ancora aperta su un altro dispositivo, scegli **Chiudilo e inizia qui**.

## Sul tuo orologio

Su un orologio Wear OS associato, **Parla** nella schermata principale, il riquadro **Parla** o il pulsante dell’assistente dell’orologio tenuto premuto, dopo le sue [risposte immediate](wear-os.md#instant-answers), avvia la modalità Parla completa della barra laterale. Scorre le attività in **Per te** una alla volta, gestisce bozze, ricerche, conversazioni precedenti, «fallo» e «segnala un bug». Aprendo un’attività sull’orologio puoi anche scegliere **Parla** per parlare solo di quell’attività.

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se presenti, gli auricolari Bluetooth collegati. La sessione dal vivo si svolge nell’app del telefono associato. Se il telefono non è connesso, l’orologio mostra **Telefono non connesso** e non avvia la conversazione.

Parlare sull’orologio non equivale a visualizzare una bozza sullo schermo. Per leggerla, aprila sul telefono o sul computer.

Per l’invio valgono esattamente le stesse regole: le bozze vengono lette per intero, compresi tutti i campi Cc e Ccn, l’oggetto, gli allegati e il testo; serve un sì chiaro; **Annulla** mostra il conto alla rovescia sullo schermo dell’orologio e a voce; le bozze troppo lunghe richiedono l’uso dello schermo. L’orologio mostra **Dal vivo**, l’attività corrente, **Silenzia**, **Termina** e il conto alla rovescia dell’ultimo minuto. La conversazione continua a schermo spento e termina quando saluti. Scopri di più nell’articolo [App per smartwatch Wear OS](wear-os.md).

## Chiedi quello che ti serve e invia dopo aver detto sì

Chiedi qualcosa, per esempio «scrivi una risposta per dire che giovedì va bene», e The Machine lo invia alla chat dell’attività come se l’avessi digitato. La chat segue le sue solite regole.

La chat può anche cercare informazioni, per esempio gli orari di apertura di un negozio. Ti mostra che sta lavorando e nel frattempo puoi continuare a parlare. Quando la risposta è pronta, The Machine te la comunica e ti dice dove l’ha trovata.

Per inviare una bozza, dillo. The Machine la legge ad alta voce, indicando a chi è destinata, tutti i campi Cc e Ccn, l’oggetto, eventuali allegati e il testo, poi ti chiede, per esempio: «Invio questa risposta via email a Sam?». Puoi farlo anche con il telefono in tasca. Di’ un sì chiaro, per esempio «sì, inviala», e la bozza viene inviata.

- Invia esattamente la bozza che ha letto. Se ha tralasciato una persona, un campo Cc o Ccn, un allegato, un importo, un «non» o la destinazione di un link, non invia nulla e ti dice cosa è mancato. Se succede due volte, la bozza resta sullo schermo. Se la bozza cambia, la legge e ti chiede di nuovo.
- Se una bozza è troppo lunga da leggere ad alta voce, cioè supera i 4.000 caratteri o contiene più di 20 persone, resta sullo schermo. Una domanda a cui non rispondi entro 3 minuti scade.
- Se non dai un sì chiaro, non viene inviato nulla. Il sì deve rispondere alla domanda sull’invio: dire sì a «Vuoi che la rilegga?» non la invia.
- Se hai già visto o sentito una bozza, non viene letta di nuovo. Ti chiede solo, per esempio: «La invio a Pat?».
- Lo stesso vale per gli altri passaggi di un’attività: aggiungere eventi, invitare persone o modificare una issue di Linear. Parla ti dice cosa succederà e un solo sì può confermare più azioni.
- «Cosa ho inviato?» fa leggere il messaggio che è stato inviato.
- Alcune operazioni richiedono ancora lo schermo, per esempio accedere, inviare un modulo o passare il lavoro a un collega. Parla te lo dice prima e il pulsante si trova sulla scheda.
- Di’ «invia tutte quelle pronte» e ti dice i nomi di tutte in un’unica domanda. Un solo sì le invia tutte.
- Dopo un sì, Parla mostra **Annulla** con un conto alla rovescia. Toccalo oppure di’ «annulla» o «aspetta».
- Dopo l’invio, Parla dice «Inviato» e l’attività mostra **Inviato a** con il nome della persona e l’ora. Se l’invio non riesce, Parla ti spiega perché. Chiedi «è stato inviato?» in qualsiasi momento: controlla e non tira a indovinare.

Puoi anche toccare **Approva**.

Di’ «fallo» per avviare The Machine sull’attività, come con **Fallo**. Di’ «segnala un bug» per inviare una segnalazione, come con **Segnala un bug** nella sezione Aiuto.

## Scegli una voce

In **Impostazioni**, **Generale**, nella sezione **Input vocale**, scegli una **Voce** e tocca il pulsante di riproduzione per ascoltarla. **Cedar** è la voce predefinita. La voce Cove di ChatGPT non è disponibile.

## Una registrazione nella chat

Tutto quello che dici viene aggiunto alla chat dell’attività, sotto una riga **Conversazione dal vivo**, così puoi rileggerlo in seguito.

**Esercitati a voce** su un briefing di riunione, una versione preliminare disattivata per impostazione predefinita, è un’eccezione: fai pratica con una controparte simulata, senza conservare nulla e senza poter cercare o inviare ([Calendario](calendar.md)).

## Cosa serve

Su una Machine ospitata da noi, Parla dal vivo funziona con qualsiasi IA e include 60 minuti al mese.

- La prima volta, ti chiede se può inviare la tua voce a Microsoft Azure.
- **Impostazioni**, **Generale**, **Input vocale** mostra quanti minuti restano. Parla ti avvisa quando ne restano 10.
- I nuovi minuti arrivano il giorno 1. Fino ad allora puoi comunque usare il microfono in una chat.
- Se hai una chiave API OpenAI personale, una volta esauriti i minuti puoi continuare a usare la tua chiave. OpenAI addebita i costi al minuto e la barra te lo indica.

Sul tuo computer, la tua Machine deve avere una di queste opzioni:

- Un accesso a ChatGPT: incluso nei piani che lo prevedono.
- Una chiave API OpenAI: OpenAI addebita i costi al minuto e la barra te lo indica. Se hai entrambe le opzioni, la tua Machine usa la chiave.

**Impostazioni**, **Generale**, **Input vocale** indica se Parla dal vivo è disponibile. Se OpenAI non è configurato, l’icona a forma d’onda non compare. Dopo un riavvio o un nuovo accesso, potrebbero volerci uno o due minuti prima che ricompaia. L’audio passa direttamente dal browser a OpenAI oppure a Microsoft Azure per i minuti inclusi.

## Se non funziona

- **Il microfono è bloccato**: nelle impostazioni del browser, consenti l’accesso al microfono per questo sito.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo nelle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Impossibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi l’app e riprova.
- **Impossibile avviare Parla dal vivo**: controlla l’accesso a ChatGPT o la chiave OpenAI e riprova.
- **L’avvio di Parla ha richiesto troppo tempo** oppure l’IA sulla tua Machine **non risponde**: riprova tra un minuto.
- **Parla dal vivo ha perso la connessione**: riavvia la conversazione. Quello che hai detto resta nella chat.
- Se ti dice che non riesce a capire le tue parole, controlla il microfono oppure scrivi nella chat.
