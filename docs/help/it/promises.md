---
title: Promesse
area: cards
summary: Quello che hai detto che avresti fatto e quello che gli altri hanno promesso a te. Tutto viene tracciato automaticamente.
covers: promises
code: dashboard.html, assistant.py, machine/todos/refunds.py
order: 6
translated: 3985ea228eb4bb4d
---
Tieni traccia di quello che hai promesso e di quello che gli altri hanno promesso a te. La tua Machine individua automaticamente le promesse nei tuoi messaggi.

## Dove trovarle

Nella sezione **Promesse** della pagina Attività:

- Quello che hai detto che avresti fatto e per chi: **Hai promesso**.
- Quello che gli altri hanno detto che avrebbero fatto: **Promesso a te**.

Ogni promessa ha un menu **⋯**:

- **Fallo** per le tue: diventano subito un'attività e la tua Machine la prepara. **Sollecita** per quelle degli altri: la tua Machine prepara una breve email di follow-up nel luogo in cui hanno fatto la promessa, mentre tu resti nell'elenco. Una breve nota ti informa che è in arrivo, con **Apri attività**, e la promessa mostra «ora è un'attività». Non viene inviato nulla finché non lo invii tu. Se è già un'attività, si apre direttamente.
- **Segna come fatto**: la promessa è stata mantenuta.
- **Non succederà**: non accadrà, quindi la tua Machine smette di tenerne traccia e non crea un'attività.

Una promessa aperta diventa automaticamente un'attività intorno alla data indicata (per le tue, la mattina prima, così hai un giorno per farlo; per quelle degli altri, la mattina dopo, se sono ancora aperte) e appare nel giorno corrispondente nel [Calendario](calendar.md). Se è già un'attività, rimanda a quell'attività; anche **Segna come fatto** o **Non succederà** la chiudono. Quando la tua Machine rileva che è stata completata, chiude entrambe e aggiunge una nota.

Una risposta che si limita a promettere di svolgere il lavoro, come «Ti invierò i file entro martedì», non completa l'attività. L'attività resta aperta con quella data e la promessa rimanda ad essa. La schermata di conferma dell'invio te lo segnala prima che tu invii. Se prima modifichi il messaggio, la vecchia promessa e la data vengono rimosse al momento dell'invio. Poi la tua Machine controlla il testo inviato e ripristina le promesse e le date che contiene ancora.

Hai promesso qualcosa in cambio, come un mese gratis dopo che avranno inviato i loro commenti? È una sola attività: resta in attesa della loro parte e indica che la tua viene dopo. Quando la loro parte arriva, tocca a te.

La promessa è già stata mantenuta, per esempio con una risposta che hai inviato o una riunione in cui ne avete parlato? Si chiude automaticamente, senza creare un'attività.

Quando qualcuno risponde a una promessa fatta, questa resta aperta finché la risposta non dimostra che è stata mantenuta. Un «Certo» o il completamento di una parte non basta. Se era in attesa l'invio di una sollecitazione, questa viene annullata e l'attività resta aperta con la nota «Ti hanno scritto di nuovo». Una risposta automatica di assenza non cambia nulla.

Se viene indicata una nuova data successiva, per esempio «meglio la prossima settimana», la stessa promessa e la relativa attività vengono spostate, senza crearne una seconda. La pagina mostra la nuova data e il messaggio più recente.

Le promesse senza data hanno un giorno di promemoria: tre giorni dopo che l'hai fatta tu, una settimana dopo che l'ha fatta l'altra persona. Se a quel punto è ancora aperta, diventa un'attività.

Le promesse di Slack mostrano il nome della persona.

Vengono tracciate anche le promesse via email di persone a cui non hai mai scritto, contrassegnate come **mittente non verificato**: sono basate solo su quanto dichiarato da chi le ha fatte. L'attività inizia con «Non verificato: non hai mai scritto a questa persona».

## Rimborsi

Quando un negozio, una compagnia aerea, un proprietario di casa o una compagnia assicurativa ti promette un rimborso, per esempio per un ordine annullato o una richiesta approvata, la tua Machine registra l'importo, chi deve pagarti e la data prevista. La promessa appare in **Promesso a te**. Solo se il messaggio specifica chiaramente tutti e tre i dati.

Se il denaro arriva prima, per esempio con un'email che dice «rimborso elaborato», una notifica di un servizio di pagamento o una notifica dell'app della tua banca sul telefono, la promessa si chiude automaticamente, senza creare un'attività.

Se entro quel giorno i soldi non sono arrivati, compare una discreta attività: «Sollecita il rimborso di 42 € da …», con una breve email che indica il numero dell’ordine o della pratica. Non viene inviato nulla finché non lo invii tu. Se riguarda una prenotazione in uno dei tuoi [Viaggi](calendar.md#your-next-trip-above-your-to-dos), l’attività può indicare il viaggio. Se poi i soldi arrivano, l’attività si chiude da sola. **Annulla** la ripristina per un giorno.

Il [riepilogo settimanale](weekly-recap.md) conta le promesse mantenute e quelle ancora aperte. Sul tuo computer, `assistant promises` le elenca in un terminale.
