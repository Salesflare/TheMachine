---
title: Graph
area: graph
summary: Las personas, organizaciones y proyectos de tus mensajes, siempre al día.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 07715408eb296907
---
Tu Machine crea un mapa de tus contactos y de lo que está pasando a partir de tus mensajes, reuniones y decisiones. No tienes que configurar nada y todo permanece en tu Machine.

- [Personas](people.md): todas las personas con las que estás en contacto, con un resumen y una cronología de cada una.
- [Organizaciones](organizations.md): las empresas en las que trabajan, con sus personas y proyectos.
- [Proyectos](projects.md): lo que está pasando, en tableros con etapas, como las oportunidades de un CRM.

Tus cambios aparecen al instante. Las nuevas personas, los mensajes nuevos en sus cronologías y los detalles que se buscan aparecen en un plazo de 30 minutos.

## Vuelve a donde estabas

En un ordenador, una página que abres desde otro sitio, como un nombre en una conversación de la Bandeja de entrada, muestra **‹ Bandeja de entrada** (o **‹ Tareas**, **‹ Calendario**) en la esquina superior izquierda. Te lleva al mismo sitio: con el mismo filtro, la conversación aún abierta y la lista en el punto donde la dejaste. Los botones Atrás del navegador y del ratón hacen lo mismo.

Si abres una página desde Graph, se muestra la ruta de Graph. En un móvil, usa **‹ Personas** o el botón Atrás del móvil.

## Actualizado hoy

Una línea discreta en la parte superior de cada lista indica qué ha actualizado hoy tu Machine, como **4 personas actualizadas hoy**. Tócala para ver quién y qué ha cambiado. Al abrir un nombre, se muestra su página con **Cambios recientes** abierto. Un punto pequeño marca cada fila y cada elemento del tablero que ha cambiado hoy. Solo cuenta los cambios de tu Machine desde la medianoche.

## Filtra y ordena

**Filtrar**, junto a las pestañas, reduce la lista. Cada lista tiene sus propios filtros. Personas: cercanía, último contacto, organización, propietario, etiqueta y **Tiene un proyecto abierto**. Organizaciones: sector, especialidad, tamaño, país, último contacto, propietario, etiqueta y **Tiene un proyecto abierto**. Proyectos: propietario, tablero, etapa, etiqueta, organización, valor, fecha de cierre prevista y **Sin respuesta en más de 10 días**.

Los filtros que has elegido aparecen encima de la lista, junto a **Borrar**. En Proyectos, la lista y el tablero comparten un mismo filtro. En un móvil, los filtros se abren en un panel.

El menú de ordenación organiza la lista. Personas y Organizaciones se ordenan por cercanía, contacto más reciente o más antiguo y nombre. Organizaciones también se pueden ordenar por tamaño. Proyectos se ordenan por última actividad, nombre, etapa, **Valor** y **Fecha de cierre**. **Descargar CSV**, debajo del menú de ordenación, guarda la pestaña que tienes abierta como una hoja de cálculo.

## Campos y etiquetas

En Campos, dentro de la página de una persona, organización o proyecto, haz clic en un valor para cambiarlo: **Guardar** o Intro lo guarda; **Cancelar** o Escape descarta los cambios; **Quitar** lo deja vacío.

**Gestionar campos** (**Añadir un campo** cuando aún no hay ninguno) añade o quita campos de todos los registros de ese tipo. **Nuevo campo** añade uno: de texto, numérico, de fecha o con opciones de una lista.

**+ Etiqueta** añade una etiqueta, como VIP o partner; **×** la quita. Las etiquetas aparecen en las listas (en un móvil, las de una persona aparecen en su página) y puedes encontrarlas con **Filtrar**.

## Cumpleaños

El cumpleaños de una persona aparece en Contacto, junto con su origen: sus contactos de Google, un cumpleaños de Google Calendar (la rutina Cumpleaños lo guarda para los contactos cercanos), una importación de Facebook, tus notas o tú. **Editar** permite añadirlo o corregirlo: el día y el mes, y el año si lo sabes (en ese caso, también aparece su edad).

El que añadas tú prevalece sobre todas las fuentes y se conserva. **Quitar** lo elimina; no volverá a aparecer desde un contacto ni desde una importación.

Si no tiene cumpleaños, **Añadir cumpleaños**, en Campos, permite añadirlo. La rutina Cumpleaños lee el mismo cumpleaños que aparece en la página. El cumpleaños es un dato personal: nunca se comparte con tu equipo, ni siquiera en un registro compartido.

## Importa una hoja de cálculo

**Importar CSV…**, en el menú de ordenación de Personas, Organizaciones o Proyectos, añade una hoja de cálculo guardada como CSV.

1. Revisa las columnas. Tu Machine deduce cuál es cada una por los encabezados y su contenido; puedes cambiar cualquiera. Si tu modelo puede ejecutarse, también las revisa e indica brevemente dónde no está seguro. Solo ve los encabezados, algunos valores de cada columna y las celdas que las reglas no pudieron leer.
2. Revisa las correcciones. **Revisar** las muestra con el antes y el después: espacios de más, nombres en mayúsculas, números de teléfono en formato internacional, errores en direcciones de correo (gmial.com), sitios web como dominios, fechas y valores en cualquier formato ("€12k" son 12000), varias etiquetas en una celda, una etapa escrita de otra forma y una misma fila repetida. Desmarca un tipo o una fila para dejarlo como está.
3. Revisa la vista previa. Cada fila es nueva, coincide con una que ya está en tu Graph o se omite, con el motivo indicado. Una persona coincide por correo (si no, por nombre y organización); una organización, por sitio web o nombre; y un proyecto, por nombre.
4. **Importar** añade los registros nuevos y completa los que coinciden. Las celdas vacías no cambian nada.

**Deshacer** justo después de la importación, o **Deshacer la última importación** en el menú de ordenación, revierte la última importación siempre que esos registros no hayan cambiado desde entonces. Si se sobrescribiera una corrección posterior, se indica el motivo. El archivo permanece en tu Machine.

## Propietario

En un Fleet de trabajo, cada persona, organización y proyecto tiene un propietario: **Propietario**, en la sección Con contigo de su página. Eres tú, a menos que elijas a alguien de tu Fleet de trabajo. **Propietario**, en Filtrar, muestra solo los tuyos. Cada cambio aparece en su cronología.

## Equipo

**Equipo**, junto a Mío, muestra lo que comparten tus compañeros de equipo, con las mismas pestañas y el mismo menú de ordenación. **Filtrar** permite filtrar por quién lo ha compartido, por organización (Personas) o por estado (Proyectos). Lo que añadas ahí es tuyo.

El trabajo con clientes se comparte con las Machines de tus compañeros de equipo, junto con su propietario, campos y etiquetas. Lo que ellos añadan aparece en la tuya. Cada hilo muestra **Equipo** o **Solo tú**. Consulta [Graph del equipo](team-graph.md).
