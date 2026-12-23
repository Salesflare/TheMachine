---
title: Absender mit ähnlicher Adresse
area: security
summary: Nachrichten von einer Adresse, die einer Person ähnelt, mit der du zu tun hast, werden bei der zugehörigen Aufgabe gekennzeichnet. Entwürfe gehen nie an diese Adresse.
covers: lookalike-senders
code: machine/people/lookalike.py, dashboard/todos-cards.js
order: 5
keywords: phishing, fake address, spoof, scam, impersonation, lookalike domain, fraud
translated: ba66ff211a6befc6
---
## Was erkannt wird

Manche Betrugsversuche kommen von einer Adresse, die einer bekannten ähnelt: etwa `examp1e.com` statt `example.com`, `example-billing.com`, mit einem abweichenden Buchstaben oder zwei vertauschten Buchstaben. The Machine vergleicht die Domain jedes Absenders mit den Domains von Absendern, mit denen du bereits zu tun hast.

Wenn zwei Adressen ähnlich aussehen, gilt die als echt, an die du schon geschrieben hast, deren Inhaber du getroffen hast oder die du selbst eingerichtet hast, selbst wenn die andere zuerst geschrieben hat. Wenn keine von beiden so hervorsticht, gilt die neuere als ähnlich aussehende Adresse.

Derselbe Name mit einer anderen Domain-Endung, etwa `example.nl` neben `example.com`, gehört zur selben Organisation und gilt nicht als ähnlich aussehender Absender. Kostenlose Maildienste wie gmail.com zählen nie.

## Bei einer Aufgabe

Eine Aufgabe zu so einer Nachricht sagt es ganz klar, etwa: „Das ist nicht Alex. Die Nachricht kam von examp1e.com, nicht von example.com.“ Der Absender wird als bloße Adresse angezeigt, ohne Bild und ohne Link zur imitierten Person.

## Was The Machine nicht tut

- Sie weist einem ähnlich aussehenden Absender niemals eine Rolle in deinem Graph zu und macht seine Domain niemals zur Organisation eines Projekts.
- Sie führt den Absender niemals mit der Person zusammen, die er nachahmt, auch nicht, wenn beide unter demselben Namen in derselben Unterhaltung schreiben, und schlägt ihn niemals unter **Gleiche Person?** vor.
- Ein Antwortentwurf, den sie vorbereitet, geht an die gespeicherte Adresse, nicht an die ähnlich aussehende.

Deine eigene Entscheidung gilt immer: Du kannst dem Absender trotzdem eine Rolle zuweisen, ihn mit einer Person zusammenführen oder an jede beliebige Adresse schreiben.
