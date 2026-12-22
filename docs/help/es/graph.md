---
title: Graph
area: graph
summary: Las personas, organizaciones y proyectos de tus mensajes, siempre al día automáticamente.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 07c7a3fd396c86a1
---
Tu Machine crea un mapa de las personas con las que estás en contacto y de lo que ocurre, a partir de tus mensajes, reuniones y decisiones. No tienes que configurar nada y todo se queda en tu Machine.

- [Personas](people.md): todas las personas con las que estás en contacto, con un resumen y una cronología de cada una.
- [Organizaciones](organizations.md): las empresas en las que trabajan, con sus personas y proyectos.
- [Proyectos](projects.md): lo que está pasando, en tableros con fases, como los acuerdos en un CRM.

Tus propios cambios aparecen al momento. Las personas nuevas, los mensajes nuevos en sus cronologías y los datos consultados aparecen en un plazo de 30 minutos.

## Volver a donde estabas

La página de una persona, organización, proyecto o promesa tiene un único enlace para volver, tanto en el ordenador como en el móvil. Te lleva a la pestaña desde la que abriste la página, como **Bandeja de entrada**, **Tareas** o **Calendario**, o a su lista, como **‹ Personas**.

**‹ Bandeja de entrada** te devuelve al mismo filtro, a la conversación abierta y al mismo punto de la lista. El botón Atrás del navegador hace lo mismo.

## Buscar

El campo de búsqueda de Personas, Organizaciones o Proyectos busca en todo tu Graph. Primero aparecen los resultados de la página y, debajo, el resto en **En otras partes de tu Graph**.

## Actualizado hoy

Una línea discreta en la parte superior de cada lista indica qué ha actualizado hoy tu Machine, como **4 personas actualizadas hoy**. Tócala para ver quién y qué ha cambiado. Al tocar un nombre, se abre su página con **Cambios recientes** abierto. Un punto pequeño marca cada fila y casilla del tablero que haya cambiado hoy. Solo cuenta los cambios que ha hecho tu Machine desde medianoche.

## Filtrar y ordenar

**Filtrar**, junto a las pestañas, permite acotar la lista. Cada lista tiene sus propios filtros. Personas: cercanía, último contacto, organización, propietario, etiqueta y **Tiene un proyecto abierto**. Organizaciones: sector, especialidad, tamaño, país, último contacto, propietario, etiqueta y **Tiene un proyecto abierto**. Proyectos: propietario, tablero, fase, etiqueta, organización, valor, fecha de cierre prevista y **Sin respuesta en más de 10 días**.

Los filtros que hayas elegido aparecen encima de la lista, junto a **Borrar**. En Proyectos, la lista y el tablero comparten el mismo filtro. En el móvil, los filtros se abren en una hoja.

El menú de ordenación permite ordenar la lista. Personas y Organizaciones se ordenan por cercanía, contacto más reciente o más antiguo y nombre. Organizaciones también se pueden ordenar por tamaño. Proyectos se ordenan por actividad reciente, nombre, fase, **Valor** y **Fecha de cierre**. **Descargar CSV**, debajo del menú de ordenación, guarda la pestaña que tienes abierta como hoja de cálculo.

## Campos y etiquetas

En Campos, dentro de la página de una persona, organización o proyecto, haz clic en un valor para cambiarlo: **Guardar** o Intro lo guarda, **Cancelar** o Escape descarta el cambio y **Quitar** lo borra.

**Gestionar campos** (**Añadir un campo** si todavía no hay ninguno) añade o quita campos en todos los registros de ese tipo. **Nuevo campo** añade uno: de texto, número, fecha o con opciones de una lista.

**+ Etiqueta** añade una etiqueta, como VIP o socio; **×** la quita. Las etiquetas aparecen en las listas (en el móvil, las etiquetas de una persona aparecen en su página) y puedes encontrarlas con **Filtrar**.

## Cumpleaños

El cumpleaños de una persona aparece en Contacto, junto con su origen: su contacto de Google, un cumpleaños de Google Calendar (la rutina de cumpleaños lo guarda para los contactos cercanos), una importación de Facebook, tus notas o tú. **Editar** permite añadirlo o corregirlo: el mes y el día, y también el año si lo sabes. En ese caso, también aparece su edad.

El dato que añadas tú tiene prioridad sobre todas las fuentes y se conserva. **Quitar** lo borra; ni un contacto ni una importación volverán a añadirlo.

Si no tiene cumpleaños, puedes añadirlo desde Campos con **Añadir cumpleaños**. La rutina de cumpleaños lee el mismo dato que aparece en la página. El cumpleaños es personal: nunca se comparte con tu equipo, aunque el registro sí se comparta.

## Importar una hoja de cálculo

**Importar CSV…**, debajo del menú de ordenación de Personas, Organizaciones o Proyectos, añade una hoja de cálculo guardada como CSV.

1. Revisa las columnas. Tu Machine intenta identificarlas a partir de los encabezados y su contenido; puedes cambiar cualquiera. Si tu modelo puede ejecutarse, también las revisa y da una explicación breve cuando no está seguro. Solo ve los encabezados, unos pocos valores de cada columna y las celdas que las reglas no han podido leer.
2. Revisa las correcciones. **Revisar** las muestra con el antes y el después: espacios de más, nombres en mayúsculas, números de teléfono en formato internacional, errores en direcciones de correo (gmial.com), sitios web convertidos a su dominio, fechas y valores en cualquier formato ("€12k" son 12000), varias etiquetas en una celda, una fase escrita de otra manera y una misma fila repetida. Desmarca un tipo de corrección o una fila para dejarla como está.
3. Revisa la vista previa. Cada fila se identifica como nueva, coincidente con una que ya está en tu Graph o se omite, con el motivo. Una persona coincide por correo (si no, por nombre y organización), una organización por sitio web o nombre y un proyecto por nombre.
4. **Importar** añade los registros nuevos y completa los coincidentes. Las celdas vacías no cambian nada.

**Deshacer**, justo después de la importación, o **Deshacer la última importación**, en el menú de ordenación, revierte la última importación si esos registros no han cambiado desde entonces. Si revertirla sobrescribiría una corrección posterior, te explica el motivo. El archivo se queda en tu Machine.

## Propietario

En un Fleet de trabajo, cada persona, organización y proyecto tiene un propietario: **Propietario**, en la sección Con vosotros de su página. Eres tú, a menos que elijas a alguien de tu Fleet de trabajo. **Propietario**, en Filtrar, muestra solo los tuyos. Cada cambio aparece en su cronología.

## Equipo

**Equipo**, junto a Mío, muestra lo que comparten tus compañeros, con las mismas pestañas y el mismo menú de ordenación. **Filtrar** permite acotar la lista por quién lo ha compartido, por organización (Personas) o por estado (Proyectos). Lo que añadas allí será tuyo.

El trabajo con clientes se comparte con las Machines de tus compañeros, junto con su propietario, campos y etiquetas; lo que compartan ellos aparece en la tuya. Cada hilo muestra **Equipo** o **Solo tú**. Consulta [Graph del equipo](team-graph.md).

En la **Cronología** de un registro, **Equipo** añade los mensajes compartidos a los tuyos. Si varias Machines tienen el mismo mensaje, la cronología y sus filtros solo lo cuentan una vez. Pasa el cursor o toca la lista abreviada de **a través de** para ver quién lo ha compartido.
