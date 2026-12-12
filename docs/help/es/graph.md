---
title: Graph
area: graph
summary: Las personas, organizaciones y proyectos de tus mensajes, siempre al día por sí solos.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: a77335451c4a0391
---
Tu Machine crea un mapa de las personas con las que tratas y de lo que está pasando a partir de tus mensajes, reuniones y decisiones. No tienes que configurar nada y todo se queda en tu Machine.

- [Personas](people.md): todas las personas con las que estás en contacto, con un resumen y una cronología de cada una.
- [Organizaciones](organizations.md): las empresas en las que trabajan, con sus personas y proyectos.
- [Proyectos](projects.md): lo que está pasando, en tableros con etapas, como las oportunidades de un CRM.

Los cambios que haces se muestran al instante. Las personas nuevas, los mensajes nuevos en sus cronologías y los datos encontrados aparecen en menos de 30 minutos.

## Vuelve a donde estabas

La página de una persona tiene un enlace para volver, tanto en el ordenador como en el móvil: **‹ Bandeja de entrada** si la abriste desde una conversación de la Bandeja de entrada, o **‹ Personas** para ir a la lista de personas.

**‹ Bandeja de entrada** te lleva al mismo filtro, a la misma conversación abierta y al mismo punto de la lista. El botón Atrás del navegador hace lo mismo. Otros registros de Graph también pueden enlazar a la pestaña desde la que los abriste, como **‹ Tareas** o **‹ Calendario**.

## Actualizado hoy

Una línea discreta en la parte superior de cada lista indica qué ha actualizado hoy tu Machine, como **4 personas actualizadas hoy**. Tócala para ver quién ha cambiado y qué ha cambiado. Al abrir un nombre, se muestra su página con **Cambios recientes** abierto. Un punto pequeño marca cada fila y cada elemento del tablero que ha cambiado hoy. Solo cuenta los cambios de tu Machine, desde la medianoche.

## Filtrar y ordenar

**Filtrar**, junto a las pestañas, reduce la lista. Cada lista tiene sus propios filtros. Personas: cercanía, último contacto, organización, propietario, etiqueta y **Tiene un proyecto abierto**. Organizaciones: sector, especialidad, tamaño, país, último contacto, propietario, etiqueta y **Tiene un proyecto abierto**. Proyectos: propietario, tablero, etapa, etiqueta, organización, valor, fecha de cierre prevista y **Sin respuesta en más de 10 días**.

Los filtros que has seleccionado aparecen encima de la lista, junto a **Borrar**. En Proyectos, la lista y el tablero comparten un mismo filtro. En el móvil, los filtros se abren en una hoja.

El menú de ordenación permite ordenar la lista. Personas y Organizaciones se ordenan por cercanía, contacto más reciente o más antiguo y nombre. Organizaciones también se pueden ordenar por tamaño. Proyectos se ordenan por última actividad, nombre, etapa, **Valor** y **Fecha de cierre**. **Descargar CSV**, debajo del menú de ordenación, guarda la pestaña que tienes abierta como una hoja de cálculo.

## Campos y etiquetas

En Campos, en una persona, organización o proyecto, haz clic en un valor para cambiarlo: **Guardar** o Intro lo guarda, **Cancelar** o Esc lo deja como estaba, y **Quitar** lo borra.

**Gestionar campos** (**Añadir un campo** si todavía no hay ninguno) añade o quita campos de todos los registros de ese tipo. **Nuevo campo** añade uno: texto, número, fecha o una opción de una lista.

**+ Etiqueta** añade una etiqueta, como VIP o partner; **×** la quita. Las etiquetas aparecen en las listas (en el móvil, las de una persona aparecen en su página) y puedes encontrarlas con **Filtrar**.

## Cumpleaños

El cumpleaños de una persona aparece en Contacto, junto con su origen: su contacto de Google, un cumpleaños de Google Calendar (la rutina Cumpleaños lo guarda para las personas cercanas), una importación de Facebook, tus notas o tú. **Editar** permite añadirlo o corregirlo: el mes y el día, y el año si lo sabes (en ese caso, también se muestra su edad).

El dato que añades tú tiene prioridad sobre todas las fuentes y se conserva. **Quitar** lo elimina; un contacto o una importación no lo vuelven a añadir.

Si no tiene cumpleaños, **Añadir cumpleaños**, en Campos, permite añadirlo. La rutina Cumpleaños lee el mismo cumpleaños que aparece en la página. El cumpleaños es un dato personal: nunca se comparte con tu equipo, ni siquiera en un registro compartido.

## Importar una hoja de cálculo

**Importar CSV…**, debajo del menú de ordenación en Personas, Organizaciones o Proyectos, añade una hoja de cálculo guardada como CSV.

1. Comprueba las columnas. Tu Machine intenta identificarlas por los encabezados y su contenido; puedes cambiar cualquiera de ellas. Cuando tu modelo puede ejecutarse, también las comprueba y da una breve explicación cuando no está seguro. Solo ve los encabezados, algunos valores de cada columna y las celdas que las reglas no han podido leer.
2. Comprueba las correcciones. **Revisar** las muestra con el antes y el después: espacios de más, nombres en mayúsculas, teléfonos en formato internacional, errores en direcciones de correo (gmial.com), sitios web como dominio, fechas y valores en cualquier formato ("€12k" equivale a 12000), varias etiquetas en una celda, una etapa escrita de otra forma y la misma fila repetida. Desmarca un tipo de corrección o una fila para dejarla como está.
3. Comprueba la vista previa. Cada fila es nueva, coincide con una que ya está en tu Graph o se omite; en cada caso se indica el motivo. Una persona coincide por correo (si no, por nombre y organización), una organización por sitio web o nombre y un proyecto por nombre.
4. **Importar** añade los registros nuevos y completa los que coinciden. Las celdas vacías no cambian nada.

**Deshacer** justo después o **Deshacer la última importación**, debajo del menú de ordenación, revierte la última importación si esos registros no han cambiado desde entonces. Si al hacerlo se sobrescribiera una corrección posterior, te lo explica. El archivo se queda en tu Machine.

## Propietario

En un Fleet de trabajo, cada persona, organización y proyecto tiene un propietario: **Propietario**, debajo de Contigo en su página. Eres tú, a menos que elijas a alguien de tu Fleet de trabajo. **Propietario**, en Filtrar, muestra solo los tuyos. Cada cambio aparece en su cronología.

## Equipo

**Equipo**, junto a Mío, muestra lo que comparten tus compañeros, con las mismas pestañas y el mismo menú de ordenación. **Filtrar** permite filtrar por quién lo ha compartido, por organización (Personas) o por estado (Proyectos). Lo que añadas allí será tuyo.

El trabajo con clientes se comparte con las Machines de tus compañeros, junto con su propietario, sus campos y sus etiquetas. Lo que ellos añaden también aparece en la tuya. Cada conversación indica **Equipo** o **Solo tú**. Consulta [Graph del equipo](team-graph.md).
