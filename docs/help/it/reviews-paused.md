---
title: Niente attività nuove
area: troubleshooting
summary: I controlli sono disattivati, in attesa o sospesi perché hai raggiunto il limite di utilizzo del tuo modello. Scopri come capirlo e cosa fare.
covers:
code: dashboard.html, assistant.py, machine/app/review.py, machine/night_pause.py, model_budget.py, machine/app/ahead_hold.py
order: 3
translated: 8278a00d7cf9890a
---
Le attività arrivano dai controlli: la tua Machine esamina ciò che è arrivato negli ultimi 15 minuti circa.

## Ti sei appena registrato

Su una nuova Machine ospitata, i controlli si avviano da soli quando colleghi la tua IA e la posta. La sezione Attività mostra una barra di avanzamento durante la prima analisi, senza indicare un numero finché non inizia la lettura. Quando sa quanto tempo ci vorrà, indica una stima: "Le prime attività arriveranno tra circa 2 min." Se manca un passaggio, **Serve il tuo intervento** indica quale, per esempio **Collega la posta**, e include un link per completarlo.

Durante la lettura, la sezione Attività mostra i progressi ("Letti 20 messaggi su 132. Lettura dei prossimi 40…"), alcune persone e organizzazioni trovate e la prima attività non appena è pronta. Il numero indica i messaggi che ha finito di leggere; la barra continua ad avanzare mentre legge i successivi. I nomi provengono dalla tua posta e li vedi solo tu.

Se la prima analisi non trova nulla per te, indica cosa ha letto e propone i passaggi successivi, per esempio collegare un servizio da cui ricevi spesso email o chiedere cosa è cambiato questa settimana.

## I controlli sono disattivati

In cima alla sezione Attività compare "I controlli sono disattivati, quindi non arriveranno ancora nuove attività." Su una Machine ospitata, premi **Attiva i controlli**. Sul tuo computer, esegui `./install.sh --activate`.

## Il limite del tuo modello

Per lasciare spazio alle tue chat, i controlli si mettono in pausa quando raggiungono circa il 65% del limite di 5 ore del tuo piano IA e il 90% del limite settimanale. Se hai un modello di riserva con un altro piano, i controlli non aspettano. Vedi [Modello](model.md).

Mentre i controlli sono in attesa, in cima alla dashboard viene indicato fino a quando, per esempio "I controlli sono in attesa fino alle 07:15 per risparmiare il limite settimanale di ChatGPT." **Controlla ora** avvia comunque un controllo. In **Impostazioni**, **Modello** trovi i tuoi limiti.

Non perdi nulla: i messaggi ricevuti vengono controllati appena possibile. Dopo una lunga attesa, vengono prima i messaggi recenti delle persone; ogni controllo esamina anche una parte dei più vecchi.

Finché non si è rimessa in pari, le nuove attività arrivano senza una bozza, così il tuo piano viene usato prima per controllare i messaggi. Le bozze arrivano in seguito e quelle urgenti non aspettano. Premi **Fallo** per ottenerne subito una.

## Di notte

Dalle 00:00 alle 06:30, i controlli si mettono in pausa e i nuovi messaggi restano in attesa. Vengono controllati tutti insieme alle 06:30, prima del riepilogo mattutino. **Controlli** indica "In pausa per la notte, ripresa alle 06:30". Usa l’app, scrivi in chat o tocca un’attività: i controlli ripartono e continuano finché non rimani inattivo per un’ora. **Controlla ora** avvia subito un controllo.

## Un’esecuzione non è riuscita

**Esecuzioni recenti**, in **Connessioni**, **Controlli**, mostra ogni esecuzione. Se una non riesce, viene riprovata automaticamente. Se la tua IA smette di rispondere, per esempio perché è scaduto l’accesso, accedi di nuovo da **Impostazioni**, **Modello**: i controlli ripartono subito.

Un’esecuzione interrotta perché hai raggiunto il limite di utilizzo del tuo piano IA mostra **Hai raggiunto il limite di utilizzo dell’IA.** e indica quando verrà rimosso. È una pausa, non un errore: i messaggi restano in attesa e vengono controllati dopo il ripristino del limite. Non viene inviata alcuna [segnalazione di errore](error-reports.md).

## Messi da parte

Quando un controllo rimanda un messaggio due volte, il messaggio viene messo da parte. **Connessioni**, **Controlli** mostra quanti sono e **Messi da parte** li elenca.

Anche un messaggio che fa fallire tutti i controlli mentre la tua IA funziona viene messo da parte, così gli altri possono essere controllati.

Un messaggio di una persona che ti scrive, di qualcuno che conosci o di un cliente viene controllato ancora una volta circa 3 giorni dopo il suo arrivo. Questo controllo crea un’attività oppure la chiude. Ciò che hai scartato o posticipato resta così.
