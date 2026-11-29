---
title: Conocimiento para otra IA
area: settings
summary: Llévate a cualquier otra IA lo que ha aprendido tu Machine, en archivos de texto que cualquier IA puede leer.
covers: knowledge-export
code: machine/export/knowledge.py, machine/app/knowledge_export.py, cli.py
order: 6
translated: 9d357fb0d01b20af
---
Todo lo que aprende tu Machine te pertenece. Compártelo con otra IA, como ChatGPT o Claude, o guárdalo.

## Exportar el conocimiento

1. En **Ajustes** › **General** › **Exportar**, pulsa **Exportar** junto a **Conocimiento para otra IA**.
2. **Texto de los mensajes** está desactivado de forma predeterminada: solo se incluye de dónde procede cada elemento y cuándo. Actívalo para añadir el texto.
3. Activa **Privado y Prudente** solo si quieres incluir proyectos solo para ti, hilos privados y Fleets Prudentes.
4. Si quieres, establece una **Frase de contraseña** (de al menos 10 caracteres) para cifrar el archivo.
5. Pulsa **Descargar**. El archivo solo se puede descargar una vez.

Funciona igual con una Machine alojada y con una en tu propio ordenador.

## Qué incluye

- Personas, organizaciones y proyectos: una página Markdown para cada uno, con sus relaciones.
- Datos y preferencias: lo que sabe tu Machine sobre ti y sobre ellos.
- Datos pasados: lo que ya no es válido (porque terminó o se sustituyó), junto con lo que lo sustituyó. Los datos que hayas eliminado no se incluyen.
- Reglas, tu forma de escribir y firmas: lo que siguen tus borradores.
- Habilidades: tus guías prácticas, estén activas o no.
- Contexto: resúmenes del equipo, líneas de resumen, promesas y tareas pendientes.
- Lo que ha pasado: tareas completadas, lo que propuso tu Machine, lo que cambiaste y decidiste, lo que se envió y el resultado. El texto de los mensajes solo se incluye si lo activas.
- Fuentes: de dónde procede cada elemento, con su id y fecha.

Los contactos y las tareas también se incluyen en hojas de cálculo (CSV). El archivo README, en la carpeta principal, explica a la IA cómo leerlo todo. Sube el archivo zip a la IA como archivo de conocimiento o proyecto.

## Qué no se incluye

Las contraseñas, las claves y los datos de inicio de sesión nunca se incluyen. Tampoco se incluyen los datos, los ajustes ni las fotos de tus compañeros de equipo. Para trasladar toda tu Machine, consulta [Pasar a otro ordenador](moving.md).

Para desarrolladores: [el formato de archivo](https://github.com/Salesflare/TheMachine/blob/main/docs/knowledge-export.md).
