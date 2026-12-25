---
title: Parla dal vivo
area: cards
summary: Una conversazione a voce con The Machine su un’attività, con la voce di OpenAI. Si svolge nella chat dell’attività e invia una bozza solo dopo che hai dato l’ok.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 8338f471c129780a
---
## Avvia una conversazione

Nella chat di un’attività, tocca l’onda accanto al microfono e consenti l’accesso al microfono, se richiesto. Quando la barra mostra **Dal vivo**, parla come al telefono. The Machine risponde a voce. Puoi interromperla parlando.

Conosce l’attività: i suoi messaggi, la bozza e la chat. Può anche cercare informazioni sulle altre tue attività. Di’ «contrassegna come completata», «posticipala a domani alle 9» o «non serve» e lo farà. Per annullare, di’ «no, non quello» subito dopo. Gli orari seguono il fuso orario delle tue [Orario di lavoro](work-hours.md).

Ascolta nella lingua dell’app e nelle lingue indicate dal browser. Su una Machine ospitata con la voce più recente, parla una sola lingua: quella impostata in Input vocale oppure, se non è impostata, quella dell’app. Chiedile di parlarne un’altra e cambierà lingua. Tosse, rumori e parole in altre lingue non ricevono risposta e non vengono trascritti.

La barra contiene **Silenzia** e **Termina**. Se saluti, la conversazione termina da sola. Può durare fino a 10 minuti, con un conto alla rovescia nell’ultimo minuto. Riavviala per continuare.

## Parla di tutte le tue attività

Tocca **Parla** nella barra laterale, oppure nel menu su un telefono. The Machine ti dice quante attività sono in attesa e passa una alla volta a quelle in **Per te**, nell’ordine in cui compaiono nell’elenco. Ti avvisa quando un’attività contrassegnata **In preparazione…** è pronta.

Parla ha una pagina dedicata: l’attività su cui stai lavorando compare in alto, con la bozza e **Apri la chat**. Mentre la tua Machine lavora sull’attività, il robot la mostra in fondo e indica cosa sta facendo, per esempio «Scrive la bozza».

Chiedile di leggere una bozza, modificarla, posticiparla, contrassegnarla come completata o passare alla successiva. Quello che dici su un’attività viene aggiunto alla relativa chat. Durante una pausa, ti segnala le nuove attività. Di’ «aggiungi un’attività per…» per aggiungerne una senza perdere il punto in cui eri arrivato.

Quando fai pulizia tra spam e newsletter, nomina ogni email in poche parole e ti chiede cosa fare. Rispondi come faresti con una persona: «tutto spam», «tieni la seconda» o «salta» per lasciarla lì. Ripete le tue scelte e le salva solo dopo un sì esplicito, per esempio **Salva le scelte**. Prima di allora non cambia nulla.

Se un passaggio non si può completare a voce, per esempio Keep o Cancel per un abbonamento, un accesso o una bozza da copiare, ti dice che serve lo schermo e passa oltre. Puoi comunque contrassegnare le attività come completate o posticiparle.

Chiedile informazioni su una persona, un’organizzazione, un progetto, una riunione o una promessa: le cerca e te le mostra. Può leggere i messaggi appena prima e dopo un messaggio, oppure elencare i messaggi indicando mittente e data. Può anche scartare, rinominare o riaprire attività, incluse quelle in **Fatte / scartate**. Per tutto il resto, passa la domanda alla chat di una nuova attività e ti comunica la risposta.

Ricorda le conversazioni precedenti con te. Chiedile «cosa avevo deciso sulla riunione fuori sede?» e ti dirà cosa avevi deciso e quando. Solo Parla nella barra laterale può farlo.

Nel frattempo puoi usare altre pagine: la barra resta in fondo e **Parla** ti riporta alla conversazione. Questa conversazione dura fino a 30 minuti. Continua in background su computer e Android. Su iPhone si interrompe quando l’app non è più sullo schermo.

Ricaricare o chiudere la pagina termina Parla. Se è ancora aperta su un altro dispositivo, scegli **Chiudilo e inizia qui**.

## Sul tuo orologio

