---
title: Conversazione dal vivo
area: cards
summary: Una conversazione a voce con The Machine su un’attività, con la voce di OpenAI. Funziona nella chat dell’attività e invia una bozza solo dopo che hai dato il tuo consenso.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: f6249e74b461e3b2
---
## Inizia una conversazione

Nella chat di un’attività, tocca l’onda accanto al microfono e, se richiesto, consenti l’accesso al microfono. Quando la barra mostra **Dal vivo**, parla come durante una chiamata. The Machine risponde a voce. Puoi interromperla parlando sopra di lei.

Conosce questa attività: i suoi messaggi, la bozza e la chat. Può anche cercare informazioni sulle altre tue attività. Di’ «segna come completata», «posticipala a domani alle 9» oppure «non serve» e lo farà. Per annullare, di’ «no, non così» subito dopo. Gli orari seguono il fuso orario del tuo [Orario di lavoro](work-hours.md).

Ascolta nella lingua dell’app e nelle lingue indicate dal browser. Su una Machine ospitata con la nuova voce, parla una sola lingua, quella impostata in Input vocale o, in mancanza, quella dell’app. Chiedile di usarne un’altra e cambierà lingua. Tosse, rumori e parole in altre lingue non ricevono risposta e non vengono trascritti.

La barra mostra **Silenzia** e **Termina**. Se saluti, la conversazione termina da sola. Dura fino a 10 minuti e nell’ultimo minuto compare un conto alla rovescia. Per continuare, avviane un’altra.

## Parla con tutte le tue attività

Tocca **Parla** nella barra laterale, oppure nel menu su un telefono. The Machine ti dice quante attività sono in attesa e procede una alla volta con quelle in **Per te**, nell’ordine in cui compaiono nell’elenco. Ti avvisa quando è pronta un’attività contrassegnata come **In preparazione…**.

Parla ha una pagina dedicata: l’attività su cui sta lavorando compare in alto, insieme alla bozza e a **Apri la chat**. Mentre la tua Machine lavora sull’attività, il robot la mostra in basso, con una descrizione di quello che sta facendo, per esempio «Sta scrivendo la bozza».

Puoi chiederle di leggere una bozza, modificarla, posticiparla, segnarla come completata o passare alla successiva. Quello che dici su un’attività viene aggiunto alla sua chat. Quando c’è una pausa, ti segnala le nuove attività. Di’ «aggiungi un’attività per... » per aggiungerne una senza perdere il segno.

Quando riordini spam o newsletter, The Machine nomina ogni email in poche parole e ti chiede cosa fare. Rispondi come faresti con una persona: «tutto spam», «tieni la seconda» oppure «salta» per lasciarla dov’è. Ripete le tue scelte e le salva solo dopo un chiaro sì, per esempio quando tocchi **Salva le scelte**. Prima di allora, non cambia nulla.

Se un passaggio non si può completare a voce, per esempio Mantieni o Annulla per un abbonamento, l’accesso o una bozza da copiare, The Machine ti dice che serve lo schermo e passa oltre. Puoi comunque completare o posticipare l’attività.

Se chiedi informazioni su una persona, un’organizzazione, un progetto, una riunione o una promessa, le cerca e te le mostra. Può leggere i messaggi che precedono o seguono un altro messaggio, oppure elencare i messaggi in base a chi li ha inviati e quando. Può anche scartare, rinominare o riaprire attività, comprese quelle in **Fatte / scartate**. Per qualsiasi altra richiesta, passa la domanda alla chat di una nuova attività e ti comunica la risposta.

Ricorda le conversazioni precedenti. Chiedi «cosa avevo deciso sull’incontro fuori sede?» e ti dirà cosa avevi deciso e quando. Solo la funzione Parla nella barra laterale può farlo.

Nel frattempo puoi aprire altre pagine: la barra resta in basso e **Parla** ti riporta alla conversazione. Questa conversazione dura fino a 30 minuti. Su computer e Android continua in background. Su iPhone si interrompe quando l’app non è più in primo piano.

Ricaricando o chiudendo la pagina, la conversazione termina. Se è ancora aperta su un altro dispositivo, scegli **Chiudilo e inizia qui**.

## Sull’orologio

