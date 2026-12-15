---
title: Promesse
area: cards
summary: Quello che hai detto che avresti fatto e quello che gli altri hanno promesso a te. Si tiene traccia di tutto in automatico.
covers: promises
code: dashboard.html, assistant.py, refunds.py
order: 6
translated: 71fbee94b04d6244
---
Tieni traccia di quello che hai promesso e di quello che gli altri hanno promesso a te. La tua Machine individua in automatico le promesse nei tuoi messaggi.

## Dove trovarle

Nella sezione **Promesse** della pagina Attività:

- Quello che hai detto che avresti fatto e per chi: **Hai promesso**.
- Quello che gli altri hanno detto che avrebbero fatto: **Promesso a te**.

Ogni promessa ha un menu **⋯**:

- **Fallo** sulle tue: diventa subito un’attività e la tua Machine la prepara. **Sollecita** sulle loro: la tua Machine prepara una breve richiesta di aggiornamento nel luogo in cui l’hanno promessa, mentre tu resti nell’elenco. Una breve nota ti avvisa che è in arrivo, con **Apri attività**, e la promessa indica «ora è un’attività». Non viene inviato nulla finché non lo invii tu. Se è già un’attività, si apre quell’attività.
- **Segna come fatto**: la promessa è stata mantenuta.
- **Non succederà**: non accadrà, quindi la tua Machine smette di tenerne traccia senza creare un’attività.

Una promessa aperta diventa anche automaticamente un’attività intorno alla data prevista (le tue la mattina prima, così hai un giorno per farlo; quelle degli altri la mattina dopo, se sono ancora aperte) e compare nel giorno corrispondente del [Calendario](calendar.md). Se è già un’attività, la promessa rimanda a essa. **Segna come fatto** o **Non succederà** chiude anche l’attività. Quando la tua Machine vede che la promessa è stata mantenuta, chiude entrambe e lo segnala con una nota.

Una risposta che si limita a promettere il lavoro, come «Ti invierò i file entro martedì», non completa l’attività. L’attività resta aperta con quella data e la promessa rimanda a essa. La schermata di revisione prima dell’invio te lo segnala. Se modifichi il testo prima di inviarlo, la vecchia promessa e la data vengono eliminate: l’attività resta aperta finché la tua Machine non vede che il lavoro è stato fatto, e una promessa nel messaggio inviato viene collegata all’attività.

Hai promesso qualcosa in cambio, come un mese gratuito dopo che ti avranno inviato i loro commenti? È una sola attività: resta in attesa della loro parte e indica che la tua viene dopo. Una volta ricevuta la loro parte, tocca a te.

Se la promessa è già stata mantenuta, per esempio con una risposta che hai inviato o una riunione in cui ne avete parlato, si chiude automaticamente senza creare un’attività.

Quando qualcuno risponde a una promessa che ha fatto, questa resta aperta finché la risposta non dimostra che è stata mantenuta. Un «Certo» o una risposta che copre solo una parte non basta. Se era in attesa di essere inviata una richiesta di aggiornamento, questa viene annullata e l’attività resta aperta con la nota «Ha scritto di nuovo». Una risposta automatica di assenza non cambia nulla.

Se viene indicata una nuova data successiva, per esempio «facciamolo la settimana prossima», la stessa promessa viene spostata, insieme alla sua attività, senza crearne una seconda. La sua pagina mostra la nuova data e il messaggio più recente.

Se non ha una data, la promessa riceve un giorno di **follow-up**: tre giorni dopo che l’hai fatta, una settimana dopo che l’ha fatta l’altra persona. Se è ancora aperta quel giorno, diventa un’attività.

Le promesse da Slack mostrano il nome della persona.

Viene registrata anche una promessa via email da qualcuno a cui non hai mai scritto, contrassegnata come **mittente non verificato**: si basa solo su quanto dichiarato da quella persona. L’attività inizia con «Non verificato: non hai mai scritto a questa persona».

## Rimborsi

Quando un negozio, una compagnia aerea, un proprietario di casa o un assicuratore ti promette un rimborso, per esempio per un ordine annullato o una richiesta di risarcimento approvata, la tua Machine tiene traccia dell’importo, di chi deve pagarlo e della data in cui dovrebbe arrivare. La promessa compare in **Promesso a te**. Succede solo quando il messaggio specifica chiaramente tutti e tre i dati.

Se il rimborso arriva prima, per esempio con un’email che conferma l’elaborazione del rimborso, una notifica del servizio di pagamento o una notifica dell’app della banca sul telefono, la promessa si chiude automaticamente senza creare un’attività.

Non è arrivato entro quella data? Compare un’attività senza notifiche: «Sollecita il rimborso di €42 da …», con una breve email che indica il numero dell’ordine o della pratica. Non viene inviato nulla finché non lo invii tu. Se poi il denaro arriva, l’attività si chiude automaticamente. **Annulla** la riapre per un giorno.

Il [riepilogo settimanale](weekly-recap.md) conta le promesse mantenute e quelle ancora aperte. Sul tuo computer, `assistant promises` le elenca in un terminale.
