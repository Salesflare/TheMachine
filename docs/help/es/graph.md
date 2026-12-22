---
title: Graph
area: graph
summary: Las personas, organizaciones y proyectos de tus mensajes, siempre al día por sí solos.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 80625f5749ca55d8
---
Tu Machine crea un mapa de tus contactos y de lo que está pasando a partir de tus mensajes, reuniones y decisiones. No tienes que configurar nada y todo se queda en tu Machine.

- [Personas](people.md): todas las personas con las que estás en contacto, con un resumen y una cronología de cada una.
- [Organizaciones](organizations.md): las empresas en las que trabajan, con sus personas y proyectos.
- [Proyectos](projects.md): lo que está pasando, en tableros con fases, como las oportunidades de un CRM.

Los cambios que haces tú aparecen al instante. Las personas nuevas, los mensajes nuevos en sus cronologías y los datos encontrados aparecen en un plazo de 30 minutos.

## Volver a donde estabas

La página de una persona tiene un único enlace para volver, tanto en el ordenador como en el móvil: **‹ Bandeja de entrada** si la abriste desde una conversación de la bandeja de entrada, o **‹ Personas** para volver a la lista de personas.

**‹ Bandeja de entrada** te lleva al mismo filtro, a la misma conversación abierta y al mismo punto de la lista. El botón Atrás del navegador hace lo mismo. Una organización, un proyecto o una promesa lleva de vuelta a la pestaña desde la que la abriste, como **‹ Tareas** o **‹ Calendario**, o a su lista si no procede.

## Buscar

El campo de búsqueda de Personas, Organizaciones o Proyectos busca en todo tu Graph. Primero aparecen los resultados de la página y después, los demás, en **En otras partes de tu Graph**.

## Actualizado hoy

Una línea discreta en la parte superior de cada lista indica qué ha actualizado hoy tu Machine, por ejemplo, **Hoy se han actualizado 4 personas**. Tócala para ver quién y qué ha cambiado. Al abrir un nombre, se muestra su página con **Cambios recientes** desplegado. Un punto pequeño marca cada fila y cada tarjeta del tablero que ha cambiado hoy. Solo cuenta los cambios hechos por tu Machine, desde medianoche.

## Filtrar y ordenar

**Filtrar**, junto a las pestañas, permite acotar la lista. Cada lista tiene sus propios filtros. Personas: cercanía, último contacto, organización, propietario, etiqueta y **Tiene un proyecto abierto**. Organizaciones: sector, especialidad, tamaño, país, último contacto, propietario, etiqueta y **Tiene un proyecto abierto**. Proyectos: propietario, tablero, fase, etiqueta, organización, valor, fecha de cierre prevista y **Sin respuesta en más de 10 días**.

Los filtros que has elegido aparecen encima de la lista, junto a **Borrar**. En Proyectos, la lista y el tablero comparten el mismo filtro. En el móvil, los filtros se abren en una hoja.

El menú de orden permite ordenar la lista. Personas y Organizaciones se ordenan por cercanía, contacto más reciente o más antiguo y nombre. Organizaciones también se pueden ordenar por tamaño. Proyectos se ordena por actividad reciente, nombre, fase, **Valor** y **Fecha de cierre**. **Descargar CSV**, debajo del menú de orden, guarda la pestaña que tienes abierta como una hoja de cálculo.

## Campos y etiquetas

En Campos, dentro de una persona, organización o proyecto, haz clic en un valor para cambiarlo: **Guardar** o Intro lo guarda; **Cancelar** o Esc lo descarta; **Quitar** lo vacía.

**Gestionar campos** (o **Añadir un campo** si todavía no hay ninguno) permite añadir o quitar campos para todos los registros de ese tipo. **Nuevo campo** añade uno: de texto, número, fecha o selección de una lista.

**+ Etiqueta** añade una etiqueta, como VIP o socio; **×** la quita. Las etiquetas aparecen en las listas (en el móvil, las etiquetas de una persona aparecen en su página) y puedes buscarlas con **Filtrar**.

## Cumpleaños

El cumpleaños de una persona aparece en Contacto, junto con su origen: su contacto de Google, un cumpleaños de Google Calendar (la rutina de cumpleaños lo guarda si se trata de un contacto cercano), una importación de Facebook, tus notas o tú. **Editar** permite añadirlo o corregirlo: el mes y el día, y también el año si lo sabes (en ese caso, se muestra su edad).

El dato que añades tú tiene prioridad sobre todos los demás y se conserva. **Quitar** lo elimina; ni un contacto ni una importación lo volverán a añadir.

Si no hay ninguno, **Añadir cumpleaños**, en Campos, permite añadirlo. La rutina de cumpleaños lee el mismo dato que aparece en la página. El cumpleaños es personal: nunca se comparte con tu equipo, tampoco en un registro compartido.

## Importar una hoja de cálculo

**Importar CSV…**, debajo del menú de orden de Personas, Organizaciones o Proyectos, permite añadir una hoja de cálculo guardada como CSV.

1. Comprueba las columnas. Tu Machine intenta identificarlas a partir de los encabezados y su contenido; puedes cambiar cualquier asignación. Cuando el modelo puede ejecutarse, también las comprueba e indica brevemente los casos de duda. Solo ve los encabezados, algunos valores de cada columna y las celdas que las reglas no han podido leer.
2. Comprueba las correcciones. **Revisar** las muestra como antes y después: espacios de más, nombres en mayúsculas, números de teléfono en formato internacional, errores en direcciones de correo (gmial.com), sitios web convertidos a su dominio, fechas y valores en cualquier formato ("€12k" equivale a 12000), varias etiquetas en una celda, una fase escrita de otra forma y la misma fila repetida. Desmarca un tipo de corrección o una fila para dejarla como está.
3. Comprueba la vista previa. Cada fila aparece como nueva, coincide con una que ya está en tu Graph o se omite, con el motivo. Una persona coincide por correo (o, si no lo hay, por nombre y organización), una organización por sitio web o nombre y un proyecto por nombre.
4. **Importar** añade los registros nuevos y completa los que coinciden. Las celdas vacías no cambian nada.

**Deshacer** justo después, o **Deshacer la última importación** debajo del menú de orden, revierte la última importación si esos registros no han cambiado desde entonces. Si al hacerlo se sobrescribiría una corrección posterior, te lo explica en su lugar. El archivo se queda en tu Machine.

## Propietario

En un Fleet de trabajo, cada persona, organización y proyecto tiene un propietario: **Propietario**, en la sección Contigo de su página. Eres tú, a menos que elijas a alguien de tu Fleet de trabajo. **Propietario**, en Filtrar, muestra solo los tuyos. Cada cambio aparece en su cronología.

## Equipo

**Equipo**, junto a **Mío**, muestra lo que comparten tus compañeros, con las mismas pestañas y el mismo menú de orden. **Filtrar** permite acotar los resultados por quién lo ha compartido, por organización (Personas) o por estado (Proyectos). Lo que añadas allí es tuyo.

El trabajo con clientes se comparte con las Machines de tus compañeros, junto con su propietario, campos y etiquetas. Lo que ellos comparten aparece en la tuya. Cada hilo indica **Equipo** o **Solo tú**. Consulta [Graph del equipo](team-graph.md).

En la **Cronología** de un registro, **Equipo** añade los mensajes compartidos a los tuyos. Si varias Machines tienen el mismo mensaje, la cronología y sus filtros lo cuentan una sola vez. Pasa el cursor o toca la lista abreviada de **vía** para ver quién lo ha compartido.
