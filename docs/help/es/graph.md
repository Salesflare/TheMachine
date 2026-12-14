---
title: Graph
area: graph
summary: Las personas, organizaciones y proyectos de tus mensajes, siempre al día por sí solos.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 00ee684c14d5ed2f
---
Tu Machine crea un mapa de las personas con las que tratas y de lo que está pasando a partir de tus mensajes, reuniones y decisiones. No tienes que configurar nada y todo se queda en tu Machine.

- [Personas](people.md): todas las personas con las que estás en contacto, con un resumen y una cronología de cada una.
- [Organizaciones](organizations.md): las empresas en las que trabajan, con sus personas y proyectos.
- [Proyectos](projects.md): lo que está pasando, en tableros con distintas etapas, como los tratos de un CRM.

Los cambios que haces aparecen al instante. Las personas nuevas, los mensajes nuevos en sus cronologías y los detalles consultados aparecen en un plazo de 30 minutos.

## Vuelve al punto en el que estabas

La página de una persona tiene un enlace para volver, tanto en el ordenador como en el móvil: **‹ Bandeja de entrada** si la abriste desde una conversación de la bandeja de entrada, o **‹ Personas** para ir a la lista de personas.

**‹ Bandeja de entrada** te lleva al mismo filtro, a la conversación abierta y al mismo punto de la lista. El botón Atrás del navegador hace lo mismo. Otros registros de Graph también pueden llevarte a la pestaña desde la que los abriste, como **‹ Tareas** o **‹ Calendario**.

## Actualizado hoy

En la parte superior de cada lista aparece un aviso discreto que indica qué ha actualizado hoy tu Machine, como **4 personas actualizadas hoy**. Tócalo para ver quién y qué ha cambiado. Al abrir un nombre, verás su página con **Cambios recientes** abierto. Un punto pequeño marca cada fila y tarjeta del tablero que ha cambiado hoy. Solo cuenta los cambios de tu Machine, desde la medianoche.

## Filtra y ordena

**Filtrar**, junto a las pestañas, sirve para acotar la lista. Cada lista tiene sus propios filtros. Personas: cercanía, último contacto, organización, propietario, etiqueta y **Tiene un proyecto abierto**. Organizaciones: sector, especialidad, tamaño, país, último contacto, propietario, etiqueta y **Tiene un proyecto abierto**. Proyectos: propietario, tablero, etapa, etiqueta, organización, valor, fecha de cierre prevista y **Sin respuesta en más de 10 días**.

Los filtros que hayas elegido aparecen encima de la lista, junto a **Borrar**. En Proyectos, la lista y el tablero comparten un solo filtro. En el móvil, los filtros se abren en una hoja.

El menú de ordenación sirve para ordenar la lista. Personas y Organizaciones se ordenan por cercanía, contacto más reciente o más antiguo y nombre. Organizaciones también se pueden ordenar por tamaño. Proyectos se ordenan por actividad reciente, nombre, etapa, **Valor** y **Fecha de cierre**. **Descargar CSV**, debajo del menú de ordenación, guarda la pestaña que estás viendo como una hoja de cálculo.

## Campos y etiquetas

En Campos, dentro de la página de una persona, organización o proyecto, haz clic en un valor para cambiarlo. **Guardar** o Intro lo guarda; **Cancelar** o Esc lo descarta; **Quitar** lo borra.

**Gestionar campos** (**Añadir un campo** si todavía no hay ninguno) añade o quita campos de todos los registros de ese tipo. **Campo nuevo** añade uno: de texto, número, fecha o una opción de una lista.

**+ Etiqueta** añade una etiqueta, como VIP o socio; **×** la quita. Las etiquetas aparecen en las listas (en el móvil, las de una persona aparecen en su página) y puedes encontrarlas con **Filtrar**.

## Cumpleaños

El cumpleaños de una persona aparece en Contacto, junto con su origen: su contacto de Google, un cumpleaños de Google Calendar (la rutina Cumpleaños lo guarda para los contactos cercanos), una importación de Facebook, tus notas o tú. **Editar** permite añadirlo o corregirlo: el mes y el día, y el año si lo sabes (en ese caso, también aparece su edad).

El dato que añadas tú tiene prioridad sobre cualquier otra fuente y se conserva. **Quitar** lo borra; no volverá a aparecer desde un contacto o una importación.

Si no hay ningún cumpleaños, puedes añadirlo con **Añadir cumpleaños**, en Campos. La rutina Cumpleaños lee el mismo cumpleaños que aparece en la página. El cumpleaños es un dato personal: nunca se comparte con tu equipo, ni siquiera en un registro compartido.

## Importa una hoja de cálculo

**Importar CSV…**, debajo del menú de ordenación de Personas, Organizaciones o Proyectos, añade una hoja de cálculo guardada como CSV.

1. Revisa las columnas. Tu Machine calcula qué contiene cada una a partir de los encabezados y los datos, pero puedes cambiar cualquier selección. Cuando el modelo está disponible, también las revisa y explica brevemente los casos que no tiene claros. Solo ve los encabezados, algunos valores de cada columna y las celdas que las reglas no han podido leer.
2. Revisa las correcciones. **Revisar** las muestra antes y después: espacios sobrantes, nombres en mayúsculas, números de teléfono en formato internacional, errores tipográficos en correos (gmial.com), sitios web convertidos en dominios, fechas y valores en cualquier formato ("€12k" equivale a 12000), varias etiquetas en una celda, una etapa escrita de otra forma y filas duplicadas. Desmarca un tipo de corrección o una fila para dejarla como está.
3. Revisa la vista previa. Cada fila puede ser nueva, coincidir con una que ya está en tu Graph o no importarse. En cada caso se explica el motivo. Una persona coincide por correo (si no hay, por nombre y organización); una organización, por sitio web o nombre; un proyecto, por nombre.
4. **Importar** añade los registros nuevos y completa los que coinciden. Las celdas vacías no cambian nada.

Puedes **Deshacer** la importación justo después o usar **Deshacer la última importación**, debajo del menú de ordenación, siempre que esos registros no hayan cambiado desde entonces. Si se sobrescribiera una corrección posterior, se explica el motivo. El archivo se queda en tu Machine.

## Propietario

En un Fleet de trabajo, cada persona, organización y proyecto tiene un propietario: **Propietario**, en la sección Contigo de su página. Eres tú, a menos que elijas a alguien de tu Fleet de trabajo. Con **Propietario**, en Filtrar, solo aparecen los tuyos. Cada cambio aparece en su cronología.

## Equipo

**Equipo**, junto a Míos, muestra lo que comparten tus compañeros, con las mismas pestañas y el mismo menú de ordenación. **Filtrar** permite acotar los resultados por quién los ha compartido, organización (Personas) o estado (Proyectos). Lo que añadas ahí será tuyo.

El trabajo con clientes se comparte con las Machines de tus compañeros, junto con su propietario, campos y etiquetas. Lo que ellos compartan también aparecerá en la tuya. Cada conversación indica **Equipo** o **Solo tú**. Consulta [Graph del equipo](team-graph.md).

En la **Cronología** de un registro, **Equipo** añade los mensajes compartidos a los tuyos. Si varias Machines tienen el mismo mensaje, la cronología y sus filtros lo cuentan una sola vez. Pasa el cursor o toca la lista abreviada de **vía** para ver quién lo ha compartido.
