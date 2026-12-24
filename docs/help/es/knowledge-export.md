---
title: Conocimiento para otra IA
area: settings
summary: Llévate lo que ha aprendido tu Machine a cualquier otra IA en archivos de texto que pueda leer.
covers: knowledge-export
code: machine/export/knowledge.py, machine/app/knowledge_export.py, cli.py
order: 6
translated: 9c09055d277692e6
---
Todo lo que aprende tu Machine te pertenece. Compártelo con otra IA, como ChatGPT o Claude, o quédatelo.

## Exportarlo

1. En **Ajustes** › **General** › **Exportar**, pulsa **Exportar** junto a **Conocimiento para otra IA**.
2. **Texto de los mensajes** viene desactivado de forma predeterminada: solo se incluyen el origen y la fecha de cada elemento. Actívalo para añadir el texto.
3. Activa **Privado y Prudente** solo si quieres incluir proyectos Solo para ti, hilos privados y Fleet en modo Prudente.
4. Si quieres, define una **Frase de contraseña** (de al menos 10 caracteres) para cifrar el archivo.
5. Pulsa **Descargar**. Solo puedes descargar el archivo una vez.

Funciona igual con una Machine alojada y con una que tengas en tu propio ordenador.

## Qué incluye

- Personas, organizaciones y proyectos: una página Markdown para cada uno, con sus relaciones.
- Datos y preferencias: lo que tu Machine sabe sobre ti y sobre ellos.
- Datos anteriores: lo que ya no se cumple (porque terminó o se sustituyó), y qué lo sustituyó. Los datos que hayas eliminado no se incluyen.
- Reglas, tu forma de escribir y firmas: lo que siguen tus borradores.
- Habilidades: tus guías prácticas, activadas o no.
- Contexto: resúmenes del equipo, líneas de resumen, promesas y tareas pendientes.
- Lo que ocurrió: tareas pendientes cerradas, lo que propuso tu Machine, lo que cambiaste y decidiste, lo que se envió y qué pasó después. El texto de los mensajes solo se incluye si lo activas.
- Fuentes: de dónde procede cada elemento, con su identificador y fecha, y cuándo cambió un mensaje después de leerlo. Si se elimina un mensaje de su fuente, solo se conservan su identificador y la fecha de envío. Los mensajes que excluiste y las personas que eliminaste no se incluyen.
- Cómo se creó: qué modelo de IA y qué versión de tu Machine redactaron cada elemento, y las instrucciones iniciales que usaron.

Los contactos y las tareas pendientes también se incluyen en hojas de cálculo (CSV). Al principio encontrarás un README que explica a la IA cómo leerlo todo. Sube el archivo zip a la IA como archivo de conocimiento o proyecto.

## Qué no se incluye

Nunca se incluyen contraseñas, claves ni datos de inicio de sesión. Tampoco se incluyen los datos, ajustes ni fotos de tus compañeros de equipo. Para trasladar tu Machine completa, consulta [Trasladar a otro ordenador](moving.md).

Para desarrolladores: [el formato de archivo](https://github.com/Salesflare/TheMachine/blob/main/docs/knowledge-export.md).
