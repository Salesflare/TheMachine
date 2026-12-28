---
title: Trasladar a otro ordenador
area: getting-started
summary: Exporta todo lo que sabe tu Machine en un archivo cifrado e impórtalo en otra Machine, alojada o instalada por tu cuenta.
covers: moving
code: machine/export/moving.py, cli.py, machine/app/export.py
site: Export everything, Download
order: 5
translated: 9881819b47fd63c2
---
Todo lo que aprende tu Machine te pertenece: mensajes, tareas, borradores, el Graph, recuerdos y habilidades. Llévatelo todo a otra Machine o guarda una copia.

## Exportar

En tu ordenador:

1. Ve a **Ajustes** › **General** › **Exportar** y pulsa **Exportar** junto a Todo.
2. Si quieres, elige una frase de contraseña. Si no, recibirás un código de exportación en nueve grupos de cuatro. Apúntalo, lo necesitarás para importar.
3. Si quieres, activa **Incluir claves y tokens** (requiere una frase de contraseña) para no tener que volver a conectar tus fuentes.
4. Pulsa **Empezar exportación** y luego **Descargar**. El archivo se elimina al cabo de 24 horas o de inmediato si pulsas **Eliminar**.

En una Machine alojada, los pasos son los mismos. Mientras esté en pausa o finalizada, usa **Exportar todo** en la página de tu cuenta y luego pulsa **Descargar**.

El archivo siempre está cifrado. Después, Ajustes muestra qué contiene y qué no. Tendrás que volver a iniciar sesión en las cuentas de Google y Microsoft conectadas mediante nuestro inicio de sesión alojado.

## Importar

1. Ve a **Ajustes** › **General** › **Exportar**, pulsa **Elegir archivo** junto a Importar y selecciona la exportación.
2. Escribe la frase de contraseña o el código de exportación y pulsa **Abrir**. The Machine comprueba primero todo el archivo.
3. En una Machine alojada, pulsa **Importar ahora**. En tu ordenador, pulsa **Reemplazar con esta exportación** y luego **Reemplazar**. The Machine se reiniciará con la exportación en unos minutos y Ajustes indicará **Importada**.

Sin claves ni tokens, vuelve a iniciar sesión en tus cuentas de IA. La importación indica qué modelo usabas y qué servidores de herramientas tenías. En una Machine sin OpenClaw, al iniciar sesión se usa ese mismo modelo si tu plan o tu clave lo incluyen.

Las exportaciones antiguas siguen abriéndose con su código o frase de contraseña original. La importación sustituye lo que hay ahora en esa Machine, después de guardar una copia. No se envía nada automáticamente: los mensajes en cola esperan a que los envíes, y los seguimientos automáticos y las secuencias de LinkedIn permanecen en pausa hasta que los reanudes.

Si Ajustes no puede reiniciar The Machine en tu ordenador, te muestra los comandos que debes ejecutar.

En un ordenador nuevo, [instala The Machine](self-hosted-setup.md) primero. Después, cancela tu plan de alojamiento si ya no lo necesitas: consulta [Cancelar o eliminar](cancel-and-delete.md).
