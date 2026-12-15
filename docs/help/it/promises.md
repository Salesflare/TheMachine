---
title: Promesse
area: cards
summary: Tieni traccia di ciò che hai promesso e di ciò che gli altri hanno promesso a te. La tua Machine lo fa automaticamente.
covers: promises
code: dashboard.html, assistant.py, refunds.py
order: 6
translated: 48a2a0715e5edde3
---
Tieni traccia di ciò che hai promesso e di ciò che gli altri hanno promesso a te. La tua Machine individua automaticamente le promesse nei tuoi messaggi.

## Dove trovarle

Nella pagina Attività, sotto **Promesse**:

- Ciò che hai detto che avresti fatto e per chi: **Hai promesso**.
- Ciò che gli altri hanno detto che avrebbero fatto: **Promesso a te**.

Ognuna ha un menu **⋯**:

- **Fallo** sulle tue promesse: diventano subito un’attività e la tua Machine la prepara. **Sollecita** sulle loro: la tua Machine prepara una breve risposta di sollecito nel punto in cui hanno fatto la promessa, mentre tu resti nell’elenco. Una breve nota ti avvisa che il messaggio sta per essere inviato e mostra **Apri attività**; la promessa indica «ora è un’attività». Non viene inviato nulla finché non lo invii tu. Se è già un’attività, si apre direttamente.
- **Segna come fatto**: la promessa è stata mantenuta.
- **Non succederà**: non accadrà, quindi la tua Machine smette di tenerne traccia senza creare un’attività.

Una promessa aperta diventa automaticamente un’attività anche in prossimità della data indicata (le tue la mattina prima, così hai un giorno per farlo; quelle degli altri la mattina dopo, se sono ancora aperte) e compare nel giorno corrispondente nel [Calendario](calendar.md). Se è già un’attività, rimanda a quell’attività. **Segna come fatto** o **Non succederà** chiude anche l’attività. Quando la tua Machine rileva che è stata completata, chiude entrambe e lo indica con una nota.

Una risposta che si limita a promettere di svolgere il lavoro, come «Ti invierò i file entro martedì», non completa l’attività. L’attività resta aperta con quella data e la promessa rimanda ad essa. La schermata di revisione prima dell’invio te lo segnala. Se modifichi il messaggio prima di inviarlo, al momento dell’invio la vecchia promessa e la data vengono rimosse. Poi la tua Machine controlla il testo inviato e ripristina le promesse e le date che risultano ancora valide.

Hai promesso qualcosa in cambio, per esempio un mese gratis dopo che avranno inviato i loro commenti? È una sola attività: resta in attesa che loro facciano la loro parte e indica che la tua viene dopo. Una volta ricevuto ciò che devono fare, tocca a te.

Se la promessa è già stata mantenuta, per esempio con una risposta che hai inviato o una riunione in cui ne avete parlato, si chiude automaticamente senza creare un’attività.

Quando qualcuno risponde a una promessa che ha fatto, questa resta aperta finché la risposta non conferma che è stata mantenuta. Un «Certo» o una risposta che copre solo una parte non basta a considerarla mantenuta. Se era in attesa di essere inviato un sollecito, questo viene annullato e l’attività resta aperta con la dicitura «Hanno scritto di nuovo». Una risposta automatica di assenza non cambia nulla.

Se viene indicata una nuova data successiva, per esempio «la prossima settimana invece», la stessa promessa viene spostata insieme alla sua attività, senza crearne una seconda. La pagina della promessa mostra la nuova data e il messaggio più recente.

Se non ha una data, le viene assegnato un **giorno di sollecito**: tre giorni dopo che l’hai fatta, una settimana dopo che l’ha fatta l’altra persona. Se a quel punto è ancora aperta, diventa un’attività.

Le promesse da Slack mostrano il nome della persona.

Viene tracciata anche una promessa ricevuta via email da qualcuno a cui non hai mai scritto, contrassegnata come **mittente non verificato**: è solo una promessa fatta da quella persona. L’attività inizia con «Non verificato: non hai mai scritto a questa persona».

## Rimborsi

Quando un negozio, una compagnia aerea, un proprietario di casa o un’assicurazione ti promette un rimborso, per esempio per un ordine annullato o una richiesta di risarcimento approvata, la tua Machine registra l’importo, chi deve pagarti e la data prevista. La promessa compare sotto **Promesso a te**. Lo fa solo quando il messaggio specifica chiaramente tutti e tre i dettagli.

Se il denaro arriva prima, per esempio con un’email che conferma l’elaborazione del rimborso, un avviso del servizio di pagamento o una notifica dell’app della banca sul telefono, la promessa si chiude automaticamente senza creare un’attività.

Se il denaro non è arrivato entro quella data, viene creata una sola attività, senza notifiche: «Sollecita il rimborso di 42 € da …», con una breve email che indica il numero dell’ordine o della pratica. Non viene inviato nulla finché non lo invii tu. Se il denaro arriva in seguito, l’attività si chiude automaticamente. **Annulla** la chiusura e riapre l’attività per un giorno.

Il [riepilogo settimanale](weekly-recap.md) conta le promesse mantenute e quelle ancora aperte. Sul tuo computer, `assistant promises` le elenca nel terminale.