Su un orologio Wear OS associato, puoi avviare la funzione Parla completa della barra laterale toccando **Parla** nella schermata principale o nel riquadro **Parla**, oppure premendo a lungo il pulsante dell’assistente dell’orologio, dopo aver configurato le [risposte immediate](wear-os.md#instant-answers). Procede una alla volta con le attività in **Per te**, gestisce le bozze e le ricerche, ricorda le conversazioni precedenti e risponde a «fallo» e «segnala un bug». Aprendo un’attività sull’orologio, puoi anche scegliere **Parla** per parlare solo di quell’attività.

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se collegati, gli auricolari Bluetooth. La sessione dal vivo si svolge nell’app del telefono associato. Se il telefono non è connesso, l’orologio mostra **Telefono non connesso** e la sessione non parte.

Parlare sull’orologio non equivale a visualizzare una bozza sullo schermo. Per leggerla, aprila sul telefono o sul computer.

Per l’invio valgono le stesse regole: le bozze vengono lette per intero, inclusi tutti i destinatari in Cc e Ccn, l’oggetto, gli allegati e il testo. Serve un chiaro sì. Il conto alla rovescia di **Annulla** appare sullo schermo dell’orologio e funziona anche a voce. Le bozze troppo lunghe restano in attesa sullo schermo. L’orologio mostra **Dal vivo**, l’attività corrente, **Silenzia**, **Termina** e il conto alla rovescia dell’ultimo minuto. La conversazione continua anche a schermo spento e termina quando saluti. Scopri di più nell’[App per smartwatch Wear OS](wear-os.md).

## Chiedi quello che ti serve e invia con un sì

Chiedi qualcosa, per esempio «scrivi una risposta dicendo che giovedì va bene», e The Machine lo inoltra alla chat dell’attività come se l’avessi scritto tu. La chat segue le sue solite regole.

La chat può anche cercare informazioni, per esempio gli orari di apertura di un negozio. Ti mostra che sta lavorando e puoi continuare a parlare. Quando la risposta è pronta, The Machine te la comunica e ti dice dove l’ha trovata.

Per inviare una bozza, chiedilo. The Machine la legge ad alta voce, compresi i destinatari, tutti quelli in Cc e Ccn, l’oggetto, gli allegati e il testo, poi ti chiede, per esempio: «Invio questa risposta via email a Sam?». Puoi tenere il telefono in tasca. Di’ un sì chiaro, per esempio «sì, inviala», e la bozza verrà inviata.

- Invia esattamente la bozza che ha letto. Se ha tralasciato una persona, un destinatario in Cc o Ccn, un allegato, un importo, un «non» o la destinazione di un link, non invia nulla e ti dice cosa manca. Se succede due volte, la bozza resta in attesa sullo schermo. Se la bozza cambia, la legge e ti chiede di nuovo il consenso.
- Le bozze troppo lunghe da leggere ad alta voce, cioè oltre 4.000 caratteri o con più di 20 destinatari, restano in attesa sullo schermo. Se non rispondi a una domanda entro 3 minuti, scade.
- Senza un sì chiaro, non viene inviato nulla.
- Una bozza che hai già visto o ascoltato non viene letta di nuovo. The Machine ti chiede solo, per esempio: «La invio a Pat?».
- Lo stesso vale per gli altri passaggi di un’attività: aggiungere eventi, invitare persone o modificare una segnalazione Linear. Parla ti dice cosa succederà e un solo sì può autorizzare più operazioni.
- Chiedi «cosa ho inviato?» per ascoltare il messaggio inviato.
- Alcune operazioni richiedono ancora lo schermo, per esempio accedere, inviare un modulo o passare il lavoro a un collega. Parla te lo dice prima e mostra il pulsante sulla scheda.
- Di’ «invia tutte quelle pronte» e The Machine nominerà tutti i destinatari in un’unica domanda. Un sì le invia tutte.
- Dopo il sì, Parla mostra **Annulla** con un conto alla rovescia. Toccalo oppure di’ «annulla» o «aspetta».
- Dopo l’invio, Parla dice «Inviato» e nell’attività compare **Inviato a**, con il destinatario e l’ora. Se l’invio non riesce, Parla ti spiega perché. Puoi chiedere «è stato inviato?» in qualsiasi momento: verifica, non tira a indovinare.

Puoi anche toccare **Approva**.

Di’ «fallo» per avviare The Machine sull’attività, come con **Fallo**. Di’ «segnala un bug» per inviare una segnalazione, come con **Segnala un bug** nella sezione Aiuto.

## Scegli una voce

In **Impostazioni**, **Generale**, alla voce **Input vocale**, scegli una **Voce** e tocca il pulsante di riproduzione per ascoltarla. **Cedar** è la voce predefinita. La voce Cove di ChatGPT non è disponibile.

## Una registrazione nella chat

Tutto quello che dici viene aggiunto alla chat dell’attività, sotto la voce **Conversazione dal vivo**, per poterlo rileggere in seguito.

**Esercitati a voce** in un briefing di riunione, una funzione sperimentale disattivata per impostazione predefinita, è un’eccezione: simula l’altra persona, non salva nulla e non può cercare informazioni né inviare messaggi ([Calendario](calendar.md)).

## Requisiti

Su una Machine ospitata da noi, la conversazione dal vivo funziona con qualsiasi IA e include 60 minuti al mese.

- La prima volta, ti chiede se può inviare la tua voce a Microsoft Azure.
- **Impostazioni**, **Generale**, **Input vocale** mostra i minuti rimasti. Parla ti avvisa quando ne restano 10.
- I minuti si rinnovano il giorno 1. Fino ad allora, puoi comunque usare il microfono in una chat.
- Se hai una chiave API di OpenAI, una volta esauriti i minuti inclusi Parla continua a usare la tua chiave. OpenAI addebita il costo al minuto e la barra te lo segnala.

Sul tuo computer, la tua Machine ha bisogno di una di queste opzioni:

- Accesso a ChatGPT: incluso nei piani che lo prevedono.
- Una chiave API di OpenAI: OpenAI addebita il costo al minuto e la barra te lo segnala. Se hai entrambe le opzioni, la tua Machine usa la chiave.

**Impostazioni**, **Generale**, **Input vocale** indica se la conversazione dal vivo è pronta. Se OpenAI non è disponibile, l’icona dell’onda non compare. Dopo un riavvio o un nuovo accesso, potrebbero volerci uno o due minuti prima che ricompaia. L’audio passa direttamente dal browser a OpenAI oppure a Microsoft Azure per i minuti inclusi.

## Se non funziona

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo dalle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Impossibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi quell’app e riprova.
- **Impossibile avviare la conversazione dal vivo**: controlla il tuo accesso a ChatGPT o la chiave OpenAI e riprova.
- **L’avvio della conversazione ha richiesto troppo tempo** oppure l’IA sulla tua Machine **non risponde**: riprova tra un minuto.
- **La conversazione dal vivo ha perso la connessione**: avviala di nuovo. Quello che hai detto resta nella chat.
- Se dice che non riesce a capire le tue parole, controlla il microfono oppure scrivi nella chat.