Su un orologio Wear OS abbinato, **Parla** nella schermata principale, il riquadro **Parla** o il pulsante assistente dell’orologio tenuto premuto (dopo le [risposte istantanee](wear-os.md#instant-answers)) avviano la versione completa di Parla della barra laterale. Passa una alla volta alle attività in **Per te**, gestisce bozze, ricerche, conversazioni precedenti, «fallo» e «segnala un bug». Aprendo un’attività sull’orologio puoi anche scegliere **Parla** per parlare solo di quell’attività.

L’audio usa il microfono e l’altoparlante dell’orologio, oppure gli auricolari Bluetooth collegati, se presenti. La sessione dal vivo si svolge nell’app del telefono abbinato. Se il telefono non è connesso, l’orologio mostra **Telefono non connesso** e non avvia la conversazione.

Parlare dall’orologio non conta come visualizzare una bozza sullo schermo. Per leggerla, aprila sul telefono o sul computer.

L’invio segue esattamente le stesse regole: le bozze vengono lette per intero, inclusi tutti i campi Cc e Ccn, l’oggetto, i file e il testo. Serve un sì esplicito. Sullo schermo dell’orologio compare **Annulla** con un conto alla rovescia, che puoi usare anche a voce. Le bozze troppo lunghe restano in attesa sullo schermo. L’orologio mostra **Dal vivo**, l’attività corrente, **Silenzia**, **Termina** e il conto alla rovescia dell’ultimo minuto. La conversazione continua a schermo spento e termina quando saluti. Vedi [App per smartwatch Wear OS](wear-os.md).

## Chiedi qualcosa e invia dopo aver dato l’ok

Chiedi qualcosa, per esempio «scrivi una risposta dicendo che giovedì va bene», e The Machine lo invia alla chat dell’attività come se lo avessi digitato. La chat segue le sue normali regole.

La chat può anche cercare informazioni, per esempio gli orari di apertura di un negozio. Ti mostra che sta lavorando e puoi continuare a parlare. Quando la risposta è pronta, The Machine te la comunica e ti dice dove l’ha trovata.

Per inviare una bozza, chiedilo. The Machine la legge ad alta voce (a chi è indirizzata, inclusi tutti i campi Cc e Ccn, l’oggetto, gli eventuali file e il testo) e ti chiede, per esempio: «Invio questa risposta via email a Sam?». Puoi tenere il telefono in tasca. Di’ chiaramente di sì, per esempio «sì, inviala», e la bozza verrà inviata.

- Invia esattamente la bozza che ha letto. Se ha tralasciato una persona, un campo Cc o Ccn, un file, un importo, un «non» o la destinazione di un link, non invia nulla e ti dice cosa ha omesso. Se succede due volte, la bozza resta in attesa sullo schermo. Se la bozza cambia, la legge e ti chiede di nuovo.
- Se una bozza è troppo lunga da leggere ad alta voce (più di 4.000 caratteri o più di 20 persone), resta in attesa sullo schermo. Se non rispondi a una richiesta entro 3 minuti, scade.
- Se la risposta non è un sì esplicito, non invia nulla.
- Se hai già visto o ascoltato una bozza, non la legge di nuovo. Ti chiede solo, per esempio: «La invio a Pat?».
- Lo stesso vale per gli altri passaggi di un’attività, come aggiungere eventi, invitare persone o modificare un problema Linear. Parla ti dice cosa succederà e un solo sì può autorizzare più azioni.
- «Cosa ho inviato?» fa rileggere il messaggio inviato.
- Alcune operazioni richiedono ancora lo schermo, come accedere, inviare un modulo o passare il lavoro a un collega. Parla te lo dice prima e il pulsante si trova sulla scheda.
- Di’ «invia tutte quelle pronte» e ti chiederà conferma con i nomi di tutti i destinatari. Un sì le invia tutte.
- Dopo un sì, Parla mostra **Annulla** con un conto alla rovescia. Toccalo oppure di’ «annulla» o «aspetta».
- Dopo l’invio, Parla dice «Inviato» e l’attività mostra **Inviato a** quella persona, con l’orario. Se l’invio non riesce, Parla ti spiega il motivo. Puoi chiedere «è stato inviato?» in qualsiasi momento: verifica, non tira a indovinare.

Puoi anche toccare **Approva**.

Di’ «fallo» per avviare The Machine sull’attività, come con **Fallo**. Di’ «segnala un bug» per inviare una segnalazione, come con **Segnala un bug** nella sezione Aiuto.

## Scegli una voce

In **Impostazioni**, **Generale**, sotto **Input vocale**, scegli una **Voce** e tocca play per ascoltarla. **Cedar** è la voce predefinita. La voce Cove di ChatGPT non è disponibile.

## Una registrazione nella chat

Tutto quello che viene detto compare nella chat dell’attività, sotto la voce **Conversazione dal vivo**, per poterlo rileggere in seguito.

**Esercitati a voce** nel briefing di una riunione (una versione di anteprima, disattivata per impostazione predefinita) fa esercitare con una controparte simulata. Non conserva nulla e non può cercare informazioni né inviare contenuti ([Calendario](calendar.md)).

## Cosa serve

Parla dal vivo usa la voce di OpenAI, quindi la tua Machine deve avere una di queste opzioni:

- Un accesso a ChatGPT: incluso nei piani che lo prevedono.
- Una chiave API OpenAI: OpenAI addebita il costo al minuto e la barra te lo segnala. Se hai entrambe le opzioni, la tua Machine usa la chiave.

In **Impostazioni**, **Generale**, **Input vocale** puoi verificare se Parla dal vivo è pronto. Senza OpenAI, l’icona dell’onda non compare. Dopo un riavvio o un nuovo accesso, potrebbe volerci un minuto o due prima che ricompaia. L’audio passa direttamente dal browser a OpenAI.

## Se non funziona

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo nelle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Impossibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi l’altra app e riprova.
- **Impossibile avviare Parla dal vivo**: controlla l’accesso a ChatGPT o la chiave OpenAI e riprova.
- **Parla ha impiegato troppo tempo ad avviarsi**, oppure l’IA sulla tua Machine **non risponde**: riprova tra un minuto.
- **Parla dal vivo ha perso la connessione**: riavvia la conversazione. Quello che hai detto resta nella chat.
- Se dice che non riesce a capire le tue parole, controlla il microfono oppure scrivi nella chat.
