---
title: Acquista da un’attività
area: cards
summary: Trova prodotti o riordina qualcosa che hai già acquistato, poi controlla e paga nel negozio.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, reorder_checkout.py, machine/app/reorder.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: f5df62ed8ce9fca1
---
## Scegli un prodotto

Tocca **Fallo** su un’attività per acquistare qualcosa. La Machine cerca su Shop usando i dettagli del prodotto, le preferenze, il budget e il paese di spedizione che conosce. Se trova almeno due opzioni valide, mostra un breve elenco con immagini, negozi e prezzi. Altrimenti te lo dice e lascia l’elenco vuoto.

Tocca **Scegli** su un prodotto per aprire la pagina di pagamento. Lì puoi controllare il prezzo finale e la consegna. L’elenco non garantisce che un articolo arrivi entro una certa data. Il prodotto scelto mantiene un link **Pagamento** per tornarci.

## Acquista di nuovo

Su un’attività di [Riordini](routines.md#templates), tocca **Completa l’acquisto in negozio**. La Machine cerca lo stesso prodotto e le stesse opzioni nello stesso negozio. Se il prezzo attuale è simile a quello che hai pagato l’ultima volta, apre la pagina di pagamento del negozio con la stessa quantità. Non serve accedere a Shop.

Il negozio mostra il prezzo finale, la consegna e le opzioni di pagamento. Controlla tutto e paga lì. La Machine non invia il pagamento e non vede i dati della tua carta.

Se non trova una corrispondenza esatta o non è possibile completare l’acquisto, il pulsante diventa **Apri nel negozio**, un link alla pagina dell’articolo sul sito del negozio.

Shop riceve solo le parole che descrivono il prodotto. La Machine esclude nomi, indirizzi, numeri di telefono e numeri d’ordine. Il testo dei prodotti non arriva mai all’agente che prepara l’attività.

## Accedi con Shop

Puoi cercare anche senza accedere. Se **Accedi con Shop** è disponibile e collegato, la pagina di pagamento si apre con il tuo accesso a Shop. Scegli tu l’indirizzo di consegna e approvi eventuali pagamenti con Shop Pay.
