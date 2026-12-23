---
title: Graph
area: graph
summary: Las personas, organizaciones y proyectos de tus mensajes, siempre al día por sí solos.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: d6cc83122e111b92
---
Tu Machine crea un mapa de las personas con las que tratas y de lo que ocurre a partir de tus mensajes, reuniones y decisiones. No tienes que configurar nada y todo se queda en tu Machine.

- [Personas](people.md): todas las personas con las que estás en contacto, con un resumen y una cronología de cada una.
- [Organizaciones](organizations.md): las empresas en las que trabajan, con sus personas y proyectos.
- [Proyectos](projects.md): lo que está pasando, en tableros con distintas fases, como las oportunidades de un CRM.

Tus cambios aparecen al momento. Las personas nuevas, los mensajes nuevos en sus cronologías y los datos que se consultan aparecen en un plazo de 30 minutos.

## Volver a donde estabas

La página de una persona, organización, proyecto o promesa tiene un único enlace para volver, tanto en el ordenador como en el móvil. Te lleva a la pestaña desde la que abriste la página, como **Bandeja de entrada**, **Tareas** o **Calendario**, o a su lista, como **‹ Personas**.

**‹ Bandeja de entrada** te devuelve al mismo filtro, a la conversación abierta y al mismo lugar de la lista. El botón Atrás del navegador hace lo mismo.

## Buscar

El campo de búsqueda de Personas, Organizaciones o Proyectos busca en todo tu Graph. Primero aparecen los resultados de la página y después, el resto en **En otras partes de tu Graph**.

También puedes describir en tus propias palabras a quién o qué buscas: *fundadores de empresas de software en Bélgica con los que no hablo desde el verano*. Si no encuentra nada con ese nombre, pulsa Intro o **Filtrar personas por «…»** y tu Machine configurará los filtros por ti. Aparecen encima de la lista, como cualquier otro filtro, para que veas qué ha entendido.

Si no puede filtrar por algo o no hay coincidencias en tu Graph, te lo indica en una línea y aplica el resto. Una nueva descripción sustituye los filtros que ya tenías. En **Equipo**, y si no hay ningún modelo disponible, el campo solo busca.

El modelo recibe tu frase y los valores de los filtros que tienes, como tus sectores, etiquetas y tableros. Nunca recibe las personas, organizaciones ni proyectos de la lista.

## Actualizado hoy

En la parte superior de cada lista aparece una línea discreta que indica qué ha actualizado hoy tu Machine, como **4 personas actualizadas hoy**. Tócala para ver quién y qué ha cambiado. Si abres un nombre, verás su página con **Cambios recientes** abierto. Un punto pequeño marca cada fila y cada elemento del tablero que haya cambiado hoy. Solo cuenta los cambios de tu Machine desde medianoche.

## Filtrar y ordenar

**Filtrar**, junto a las pestañas, reduce la lista. Cada lista tiene sus propios filtros.

- Personas: cargo, qué es para ti, organización, sector, país, ciudad, cercanía, último contacto, propietario, etiqueta y **Tiene un proyecto abierto**.
- Organizaciones: sector, especialidad, qué es para ti, tamaño, país, ciudad, último contacto, propietario, etiqueta y **Tiene un proyecto abierto**.
- Proyectos: propietario, tablero, fase, etiqueta, organización, valor, fecha de cierre prevista y **Sin respuesta en más de 10 días**.

**Cargo**, **Qué es para ti** y **Ciudad** admiten varias palabras separadas por comas, como *fundador, director ejecutivo*. El sector de una persona es el de su organización. Lo mismo ocurre con el país y la ciudad, si no se conocen los datos de la persona. **En contacto desde** y **Sin contacto desde** admiten una fecha.

Los filtros que has elegido aparecen encima de la lista. Toca uno para cambiarlo, **×** para quitarlo o **Borrar** para eliminarlos todos. En Proyectos, la lista y el tablero comparten los mismos filtros. En el móvil, se abren en una hoja.

El menú de ordenación permite ordenar la lista. Personas y Organizaciones se pueden ordenar por cercanía, contacto más reciente o más antiguo y nombre. Organizaciones también se pueden ordenar por tamaño. Proyectos se pueden ordenar por última actividad, nombre, fase, **Valor** y **Fecha de cierre**. **Descargar CSV**, debajo del menú de ordenación, guarda la pestaña abierta como una hoja de cálculo.

