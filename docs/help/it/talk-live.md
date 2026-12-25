---
title: Parla dal vivo
area: cards
summary: Una conversazione a voce con The Machine su un’attività, con la voce di OpenAI. Si svolge nella chat dell’attività e invia una bozza solo dopo che hai detto di sì.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 2a4d5d30276a673f
---
## Avvia una conversazione

Nella chat di un’attività, tocca l’onda accanto al microfono e, se richiesto, consenti l’accesso al microfono. Quando la barra mostra **Dal vivo**, parla come in una chiamata. The Machine risponde a voce. Parlale sopra per interromperla.

Conosce questa attività: i suoi messaggi, la bozza e la chat. Può anche cercare le tue altre attività. Di’ «segna come fatto», «posticipala a domani alle 9» o «non serve» e lo farà. Di’ «no, non quello» subito dopo per annullare. Gli orari seguono il fuso orario delle tue [Orario di lavoro](work-hours.md).

Ascolta nella lingua dell’app e nelle lingue indicate dal browser. Su una Machine ospitata con la nuova voce, parla una sola lingua: quella impostata in Input vocale oppure, se non è impostata, quella dell’app. Chiedile di usarne un’altra e passerà a quella lingua. Tosse, rumori e altre lingue non ricevono risposta e non vengono inclusi nella trascrizione.

La barra contiene **Silenzia** e **Termina**. Saluta e la conversazione terminerà da sola. Può durare fino a 10 minuti; nell’ultimo minuto compare un conto alla rovescia. Per continuare, avvia una nuova conversazione.

## Parla con tutte le tue attività

Tocca **Parla** nella barra laterale (sul telefono, nel menu). The Machine ti dice quante attività sono in attesa e passa in rassegna quelle in **Per te**, una alla volta e nell’ordine in cui compaiono nell’elenco. Ti avvisa quando un’attività con stato **In preparazione…** è pronta.

Parla ha una pagina dedicata: in alto trovi l’attività su cui sta lavorando, con la bozza e **Apri la chat**. Mentre la tua Machine lavora a quell’attività, il robot la mostra in basso, con l’indicazione di cosa sta facendo, per esempio «Sta scrivendo la bozza».

Chiedile di leggere una bozza, modificarla, posticiparla, segnarla come completata o passare alla successiva. Quello che dici su un’attività viene aggiunto alla sua chat. Quando c’è una pausa, ti segnala le nuove attività. Di’ «aggiungi un’attività per…» per aggiungerne una senza perdere il punto in cui eri arrivato.

Quando riordini spam o newsletter, nomina ogni email in poche parole e ti chiede cosa fare. Rispondi come faresti con una persona: «tutto spam», «tieni la seconda» oppure «salta» per lasciarla com’è. Ripete le tue scelte e le salva solo dopo un sì esplicito, per esempio toccando **Salva le scelte**. Fino ad allora non cambia nulla.

Se un’azione non può essere completata a voce, per esempio Mantieni o Annulla per un abbonamento, l’accesso a un account o una bozza da copiare, ti dice che devi usare lo schermo e passa oltre. Puoi comunque contrassegnare un’attività come completata o posticiparla.

Chiedile di cercare una persona, un’organizzazione, un progetto, una riunione o una promessa e te li mostrerà. Può leggere i messaggi immediatamente precedenti e successivi oppure elencarli indicando chi li ha inviati e quando. Può anche scartare, rinominare o riaprire attività, comprese quelle in **Fatte / scartate**. Per qualsiasi altra cosa, passa la domanda alla chat di una nuova attività e ti comunica la risposta.

Ricorda le conversazioni precedenti. Chiedile «che cosa avevo deciso per l’incontro fuori sede?» e ti dirà cosa avevi deciso e quando. Solo la funzione Parla nella barra laterale lo consente.

Nel frattempo puoi usare le altre pagine: la barra resta in basso e **Parla** ti riporta alla conversazione. Questa conversazione può durare fino a 30 minuti. Su computer e Android continua in background. Su iPhone si interrompe quando l’app non è più sullo schermo.

Ricaricare o chiudere la pagina termina la conversazione. Se è ancora aperta su un altro dispositivo, scegli **Chiudilo e inizia qui**.

## Sul tuo orologio

