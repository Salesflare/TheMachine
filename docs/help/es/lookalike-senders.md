---
title: Remitentes que imitan a otros
area: security
summary: Los correos de una dirección que imita a alguien con quien tratas se señalan en la tarea correspondiente, y los borradores nunca se envían a esa dirección.
covers: lookalike-senders
code: machine/people/lookalike.py, dashboard/todos-cards.js
order: 5
keywords: phishing, fake address, spoof, scam, impersonation, lookalike domain, fraud
translated: ba66ff211a6befc6
---
## Qué detecta

Algunas estafas llegan desde una dirección que se parece a otra que conoces: `examp1e.com` en vez de `example.com`, `example-billing.com`, con una letra cambiada o con dos letras intercambiadas. The Machine compara el dominio de cada remitente con los de las personas y organizaciones con las que ya tratas.

De dos direcciones parecidas, la que tú ya has usado para escribir, con la que te has reunido o que has configurado es la auténtica, aunque la otra haya escrito primero. Si ninguna destaca de ese modo, la más reciente se considera la que imita a la otra.

El mismo nombre con otra terminación, como `example.nl` junto a `example.com`, corresponde a la misma organización, no a un remitente que imita a otro. El correo gratuito, como gmail.com, no se tiene en cuenta.

## En una tarea

La tarea sobre un mensaje de este tipo lo indica claramente, por ejemplo: «Este no es Alex. El mensaje viene de examp1e.com, no de example.com». El remitente aparece solo como dirección, sin foto ni enlace a la persona a la que imita.

## Lo que The Machine no hará

- Nunca asigna un rol en tu Graph a un remitente que imita a otro ni convierte su dominio en la organización de un proyecto.
- Nunca los combina con la persona a la que imitan, ni siquiera si escriben en la misma conversación con el mismo nombre, y nunca los sugiere en **¿Misma persona?**.
- Las respuestas que prepara se envían a la dirección registrada, no a la que imita a otra.

Tu decisión siempre prevalece: puedes asignarles un rol, combinarlos o escribir a cualquier dirección.
