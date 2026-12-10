---
title: Pasar a otro ordenador
area: getting-started
summary: Exporta todo lo que sabe tu Machine en un archivo cifrado e impórtalo en otra Machine, alojada o propia.
covers: moving
code: moving.py, cli.py, machine/app/export.py
site: Export everything, Delete it now, Download
order: 5
translated: a9df0f9bde9829fa
---
Todo lo que aprende tu Machine te pertenece: mensajes, tareas, borradores, Graph, recuerdos y habilidades. Llévatelo todo a otra Machine o guarda una copia.

## Exportar

En tu propio ordenador:

1. En **Ajustes** › **General** › **Exportar**, pulsa **Exportar** junto a Todo.
2. Si quieres, elige una frase de contraseña. Si no, recibirás un código de exportación en nueve grupos de cuatro caracteres. Anótalo, lo necesitarás para importar.
3. Si quieres, activa **Incluir claves y tokens** (necesitas una frase de contraseña) para no tener que volver a conectar tus fuentes.
4. Pulsa **Empezar exportación** y luego **Descargar**. El archivo se elimina al cabo de 24 horas o inmediatamente si pulsas **Eliminar**.

En una Machine alojada, **Exportar** junto a Todo abre la página de tu cuenta. Pulsa **Exportar todo** y luego **Descargar**. Tu Machine elimina el archivo al cabo de 24 horas o inmediatamente si pulsas **Eliminar ahora**.

El archivo siempre está cifrado. Después, Ajustes muestra qué contiene y qué no. Tendrás que volver a iniciar sesión en las cuentas de Google y Microsoft conectadas mediante nuestro inicio de sesión alojado.

## Importar

1. En **Ajustes** › **General** › **Exportar**, pulsa **Elegir archivo** junto a Importar y selecciona el archivo de exportación.
2. Escribe la frase de contraseña o el código de exportación y pulsa **Abrir**. Machine comprueba primero todo el archivo.
3. En una Machine alojada, pulsa **Importar ahora**. En tu propio ordenador, pulsa **Reemplazar con esta exportación** y luego **Reemplazar**. Machine se reiniciará con los datos importados en unos minutos y Ajustes mostrará **Importada**.

Las exportaciones anteriores se siguen abriendo con su código o frase de contraseña originales. La importación sustituye lo que tiene esa Machine, después de guardar una copia. No se envía nada automáticamente: los envíos en cola esperan a que los autorices.

Si Ajustes no puede reiniciar The Machine en tu ordenador, te muestra los comandos que debes ejecutar.

En un ordenador nuevo, [instala The Machine](self-hosted-setup.md) primero. Después, cancela tu plan alojado si ya no lo necesitas: consulta [Cancelar o eliminar](cancel-and-delete.md).