## Campos y etiquetas

En Campos, dentro de una persona, organización o proyecto, haz clic en un valor para cambiarlo: **Guardar** o Intro guarda los cambios; **Cancelar** o Escape los descarta; **Quitar** borra el valor.

**Gestionar campos** (**Añadir un campo** si aún no hay ninguno) permite añadir o quitar campos de todos los registros de ese tipo. **Nuevo campo** permite añadir uno de texto, número, fecha o una opción de una lista.

**+ Etiqueta** añade una etiqueta, como VIP o socio; **×** la quita. Las etiquetas aparecen en las listas. En el móvil, las etiquetas de una persona aparecen en su página. También puedes encontrarlas con **Filtrar**.

## Cumpleaños

El cumpleaños de una persona aparece en Contacto, junto con su origen: el contacto de Google, un cumpleaños de Google Calendar (la rutina de cumpleaños lo guarda para los contactos cercanos), una importación de Facebook, tus notas o tú. **Editar** permite añadirlo o corregirlo: el mes y el día, y el año si lo sabes. En ese caso, también aparece su edad.

El dato que añadas tú prevalece sobre cualquier otra fuente y se conserva. **Quitar** lo elimina; no volverá a aparecer aunque esté en un contacto o una importación.

Si no hay ninguno, **Añadir cumpleaños**, en Campos, permite añadirlo. La rutina de cumpleaños lee el mismo dato que aparece en la página. El cumpleaños es un dato personal: nunca se comparte con tu equipo, ni siquiera en un registro compartido.

## Importar una hoja de cálculo

**Importar CSV…**, en el menú de ordenación de Personas, Organizaciones o Proyectos, permite añadir una hoja de cálculo guardada como CSV.

1. Revisa las columnas. Tu Machine calcula qué contiene cada una a partir de los encabezados y su contenido. Puedes cambiar cualquiera. Si hay un modelo disponible, también las revisa y te da una breve explicación cuando no está seguro. Solo ve los encabezados, algunos valores de cada columna y las celdas que no ha podido interpretar siguiendo las reglas.
2. Revisa las correcciones. **Revisar** las muestra antes y después: espacios de más, nombres en mayúsculas, números de teléfono en formato internacional, errores en direcciones de correo (gmial.com), sitios web como dominio, fechas y valores en cualquier formato ("€12k" son 12000), varias etiquetas en una celda, una fase escrita de otra forma y filas duplicadas. Desmarca un tipo de corrección o una fila para dejarla como está.
3. Revisa la vista previa. Cada fila es nueva, coincide con otra de tu Graph o se omite, con una explicación. Las personas coinciden por correo (o, si no lo hay, por nombre y organización); las organizaciones, por sitio web o nombre; y los proyectos, por nombre.
4. **Importar** añade los registros nuevos y completa los que coinciden. Las celdas vacías no cambian nada.

**Deshacer**, justo después de importar, o **Deshacer la última importación**, en el menú de ordenación, revierte la última importación mientras esos registros no hayan cambiado. Si al hacerlo se sobrescribiría una corrección posterior, te lo explica. El archivo se queda en tu Machine.

## Propietario

En un Fleet de trabajo, cada persona, organización y proyecto tiene un propietario. Aparece como **Propietario**, en la sección Contigo de su página. Eres tú, a menos que elijas a alguien de tu Fleet de trabajo. **Propietario**, en Filtrar, muestra solo los registros que te pertenecen. Cada cambio aparece en su cronología.

## Equipo

**Equipo**, junto a Mío, muestra lo que comparten tus compañeros, con las mismas pestañas y el mismo menú de ordenación. **Filtrar** permite limitar los resultados por quién los compartió, por organización (Personas) o por estado (Proyectos). Lo que añadas ahí será tuyo.

El trabajo con clientes se comparte con las Machines de tus compañeros, junto con el propietario, los campos y las etiquetas. Lo que añadan ellos también aparece en la tuya. Cada conversación indica **Equipo** o **Solo tú**. Consulta [Graph del equipo](team-graph.md).

En la **Cronología** de un registro, **Equipo** añade los mensajes compartidos a los tuyos. Si varias Machines tienen el mismo mensaje, la cronología y sus filtros solo lo cuentan una vez. Pasa el cursor por la lista abreviada de **vía** o tócala para ver quién lo ha compartido.
