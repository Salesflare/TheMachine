---
title: Shortcut
area: connections
summary: Historias que cambian de estado, con sus responsables y fechas límite. Solo lee.
covers: connector:shortcut
code: connectors/shortcut.py
site: Sign in with Shortcut, Connect, More sources, Remove
translated: 1054739f57343832
---
## Qué lee

Las historias de tu espacio de trabajo de Shortcut que cambian de estado, con sus responsables y fechas límite.

## Qué puede hacer

Nada en Shortcut. Solo lee.

## Conéctalo

1. En el panel de control: **Conexiones**, **Proyectos y tareas**, Shortcut. O, en la página de configuración de una Machine alojada, en app.themachine.computer/setup: **Más fuentes**, Shortcut. Si usas tu propio ordenador, primero vincúlala a tu cuenta.
2. Pulsa **Iniciar sesión con Shortcut** y permite el acceso de lectura. Solo solicita acceso de lectura a Shortcut.
3. Al volver a The Machine, comprueba el inicio de sesión al momento y muestra con qué cuenta se ha conectado y en qué espacio de trabajo.

¿Tienes más de un espacio de trabajo de Shortcut? Primero, cambia a ese espacio en Shortcut. Para conectar otro espacio de trabajo, añade Shortcut de nuevo.

## Pega un token en su lugar

En **O pega un token de API**, pulsa **Consigue tu token**. Shortcut abre la página de API Tokens en una pestaña nueva: crea un token, cópialo, pégalo y pulsa **Conectar**. Si usas tu propio ordenador, `assistant connect shortcut` también te lo pide. Un token tiene acceso completo a tu cuenta, pero The Machine solo lo usa para leer.

## Quítalo

- En el panel de control: **Conexiones**, abre Shortcut, **Detalles** y, después, **Desconectar**. Lo que ya haya importado se queda.
- Si tienes una Machine alojada, también puedes pulsar **Quitar** a su lado en la página de configuración.

## Revoca el acceso en Shortcut

Si pegaste un token, elimínalo en la página de API Tokens. Si iniciaste sesión, desconectarlo aquí detiene todas las lecturas.