Su un orologio Wear OS associato, **Parla** nella schermata principale, il riquadro **Parla** oppure il pulsante dell’assistente che si attiva tenendolo premuto (dopo le [risposte immediate](wear-os.md#instant-answers)) avviano la funzione Parla completa della barra laterale. La funzione passa in rassegna le attività in **Per te**, una alla volta, gestisce le bozze, le ricerche, le conversazioni precedenti, «fallo» e «segnala un bug». Aprendo un’attività sull’orologio, puoi anche scegliere **Parla** per parlare solo di quella.

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se collegati, gli auricolari Bluetooth. La sessione dal vivo viene eseguita nell’app del telefono associato. Se il telefono non è collegato, l’orologio mostra **Telefono non collegato** e non avvia la conversazione.

Parlare dall’orologio non conta come visualizzare una bozza sullo schermo. Per leggerla, aprila sul telefono o sul computer.

L’invio segue esattamente le stesse regole: le bozze vengono lette per intero, con ogni Cc, Bcc, oggetto, file e testo; serve un sì esplicito; il conto alla rovescia di **Annulla** appare sullo schermo dell’orologio e funziona anche a voce; le bozze troppo lunghe restano in attesa sullo schermo. L’orologio mostra **Dal vivo**, l’attività corrente, **Silenzia**, **Termina** e il conto alla rovescia dell’ultimo minuto. La conversazione continua a schermo spento e termina quando saluti. Consulta l’[App per smartwatch Wear OS](wear-os.md).

## Chiedi qualcosa e invia dopo aver detto sì

Chiedile qualcosa, per esempio «scrivi una risposta per dire che giovedì va bene», e The Machine invia la richiesta alla chat dell’attività come se l’avessi digitata. La chat segue le sue solite regole.

La chat può anche cercare informazioni, per esempio gli orari di apertura di un negozio. Ti mostra che sta lavorando e puoi continuare a parlare. Quando la risposta è pronta, The Machine te la comunica e ti dice dove l’ha trovata.

Per inviare una bozza, dillo. The Machine la legge ad alta voce (a chi è indirizzata, con ogni Cc e Bcc, l’oggetto, gli eventuali file e il testo) e ti chiede, per esempio: «Invio questa risposta via email a Sam?». Puoi avere il telefono in tasca. Di’ un sì esplicito, come «sì, inviala», e la bozza verrà inviata.

- Invia esattamente la bozza che ha letto. Se ha tralasciato una persona, un Cc o Bcc, un file, un importo, un «non» o la destinazione di un link, non invia nulla e ti dice cosa ha tralasciato. Se succede due volte, la bozza resta in attesa sullo schermo. Se la bozza cambia, la legge e ti chiede di nuovo.
- Se una bozza è troppo lunga da leggere ad alta voce (più di 4.000 caratteri o più di 20 persone), resta in attesa sullo schermo. Se non rispondi entro 3 minuti, la richiesta scade.
- Senza un sì esplicito, non viene inviato nulla.
- Se hai già visto o ascoltato una bozza, non la rilegge. Ti chiede solo, per esempio: «La invio a Pat?».
- Lo stesso vale per gli altri passaggi di un’attività, come aggiungere eventi, invitare persone o modificare una segnalazione in Linear. Parla ti dice cosa succederà e un solo sì può confermare più azioni.
- Chiedile «che cosa ho inviato?» e leggerà il messaggio inviato.
- Per alcune operazioni serve ancora lo schermo, per esempio accedere, inviare un modulo o passare il lavoro a una persona del team. Parla te lo dice prima e il pulsante si trova sulla scheda.
- Di’ «invia tutte quelle pronte» e ti dirà i nomi di tutti in un’unica domanda. Con un sì le invia tutte.
- Dopo un sì, Parla mostra **Annulla** con un conto alla rovescia. Toccalo oppure di’ «annulla» o «aspetta».
- Una volta inviata, Parla dice «Inviato». Nell’attività compare **Inviato a** con il nome della persona e l’ora. Se l’invio non è riuscito, Parla ti spiega il motivo. Chiedi «è stata inviata?» in qualsiasi momento: controlla e non tira a indovinare.

Puoi anche toccare **Approva**.

Di’ «fallo» per avviare The Machine sull’attività, come con **Fallo**. Di’ «segnala un bug» per inviare una segnalazione, come con **Segnala un bug** nella sezione Aiuto.

## Scegli una voce

In **Impostazioni**, **Generale**, sotto **Input vocale**, scegli una **Voce** e tocca Riproduci per ascoltarla. **Cedar** è la voce predefinita. La voce Cove di ChatGPT non è disponibile.

## Una registrazione nella chat

Tutto quello che dici viene aggiunto alla chat dell’attività, sotto la voce **Conversazione dal vivo**, così puoi rileggerlo in seguito.

**Esercitati a voce** su un briefing di riunione (una funzione in anteprima iniziale, disattivata per impostazione predefinita) è un’eccezione: simula l’altra persona per farti esercitare, non conserva nulla e non può cercare informazioni né inviare messaggi ([Calendario](calendar.md)).

## Requisiti

Parla dal vivo usa la voce di OpenAI, quindi la tua Machine deve avere una di queste opzioni:

- Accesso a ChatGPT: incluso nei piani che lo prevedono.
- Una chiave API di OpenAI: OpenAI addebita il costo per ogni minuto e la barra te lo segnala. Se hai entrambe le opzioni, la tua Machine usa la chiave.

In **Impostazioni**, **Generale**, **Input vocale** puoi vedere se Parla dal vivo è pronto. Senza OpenAI, l’icona dell’onda non compare. L’audio passa direttamente dal browser a OpenAI.

## Se non funziona

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo nelle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Impossibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi quell’app e riprova.
- **Impossibile avviare Parla dal vivo**: controlla l’accesso a ChatGPT o la chiave OpenAI e riprova.
- **L’avvio di Parla ha richiesto troppo tempo** oppure l’IA sulla tua Machine **non risponde**: riprova tra un minuto.
- **Parla dal vivo ha perso la connessione**: avviala di nuovo. Quello che hai detto resta nella chat.
- Se dice che non riesce a capire le tue parole, controlla il microfono oppure scrivi nella chat.
