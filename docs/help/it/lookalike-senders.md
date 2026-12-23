---
title: Mittenti simili
area: security
summary: Le email provenienti da un indirizzo che imita qualcuno con cui hai rapporti vengono segnalate nella relativa attività, e le bozze non vengono mai inviate a quell’indirizzo.
covers: lookalike-senders
code: machine/people/lookalike.py, dashboard/todos-cards.js
order: 5
keywords: phishing, fake address, spoof, scam, impersonation, lookalike domain, fraud
translated: ba66ff211a6befc6
---
## Cosa rileva

Alcune truffe arrivano da un indirizzo simile a uno che conosci: `examp1e.com` invece di `example.com`, `example-billing.com`, con una lettera diversa o con due lettere scambiate. The Machine confronta il dominio di ogni mittente con quelli con cui hai già rapporti.

Tra due indirizzi simili, quello a cui hai scritto, che hai incontrato o che hai configurato tu è quello autentico, anche se l’altro ti ha scritto per primo. Se nessuno dei due si distingue in questo modo, quello più recente è considerato simile.

Lo stesso nome con un’estensione diversa, come `example.nl` e `example.com`, indica la stessa organizzazione, non un mittente simile. Gli indirizzi di posta gratuiti, come gmail.com, non vengono mai considerati.

## In un’attività

Un’attività relativa a un messaggio del genere lo dice chiaramente, per esempio: «Questo non è Alex. Il messaggio arriva da examp1e.com, non da example.com». Il mittente viene mostrato come semplice indirizzo, senza immagine né link alla persona che imita.

## Cosa non farà The Machine

- Non assegna mai un ruolo nel tuo Graph a un mittente simile e non imposta mai il suo dominio come organizzazione di un progetto.
- Non lo unisce mai alla persona che imita, neanche se scrive nella stessa conversazione con lo stesso nome, e non te lo suggerisce mai sotto **Stessa persona?**.
- Le risposte che prepara vengono inviate all’indirizzo registrato, non a quello simile.

La tua scelta ha sempre la precedenza: puoi comunque assegnargli un ruolo, unirlo all’altra persona o scrivere a qualsiasi indirizzo.
